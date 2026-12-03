"""Drag/drop, queue display, progress and a bounded log."""
from datetime import datetime
from ..binding import QtCore, QtGui, QtWidgets, Signal
from ..managers import ResourceManager
from ..ui import DataTable

class FileDropZone(QtWidgets.QFrame):
    files_dropped = Signal(list)
    browse_requested = Signal()

    def __init__(self, text="ลากและวางไฟล์ข้อมูลที่นี่", parent=None):
        super().__init__(parent)
        self.setObjectName("premiumDrop")
        self.setAcceptDrops(True)
        row = QtWidgets.QHBoxLayout(self)
        row.setContentsMargins(12, 4, 12, 4)
        row.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        image = QtWidgets.QLabel()
        image.setPixmap(QtGui.QIcon(str(ResourceManager.path("assets/premium/illustrations/import.svg"))).pixmap(75, 57))
        row.addWidget(image)
        label = QtWidgets.QLabel(text)
        label.setWordWrap(True)
        row.addWidget(label)
        browse = QtWidgets.QPushButton("เลือกไฟล์")
        browse.clicked.connect(self.browse_requested.emit)
        row.addWidget(browse)

    def dragEnterEvent(self, event):
        if any(url.isLocalFile() for url in event.mimeData().urls()):
            event.acceptProposedAction()

    def dropEvent(self, event):
        files = [url.toLocalFile() for url in event.mimeData().urls() if url.isLocalFile()]
        if files:
            self.files_dropped.emit(files)
            event.acceptProposedAction()

class FileQueue(DataTable):
    def __init__(self, parent=None):
        super().__init__(["ไฟล์", "ประเภท", "ขนาด", "สถานะ"])
        if parent is not None:
            self.setParent(parent)
        self.setMinimumHeight(74)
        self.setMaximumHeight(143)
        self.setSelectionMode(QtWidgets.QAbstractItemView.SelectionMode.ExtendedSelection)
        self.setAccessibleName("ไฟล์ที่รอนำเข้า")

    def selected_rows(self):
        return sorted({index.row() for index in self.selectedIndexes()})

class ProgressStrip(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        row = QtWidgets.QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.label = QtWidgets.QLabel("พร้อมเริ่ม")
        self.bar = QtWidgets.QProgressBar()
        self.bar.setRange(0, 100)
        self.bar.setValue(0)
        self.bar.setAccessibleName("ความคืบหน้าการนำเข้า")
        row.addWidget(self.label)
        row.addWidget(self.bar, 1)

    def update_progress(self, value, status):
        self.bar.setValue(max(0, min(100, value)))
        self.label.setText(status)

class LogConsole(QtWidgets.QPlainTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("console")
        self.setReadOnly(True)
        self.setMaximumBlockCount(400)
        self.setMinimumHeight(85)
        self.setAccessibleName("บันทึกผลการทำงาน")

    def write(self, text, level="INFO"):
        self.appendPlainText(f"[{datetime.now():%H:%M:%S}] [{level}] {text}")


