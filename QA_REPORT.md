# QA_REPORT · NMK Health UI V1.1

## Final Runtime Validation · 2 ธันวาคม 2569

**สถานะ Desktop ยังรอตรวจ Runtime** การทดสอบบน Windows 11 build 26300 ไปถึงตัวเรียกโปรแกรมและขั้นนำเข้าโมดูล แต่ PySide6, PyQt6 และ CustomTkinter ยังติดตั้งไม่ได้ สภาพแวดล้อมที่อ่านได้รายงานจอ 1920×1080 และ Scaling 100% รอบนี้ไม่มีการเปลี่ยนการตั้งค่าจอหรือเครือข่าย

| งาน | ผลที่ตรวจจริง |
| --- | --- |
| สำรอง V1.1 | สำรองไฟล์งาน 357 ไฟล์ก่อนแก้ และเปิด ZIP ตรวจ CRC ครบ SHA-256 `45e531cb23866644004d72669c04ea4246554d4ff1364d8486b071d3a47f4a2b` |
| ตรวจฐาน V1.0 | เทียบไฟล์ต้นทาง 284 ไฟล์กับ ZIP เดิมตรงกันทุกไบต์ และยืนยันไฟล์ที่สืบทอดมาใน V1.1 อีก 196 ไฟล์ตรงกัน |
| Virtual Environment | Python 3.12.16, Windows AMD64, pip 26.2.2; ยืนยันว่าเป็น venv และ pip ใช้สภาพแวดล้อมแยก |
| เชื่อมต่อ PyPI | การแก้ชื่อ `pypi.org` และ `files.pythonhosted.org` ล้มเหลวด้วย `getaddrinfo 11001` ทั้งสองโดเมน; คำสั่ง `pip install` ของ PySide6, PyQt6 และ CustomTkinter ออกด้วยรหัส 1 ทุกชุด ไม่พบ wheel ในตำแหน่งที่ตรวจ |
| ตัวเรียก Windows | เปิดจาก `RUN_PREMIUM_DEMO.bat` ผ่าน venv ของการทดสอบและได้ `ModuleNotFoundError: PySide6` ก่อนสร้างหน้าต่าง หลังแก้ launcher คืน exit 1 ตามที่ทดสอบซ้ำ |
| หน้าต่างและ Qt Components | **ค้าง** ทั้ง 10 คลาส, 6 Presets สองโหมด, native file picker, Drag and Drop, File Queue, Progress, Log Console และจำลองนำเข้าใน Qt รวมถึงภาพหน้าต่างจริงทั้งสองโหมด |
| ทดสอบอีกสอง Framework | การทดสอบ PyQt6 ผ่าน binding adapter และการทดสอบ CustomTkinter หยุดที่ `ModuleNotFoundError` ในแต่ละชุด |
| จอและ High DPI | **ค้างสำหรับ Qt/CustomTkinter** ที่ 1280×720, 1366×768, 1920×1080 และ Windows Scaling 100%, 125%, 150% ผลอ้างอิงจาก Chromium ตรวจครบ 18 กรณีจากสามขนาด สาม DPR และสองโหมด ไม่มีการล้นแนวนอนที่ตรวจได้ |
| เว็บออฟไลน์ | Chromium ผ่านการเลือกไฟล์ชื่อไทย คัดรายการซ้ำและชนิดไม่รองรับ อัปเดตคิวและ Progress 100% ลบรายการ ค้นหาคอมโพเนนต์ และทดสอบตัวส่งออก |
| Asset Pack ในโครงการแยก | เปิด ZIP 163 ไฟล์และตรวจ CRC กับไบต์ต้นฉบับ แตกในไดเรกทอรีแยก โหลด CSS, ลายคลื่น และ SVG จากพาธสัมพัทธ์ทั้ง Light/Dark; ใช้ token loader และ ImportQueue ของ Python จากไฟล์ที่แตกจริง เดโม Desktop ที่แตกไปหยุดที่ `ModuleNotFoundError: PySide6` เช่นกัน |
| ตัวอย่างย้าย UI | รัน controller เดิมกับ SQLite จริงแบบชั่วคราว ใช้ UI doubles ตรวจค่าว่าง ข้อความไทย และการล้างช่องหลังบันทึก การเชื่อม Qt Widgets กับ signal เดิมยังค้าง Runtime |
| Tkinter | เปิดหน้าต่างจริงและผ่านการทดสอบค้นหาภาษาไทยกับสลับธีมด้วย Tcl/Tk ของเครื่อง |
| ภาพเปรียบเทียบ | ภาพ Chromium สองโหมดที่ 1366×768 แสดงแถบหัว แนวภูเขาและอาคาร แถบฐานข้อมูล KPI คิวและ Log ตามลำดับเดียวกับตัวอย่าง F43 ขนาดตัวอักษร ระยะห่าง และการวาดแบบ native Qt ยังยืนยันจากภาพนี้ไม่ได้ |

หลักฐานอยู่ใน [documentation/qa-runtime/](documentation/qa-runtime/) โดย `web-preview-light.png` และ `web-preview-dark.png` เป็นภาพเว็บอ้างอิง รายการ `browser-scale-matrix.json` ระบุขนาดเป้าหมาย ขนาด CSS และ DPR ของแต่ละรอบ

## ข้อผิดพลาดที่พบและผลแก้ไข

| จุด | ก่อนแก้ | หลังแก้ |
| --- | --- | --- |
| Launcher | Python จบด้วยข้อผิดพลาด แต่ batch จบด้วยรหัส 0 หลัง `pause` | รองรับ venv ที่ activate ไว้หากไม่มี `.venv` ของโครงการ และคืน exit code ของ Python ทดสอบเส้นทางล้มเหลวได้ exit 1 |
| ค่าเริ่มต้น Token Editor | Editor ใช้ Segoe UI และสร้างชุด fallback เอง ต่างจากค่าเริ่มต้น Noto Sans Thai และ font stack กลาง | Editor อ่านฟอนต์และค่าขนาดจาก Tokens กลาง โดยคง fallback และสัดส่วนมุมโค้งใน JSON; ทดสอบดาวน์โหลดค่าเริ่มต้นและแก้ค่าแล้ว |

## ความสอดคล้องของ Editor และธีม

ตรวจ semantic colors ของ Live Preview และไฟล์ JSON/CSS เทียบกับ Presets หลักครบ 6 ชุด ทั้งสองโหมด ตรวจสีปุ่มหลักใน QSS ที่ดาวน์โหลดและ QSS หลักด้วย ขอบเขต QSS ที่ส่งออกคือ **โหมดเดียวและกฎพื้นฐาน** สำหรับ QWidget, QPushButton, QLineEdit, QComboBox และการ์ดบางรายการ ส่วนกฎ Log Console, KPI, Tabs, Progress และ Drop Zone อยู่ใน QSS หลัก ตัวจัดการธีมยังเป็นผู้ใช้ QPalette และเปลี่ยนโหมด ฟอนต์ fallback บนเว็บกับ Qt ใช้กลไกต่างกัน ขนาด QSS ควรตรวจร่วมกับ Layout และ Display Scaling ในแอปจริง ยังไม่มีผลรัน QSS ที่ดาวน์โหลดกับ Qt ในรอบนี้

## ตรวจซ้ำเมื่อมี Dependencies

หลังติดตั้งจากไฟล์ `requirements-pyside6.txt`, `requirements-pyqt6.txt` และ `requirements-customtkinter.txt` ใน venv ของงาน ให้เปิด `RUN_PREMIUM_DEMO.bat` และรัน `python tests/qt_v11_smoke.py` แยกครั้งสำหรับ PySide6 และ PyQt6 โดยตั้ง `NMK_QT_BINDING=PyQt6` ในรอบ PyQt6 จากนั้นรัน `python themes/customtkinter/demo.py --smoke-test` และ `python examples/legacy_migration.py --smoke-test` ทั้งแบบเดิม (`--legacy`) และ Premium เปรียบเทียบภาพหน้าต่างจริงที่ขนาดและ scaling ที่ระบุ แล้วเปิดเดโมจาก Asset Pack ที่แตกในโครงการแยกอีกครั้ง

คำสั่ง regression ที่รันได้ในรอบนี้ ได้แก่ `python tests/validate.py`, `python tests/test_v11.py <asset-pack.zip>` และ `node tests/browser-v11.cjs <qa-output>`

