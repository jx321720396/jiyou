from PIL import Image, ImageDraw
from pathlib import Path
import struct, zlib, random, math

out = Path(__file__).resolve().parents[2] / 'assets' / 'art' / 'aseprite' / 'stamp-templates' / 'stamps128-v3'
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
    file.write_bytes(pack('I5HIH8xB3xHBBhhHH84x',128+len(frame),0xa5e0,1,w,h,32,1,100,0,0,1,1,0,0,128,128)+frame)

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

from PIL import ImageFilter
def nebula():
    rng=random.Random(235)
    im=blank()
    d=ImageDraw.Draw(im)
    colors='080918 121027 27132a 4c1b34 82243a b73936 e46132 ff963d ffce68 fff1b8 d0ffff 72dbf6 289cde 1c64bf 163d91 102460 101941'.split()
    for j in range(h):
        for i in range(w):
            x=(i-w*.631)/min(w*.43,h*.78)
            y=(j-h*.48)/min(h*.48,w*.62)
            a=math.atan2(y,x)
            r=math.hypot(x-.28*y,y+.52*x)
            f=.06*math.sin(7*a+2*r)+.033*math.sin(13*a-5*r)+.04*math.sin(.31*i+.2*j)
            r+=f+.11*(rng.random()-.5)
            t=10.3+(0.72-r)*(15 if r<.72 else 13)+.7*math.sin(a*4+r*8)+rng.random()*.95
            c=colors[max(0,min(16,int(t)))]
            if rng.random()<.018: c=rng.choice(['eedcb6','8492bb','74679b'])
            d.point((i,j),'#'+c)
    return im
sizes=[(1,1),(2,1),(1,2),(3,1),(1,3),(2,2),(3,2),(2,3)]
for k,(a,b) in enumerate(sizes):
    w,h=a*128,b*128
    name=f'{a}x{b}_{w}x{h}'
    cut=blank()
    mask=Image.new('L',(w,h),255)
    d=ImageDraw.Draw(mask)
    for i in range(0,w+1,16):
        for j in [0,h-1]:d.ellipse((i-4,j-4,i+3,j+4),0)
    for j in range(0,h+1,16):
        for i in [0,w-1]:d.ellipse((i-4,j-4,i+4,j+3),0)
    cut.paste('#364156',(0,0,w,h),mask.point(lambda p:255-p))
    art=nebula()
    code,price,atk,hp,guide=[blank() for _ in range(5)]
    mark(code,6,6,'15151515151515','#aec3e5')
    label(code,12,6,'-0'+str(k+1),'#aec3e5')
    s=['100','80','50','100','50','80','100','100'][k]
    label(price,w//2-5-6*len(s),6,s)
    mark(atk,8,h//2-13,'0103070e541820','#7bdcff')
    label(atk,15,h//2-13,'6')
    mark(hp,w//2-19,h//2-13,'367f7f3e1c0800','#ff7486')
    label(hp,w//2-11,h//2-13,'8')

    layers=[('Example - hide for new art',art,1),('Art',blank(),1),('FX',blank(),1)]
    card=art.copy()
    for title,img in [('ID',code),('Cost',price),('Attack',atk),('HP',hp)]:
        img=img.crop((0,0,w//2,h//2)).resize((w,h),Image.NEAREST)
        shadow=Image.new('RGBA',(w,h),'#080918')
        shadow.putalpha(img.getchannel('A').filter(ImageFilter.MaxFilter(5)).point(lambda v:int(v*.84)))
        shadow.alpha_composite(img)
        card.alpha_composite(shadow)
        layers.append((title,shadow,1))
        ImageDraw.Draw(guide).rectangle(shadow.getbbox(),outline='#76ffbb')
    layers.extend([('Cutout',cut,1),('Corner guides',guide,0)])
    ase(out/(name+'.aseprite'),layers)
    mask.save(out/(name+'_mask.png'))
    card.putalpha(mask)
    card.save(out/(name+'_sample.png'))
    assert card.getchannel('A').getextrema()==(0,255)

    if k==0:
        small=card
    if k==1:
        sheet=Image.new('RGBA',(416,152),'#364156')
        sheet.alpha_composite(small,(12,12))
        sheet.alpha_composite(card,(148,12))
        sheet.save(out/'preview.png')
