from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from themes.pyside6.binding import QtWidgets
    from themes.pyside6.premium.theme import PresetTheme
    from themes.pyside6.premium.window import PremiumWindow
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle("Fusion")
    theme = PresetTheme(app)
    window = PremiumWindow(theme)
    window.show()
    raise SystemExit(app.exec())

