const fs=require('node:fs/promises');
const path=require('node:path');
const sharp=require('sharp');
const root=path.resolve(__dirname,'..');
const put=async(file,buffer)=>fs.writeFile(path.join(root,file),buffer);
(async()=>{
 const logoFolder=path.join(root,'brand/logos');
 const files=(await fs.readdir(logoFolder)).filter(file=>file.endsWith('.svg'));
 for(const file of files){
   const svg=await fs.readFile(path.join(logoFolder,file));
   await put('brand/logos/'+file.replace(/svg$/,'png'),await sharp(svg,{density:144}).png().toBuffer());
 }
 for(const name of ['healthcare-header','sample-map']){
   const file=path.join(root,'assets/backgrounds',name+'.svg');
   await put('assets/backgrounds/'+name+'.png',await sharp(await fs.readFile(file)).png().toBuffer());
 }
 const symbol=await fs.readFile(path.join(logoFolder,'symbol.svg'));
 const sizes=[16,24,32,48,64,128,256], dir=Buffer.alloc(6+16*sizes.length), frames=[];
 dir.writeUInt16LE(1,2);
 dir.writeUInt16LE(sizes.length,4);
 let offset=dir.length;
 for(const [index,size] of sizes.entries()){
   const frame=await sharp(symbol,{density:192}).resize(size,size).png().toBuffer();
   const i=6+16*index;
   dir[i]=dir[i+1]=size===256?0:size;
   dir.writeUInt16LE(1,i+4);dir.writeUInt16LE(32,i+6);
   dir.writeUInt32LE(frame.length,i+8);dir.writeUInt32LE(offset,i+12);
   offset+=frame.length;frames.push(frame);
 }
 await put('brand/app_icons/nmk-health.ico',Buffer.concat([dir,...frames]));
 const t=JSON.parse(await fs.readFile(path.join(root,'design_tokens/design_tokens.json'),'utf8'));
 const rect=(x,y,w,h,fill,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+fill+'"/>';
 const text=(x,y,value,size,color='#13343E',weight=400)=>'<text x="'+x+'" y="'+y+'" fill="'+color+'" font-weight="'+weight+'" font-size="'+size+'">'+value+'</text>';
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="1520" height="1300" viewBox="0 0 1520 1300"><g font-family="Segoe UI, sans-serif">';
 svg+=rect(0,0,1520,1300,'#edf6f6')+rect(0,0,1520,118,'#07535A')+text(40,58,'NMK Health UI · Color System',35,'#fff',700)+text(41,94,'Semantic roles and shade families',18,'#D7FBF2');
 Object.entries(t.modes).forEach(([mode,values],index)=>{
   const x=40+index*730,y=144;
   svg+=rect(x,y,710,570,values.surface,18)+text(x+19,y+40,mode.toUpperCase(),22,values.textPrimary,700);
   Object.entries(values).forEach(([key,fill],i)=>{
     const a=x+18+(i%4)*169,b=y+65+Math.floor(i/4)*69;
     svg+=rect(a,b,157,27,fill,5)+text(a,b+44,key+' '+fill,12,values.textPrimary);
   });
 });
 Object.entries(t.shades).forEach(([family,values],index)=>{
   const y=755+index*83;
   svg+=text(40,y,family.toUpperCase(),16,'#13343E',700);
   Object.entries(values).forEach(([key,fill],i)=>{
     const x=40+i*132;
     svg+=rect(x,y+9,122,28,fill,4)+text(x,y+55,key+' '+fill,12);
   });
 });
 svg+='</g></svg>';
 await put('design_tokens/color_palette.png',await sharp(Buffer.from(svg)).png().toBuffer());
 const icons=JSON.parse(await fs.readFile(path.join(root,'assets/icons/manifest.json'),'utf8'));
 for(const {path:file} of icons){
   const source=(await fs.readFile(path.join(root,file),'utf8')).replaceAll('currentColor','#07535A');
   const channel=(await sharp(Buffer.from(source)).stats()).channels.at(-1);
   if(channel.max<100||channel.min!==0)throw Error('Unexpected icon alpha '+file);
 }
 console.log('Sharp rendered '+icons.length+' icons, 10 PNG logos, 2 backgrounds, palette and 7-frame ICO.');
})().catch(e=>{console.error(e);process.exitCode=1;});

