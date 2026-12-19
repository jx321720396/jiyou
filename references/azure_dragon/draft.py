from pathlib import Path
import random,math,subprocess,tempfile
from PIL import Image,ImageDraw,ImageFilter
here=Path(__file__).resolve().parent
rng=random.Random(707)
layers={}
def new(name):
    global im,d
    im=Image.new('RGBA',(64,64))
    d=ImageDraw.Draw(im)
    layers[name]=im
def p(c,*xy):d.polygon(xy,c)
def l(c,*xy,n=1):d.line(xy,c,width=n,joint='curve')
def dot(c,x,y,r=1):d.ellipse((x-r,y-r,x+r,y+r),c)
K='#051127';D='#0a3150';T='#086064';A='#029790';C='#38d0aa';H='#a4ffd4';Y='#ffe18a';G='#ec9e41';B='#a85126';W='#fffbd8'
new('Night')
d.rectangle((0,0,63,63),K)
for r,c in [(34,'#091935'),(27,'#102947'),(21,'#19425d')]:dot(c,28,33,r)
for _ in range(85):
    d.point((rng.randrange(64),rng.randrange(64)),rng.choice([D,T,'#aac0bb']))
dot('#ecab56',25,31,17);dot('#ffdf98',25,31,16)
for y in [33,35,39,40,44]:
    l('#e9994a',12,y,30,y)
for x,y in [(4,42),(12,54),(54,22),(60,44),(31,60)]:
    for c,h in [(K,0),('#20445b',1),(D,2)]:
        for a,r in [(-7,3),(0,6),(6,4)]:dot(c,x+a,y+h,r)
        l(c,x-15,y+h+2,x+12,y+h+2,n=3)
new('Seven stars')
stars=[(4,33),(6,24),(12,21),(14,16),(20,17),(24,14),(30,15)]
d.line(stars,'#9e995b')
for x,y in stars:dot(Y,x,y);d.point((x,y),W)
new('Scales')
path=[(36,32),(46,33),(51,38),(51,44),(47,50),(38,54),(31,56),(28,62),(30,67)]
for color,width in [(K,18),(Y,15),(B,12),(D,11)]:
    d.line(path,color,width=width,joint='curve')
for j in range(3):
    for i,(x,y) in enumerate([(44,31),(48,33),(51,36),(53,39),(54,43),(53,47),(51,50),(48,53),(45,55),(41,56),(37,57),(34,58),(32,61),(32,64)]):
        dx,dy=(0,1) if i<2 else (-1,0) if i<7 else (0,-1) if i<11 else (-1,0)
        x+=dx*(j*3-3);y+=dy*(j*3-3)
        dot(K,x,y,3);dot([A,T,D][j],x,y,2);l([H,C,A][j],x-1,y-2,x+1,y-2)
new('Mane')
p(K,26,23,46,16,58,13,54,21,63,19,58,29,63,28,58,38,61,43,48,36,41,44,34,39,22,45,31,33)
for points in [[30,24,47,20,56,15,49,25,41,27],[34,27,53,25,61,21,53,31,43,31],[37,30,52,32,60,29,54,36,58,41,42,35],[37,33,43,36,40,43,37,39,29,47,33,38]]:
    p(T,*points);l(C,*points[:6]);l(A,*points[2:8],n=2)
new('Antlers')
for path in [[26,24,32,17,39,15,46,6],[36,16,35,9,37,6],[34,24,42,19,49,18,57,11],[47,18,49,12],[40,20,42,15]]:
    l(K,*path,n=5);l(B,*path,n=3);l(Y,*path,n=2)
    l(W,*path[-4:])
new('Dragon')
p(K,13,30,22,27,24,21,31,19,43,23,53,20,47,28,40,31,34,38,28,40,23,46,13,46,10,41,19,42,22,37,13,37,9,34)
p('#841937',13,36,28,33,20,44,12,43,22,40,22,36)
p('#f24a43',14,42,20,42,26,37,22,42,16,44)
p(C,13,44,21,44,29,37,25,44,20,46,13,45)
l(H,12,44,17,45,22,44)
p(W,13,35,17,35,15,40);p(W,20,34,23,34,20,38);p(W,12,43,14,40,15,43)
p(T,12,31,25,27,29,21,39,23,49,22,42,28,36,29,29,37,25,36,16,36,11,34)
p(A,20,29,26,24,37,22,44,24,39,28,44,29,35,32,39,33,29,36,30,31,24,33,23,30)
p(C,11,30,22,28,26,25,24,31,18,31,15,35,11,34)
p(H,10,30,16,28,22,29,15,30,12,33)
l(K,13,32,15,31,17,31,n=2)
l(Y,11,35,19,35,24,33,27,33)
p(K,21,25,29,26,38,23,31,31,24,30)
p(Y,24,27,33,26,29,29,26,29)
l(W,25,27,31,27);l(K,28,27,28,29)
p(H,19,21,23,22,26,23,33,20,41,21,33,22,28,25,24,25)
l(C,22,23,27,24,33,21)
l(H,34,28,40,26,46,23)
l(C,29,34,35,31,40,30)
p(Y,24,43,30,38,37,35,32,41,28,42,23,50,24,45,17,49)
l(H,32,37,30,45,26,49,20,51)
new('Whiskers')
for pts in [[18,33,11,33,6,37,6,41,10,44,9,49,5,50],[20,33,28,32,34,35,42,34,48,29,54,29,57,32,55,34]]:
    l(K,*pts,n=2);l(Y,*pts)
dot(G,15,52,3);dot(Y,15,51,2);dot(W,14,50,1)
for x,y in [(8,18),(56,45),(38,9)]:
    l(W,x-1,y,x+1,y);l(W,x,y-2,x,y+2)
for k in list(layers):layers[k]=layers[k].resize((128,128),0)
glyph=dict(zip('X-0135',['11110a040a1111','0000001f000000','0e11131519110e','040c040404040e','1e01010e01011e','1f10101e01011e']))
for name,txt,x,y in [('ID','X-01',6,6),('Cost','50',47,6),('Attack','3',15,51),('HP','10',47,51)]:
    new(name)
    def mark(bits,u,c):
        for j,row in enumerate(bytes.fromhex(bits)):
            for a in range(7):
                if row&(1<<a):d.point((u+4-a,y+j),c)
    if name=='Attack':mark('0103070e541820',8,'#79e2ff')
    if name=='HP':mark('367f7f3e1c0800',x-8,'#ff6683')
    for j,ch in enumerate(txt):mark(glyph[ch],x+j*6,H if name=='ID' else W)
    outline=Image.new('RGBA',(64,64),K)
    outline.putalpha(im.getchannel('A').filter(ImageFilter.MaxFilter(3)))
    layers[name]=Image.alpha_composite(outline,im).resize((128,128),0)
cut=Image.new('RGBA',(128,128))
d=ImageDraw.Draw(cut)
for i in range(0,129,16):
    for j in [0,127]:
        d.ellipse((i-4,j-4,i+3,j+4),'#30394b')
        d.ellipse((j-4,i-4,j+4,i+3),'#30394b')
layers['Cutout']=cut
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    for name,img in layers.items():img.save(p/(name+'.png'))
    lua=p/'make.lua'
    lua.write_text("""
local s=Sprite(128,128,ColorMode.RGB)
local n=0
for k in string.gmatch(app.params.layers,'[^,]+') do
 local l=n==0 and s.layers[1] or s:newLayer()
 l.name=k
 s:newCel(l,1,Image{fromFile=app.params.tmp..'/'..k..'.png'},Point(0,0))
 n=n+1
end
s:saveAs(app.params.out..'.aseprite')
local cut=s.layers[#s.layers]
cut.isVisible=false
for _,suf in ipairs({'','_art'}) do
 local img=Image(s.spec)
 img:drawSprite(s,1)
 for it in cut:cel(1).image:pixels() do
  if app.pixelColor.rgbaA(it())>0 then img:drawPixel(it.x,it.y,0) end
 end
 img:saveAs(app.params.out..suf..'.png')
 for _,l in ipairs(s.layers) do
  if l.name=='ID' or l.name=='HP' or l.name=='Attack' or l.name=='Cost' then l.isVisible=false end
 end
end
""")
    subprocess.run(['E:/steam/steamapps/common/Aseprite/aseprite.exe','-b','--script-param','tmp='+p.as_posix(),'--script-param','layers='+','.join(layers),'--script-param','out='+(here/'stamp_azure_dragon').as_posix(),'--script',str(lua)],check=True)
Image.open(here/'stamp_azure_dragon.png').resize((512,512),0).save(here/'preview.png')
