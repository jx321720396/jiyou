// Run from this directory with Node and @napi-rs/canvas 0.1.80.
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const fs=require('node:fs')
process.chdir(__dirname)
GlobalFonts.registerFromPath('C:/Windows/Fonts/simkai.ttf','Kai')
const names='子鼠 丑牛 寅虎 卯兔 辰龙 巳蛇 午马 未羊 申猴 酉鸡 戌狗 亥猪'.split(' ')
const pi=Math.PI,step=pi/6,ink='#493728',lit='#fff4d7',gold='#b88946'
let c,stone,icons
function canvas(n,h=n){let im=createCanvas(n,h);c=im.getContext('2d');c.translate(n/2,h/2);return im}
function save(im,name){fs.writeFileSync(name+'.png',im.toBuffer('image/png'))}
function line(x,y,a,b,col=ink,w=2){
 c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(x,y);c.lineTo(a,b);c.stroke()
}
function circ(r,col=ink,w=2){
 c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.arc(0,0,r,0,pi*2);c.stroke()
}
function ring(r){circ(r+2,lit,2);circ(r,ink,2)}
function text(s,y,size,font='Kai',col=ink,x=0){
 c.textAlign='center';c.textBaseline='middle';c.font=size+'px '+font
 c.fillStyle=lit;c.fillText(s,x,y+1.5);c.fillStyle=col;c.fillText(s,x,y)
}
function turn(a,draw){c.save();c.rotate(a);draw();c.restore()}
function frame(n,m,k){
 const l=n/2-m
 c.save();c.fillStyle='#fff3d9';c.fillRect(-n/2,-n/2,n,n);c.globalCompositeOperation='destination-out'
 for(let q=0;q<4;q++)turn(q*pi/2,()=>{
  for(let i=0;i<k;i++){c.beginPath();c.arc((i+.5)*n/k-n/2,-n/2,n/k*.29,0,pi*2);c.fill()}
 })
 c.restore();c.beginPath();c.rect(-l,-l,l*2,l*2);c.clip()
}
function sprite(i,w,h,x=0,y=0){
 const b=boxes[i],f=Math.min(w/b[2],h/b[3]),a=f*b[2],d=f*b[3]
 c.save();c.shadowColor='#fff9d9';c.shadowOffsetY=2;c.shadowBlur=1
 c.drawImage(icons,...b,x-a/2,y-d/2,a,d);c.restore()
}
const boxes=[]
function sprites(){
 const a=canvas(1448,1086)
 c.drawImage(icons,-724,-543)
 for(let i=0;i<12;i++){
  let u=i%4*362,v=Math.floor(i/4)*362,p=c.getImageData(u,v,362,362).data
  let l=361,r=0,t=361,b=0
  for(let y=0;y<362;y++)for(let x=0;x<362;x++)if(p[(y*362+x)*4+3]>160){
   l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y)
  }
  boxes.push([u+l-2,v+t-2,r-l+5,b-t+5])
 }
 console.log(boxes)
}
function gray(img){
 const d=img.getContext('2d'),p=d.getImageData(0,0,img.width,img.height)
 for(let i=0;i<p.data.length;i+=4){
  let v=(.299*p.data[i]+.587*p.data[i+1]+.114*p.data[i+2])*.79+49
  p.data[i]=p.data[i+1]=p.data[i+2]=v
 }
 d.putImageData(p,0,0)
}
function ticks(r,count,len){
 for(let i=0;i<count;i++)turn(i*2*pi/count,()=>{
  let a=i%10===0?len:i%5===0?len*.75:len*.36
  line(1,-r,1,a-r,lit,2);line(0,-r,0,a-r,ink,i%5?1.4:3)
 })
}
function diamond(y,s){
 c.save();c.translate(0,y);c.rotate(pi/4);c.fillStyle=ink;c.fillRect(-s,-s,2*s,2*s)
 c.fillStyle=gold;c.fillRect(-s+2,-s+2,2*s-4,2*s-4);c.restore()
}
function dial(){
 let im=canvas(1280)
 frame(1280,29,40)
 c.fillStyle='#172737';c.fillRect(-640,-640,1280,1280)
 for(let i=0;i<4;i++)turn(i*pi/2,()=>{
  c.strokeStyle=gold;c.lineWidth=2;c.strokeRect(-602,-602,1204,1204)
  c.save();c.translate(-502,-502);c.rotate(-pi/4)
  for(let j of [-1,1]){c.save();c.scale(j,1);c.beginPath();c.moveTo(0,28);c.bezierCurveTo(19,-42,89,-13,58,18);c.bezierCurveTo(42,31,32,6,47,6);c.stroke();line(74,20,135,20,gold);c.restore()}
  diamond(-19,10);c.restore()
 })
 c.save();c.beginPath();c.arc(0,0,597,0,pi*2);c.clip()
 c.drawImage(stone,-610,-601,1220,1220)
 for(const r of [305,312,468,521,583,591])ring(r)
 circ(597,ink,10);circ(594,gold,4)
 ticks(581,240,23)
 for(let i=0;i<24;i++)turn(-i*step/2,()=>text(''+i,-539,26,'Georgia'))
 for(let i=0;i<12;i++)turn(-i*step,()=>{
  turn(step/2,()=>{line(2,-313,2,-521,lit);line(0,-313,0,-521);diamond(-494,5)})
  text(names[i][0],-490,41)
  sprite(i,157,128,0,-389)
 })
 c.restore()
 return im
}
function single(i){
 const im=canvas(384)
 frame(384,16,24)
 const u=i%4,v=Math.floor(i/4)
 c.drawImage(stone,14+u*292,6+v*14,269,269,-176,-176,352,352)
 turn(-i*step,()=>{
  c.save();c.translate(0,580)
  for(const r of [431,438,724,731])ring(r)
  ticks(721,240,21);ticks(428,240,17)
  diamond(-724,7);diamond(-438,6)
  c.restore()
 })
 sprite(i,222,195)
 return im
}
async function build(){
 stone=await loadImage('stone.png');icons=await loadImage('glyphs.png')
 sprites()
 const im=dial()
 save(im,'active');gray(im);save(im,'inactive')
 const sheet=canvas(1640,1240),ctx=c
 ctx.fillStyle='#182633';ctx.fillRect(-820,-620,1640,1240)
 for(let i=0;i<12;i++){
  const card=single(i),key='III-'+String(i+1).padStart(2,'0')
  save(card,key);ctx.drawImage(card,-792+i%4*400,-592+Math.floor(i/4)*400)
  gray(card);save(card,key+'-gray')
 }
 save(sheet,'album')
 const sheet2=canvas(1640,1240)
 c.fillStyle='#182633';c.fillRect(-820,-620,1640,1240)
 for(let i=0;i<12;i++)c.drawImage(await loadImage('III-'+String(i+1).padStart(2,'0')+'-gray.png'),-792+i%4*400,-592+Math.floor(i/4)*400)
 save(sheet2,'album_gray')
 const hub=canvas(640);frame(640,20,30);c.drawImage(stone,321,315,607,607,-300,-300,600,600);save(hub,'III-EX')
 const preview=canvas(960,480)
 c.fillStyle='#12202a';c.fillRect(-480,-240,960,480)
 c.drawImage(await loadImage('active.png'),-475,-235,470,470)
 c.drawImage(sheet,2,-181,477,361)
 save(preview,'check')
}
build().catch(e=>{console.error(e);process.exitCode=1})

