"""Premium shell using native widgets and a replaceable import queue."""
from dataclasses import dataclass
from pathlib import Path

from ..binding import QtCore, QtGui, QtWidgets
from ..managers import IconManager, ResourceManager
from ..ui import card, status
from . import (ActionButton, ApplicationHeader, DatabasePathBar, FileDropZone, FileQueue,
               KpiCard, LogConsole, NavigationTabs, ProgressStrip, StatusFooter)
from .model import ImportQueue
from .theme import BOOK

@dataclass(frozen=True)
class PremiumConfig:
    title: str = "NMK Data Import Studio"
    subtitle: str = "คลังข้อมูล • ตรวจสอบไฟล์ • นำเข้าและออกรายงานแบบออฟไลน์"
    logo: str = "brand/logos/symbol.svg"
    background: str = "assets/premium/backgrounds/healthcare.svg"

class PremiumWindow(QtWidgets.QMainWindow):
    def __init__(self, theme, config=PremiumConfig(), queue=None):
        super().__init__()
        self.setWindowTitle(config.title)
        self.setWindowIcon(QtGui.QIcon(str(ResourceManager.path("brand/app_icons/nmk-health.ico"))))
        self.resize(1248, 700)
        self.setMinimumSize(690, 490)
        self.theme = theme
        self.icons = IconManager()
        self.buttons = []
        self.queue = queue if queue is not None else ImportQueue()
        self.running = []
        self.demo_database = True
        self.timer = QtCore.QTimer(self)
        self.timer.setInterval(160)
        self.timer.timeout.connect(self.advance)
        page = QtWidgets.QWidget()
        self.outer = QtWidgets.QVBoxLayout(page)
        self.outer.setContentsMargins(8, 6, 8, 6)
        self.outer.setSpacing(6)
        scroll = QtWidgets.QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(page)
        self.setCentralWidget(scroll)
        header_actions = [
            self.action("เปิดฐาน", "database/open-database", self.open_database),
            self.action("สร้างฐาน", "database/new-database", self.set_demo_database),
            self.action("คัดลอก", "database/copy-database", lambda: self.db.copy_path()),
            self.action("ล้างพาธ", "general/close", self.clear_database, "danger"),
        ]
        self.outer.addWidget(ApplicationHeader(config.title, config.subtitle, header_actions,
                                               background=config.background, logo=config.logo))
        self.db = DatabasePathBar("workspace/sample-data.duckdb")
        self.db.copy_requested.connect(lambda value: self.notify("คัดลอกตำแหน่งฐานข้อมูลแล้ว"))
        self.kpis = [
            KpiCard("ทะเบียนจำลอง", "1,248", "geography/person"),
            KpiCard("พื้นที่จำลอง", "512", "geography/house"),
            KpiCard("ไฟล์ในคิว", "0", "database/database"),
        ]
        self.metadata = QtWidgets.QGridLayout()
        self.db_status = status("ฐานจำลองพร้อมใช้งาน")
        self.outer.addLayout(self.metadata)
        self.reflow(self.width())
        self.tabs = NavigationTabs(["ภาพรวม", "นำเข้าข้อมูล", "ไฟล์ในคิว", "ผลตรวจสอบ"])
        self.tabs.setCurrentIndex(1)
        self.outer.addWidget(self.tabs)
        panel, content = card()
        content.setContentsMargins(12, 8, 12, 8)
        content.setSpacing(6)
        self.outer.addWidget(panel, 1)
        self.section = QtWidgets.QLabel("นำเข้าข้อมูลจากไฟล์")
        self.section.setStyleSheet("font-size: 18px; font-weight: bold;")
        content.addWidget(self.section)
        actions = QtWidgets.QHBoxLayout()
        self.add_button = self.action("เพิ่มไฟล์", "files/zip", self.browse, "secondary")
        self.folder_button = self.action("เพิ่มจากโฟลเดอร์", "files/open-folder", self.browse_folder)
        self.remove_button = self.action("ลบรายการ", "general/delete", self.remove)
        self.clear_button = self.action("ล้างรายการ", "general/close", self.clear_queue)
        for button in (self.add_button, self.folder_button, self.remove_button, self.clear_button):
            actions.addWidget(button)
        actions.addStretch()
        self.run_button = self.action("เริ่มจำลองนำเข้า", "general/play", self.start, "primary")
        actions.addWidget(self.run_button)
        content.addLayout(actions)
        self.drop = FileDropZone("ลากและวางไฟล์ ZIP, CSV หรือ JSON ที่นี่")
        self.drop.files_dropped.connect(self.add_paths)
        self.drop.browse_requested.connect(self.browse)
        content.addWidget(self.drop)
        self.file_caption = QtWidgets.QLabel("ไฟล์ในคิว · 0 รายการ")
        content.addWidget(self.file_caption)
        self.table = FileQueue()
        self.table.itemSelectionChanged.connect(self.sync_controls)
        content.addWidget(self.table)
        self.progress = ProgressStrip()
        content.addWidget(self.progress)
        self.log = LogConsole()
        content.addWidget(self.log, 1)
        self.footer = StatusFooter("ข้อมูลตัวอย่าง · ออฟไลน์", [
            self.action("ตรวจสอบคิว", "analytics/validation", self.inspect),
            self.action("ผลการทำงาน", "analytics/report", lambda: self.jump_to(3)),
        ])
        self.outer.addWidget(self.footer)
        self.tabs.currentChanged.connect(self.navigate)
        self.mode = self.action("โหมดมืด", "status/activity", theme.toggle)
        self.preset = QtWidgets.QComboBox()
        self.preset.setAccessibleName("ชุดสี")
        for key, item in BOOK.items():
            self.preset.addItem(item["name"], key)
        self.preset.setCurrentIndex(self.preset.findData(theme.preset))
        self.preset.currentIndexChanged.connect(lambda: theme.set(theme.mode, self.preset.currentData()))
        self.statusBar().addPermanentWidget(self.preset)
        self.statusBar().addPermanentWidget(self.mode)
        self.theme.changed.connect(self.refresh_colors)
        self.refresh_colors(theme.mode)
        self.refresh_queue()
        self.log.write("พร้อมใช้งาน · เลือกไฟล์เพื่อจำลองขั้นตอนนำเข้า")

    def action(self, label, icon, handler, tone="outline"):
        button = ActionButton(label, icon, tone)
        button.clicked.connect(handler)
        self.buttons.append(button)
        return button

    def reflow(self, width):
        columns = (self.db, *self.kpis, self.db_status)
        for widget in columns:
            self.metadata.removeWidget(widget)
        if width < 1080:
            self.metadata.addWidget(self.db, 0, 0, 1, 4)
            for i, widget in enumerate(columns[1:]):
                self.metadata.addWidget(widget, 1, i)
            for i in range(5):
                self.metadata.setColumnStretch(i, int(i < 4))
        else:
            for i, widget in enumerate(columns):
                self.metadata.addWidget(widget, 0, i)
                self.metadata.setColumnStretch(i, 1 if i == 0 else 0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "metadata") and (event.size().width() < 1080) != (event.oldSize().width() < 1080):
            self.reflow(event.size().width())

    def refresh_colors(self, mode):
        palette = self.theme.palette
        for button in [*self.buttons, self.db.copy_button]:
            tone = button.property("tone")
            color = {"primary": palette["onPrimary"], "danger":palette["onDanger"]}.get(tone,palette["accent"])
            button.recolor(self.icons, color)
        for widget in self.kpis:
            widget.recolor(self.icons, palette["primary"])
        self.mode.setText("โหมดสว่าง" if mode == "dark" else "โหมดมืด")

    def notify(self, message, level="INFO"):
        self.log.write(message, level)
        self.footer.set_status(message)

    def set_database(self, path, demo=False):
        self.demo_database = demo
        self.db.set_path(path)
        self.db_status.setText("ฐานจำลองพร้อมใช้งาน" if demo else ("เลือกพาธแล้ว" if path else "ยังไม่ได้เลือกฐาน"))

    def open_database(self):
        file, _ = QtWidgets.QFileDialog.getOpenFileName(self, "เลือกพาธฐานข้อมูล", "",
                    "Database (*.duckdb *.sqlite *.db);;All files (*)")
        if file:
            self.set_database(file)
            self.notify("เลือกพาธฐานข้อมูลสำหรับแสดงผลแล้ว")

    def set_demo_database(self):
        self.set_database("workspace/sample-data.duckdb", demo=True)
        self.notify("ตั้งพาธฐานข้อมูลจำลอง")

    def clear_database(self):
        self.set_database("")
        self.notify("ล้างพาธที่แสดงบนหน้าจอแล้ว")

    def browse(self):
        files, _ = QtWidgets.QFileDialog.getOpenFileNames(self, "เลือกไฟล์", "", "Data (*.zip *.csv *.json)")
        if files:
            self.add_paths(files)

    def browse_folder(self):
        folder = QtWidgets.QFileDialog.getExistingDirectory(self, "เลือกโฟลเดอร์")
        if not folder:
            return
        try:
            self.add_paths(sorted(Path(folder).iterdir()))
        except OSError:
            self.notify("ไม่สามารถอ่านโฟลเดอร์นี้ได้", "WARN")

    def add_paths(self, files):
        if self.timer.isActive():
            return
        count = self.queue.add(files)
        self.refresh_queue()
        self.notify(f"เพิ่ม {count} ไฟล์ · ข้าม {len(files) - count} รายการ")

    def refresh_queue(self):
        self.table.set_rows(self.queue.rows())
        self.table.setVisible(bool(self.queue.entries))
        count = len(self.queue.entries)
        self.kpis[2].set_value(count)
        self.file_caption.setText(f"ไฟล์ในคิว · {count} รายการ")
        self.sync_controls()

    def sync_controls(self):
        idle = not self.timer.isActive()
        self.run_button.setEnabled(idle and bool(self.queue.pending()))
        self.remove_button.setEnabled(idle and bool(self.table.selected_rows()))
        self.clear_button.setEnabled(idle and bool(self.queue.entries))
        for widget in (self.add_button, self.folder_button, self.drop):
            widget.setEnabled(idle)

    def remove(self):
        self.queue.remove(self.table.selected_rows())
        self.refresh_queue()

    def clear_queue(self):
        self.queue.entries.clear()
        self.progress.update_progress(0, "พร้อมเริ่ม")
        self.refresh_queue()
        self.notify("ล้างรายการในคิวแล้ว")

    def start(self):
        self.running = self.queue.pending()
        if not self.running or self.timer.isActive():
            return
        self.position = 0
        self.progress.update_progress(0, "กำลังจำลองการนำเข้า")
        self.timer.start()
        self.sync_controls()

    def advance(self):
        self.running[self.position][3] = "เสร็จ (จำลอง)"
        self.position += 1
        done = self.position == len(self.running)
        self.progress.update_progress(round(self.position * 100 / len(self.running)),
                                      "เสร็จ (จำลอง)" if done else "กำลังจำลองการนำเข้า")
        if done:
            self.timer.stop()
            self.notify(f"จำลองเสร็จ {self.position} ไฟล์")
        self.refresh_queue()

    def inspect(self):
        self.notify(f"อยู่ในคิว {len(self.queue.entries)} ไฟล์ · รอตรวจ {len(self.queue.pending())} ไฟล์")

    def jump_to(self, index):
        self.tabs.setCurrentIndex(index)
        self.navigate(index)

    def navigate(self, index):
        target = (self.db.path, self.add_button, self.table, self.log)[index]
        target.setFocus()
        self.centralWidget().ensureWidgetVisible(target)

