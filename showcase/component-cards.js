(() => {
  const search=document.getElementById('component-search');
  const grid=document.getElementById('premium-components');
  const entries=window.NMK_COMPONENTS;
  function cards() {
    const term=search.value.trim().toLowerCase();
    const matches=entries.filter(item=>item.join(' ').toLowerCase().includes(term));
    grid.replaceChildren(...matches.map(([name,title,desc,code])=>{
      const article=document.createElement('article');article.className='card stack';
      const heading=document.createElement('h3');heading.textContent=title+' · '+name;
      const summary=document.createElement('p');summary.textContent=desc;
      const detail=document.createElement('a');detail.href='showcase/components/'+name+'.html';detail.textContent='รายละเอียดและตัวอย่าง';
      const copy=document.createElement('button');copy.type='button';copy.className='btn';copy.textContent='คัดลอก Python';
      copy.onclick=()=>NMK.copy('from themes.pyside6.premium import '+name+'\n\n'+code);
      article.append(heading,summary,detail,copy);return article;
    }));
    if(!matches.length)grid.textContent='ไม่พบคอมโพเนนต์ที่ตรงกับคำค้น';
  }
  search.addEventListener('input',cards);
  cards();
})();
