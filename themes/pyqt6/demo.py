"""Launch the same Qt Widgets demo with Riverbank's PyQt6 binding."""
from pathlib import Path
import os
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    os.environ["NMK_QT_BINDING"] = "PyQt6"
    from themes.pyside6.main_window import launch
    raise SystemExit(launch())

