# NMK Health UI Design System V1.1

1. แตก ZIP ทั้งชุด แล้วเปิด [index.html](index.html) หรือดับเบิลคลิก `OPEN_SHOWCASE.bat`
2. เปิด [Premium Desktop Template](templates/premium_desktop/index.html) เพื่อทดลองหน้า Import จากไฟล์บนเครื่อง
3. อ่าน [คู่มือภาษาไทย V1.1](documentation/v1.1-th.html) ก่อนใช้กับโปรแกรม Python หรือเว็บของคุณ

| งาน | เริ่มที่ |
| --- | --- |
| เปิด PySide6 Premium | `RUN_PREMIUM_DEMO.bat` หรือ `templates/premium_desktop/main.py` |
| ค้นหาและคัดลอกคอมโพเนนต์ | [คลัง Premium Components](index.html#premium-library) และ [Python API](components/PREMIUM.md) |
| เปลี่ยนโทนสี | `themes/presets/` มี 6 Presets ชุดละ Light/Dark |
| ปรับค่าธีมเอง | [Design Token Editor](showcase/tools/token-editor.html) |
| ส่งออก Assets ที่เลือก | [Asset Pack Exporter](showcase/tools/asset-exporter.html) |
| ปรับ UI แอปเดิม | `examples/legacy_migration.py` |
| ทดสอบความเข้ากันได้ | [QA_REPORT.md](QA_REPORT.md) |
| ใช้ฐานเดิม | [คู่มือพื้นฐาน V1.0](documentation/guide-th.html) และ `RUN_UI_DEMO.bat` |

เดโม Premium ใช้ข้อมูลจำลอง การเลือกฐานข้อมูลใช้เพื่อแสดงพาธหรือชื่อไฟล์ การทดลองนำเข้าไม่เขียนฐานข้อมูล Windows Desktop ต้องมี Framework ตามที่ระบุในคู่มือ

