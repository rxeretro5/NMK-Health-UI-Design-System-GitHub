(() => {
  const key = document.body.dataset.template;
  const config = NMK_CATALOG.find(item => item.id === key);
  let rows = config.rows.map(row => row.slice());
  let filter = '';
  let imported = 0;
  const controls = document.getElementById('app-controls');
  const extra = document.getElementById('app-extra');
  const tbody = document.querySelector('#app-table tbody');
  const stats = document.getElementById('app-stats');
  const log = message => { document.getElementById('app-log').textContent = '[INFO] ' + message; };
  const numericTotal = () => rows.reduce((sum, row) => sum + (Number(row[2]) || 0), 0);
  const displayNumber = value => typeof value === 'number' ? new Intl.NumberFormat('en').format(value) : value;
  function button(text, action, tone='') {
    const item = document.createElement('button');
    item.type = 'button';
    item.className = 'btn ' + tone;
    item.textContent = text;
    item.onclick = action;
    controls.append(item);
    return item;
  }
  function field(label, element) {
    const wrapper = document.createElement('label');
    wrapper.className = 'field';
    wrapper.textContent = label;
    wrapper.append(element);
    controls.append(wrapper);
    return element;
  }
  function pick(label, options) {
    const select = field(label, document.createElement('select'));
    options.forEach(option => select.add(new Option(option)));
    return select;
  }
  function render() {
    const visible = rows.filter(row => row.join(' ').toLowerCase().includes(filter));
    tbody.replaceChildren(...visible.map(row => {
      const tr = document.createElement('tr');
      row.forEach(cell => { tr.insertCell().textContent = displayNumber(cell); });
      return tr;
    }));
    document.getElementById('app-empty').hidden = visible.length > 0;
    const total = numericTotal();
    const values = {
      dashboard: rows.map(row => row[2]), data_import:[rows.length,3,imported],
      data_export:[rows.length,2,total],database_manager:[rows.length,rows.filter(r=>r[1]==='พร้อมใช้').length,rows.filter(r=>r[1]==='สำรองแล้ว').length],
      search:[rows.length,new Set(rows.map(r=>r[1])).size,visible.length],healthcare:[rows.length,new Set(rows.map(r=>r[1])).size,total],
      analytics:[total,Math.round(total/(rows.length || 1)),rows.at(-1)?.[2] || 0],
      reports:[rows.length,rows.filter(r=>r[1]==='พร้อมดู').length,rows.filter(r=>r[1]==='รอตรวจ').length],
      maps:[rows.length,total,'จำลอง'],settings:[rows[0]?.[1],rows[1]?.[1], 'NMK 1.0']
    }[key];
    stats.replaceChildren(...config.kpi.map((label,index) => {
      const card = document.createElement('article');
      card.className = 'card stat';
      const icon = document.createElement('span');
      icon.className = 'icon-draw';
      icon.setAttribute('aria-hidden','true');
      icon.style.setProperty('--mask','url("data:image/svg+xml,' + encodeURIComponent(window.NMK_ICON_SOURCE[config.icon.split('/').at(-1)]) + '")');
      const value = document.createElement('strong');
      value.textContent = displayNumber(values[index]);
      card.append(icon, value, document.createTextNode(label));
      return card;
    }));
  }
  if(['search','reports','healthcare'].includes(key)) {
    const search = field('ค้นหารายการ',document.createElement('input'));
    search.type = 'search'; search.placeholder = 'พิมพ์ชื่อหรือหมวดหมู่';
    search.oninput = () => { filter = search.value.trim().toLowerCase(); render(); };
    if(key === 'reports') {
      const list = pick('เลือกดูรายงาน', rows.map(row=>row[0]));
      button('เปิดรายละเอียด', () => {
        const row = rows.find(row=>row[0]===list.value);
        log(row[0] + ' · ' + row[1] + ' · ' + row[2] + ' รายการ');
      },'primary');
    }
  }
  if(key === 'data_import') {
    const picker = field('เลือกไฟล์ตัวอย่าง',document.createElement('input'));
    picker.type='file'; picker.multiple=true; picker.accept='.csv,.json,.zip';
    extra.innerHTML = '<div class="drop" id="drop"><img src="../../assets/illustrations/import-file.svg" alt=""><strong>วางไฟล์ CSV, JSON หรือ ZIP ที่นี่</strong></div>';
    const drop = extra.firstElementChild;
    const add = files => {
      let accepted = 0;
      for (const file of files) {
        if (/\.(csv|json|zip)$/i.test(file.name)) { rows.push([file.name,'รอดำเนินการ',file.size + ' bytes']); accepted++; }
      }
      log('เพิ่ม ' + accepted + ' ไฟล์ · ข้าม ' + (files.length-accepted) + ' ไฟล์');
      render();
    };
    picker.onchange = () => { add(picker.files); picker.value=''; };
    drop.ondragover = event => { event.preventDefault(); drop.dataset.over='true'; };
    drop.ondragleave = () => delete drop.dataset.over;
    drop.ondrop = event => { event.preventDefault(); delete drop.dataset.over; add(event.dataTransfer.files); };
    button('จำลองการนำเข้า', () => {
      const pending = rows.filter(r=>r[1]==='รอดำเนินการ');
      pending.forEach(row=>row[1]='สำเร็จ');
      imported += pending.length;
      log(pending.length ? 'จำลองการนำเข้า ' + pending.length + ' ไฟล์' : 'ไม่มีไฟล์รอดำเนินการ');
      render();
    },'primary');
    button('ล้างรายการ', () => { rows=[]; imported=0; render(); log('ล้างรายการแล้ว'); });
  }
  if(key === 'data_export') {
    const select = pick('รูปแบบไฟล์',['CSV','JSON']);
    button('ดาวน์โหลดข้อมูลตัวอย่าง', () => {
      const csv = lines => lines.map(row=>row.map(cell=>'"'+String(cell).replaceAll('"','""')+'"').join(',')).join('\r\n');
      const isCSV = select.value === 'CSV';
      const content = isCSV ? '\uFEFF' + csv([config.columns,...rows]) : JSON.stringify({columns:config.columns,rows},null,2);
      const url = URL.createObjectURL(new Blob([content],{type:isCSV?'text/csv;charset=utf-8':'application/json'}));
      const link = document.createElement('a');
      link.href = url; link.download='nmk-sample.' + select.value.toLowerCase();
      link.click(); setTimeout(()=>URL.revokeObjectURL(url),1000);
      log('ส่งออก ' + select.value + ' แล้ว');
    },'primary');
  }
  if(key === 'database_manager') {
    const name = field('ชื่อฐานข้อมูลจำลอง',document.createElement('input'));
    const select = pick('เลือกฐานข้อมูล',[]);
    const refreshNames = () => select.replaceChildren(...rows.map(row=>new Option(row[0])));
    refreshNames();
    button('เพิ่มฐานข้อมูล', () => {
      const value = name.value.trim();
      if(!value || rows.some(row=>row[0].toLowerCase()===value.toLowerCase())) { log('โปรดกรอกชื่อใหม่ที่ยังไม่มีในรายการ'); name.focus(); return; }
      rows.push([value,'พร้อมใช้',0]); name.value=''; refreshNames(); render(); log('เพิ่ม ' + value + ' แล้ว');
    },'primary');
    button('ลบรายการที่เลือก', () => {
      const value=select.value;
      if(!value || !confirm('ลบ ' + value + ' จากรายการตัวอย่าง?')) return;
      rows=rows.filter(row=>row[0]!==value); refreshNames(); render(); log('ลบ ' + value + ' แล้ว');
    },'danger');
  }
  if(['analytics','dashboard','healthcare'].includes(key)) {
    const chart = document.createElement('div');
    chart.className='chart-panel';
    const maximum = Math.max(1,...rows.map(r=>r[2]));
    for(const row of rows) {
      const bar=document.createElement('div');
      bar.className='chart-row';
      const name=document.createElement('span');
      const track=document.createElement('span');
      const fill=document.createElement('i');
      const value=document.createElement('span');
      name.textContent=row[0]; value.textContent=displayNumber(row[2]);
      track.className='chart-track'; track.setAttribute('aria-hidden','true');
      fill.style.width=String(100 * row[2]/maximum)+'%';
      track.append(fill); bar.append(name,track,value); chart.append(bar);
    }
    extra.append(chart);
  }
  if(key === 'maps') {
    const map = document.createElement('div');
    map.className='map';
    [[25,28],[53,46],[77,72]].forEach(([x,y],index)=>{
      const item=document.createElement('button');
      item.type='button'; item.className='btn secondary'; item.textContent=rows[index][0];
      item.style.left=x+'%'; item.style.top=y+'%';
      item.onclick=()=>log(rows[index].join(' · '));
      map.append(item);
    });
    extra.append(map);
  }
  if(key === 'settings') {
    const lang = pick('ภาษาที่ต้องการบันทึก',['ไทย','English']);
    const alerts = pick('การแจ้งเตือน',['เปิด','ปิด']);
    button('บันทึกการตั้งค่าจำลอง', () => {
      rows[0][1] = document.documentElement.dataset.theme === 'dark' ? 'มืด' : 'สว่าง';
      rows[1][1] = lang.value;
      rows[2][1] = alerts.value;
      rows.forEach(row=>row[2]='บันทึกในตัวอย่าง');
      render(); log('อัปเดตค่าทดลองในตารางแล้ว');
    },'primary');
  }
  render();
})();
