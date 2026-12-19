"""I-06 variants. Original procedural sprites based on five user references, in order."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import subprocess,tempfile,zipfile
root=Path(__file__).resolve().parents[2]
art=root/'assets/art'
import sys
wide='--wide' in sys.argv
series='horizons_wide' if wide else 'horizons'
src=art/'aseprite'/series
dst=art/'sprites'/series
for folder in [src,dst]:folder.mkdir(exist_ok=True)
palettes=[
'07050d 160912 2c1017 491315 691918 a52a15 d54414 f46a1b ff9823 ffb943 ffd864 fff2a0 fffddc',
'040811 08131f 102534 1e3b45 375154 676767 997f6a c59a78 f9bd88 ffdaa1 ffe4be fff0d6 fffff0',
'030510 0b0d19 151928 25283b 373f59 505976 6e7d98 889dc0 a6bbd8 c4d3e8 e0e8f9 f1f6fd ffffff',
'030913 091721 102c3a 194255 26607b 3888a1 60b2bc 90d5ce cce4ce f3d5a2 ffe4b5 fff6d2 fffff8',
'040818 091128 0e1b39 192951 243969 344a88 4a63ac 617ed3 83aff2 a6d5ff c3edff e3faff ffffff']
red='0a0b21 17132c 321a35 532039 80273b bd4253 e4645c ff9770 ffd3aa'
def colors(s):return np.array([list(bytes.fromhex(t)) for t in s.split()],dtype=np.uint8)
def sample(q,pal):
    return pal[np.clip(np.floor(q*len(pal)).astype(int),0,len(pal)-1)]
def sprite(i):
    rng=np.random.default_rng(781+i)
    h=128 if i==1 else 256
    cx,cy,R,slope=[(64,130,19,-.37),(65,63,20,-.045),(79,126,22,-.18),(47,130,21,.165),(64,130,22,-.24)][i]
    w=128
    if wide:
        w,h=256,128
        cx,cy,R,slope=[(128,64,26,-.31),(134,62,27,-.045),(164,62,30,-.16),(89,63,28,.145),(128,63,28,-.225)][i]
    y,x=np.mgrid[:h,:w]
    x=x+.5-cx
    y=y+.5-cy
    u=(x+y*slope)/np.hypot(1,slope)
    v=(y-x*slope)/np.hypot(1,slope)
    r=np.hypot(x,y)
    pal=colors(palettes[i])
    noise=rng.uniform(-1,1,r.shape)
    far=np.exp(-(r/(R*2.5))**2)
    sky=sample(far*.19+np.exp(-abs(v)/20)*.065+.017*noise,pal)
    sky=Image.fromarray(sky)
    d=ImageDraw.Draw(sky)
    for _ in range([510,42,136,154,211][i]):
        a,b=int(rng.integers(w)),int(rng.integers(h))
        if rng.random()<.5 and i==0:b=int(rng.normal(cy if wide else 130,28))
        if not 6<b<h-6:continue
        intensity=rng.random()**3
        c=tuple(pal[int(2+8*intensity)])
        if i==0 and intensity>.42:c='#ffc78a'
        d.point((a,b),c)
        if intensity>.969 and 32<b<h-32:
            d.line((a-1,b,a+1,b),tuple(pal[5]))
            d.line((a,b-2,a,b+2),tuple(pal[4]))
            d.point((a,b),'#fff3d0')
    # Bright curved upper arc blends into the plane of the disk.
    scale=[1.28,1.38,1.19,1.21,1.3][i]
    radius=R*scale
    width=[4.2,5.6,6.5,5.8,4.6][i]
    if wide:width*=1.28
    t=r-radius
    lower=v>0
    streak=np.sin(3.6*t+.02*u)*.058+np.sin(t*1.41)*.043
    arc=.34*np.exp(-abs(t)/13)+.59*np.exp(-(t/width)**2)+streak+.035*noise
    arc*=np.where(lower,[.96,1.04,.62,.78,.49][i],1)
    arc+=.38*np.exp(-((abs(u)-radius)/9)**2-(v/7)**2)
    band=[3.5,2.5,7,6,4][i]
    z=v+1.6
    reach=abs(u)/((1.66 if i==0 else 1.85) if wide else 1)
    line=(1-reach/[83,78,119,105,95][i]*.84)*np.exp(-(z/band)**2)
    disk=line+.17*np.exp(-abs(z)/10)+.06*np.cos(z*3+.05*u)+noise*.04
    if i==3:disk*=.77
    if i in (2,3):
        disk*=.49+.51*np.clip((abs(u)-R+1)/9,0,1)
        disk*=np.clip(1.05-(reach/110)**2,.3,1)
    if i==0:arc*=np.where((v>0)&(v<9),.16,1)
    if i==0:disk*=np.clip((69-reach)/14,0,1)
    q=np.maximum(arc,disk)+.06
    q+=.18*np.exp(-((r-R)/1.5)**2)
    a=sample(q,pal)
    if i==4:
        hot=(v>4)&(r<1.91*R)
        a[hot]=sample(arc*1.48,colors(red))[hot]
    if i==3:
        cyan=abs(v)<5
        a[cyan]=sample(disk*.84,pal)[cyan]
    a[r<R]=sample((r/R)**5*[.13,.22,.105,.12,.21][i]+.01,pal)[r<R]
    a[abs(r-R)<.55]=pal[11]
    ring=np.dstack([a,255*((q>.18+.07*far)|(r<R+2))]).astype('uint8')
    front=np.zeros_like(ring)
    width=[1.2,1.8,3.2,3.5,2.2][i]
    b=v-[.9,1.1,1.4,2.5,2.5][i]
    edge=[.93,1.08,.51,.48,.97][i]-abs(u)*.004
    strength=edge*np.exp(-abs(b)/width)+.09*np.sin(3*b+.07*u)+.05*noise
    if i in (0,1,4):strength+=.16
    keep=(abs(u)<R*1.4)&(b>-width*.7)&(b<width*2.5)
    if i in (2,3):
        strength+=.35*np.clip((abs(u)-R+6)/11,0,1)*np.exp(-abs(b)/5)
    front[:,:,:3]=sample(strength,pal)
    front[:,:,3]=np.where(keep,255*np.clip((1.4*R-abs(u))/12,0,1)*np.clip((width*2.5-b)/width,0,1),0)
    return sky,Image.fromarray(ring),Image.fromarray(front)
lua="""
local a=app.params
local old=app.open(a.base)
local ui={}
for _,l in ipairs(old.layers) do
  if l.name=='ID' or l.name=='Cost' or l.name=='HP' or l.name=='Attack' then
    local c=l:cel(1)
    ui[l.name]={im=c.image:clone(),x=c.position.x,y=c.position.y}
  end
end
local s=app.open(a.template)
local cut
for _,l in ipairs(s.layers) do
  if l.name:sub(1,7)=='Example' then l.name='Sky' end
  local k=l.name
  if k=='Sky' or k=='Art' or k=='FX' then
    s:newCel(l,1,Image{fromFile=a.tmp..'/'..k..'.png'},Point(0,0))
    l.isVisible=true
    if k=='FX' then l.name='Foreground disk' end
  elseif ui[k] then
    local c=ui[k]
    local off=(k=='HP' or k=='Attack') and s.height-128 or 0
    local dx=(k=='HP' or k=='Cost') and s.width-128 or 0
    s:newCel(l,1,c.im,Point(c.x+dx,c.y+off))
  elseif k=='Cutout' then cut=l end
end
s:saveAs(a.source)
cut.isVisible=false
for _,suffix in ipairs({'','_art'}) do
  local img=Image(s.spec)
  img:drawSprite(s,1)
  local c=cut:cel(1)
  for it in c.image:pixels() do
    if app.pixelColor.rgbaA(it())>0 then img:drawPixel(it.x+c.position.x,it.y+c.position.y,0) end
  end
  img:saveAs(a.path..suffix..'.png')
  for _,l in ipairs(s.layers) do if ui[l.name] then l.isVisible=false end end
end
"""
sheet=Image.new('RGBA',(276,700) if wide else (700,276),'#293146')
files=[]
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    (p/'make.lua').write_text(lua)
    for i,name in enumerate(['ember','ivory','silver','tide','frost']):
        stem=f'stamp_horizon_0{i+1}_{name}'+('_wide' if wide else '')
        for k,img in zip(['Sky','Art','FX'],sprite(i)):img.save(p/(k+'.png'))
        b=1 if i==1 else 2
        w,h=(256,128) if wide else (128,128*b)
        tpl=art/f'aseprite/stamp-templates/stamps128-v3/{w//128}x{h//128}_{w}x{h}'
        source=src/(stem+'.aseprite')
        args=dict(base=art/'aseprite/stellar/stamp_black_hole.aseprite',template=tpl.with_suffix('.aseprite'),tmp=p,source=source,path=dst/stem)
        cmd=['E:/steam/steamapps/common/Aseprite/aseprite.exe','-b']
        for k,path in args.items():cmd+=['--script-param',k+'='+path.as_posix()]
        subprocess.run(cmd+['--script',str(p/'make.lua')],check=True)
        files.append(source)
        for suffix in ['_art','']:
            f=dst/(stem+suffix+'.png')
            files.append(f)
            im=Image.open(f).convert('RGBA')
            assert im.size==(w,h) and im.getchannel('A').tobytes()==Image.open(str(tpl)+'_mask.png').tobytes()
        sheet.alpha_composite(im,(10,10+138*i) if wide else (10+138*i,138-b*64))
sheet.resize((552,1400) if wide else (1400,552),0).save(src/'preview.png')
exports=src.parent/'archive/exports';exports.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(exports/(series+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
    for f in files+[src/'preview.png']:z.write(f,f.name)


