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

K='#080e22';D='#172446';B='#354d79';S='#7393b9';A='#b3d4e6';C='#eef8f9';H='#b4eaff';W='#fffde0';G='#e6882a';Y='#ffdb63'
new('Midnight')
d.rectangle((0,0,63,63),K)
for r,c in [(28,'#0e1a36'),(24,D),(22,'#243760')]:d.ellipse((32-r,33-r,31+r,32+r),c)
for _ in range(100):d.point((rng.randrange(64),rng.randrange(64)),rng.choice([D,B,S]))
new('Seven stars')
stars=[(31,10),(34,6),(38,7),(41,4),(44,10),(50,14),(57,13)]
d.line(stars,'#95643b')
for x,y in stars:dot(G,x,y);d.point((x,y),W)
def reflect():
    im.paste(im.crop((0,0,32,64)).transpose(Image.Transpose.FLIP_LEFT_RIGHT),(32,0))
new('Wind')
for x,y in [(2,37),(5,46),(8,31)]:
    p(B,x,y,x+16,y-7,x+9,y-2,x+14,y-2,x+6,y+3,x+8,y)
    l(H,x,y,x+9,y-4)
reflect()
new('Ears')
dot(K,17,22,8);dot(A,17,22,7);dot(D,17,22,6)
p(S,12,19,16,17,20,19,17,19,18,22,14,24)
p(K,13,21,16,19,18,21,16,24)
l(C,11,21,13,17,16,15,18,15)
reflect()
new('Ruff')
p(B,31,60,26,55,23,56,18,50,14,51,15,47,8,48,13,41,6,42,12,34,14,26,23,19,31,19)
p(A,31,56,25,51,21,52,18,47,12,46,16,42,9,41,13,36,16,27,31,20)
p(C,14,33,17,26,24,23,22,38,10,40,16,34)
p(S,13,46,22,40,19,45,23,44,24,51,19,46)
reflect()
new('Face')
p(A,31,16,25,17,19,21,15,28,17,36,22,43,25,51,31,55)
p(C,31,17,24,19,19,24,22,29,28,34,31,32)
p(S,17,28,23,31,28,34,24,39,17,36)
p(C,16,35,23,35,26,39,18,41,12,39)
p(D,31,30,27,35,25,40,31,43)
p(A,31,30,29,35,27,39,31,41)
reflect()
new('Stripes')
p(K,30,16,31,16,31,30,29,26)
for x,y in [(24,18),(25,22),(26,26)]:
    p(K,x,y,31,y+1,31,y+2,x+2,y+1)
p(K,18,22,23,23,26,28,21,25)
p(K,14,27,21,28,25,31,18,30)
p(K,11,34,16,31,22,34,16,33)
p(K,10,40,16,35,23,37,17,37)
p(K,13,45,19,39,24,39,19,41)
p(D,18,48,21,43,27,41,24,44)
reflect()
new('Gold eyes')
p(K,18,28,25,30,29,34,24,35,21,33)
p(G,21,30,25,31,28,33,24,34)
l(Y,22,31,26,32,27,33,24,33)
l(K,24,31,24,33)
d.point((23,31),W)
l(C,21,34,24,36,26,36)
reflect()
new('Fangs')
p(K,31,41,24,43,25,50,28,53,31,54)
p('#912943',31,48,28,49,30,51,31,51)
p(C,25,44,28,45,26,50)
l(A,25,45,26,48)
p(C,31,52,28,52,30,54,31,54)
reflect()
new('Muzzle')
p(C,31,39,26,37,22,40,23,44,27,45,31,43)
p(K,31,39,27,39,28,41,31,44)
l('#b75c56',29,39,31,39)
for x,y in [(25,40),(24,42),(27,42)]:d.point((x,y),B)
l(A,22,41,16,41,7,44)
l(C,22,43,15,46,10,49)
reflect()
for k in list(layers):layers[k]=layers[k].resize((128,128),0)
glyph=dict(zip('X-0135',['11110a040a1111','0000001f000000','0e11131519110e','040c040404040e','1e01010e01011e','1f10101e01011e']))
glyph['2']='0e11010204081f'
for name,txt,x,y in [('ID','X-03',6,6),('Cost','--',47,6),('Attack','-',15,51),('HP','-',53,51)]:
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
    subprocess.run(['E:/steam/steamapps/common/Aseprite/aseprite.exe','-b','--script-param','tmp='+p.as_posix(),'--script-param','layers='+','.join(layers),'--script-param','out='+(here/'stamp_white_tiger').as_posix(),'--script',str(lua)],check=True)
Image.open(here/'stamp_white_tiger.png').resize((512,512),0).save(here/'preview.png')




