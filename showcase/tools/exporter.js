(() => {
  const pack=NMK_PACK, selected=new Set(), by=id=>document.getElementById(id);
  const kinds={logo:'โลโก้',icon:'ไอคอน',background:'ภาพพื้นหลังและภาพประกอบ',theme:'ธีม',component:'คอมโพเนนต์'};
  const filter=by('filter'), kind=by('kind'), list=by('asset-list');
  for(const [value,label] of Object.entries(kinds))kind.add(new Option(label,value));
  function visible() {
    const key=filter.value.toLowerCase().trim();
    return pack.items.filter(item=>(!kind.value||item.kind===kind.value)&&(item.name+' '+item.path).toLowerCase().includes(key));
  }
  function paths() {
    const result=new Set(pack.license);
    for(const item of pack.items)if(selected.has(item.id)) {
      for(const path of item.files)result.add(path);
    }
    return [...result].sort();
  }
  function update() {
    by('selected').textContent=selected.size+' ตัวเลือก'+(selected.size?' · '+paths().length+' ไฟล์รวมไฟล์ประกอบ':'');
    by('export').disabled=!selected.size;
  }
  function render() {
    const shown=visible();
    list.replaceChildren(...shown.map(item=>{
      const label=document.createElement('label');label.className='choice';
      const input=document.createElement('input');input.type='checkbox';input.checked=selected.has(item.id);
      input.onchange=()=>{if(input.checked)selected.add(item.id);else selected.delete(item.id);update();};
      label.append(input,item.name);
      return label;
    }));
    if(!shown.length)list.textContent='ไม่พบไฟล์ที่ตรงกับคำค้น';
    update();
  }
  filter.oninput=kind.onchange=render;
  by('select-visible').onclick=()=>{visible().forEach(item=>selected.add(item.id));render();};
  by('clear-choices').onclick=()=>{selected.clear();render();};
  by('export').onclick=()=>{
    if(!selected.size)return;
    try {
      const destinations=paths();
      const contents=destinations.map(path=>[path,Uint8Array.from(atob(pack.contents[path]),letter=>letter.charCodeAt(0))]);
      const meta={version:'1.1.0',choices:pack.items.filter(item=>selected.has(item.id)).map(({id,name})=>({id,name})),files:destinations};
      contents.push(['asset-pack-manifest.json',new TextEncoder().encode(JSON.stringify(meta,null,2)+'\n')]);
      const url=URL.createObjectURL(NMKZip(contents));
      const link=document.createElement('a');link.href=url;link.download='NMK_Asset_Pack_V1.1.zip';link.click();
      setTimeout(()=>URL.revokeObjectURL(url),1600);
      by('zip-message').textContent='สร้าง ZIP '+contents.length+' ไฟล์แล้ว';
    }catch(error){by('zip-message').textContent='สร้าง ZIP ไม่สำเร็จ · '+error.message;}
  };
  render();
})();
