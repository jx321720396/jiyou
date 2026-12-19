"""Original 2304 x 1296 postal strategy table. Run with Python, Pillow and numpy."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import random, math, numpy as np
root=Path(__file__).resolve().parents[2]
out=root/'design/assets/battle_table'
out.mkdir(exist_ok=True,parents=True)
rng=random.Random(71)
ri=rng.randint
ink='#251b23'; gold='#e2b368'; light='#ffe4a0'; green='#184845'; jade='#2a6559'; cream='#fae9bc'; brown='#654335'; red='#a33530'
im=Image.new('RGBA',(640,360))
d=ImageDraw.Draw(im)
def r(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
def l(c,*pts,w=1):d.line(pts,fill=c,width=w)
def p(c,*pts):d.polygon(pts,fill=c)
def e(x,y,a,b,c):d.ellipse((x-a,y-b,x+a,y+b),fill=c)
def box(x,y,w,h,c,k=3):
    r(x+k,y,w-k*2,h,c);r(x,y+k,w,h-k*2,c)
    for j in range(1,k):r(x+k-j,y+j,w-2*k+2*j,h-2*j,c)
def plate(x,y,w,h,fill,border,shade=ink):
    box(x+1,y+4,w+1,h,shade,5);box(x,y,w,h,ink,5)
    box(x+1,y+1,w-2,h-2,border,4);box(x+2,y+2,w-4,h-4,fill,4)
def star(x,y,a,c):
    p(c,x,y-a,x+1,y-1,x+a,y,x+1,y+1,x,y+a,x-1,y+1,x-a,y,x-1,y-1)
def screw(x,y):
    e(x,y,3,3,ink);e(x,y,2,2,gold);l(brown,x-1,y+1,x+1,y-1);r(x-1,y-1,1,1,light)
def up(pic):return pic.resize((1280,720),0)
def save(pic,name):pic.save(out/(name+'.png'))
# Walnut boards, seams, knots and hand-planed grain
for i in range(8):
    y=i*48-10
    r(0,y,640,48,['#87482e','#7a3b29','#904b2c','#84432c'][i%4])
    for _ in range(182):
        x=ri(-90,640);v=y+ri(2,46);a=ri(8,110)
        l(rng.choice(['#a05a35','#693126','#743822','#95502d']),x,v,x+a//3,v,x+a//2,v+1,x+a,v+1)
    for j in range(3):
        x=ri(0,640);v=y+ri(12,36)
        for k,c in enumerate(['#693326','#914c2e','#ad623a','#71301d','#8b4124','#522623']):e(x,v,24-k*4,6-k,c)
    r(0,y,640,2,'#412028');r(0,y+2,640,1,'#bc7041')
# Leather writing mat and stitched edging
plate(26,16,588,326,'#123837','#b77440','#371f20')
box(31,21,578,316,'#24534a',5)
for _ in range(7800):
    r(ri(32,607),ri(22,335),ri(1,3),1,rng.choice(['#29594e','#1e4d46']))
for y in (24,333):
    for x in range(36,604,5):r(x,y,3,1,'#ad965e')
for x in (34,605):
    for y in range(27,332,5):r(x,y,1,3,'#ad965e')
for x,y in [(40,30),(598,30),(40,326),(598,326)]:screw(x,y)
# Airmail packet tucked under the ledger
def envelope(x,y):
    box(x+2,y+3,106,66,ink)
    r(x,y,106,66,'#dbc195')
    for i in range(1,101,6):
        for j in (1,60):p('#b24132' if i%12==1 else '#366177',x+i,y+j+4,x+i+3,y+j,x+i+6,y+j,x+i+3,y+j+4)
    l('#987456',x,y+59,x+53,y+20,x+105,y+59)
    p('#a68362',x,y+6,x+52,y+46,x+105,y+6)
    p(cream,x,y+6,x+52,y+43,x+105,y+6)
    for a,c in [(13,'#762526'),(11,'#d3432d'),(9,'#8b2120'),(8,'#b32c25')]:e(x+52,y+40,a,a,c)
    star(x+52,y+40,6,'#f28a4c')
envelope(-24,289);envelope(552,10)
# Coffee cup with ceramic handle
for x,y,a,b,c in [(613,311,38,38,ink),(611,306,38,38,'#b79063'),(611,304,37,37,cream),(611,304,33,33,'#c79d72'),(611,304,31,31,'#f1d4a2'),(583,315,13,9,cream),(583,315,9,5,brown),(611,306,26,26,brown),(611,303,26,26,'#fff1cb'),(611,303,23,23,'#a86134'),(611,303,21,21,'#532523'),(613,305,18,18,'#321d20')]:e(x,y,a,b,c)
l('#e4ae66',593,298,597,291,604,287,610,286,w=2)
for x,y in [(597,302),(600,293),(601,297),(627,312),(625,314)]:e(x,y,1,1,'#ca803e')
# Brass fountain pen
def pen(x,y):
    for j in range(102):
        u=x+j//5
        for dx,a,c in [(2,10,ink),(0,9,'#13192a'),(1,2,'#43546a'),(3,1,'#829292'),(7,1,'#342339')]:r(u+dx,y+j,a,1,c)
        if j in (1,3,31,32,35,91,94,95,96):r(u,y+j,9,1,gold);r(u+2,y+j,2,1,light)
    p(gold,x+20,y+101,x+29,y+100,x+29,y+119)
    l(brown,x+25,y+106,x+29,y+119);l(light,x+2,y+4,x+6,y+26,w=2)
pen(584,112)
# Leafy branch crossing top left margin
for x,y,u,v in [(0,2,84,21),(1,4,20,123),(1,0,42,56)]:
    l('#172629',x,y,u,v,w=3)
    for j in range(1,7):
        a=x+(u-x)*j//7;b=y+(v-y)*j//7
        h=(-1)**j
        q,t=(12,h*16) if u>v else (h*15,14)
        p('#0e312e',a,b,a+q//2-6,b+t//2+4,a+q,b+t,a+q//2+6,b+t//2-4)
        p('#649342' if h==1 else '#477643',a,b,a+q//2-6,b+t//2+4,a+q,b+t)
        l('#a9b850',a,b,a+q*3//4,b+t*3//4)
# Gilded bound album
plate(216,4,208,348,'#4c2428','#c68043')
box(220,7,200,340,'#833e2d')
box(222,9,196,336,'#492327')
for x in (219,416):
    for y in range(12,345,4):r(x,y,1,2,gold)
for x in (223,416):
    for y in (10,344):screw(x,y)
for x in (230,394):
    for y in (51,105,254,308):
        box(x-4,y-8,16,17,'#311b22')
        for i,c in enumerate([brown,gold,light,'#b47842',brown]):r(x-5,y-5+i*2,18,2,c)
plate(235,26,170,308,'#18423e',gold)
box(238,29,164,302,'#326354')
box(240,31,160,298,'#153637')
r(246,34,148,292,'#af9674')
for i in range(8):
    for j in range(4):
        x=248+j*36;y=36+i*36
        c=['#f4ead3','#fff6df'][(i+j)%2]
        r(x,y,35,35,c)
        r(x,y,35,1,'#fffaf0');r(x,y,1,35,'#fffaf0')
        hue='#dac8a7'
        for dx,dy in [(3,3),(31,3),(3,31),(31,31)]:r(x+dx,y+dy,1,1,hue)
        star(x+17,y+17,2,hue)
        for _ in range(9):r(x+ri(2,32),y+ri(2,32),1,1,hue)
r(240,178,160,4,'#45302b')
for x in range(241,397,6):r(x,179,4,2,gold)
for x in (242,397):star(x,180,5,light)
# Warm light and falloff are baked into the empty desk only.
yy,xx=np.mgrid[:360,:640]
arr=np.array(im).astype(float)
arr[:,:,:3]*=np.clip(1.045-.22*((xx-284)/330)**2-.16*((yy-139)/210)**2,.62,1.03)[:,:,None]
desk=up(Image.fromarray(np.clip(arr,0,255).astype('uint8')))

im=Image.new('RGBA',(640,360));d=ImageDraw.Draw(im)
# Removable paper and enamel furniture
def paper(x,y,w,h):
    box(x+3,y+5,w,h,'#112827')
    box(x+1,y+2,w,h,'#b17b49')
    box(x,y,w,h,cream)
    for a in (x+3,x+w-4):r(a,y+4,1,h-8,'#d4af76')
    for a in (y+3,y+h-4):r(x+4,a,w-8,1,'#d4af76')
    for a in (x+7,x+w-8):
        for b in (y+7,y+h-8):star(a,b,3,'#b57a49')
def button(x,y,w,h,c):
    plate(x,y,w,h,c,gold)
    r(x+4,y+3,w-8,1,'#cc9057')
def rule(x,y,w):
    r(x,y,w,1,'#c9a26e');star(x+w//2,y,3,brown)
paper(44,34,153,292)
box(49,39,143,36,green)
rule(55,115,131);rule(55,271,131)
button(55,284,45,29,green);button(105,284,81,29,red)
paper(443,36,132,168);paper(443,218,132,108)
box(453,29,112,20,red);box(453,211,112,20,green)
rule(454,121,110)
button(444,5,23,19,green);button(472,5,23,19,green)
for a in (452,457):r(a,11,2,7,cream)
for y,c in [(5,'#762935'),(328,'#18515a')]:
    plate(248,y,144,24,c,gold)
    for j in range(2):star(254+132*j,y+12,3,light)

pic=Image.alpha_composite(desk,up(im))
hd=ImageDraw.Draw(pic)
class PixelDraw:
    def rectangle(self,xy,fill):
        x,y,x2,y2=xy
        hd.rectangle((2*x,2*y,2*x2+1,2*y2+1),fill=fill)
    def line(self,pts,fill,width):hd.line(tuple(v*2 for v in pts),fill=fill,width=2*width)
    def polygon(self,pts,fill):hd.polygon(tuple(v*2 for v in pts),fill=fill)
    text=staticmethod(hd.text)
    rounded_rectangle=staticmethod(hd.rounded_rectangle)
d=PixelDraw()
@lru_cache(None)
def font(n,b):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',n)
def t(x,y,s,n=16,c=ink,align='lm',b=True):
    d.text((x*2,y*2),s,font=font(n,b),fill=c,anchor=align)
def center(x,y,s,n=16,c=ink):t(x,y,s,n,c,'mm')
def card(name,x,y,size):
    folder=out.parent/'instant' if name in ('apple','fist') else root/'assets/art/sprites/basic'
    art=Image.open(folder/('stamp_'+name+'_art.png')).convert('RGBA').resize((size*2,size*2),0)
    pic.alpha_composite(art,(x*2,y*2))
def frame(x,y,w,h,c,k=2):
    d.rounded_rectangle((2*x,2*y,2*(x+w)-1,2*(y+h)-1),radius=5,outline=c,width=k)
def heart(x,y):
    for j,row in enumerate(['0110110','1111111','1111111','0111110','0011100','0001000']):
        for i,v in enumerate(row):
            if v=='1':r(x+i,y+j,1,1,'#ff8873')
for y,name,hp,c in [(5,'敌方',20,'#ff9884'),(328,'我方',18,'#89e6cb')]:
    heart(260,y+9);t(271,y+12,name,16,cream)
    r(293,y+10,55,5,ink);r(294,y+11,int(53*hp/20),3,c)
    t(353,y+12,str(hp)+' / 20',15,cream)
for i in range(8):center(243,54+i*36,str(8-i),13,cream)
for j,a in enumerate('ABCD'):center(265.5+j*36,326,a,13,light)
def unit(col,row,key,atk,hp,enemy):
    x=248+col*36;y=36+(8-row)*36
    r(x+1,y+1,33,33,ink);card(key,x+2,y+2,31)
    frame(x+1,y+1,33,33,'#b93024' if enemy else '#136488',3)
    for off,c,v in [(1,'#143c59',atk),(23,'#882633',hp)]:
        box(x+off,y+24,11,10,c,2);center(x+off+5.5,y+29,str(v),15,'white')
unit(2,7,'bow',2,3,True);unit(2,5,'shield',1,5,True)
unit(1,6,'pawn',1,2,True);unit(2,4,'sword',4,4,False)
unit(1,3,'shield',1,9,False);unit(3,2,'bow',2,3,False)
frame(320,180,36,36,'#578391',3)
for x,y,dx,dy in [(320,144,1,1),(355,144,-1,1),(320,177,1,-1),(355,177,-1,-1)]:
    l('#ff5323',x+dx*7,y,x,y,x,y+dy*7,w=2)
box(355,150,32,20,red);center(371,160,'−2',20,'white')
p(red,351,160,356,156,356,164)
t(57,50,'01    边境试战',20,cream);t(57,65,'第 3 回合   ·   我方行动',15,light)
for x,a,b in [(58,'邮资','30 / 50'),(132,'调位','1 / 1')]:
    t(x,86,a,15,brown);t(x,101,b,22,green)
r(121,84,1,21,'#ceab79')
t(56,126,'手牌   4',17);t(185,126,'牌库  8',15,brown,'rm')
for i,(key,name,cost) in enumerate([('apple','苹果',10),('fist','拳头',20),('pawn','兵',10),('knight','马',30)]):
    x=60+i%2*66;y=138+i//2*66
    if i==1:box(x-5,y-4,61,65,'#a93626');frame(x-4,y-3,59,63,light)
    card(key,x,y,50)
    center(x+25,y+55,f'{name}  {cost}',15,cream if i==1 else ink)
center(77.5,298,'守备',17,cream);center(145.5,298,'结束回合',20,cream)
center(509,39,'邮  票  详  情',17,cream);center(483.5,14,'?',18,cream)
card('fist',454,60,51)
t(512,68,'拳头',23);t(512,86,'即用邮票',15,red);t(512,102,'邮资  20',15,brown)
t(455,136,'对一张敌方邮票',17);t(455,149,'直接造成 2 点伤害。',17)
box(453,162,112,31,'#eed3a0');t(459,171,'目标   C5   盾',15,red);t(459,184,'生命   5  →  3',16,red)
center(509,221,'行  动  记  录',17,cream)
for i,(s,c) in enumerate([('03    我方回合开始',green),('＋    补给 2 张邮票',brown),('B3    部署了盾',ink),('C4    剑攻击敌方盾',ink),('C5    盾受到 4 点伤害',red)]):t(454,244+i*16,s,15,c)
# The exact 128 px pitch is defined per cell, with outer margins absorbing the remainder.
def native(src):
    dest=Image.new('RGBA',(2304,1296))
    xs=[0,496,784,1280];ys=[0,72,648,720]
    xx=[0,896,1408,2304];yy=[0,136,1160,1296]
    for a in range(3):
        for b in range(3):
            part=src.crop((xs[a],ys[b],xs[a+1],ys[b+1]))
            dest.paste(part.resize((xx[a+1]-xx[a],yy[b+1]-yy[b]),0),(xx[a],yy[b]))
    return dest
empty=native(desk)
grid=empty.crop((896,136,1408,1160))
assert grid.size==(512,1024)
save(grid,'bg_grid_4x8')
save(empty,'bg_post_office')
save(native(up(im)),'ui_battle_panels')
save(native(pic),'battle_preview')


# Victory stationery. Slot origin (940, 80) in the 1280 x 680 envelope.
def victory():
    global d
    paper_face=Image.new('RGBA',(320,170))
    d=ImageDraw.Draw(paper_face)
    r(0,0,320,170,'#e5c992')
    r(1,1,318,167,'#fff1d2')
    for j in range(0,320,10):
        c=red if j%20==0 else '#24506a'
        for v in (2,161):
            p(c,j,v+6,j+4,v,j+9,v,j+5,v+6)
    for j in range(10,160,10):
        for u in (2,311):
            p(red if j%20==0 else '#24506a',u,j+4,u+6,j,u+6,j+5,u,j+9)
    for _ in range(800):r(ri(10,309),ri(10,159),1,1,rng.choice(['#f7e6c4','#fffae4']))
    for j in range(6):
        x=21+j*13
        r(x,21,11,14,red);r(x+1,22,9,12,'#fff1d2')
    # Tiny border post in the foothills
    for x in range(13,127):
        h=int(17+9*math.sin(x*.086)+6*math.cos(x*.19))
        r(x,156-h,h//10+1,h,'#ebd7ad')
    for x in range(13,112):
        h=int(8+5*math.cos(x*.12))
        r(x,156-h,1,h,'#c1ad7d')
    for x,y in [(22,141),(31,132),(82,139),(90,143),(100,147),(16,146)]:
        r(x,y,2,153-y,green)
        for j in range(3):p(green,x,y-6+j*4,x-4-j,y+2+j*4,x+4+j,y+2+j*4)
    r(42,132,33,19,'#c9864a');r(44,134,29,17,'#fdf1c6')
    r(66,122,5,10,brown);p(red,38,133,48,121,68,121,79,133)
    r(38,133,42,2,brown);r(55,139,7,12,green)
    for x in (46,65):
        r(x,138,6,7,brown);r(x+1,139,4,5,gold)
    for y in (106,131):r(120,y,171,1,'#b29b74')
    face=paper_face.resize((1280,680),0)
    save(face,'ui_victory_envelope')
    mark=Image.new('RGBA',face.size)
    # Double-ring postmark and cancellation waves cross the perforations.
    d=ImageDraw.Draw(mark)
    col=(31,51,71,215)
    for radius,width in [(111,7),(96,3)]:
        d.ellipse((936-radius,303-radius,936+radius,303+radius),outline=col,width=width)
    for k in range(3):
        d.line([(x,277+k*27+round(10*math.sin(x/26))) for x in range(578,820)],fill=col,width=6)
    for y in (270,336):d.line((848,y,1024,y),fill=col,width=4)
    for y in (238,368):star(936,y,17,col)
    d.text((936,302),'胜  利',font=font(42,True),anchor='mm',fill=col)
    shifted=Image.new('RGBA',face.size)
    shifted.alpha_composite(mark,(-62,-28))
    mark=shifted
    save(mark,'ui_victory_postmark')
    scene=Image.alpha_composite(empty,Image.new('RGBA',empty.size,(20,14,23,150)))
    d=ImageDraw.Draw(scene)
    d.rectangle((528,302,1808,982),fill='#291c1c')
    scene.alpha_composite(face,(512,282))
    def label(x,y,s,n,c=green,a='lm'):
        d.text((512+x,282+y),s,font=font(n,True),fill=c,anchor=a)
    for i,ch in enumerate('000001'):label(106+52*i,110,ch,35,red,'mm')
    label(84,256,'边境来信',82)
    label(88,344,'第 01 关   /   边境试战',34,brown)
    label(488,388,'致    集邮人',40)
    label(488,481,'最后一击    ·    剑',40)
    label(1160,588,'边境邮局    ·    通关纪念',30,brown,'rm')
    scene.alpha_composite(Image.open(root/'assets/art/sprites/basic/stamp_sword.png').convert('RGBA').resize((256,256),0),(1452,362))
    scene.alpha_composite(mark,(512,282))
    d.rounded_rectangle((946,1050,1358,1156),radius=12,fill=red,outline=gold,width=6)
    label(640,821,'收入邮册',44,cream,'mm')
    label(640,-126,'战 斗 胜 利',70,light,'mm')
    save(scene,'victory_preview')
victory()


