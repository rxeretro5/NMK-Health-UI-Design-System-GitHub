"""Apply a preset to a Qt application without changing the legacy ThemeManager."""
from pathlib import Path
import json
import re

from ..binding import QtCore, QtGui, Signal
from ..managers import ThemeManager
from design_tokens.colors import colors

ROOT = Path(__file__).resolve().parents[3]
BOOK = json.loads((ROOT / "design_tokens/presets.json").read_text(encoding="utf-8"))
RULES = (ROOT / "themes/pyside6/premium/rules.qss.in").read_text(encoding="utf-8")
BASE = (ROOT / "themes/pyside6/theme.qss.in").read_text(encoding="utf-8")

def stylesheet(mode, preset):
    palette = colors(mode)
    palette.update(BOOK[preset]["modes"][mode])
    return palette, re.sub(r"@([a-zA-Z]+)@", lambda match: palette[match[1]], BASE + "\n" + RULES)

class PresetTheme(QtCore.QObject):
    changed = Signal(str)

    def __init__(self, app, mode="light", preset="healthcare-emerald"):
        super().__init__(app)
        self.app = app
        self.base = ThemeManager(app, mode)
        self.set(mode, preset)

    def set(self, mode, preset=None):
        preset = preset or getattr(self, "preset", "healthcare-emerald")
        palette, qss = stylesheet(mode, preset)
        self.preset, self.mode, self.palette = preset, mode, palette
        self.base.set(mode)
        qt_palette = self.app.palette()
        roles = {"Window":"background","WindowText":"textPrimary","Base":"surface","Text":"textPrimary",
                 "Button":"surface","Highlight":"selection","HighlightedText":"textPrimary","Link":"accent"}
        for role, token in roles.items():
            qt_palette.setColor(getattr(QtGui.QPalette.ColorRole, role), QtGui.QColor(palette[token]))
        self.app.setPalette(qt_palette)
        self.app.setStyleSheet(qss)
        self.changed.emit(mode)

    def toggle(self):
        self.set("dark" if self.mode == "light" else "light")



