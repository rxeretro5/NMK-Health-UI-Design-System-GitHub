"""Run with a Windows Qt installation. Use NMK_QT_BINDING=PyQt6 for PyQt6."""
import tempfile
from pathlib import Path
import sys
import os

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from themes.pyside6.binding import QtCore, QtWidgets
from themes.pyside6.premium.theme import BOOK, PresetTheme
from themes.pyside6.premium.window import PremiumWindow

def main():
    app = QtWidgets.QApplication([])
    app.setStyle("Fusion")
    theme = PresetTheme(app)
    window = PremiumWindow(theme)
    window.show()
    sizes = [(1280,720),(1366,768),(1920,1080),(690,490)]
    for size in sizes:
        for mode in ("light","dark"):
            window.resize(*size)
            theme.set(mode)
            app.processEvents()
            assert window.size()==QtCore.QSize(*size)
            assert window.log.isVisible()
            assert window.centralWidget().horizontalScrollBar().maximum()==0
    for choice in BOOK:
        for mode in ("dark","light"):
            theme.set(mode,choice)
            assert theme.preset==choice and theme.mode==mode
    with tempfile.TemporaryDirectory() as folder:
        file=Path(folder)/"ไฟล์ทดสอบ.zip"
        file.write_bytes(b"demo")
        window.add_paths([file,file])
        assert window.table.rowCount()==1
        window.run_button.click()
        loop=QtCore.QEventLoop()
        QtCore.QTimer.singleShot(450,loop.quit)
        loop.exec()
        assert window.progress.bar.value()==100
        assert "จำลองเสร็จ" in window.log.toPlainText()
    print("Qt premium runtime passed", os.environ.get("NMK_QT_BINDING","PySide6"),
          "DPR", window.devicePixelRatioF())

if __name__=="__main__":
    main()

