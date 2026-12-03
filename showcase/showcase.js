(() => {
  const byId = id => document.getElementById(id);
  const icons = window.NMK_ICONS;
  const tokens = window.NMK_TOKENS;
  const labels = {general:'ทั่วไป', database:'ฐานข้อมูล', files:'ไฟล์', healthcare:'สาธารณสุข', geography:'ประชากรและพื้นที่', analytics:'วิเคราะห์', system:'ระบบ', status:'สถานะ'};
  const category = byId('icon-category');
  Object.entries(labels).forEach(([key,label]) => category.add(new Option(label, key)));
  const search = byId('icon-search');
  const style = byId('icon-style');

  function iconCard(icon) {
    const article = document.createElement('article');
    article.className = 'icon-card';
    const mask = document.createElement('span');
    mask.className = 'icon-draw';
    mask.style.setProperty('--mask', 'url("data:image/svg+xml,' + encodeURIComponent(window.NMK_ICON_SOURCE[icon.name]) + '")');
    mask.setAttribute('aria-hidden','true');
    const title = document.createElement('strong');
    const link = document.createElement('a');
    link.href = icon.path;
    link.download = icon.name + '.svg';
    link.textContent = icon.name;
    title.append(link);
    article.append(mask, title);
    [['ชื่อ', icon.name + '.svg'], ['SVG', window.NMK_ICON_SOURCE[icon.name]]].forEach(([label,value]) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'btn';
      button.textContent = label;
      button.setAttribute('aria-label', 'คัดลอก ' + label + ' ' + icon.name);
      button.addEventListener('click', () => window.NMK.copy(value));
      article.append(button, ' ');
    });
    return article;
  }
  function renderIcons() {
    const term = search.value.trim().toLowerCase().replaceAll(' ', '-');
    const filtered = icons.filter(icon => (!category.value || category.value === icon.group) &&
      (!style.value || style.value === icon.style) && icon.name.includes(term));
    byId('icon-count').textContent = filtered.length ? filtered.length + ' จาก ' + icons.length + ' ไอคอน' : 'ไม่พบไอคอน ลองค้นหาชื่ออื่น';
    byId('icon-grid').replaceChildren(...filtered.map(iconCard));
  }
  [search,category,style].forEach(control => control.addEventListener('input',renderIcons));
  renderIcons();

  const swatches = byId('swatches');
  function renderColors() {
    const colors = tokens.modes[document.documentElement.dataset.theme];
    swatches.replaceChildren();
    Object.entries(colors).forEach(([name,hex]) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'swatch';
      button.style.setProperty('--sample',hex);
      button.append(document.createElement('i'), document.createElement('span'));
      button.lastChild.textContent = name + ' ' + hex;
      button.onclick = () => NMK.copy(hex);
      swatches.append(button);
    });
  }
  document.addEventListener('nmktheme',renderColors);
  renderColors();
  for (const [name, [size,line,weight]] of Object.entries(tokens.font.roles)) {
    const row = document.createElement('p');
    row.style.cssText = 'font-size:' + size + 'px;line-height:' + line + ';font-weight:' + weight;
    if(name === 'console') row.style.fontFamily = 'var(--font-mono)';
    row.textContent = name + ' · ' + size + ' px · ตรวจสอบข้อมูล / Data review';
    byId('type-grid').append(row);
  }
  function gallery(id, folder, names, kind) {
    for (const name of names) {
      const item = document.createElement('article');
      item.className = 'card gallery-item';
      const img = document.createElement('img');
      img.src = folder + '/' + name + '.svg';
      img.alt = '';
      img.loading = 'lazy';
      if (kind === 'banner') img.classList.add('banner');
      if (['white','dark-mode'].includes(name)) img.classList.add('invert-background');
      const link = document.createElement('a');
      link.href = img.src;
      link.textContent = name + '.svg';
      item.append(img, link);
      if (kind === 'logo') {
        const png = document.createElement('a');
        png.href = folder + '/' + name + '.png';
        png.download = name + '.png';
        png.textContent = 'PNG';
        item.append(png);
      }
      byId(id).append(item);
    }
  }
  gallery('logo-grid','brand/logos',['primary','horizontal','vertical','symbol','monochrome','white','dark','light-mode','dark-mode','general-technology'],'logo');
  gallery('background-grid','assets/backgrounds',['healthcare-header','technology-header','analytics-header','gradient','mountain-healthcare','splash-screen','sample-map'],'banner');
  gallery('background-grid','assets/patterns',['abstract-wave'],'banner');
  gallery('illustration-grid','assets/illustrations',['hospital','database','import-file','empty-state','no-data','search-not-found','success','error']);

  const sections = [
    ['ปุ่มและเมนู', '<div class="row"><button class="btn primary" data-message="บันทึกตัวอย่างแล้ว">บันทึก</button><button class="btn secondary" data-message="โหลดข้อมูลตัวอย่างแล้ว">โหลดข้อมูล</button><button class="btn" id="confirm-demo">เปิดกล่องยืนยัน</button><button class="btn danger" id="confirm-danger">ลบรายการจำลอง</button><button class="btn icon" aria-label="รีเฟรช" title="รีเฟรชข้อมูลตัวอย่าง" data-message="รีเฟรชแล้ว">↻</button><button class="btn" disabled>ปิดใช้งาน</button><details class="inline"><summary class="btn">เมนู</summary><div class="card popover"><button class="btn" data-message="เลือก CSV">CSV</button></div></details><div class="split"><button class="btn" data-message="ส่งออกรูปแบบ CSV">ส่งออก</button><details class="inline"><summary class="btn" aria-label="เลือกรูปแบบส่งออก">⌄</summary><div class="card popover stack"><button class="btn" data-message="เลือก JSON">JSON</button></div></details></div></div>'],
    ['ช่องกรอกและตัวเลือก', '<div class="stack"><label class="field">ชื่อรายงาน<input value="สรุปรายเดือน"></label><label class="field">ค้นหา<input type="search" placeholder="ค้นหารายงาน"></label><label class="field">รูปแบบ<select><option>CSV</option><option>JSON</option></select></label><label class="field">วันที่<input type="date"></label><label class="field">อีเมล<input aria-invalid="true" aria-describedby="example-field-error" value="demo"><small id="example-field-error" class="badge error">รูปแบบอีเมลไม่สมบูรณ์</small></label><label><input type="checkbox" checked> รวมสรุป</label><div class="row" role="group" aria-label="ช่วงเวลา"><label><input name="period" type="radio" checked> รายเดือน</label><label><input name="period" type="radio"> รายปี</label></div><label class="switch"><input role="switch" type="checkbox"> เปิดการแจ้งเตือน</label></div>'],
    ['สถานะและความคืบหน้า', '<div class="stack"><div class="row"><span class="badge">สำเร็จ</span><span class="badge warn">รอตรวจสอบ</span><span class="badge error">เกิดข้อผิดพลาด</span></div><div class="alert success" role="status">สร้างรายงานแล้ว</div><div class="alert warn">กำลังตรวจสอบรายการ</div><div class="alert error">กรุณาตรวจสอบช่องที่ระบุ</div><button class="btn" id="run-demo">ทดลองประมวลผล</button><progress id="demo-progress" max="100" value="0" aria-label="ความคืบหน้าทดลอง"></progress><output id="demo-output" aria-live="polite">พร้อมเริ่ม</output></div>'],
    ['ไฟล์นำเข้าและ Log', '<div class="stack"><div class="drop" id="demo-drop"><img alt="" src="assets/illustrations/import-file.svg"><label class="field">วางหรือเลือกไฟล์<input id="demo-file" type="file" multiple></label></div><ul id="demo-files"><li>ยังไม่มีไฟล์</li></ul><pre class="console" id="demo-log">[INFO] รอเลือกไฟล์</pre></div>'],
    ['ตารางและหน้า', '<div class="table-scroll"><table><caption>รายงานจำลอง</caption><thead><tr><th scope="col">วันที่</th><th scope="col">รายการ</th></tr></thead><tbody id="sample-rows"></tbody></table></div><div class="row"><button class="btn" id="previous">ก่อนหน้า</button><output id="page-number" aria-live="polite"></output><button class="btn" id="next">ถัดไป</button></div>'],
    ['กราฟและ KPI', '<div class="stat"><span>รายการที่ตรวจแล้ว</span><strong>1,248</strong><small>ข้อมูลจำลอง</small></div><div class="example-chart" role="img" aria-label="ตัวอย่างจำนวนข้อมูล ห้าเดือน 40 63 52 83 72"><div style="height:40%"></div><div style="height:63%"></div><div style="height:52%"></div><div style="height:83%"></div><div style="height:72%"></div></div><div class="statusbar">พร้อมใช้งาน · โหมดออฟไลน์</div>'],
    ['แท็บและการตั้งค่า', '<div class="tabs" role="tablist" aria-label="ตั้งค่า"><button class="btn" role="tab" id="tab-general" aria-controls="tab-content" aria-selected="true">ทั่วไป</button><button class="btn" role="tab" id="tab-alert" aria-controls="tab-content" aria-selected="false" tabindex="-1">การแจ้งเตือน</button></div><div role="tabpanel" id="tab-content" aria-labelledby="tab-general" tabindex="0"><p>เปลี่ยนโหมดจากปุ่มด้านบน</p></div>'],
    ['สถานะเมื่อยังไม่มีข้อมูล', '<img alt="" src="assets/illustrations/empty-state.svg"><p>ยังไม่มีรายงานในช่วงเวลานี้</p><a class="btn" href="templates/reports/index.html">เปิดศูนย์รายงาน</a>']
  ];
  for(const [name, markup] of sections) {
    const card = document.createElement('article');
    card.className = 'card';
    card.innerHTML = '<h3>' + name + '</h3>' + markup;
    byId('component-grid').append(card);
  }
  document.querySelectorAll('[data-message]').forEach(button => button.onclick = () => NMK.toast(button.dataset.message));
  const dialog = byId('confirm');
  ['confirm-demo','confirm-danger'].forEach(id => byId(id).onclick = () => dialog.showModal());
  dialog.onclose = () => { if(dialog.returnValue === 'confirm') NMK.toast('ยืนยันตัวอย่างแล้ว'); dialog.returnValue = ''; };
  byId('run-demo').onclick = event => {
    const button = event.currentTarget;
    const bar = byId('demo-progress');
    button.disabled = true;
    button.setAttribute('aria-busy','true');
    const spinner = document.createElement('span');
    spinner.className = 'spinner';
    button.prepend(spinner);
    bar.value = 0;
    byId('demo-output').textContent = 'กำลังประมวลผล';
    const timer = setInterval(() => {
      bar.value += 20;
      if(bar.value === 100) {
        clearInterval(timer);
        spinner.remove();
        button.disabled = false;
        button.removeAttribute('aria-busy');
        byId('demo-output').textContent = 'ประมวลผลสำเร็จ';
      }
    }, 150);
  };
  function showFiles(files) {
    const list = byId('demo-files');
    list.replaceChildren(...Array.from(files, file => {
      const item = document.createElement('li');
      item.textContent = file.name;
      return item;
    }));
    if (!files.length) list.append(Object.assign(document.createElement('li'), {textContent:'ยังไม่มีไฟล์'}));
    byId('demo-log').textContent = files.length ? '[INFO] เลือก ' + files.length + ' ไฟล์' : '[INFO] รอเลือกไฟล์';
  }
  byId('demo-file').onchange = event => showFiles(event.target.files);
  const drop = byId('demo-drop');
  drop.ondragover = event => { event.preventDefault(); drop.dataset.over = 'true'; };
  drop.ondragleave = () => delete drop.dataset.over;
  drop.ondrop = event => { event.preventDefault(); delete drop.dataset.over; showFiles(event.dataTransfer.files); };
  let page = 0;
  function renderPage() {
    byId('sample-rows').innerHTML = '<tr><td>01/' + (page + 1) + '/2569</td><td>รายงานประจำเดือน ' + (page + 1) + '</td></tr>';
    byId('page-number').textContent = (page + 1) + ' / 3';
    byId('previous').disabled = page === 0;
    byId('next').disabled = page === 2;
  }
  byId('previous').onclick = () => { page--; renderPage(); };
  byId('next').onclick = () => { page++; renderPage(); };
  renderPage();
  const tabs = [byId('tab-general'),byId('tab-alert')];
  tabs.forEach((tab,index) => {
    function select(active) {
      tabs.forEach(item => {
        item.setAttribute('aria-selected', String(item === active));
        item.tabIndex = item === active ? 0 : -1;
      });
      const panel = byId('tab-content');
      panel.setAttribute('aria-labelledby',active.id);
      panel.querySelector('p').textContent = active === tabs[0] ? 'เปลี่ยนโหมดจากปุ่มด้านบน' : 'เปิดหรือปิดสวิตช์แจ้งเตือนในช่องตัวเลือก';
    }
    tab.onclick = () => select(tab);
    tab.onkeydown = event => {
      if(!['ArrowLeft','ArrowRight','Home','End'].includes(event.key)) return;
      event.preventDefault();
      const target = event.key === 'Home' ? tabs[0] : event.key === 'End' ? tabs[1] : tabs[1-index];
      select(target);
      target.focus();
    };
  });
  byId('copy-code').onclick = () => NMK.copy(byId('code-snippet').textContent);
})();
