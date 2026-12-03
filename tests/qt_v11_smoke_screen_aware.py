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
    app.processEvents()
    for size in sizes:
        for mode in ("light", "dark"):
            theme.set(mode)
            app.processEvents()
            screen = window.windowHandle().screen()
            available = screen.availableGeometry()
            margins = window.windowHandle().frameMargins()
            usable_w = available.width() - margins.left() - margins.right()
            usable_h = available.height() - margins.top() - margins.bottom()
            target = QtCore.QSize(min(size[0], usable_w), min(size[1], usable_h))
            assert target.width() >= window.minimumWidth() and target.height() >= window.minimumHeight(), (
                f"Screen {screen.name()} is too small for the minimum window: {target.width()}x{target.height()}"
            )
            window.resize(target)
            app.processEvents()
            # QWidget.move() positions the outer frame of a top-level window.
            window.move(available.x() + (available.width() - window.frameGeometry().width()) // 2,
                        available.y() + (available.height() - window.frameGeometry().height()) // 2)
            app.processEvents()
            actual = window.size()
            print(f"{mode}: requested={size[0]}x{size[1]}, "
                  f"target={target.width()}x{target.height()}, "
                  f"actual={actual.width()}x{actual.height()}, "
                  f"screen={screen.name()}, DPR={window.devicePixelRatioF()}", flush=True)
            if target != QtCore.QSize(*size):
                print("  ADAPTED: exact requested size not tested (screen work-area limit)", flush=True)
            assert actual == target, f"Unexpected window size: expected {target}, got {actual}"
            assert window.log.isVisible(), f"Log widget not visible at {target} ({mode})"
            assert window.centralWidget().horizontalScrollBar().maximum() == 0, (
                f"Horizontal overflow at {target} ({mode})"
            )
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
    print("Qt premium runtime passed (screen-aware sizes)", os.environ.get("NMK_QT_BINDING","PySide6"),
          "DPR", window.devicePixelRatioF())

if __name__=="__main__":
    main()

