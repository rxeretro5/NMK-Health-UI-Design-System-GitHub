"""Launch the PySide6 Database Management template."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from themes.pyside6.main_window import launch
    raise SystemExit(launch("database_manager"))
