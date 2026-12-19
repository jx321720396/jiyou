from PIL import Image, ImageDraw
from pathlib import Path
import struct, zlib, random, math

out = Path(__file__).resolve().parents[2] / 'assets' / 'art' / 'aseprite' / 'archive' / 'stamps64-v1'
out.mkdir(parents=True, exist_ok=True)
def pack(fmt,*v):
    return struct.pack('<'+fmt,*v)
def chunk(t,body):
    return pack('IH',6+len(body),t)+body
def ase(file,layers):
    w,h=layers[0][1].size
    data=b''
    for i,(name,img,visible) in enumerate(layers):
        s=name.encode()
        data+=chunk(0x2004,pack('6HB3xH',int(visible),0,0,0,0,0,255,len(s))+s)
        data+=chunk(0x2005,pack('HhhBHh5xHH',i,0,0,255,2,0,w,h)+zlib.compress(img.tobytes()))
    frame=pack('IHHH2xI',16+len(data),0xf1fa,len(layers)*2,100,len(layers)*2)+data
    file.write_bytes(pack('I5HIH8xB3xHBBhhHH84x',128+len(frame),0xa5e0,1,w,h,32,1,100,0,0,1,1,0,0,64,64)+frame)

glyph=dict(zip('0123456789I-',[
    '0e11131519110e','040c040404040e','0e11010204081f','1e01010e01011e',
    '02060a121f0202','1f10101e01011e','0e10101e11110e','1f010204080808',
    '0e11110e11110e','0e11110f01010e','0e04040404040e','0000001f000000']))
def mark(img,x,y,rows,color):
    for j,r in enumerate(bytes.fromhex(rows)):
        for i in range(7):
            if r>>i&1: ImageDraw.Draw(img).point((x+4-i,y+j),color)
def label(img,x,y,s,c='#fff2cb'):
    for i,ch in enumerate(s): mark(img,x+6*i,y,glyph[ch],c)
def blank(): return Image.new('RGBA',(w,h))
def picture(k):
    im=blank()
    rng=random.Random(k)
    for j in range(16,h-16):
        for i in range(5,w-5):
            x,y=i-w/2,j-h/2
            r=math.hypot(x,y)
            n=rng.random()
            if n<.013: im.putpixel((i,j),(108,135,180,255))
            if k==0:
                t=1-math.sqrt((x/14)**2+(y/14)**2)+.14*n
                pal='526085 8796b4 aec4d2 d7e1df fff3d8'
                if x>4+.37*y: t-=.43
            elif k==1:
                t=(r-12)/4+.48*n if r<16 else (19-r)/5-.45*n
                if r<12: t=.25+n*.45
                pal='80233b c43722 f66117 ffa523 ffd54a fff7ae'
            elif k in (2,4,7):
                t=1-math.hypot(x/9,(y-h*.21)/9)
                if y<h*.21: t=max(t,(y/h+.27)*2-abs(x+3*math.sin(y/11))/9-.32*n)
                pal='223269 34529d 4688de 81d9ed e7fffe'
            elif k==5:
                v=y+.14*x
                t=1-abs(v)/7-abs(x)/66+n*.24
                if v<0:t=max(t,1-abs(math.hypot(x,v)-28)/6+.16*n)
                if r<24 and (v<-2 or v>4): t=-1
                pal='5c2350 9a2850 e34831 ff8834 ffce71 fff3d3'
            else:
                a,b=x/(w*.44),(y+.10*x)/(h*.24)
                d=math.hypot(a,b)
                t=1-d+.24*math.cos(2*math.atan2(b,a)+13*d)+.25*n
                pal='203264 374888 686cc1 ab95ce e8b6b6 ffe3bc fff9e2'
            if t>0:
                colors=pal.split()
                ImageDraw.Draw(im).point((i,j),'#'+colors[min(len(colors)-1,int(t*len(colors)))])
    return im

sheet=Image.new('RGBA',(320,320),'#30394b')
for k,(a,b,u,v) in enumerate([(1,1,0,0),(2,1,1,0),(1,2,4,3),(3,1,0,1),(1,3,3,0),(2,2,0,2),(3,2,0,0),(2,3,0,0)]):
    w,h=a*64,b*64
    base=blank()
    d=ImageDraw.Draw(base)
    d.rounded_rectangle((1,1,w-2,h-2),4,'#0b1020','#bba986')
    for side in range(2):
        for i in range(4,w,8):
            y=side*(h-1)
            d.ellipse((i-2,y-2,i+2,y+2),'#bba986')
            d.ellipse((i-1,y-1,i+1,y+1),(0,0,0,0))
        for j in range(4,h,8):
            x=side*(w-1)
            d.ellipse((x-2,j-2,x+2,j+2),'#bba986')
            d.ellipse((x-1,j-1,x+1,j+1),(0,0,0,0))
    code,price,atk,hp,guide=[blank() for _ in range(5)]
    mark(code,6,6,'15151515151515','#aec3e5')
    label(code,12,6,'-0'+str(k+1),'#aec3e5')
    s=['100','60','50','100','50','80','100','100'][k]
    label(price,w-5-6*len(s),6,s)
    mark(atk,8,h-13,'0103070e541820','#7bdcff')
    label(atk,15,h-13,'6')
    mark(hp,w-19,h-13,'367f7f3e1c0800','#ff7486')
    label(hp,w-11,h-13,'8')
    g=ImageDraw.Draw(guide)
    g.rectangle((6,16,w-7,h-17),outline='#56fac4')
    for x in range(64,w,64):g.line((x,0,x,h-1),'#fa6789')
    for y in range(64,h,64):g.line((0,y,w-1,y),'#fa6789')
    layers=[('Paper',base,1),('Example',picture(k),0),('Art',blank(),1),('ID',code,1),('Cost',price,1),('Attack',atk,1),('HP',hp,1),('Safe area + grid',guide,0)]
    name=f'{a}x{b}_{w}x{h}'
    ase(out/(name+'.aseprite'),layers)
    base.save(out/(name+'_base.png'))
    card=base.copy()
    for im in [picture(k),code,price,atk,hp]:card.alpha_composite(im)
    card.save(out/(name+'_example.png'))
    if k<6:sheet.alpha_composite(card,(64*u,64*v))
sheet.resize((960,960),Image.NEAREST).save(out/'preview.png')


