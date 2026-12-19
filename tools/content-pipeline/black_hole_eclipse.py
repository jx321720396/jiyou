"""Original I-06 alternative, 128px. Only the existing stamp UI is reused."""
import numpy as np
from PIL import Image,ImageDraw
from pathlib import Path
import tempfile,subprocess
root=Path(__file__).resolve().parents[2]
src=root/'assets/art/aseprite/stellar'
dst=root/'assets/art/sprites/stellar'
stem='stamp_black_hole_eclipse'
rng=np.random.default_rng(627)
y,x=np.mgrid[:128,:128]-63.5
r=np.hypot(x,y)
a=np.arctan2(y,x)
u,v=.94*x-.342*y,.342*x+.94*y
grain=rng.uniform(-1,1,r.shape)
sky=Image.new('RGBA',(128,128),'#050516')
d=ImageDraw.Draw(sky)
for _ in range(240):
    i,j=rng.integers(128,size=2)
    d.point((i,j),rng.choice(['#282256','#283868','#696cb4','#e4cbfd']))
for i,j in [(19,44),(98,94),(113,82),(60,12),(39,96),(11,72)]:
    d.line((i-1,j,i+1,j),'#8784f4')
    d.line((i,j-2,i,j+2),'#a1baff')
    d.point((i,j),'#fffbe0')
ring=np.zeros((128,128,4),dtype='uint8')
def ink(q,p):
    colors=np.array([list(bytes.fromhex(t))+[255] for t in p.split()])
    ix=(q*len(colors)).astype(int).clip(0,len(colors)-1)
    ring[q>0]=colors[ix[q>0]]
cold='100e2b 1c1645 39276d 55369b 7554d1 9383ff 9bc6ff d7ffff'
hot='2a103a 55174b 8a2450 c63749 f7583e ff8936 ffbb52 ffe798 fffbdc'
t=np.hypot(u,2.72*v)
ink(.52-(r-28)/34+.09*np.sin(3*a+r*.6)+.06*grain,cold)
ink(.52-abs(t-51)/24+.23*np.sin(t*1.56+.1*u)+.05*grain,cold)
ink(.83-abs(t-40)/19+.12*np.cos(t*1.7)+.07*grain-u*.003,hot)
ink(.78-abs(v+.035*u)/7-abs(u)/140+.06*grain,hot)
ink(1.08-(r-26)/9+.09*grain-.12*np.sin(a+.4),hot)
ink(1.12-(r-26)/4+.05*grain,cold)
core=np.zeros_like(ring)
core[r<26]=[1,1,8,255]
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    for name,img in [('Sky',sky),('Art',Image.fromarray(ring)),('FX',Image.fromarray(core))]:
        img.save(p/(name+'.png'))
    lua=p/'make.lua'
    lua.write_text("""
local s=app.open(app.params.src..'/stamp_black_hole.aseprite')
local cut
for _,l in ipairs(s.layers) do
  if l.name=='Sky' or l.name=='Art' or l.name=='FX' then
    s:newCel(l,1,Image{fromFile=app.params.tmp..'/'..l.name..'.png'},Point(0,0))
    if l.name=='FX' then l.name='Black hole core' end
  end
  if l.name=='Cutout' then cut=l end
end
s:saveAs(app.params.src..'/'..app.params.stem..'.aseprite')
cut.isVisible=false
for _,suffix in ipairs({'','_art'}) do
  local img=Image(s.spec)
  img:drawSprite(s,1)
  local cel=cut:cel(1)
  for it in cel.image:pixels() do
    if app.pixelColor.rgbaA(it())>0 then img:drawPixel(it.x+cel.position.x,it.y+cel.position.y,0) end
  end
  img:saveAs(app.params.dst..'/'..app.params.stem..suffix..'.png')
  for _,l in ipairs(s.layers) do
    if l.name=='ID' or l.name=='Cost' or l.name=='Attack' or l.name=='HP' then l.isVisible=false end
  end
end
""")
    cmd=['E:/steam/steamapps/common/Aseprite/aseprite.exe','-b']
    for k,value in dict(src=src.as_posix(),dst=dst.as_posix(),tmp=p.as_posix(),stem=stem).items():
        cmd+=['--script-param',k+'='+value]
    subprocess.run(cmd+['--script',str(lua)],check=True)
    for suffix in ['', '_art']:
        img=Image.open(dst/(stem+suffix+'.png')).convert('RGBA')
        assert np.all(np.array(img)[r<26]==core[r<26])
    img.resize((384,384),0).save(src/(stem+'_preview.png'))
