(() => {
  const by = id => document.getElementById(id);
  const view = by('preset');
  const rows = [];
  let running = false;
  const out = by('import-log');
  const log = message => {
    const line = '[' + new Date().toLocaleTimeString('en-GB') + '] ' + message;
    out.textContent = [...out.textContent.split('\n').slice(-149), line].join('\n');
    out.scrollTop = out.scrollHeight;
    by('status').textContent = message;
  };
  const progress = (value, text) => { by('progress').value=value; by('progress-label').textContent=text; };
  for (const [key,preset] of Object.entries(NMK_PRESETS)) view.add(new Option(preset.name,key));
  function recolor() {
    const theme = document.documentElement.dataset.theme || 'light';
    const palette = NMK_PRESETS[view.value].modes[theme];
    const root = document.documentElement;
    for (const key of ['primary','secondary','accent','hover','active','selection','onPrimary']) {
      const prop = '--' + key.replace(/[A-Z]/g, match=>'-'+match.toLowerCase());
      if (palette[key]) root.style.setProperty(prop,palette[key]);
      else root.style.removeProperty(prop);
    }
  }
  document.addEventListener('nmktheme',recolor);
  view.onchange=recolor;
  const selectFile = () => { if (!running) by('input-files').click(); };
  by('add').onclick = by('browse').onclick = selectFile;
  by('folder').onclick = () => { if (!running) by('input-folder').click(); };
  const tbody = by('queue-table').querySelector('tbody');
  function render() {
    by('metric-queue').textContent=rows.length;
    by('queue-count').textContent=rows.length+' รายการ';
    by('queue-table').hidden=!rows.length;
    by('run').disabled=running||!rows.some(row=>!row.done);
    by('clear').disabled=running||!rows.length;
    for(const id of ['add','folder','browse']) by(id).disabled=running;
    by('remove').disabled=running||!rows.some(row=>row.selected);
    tbody.replaceChildren(...rows.map(row=>{
      const tr=document.createElement('tr');
      const chosen=document.createElement('input');
      chosen.type='checkbox'; chosen.checked=row.selected; chosen.disabled=running;
      chosen.setAttribute('aria-label',row.title);
      chosen.onchange=()=>{row.selected=chosen.checked;by('remove').disabled=!rows.some(item=>item.selected);};
      tr.insertCell().append(chosen);
      for(const value of [row.title,row.file.size.toLocaleString('en')+' bytes',row.done?'เสร็จ (จำลอง)':'รอตรวจสอบ']) tr.insertCell().textContent=value;
      return tr;
    }));
  }
  function add(files) {
    if(running)return;
    const known=new Set(rows.map(row=>row.key));
    let accepted=0;
    for(const file of files) {
      const title=file.webkitRelativePath||file.name, key=JSON.stringify([title,file.size,file.lastModified]);
      if(!/\.(zip|csv|json)$/i.test(title)||known.has(key))continue;
      rows.push({title,file,key,done:false,selected:false});
      known.add(key);accepted++;
    }
    render();
    log('เพิ่ม '+accepted+' ไฟล์ · ข้าม '+(files.length-accepted)+' รายการ');
  }
  for(const id of ['input-files','input-folder']) by(id).onchange=event=>{add(event.target.files);event.target.value='';};
  const drop=by('drop');
  for(const event of ['dragover','dragleave','drop']) drop.addEventListener(event,e=>{
    e.preventDefault();
    if(event==='dragover'&&!running)drop.dataset.over='true';else delete drop.dataset.over;
    if(event==='drop')add(e.dataTransfer.files);
  });
  by('remove').onclick=()=>{for(let i=rows.length-1;i>=0;i--)if(rows[i].selected)rows.splice(i,1);render();};
  by('clear').onclick=()=>{rows.length=0;progress(0,'พร้อมเริ่ม');render();log('ล้างรายการแล้ว');};
  by('run').onclick=async()=>{
    const pending=rows.filter(row=>!row.done);
    if(!pending.length||running)return;
    running=true;render();progress(0,'กำลังจำลอง');
    for(const [i,row] of pending.entries()){
      await new Promise(done=>setTimeout(done,Math.max(5,Math.min(120,1000/pending.length))));
      row.done=true;progress(Math.round(100*(i+1)/pending.length),'กำลังจำลอง');
    }
    running=false;progress(100,'เสร็จ (จำลอง)');render();log('จำลองเสร็จ '+pending.length+' ไฟล์');
  };
  function database(path, label) {
    by('db-path').value=path;
    by('db-state').textContent=label;
    by('db-copy').disabled=!path;
    log(label);
  }
  by('db-open').onclick=()=>by('db-file').click();
  by('db-file').onchange=event=>{
    const file=event.target.files[0];
    if(file)database(file.name,'เลือกชื่อไฟล์ฐานข้อมูลแล้ว');
    event.target.value='';
  };
  by('db-demo').onclick=()=>database('workspace/sample-data.duckdb','ฐานจำลองพร้อมใช้งาน');
  by('db-clear').onclick=()=>database('','ยังไม่ได้เลือกฐาน');
  by('db-copy').onclick=()=>NMK.copy(by('db-path').value);
  by('inspect').onclick=()=>log('อยู่ในคิว '+rows.length+' ไฟล์ · รอตรวจ '+rows.filter(row=>!row.done).length+' ไฟล์');
  recolor();render();
})();
