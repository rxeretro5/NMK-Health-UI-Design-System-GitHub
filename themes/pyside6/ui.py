"""Qt building blocks shared by both Python bindings."""
from .binding import QtCore, QtGui, QtSvg, QtWidgets, Signal

def button(label, handler, tone="outline", icon=None):
    widget = QtWidgets.QPushButton(label)
    widget.setProperty("tone", tone)
    widget.clicked.connect(handler)
    if icon is not None:
        widget.setIcon(icon)
    return widget

def status(label, kind="success"):
    widget = QtWidgets.QLabel(label)
    widget.setProperty("kind", kind)
    widget.setWordWrap(True)
    return widget

def card(name="card"):
    widget = QtWidgets.QFrame()
    widget.setObjectName(name)
    layout = QtWidgets.QVBoxLayout(widget)
    layout.setContentsMargins(14, 12, 14, 12)
    return widget, layout

class Banner(QtWidgets.QWidget):
    def __init__(self, source, title, description):
        super().__init__()
        self.setMinimumHeight(126)
        self.art = QtSvg.QSvgRenderer(str(source), self)
        wrapper = QtWidgets.QVBoxLayout(self)
        wrapper.setContentsMargins(24, 14, 24, 14)
        self.row = QtWidgets.QHBoxLayout()
        self.row.addStretch()
        wrapper.addLayout(self.row)
        text = QtWidgets.QLabel(title)
        text.setObjectName("headerTitle")
        text.setWordWrap(True)
        wrapper.addWidget(text)
        sub = QtWidgets.QLabel(description)
        sub.setObjectName("headerDescription")
        sub.setWordWrap(True)
        wrapper.addWidget(sub)

    def paintEvent(self, _event):
        painter = QtGui.QPainter(self)
        painter.fillRect(self.rect(), QtGui.QColor("#064a54"))
        self.art.render(painter, QtCore.QRectF(self.rect()))
        shade = QtGui.QLinearGradient(0, 0, self.width(), 0)
        shade.setColorAt(0.0, QtGui.QColor("#083642"))
        shade.setColorAt(0.55, QtGui.QColor("#C0083642"))
        shade.setColorAt(1.0, QtGui.QColor("#00083642"))
        painter.fillRect(self.rect(), shade)

class DropZone(QtWidgets.QFrame):
    files_dropped = Signal(list)

    def __init__(self, label="ลากไฟล์มาวางที่นี่"):
        super().__init__()
        self.setObjectName("dropzone")
        self.setAcceptDrops(True)
        layout = QtWidgets.QVBoxLayout(self)
        widget = QtWidgets.QLabel(label)
        widget.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        widget.setWordWrap(True)
        layout.addWidget(widget)
        self.setMinimumHeight(68)

    def dragEnterEvent(self, event):
        if any(url.isLocalFile() for url in event.mimeData().urls()):
            event.acceptProposedAction()

    def dropEvent(self, event):
        files = [url.toLocalFile() for url in event.mimeData().urls() if url.isLocalFile()]
        if files:
            self.files_dropped.emit(files)
            event.acceptProposedAction()

class DataTable(QtWidgets.QTableWidget):
    def __init__(self, columns):
        super().__init__(0, len(columns))
        self.setHorizontalHeaderLabels(columns)
        self.setAlternatingRowColors(True)
        self.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        self.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.ResizeMode.Stretch)
        self.verticalHeader().hide()
        self.setMinimumHeight(170)

    def set_rows(self, rows):
        self.setRowCount(len(rows))
        for y, row in enumerate(rows):
            for x, value in enumerate(row):
                text = f"{value:,}" if isinstance(value, int) else str(value)
                self.setItem(y, x, QtWidgets.QTableWidgetItem(text))

def log_console():
    widget = QtWidgets.QPlainTextEdit()
    widget.setObjectName("console")
    widget.setReadOnly(True)
    widget.setMaximumBlockCount(150)
    widget.setMaximumHeight(115)
    widget.setAccessibleName("ผลการทำงาน / Log")
    return widget

def chart(rows):
    widget = QtWidgets.QWidget()
    grid = QtWidgets.QGridLayout(widget)
    top = max([1] + [row[2] for row in rows])
    for line, row in enumerate(rows):
        name = QtWidgets.QLabel(str(row[0]))
        bar = QtWidgets.QProgressBar()
        bar.setRange(0, top)
        bar.setValue(row[2])
        bar.setTextVisible(False)
        bar.setAccessibleName(f"{row[0]} {row[2]}")
        grid.addWidget(name, line, 0)
        grid.addWidget(bar, line, 1)
        grid.addWidget(QtWidgets.QLabel(str(row[2])), line, 2)
    grid.setColumnStretch(1, 1)
    return widget

