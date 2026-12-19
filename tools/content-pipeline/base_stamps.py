"""Original, hand plotted 64-unit pixel sprites at 2x, with V3 Aseprite layers."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import json,random,subprocess,tempfile,re
root=Path(__file__).resolve().parents[2]
import sys
diagonal='--diagonal' in sys.argv
tilted=diagonal or '--tilted' in sys.argv
pieces='--pieces' in sys.argv or tilted
series='chess_diagonal' if diagonal else 'chess_tilted' if tilted else 'chess' if pieces else 'basic'
src=root/'assets/art/aseprite'/series
dst=root/'assets/art/sprites'/series
for folder in (src,dst):folder.mkdir(parents=True,exist_ok=True)
base=src.parent/'stamp-templates/stamps128-v3/1x1_128x128'
w=h=64
size=(128,128)
digits='0e11131519110e 040c040404040e 0e11010204081f 1e01010e01011e 02060a121f0202 1f10101e01011e 0e10101e11110e 1f010204080808 0e11110e11110e 0e11110f01010e 0e04040404040e 0000001f000000'.split()
def corner(title,val):
    m=Image.new('RGBA',(w,h))
    def glyph(x,y,bits,c):
        for j,r in enumerate(bytes.fromhex(bits)):
            for i in range(7):
                if r>>i&1:m.putpixel((x+4-i,y+j),tuple(bytes.fromhex(c))+(255,))
    s=str(val)
    x,y={'ID':(6,6),'Cost':(w-5-len(s)*6,6),'HP':(w-5-len(s)*6,h-13),'Attack':(15,h-13)}[title]
    if tilted and title=='Cost':x+=1; y-=1
    if tilted and title=='Attack':x-=1; y+=1
    if title=='Attack':glyph(7 if tilted else 8,y,'0103070e541820','76e2ff')
    if title=='HP':glyph(x-8,y,'367f7f3e1c0800','ff6683')
    if title=='ID':
        glyph(6,6,('0a' if s.startswith('II') else '04')*7,'b9cef8')
        x,s=12,s.lstrip('I')
    for i,ch in enumerate(s):
        glyph(x+i*(5 if pieces and title=="ID" else 6),y,digits['0123456789I-'.index(ch)],'b9cef8' if title=='ID' else 'fff6db')
    sh=Image.new('RGBA',m.size,'#050716')
    sh.putalpha(m.getchannel('A').filter(ImageFilter.MaxFilter(3)).point(lambda n:int(.9*n)))
    return Image.alpha_composite(sh,m).resize(size,0)


K='#0b0c1b'; N='#20243c'; P='#404966'; M='#7588a1'; S='#b1c9d5'; W='#fff5de'
B='#79352b'; O='#cc7233'; G='#ffbd51'; Y='#fff398'
palettes=[
'211332 462040 802c3b c34c38 f7773e ffad56 ffdd87',
'101836 183053 165265 227774 48aa84 90d896 f5e9a3',
'0c1231 1c244b 2e3962 415f8b 597eac 84bdda b8edea',
'230e31 3b1646 77214e b5335b e65868 ff9478 ffd691',
'151036 301860 4d3190 7451bc 9575db d099ed f8d5f2',
'12192b 1f314c 304866 426284 6089a1 95bbc1 ffdf9d',
'1f1026 391b39 5d2442 913948 c66045 f49a57 ffe5a1',
'0f1632 192955 204678 266fa1 42a5be 7ed8d1 d1f7d8']
def canvas():
    global d
    pic=Image.new('RGBA',(64,64))
    d=ImageDraw.Draw(pic)
    return pic
def poly(c,*xy):d.polygon(xy,fill=c)
def line(c,*xy,n=1):d.line(xy,fill=c,width=n,joint='curve')
def rect(c,*xy):d.rectangle(xy,fill=c)
def circle(c,x,y,r):d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def gem(x,y,r,c):
    poly(K,x,y-r-1,x+r+1,y,x,y+r+1,x-r-1,y)
    poly(c,x,y-r,x+r,y,x,y+r,x-r,y)
    line(W,x,y-r,x-1,y)
def glint(x,y):
    line(W,x-2,y,x+2,y)
    line(W,x,y-3,x,y+3)
def landscape(i):
    sky=canvas()
    p=['#'+c for c in palettes[i].split()]
    for y in range(64):
        line(p[min(6,y//6)],0,y,63,y)
    x=[21,44,23,33,34,35,31,29][i]
    circle(p[5],x,32,19)
    circle(p[6],x,32,17)
    for _ in range(20):
        x,y=rng.randrange(64),rng.randrange(16,43)
        line(p[min(6,1+y//6)],x,y,x+rng.randrange(3,19),y)
    for i2 in range(2):
        path=[(0,64)]+[(x,rng.randrange(34+i2*6,49+i2*5)) for x in range(0,72,6)]+[(64,64)]
        d.polygon(path,p[3-i2*2])
    for x in [1,8,52,58]:
        y=rng.randrange(34,47)
        rect(p[1],x,y,x+5,60)
        poly(p[1],x-1,y,x+2,y-7,x+6,y)
        rect(p[5],x+2,y+2,x+2,y+4)
    poly(K,0,49,13,52,21,56,46,54,63,47,63,64,0,64)
    for _ in range(65):
        x,y=rng.randrange(64),rng.randrange(48,65)
        line(K,x,y,x+2,y-3)
    return sky
def sword_actor():
    # Half figure and raised gauntlet.
    poly(K,63,10,54,12,49,19,48,26,44,30,48,32,47,40,39,44,24,64,64,64)
    poly(N,63,13,56,14,51,19,50,25,63,22)
    line(O,49,23,52,16,57,13,62,12)
    line(G,48,28,55,26)
    poly(N,42,41,57,35,63,36,63,42,47,46)
    line(B,39,44,51,39,61,38)

def blade():
    line(K,36,39,55,58,n=8)
    line(O,36,39,54,57,n=4)
    poly(K,8,14,20,17,44,36,35,45,11,23)
    poly(M,10,16,19,18,43,37,36,43,12,22)
    poly(W,10,16,19,18,43,37,39,40)
    poly(S,11,17,39,40,36,42,13,22)
    line(P,16,21,38,40,n=2)
    line('#80ecff',16,20,39,39)
    poly(K,25,49,33,46,47,31,48,24,52,26,52,33,34,51,27,53)
    poly(O,27,50,34,47,49,30,49,26,51,28,50,33,33,50,28,52)
    line(Y,27,50,34,47,49,31,49,27,n=2)
    gem(40,40,4,'#00acc5')

def gauntlet():
    poly(K,42,48,46,43,52,45,54,50,51,55,46,54)
    line(P,44,48,48,45,52,47,n=2)
    line(P,47,51,50,48)

def archer():
    poly(K,0,15,10,14,18,19,21,26,24,30,20,31,19,37,11,41,27,61,24,64,0,64)
    poly(N,0,18,11,16,17,21,20,25,5,27)
    line(G,13,25,19,24)
    line(K,4,41,18,39,39,31,n=8)
    line(N,16,38,38,30,n=3)

def bow_string():
    line(W,26,14,10,36,36,54,n=1)

def arrow():
    line(K,9,36,55,23,n=3)
    line(Y,9,35,55,22)
    poly(K,49,19,62,20,51,29)
    poly(W,50,20,60,21,52,26)
    poly(M,51,23,60,21,52,26)
    poly('#ec6433',6,33,14,32,19,33,12,36)

def bow_frame():
    path=(25,14,29,15,36,16,41,21,42,28,46,35,46,43,37,52,36,57)
    line(K,*path,n=6)
    line(B,*path,n=4)
    line(G,*path,n=2)
    line(Y,26,13,36,15,41,20)
    line(Y,47,35,47,43,39,51)
    line(K,41,26,44,34,n=5)
    line(O,40,26,43,34,n=2)
    gem(42,30,2,'#67ebb3')

def weapon(i):
    if i==0:
        sword_actor()
        blade()
        gauntlet()
    if i==1:
        archer()
        bow_string()
        arrow()
        bow_frame()
    if i==2:
        circle(K,42,21,12)
        poly(K,35,23,56,19,55,29,64,35,64,64,5,64,14,37)
        poly(N,32,19,38,11,47,12,52,18)
        line(S,32,17,38,11,45,10)
        line(G,37,22,48,20)
        poly(K,8,20,29,12,51,20,50,39,44,49,29,60,15,50,9,39)
        poly(O,10,21,29,14,49,21,48,38,42,48,29,57,16,48,11,38)
        line(Y,11,37,10,21,29,14,48,21,n=2)
        poly('#193362',13,23,29,17,46,23,45,38,39,47,29,54,19,47,14,38)
        poly('#3365a5',13,23,29,17,29,53,18,44,14,36)
        poly('#80cde0',14,24,26,19,15,31)
        for x,y in [(13,22),(45,22),(14,39),(44,39),(29,54)]:circle(Y,x,y,1)
        poly(G,29,20,33,31,43,29,38,35,32,38,29,48,26,38,20,35,15,29,25,31)
        poly(Y,29,20,29,47,26,37,20,34,16,30,25,31)
        gem(29,34,4,'#ed583a')
def shoulders(i):
    c=['#922043','#482974','#32578b','#a53229','#195672'][i-3]
    poly(K,6,63,9,48,19,41,42,40,55,46,59,64)
    poly(c,10,62,13,48,21,43,42,43,53,48,57,64)
    poly(K,19,45,26,43,41,44,48,62,16,64)
    poly(P,21,45,32,50,43,45,42,55,32,61,22,55)
    poly(M,22,46,31,50,31,58,23,54)
    for x in (17,47):
        circle(K,x,49,7);circle(P,x,49,5)
        line(S,x-5,48,x-3,45,x+1,44,x+4,46,n=2)
        line(N,x-4,51,x+4,51,n=2)
    gem(32,51,3,G)
def eyes(x,y,c=Y):
    for a in (x-5,x+4):
        rect(c,a,y,a+2,y+4)
        rect(W,a,y,a+1,y+2)
def chess(i):
    shoulders(i)
    circle(K,32,33,15)
    rect(K,18,30,46,41)
    eyes(32,34)
    if i==3:
        for x in (17,47):
            rect(B,x-2,27,x+2,43)
            rect(G,x-1,27,x,41)
            gem(x,41,2,'#ff5481')
        poly(K,13,16,23,22,20,13,29,19,32,7,36,19,44,13,42,23,52,16,46,33,18,33)
        poly(O,15,19,24,25,22,16,29,22,32,10,36,22,42,16,40,26,49,19,45,31,19,31)
        poly(G,16,20,26,26,32,11,38,26,48,20,44,29,20,29)
        line(Y,19,27,16,20,25,26,32,12,38,25)
        for x,y in [(15,18),(32,10),(49,18)]:circle(Y,x,y,2)
        rect(B,18,29,46,32);rect(Y,18,28,46,29)
        gem(32,26,4,'#ef2960')
        line(G,19,42,31,47,45,42,n=2)
    if i==4:
        poly(K,16,32,17,22,31,6,34,6,47,22,48,32)
        poly('#8470bd',18,30,19,22,32,7,45,22,46,30)
        poly(W,19,29,20,22,32,8,33,27)
        poly(K,39,12,42,16,30,25,31,21)
        line(G,17,31,32,27,47,31,n=3)
        gem(32,28,3,'#bd6bff')
        poly('#65429b',17,33,23,40,32,44,42,40,47,33,45,44,32,49,19,44)
        line(W,19,36,22,41,32,45)
        line(G,32,46,32,55,n=2)
    if i==5:
        rect(K,15,19,49,32);rect(P,17,19,47,20)
        for x in [15,28,41]:
            rect(K,x,14,x+8,20);rect(M,x+1,15,x+7,20);rect(W,x+1,15,x+7,16)
        rect(M,17,20,47,29);rect(S,17,20,30,28);rect(P,40,20,47,29)
        for y in [21,26]:
            line(P,17,y,47,y)
        for x in (23,35,44):line(P,x,20,x,21)
        for x in (29,39):line(P,x,22,x,26)
        rect(K,14,28,50,32);rect(G,16,29,48,30)
        for x in [18,41]:rect(M,x,33,x+5,42)
        rect(P,21,40,43,45);rect(S,22,40,42,41)
        for x in (26,30,34,38):rect(K,x,42,x+1,45)
    if i==6:
        poly('#ac3029',16,46,9,40,15,37,6,33,13,29,8,25,18,19,21,11,32,15,43,24,29,43)
        poly('#ff7936',11,33,17,29,13,25,22,21,23,15,29,18,22,30)
        poly(K,16,43,23,26,22,20,29,18,28,7,37,15,44,11,43,22,56,34,53,43,45,43,37,37,33,46,21,49)
        poly(P,19,42,26,25,25,21,32,18,30,11,37,18,42,15,41,23,54,35,51,40,45,40,36,34,31,44)
        poly(S,25,23,36,18,41,22,52,35,45,37,34,29,23,34)
        poly(W,34,19,41,23,51,35,45,32)
        poly(K,30,24,40,24,38,29,31,28)
        line(Y,33,26,38,25,n=2)
        rect(K,49,35,51,37)
        line(B,46,29,40,37,n=4);line(G,45,29,40,36,n=2)
        line(G,22,38,31,32,37,33,n=2)
        circle(O,29,34,3);circle(Y,29,34,1)
        poly(K,19,42,32,45,42,40,44,45,32,50,19,46)
    if i==7:
        circle(K,32,16,6);circle(O,32,16,4);circle(Y,31,15,2)
        circle(K,32,30,16);circle(M,32,30,14)
        poly(S,19,30,22,22,27,18,34,17,30,27)
        line(W,21,26,24,21,29,19,n=2)
        rect(K,17,30,47,39);rect(K,14,28,50,32);rect(S,16,29,48,30)
        rect(P,30,16,34,31);rect(G,31,17,32,30)
        eyes(32,34,'#77ecff')
        for x in [17,43]:rect(P,x,33,x+4,41)
        poly('#127e85',17,40,32,43,47,40,44,46,31,49,18,45)
        line('#58e0ce',19,41,32,44,45,41)

if __name__ == '__main__':
    import zipfile
    names=['sword','bow','shield','queen','bishop','rook','knight','pawn']
    stats=re.findall(r'"(.)":\[(\d+),(\d+),(\d+),"',(root/'src/scripts/stamp_battle.gd').read_text('utf8'))
    assert ''.join(v[0] for v in stats)=='剑弓盾后相车马兵'
    if pieces:
        from chess_pieces import render
        names.append('king')
        stats.append(('王','--','-','-'))
    sheet=Image.new('RGBA',(416,280) if pieces else (552,280),'#30394b')
    files=[]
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

        for i,(cn,cost,atk,hp) in enumerate(stats):
            if pieces and i<3:continue
            stem=('stamp_chess_' if pieces else 'stamp_')+names[i]+('_diagonal' if diagonal else '_tilted' if tilted else '')
            code=('I-' if i<3 else 'II-')+f'{i+1 if i<3 else i-2:02}'
            rng=random.Random(i+305)
            if pieces:
                sky,art,fx=render(i-3,tilted,diagonal)
            else:
                sky=landscape(i)
                art=canvas()
                if i<3:weapon(i)
                else:chess(i)
                fx=canvas()
                glint(*[(23,19),(54,21),(15,21),(21,27),(24,18),(19,16),(41,24),(25,21)][i])
                for _ in range(15):
                    x,y=rng.randrange(4,60),rng.randrange(14,49)
                    if art.getpixel((x,y))[3]==0:d.point((x,y),Y)
            layers={k:im.resize(size,0) for k,im in zip(('Sky','Art','FX'),(sky,art,fx))}
            guide=Image.new('RGBA',size)
            for title,val in zip(['ID','Cost','Attack','HP'],[code,cost,atk,hp]):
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

            col,row=((i-3)%3,(i-3)//3) if pieces else (i%4,i//4)
            sheet.alpha_composite(card,(8+136*col,8+136*row))
            files.extend([args['source'],args['clean'],args['full']])
            manifest.append(dict(id=code,name=cn,width=1,height=1,cost=int(cost) if cost.isdigit() else None,attack=int(atk) if atk.isdigit() else None,health=int(hp) if hp.isdigit() else None,art='res://'+args['clean'].relative_to(root).as_posix(),preview='res://'+args['full'].relative_to(root).as_posix()))
    sheet.resize((832,560) if pieces else (1104,560),0).save(src/'preview.png')
    meta=root/'design/assets'/(series+'.json')
    meta.write_text(json.dumps(dict(source='Original pixel art, tools/content-pipeline/base_stamps.py, Aseprite V3'+(' --diagonal, chess_pieces.py' if diagonal else ' --tilted, chess_pieces.py' if tilted else ' --pieces, chess_pieces.py' if pieces else ''),cards=manifest),ensure_ascii=False,indent=2),'utf8')
    with zipfile.ZipFile(src.parent/(series+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
        for f in files+[src/'preview.png',meta]:z.write(f,f.name)






