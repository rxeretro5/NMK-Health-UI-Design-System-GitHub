(() => {
  const by=id=>document.getElementById(id);
  const modes=['light','dark'];
  const toCss=key=>key.replace(/[A-Z]/g,c=>'-'+c.toLowerCase());
  const preset=by('preset'), mode=by('mode');
  for(const [key,item] of Object.entries(NMK_PRESETS))preset.add(new Option(item.name,key));
  let state;
  const {font:baseFont, radius:baseRadius, space:baseSpace, controlHeight:baseHeight}=NMK_TOKENS;
  const fields=[
    ['fontFamily','ฟอนต์', 'text', baseFont.ui[0]],
    ['fontSize','ตัวอักษร (px)','number',baseFont.roles.body[0],10,24],
    ['borderRadius','ขอบโค้ง (px)','number',baseRadius.lg,0,32],
    ['spacing','ระยะห่าง (px)','number',baseSpace['16'],4,40],
    ['componentSize','ความสูงคอนโทรล (px)','number',baseHeight.default,28,64]
  ];
  const font = () => state.fontFamily.replace(/[^\p{L}\p{M}\p{N} _-]/gu,'').trim() || baseFont.ui[0];
  const fontStack = () => [...new Set([font(), ...baseFont.ui.slice(1)])];
  const cssFont = () => fontStack().map(f=>f==='sans-serif'?f:'"'+f+'"').join(',');
  const controlRadius = () => Math.round(state.borderRadius*baseRadius.md/baseRadius.lg);
  const blend = (front,back) => {
    function lum(color) {
      const rgb=color.match(/[\da-f]{2}/gi).map(n=>parseInt(n,16)/255).map(n=>n<=.04045?n/12.92:((n+.055)/1.055)**2.4);
      return rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722;
    }
    const sorted=[lum(front),lum(back)].sort((a,b)=>a-b);
    return (sorted[1]+.05)/(sorted[0]+.05);
  };
  function reset() {
    state={modes:Object.fromEntries(modes.map(key=>[key,{...NMK_TOKENS.modes[key],...NMK_PRESETS[preset.value].modes[key]}]))};
    fields.forEach(([key,, ,fallback])=>state[key]=fallback);
    render();
  }
  function preview() {
    const canvas=by('preview'), colors=state.modes[mode.value];
    canvas.dataset.theme=mode.value;
    for(const [key,value] of Object.entries(colors))canvas.style.setProperty('--'+toCss(key),value);
    const uiStyle={
      '--font-ui':cssFont(),
      '--preview-size':state.fontSize+'px','--preview-space':state.spacing+'px',
      '--radius-lg':state.borderRadius+'px','--radius-md':controlRadius()+'px',
      '--height-default':state.componentSize+'px'
    };
    for(const [key,value] of Object.entries(uiStyle))canvas.style.setProperty(key,value);
    const pairs=[['ข้อความ','textPrimary','surface'],['ปุ่มหลัก','onPrimary','primary'],['ปุ่มลบ','onDanger','danger']];
    by('contrast').textContent=pairs.map(([label,a,b])=>{
      const score=blend(colors[a],colors[b]);
      return label+' '+score.toFixed(2)+':1'+(score<4.5?' (ต่ำกว่า 4.5)':'');
    }).join(' · ');
  }
  function control(label,type,value,oninput,min,max) {
    const wrapper=document.createElement('label');wrapper.className='field';wrapper.textContent=label;
    const input=document.createElement('input');input.type=type;input.value=value;
    if(type==='number'){input.min=min;input.max=max;}
    if(type==='text')input.maxLength=65;
    input.oninput=()=>{if(type==='number'&&(!input.validity.valid||!input.value))return;oninput(type==='number'?input.valueAsNumber:input.value);preview();};
    wrapper.append(input);return wrapper;
  }
  function render() {
    const values=state.modes[mode.value];
    by('colors').replaceChildren(...Object.keys(values).map(key=>control(key,'color',values[key],value=>values[key]=value)));
    by('dimensions').replaceChildren(...fields.map(([key,label,type,,min,max])=>control(label,type,state[key],value=>state[key]=value,min,max)));
    preview();
  }
  function cssExport() {
    const vars=modes.map(key=>(key==='light'?':root,[data-theme="light"]':'[data-theme="dark"]')+' {\n'+Object.entries(state.modes[key]).map(([name,value])=>'  --'+toCss(name)+': '+value+';').join('\n')+'\n}');
    vars.push(':root {\n  --font-ui: '+cssFont()+';\n  --font-size-ui: '+state.fontSize+'px;\n  --radius-lg: '+state.borderRadius+'px;\n  --radius-md: '+controlRadius()+'px;\n  --space-base: '+state.spacing+'px;\n  --height-default: '+state.componentSize+'px;\n}', 'body { font-family: var(--font-ui); font-size: var(--font-size-ui); }', '.card { padding: var(--space-base); }\n.btn { min-height: var(--height-default); }');
    return vars.join('\n\n')+'\n';
  }
  function qssExport() {
    const c=state.modes[mode.value];
    return [
      'QWidget { background: '+c.background+'; color: '+c.textPrimary+'; font-family: "'+font()+'"; font-size: '+state.fontSize+'px; }',
      'QFrame#card { background: '+c.surface+'; padding: '+state.spacing+'px; border-radius: '+state.borderRadius+'px; }',
      'QPushButton, QLineEdit, QComboBox { min-height: '+state.componentSize+'px; background: '+c.surface+'; border: 1px solid '+c.borderStrong+'; border-radius: '+controlRadius()+'px; padding: 0 8px; }',
      'QPushButton[tone="primary"] { background: '+c.primary+'; color: '+c.onPrimary+'; }',
      'QPushButton[tone="primary"]:hover { background: '+c.hover+'; }',
      'QPushButton[tone="danger"] { background: '+c.danger+'; color: '+c.onDanger+'; }',
      'QPushButton:focus, QLineEdit:focus, QComboBox:focus { border: 2px solid '+c.focus+'; }',
      'QPushButton:disabled { background: '+c.disabled+'; color: '+c.textMuted+'; }'
    ].join('\n')+'\n';
  }
  function save(name,text,type) {
    const url=URL.createObjectURL(new Blob([text],{type}));
    const link=document.createElement('a');link.href=url;link.download=name;link.click();
    setTimeout(()=>URL.revokeObjectURL(url),1200);
    by('message').textContent='สร้าง '+name+' แล้ว';
  }
  by('save-json').onclick=()=>{
    const tokens=structuredClone(NMK_TOKENS);
    tokens.version='1.1.0';tokens.modes=state.modes;
    tokens.font.ui=fontStack();tokens.font.roles.body[0]=state.fontSize;
    tokens.radius.lg=state.borderRadius;tokens.radius.md=controlRadius();
    tokens.space.base=state.spacing;tokens.controlHeight.default=state.componentSize;
    save('nmk-design-tokens.json',JSON.stringify(tokens,null,2)+'\n','application/json');
  };
  by('save-css').onclick=()=>save('nmk-variables.css',cssExport(),'text/css');
  by('save-qss').onclick=()=>save('nmk-'+mode.value+'.qss',qssExport(),'text/plain');
  by('controls').onsubmit=event=>event.preventDefault();
  by('reset').onclick=preset.onchange=reset;
  mode.onchange=render;
  reset();
})();
