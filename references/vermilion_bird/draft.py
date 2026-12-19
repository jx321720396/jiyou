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

K='#100b24';D='#571034';B='#a81435';R='#eb2631';O='#ff6124';G='#ffab31';Y='#ffe674';H='#ffce82';W='#fffbd8'
new('Dusk')
d.rectangle((0,0,63,63),K)
for r,c in [(29,'#1c0d2c'),(24,'#310f31'),(19,'#481133')]:dot(c,31,32,r)
for _ in range(94):d.point((rng.randrange(64),rng.randrange(64)),rng.choice([D,'#85334b','#573052',G]))
dot('#90153a',19,30,12)
dot('#ee3732',19,30,11)
dot('#bd1a38',19,30,10)
dot('#851039',19,30,9)
for y,x in [(24,11),(31,8),(34,14)]:l(B,x,y,x+8,y)
new('Seven stars')
stars=[(4,30),(7,24),(5,19),(10,16),(15,18),(20,15),(26,16)]
d.line(stars,'#a45044')
for x,y in stars:dot(G,x,y);d.point((x,y),W)
new('Trailing fire')
for points in [[(34,41),(30,47),(23,50),(14,48),(8,43),(6,37),(7,34)],[(39,41),(39,49),(35,54),(29,56),(23,55),(19,52)],[(37,43),(43,47),(43,53),(39,58),(32,61),(27,60)]]:
    for w,c in [(7,D),(5,R),(3,O),(1,Y)]:d.line(points[:-1] if w>3 else points,c,w,joint='curve')
    x,y=points[-1];l(G,x,y,x+3,y-4)
new('Far wing')
p(B,31,40,21,45,10,41,3,31,13,36,9,30,20,37,19,32)
p(O,4,32,14,37,21,40,12,39)
p(G,9,30,19,36,25,40,15,36)
l(Y,6,34,13,37,17,37)
new('Flight feathers')
feathers=[(34,35,40,19,44,3),(37,36,48,22,53,14),(39,38,51,28,60,17),(40,40,54,33,62,25),(41,42,54,39,62,33),(40,43,51,44,59,41),(39,44,48,48,55,48)]
for x,y,u,v,a,b in feathers:
    p(D,x-3,y,x-1,y-6,u-4,v,a,b,u+2,v+3,x+3,y+3)
    p(R,x-2,y,u-4,v,a,b,u,v+2)
    p(O,x,y-3,u-4,v,a,b,u-1,v)
    p(G,u-5,v+1,a,b,u-3,v)
    l(Y,u-4,v,a,b)
    l(B,x,y,u,v+1)
new('Body')
p(D,27,21,34,23,35,30,42,38,42,45,35,49,26,46,22,40,22,35,26,29)
p(R,27,23,32,24,32,30,39,39,38,44,33,47,25,44,22,38,24,33,27,30)
p(O,26,27,30,29,29,34,26,39,29,45,24,42,22,38,23,34)
l(Y,26,28,26,31,23,35,23,39,26,43)
p(G,27,32,25,38,26,41,28,37)
new('Wing coverts')
for x,y in [(34,30),(37,34),(40,37),(43,40),(45,43),(32,36),(35,39),(38,42),(35,44)]:
    p(B,x-3,y+2,x,y-3,x+6,y-5,x+2,y+1,x-2,y+3)
    p(O,x-3,y+1,x,y-3,x+5,y-5,x+1,y)
    l(Y,x-2,y,x,y-2,x+4,y-4)
l(K,25,29,25,31,22,35,22,39,25,43)
new('Crown')
p(R,23,23,27,17,33,14,36,7,36,15,32,19,40,15,35,22,30,24)
l(G,24,22,28,17,33,15,36,9)
l(O,27,19,28,15,32,10,33,5)
l(Y,28,20,36,17,39,13)
new('Head')
p(K,14,29,16,25,20,24,22,21,29,20,34,22,36,27,32,26,35,31,26,30,21,27,17,27)
l(K,13,29,15,25,19,23,22,20,26,20)
p(G,14,28,17,25,21,25,21,26,17,26)
p(O,18,28,22,27,22,28)
p(R,20,25,23,22,28,21,33,22,35,25,29,24,33,29,27,28,24,26)
p(O,20,24,23,21,30,21,26,23)
l(Y,20,24,23,21,27,21)
p(K,21,25,29,22,26,25,23,26)
l(W,23,24,25,24)
l(G,24,27,27,26,30,27)
l(Y,17,25,19,25)
for k in list(layers):layers[k]=layers[k].resize((128,128),0)
glyph=dict(zip('X-0135',['11110a040a1111','0000001f000000','0e11131519110e','040c040404040e','1e01010e01011e','1f10101e01011e']))
glyph['2']='0e11010204081f'
for name,txt,x,y in [('ID','X-02',6,6),('Cost','--',47,6),('Attack','-',15,51),('HP','-',53,51)]:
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
    subprocess.run(['E:/steam/steamapps/common/Aseprite/aseprite.exe','-b','--script-param','tmp='+p.as_posix(),'--script-param','layers='+','.join(layers),'--script-param','out='+(here/'stamp_vermilion_bird').as_posix(),'--script',str(lua)],check=True)
Image.open(here/'stamp_vermilion_bird.png').resize((512,512),0).save(here/'preview.png')



