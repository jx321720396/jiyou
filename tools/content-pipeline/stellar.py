"""Build first-edition celestial sprites. Requires Pillow, numpy and Aseprite."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import json, subprocess, tempfile, os

root=Path(__file__).resolve().parents[2]
os.chdir(root)
src=Path('assets/art/aseprite/stellar')
dst=Path('assets/art/sprites/stellar')
templates=src.parent/'stamp-templates/stamps128-v3'
for folder in [src,dst,Path('design/assets')]: folder.mkdir(parents=True,exist_ok=True)
cards=[
('stardust','星尘',1,1,10,1,1,3,0),('sun','太阳',2,1,60,6,8,0,1),
('rocket','火箭',1,2,40,4,3,4,1),('galaxy','银河',3,1,100,3,10,0,0),
('comet','彗星',1,3,50,5,3,5,0),('black_hole','黑洞',1,1,80,1,10,2,3),
('moon','月亮',2,1,60,2,7,2,1),('earth','地球',2,1,40,2,8,0,2),
('saturn','土星',2,1,50,3,7,2,2),('mars','火星',1,1,40,4,4,4,0),
('nebula','星云',2,2,70,0,12,0,3),('supernova','超新星',2,2,90,7,5,4,3)]
digits='0e11131519110e 040c040404040e 0e11010204081f 1e01010e01011e 02060a121f0202 1f10101e01011e 0e10101e11110e 1f010204080808 0e11110e11110e 0e11110f01010e 0e04040404040e 0000001f000000'.split()
def corner(title,val):
    m=Image.new('RGBA',(w,h))
    def glyph(x,y,bits,c):
        for j,r in enumerate(bytes.fromhex(bits)):
            for i in range(7):
                if r>>i&1:m.putpixel((x+4-i,y+j),tuple(bytes.fromhex(c))+(255,))
    s=str(val)
    x,y={'ID':(6,6),'Cost':(w-5-len(s)*6,6),'HP':(w-5-len(s)*6,h-13),'Attack':(15,h-13)}[title]
    if title=='Attack':glyph(8,y,'0103070e541820','76e2ff')
    if title=='HP':glyph(x-8,y,'367f7f3e1c0800','ff6683')
    for i,ch in enumerate(s):
        glyph(x+i*6,y,digits['0123456789I-'.index(ch)],'b9cef8' if title=='ID' else 'fff6db')
    sh=Image.new('RGBA',m.size,'#050716')
    sh.putalpha(m.getchannel('A').filter(ImageFilter.MaxFilter(3)).point(lambda n:int(.9*n)))
    return Image.alpha_composite(sh,m).resize(size,0)

warm='21112b 521535 98223c e23929 ff7424 ffb533 ffea77 fffddc'
ice='101934 1b3162 214f96 268bca 45cfea a5f7ff ffffff'
violet='170f32 372065 7237a7 c052b4 f68fbe ffcba4 fffde6'
def rgb(c):return list(bytes.fromhex(c))
def paint(q,pal,mask=None):
    colors=np.array([rgb(c) for c in pal.split()])
    keep=q>0 if mask is None else mask
    pixels[keep]=colors[np.clip((q[keep]*len(colors)).astype(int),0,len(colors)-1)]
def noise(scale):
    return np.asarray(Image.fromarray(rng.standard_normal((h//scale+2,w//scale+2)).astype('f')).resize((w,h),3))
def render():
    global pixels
    Y,X=np.mgrid[:h,:w]
    x=X-w*.5
    y=Y-h*.5
    pixels=np.zeros((h,w,4),dtype='uint8')
    rgba=pixels
    pixels=rgba[:,:,:3]
    n=noise(9)*.55+noise(4)*.28+noise(2)*.17
    j=rng.random((h,w))-.5
    sky=Image.new('RGB',(w,h),'#060718')
    d=ImageDraw.Draw(sky)
    for _ in range(w*h//48):
        u,v=int(rng.integers(w)),int(rng.integers(h))
        d.point((u,v),rng.choice(['#151939','#292556','#6265a3','#d7dbff']))
        if rng.random()<.04:
            d.line((u-2,v,u+2,v),'#817ad4')
            d.line((u,v-2,u,v+2),'#797eca')
            d.point((u,v),'white')
    if key in ('moon','earth','mars','saturn','sun'):
        cx,cy,R={'moon':(20,-8,37),'earth':(10,14,39),'mars':(0,0,21),'saturn':(2,0,21),'sun':(35,-22,59)}[key]
        if square_pair:
            cx,cy,R=(1,0,17) if key=='sun' else (0,0,19)
            if revised_pair:
                cx,cy,R=(0,0,19 if key=='sun' else 18)
                if pair_v3:R*=1.2 if key=='sun' else .8
        u,v=(x-cx)/R,(y-cy)/R
        r=np.hypot(u,v)
        z=np.sqrt(np.maximum(0,1-r*r))
        light=np.clip(-.68*u-.48*v+.55*z,0,1)
        paint(.64-(r-1)*6+j*.1,ice if key=='earth' else warm if key=='sun' else '101126 171a38 373960')
        if key=='sun':
            if square_pair:
                theta=np.arctan2(v,u)
                rays=.07*np.sin(17*theta)+.045*np.sin(31*theta)
                paint(.91-(r-1-rays)*3+.15*j,warm)
            if not revised_pair:
                arc=np.hypot((u+.92)*.9,v-.48)
                paint(.8-abs(arc-.37)*10+j*.22+ .1*n,warm)
            if square_pair and not revised_pair:
                loop=np.hypot(u-.88,v+.54)
                paint(.93-abs(loop-.24)*13+.1*j,warm)
            paint(.52+.17*n+.17*j+.38*r**9,warm,r<=1)
        elif key=='moon':
            crater=np.zeros_like(x)
            for _ in range(85):
                a,b=rng.uniform(-1,1,2)
                t=np.hypot(u-a,v-b)/rng.uniform(.025,.18)
                crater+=np.where(t<.84,-.16,np.where(t<1,.12,0))
            paint(.13+.8*light+.14*n+.09*j+crater,'12142a 292942 464863 656883 9395aa bbbcc4 e2e0d6 fffbe1',r<=1)
        elif key=='earth':
            paint(.11+.69*light+.12*n,ice,r<=1)
            paint(.17+.64*light+.13*n,'10304d 135664 19806c 4db57b 97cc78 e2d588',(r<=1)&(n+.32*np.sin(9*u+3*v)>.31))
            paint(.26+.67*light,'233e72 5b92bb a7dcf4 fffdf0',(r<=1)&((noise(4)+.4*np.sin(v*28+u*6)>1.05)|(r>.964)))
        elif key=='mars':
            paint(.14+.65*light+.2*n+.06*j,'240e28 49132d 832338 b33931 e25935 f69554 fbd09a ffeacd',r<=1)
        else:
            p=v+.31*u
            paint(.12+.72*light+.06*np.sin(35*p)+.05*n,'231a36 513448 91614e c48c62 ebba79 f4d493 fff3bc',r<=1)
            t=np.hypot(u,p*4.1)
            paint(.5+.17*np.sin(t*26)+.16*j-.1*u,'261933 513859 89728a c8a386 f5dca3 fff5ce',(t>1.24)&(t<2.65)&((t<2.03)|(t>2.16))&((p>0)|(r>1)))
    elif key=='galaxy':
        u,v=x/82,(y+x*.19)/18
        r=np.hypot(u,v)
        phase=2*np.arctan2(v,u)+11*r
        paint(.78-.72*r+.25*np.sin(phase)+.14*n+.28*j,'111535 202665 414499 8872cc c997cf f5bfd3 ffd792 fffff3')
        paint(1.12-r*1.8+.2*j,'794592 d681ae ffad88 ffe1ae fffff4',r<.41)
    elif key=='black_hole':
        x,y=x*2,y*2
        v=y+.17*x
        r=np.hypot(x,v)
        t=np.hypot(x,v*4)
        paint(.69-t/106+.19*np.sin(t*.64)+.13*j,warm)
        paint(.94-abs(r-29)/14+.08*n+.12*j,warm,(v<0)&(abs(r-29)<12))
        paint(.65-abs(r-28)/8+.09*j,warm,(v>0)&(abs(r-28)<5))
        paint(r,'030310',r<25)
        paint(1.05-abs(v-2*np.sin(x/21))/9-abs(x)/108+.13*j+.06*n,warm)
    elif key=='comet':
        u,v=x+9-y*.11,y-55
        paint(.97+v/135-abs(u+4*np.sin(v/25))/22+.09*n+.11*j,ice,v<=0)
        pixels[(v<0)&(pixels.sum(axis=2)==27)]=0
        paint(1.3-np.hypot(u,v)/16+.12*j,ice,np.hypot(u,v)<13)
    elif key=='rocket':
        paint(1.2-abs(x)/8-(y-19)/32+.13*n,warm,(y>18)&(abs(x)<8)&(y<51-abs(x)*4))
        im=Image.fromarray(pixels.copy())
        d=ImageDraw.Draw(im)
        for sign in (-1,1):
            d.polygon([(32+sign*u,64+v) for u,v in [(7,-4),(17,10),(17,26),(6,16)]],'#e74738')
        d.polygon([(23,79),(23,49),(26,39),(32,29),(38,39),(41,49),(41,79)],'#6381ab')
        d.polygon([(24,76),(24,48),(32,31),(36,46),(36,76)],'#fff6da')
        d.polygon([(25,42),(32,29),(39,42)],'#fa5638')
        d.ellipse((26,48,38,60),'#172547')
        d.ellipse((28,50,36,58),'#35afd1')
        d.rectangle((29,51,31,53),'white')
        d.rectangle((24,74,40,78),'#ef442f')
        d.rectangle((26,79,38,83),'#50557a')
        pixels[:]=np.asarray(im)
    elif key=='nebula':
        u,v=x/53,(y+.31*x)/39
        r=np.hypot(u,v)+.14*n
        paint(1.02-abs(r-.79)*1.75+.18*j,'160f30 441c4f a62f52 ef663b ffb844 fff4bd 65e7fa 218ac6 194693 162464')
    else:
        r=np.hypot(x,y)
        a=np.arctan2(y,x)
        if key=='supernova':
            paint(.75-abs(r-34+5*n)/15+.2*j,violet)
            paint(.92-r/(23+6*np.cos(16*a)+3*n.clip(-1,1))+.12*j,ice)
        ray=np.minimum(abs(x),abs(y))
        paint(1.28-r/(w*.47)-np.sqrt(ray)*.46,'482076 904cc4 ff9999 ffd570 fffabd ffffff')
    rgba[:,:,3]=255*(pixels.sum(axis=2)>0)
    fx=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(fx)
    for i in range(w*h//1000+1):
        u,v=int(rng.integers(w)),int(rng.integers(h))
        if square_pair and (v<15 or v>48):continue
        if revised_pair and np.hypot(u-32,v-32)<(25 if key=='moon' else 28):continue
        if rgba[v,u,3] and key not in ('galaxy','nebula','supernova'):continue
        d.line((u-1,v,u+1,v),'#ffbf89')
        d.line((u,v-2,u,v+2),'#ffbf89')
        d.point((u,v),'white')
    return [im.resize(size,0) for im in (sky,Image.fromarray(rgba),fx)]
import sys
pair_v3='--square-pair-v3' in sys.argv
revised_pair=pair_v3 or '--square-pair-v2' in sys.argv
square_pair='--square-pair' in sys.argv or revised_pair
close_sun='--close-sun' in sys.argv
clean_sun=close_sun or '--clean-sun' in sys.argv
def solar_disc():
    sky=Image.new('RGBA',(w,h),'#060718')
    d=ImageDraw.Draw(sky)
    y,x=np.mgrid[:h,:w]+.5-w/2
    radius=19 if w==64 else 49
    if close_sun:
        x,y,radius=x-30,y+21,45
    r=np.hypot(x,y)/radius
    for _ in range(w*h//44):
        i,j=rng.integers(w,size=2)
        if r[j,i]>1.11:
            d.point((i,j),rng.choice(['#242844','#3f4072','#a3b4d2','#71628b']))
    u,v=x/radius,y/radius
    a=v+.16*np.sin(5*u+3*v)+.08*noise(5)
    flux=.13*noise(6)+.085*noise(2)+.055*noise(1)+.062*np.sin(26*a)
    q=.52+flux-.083*(u+v)+.44*r**8
    if close_sun:
        q=.45+flux+.46*r**15
        sky_pixels=np.array(sky)
        edge=(r>1)&(r<1.078)
        shades=np.array([rgb(c) for c in 'ff911b e74a15 94211f 501328 240d21'.split()])
        sky_pixels[edge,:3]=shades[((r[edge]-1)*62).astype(int)]
        sky=Image.fromarray(sky_pixels)
    for cx,cy,sz in [(.33,.26,.095),(.45,.2,.044),(-.46,-.24,.061)]:
        t=np.hypot(u-cx,v-cy)/sz
        q-=.31*np.exp(-t*t)
    pal=np.array([rgb(c) for c in '8b1924 b8231b d73917 ee5014 ff7116 ff9219 ffb72b ffda4b fff18d fff7ba'.split()],dtype='uint8')
    disc=np.zeros((h,w,4),dtype='uint8')
    disc[r<=1,:3]=pal[np.clip((10*q[r<=1]).astype(int),0,9)]
    disc[r<=1,3]=255
    return sky.resize(size,0),Image.fromarray(disc).resize(size,0),Image.new('RGBA',size)
sheet=Image.new('RGBA',(280,144) if square_pair else (824,688),'#30394b')
jobs=list(enumerate(cards,1))
if clean_sun:
    sheet=Image.new('RGBA',(408,272),'#30394b')
    jobs=[(2,(*cards[1][:2],s,s,*cards[1][4:7],s-1,0)) for s in (1,2)]
    if close_sun:
        jobs=jobs[:1]
manifest=[]
exe='E:/steam/steamapps/common/Aseprite/aseprite.exe'
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    lua=p/'build.lua'
    lua.write_text("""
local s=app.open(app.params.template)
local cut
for _,l in ipairs(s.layers) do
  local name=l.name
  if name:sub(1,7)=='Example' then name='Sky' l.name=name end
  if name=='Cutout' then cut=l
  else
    local img=Image{fromFile=app.params.tmp..'/'..name..'.png'}
    s:newCel(l,1,img,Point(0,0))
    l.isVisible=name~='Corner guides'
  end
end
s:saveAs(app.params.source)
cut.isVisible=false
local function export(path)
  local img=Image(s.spec)
  img:drawSprite(s,1)
  local cel=cut:cel(1)
  for it in cel.image:pixels() do
    if app.pixelColor.rgbaA(it())>0 then img:drawPixel(it.x+cel.position.x,it.y+cel.position.y,0) end
  end
  img:saveAs(path)
end
export(app.params.full)
for _,l in ipairs(s.layers) do
  if l.name=='Attack' or l.name=='HP' or l.name=='Cost' or l.name=='ID' then l.isVisible=false end
end
export(app.params.clean)
""")
    for index,(key,cn,a,b,cost,atk,hp,col,row) in jobs:
        if square_pair and not clean_sun:
            if key not in ('sun','moon'):
                continue
            a=b=1
            col,row=int(key=='moon'),0
        w,h=a*64,b*64
        size=(w*2,h*2)
        rng=np.random.default_rng(index+250)
        stem='stamp_'+key
        if clean_sun:
            stem+='_close_1x1' if close_sun else f'_clean_{a}x{b}'
        elif square_pair:
            stem+='_square_v3' if pair_v3 else '_square_v2' if revised_pair else '_square'
        elif os.getenv('ONLY_BLACK_HOLE') and key!='black_hole':
            sheet.alpha_composite(Image.open(dst/(stem+'.png')).convert('RGBA'),(8+col*136,8+row*136))
            continue
        base=templates/f'{a}x{b}_{2*w}x{2*h}'
        layers=dict(zip(['Sky','Art','FX'],solar_disc() if clean_sun else render()))
        guide=Image.new('RGBA',size)
        for title,val in zip(['ID','Cost','Attack','HP'],[f'I-{index:02}',cost,atk,hp]):
            layers[title]=corner(title,val)
            ImageDraw.Draw(guide).rectangle(layers[title].getbbox(),outline='#76ffbb')
        layers['Corner guides']=guide
        for title,img in layers.items():img.save(p/(title+'.png'))
        args=dict(template=base.with_suffix('.aseprite'),source=src/(stem+'.aseprite'),tmp=p,full=dst/(stem+'.png'),clean=dst/(stem+'_art.png'))
        cmd=[exe,'-b']
        for name,path in args.items():cmd.extend(['--script-param',name+'='+path.resolve().as_posix()])
        subprocess.run(cmd+['--script',str(lua)],check=True)
        card=Image.open(args['full']).convert('RGBA')
        mask=Image.open(str(base)+'_mask.png')
        assert card.size==size and card.getchannel('A').tobytes()==mask.tobytes()
        assert Image.open(args['clean']).getchannel('A').tobytes()==mask.tobytes()
        sheet.alpha_composite(card,(8+col*136,136-h) if clean_sun else (8+col*136,8+row*136))
        manifest.append(dict(id=f'I-{index:02}',name=cn,width=a,height=b,cost=cost,attack=atk,health=hp,art='res://'+args['clean'].as_posix(),preview='res://'+args['full'].as_posix()))
if clean_sun:
    if close_sun:
        card.resize((384,384),0).save(src/'solar_close_preview.png')
    else:
        sheet.save(src/'solar_clean_preview.png')
    sys.exit(0)
if square_pair:
    sheet.resize((840,432),0).save(src/('sun_moon_square_v3.png' if pair_v3 else 'sun_moon_square_v2.png' if revised_pair else 'sun_moon_square.png'))
    sys.exit(0)
sheet.save(src/'stellar.png')
if os.getenv('ONLY_BLACK_HOLE'):
    manifest=json.loads(Path('design/assets/stellar.json').read_text(encoding='utf8'))['cards']
    next(c for c in manifest if c['id']=='I-06').update(width=1,height=1)
Path('design/assets/stellar.json').write_text(json.dumps(dict(source='Original procedural pixel art: tools/content-pipeline/stellar.py + project V3 templates, Aseprite export',status='prototype',cards=manifest),ensure_ascii=False,indent=2),encoding='utf8')





