from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT/'templates/catalog.json').read_text(encoding='utf-8'))
prefix = '../../'

def write(path, content):
    file = ROOT / path
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(content+'\n',encoding='utf-8')

for item in catalog:
    key = item['id']
    title = escape(item['title'])
    nav = ''.join(f'<a class="btn" {"aria-current=page" if peer["id"]==key else ""} href="../{peer["id"]}/index.html">{escape(peer["title"])}</a>' for peer in catalog)
    write(f'templates/{key}/index.html', f'''<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · NMK Health UI</title>
<link rel="icon" href="../../brand/app_icons/nmk-health.ico">
<link rel="stylesheet" href="../../themes/web/components.css"><link rel="stylesheet" href="../template.css">
<script defer src="../../themes/web/theme.js"></script><script defer src="../../showcase/icon-data.js"></script><script defer src="../catalog.js"></script><script defer src="../template.js"></script></head>
<body data-template="{key}"><a class="btn skip" href="#demo-main">ข้ามไปเนื้อหา</a>
<header class="app-header" style="background-image:url('../../assets/backgrounds/{item['bg']}.svg')"><div class="wrap">
<div class="row between"><a class="back" href="../../index.html#templates"><img alt="" src="../../brand/logos/symbol.svg">ชุดเทมเพลต NMK</a>
<button type="button" class="btn" data-theme-toggle><span>โหมดมืด</span></button></div>
<div class="app-copy"><h1>{title}</h1><p>{escape(item['desc'])}</p></div></div></header>
<main class="wrap app-main" id="demo-main"><nav class="tabs" aria-label="เทมเพลต">{nav}</nav><div id="app-stats" class="grid"></div>
<div class="card stack"><div id="app-controls" class="row"></div><div id="app-extra"></div>
<div class="table-scroll"><table id="app-table"><caption class="muted">{escape(item['en'])} · ข้อมูลจำลอง</caption><thead><tr>{''.join(f'<th scope="col">{escape(col)}</th>' for col in item['columns'])}</tr></thead><tbody></tbody></table></div>
<p id="app-empty" class="muted" hidden>ไม่พบรายการ</p><pre class="console" id="app-log" aria-live="polite">[INFO] พร้อมใช้งาน</pre></div>
<footer class="statusbar row between"><span>โหมดออฟไลน์ · ข้อมูลจำลอง</span><a href="../../documentation/guide-th.html">คู่มือเริ่มต้น</a></footer></main>
<div class="toast" id="toast" role="status" hidden></div></body></html>''')
    write(f'templates/{key}/main.py', f'''"""Launch the PySide6 {item["en"]} template."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from themes.pyside6.main_window import launch
    raise SystemExit(launch("{key}"))''')
write('templates/catalog.js','window.NMK_CATALOG = '+json.dumps(catalog,ensure_ascii=False)+';')
src = ROOT/'showcase/icon-data.js'
icons = json.loads((ROOT/'assets/icons/manifest.json').read_text(encoding='utf-8'))
write('showcase/icon-data.js','window.NMK_ICONS = '+json.dumps(icons)+';\nwindow.NMK_ICON_SOURCE = '+
      json.dumps({i['name']:(ROOT/i['path']).read_text(encoding='utf-8') for i in icons})+';')
grid = '\n'.join('<article class="card"><h3>'+escape(i['title'])+'</h3><p>'+escape(i['desc'])+'</p><a class="btn" href="templates/'+i['id']+'/index.html">เปิด '+escape(i['title'])+'</a> <a href="templates/'+i['id']+'/main.py">Python</a></article>' for i in catalog)
p=ROOT/'index.html'
page = p.read_text(encoding='utf-8')
html = re.sub(r'(<div class="grid" id="template-grid">).*?(</div></section>)', lambda match: match[1]+'\n'+grid+'\n'+match[2], page, count=1, flags=re.S)
p.write_text(html, encoding='utf-8')

