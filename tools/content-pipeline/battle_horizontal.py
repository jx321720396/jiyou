"""Horizontal battle studies. Standalone art, no battle rule changes."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
from stamp_stats import draw_stats
root=Path(__file__).resolve().parents[2]
out=root/'design/assets/battle_table/horizontal'
out.mkdir(parents=True,exist_ok=True)
W,H=1536,864
ink='#221823'; gold='#d6a154'; ivory='#ffedbd'; jade='#164942'; red='#983a31'
def rect(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
def line(c,*xy,w=2):d.line(xy,fill=c,width=w)
def poly(c,*xy):d.polygon(xy,fill=c)
def oval(x,y,a,b,c):d.ellipse((x-a,y-b,x+a,y+b),fill=c)
def box(x,y,w,h,c,k=8):poly(c,x+k,y,x+w-k-1,y,x+w-1,y+k,x+w-1,y+h-k-1,x+w-k-1,y+h-1,x+k,y+h-1,x,y+h-k-1,x,y+k)
def rim(x,y,w,h,*cs):
    for i,c in enumerate(cs):box(x+i*3,y+i*3,w-i*6,h-i*6,c,max(2,12-2*i))
def diamond(x,y,a,c):poly(c,x-a,y,x,y-a,x+a,y,x,y+a)
def text(x,y,s,n,c=ivory,anchor='mm'):
    d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n),fill=c,anchor=anchor)
def sprite(key,ch=False):
    sub='chess_diagonal/stamp_chess_'+key+'_diagonal' if ch else 'basic/stamp_'+key
    path=root/'assets/art/sprites'/(sub+'_art.png')
    if key in ['fist','apple']:path=out.parents[1]/'instant'/('stamp_'+key+'_art.png')
    return Image.open(path).convert('RGBA')
def paste(im,x,y):
    shadow=Image.new('RGBA',im.size,(37,15,9,0))
    shadow.putalpha(im.getchannel('A').point(lambda a:a*95//255))
    canvas.alpha_composite(shadow,(x+2,y+4))
    canvas.alpha_composite(im,(x,y))
def wood(x,y,w,h,colors):
    rect(x,y,w,h,colors[0])
    for j in range(h*2):
        a=rng.randrange(w);b=rng.randrange(h-4)
        n=min(rng.randint(30,430),w-a)
        line(rng.choice(colors),x+a,y+b,x+a+n//3,y+b,x+a+n//2,y+b+2,x+a+n,y+b+2,w=rng.choice([1,2,3]))
def background(ch):
    global canvas,d,rng
    rng=random.Random(402)
    canvas=Image.new('RGBA',(W,H),ink);d=ImageDraw.Draw(canvas)
    for y in range(0,H,96):
        wood(0,y,W,92,['#583027','#482226','#663526','#713d2a'])
        rect(0,y,W,3,'#905331')
    rim(24,14,1488,834,ink,gold,'#361e22','#123432','#1c4944')
    for x in range(48,1486,12):
        for y in (34,828):rect(x,y,6,2,'#b39962')
    rim(48,92,1440,584,ink,'#a9723c','#523120','#864a2b','#4a2821',gold,'#4d2722')
    rim(226,103,1084,562,ink,'#cd9552','#714025',ink,'#e5b96e')
    if ch:
        wood(242,118,1052,532,['#683924','#62321f','#713f26','#78452c'])
        for x in [251,1284]:
            rect(x,129,2,510,'#b48048')
        for y in (128,638):rect(251,y,1035,2,'#b48048')
        for x,a in [(265,1),(1271,-1)]:
            for y,b in [(142,1),(626,-1)]:
                for j in [0,9,18]:
                    line('#c08b4a',x,y+b*(56-j),x+a*(56-j),y,w=3)
                diamond(x+10*a,y+10*b,6,gold)
        for radius in [94,100,124]:
            d.ellipse((768-radius,384-radius,768+radius,384+radius),outline='#865333',width=3)
        for k in range(32):
            a=k*math.pi/16
            diamond(768+round(112*math.cos(a)),384+round(112*math.sin(a)),5,'#865333')
        poly('#865333',713,338,742,356,768,318,794,356,823,338,807,405,729,405)
        rect(730,412,76,10,'#865333')
        for x,y in [(713,334),(768,314),(823,334)]:oval(x,y,6,6,'#865333')
    else:
        rect(242,118,1052,532,'#f7ecd1')
        for j in range(4900):rect(rng.randrange(245,1290),rng.randrange(120,648),rng.randrange(1,5),2,rng.choice(['#efe1c4','#fff7df']))
        for i,c in enumerate(['#ecdfbe','#e5d4b2']):
            pts=[(242,649)]+[(x,round(576+i*36+22*math.sin(x/79)+rng.randrange(-15,16))) for x in range(242,1294,15)]+[(1293,649)]
            d.polygon(pts,fill=c)
        for x in range(254,1280,24):
            for y in (121,642):poly('#b87f65' if x%48==14 else '#799391',x,y+5,x+5,y,x+18,y,x+13,y+5)
        for radius in (91,99,123):
            d.ellipse((768-radius,384-radius,768+radius,384+radius),outline='#e9dabb',width=4)
        for k in range(16):
            a=k*math.pi/8;diamond(768+round(111*math.cos(a)),384+round(111*math.sin(a)),5,'#e9dabb')
        d.rectangle((712,350,824,418),outline='#e7d7b4',width=6)
        line('#e7d7b4',713,352,768,394,823,352,w=6)
    for x,c in [(68,'#195550'),(1310,'#802f31')]:
        rim(x,113,158,542,ink,gold,c)
        for y in [138,629]:
            for u in (x+24,x+133):
                oval(u,y,7,7,ink);oval(u,y,5,5,gold);line('#835136',u-3,y+3,u+3,y-3)
        for y in [214,553]:
            rect(x+26,y,106,2,gold);diamond(x+79,y,7,gold)
        for y in (256,512):
            for dx in [-24,0,24]:diamond(x+79+dx,y,8 if dx==0 else 4,gold)
        # Heraldic postal keep or chess rook
        u=x+79
        for j in [0,1]:
            a=u+3-3*j;b=375+5-5*j;col=ink if not j else ivory
            if ch:
                for k in [-30,0,30]:rect(a+k-10,b-52,20,26,col)
                rect(a-40,b-32,80,16,col);rect(a-25,b-16,50,54,col)
                rect(a-34,b+38,68,10,col);rect(a-44,b+50,88,10,col)
            else:
                rect(a-39,b-5,78,50,col);poly(col,a-52,b-9,a,b-51,a+52,b-9)
                rect(a-45,b+46,90,7,col)
        rect(u-10,391,20,30,c)
        if not ch:
            for q in [-26,26]:rect(u+q-6,383,12,17,c)
            diamond(u,350,10,c)
        else:rect(u-6,367,12,17,c)
    canvas.save(out/('bg_chess.png' if ch else 'bg_letter.png'))
def interlock(tiles):
    """Draw each occupied pair once. Preserve the exposed outer perforations."""
    import numpy as np
    # Retain the original right/bottom edge and fill its holes from the adjacent stamp.
    for (x,y),first in tiles.items():
        for vertical in (False,True):
            dx,dy=(0,1) if vertical else (1,0)
            second=tiles.get((x+128*dx,y+128*dy))
            if second is None:continue
            a,b=np.asarray(first),np.asarray(second)
            if vertical:a,b=a.transpose(1,0,2),b.transpose(1,0,2)
            strip=np.zeros((128,12,4),dtype=np.uint8)
            for t in range(5,123):
                cut=int(np.count_nonzero(a[t,122:,3]))
                strip[t,:cut]=a[t,122:122+cut]
                strip[t,cut:]=b[t,6]
                solid=b[t,:6,3]>0
                strip[t,6:][solid]=b[t,:6][solid]
                strip[t,cut,:3]=strip[t,cut,:3]*0.78+np.array([246,219,172])*0.22
            assert strip[5:123,:,3].min()==255
            if vertical:strip=strip.transpose(1,0,2)
            canvas.alpha_composite(Image.fromarray(strip),(x+dx*122,y+dy*122))
        if all((x+128*i,y+128*j) in tiles for i,j in [(1,0),(0,1),(1,1)]):
            for i in range(2):
                for j in range(2):
                    c=tiles[x+128*i,y+128*j].getpixel((121-115*i,121-115*j))
                    rect(x+123+i*5,y+123+j*5,5,5,c)
            line(ink,x+127,y+123,x+127,y+132,w=1)
            line(ink,x+123,y+127,x+132,y+127,w=1)


def render(ch):
    background(ch)
    text(76,57,'02   国际象棋篇' if ch else '01   边境试战',28,ivory,'lm')
    text(768,57,'第  3  回合     ·     我方行动',26)
    text(1454,57,'行动记录      │      暂停',22,ivory,'rm')
    for x,name,hp,c in [(147,'我方',18,'#91e2cd'),(1389,'敌方',20,'#ffad87')]:
        text(x,178,name,28)
        text(x,588,str(hp)+' / 20',24)
        rect(x-54,605,108,9,ink);rect(x-52,607,int(104*hp/20),5,c)
    if ch:
        own=[(0,2,'rook',3,6),(1,0,'knight',4,4),(2,2,'bishop',3,4),(3,1,'pawn',1,2)]
        opposing=[(4,1,'pawn',1,2),(5,3,'queen',4,6),(6,1,'knight',4,4),(7,0,'rook',3,6)]
        hand=[('pawn','兵',10),('knight','马',30),('bishop','相',30),('rook','车',40)]
    else:
        own=[(0,1,'bow',2,3),(1,3,'shield',1,9),(2,1,'sword',4,5),(3,2,'sword',4,4)]
        opposing=[(4,2,'shield',1,5),(5,0,'sword',4,5),(6,2,'bow',2,3),(7,1,'shield',1,9)]
        hand=[('apple','苹果',10),('fist','拳头',20),('sword','剑',20),('bow','弓',30)]
    units=[(*unit,enemy) for enemy,group in [(False,own),(True,opposing)] for unit in group]
    tiles={}
    for j,i,key,atk,hp,enemy in units:
        x=256+j*128;y=128+i*128
        im=sprite(key,ch)
        # The sword source faces left. Mirror only the illustration, before labels.
        if enemy != (key == 'sword'):
            im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        assert im.size==(128,128)
        paste(im,x,y)
        tiles[x,y]=im
    interlock(tiles)
    for j,i,key,atk,hp,enemy in units:
        x=256+j*128;y=128+i*128
        draw_stats(canvas,x,y,atk,hp,ch)
    text(84,727,'邮资',22,gold,'lm');text(84,778,'30 / 50',33,ivory,'lm')
    text(255,727,'调位',22,gold,'lm');text(255,778,'1 / 1',33,ivory,'lm')
    text(401,733,'手牌  4',20);text(401,774,'牌库  8',20)
    for i,(key,name,cost) in enumerate(hand):
        x=490+145*i
        paste(sprite(key,ch).resize((104,104),0),x,690)
        text(x+52,811,name+'   '+str(cost),19)
    for x,w,c,name in [(1110,120,'#255951','守备'),(1250,206,red,'结束回合')]:
        rim(x,713,w,80,ink,gold,c);text(x+w//2,752,name,26)
    canvas.save(out/('preview_chess.png' if ch else 'preview_letter.png'))
if __name__ == '__main__':
    for chapter in (False,True):render(chapter)


def join_study():
    global canvas,d
    canvas=Image.new('RGBA',(576,288),'#f7ecd1')
    d=ImageDraw.Draw(canvas)
    tiles={(304+i%2*128,16+i//2*128):sprite(k) for i,k in enumerate(['sword','shield','bow','knight'])}
    for (x,y),im in tiles.items():
        canvas.alpha_composite(im,(x,y))
        canvas.alpha_composite(im,(x-288,y))
    initial=canvas.crop((16,16,272,272))
    interlock(tiles)
    result=canvas.crop((304,16,560,272))
    for y in range(5,251):
        for x in range(123,133):
            assert result.getpixel((x,y))[:3]!=(247,236,209)
            assert result.getpixel((y,x))[:3]!=(247,236,209)
    for edge in [(0,0,256,5),(0,251,256,256),(0,0,5,256),(251,0,256,256)]:
        assert initial.crop(edge).tobytes()==result.crop(edge).tobytes()
    canvas.resize((1152,576),0).save(out/'join_study.png')
if __name__=='__main__':join_study()




def facing_preview():
    pairs=Image.new('RGB',(544,288))
    for row,(name,positions) in enumerate([
            ('letter',[(2,1),(5,0),(3,2),(4,2)]),
            ('chess',[(1,0),(6,1),(3,1),(4,1)])]):
        frame=Image.open(out/('preview_'+name+'.png'))
        for k,(col,i) in enumerate(positions):
            x,y=256+col*128,128+i*128
            pairs.paste(frame.crop((x-8,y-8,x+136,y+136)),(k*128+(16 if k>=2 else 0),144*row))
    pairs.resize((1088,576),0).save(out/'check.png')
if __name__=='__main__':facing_preview()
