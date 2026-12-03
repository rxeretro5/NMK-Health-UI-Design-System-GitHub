"""Native widgets used by the premium desktop shell."""
from ..binding import QtCore, QtGui, QtWidgets, Signal
from ..managers import IconManager

class ActionButton(QtWidgets.QPushButton):
    def __init__(self, text, icon=None, tone="outline", parent=None):
        super().__init__(text, parent)
        self.setProperty("tone", tone)
        self.icon_name = icon
        self.setIconSize(QtCore.QSize(21, 21))

    def recolor(self, icons: IconManager, color):
        if self.icon_name:
            self.setIcon(icons.get(self.icon_name, color))

class KpiCard(QtWidgets.QFrame):
    def __init__(self, label, value="—", icon=None, parent=None):
        super().__init__(parent)
        self.setObjectName("premiumKpi")
        self.icon_name = icon
        row = QtWidgets.QHBoxLayout(self)
        row.setContentsMargins(10, 5, 10, 5)
        self.symbol = QtWidgets.QLabel()
        if icon:
            row.addWidget(self.symbol)
        column = QtWidgets.QVBoxLayout()
        column.setSpacing(0)
        column.addWidget(QtWidgets.QLabel(label))
        self.value = QtWidgets.QLabel(str(value))
        self.value.setProperty("kind", "kpiValue")
        column.addWidget(self.value)
        row.addLayout(column)
        row.addStretch()

    def set_value(self, value):
        self.value.setText(str(value))

    def recolor(self, icons, color):
        if self.icon_name:
            self.symbol.setPixmap(icons.get(self.icon_name, color).pixmap(24, 24))

class DatabasePathBar(QtWidgets.QFrame):
    copy_requested = Signal(str)

    def __init__(self, path="", parent=None):
        super().__init__(parent)
        self.setObjectName("premiumPath")
        row = QtWidgets.QHBoxLayout(self)
        row.setContentsMargins(10, 5, 10, 5)
        row.addWidget(QtWidgets.QLabel("ฐานข้อมูล"))
        self.path = QtWidgets.QLineEdit()
        self.path.setReadOnly(True)
        self.path.setAccessibleName("ตำแหน่งฐานข้อมูล")
        row.addWidget(self.path, 1)
        self.copy_button = ActionButton("คัดลอก", "general/copy")
        self.copy_button.clicked.connect(self.copy_path)
        row.addWidget(self.copy_button)
        self.set_path(path)

    def set_path(self, path):
        self.path.setText(str(path))
        self.path.setToolTip(str(path))
        self.path.setCursorPosition(0)
        self.copy_button.setEnabled(bool(path))

    def copy_path(self):
        value = self.path.text()
        if value:
            QtWidgets.QApplication.clipboard().setText(value)
            self.copy_requested.emit(value)

class NavigationTabs(QtWidgets.QTabBar):
    def __init__(self, labels, parent=None):
        super().__init__(parent)
        self.setObjectName("premiumTabs")
        self.setAccessibleName("เมนูโปรแกรม")
        self.setElideMode(QtCore.Qt.TextElideMode.ElideNone)
        self.setUsesScrollButtons(True)
        self.setExpanding(False)
        for label in labels:
            self.addTab(label)

class StatusFooter(QtWidgets.QFrame):
    def __init__(self, text="พร้อมใช้งาน", actions=(), parent=None):
        super().__init__(parent)
        self.setObjectName("premiumFooter")
        row = QtWidgets.QHBoxLayout(self)
        row.setContentsMargins(7, 4, 7, 4)
        self.status = QtWidgets.QLabel(text)
        self.status.setWordWrap(True)
        row.addWidget(self.status, 1)
        for action in actions:
            row.addWidget(action)

    def set_status(self, text):
        self.status.setText(text)


