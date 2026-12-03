"""Demo: one existing SQLite service and handler, two UI presentations."""
from argparse import ArgumentParser
from pathlib import Path
import sqlite3
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

class ExistingRepository:
    def __init__(self, database):
        self.connection = sqlite3.connect(database)
        self.connection.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
        self.connection.commit()

    def insert_title(self, title):
        with self.connection:
            self.connection.execute("INSERT INTO notes (title) VALUES (?)", (title,))

    def titles(self):
        return [row[0] for row in self.connection.execute("SELECT title FROM notes ORDER BY id")]

class ExistingController:
    def __init__(self, repository):
        self.repository = repository

    def on_save(self):
        title = self.title_field.text().strip()
        if not title:
            self.status_widget.setText("กรุณากรอกชื่อ")
            return
        self.repository.insert_title(title)
        self.status_widget.setText(f"บันทึกแล้ว {len(self.repository.titles())} รายการ")
        self.title_field.clear()

def populate(root, controller, premium):
    from themes.pyside6.binding import QtWidgets
    from themes.pyside6.premium import ActionButton, ApplicationHeader, StatusFooter

    layout = QtWidgets.QVBoxLayout(root)
    if premium:
        layout.addWidget(ApplicationHeader("ทะเบียนตัวอย่าง", "ใช้ handler และ SQLite service เดิม"))
    controller.title_field = QtWidgets.QLineEdit()
    controller.title_field.setPlaceholderText("ชื่อรายการตัวอย่าง")
    controller.title_field.setAccessibleName("ชื่อรายการตัวอย่าง")
    layout.addWidget(controller.title_field)
    footer = StatusFooter("พร้อมใช้งาน") if premium else None
    controller.status_widget = footer.status if footer else QtWidgets.QLabel("พร้อมใช้งาน")
    save = ActionButton("บันทึก", tone="primary") if premium else QtWidgets.QPushButton("บันทึก")
    save.clicked.connect(controller.on_save)
    controller.title_field.returnPressed.connect(controller.on_save)
    layout.addWidget(save)
    layout.addWidget(footer if footer else controller.status_widget)
    return save

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--legacy",action="store_true")
    parser.add_argument("--smoke-test",action="store_true")
    args = parser.parse_args()
    from themes.pyside6.binding import QtWidgets
    from themes.pyside6.premium.theme import PresetTheme

    app = QtWidgets.QApplication([])
    with tempfile.TemporaryDirectory(prefix="nmk-migration-") as folder:
        repository = ExistingRepository(Path(folder)/"sample.sqlite")
        try:
            window = QtWidgets.QWidget()
            window.setWindowTitle("NMK · Python UI migration")
            window.resize(650, 290)
            if not args.legacy:
                app.setStyle("Fusion")
                theme = PresetTheme(app)
            controller = ExistingController(repository)
            button = populate(window, controller, not args.legacy)
            window.show()
            if args.smoke_test:
                button.click()
                assert not repository.titles()
                controller.title_field.setText("รายการจำลอง")
                button.click()
                assert repository.titles() == ["รายการจำลอง"]
                assert controller.title_field.text() == ""
                window.close()
                return 0
            return app.exec()
        finally:
            repository.connection.close()

if __name__ == "__main__":
    raise SystemExit(main())

