"""Portable resource paths, SVG recoloring and Qt theme settings."""
from pathlib import Path
from .binding import QtCore, QtGui, QtSvg, Signal
from design_tokens.colors import TOKENS, colors

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

class ResourceManager:
    @staticmethod
    def path(relative):
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise FileNotFoundError(relative)
        return path

class IconManager:
    def __init__(self):
        self._cache = {}

    def get(self, name, color):
        key = (name, color)
        if key not in self._cache:
            file = ResourceManager.path(f"assets/icons/{name}.svg")
            source = file.read_text(encoding="utf-8").replace("currentColor", color)
            renderer = QtSvg.QSvgRenderer(QtCore.QByteArray(source.encode("utf-8")))
            icon = QtGui.QIcon()
            for size in (16, 20, 24, 32, 48, 64, 96):
                image = QtGui.QPixmap(size, size)
                image.fill(QtCore.Qt.GlobalColor.transparent)
                painter = QtGui.QPainter(image)
                renderer.render(painter)
                painter.end()
                icon.addPixmap(image)
            self._cache[key] = icon
        return self._cache[key]

class ThemeManager(QtCore.QObject):
    changed = Signal(str)

    def __init__(self, app, mode="light"):
        super().__init__(app)
        self.app = app
        self.set(mode)

    def set(self, mode):
        if mode not in TOKENS["modes"]:
            raise ValueError(f"Unknown theme: {mode}")
        self.mode = mode
        self.palette = colors(mode)
        palette = QtGui.QPalette()
        roles = {"Window":"background","WindowText":"textPrimary","Base":"surface","AlternateBase":"surfaceTint",
                 "Text":"textPrimary","Button":"surface","ButtonText":"textPrimary","Highlight":"selection",
                 "HighlightedText":"textPrimary","ToolTipBase":"surface","ToolTipText":"textPrimary",
                 "Link":"accent","PlaceholderText":"textMuted"}
        for role, name in roles.items():
            palette.setColor(getattr(QtGui.QPalette.ColorRole, role), QtGui.QColor(self.palette[name]))
        self.app.setPalette(palette)
        self.app.setStyleSheet((HERE / (mode + ".qss")).read_text(encoding="utf-8"))
        self.changed.emit(mode)

    def toggle(self):
        self.set("dark" if self.mode == "light" else "light")

