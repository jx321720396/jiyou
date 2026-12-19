// Read the 8-bit, non-interlaced RGB master for a deep-sea stamp.
function readRgb(file){
 const fs=require('fs'),z=require('zlib'),assert=require('assert')
 const b=fs.readFileSync(file),w=b.readUInt32BE(16),h=b.readUInt32BE(20),parts=[]
 assert(b[24]===8&&b[25]===2&&b[28]===0&&(w===h*2||w===h))
 for(let i=8;i<b.length;i+=12+b.readUInt32BE(i)){
  if(b.toString('ascii',i+4,i+8)==='IDAT')parts.push(b.subarray(i+8,i+8+b.readUInt32BE(i)))
 }
 const d=z.inflateSync(Buffer.concat(parts)),stride=w*3,rgb=Buffer.alloc(stride*h)
 for(let y=0;y<h;y++){
  const filter=d[y*(stride+1)]
  for(let x=0;x<stride;x++){
   const i=y*stride+x,a=x>=3?rgb[i-3]:0,b=rgb[i-stride]||0,c=x>=3?rgb[i-stride-3]||0:0
   const p=a+b-c,A=Math.abs(p-a),B=Math.abs(p-b),C=Math.abs(p-c)
   rgb[i]=d[i+y+1]+[0,a,b,(a+b)>>1,A<=B&&A<=C?a:B<=C?b:c][filter]
  }
 }
 return {w,h,rgb}
}

// Quantise underwater scenes to a shared ramp.
module.exports=function deepSea(name,dot,width=256){
 const round=Math.round
 const {w,h,rgb}=readRgb(require('path').join(__dirname,'../../assets/art/aseprite/voyage/',name+'.png'))
 require('assert').strictEqual(w*128,h*width)
 const palette='010510 020b19 041021 05172c 082037 092a42 0b354e 104260 104e68 042337 033044 043e51 044e5d 065e6b 00767c 008f8b 00aaa0 0dc7b4 24e8ce 77ffe6'.split(' ').map(s=>parseInt(s,16))
 if(name==='mermaid_square')palette.push(0x000000)
 if(name==='mermaid_square'||name==='tempest')palette.push(0xaffff0,0xecfff9)
 // Give tiny points of reflected light and fish silhouettes priority over the midtones.
 for(let y=0;y<128;y++)for(let x=0;x<width;x++){
  let r=0,g=0,b=0,n=0,lo=255,hi=0
  for(let j=round(y*h/128);j<round((y+1)*h/128);j++){
   for(let i=round(x*w/width);i<round((x+1)*w/width);i++){
    const k=3*(j*w+i)
    r+=rgb[k];g+=rgb[k+1];b+=rgb[k+2];n++
    lo=Math.min(lo,rgb[k+1]);hi=Math.max(hi,rgb[k+1])
   }
  }
  r/=n;g/=n;b/=n
  const lift=hi>100&&g>hi*.34?.41*(hi-g):lo<12&&g<41&&y<32?-.38*(g-lo):0
  const sun=Math.max(0,1-Math.abs(x-61)/70)*Math.max(0,1-y/46)
  const light=name==='leviathan'&&y<43-x*.18&&g>19?sun*24:0
  g=g*1.14+lift+light;b=b*1.16+lift*.63+light*.85
  let nearest=0,best=Infinity
  for(const c of palette){
   const d=(r-(c>>16))**2+(g-(c>>8&255))**2+(b-(c&255))**2
   if(d<best){best=d;nearest=c}
  }
  dot(x,y,nearest*256+255)
 }
}
