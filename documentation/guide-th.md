# NMK Health UI Design System

คู่มือเริ่มต้นภาษาไทยสำหรับ Windows 11

เปิด [Showcase](../index.html) หรืออ่าน [PDF](guide-th.pdf)

## 01 / เริ่มใช้งาน

![ตัวอย่างภาพหัวโปรแกรมสุขภาพ](../assets/backgrounds/healthcare-header.svg)

### 1. Design System คืออะไร

Design System คือมาตรฐานที่รวมกติกาและไฟล์ใช้งานจริง เมื่อกำหนดสี ปุ่ม ระยะห่าง และสถานะไว้ตรงกลาง การสร้างหน้าถัดไปจะใช้กติกาเดียวกันได้ เช่น ปุ่มหลักใช้ primary คู่กับ onPrimary ส่วนปุ่มลบใช้ danger คู่กับ onDanger

### 2. UI Assets คืออะไร

UI Assets คือชิ้นส่วนพร้อมใช้ เช่น โลโก้ SVG ไอคอน Windows ภาพหัวโปรแกรม และภาพเมื่อยังไม่มีข้อมูล ส่วน Component คือชิ้นส่วน UI ที่รวมหน้าตากับพฤติกรรม เช่น กล่องวางไฟล์ที่รับทั้งการลากไฟล์และการเลือกไฟล์ด้วยคีย์บอร์ด

### 3. รู้จักโครงสร้างโฟลเดอร์

index.html คือหน้าเปิดชุดออกแบบ ส่วน README.md, PROJECT_PROGRESS.md และ QA_REPORT.md เป็นข้อมูลเริ่มต้นและหลักฐานทดสอบ<br><b>brand/</b> โลโก้และ ICO • <b>assets/</b> ไอคอน ภาพพื้นหลัง และภาพประกอบ<br><b>design_tokens/</b> สีและขนาด • <b>components/</b> รูปแบบและสถานะ • <b>themes/</b> ธีมแต่ละ Framework<br><b>templates/</b> โปรแกรมตัวอย่าง 10 แบบ • <b>showcase/</b> สคริปต์หน้าแสดงชุดออกแบบ<br><b>documentation/</b> คู่มือ • <b>skill/</b> คำสั่งและกติกาสำหรับ AI • <b>examples/</b> ตัวอย่างเชื่อมต่อ • <b>tests/</b> ตัวตรวจสอบ • <b>tools/</b> ตัวสร้างไฟล์ • <b>LICENSES/</b> รายการสิทธิ์

### 4. เปิด Showcase ครั้งแรก

คลิกขวาที่ ZIP เลือก <b>Extract All</b> แล้วเปิดโฟลเดอร์ที่ได้ ดับเบิลคลิก <b>OPEN_SHOWCASE.bat</b> หรือเปิด <b>index.html</b> ด้วย Edge หรือ Chrome กด <b>โหมดมืด</b> ด้านบนเพื่อเปรียบเทียบ แล้วเลือก <b>ดูเทมเพลต</b> เพื่อทดสอบโปรแกรมตัวอย่างแบบออฟไลน์

## 02 / เลือก Assets และกำหนดสี

![พื้นไล่สีสำหรับหน้าต้อนรับและภาพคั่น](../assets/backgrounds/gradient.svg)

### 5. เลือกและเรียกใช้ไอคอน

เปิดคลังไอคอนแล้วพิมพ์ <b>database</b> หรือเลือกหมวดหมู่ กดชื่อเพื่อดาวน์โหลด SVG หรือกด <b>SVG</b> เพื่อคัดลอกโค้ด ถ้าจะให้สีเปลี่ยนตามธีมบนเว็บ ให้ฝังโค้ด SVG และใช้ <code>currentColor</code> กับ <code>color</code> ของปุ่ม ถ้าใช้รูปผ่าน <code>&lt;img&gt;</code> ให้ใช้ SVG ที่กำหนดสีไว้หรือใช้โค้ดฝังเพื่อเปลี่ยนสีตามธีม ตั้งชื่อที่โปรแกรมอ่านหน้าจอเข้าใจเมื่อปุ่มมีแต่ไอคอน

### 6. นำโลโก้ไปใช้

เลือก <b>symbol.svg</b> สำหรับแอปสุขภาพ หรือ <b>general-technology.svg</b> สำหรับงานทั่วไป ใช้ SVG บนเว็บ ใช้ PNG โปร่งใสในงานที่รองรับภาพ raster ใช้ <b>nmk-health.ico</b> เป็นไอคอนหน้าต่าง Windows เว้นพื้นที่ว่างรอบเครื่องหมายประมาณ 1/8 ของความสูงและรักษาสัดส่วนเดิม

### 7. นำภาพพื้นหลังไปใช้

เปิด Background Gallery เลือก healthcare-header, technology-header หรือ analytics-header แล้วเรียกด้วยพาธจากโปรเจกต์ วางชื่อโปรแกรมเป็นข้อความบนแถบสีเข้มเพื่ออ่านได้แม้เลื่อนตำแหน่งภาพ ใน Qt ใช้ <code>Banner</code> และในเว็บดู <code>.app-header</code> ในเทมเพลต

### 8. นำ Color Tokens ไปใช้

ใช้ <b>design_tokens.json</b> เป็นแหล่งข้อมูลสำหรับรันไทม์ <b>colors.json</b> แสดง HEX/RGB และ <b>variables.css</b> ใช้กับเว็บ เมื่อต้องการแก้ทั้งชุด ให้แก้ตัวแปร light/dark ใน <code>tools/build_assets.py</code> แล้วรันคำสั่งด้านล่าง สีที่กำหนดคู่กันมีการทดสอบคอนทราสต์ใน <code>tests/validate.py</code>

~~~

python tools/build_assets.py
python tools/build_qss.py
python tools/build_customtkinter.py
python tools/build_templates.py
python tests/validate.py

~~~

## 03 / ติดตั้งและเชื่อมต่อธีม

![ภาพหัวสำหรับงานวิเคราะห์](../assets/backgrounds/analytics-header.svg)

### 9. นำธีมไปใช้กับ PySide6 และ PyQt6

เปิด Terminal ในโฟลเดอร์ชุดออกแบบ ติดตั้ง Python 3.10 ขึ้นไปพร้อม <code>py</code> launcher แล้วสร้าง virtual environment เฉพาะโครงการ คำสั่งตัวอย่างเรียก Python ตรงจาก .venv จึงใช้ได้โดยไม่เปลี่ยน PowerShell execution policy หากต้องใช้ PyQt6 ให้ติดตั้งจาก requirements-pyqt6.txt และเรียก <code>themes/pyqt6/demo.py</code> แยกกระบวนการ

~~~

py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-pyside6.txt
.\.venv\Scripts\python.exe templates\dashboard\main.py

~~~

### 10. นำธีมไปใช้กับ Tkinter

ใช้ Python ที่ติดตั้ง Tcl/Tk มาด้วย เรียก <code>apply_theme(root, 'light')</code> หลังสร้าง root แล้วกำหนด <code>style='Primary.TButton'</code> ให้ปุ่มหลัก เปลี่ยนเป็น <code>dark</code> เมื่อต้องการสลับโหมด ใช้ PNG ใน Tkinter ส่วน ttk รองรับสไตล์พื้นฐาน ตาราง แท็บและแถบความคืบหน้า เงาแบบ CSS และขอบโค้งแบบ Qt ต้องมีการวาดเพิ่ม

~~~

py themes\tkinter\demo.py

~~~

### 11. นำธีมไปใช้กับ CustomTkinter

ติดตั้ง requirements-customtkinter.txt ลงใน virtual environment เดิม แล้วเรียกตัวอย่าง ตั้ง <code>ctk.set_default_color_theme</code> ก่อนสร้างหน้าต่าง และใช้ <code>ctk.set_appearance_mode('Dark')</code> เพื่อเปลี่ยนโหมด JSON จัดธีมให้กับ Widget ที่ใช้ในตัวอย่างและ CTkCheckBox หากจะใช้ Widget อื่น ให้เพิ่มกลุ่มค่าของ Widget ตามเอกสารผู้พัฒนา

~~~

.\.venv\Scripts\python.exe -m pip install -r requirements-customtkinter.txt
 .\.venv\Scripts\python.exe themes\customtkinter\demo.py

~~~

### 12. นำธีมไปใช้กับ HTML

ลิงก์ stylesheet และสคริปต์ตามตำแหน่งไฟล์ HTML ของคุณ คัดลอก design_tokens, themes/web และแพตเทิร์นที่อ้างถึงตามโครงสร้างเดิม ปุ่มเปลี่ยนโหมดต้องมี data-theme-toggle และข้อความใน span ท้ายปุ่ม

~~~

<link rel="stylesheet" href="themes/web/components.css">
<script defer src="themes/web/theme.js"></script>
<button type="button" class="btn" data-theme-toggle>
  <span>โหมดมืด</span>
</button>

~~~

## 04 / เริ่มโปรแกรมหรือปรับของเดิม

![ภาพหัวสำหรับระบบข้อมูลทั่วไป](../assets/backgrounds/technology-header.svg)

### 13. สร้างโปรแกรมใหม่จาก Template

จากหน้า Showcase เลือกเทมเพลตที่ใกล้ที่สุด เช่น Data Import เปิดตัวอย่างเว็บเพื่อทดสอบก่อน แล้วเลือก <code>templates/data_import/main.py</code> สำหรับ Qt เทมเพลตใช้ <code>templates/catalog.json</code> กำหนดชื่อ หัวตาราง ข้อมูลจำลอง ภาพ และไอคอน ใช้ <code>tools/build_templates.py</code> หลังเปลี่ยนรายการตัวอย่าง แยกบริการข้อมูลจริงของแอปไว้คนละโมดูลกับมุมมอง

### 14. เปลี่ยน UI โปรแกรมเดิม

สำรองโปรแกรมหรือสร้าง Git branch แล้วจดขั้นตอนหลักและผลที่คาดหวัง ไล่จากปุ่มไปถึง handler ที่เรียกฐานข้อมูล ต่อปุ่มใหม่เข้ากับ handler เดิม แล้วทดสอบเฉพาะจุดที่เปลี่ยน ทดสอบทั้งกรณีสำเร็จ ยกเลิก ข้อมูลว่าง และข้อผิดพลาด โดยใช้ฐานข้อมูลจำลองหรือสำเนาสำหรับทดสอบ

### 15. เปลี่ยนชื่อและแบรนด์

เปิด <code>examples/custom_brand.py</code> เปลี่ยนชื่อองค์กร ชื่อแอป และพาธไอคอนผ่าน <code>AppConfig</code> ฉบับเว็บปรับชื่อใน HTML และเลือกภาพหัวใหม่ ภาพหัวของชุดนี้แยกชื่อออกจากภาพ จึงใช้กับหลายโปรแกรมได้

~~~

config = AppConfig(name='Community Data Review', mode='dark')
raise SystemExit(launch('search', config))

~~~

### 16. เพิ่มไอคอนใหม่

แก้ <code>tools/icon_shapes.txt</code> ในหมวดที่ต้องการ ใช้ชื่ออังกฤษตัวเล็กแบบ <code>sample-icon</code> ตามด้วยเครื่องหมาย | และ SVG path บนกรอบ 24×24 ตรวจเส้นที่ 16 px และ 24 px แล้วรัน <code>tools/build_assets.py</code> และ <code>tools/build_templates.py</code> เพื่ออัปเดตการค้นหาและการคัดลอก SVG ทดสอบด้วย <code>CHECK_ASSETS.bat</code>

## 05 / ขยายชุดและส่งต่อให้ AI

![ภูมิทัศน์สำหรับหน้าสาธารณสุข](../assets/backgrounds/mountain-healthcare.svg)

### 17. เพิ่ม Component ใหม่

เริ่มจาก Component ที่ใกล้เคียง เช่น Card หรือ Dialog ใช้ semantic tokens สำหรับสีและกำหนด label ให้ชัด เพิ่มตัวอย่างไว้ใน Showcase และจดวิธีเรียกใช้ใน <code>components/README.md</code> ทดสอบ default, hover, active, focus, disabled และ loading/success/error ตามหน้าที่ของ Component ตรวจการใช้แป้น Tab และการอ่านข้อความสถานะ

### 18. ติดตั้ง Skill กับ Codex และ Claude Code

ในโปรเจกต์เป้าหมาย ให้คัดลอกทั้งโฟลเดอร์ <code>skill/nmk-health-ui-design</code> เข้า <code>.agents/skills/</code> สำหรับ Codex หรือ <code>.claude/skills/</code> สำหรับ Claude Code ให้ผลลัพธ์เป็นเส้นทางด้านล่าง แล้วเปิดเซสชันใหม่จากรากโปรเจกต์ ใน Codex เรียก <code>$nmk-health-ui-design</code> ส่วน Claude Code เรียก <code>/nmk-health-ui-design</code> เก็บสำเนาชุด Assets ใน Workspace หรือระบุพาธเมื่อสั่งงาน รายละเอียดตรวจเทียบจากเอกสารทางการวันที่ 1 ธันวาคม 2569

~~~

Codex       .agents/skills/nmk-health-ui-design/SKILL.md
Claude Code .claude/skills/nmk-health-ui-design/SKILL.md

~~~

### 19. สั่ง ChatGPT Work ใช้ชุดนี้

เปิด Workspace ที่มองเห็นโฟลเดอร์ชุดออกแบบ หรือแนบ ZIP ให้แตกในพื้นที่ทำงาน ระบุโปรเจกต์ Framework หน้าที่ต้องแก้ และ behavior ที่ต้องรักษา ลองใช้คำสั่งด้านล่างแล้วขอให้รายการทดสอบอ้างอิงผลจริง

~~~

อ่าน SKILL.md และ tokens จากชุด NMK Health UI V1.0
ปรับหน้า Import ของโปรเจกต์ PySide6 โดยใช้ data_import template
คง handler นำเข้า ตรวจสอบ และบันทึกข้อมูลเดิม
ทดสอบด้วยไฟล์จำลอง รายงานผลทั้งโหมดสว่างและมืด

~~~

### 20. สำรองและอัปเกรด

เก็บ ZIP รุ่นเดิมกับไฟล์การปรับแบรนด์ ตรวจ VERSION.txt และ CHANGELOG.md ของรุ่นใหม่ก่อนย้ายงาน ใช้สำเนาชุดใหม่เพื่อเปรียบเทียบ tokens และชื่อไอคอน เปลี่ยนพาธในแอปตัวอย่างก่อน แล้วรันการตรวจสอบและชุดทดสอบโปรเจกต์ ค่อยนำธีมไปใช้กับโปรแกรมหลัก

## เอกสารทางการ

[Codex](https://learn.chatgpt.com/docs/build-skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Qt](https://doc.qt.io/qtforpython-6/) · [ttk](https://docs.python.org/3/library/tkinter.ttk.html) · [CustomTkinter](https://customtkinter.tomschimansky.com/documentation/color/)
