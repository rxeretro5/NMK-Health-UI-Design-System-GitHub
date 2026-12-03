# Premium Qt components

ตั้งค่า QApplication และเรียก `PresetTheme(app)` ก่อนสร้าง Widget ชุดนี้ใช้ `themes.pyside6.binding` ร่วมกับ V1.0 เพื่อเลือก binding และใช้ `IconManager` สำหรับย้อมสีไอคอน โค้ดในแต่ละหน้าลิงก์จาก `index.html#premium-library` รวมทั้งตัวอย่างต่อสัญญาณเดิมที่ `examples/legacy_migration.py`

| คลาส | โมดูล | วิธีใช้ |
| --- | --- | --- |
| ActionButton | chrome | ปุ่มคำสั่ง |
| ApplicationHeader | header | หัวหน้าต่าง |
| DatabasePathBar | chrome | แถบพาธฐานข้อมูล |
| NavigationTabs | chrome | แท็บนำทาง |
| KpiCard | chrome | การ์ดตัวชี้วัด |
| FileDropZone | files | พื้นที่วางไฟล์ |
| FileQueue | files | ตารางคิวไฟล์ |
| ProgressStrip | files | แถบความคืบหน้า |
| LogConsole | files | คอนโซลบันทึก |
| StatusFooter | chrome | แถบสถานะและปุ่มท้าย |

```python
from themes.pyside6.binding import QtWidgets
from themes.pyside6.premium import ActionButton, LogConsole, StatusFooter
from themes.pyside6.premium.theme import PresetTheme

app = QtWidgets.QApplication([])
theme = PresetTheme(app, mode="light", preset="modern-teal")
console = LogConsole()
save = ActionButton("ทดสอบ", tone="primary")
save.clicked.connect(lambda: console.write("กดปุ่มแล้ว"))
root = QtWidgets.QWidget()
layout = QtWidgets.QVBoxLayout(root)
layout.addWidget(console)
layout.addWidget(StatusFooter("พร้อมใช้", [save]))
root.show()
app.exec()
```

เมื่อนำไปใช้ในโปรเจกต์อื่น ให้คงพาธของ `themes`, `design_tokens`, `brand` และ `assets` จากรากโปรเจกต์ หรือเลือกแพ็ก Component ใน Asset Pack Exporter หากส่งไอคอนเพิ่มเติมที่ไม่ได้อยู่ในแพ็ก ให้เลือกชื่อไอคอนให้ตรงกับที่เรียกจากโค้ด

