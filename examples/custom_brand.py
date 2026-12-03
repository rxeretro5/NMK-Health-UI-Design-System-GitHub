from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from themes.pyside6.main_window import AppConfig, launch
    config = AppConfig(name="Community Data Review", organization="NMK", mode="dark")
    raise SystemExit(launch("search", config))

