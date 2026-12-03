"""Qt binding adapter. Select PyQt6 before this module is imported."""
import os

BINDING = os.environ.get("NMK_QT_BINDING", "PySide6")
if BINDING == "PyQt6":
    from PyQt6 import QtCore, QtGui, QtSvg, QtWidgets
    Signal = QtCore.pyqtSignal
elif BINDING == "PySide6":
    from PySide6 import QtCore, QtGui, QtSvg, QtWidgets
    Signal = QtCore.Signal
else:
    raise ValueError(f"Unknown Qt binding: {BINDING}")

