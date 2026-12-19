// 十二辰晷. Run through zodiac.py. Requires @napi-rs/canvas 0.1.80.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const zlib = require('node:zlib')
const {createCanvas, loadImage, GlobalFonts} = require('@napi-rs/canvas')
const root = path.resolve(__dirname, '../..')
const out = process.argv[2]
const src = path.join(root, 'assets/art/aseprite/zodiac/source')
const template = path.join(root, 'assets/art/aseprite/stamp-templates/stamps128-v3/1x1_128x128.aseprite')
const names = '子鼠 丑牛 寅虎 卯兔 辰龙 巳蛇 午马 未羊 申猴 酉鸡 戌狗 亥猪'.split(' ')
const ids = 'rat ox tiger rabbit dragon snake horse ram monkey rooster dog pig'.split(' ')
const step = Math.PI / 6
const ink = '#393433', light = '#fffaf2'
const jobs = [], cards = []
const size = 128, big = 1280
const image = (n=size, h=n) => createCanvas(n, h)
const ctx = im => im.getContext('2d')
const pixels = im => ctx(im).getImageData(0, 0, im.width, im.height)
const write = (file, im) => fs.writeFileSync(path.join(out,file+'.png'), im.toBuffer('image/png'))
function layer(n, draw) {
  const im = image(n), c = ctx(im)
  c.imageSmoothingQuality = 'high'
  c.translate(n/2,n/2)
  draw(c)
  return im
}
function stack(...images) {
  const im = image(images[0].width)
  for (const input of images) ctx(im).drawImage(input,0,0)
  return im
}
function gray(im) {
  const p = pixels(im), d = p.data
  for (let i=0;i<d.length;i+=4) {
    d[i]=d[i+1]=d[i+2]=Math.round(30+.862*(.299*d[i]+.587*d[i+1]+.114*d[i+2]))
  }
  const result=image(im.width)
  ctx(result).putImageData(p,0,0)
  return result
}
function punched(im, cut) {
  const result=stack(im), c=ctx(result)
  c.globalCompositeOperation='destination-out'
  c.drawImage(cut,0,0)
  return result
}
function turn(c, a, fn) {
  c.save()
  c.rotate(a)
  fn()
  c.restore()
}
function line(c, x, y, x2, y2, color, width) {
  c.lineWidth=width; c.strokeStyle=color
  c.beginPath(); c.moveTo(x,y); c.lineTo(x2,y2); c.stroke()
}
function circle(c, r, color, w) {
  c.beginPath(); c.arc(0,0,r,0,2*Math.PI)
  c.lineWidth=w; c.strokeStyle=color; c.stroke()
}
function ring(c,r,w=1) {
  circle(c,r+w,light,w)
  circle(c,r,ink,w)
}
function ticks(c,r,count,len,w) {
  for(let i=0;i<count;i++) turn(c,i*2*Math.PI/count,()=>{
    const end=-r+len*(i%10===0?1:i%5===0 ? .72 : .37)
    line(c,w,-r,w,end,light,w)
    line(c,0,-r,0,end,ink,i%5?w:w*1.6)
  })
}
function diamond(c,y,s) {
  c.save(); c.translate(0,y); c.rotate(Math.PI/4)
  c.fillStyle=ink; c.fillRect(-s,-s,s*2,s*2)
  c.fillStyle=light; c.fillRect(-s*.55,-s*.55,s*1.1,s*1.1)
  c.restore()
}
// Read just the project's single-frame full-canvas, compressed RGBA template.
function readTemplate() {
  const f=fs.readFileSync(template), layers={}
  assert.equal(f.readUInt16LE(4),0xa5e0)
  assert.equal(f.readUInt16LE(8),size)
  assert.equal(f.readUInt16LE(10),size)
  const order=[]
  for(let pos=144;pos<f.length;){
    const len=f.readUInt32LE(pos), type=f.readUInt16LE(pos+4), b=pos+6
    assert(len>=6 && pos+len<=f.length)
    if(type===0x2004) order.push(f.toString('utf8',b+18,b+18+f.readUInt16LE(b+16)))
    if(type===0x2005) {
      assert.equal(f.readUInt16LE(b+7),2)
      const name=order[f.readUInt16LE(b)], im=image(), p=pixels(im)
      p.data.set(zlib.inflateSync(f.subarray(b+20,pos+len)))
      ctx(im).putImageData(p,0,0)
      layers[name]=im
    }
    pos+=len
  }
  for(const key of ['HP','Attack','Cost','Cutout','Corner guides']) assert(layers[key],key)
  return layers
}
// Same bitmap alphabet as stamps128.py, extended for EX.
const alphabet='0123456789-EX'
const shapes='0e11131519110e 040c040404040e 0e11010204081f 1e01010e01011e 02060a121f0202 1f10101e01011e 0e10101e11110e 1f010204080808 0e11110e11110e 0e11110f01010e 0000001f000000 1f10101e10101f 11110a040a1111'.split(' ')
function label(id) {
  const im=image(),c=ctx(im),dots=[]
  function glyph(x,hex){
    Buffer.from(hex,'hex').forEach((row,j)=>{
      for(let i=0;i<5;i++) if(row & (16>>i)) dots.push([2*(x+i),12+j*2])
    })
  }
  glyph(6,'15151515151515')
  Array.from(id.slice(3)).forEach((ch,i)=>glyph(12+6*i,shapes[alphabet.indexOf(ch)]))
  c.fillStyle='#080918d6'
  c.beginPath()
  for(const [x,y] of dots)c.rect(x-2,y-2,6,6)
  c.fill()
  c.fillStyle='#aec3e5'
  for(const [x,y] of dots)c.fillRect(x,y,2,2)
  return im
}
function saveLayers(name, layers) {
  const dir=path.join(out,name)
  fs.mkdirSync(dir)
  const records=layers.map(([key,im,visible=true],i)=>{
    write(name+'/'+i,im)
    return [key,visible]
  })
  jobs.push({name,layers:records})
}
function readGlyphs(atlas) {
  const n=atlas.width/4
  assert.equal(n,atlas.height/3)
  const im=image(atlas.width,atlas.height)
  ctx(im).drawImage(atlas,0,0)
  return ids.map((_,i)=>{
    const u=i%4*n,v=Math.floor(i/4)*n
    const d=ctx(im).getImageData(u,v,n,n).data
    let l=n,r=0,t=n,b=0
    for(let y=0;y<n;y++) for(let x=0;x<n;x++) if(d[(y*n+x)*4+3]>160) {
      l=Math.min(l,x); r=Math.max(r,x); t=Math.min(t,y); b=Math.max(b,y)
    }
    assert(r>l && b>t)
    return [u+l-2,v+t-2,r-l+5,b-t+5]
  })
}
const dialRadii = {low:282, high:486, outer:539, label:512}
const iconRadius = (dialRadii.low+dialRadii.high)/2
const dormantCards=[]
let base, rimTexture, atlas, boxes, templateLayers
function glyph(c,i,w,h,mirror=false) {
  const box=boxes[i],k=Math.min(w/box[2],h/box[3])
  const a=k*box[2],b=k*box[3]
  c.save()
  if(mirror)c.scale(-1,1)
  c.drawImage(atlas,...box,-a/2,-b/2,a,b)
  c.restore()
}
function edge(im) {
  const fx=image(im.width),c=ctx(fx)
  c.drawImage(im,0,1)
  c.globalCompositeOperation='source-in'; c.fillStyle='#fff8d8d0'
  c.fillRect(0,0,im.width,im.height)
  c.globalCompositeOperation='destination-out'; c.drawImage(im,0,0)
  return fx
}
// Search small translations before reducing the target size. Include a clear
// pixel around the opaque art to keep the four corners readable at native size.
function fit(i,badges){
  const safe=image(),s=ctx(safe)
  for(const dx of [-1,0,1]) for(const dy of [-1,0,1])s.drawImage(badges,dx,dy)
  const mask=pixels(safe).data, scale=i===2?1.30:1.15
  const offsets=[]
  for(let dy=-4;dy<=4;dy++)for(let dx=-5;dx<=5;dx++)offsets.push([dx,dy])
  offsets.sort(([a,b],[x,y])=>a*a+b*b-x*x-y*y)
  for(let shrink=0;shrink<=8;shrink++){
    const candidate=layer(size,c=>glyph(c,i,74*scale-shrink,65*scale-shrink))
    const data=pixels(candidate).data, dots=[]
    for(let p=3;p<data.length;p+=4)if(data[p]>22)dots.push(p)
    for(const [dx,dy] of offsets){
      const delta=(dx+dy*size)*4
      if(!dots.some(p=>mask[p+delta])) {
        const im=image()
        ctx(im).drawImage(candidate,dx,dy)
        return im
      }
    }
  }
  throw Error(names[i]+' label collision')
}
// A full glyph behind Art, using the same calligraphy as the dial.
function ziInscription() {
  return layer(size,c=>{
    c.font='128px Kai'
    c.textAlign='center'
    c.textBaseline='middle'
    const m=c.measureText('子')
    const w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight
    const h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent
    c.translate(1,5)
    c.scale(106/w,84/h)
    c.shadowColor='#31271f'
    c.shadowOffsetY=1
    c.shadowBlur=1.8
    c.fillStyle='#fff3dccc'
    c.fillText('子',m.actualBoundingBoxLeft-w/2,m.actualBoundingBoxAscent-h/2)
  })
}
function card(i){
  const ex=i===12, id=ex?'III-EX':'III-'+String(i+1).padStart(2,'0')
  const name='stamp_zodiac_'+(ex?'gnomon':ids[i])
  const {Cost,Attack,HP,Cutout}=templateLayers
  const corners=ex?[['ID',label(id)]]:[['ID',label(id)],['Cost',Cost],['Attack',Attack],['HP',HP]]
  const badges=stack(...corners.map(a=>a[1]))
  const ground=layer(size,c=>{
    // One unrotated patch of the actual dial per sign, with common scale and lighting.
    const x=622-Math.sin(i*step)*iconRadius, y=610-Math.cos(i*step)*iconRadius
    c.drawImage(base,x-64,y-64,128,128,-64,-64,128,128)
  })
  const engraving=layer(size,c=>{
    if(ex){
      c.translate(0,3);ring(c,52);ring(c,58);ticks(c,57,120,4,.75);return
    }
    turn(c,-i*step,()=>{
      c.translate(0,198)
      ring(c,146,.85)
      ring(c,249,.85);ring(c,252,.8)
      ticks(c,248,240,6,.72);ticks(c,144,240,6,.72)
      diamond(c,-251,2.2);diamond(c,-147,2.2)
    })
  })
  let art
  if(ex){
    art=layer(size,c=>{
      c.translate(0,3)
      c.beginPath();c.arc(0,0,49,0,Math.PI*2);c.clip()
      c.drawImage(base,328,316,588,588,-49,-49,98,98)
    })
  }else{
    art=fit(i,badges)
  }
  const fx=edge(art)
  const backdrop=[['Stone',ground],['Engraving',engraving]]
  if(ids[i]==='rat')backdrop.push(['子',ziInscription()])
  const surfaces=backdrop.map(([,im])=>im)
  const raw=stack(...surfaces,art,fx)
  const clean=punched(raw,Cutout), preview=punched(stack(raw,badges),Cutout)
  write(name,preview);write(name+'_art',clean)
  const layers=[...backdrop,['Art',art],['FX',fx]]
  if(!ex){
    const dormant=gray(stack(...surfaces,relief(art)))
    const tagged=punched(stack(dormant,gray(badges)),Cutout)
    dormantCards.push(tagged)
    layers.push(['Inactive',dormant,false])
    write(name+'_gray',tagged);write(name+'_gray_art',punched(dormant,Cutout))
  }
  layers.push(...corners)
  if(!ex)layers.push(['Inactive labels',gray(badges),false])
  const guide=ex?layer(size,c=>{c.strokeStyle='#76ffbb';c.strokeRect(-53.5,-53.5,46,17)}):templateLayers['Corner guides']
  layers.push(['Cutout',Cutout],['Corner guides',guide,false])
  saveLayers(name,layers)
  cards.push({id,name:ex?'晷针':names[i],stem:name,...(ex?{}:{cost:100,attack:6,health:8})})
  return preview
}

// Sample the sculpted outer band at twice its radial pitch. The old
// 540..622 px ring now occupies 581..622, preserving its outline and clouds.
function makeRim() {
  const n=rimTexture.width
  const tex=image(n)
  ctx(tex).drawImage(rimTexture,0,0)
  const src=pixels(tex).data, p=pixels(tex)
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
    const dx=x-622,dy=y-619, r=Math.hypot(dx,dy), to=(y*n+x)*4
    if(r>=622)continue
    if(r<553){p.data[to+3]=0;continue}
    const scale=(2*r-622)/r
    const u=622+dx*scale,v=619+dy*scale
    const a=Math.floor(u),b=Math.floor(v),s=u-a,t=v-b
    const index=4*(n*b+a)
    for(let k=0;k<3;k++){
      const m=index+k,j=m+n*4
      p.data[to+k]=(1-t)*((1-s)*src[m]+s*src[m+4])+t*((1-s)*src[j]+s*src[j+4])
    }
    p.data[to+3]=255*Math.min(1,(r-553)/21)
  }
  ctx(tex).putImageData(p,0,0)
  return layer(big,c=>c.drawImage(tex,-610,-610,1220,1220))
}
function colorize(im,color){
  const dest=image(im.width),c=ctx(dest)
  c.drawImage(im,0,0);c.globalCompositeOperation='source-in'
  c.fillStyle=color;c.fillRect(0,0,im.width,im.height)
  return dest
}
function relief(im){
  const n=im.width, dest=image(n),c=ctx(dest)
  const grad=c.createLinearGradient(0,0,n/2,n)
  grad.addColorStop(0,'#f5f3ef');grad.addColorStop(.55,'#e9e7e4');grad.addColorStop(1,'#d1d1d1')
  const mask=colorize(im,'#494645')
  c.shadowColor='#232127';c.shadowBlur=n===big?6:2
  for(const [x,y] of [[0,-1],[1,0],[-1,0]])c.drawImage(mask,x,y)
  c.shadowColor='transparent'
  c.drawImage(colorize(im,grad),0,0)
  return dest
}
const glowColors=['#eb76ff','#58baff','#55ff98','#ffcb41','#ff6744','#90ff57','#68a4ff','#3dfbfa','#ff9741','#ff6382','#ffc979','#ff62bd']
function sparkle(c,x,y,s,col){
 c.save();c.translate(x,y);c.fillStyle=col;c.beginPath()
 for(let i=0;i<8;i++){
  const a=i*Math.PI/4,r=i%2?s*.14:s
  c.lineTo(Math.cos(a)*r,Math.sin(a)*r*1.25)
 }
 c.closePath();c.fill();c.restore()
}
function awakened(icons){
 const {low,high,outer,label}=dialRadii
 const dark=layer(big,c=>{
  const g=c.createRadialGradient(0,0,0,0,0,855)
  for(const [p,col] of [[0,'#3919001a'],[.28,'#32170524'],[.345,'#2c17174a'],[.38,'#081023a3'],[.55,'#081326be'],[.62,'#1d1518ac'],[.68,'#090e219a'],[1,'#0b152791']])g.addColorStop(p,col)
  c.fillStyle=g;c.fillRect(-610,-610,1220,1220)
 })
 const radiance=layer(big,c=>{
  function glow(x,y,r,col,alpha){
   c.save();c.globalAlpha=alpha
   const g=c.createRadialGradient(x,y,0,x,y,r)
   g.addColorStop(0,col);g.addColorStop(1,col+'00')
   c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()
  }
  for(let i=0;i<12;i++)turn(c,-step*i,()=>{
    glow(0,-iconRadius,123,glowColors[i],.46)
    glow(0,-label,34,'#ffba44',.56)
  })
  glow(0,-2,250,'#ffc247',.25);glow(4,-234,98,'#ffee8e',.65)
 })
 const lit=layer(big,c=>{
  for(let i=0;i<12;i++){
    const f=colorize(icons[i],glowColors[i])
    c.shadowColor=glowColors[i];c.shadowBlur=22;c.drawImage(f,-640,-640)
    c.shadowBlur=6;c.drawImage(f,-640,-640)
    c.shadowBlur=0
    const rim=stack(f),b=ctx(rim)
    b.globalCompositeOperation='destination-out';b.drawImage(f,1.6,2.3)
    c.drawImage(colorize(rim,'#fffbdc'),-640,-640)
  }
 })
 const magic=layer(big,c=>{
  c.shadowColor='#ffaf23';c.shadowBlur=12
  for(const r of [low,high,outer,542,556])circle(c,r,'#ffbe47',3)
  c.shadowBlur=4
  for(const r of [low,high,outer,542,556])circle(c,r,'#fff3b7',1.5)
  ticks(c,555,240,10,1)
  for(let i=0;i<12;i++)turn(c,-i*step,()=>{
    c.textAlign='center';c.textBaseline='middle';c.font='41px Kai'
    c.fillStyle='#fff3ad';c.fillText(names[i][0],0,-label+2)
    turn(c,step/2,()=>{
      line(c,0,-low,0,-outer,'#fdd37c',1.6)
      c.fillStyle='#fff7ce'
      sparkle(c,0,-label,8,'#fff7ce')
      sparkle(c,0,-high,6,'#fffadf')
    })
    sparkle(c,0,-low,i%3===0?16:8,'#fff5c8')
  })
  circle(c,58,'#ffdf80',2);circle(c,43,'#fff3b0',2)
  c.shadowBlur=14;c.shadowColor='#ffcf58'
  line(c,4,-173,5,-231,'#ffea99',4)
  sparkle(c,5,-232,28,'#fffdd5')
  line(c,-55,-232,66,-232,'#fff4bb',1.3)
  let seed=374
  function rnd(){seed=seed*16807%2147483647;return seed/2147483647}
  for(let j=0;j<635;j++){
   const a=rnd()*Math.PI*2,r=[low,high,outer,552][j%4]+(rnd()-.5)*54
   c.globalAlpha=.42+.58*rnd();sparkle(c,Math.sin(a)*r,Math.cos(a)*r,rnd()**5*4.7+1.1,'#fff1ae')
  }
 })
 return [['Dusk',dark,false],['Aura',radiance,false],['Zodiac light',lit,false],['Sun fire',magic,false]]
}
function dial(){
  const name='stamp_zodiac_sundial'
  const {low,high,outer,label}=dialRadii
  const body=layer(big,c=>{
    c.fillStyle='#fff3da';c.fillRect(-640,-640,1280,1280)
    c.drawImage(base,12,0,1220,1220,-610,-610,1220,1220)
    c.save();c.beginPath();c.arc(0,0,294,0,Math.PI*2);c.clip()
    c.drawImage(base,540,150,160,160,-294,-294,588,588)
    c.restore()
  })
  const rim=makeRim()
  const pin=layer(big,c=>{
    c.beginPath();c.arc(0,0,294,0,Math.PI*2);c.clip()
    c.drawImage(base,328,316,588,588,-294,-294,588,588)
  })
  const engraving=layer(big,c=>{
    // The stone already contains the fine incised line around the hub.
    ring(c,high,1.8);ring(c,outer,1.8)
    ticks(c,555,240,11,1.45)
    for(let i=0;i<12;i++)turn(c,-step*i,()=>{
      turn(c,step/2,()=>{
        line(c,2,-low,2,-outer,light,1.7)
        line(c,0,-low,0,-outer,ink,2)
        diamond(c,-label,5.5)
      })
      c.textAlign='center';c.textBaseline='middle';c.font='41px Kai'
      c.fillStyle=light;c.fillText(names[i][0],0,-label+4)
      c.fillStyle=ink;c.fillText(names[i][0],0,-label+2)
    })
  })
  const cut=layer(big,c=>{
    c.fillStyle='#364156'
    for(let i=0;i<4;i++)turn(c,i*Math.PI/2,()=>{
      for(let j=0;j<40;j++){
        c.beginPath();c.arc((j+.5)*32-640,-640,9.5,0,Math.PI*2);c.fill()
      }
    })
  })
  // In local twelve-o'clock coordinates every animal faces left.
  const symbols=ids.map((key,i)=>[key,layer(big,c=>{
    c.rotate(-i*step);c.translate(0,-iconRadius)
    c.shadowColor='#fff9dd';c.shadowOffsetY=2;c.shadowBlur=1
    glyph(c,i,i===2?174:162,147,i>=6&&i<=10)
  })])
  const surfaces=[['Stone',body],['Rim',rim],['Gnomon',pin],['Engraving',engraving]]
  const plate=stack(body,rim,pin,engraving)
  const icons=symbols.map(part=>part[1])
  const raw=stack(plate,...icons)
  const disabled=gray(stack(plate,relief(stack(...icons))))
  const fx=awakened(icons)
  saveLayers(name,[...surfaces,...symbols,['Inactive',disabled,false],...fx,['Cutout',cut],['Corner guides',image(big),false]])
  const active=punched(raw,cut)
  write(name+'_awakened',punched(stack(raw,...fx.map(part=>part[1])),cut))
  write(name,active);write(name+'_gray',punched(disabled,cut))
  const small=image(512)
  ctx(small).imageSmoothingQuality='high'
  ctx(small).drawImage(active,0,0,512,512)
  write(name+'_512',small)
  return active
}
function sheet(cards,n=2){
  const out=image(576*n,432*n),c=ctx(out)
  c.fillStyle='#1d2b37';c.fillRect(0,0,out.width,out.height)
  c.imageSmoothingEnabled=false
  cards.forEach((im,i)=>c.drawImage(im,(8+i%4*144)*n,(8+Math.floor(i/4)*144)*n,128*n,128*n))
  return out
}
async function main(){
  if(!GlobalFonts.registerFromPath(process.env.ZODIAC_FONT||'C:/Windows/Fonts/simkai.ttf','Kai'))throw Error('Set ZODIAC_FONT to a Chinese Kai font')
  templateLayers=readTemplate()
  ;[base,rimTexture,atlas]=await Promise.all(['dial','rim','glyphs'].map(key=>loadImage(path.join(src,key+'.png'))))
  assert.equal(base.width,1254);assert.equal(base.height,1254);assert.equal(rimTexture.width,1254);assert.equal(rimTexture.height,1254)
  boxes=readGlyphs(atlas)
  const previews=ids.map((_,i)=>card(i))
  card(12)
  write('preview',sheet(previews))
  write('preview_gray',sheet(dormantCards))
  write('preview_1x',sheet(previews,1))
  dial()
  fs.writeFileSync(path.join(out,'jobs.json'),JSON.stringify({jobs,cards}))
}
main().catch(e=>{console.error(e);process.exitCode=1})

