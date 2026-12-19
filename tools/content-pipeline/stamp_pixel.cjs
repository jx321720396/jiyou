module.exports=function(drawSeries){
const fs=require('fs'),z=require('zlib'),assert=require('assert')
const root=require('path').resolve(__dirname,'../../assets/art')+'/',tau=Math.PI*2
function u(n){let b=Buffer.alloc(4);b.writeUInt32BE(n>>>0);return b}
function chunk(t,d){let b=Buffer.concat([Buffer.from(t),d]);return Buffer.concat([u(d.length),b,u(z.crc32(b))])}
function png(w,h,a){
 let b=Buffer.alloc((w*4+1)*h)
 a.forEach((v,i)=>b.writeUInt32BE(v,i*4+1+Math.floor(i/w)))
 return Buffer.concat([Buffer.from('89504e470d0a1a0a','hex'),chunk('IHDR',Buffer.concat([u(w),u(h),Buffer.from([8,6,0,0,0])])),chunk('IDAT',z.deflateSync(b)),chunk('IEND',Buffer.alloc(0))])
}
function mask(w,h){
 let b=fs.readFileSync(root+'aseprite/stamp-templates/stamps128-v3/'+w/128+'x'+h/128+'_'+w+'x'+h+'_mask.png'),parts=[]
 assert(b[24]===8&&b[25]===0)
 for(let i=8;i<b.length;i+=12+b.readUInt32BE(i))if(b.toString('ascii',i+4,i+8)==='IDAT')parts.push(b.subarray(i+8,i+8+b.readUInt32BE(i)))
 let d=z.inflateSync(Buffer.concat(parts)),m=Buffer.alloc(w*h)
 for(let i=0;i<m.length;i++){
 let y=Math.floor(i/w),a=i%w?m[i-1]:0,c=i%w&&y?m[i-w-1]:0,b=m[i-w]||0,p=a+b-c,A=Math.abs(p-a),B=Math.abs(p-b),C=Math.abs(p-c)
 m[i]=d[i+y+1]+[0,a,b,(a+b)>>1,A<=B&&A<=C?a:B<=C?b:c][d[y*(w+1)]]
 }
 assert(m.includes(0)&&m.includes(255));return m
}
let W,H,im,seed
const rnd=()=>((seed=seed*16807%2147483647)/2147483647)
const [K,N,B,T,V,M,I,G,Y,O,R,D,F,S,L,A,P,U,Z,X]='11162b 1c2c48 335479 166275 289590 74d6bd fff1c4 d58a39 ffce68 9f512d c44235 512c39 e8945e ffc690 997265 544173 9563a3 342450 17142f d5bb9b'.split(' ').map(x=>parseInt(x+'ff',16))
const round=Math.round,cos=Math.cos,sin=Math.sin
function dot(x,y,c){x=round(x);y=round(y);if(x>=0&&y>=0&&x<W&&y<H)im[y*W+x]=c}
function rect(c,x,y,w,h){for(let j=0;j<h;j++)for(let i=0;i<w;i++)dot(x+i,y+j,c)}
function line(c,x,y,a,b,n=1){let l=Math.ceil(Math.max(Math.abs(a-x),Math.abs(b-y)))||1;for(let i=0;i<=l;i++)rect(c,x+(a-x)*i/l,y+(b-y)*i/l,n,n)}
function path(c,...p){for(let i=2;i<p.length;i+=2)line(c,...p.slice(i-2,i+2))}
function poly(c,...p){
 for(let y=0;y<H;y++){
 let xs=[]
 for(let i=0;i<p.length;i+=2){let j=(i+2)%p.length,a=p[i+1],b=p[j+1];if((a<=y)!=(b<=y))xs.push(p[i]+(y-a)*(p[j]-p[i])/(b-a))}
 xs.sort((a,b)=>a-b);for(let i=1;i<xs.length;i+=2)line(c,xs[i-1],y,xs[i],y)
 }path(c,...p,p[0],p[1])
}
function oval(c,x,y,r,s=r){for(let j=-s;j<=s;j++){let d=round(r*Math.sqrt(1-j*j/s/s));line(c,x-d,y+j,x+d,y+j)}}
function ring(c,x,y,r,s=r){for(let t=0;t<tau;t+=.45/Math.max(r,s))dot(x+r*cos(t),y+s*sin(t),c)}
function star(x,y,r,c=I){poly(c,x,y-r,x+1,y-1,x+r,y,x+1,y+1,x,y+r,x-1,y+1,x-r,y,x-1,y-1)}
function box(c,x,y,w,h){path(c,x,y,x+w,y,x+w,y+h,x,y+h,x,y)}
function sea(h,night=false){
 for(let j=0;j<H;j++)rect(j<h?(night?[K,N,B,T]:[T,V,M,Y])[Math.floor(j/h*4)]:[V,T,N,K][Math.floor((j-h)/(H-h)*4)],0,j,W,1)
 oval(night?M:I,W*.7,h-10,Math.min(13,Math.floor(h/3)))
 for(let i=0;i<W;i++){let x=rnd()*W,y=rnd()*h;rect(night?B:I,x,y,night?1:rnd()*9,1)}
 for(let i=0;i<W*2;i++){let x=rnd()*W,y=h+rnd()*(H-h);rect(Math.abs(x-W*.7)<8&&i%2?Y:[M,V,B,T][i%4],x,y,rnd()*6,1)}
}
function frame(tarot){
 let w=W-1,h=H-1
 for(let j=0;j<5;j++)box([K,K,tarot?U:N,G,K][j],j,j,w-j*2,h-j*2)
 for(let x of [6,w-6])for(let y of [6,h-6]){
 let a=x===6?1:-1,b=y===6?1:-1
 path(Y,x+a*8,y-1*b,x-a,y-b,x-a,y+b*8)
 star(x+a,y+b,3,G);dot(x+a,y+b,I)
 }
}
let cards=[]
function card(id,w,h,draw,series='voyage',{framed=true,pixelSize=2}={}){
 assert(pixelSize===1||pixelSize===2)
 const width=w*128,height=h*128
 W=width/pixelSize;H=height/pixelSize;seed=152+cards.length;im=new Uint32Array(W*H).fill(K)
 draw()
 if(framed)frame(series==='tarot')
 const a=new Uint32Array(width*height),m=mask(width,height)
 for(let i=0;i<a.length;i++)a[i]=im[Math.floor(i%width/pixelSize)+Math.floor(i/(width*pixelSize))*W]
 let dir=root+'sprites/'+series+'/',name='stamp_'+series+'_'+id
 fs.mkdirSync(dir,{recursive:true})
 fs.writeFileSync(dir+name+'_art.png',png(width,height,a))
 for(let i=0;i<a.length;i++)if(!m[i])a[i]=0
 fs.writeFileSync(dir+name+'.png',png(width,height,a))
 cards.push({a,w:width,h:height,name})
}
function sheet(series,cols,cw,ch){
 if(series==='voyage'){
  const rows=[[0,1,2,3,4,18,21],[8,11,20],[5,6,7,9,19],[12,13,14,15],[16,10,17]]
  assert.deepStrictEqual(rows.flat().sort((a,b)=>a-b),cards.map((_,i)=>i))
  let w=1072,h=944,a=new Uint32Array(w*h).fill(0x242533ff),y=8
  for(let row of rows){
   let x=(w-row.reduce((s,i)=>s+cards[i].w+8,0)+8)/2
   for(let i of row){
    let {a:b,w:v,h:u}=cards[i]
    b.forEach((c,j)=>{if(c)a[x+j%v+w*(y+Math.floor(j/v))]=c})
    x+=v+8
   }
   y+=cards[row[0]].h+8
  }
  fs.mkdirSync(root+'aseprite/voyage',{recursive:true})
  fs.writeFileSync(root+'aseprite/voyage/preview.png',png(w,h,a))
  return
 }
 let w=cols*cw,h=Math.ceil(cards.length/cols)*ch,a=new Uint32Array(w*h).fill(0x242533ff)
 cards.forEach(({a:b,w:v,h:u},i)=>{
 let x=i%cols*cw+(cw-v)/2,y=Math.floor(i/cols)*ch+(ch-u)/2
 b.forEach((c,j)=>{if(c)a[x+j%v+w*(y+Math.floor(j/v))]=c})
 })
 let dir=root+'aseprite/'+series+'/'
 fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(dir+'preview.png',png(w,h,a));console.log(series,cards.length);cards=[]
}
function brass(x,y,r){
 oval(K,x,y,r+1);oval(O,x,y,r);oval(Y,x,y-1,r-1);oval(G,x,y,r-2);ring(I,x,y-1,r-3)
}

drawSeries({K,N,B,T,V,M,I,G,Y,O,R,D,F,S,L,A,P,U,Z,X,tau,rnd,round,cos,sin,dot,rect,line,path,poly,oval,ring,star,box,sea,card,sheet,brass,dims:()=>[W,H,im]})
}

