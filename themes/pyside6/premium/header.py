"""Scalable artwork behind a live title and native controls."""
from ..binding import QtCore, QtGui, QtSvg, QtWidgets
from ..managers import ResourceManager

class ApplicationHeader(QtWidgets.QWidget):
    def __init__(self, title, subtitle, actions=(), *, background="assets/premium/backgrounds/healthcare.svg",
                 logo="brand/logos/symbol.svg", parent=None):
        super().__init__(parent)
        self.setObjectName("premiumHeader")
        self.setMinimumHeight(100)
        self.art = QtSvg.QSvgRenderer(str(ResourceManager.path(background)), self)
        self.art.setAspectRatioMode(QtCore.Qt.AspectRatioMode.IgnoreAspectRatio)
        self.grid = QtWidgets.QGridLayout(self)
        self.grid.setContentsMargins(20, 10, 16, 10)
        self.grid.setSpacing(12)
        row = QtWidgets.QHBoxLayout()
        self.grid.addLayout(row, 0, 0)
        self.grid.setColumnStretch(0, 1)
        mark = QtWidgets.QLabel()
        mark.setPixmap(QtGui.QIcon(str(ResourceManager.path(logo))).pixmap(64, 64))
        row.addWidget(mark)
        stack = QtWidgets.QVBoxLayout()
        stack.setAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.title = QtWidgets.QLabel(title)
        self.title.setObjectName("premiumTitle")
        self.title.setWordWrap(True)
        self.subtitle = QtWidgets.QLabel(subtitle)
        self.subtitle.setObjectName("premiumSubtitle")
        self.subtitle.setWordWrap(True)
        stack.addWidget(self.title)
        stack.addWidget(self.subtitle)
        row.addLayout(stack, 1)
        self.action_bar = QtWidgets.QWidget()
        control_row = QtWidgets.QHBoxLayout(self.action_bar)
        control_row.setContentsMargins(0, 0, 0, 0)
        control_row.setSpacing(7)
        for button in actions:
            button.setProperty("headerAction", True)
            control_row.addWidget(button)
        if actions:
            self.grid.addWidget(self.action_bar, 0, 1)
        else:
            self.action_bar.hide()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.action_bar.isHidden():
            return
        compact = event.size().width() < 915
        if compact != (event.oldSize().width() < 915):
            self.grid.removeWidget(self.action_bar)
            if compact:
                self.grid.addWidget(self.action_bar, 1, 0, 1, 2,
                                    QtCore.Qt.AlignmentFlag.AlignLeft)
            else:
                self.grid.addWidget(self.action_bar, 0, 1)

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.fillRect(self.rect(), QtGui.QColor("#07515D"))
        self.art.render(painter, QtCore.QRectF(self.rect()))

