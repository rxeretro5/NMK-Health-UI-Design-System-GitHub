/* ZIP32 stored entries. UTF-8 filenames and CRC-32 per PKWARE APPNOTE. */
(() => {
  const polynomial=0xedb88320;
  const table=Uint32Array.from({length:256},(_,n)=>{
    for(let i=0;i<8;i++) n=(n>>>1)^((n&1)?polynomial:0);
    return n>>>0;
  });
  function crc32(bytes) {
    let crc=0xffffffff;
    for(const byte of bytes) crc=(crc>>>8)^table[(crc^byte)&255];
    return (crc^0xffffffff)>>>0;
  }
  function header(size,values) {
    const bytes=new Uint8Array(size), view=new DataView(bytes.buffer);
    for(const [offset,length,value] of values) {
      if(length===4)view.setUint32(offset,value,true);
      else view.setUint16(offset,value,true);
    }
    return bytes;
  }
  window.NMKZip = function(entries) {
    if(entries.length>65535)throw new Error('Too many ZIP entries');
    const files=[],directory=[];
    let offset=0, directorySize=0;
    const encoder=new TextEncoder();
    for(const [path,bytes] of entries) {
      if(path.startsWith('/')||path.split('/').some(segment=>segment==='..'||segment==='')||path.includes('\\'))throw new Error('Invalid ZIP member');
      const name=encoder.encode(path), crc=crc32(bytes), total=30+name.length+bytes.length;
      if(name.length>65535||offset+total>0xffffffff)throw new Error('ZIP entry is too large');
      const local=header(30,[[0,4,0x04034b50],[4,2,20],[6,2,0x800],[12,2,33],[14,4,crc],[18,4,bytes.length],[22,4,bytes.length],[26,2,name.length]]);
      const index=header(46,[[0,4,0x02014b50],[4,2,20],[6,2,20],[8,2,0x800],[14,2,33],[16,4,crc],[20,4,bytes.length],[24,4,bytes.length],[28,2,name.length],[42,4,offset]]);
      files.push(local,name,bytes);directory.push(index,name);
      offset+=total;directorySize+=46+name.length;
    }
    const end=header(22,[[0,4,0x06054b50],[8,2,entries.length],[10,2,entries.length],[12,4,directorySize],[16,4,offset]]);
    return new Blob([...files,...directory,end],{type:'application/zip'});
  };
})();
