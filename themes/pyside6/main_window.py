"""Reusable Qt main window and operational demo templates."""
from dataclasses import dataclass
import argparse
import sys
from .binding import QtWidgets, QtGui
from .managers import ResourceManager, IconManager, ThemeManager
from . import ui
from . import sample_data

@dataclass(frozen=True)
class AppConfig:
    name: str = "NMK Health UI"
    organization: str = "NMK"
    icon: str = "brand/app_icons/nmk-health.ico"
    mode: str = "light"

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, theme, config, initial="dashboard"):
        super().__init__()
        self.theme = theme
        self.config = config
        self.icons = IconManager()
        self.pages = sample_data.CATALOG
        self.setWindowTitle(config.name)
        self.setWindowIcon(QtGui.QIcon(str(ResourceManager.path(config.icon))))
        self.resize(1160, 760)
        self.setMinimumSize(620, 460)
        root = QtWidgets.QWidget()
        self.setCentralWidget(root)
        frame = QtWidgets.QVBoxLayout(root)
        frame.setContentsMargins(12, 10, 12, 10)
        toolbar = QtWidgets.QHBoxLayout()
        toolbar.addWidget(QtWidgets.QLabel(config.name))
        toolbar.addStretch()
        toolbar.addWidget(QtWidgets.QLabel("เปิดเทมเพลต"))
        self.navigation = QtWidgets.QComboBox()
        self.navigation.setAccessibleName("เปิดเทมเพลต")
        self.navigation.addItems([page["title"] for page in self.pages])
        toolbar.addWidget(self.navigation)
        self.switch = ui.button("สลับโหมดสี", self.theme.toggle)
        toolbar.addWidget(self.switch)
        frame.addLayout(toolbar)
        self.scroll = QtWidgets.QScrollArea()
        self.scroll.setWidgetResizable(True)
        frame.addWidget(self.scroll, 1)
        self.statusBar().showMessage("พร้อมใช้งาน · ข้อมูลจำลอง · Offline")
        self.navigation.setCurrentIndex([item["id"] for item in self.pages].index(initial))
        self.navigation.currentIndexChanged.connect(self.show_page)
        self.theme.changed.connect(self.refresh_theme)
        self.show_page(self.navigation.currentIndex())
        self.refresh_theme(self.theme.mode)

    def refresh_theme(self, mode):
        self.switch.setText("โหมดสว่าง" if mode == "dark" else "โหมดมืด")
        self.switch.setIcon(self.icons.get("status/activity", self.theme.palette["primary"]))
        if hasattr(self, "page"):
            self.page.refresh_icons()

    def show_page(self, index):
        self.page = DemoPage(self.pages[index], self.theme, self.icons)
        self.scroll.setWidget(self.page)

class DemoPage(QtWidgets.QWidget):
    def __init__(self, config, theme, icons):
        super().__init__()
        self.config = config
        self.theme = theme
        self.icons = icons
        self.rows = [list(row) for row in config["rows"]]
        self.imported = 0
        self.query = ""
        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(ui.Banner(ResourceManager.path(f"assets/backgrounds/{config['bg']}.svg"), config["title"], config["desc"]))
        cards = QtWidgets.QHBoxLayout()
        self.stats = []
        self.stat_icons = []
        for label in config["kpi"]:
            box, stack = ui.card("kpi")
            icon = QtWidgets.QLabel()
            icon.setFixedSize(24, 24)
            stack.addWidget(icon)
            self.stat_icons.append(icon)
            value = QtWidgets.QLabel()
            value.setProperty("kind", "number")
            stack.addWidget(value)
            stack.addWidget(ui.status(label, "muted"))
            cards.addWidget(box, 1)
            self.stats.append(value)
        layout.addLayout(cards)
        panel, content = ui.card()
        self.panel = content
        self.controls = QtWidgets.QHBoxLayout()
        self.controls.addStretch()
        content.addLayout(self.controls)
        self.table = ui.DataTable(config["columns"])
        self.empty = ui.status("ยังไม่มีรายการ", "muted")
        self.log = ui.log_console()
        self.log.setPlainText("[INFO] พร้อมใช้งาน")
        self.build_controls(config["id"])
        content.addWidget(self.table)
        content.addWidget(self.empty)
        content.addWidget(self.log)
        layout.addWidget(panel)
        layout.addStretch()
        self.refresh()
        self.refresh_icons()

    def refresh_icons(self):
        icon = self.icons.get(self.config["icon"], self.theme.palette["primary"])
        for label in self.stat_icons:
            label.setPixmap(icon.pixmap(24, 24))

    def add_control(self, widget):
        self.controls.insertWidget(self.controls.count()-1, widget)
        return widget

    def action(self, label, handler, tone="outline"):
        return self.add_control(ui.button(label, handler, tone))

    def message(self, text):
        self.log.appendPlainText("[INFO] " + text)

    def refresh(self):
        visible = sample_data.search(self.rows, self.query)
        self.table.set_rows(visible)
        self.empty.setVisible(not visible)
        rows = self.rows
        total = sum(row[2] for row in rows if isinstance(row[2], int))
        groups = len({row[1] for row in rows})
        count = lambda label: sum(row[1] == label for row in rows)
        values = {
            "dashboard": tuple(row[2] for row in rows),
            "data_import": (len(rows), 3, self.imported),
            "data_export": (len(rows), 2, total),
            "database_manager": (len(rows), count("พร้อมใช้"), count("สำรองแล้ว")),
            "search": (len(rows), groups, len(visible)),
            "healthcare": (len(rows), groups, total),
            "analytics": (total, round(total / max(1,len(rows))), rows[-1][2] if rows else 0),
            "reports": (len(rows), count("พร้อมดู"), count("รอตรวจ")),
            "maps": (len(rows), total, "จำลอง"),
            "settings": (rows[0][1], rows[1][1], "NMK 1.0") if self.config["id"] == "settings" else (),
        }[self.config["id"]]
        for label, value in zip(self.stats, values):
            label.setText(f"{value:,}" if isinstance(value, int) else str(value))

    def combo(self, label, options):
        widget = QtWidgets.QComboBox()
        widget.setAccessibleName(label)
        widget.addItems(options)
        return self.add_control(widget)

    def line(self, label):
        widget = QtWidgets.QLineEdit()
        widget.setAccessibleName(label)
        widget.setPlaceholderText(label)
        widget.setClearButtonEnabled(True)
        return self.add_control(widget)

    def build_controls(self, key):
        if key in {"search", "reports", "healthcare"}:
            self.line("ค้นหาชื่อหรือหมวดหมู่").textChanged.connect(self.set_query)
        if key in {"dashboard","analytics","healthcare"}:
            self.panel.addWidget(ui.chart(self.rows))
        setup = {
            "data_import": self.setup_import, "data_export": self.setup_export,
            "database_manager": self.setup_database, "reports": self.setup_report,
            "maps": self.setup_map, "settings": self.setup_settings,
        }.get(key)
        if setup:
            setup()

    def set_query(self, query):
        self.query = query
        self.refresh()

    def setup_import(self):
        zone = ui.DropZone("ลากไฟล์ CSV, JSON หรือ ZIP มาวางที่นี่")
        zone.files_dropped.connect(self.queue_files)
        self.panel.addWidget(zone)
        self.action("เลือกไฟล์", lambda: self.queue_files(QtWidgets.QFileDialog.getOpenFileNames(
            self,"เลือกไฟล์ตัวอย่าง", "", "Data (*.csv *.json *.zip)")[0]))
        self.action("จำลองการนำเข้า", self.simulate_import, "primary")
        self.action("ล้างรายการ", self.clear_import)

    def queue_files(self, files):
        if files:
            count = sample_data.add_files(self.rows, files)
            self.message(f"เพิ่ม {count} ไฟล์ · ข้าม {len(files) - count} ไฟล์")
            self.refresh()

    def simulate_import(self):
        pending = [row for row in self.rows if row[1] == "รอดำเนินการ"]
        for row in pending:
            row[1] = "สำเร็จ"
        self.imported += len(pending)
        self.message(f"จำลองการนำเข้า {len(pending)} ไฟล์" if pending else "ไม่มีไฟล์รอดำเนินการ")
        self.refresh()

    def clear_import(self):
        self.rows.clear()
        self.imported = 0
        self.refresh()
        self.message("ล้างรายการแล้ว")

    def setup_export(self):
        choice = self.combo("รูปแบบไฟล์", ["CSV","JSON"])
        def export():
            kind=choice.currentText()
            file, _ = QtWidgets.QFileDialog.getSaveFileName(self,"ส่งออกข้อมูลตัวอย่าง",
                f"test-data.{kind.lower()}", f"{kind} (*.{kind.lower()})")
            if not file:
                return
            try:
                sample_data.write_export(file, kind, self.config["columns"], self.rows)
            except OSError as error:
                QtWidgets.QMessageBox.warning(self,"ส่งออกไม่สำเร็จ",str(error))
                return
            self.message(f"ส่งออก {kind} แล้ว")
        self.action("ส่งออกตัวอย่าง", export, "primary")

    def setup_database(self):
        name = self.line("ชื่อฐานข้อมูลจำลอง")
        selected = self.combo("ฐานข้อมูล", [row[0] for row in self.rows])
        def add():
            text = name.text().strip()
            if not text or any(row[0].casefold() == text.casefold() for row in self.rows):
                self.message("กรอกชื่อใหม่ที่ยังไม่มีในรายการ")
                name.setFocus()
                return
            self.rows.append([text,"พร้อมใช้",0])
            selected.addItem(text)
            name.clear()
            self.refresh()
        def remove():
            index = selected.currentIndex()
            if index < 0:
                return
            answer=QtWidgets.QMessageBox.question(self,"ยืนยันการลบ",
                f"ลบ {selected.currentText()} จากรายการตัวอย่าง?", defaultButton=QtWidgets.QMessageBox.StandardButton.No)
            if answer == QtWidgets.QMessageBox.StandardButton.Yes:
                self.rows.pop(index)
                selected.removeItem(index)
                self.refresh()
        self.action("เพิ่มฐานข้อมูล", add, "primary")
        self.action("ลบรายการ", remove, "danger")

    def setup_report(self):
        selected = self.combo("เลือกรายงาน", [row[0] for row in self.rows])
        self.action("เปิดรายละเอียด", lambda: self.message(" · ".join(map(str,self.rows[selected.currentIndex()]))), "primary")

    def setup_map(self):
        image = QtGui.QPixmap(str(ResourceManager.path("assets/backgrounds/sample-map.png")))
        view = QtWidgets.QLabel()
        view.setPixmap(image)
        view.setScaledContents(True)
        view.setMinimumSize(1,160)
        view.setMaximumHeight(190)
        view.setAccessibleName("แผนที่สมมติ")
        self.panel.addWidget(view)
        for row in self.rows:
            self.action(row[0], lambda checked=False, item=row: self.message(" · ".join(map(str,item))))

    def setup_settings(self):
        lang = self.combo("ภาษาที่ต้องการบันทึก", ["ไทย","English"])
        alerts = QtWidgets.QCheckBox("แจ้งเตือน")
        alerts.setChecked(True)
        self.add_control(alerts)
        def save():
            values = ["มืด" if self.theme.mode == "dark" else "สว่าง", lang.currentText(),
                      "เปิด" if alerts.isChecked() else "ปิด"]
            for row, value in zip(self.rows, values):
                row[1:] = [value, "บันทึกในตัวอย่าง"]
            self.refresh()
            self.message("อัปเดตค่าทดลองในตารางแล้ว")
        self.action("บันทึกค่าทดลอง", save, "primary")

def launch(initial=None, config=AppConfig()):
    parser=argparse.ArgumentParser(description="NMK Health UI template demo")
    parser.add_argument("--smoke-test", action="store_true", help="Open every template and exit")
    args=parser.parse_args()
    app = QtWidgets.QApplication(sys.argv[:1])
    app.setApplicationName(config.name)
    app.setOrganizationName(config.organization)
    app.setStyle("Fusion")
    theme = ThemeManager(app, config.mode)
    window = MainWindow(theme,config,initial or "dashboard")
    window.show()
    if args.smoke_test:
        for mode in ("light","dark"):
            theme.set(mode)
            for index in range(window.navigation.count()):
                window.navigation.setCurrentIndex(index)
                app.processEvents()
                assert window.page.table.columnCount() == 3
        window.close()
        return 0
    return app.exec()

