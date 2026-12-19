"""Original ivory chess silhouettes for base_stamps.py --pieces."""
from PIL import Image, ImageDraw, ImageFilter
import math,random
def render(i,tilted=False,diagonal=False):
    rng=random.Random(615+i)
    palette=[
        '190e28 351435 5a1940 952044 cc3452 f76b6e ffaf71',
        '100d2b 241442 3d2469 5b3293 884ccc b886f1 eebff7',
        '071323 0c2240 153867 1c5795 388aca 6cbbdd aeeafb',
        '200f24 391530 652039 9b3836 d36237 e79145 ffd881',
        '081722 092839 0a424d 136467 20878a 3db79c 9beec2',
        '100f24 211a38 40254a 72364a ae5933 ee9936 ffda72'][i]
    pal=['#'+x for x in palette.split()]
    sky=Image.new('RGBA',(64,64))
    d=ImageDraw.Draw(sky)
    for y in range(64):
        for x in range(64):
            r=math.hypot(x-32,y-33)
            v=6.8-r/5.2+((x+y)%2)*.32
            if y>=44:
                v=1.1+((int((x-32)/(y-30)*3+32)+int(124/(y-30)))%2)*1.4+(62-y)/14
            d.point((x,y),pal[max(0,min(6,int(v)))])
    d.ellipse((10,11,54,55),outline=pal[3])
    if not tilted:
        d.ellipse((12,51,53,57),pal[0])
    else:
        for x,y,length in [(6,33,14),(11,34,21),(29,50,25),(34,52,20),(24,55,8),(10,25,7)]:
            line_end=(x+length,y-length)
            d.line((x,y,*line_end),pal[4])
            d.line((x,y+2,x+length//2,y+2-length//2),pal[2])
    ink='#100f21'; white='#ffffef'; ivory='#ffe6b6'; shade='#b9988e'; dark='#756279'
    gold='#e68c30'; sun='#ffdc69'
    pic=Image.new('RGBA',sky.size)
    d=ImageDraw.Draw(pic)
    def poly(c,*p):d.polygon(p,c)
    def rect(c,*p):d.rectangle(p,c)
    def line(c,*p,n=1):d.line(p,c,width=n)
    def ball(x,y,r):
        for off,rad,c in [(0,r,dark),(-1,r-1,shade),(-2,r-2,ivory)]:
            if rad>0:d.ellipse((x+off-rad,y+off-rad,x+off+rad,y+off+rad),c)
        d.ellipse((x-r//2-1,y-r//2-1,x-r//2+1,y-r//2+1),white)
    def profile(start,widths,metal=False):
        cs=[shade,white,ivory,shade,dark,ivory] if not metal else ['#9a4b26','#fff4a1',sun,gold,'#a94b27',gold]
        for y,r in enumerate(widths,start):
            for x in range(-r,r+1):
                t=x/r
                d.point((32+x,y),cs[0 if t<-.86 else 1 if t<-.34 else 2 if t<.16 else 3 if t<.48 else 4 if t<.9 else 5])
    def collar(y,r):
        rect(ink,32-r,y-1,32+r,y+3)
        profile(y,[r-1,r,r-1],True)
    def jewel(y):
        poly(ink,32,y-4,36,y,32,y+4,28,y)
        poly(pal[4],32,y-3,35,y,32,y+3,29,y)
        line(white,31,y,32,y-2)
    profile(30,[7,7,6,5,5,5,5,5,6,6,7,8,9,10,11,12])
    if i==0:
        poly(gold,18,18,25,23,24,14,30,21,32,11,35,21,41,14,40,23,46,18,40,30,24,30)
        poly(sun,18,18,26,25,24,14,30,23,32,12,34,24,41,14,38,26,46,18,39,28,24,28)
        poly(white,20,20,26,26,25,17,29,25,32,15,32,27,24,27)
        for x,y in [(18,17),(24,14),(32,10),(41,14),(46,17)]:
            d.ellipse((x-2,y-2,x+2,y+2),gold)
            rect(white,x-1,y-1,x,y)
        collar(29,10)
        jewel(27)
    if i==1:
        profile(14,[1,2,3,4,5,6,7,8,8,9,9,9,8,7,6,5])
        ball(32,12,2)
        line(ink,30,24,39,15,n=3)
        line(sun,32,25,40,17)
        collar(30,10)
        poly(pal[4],29,34,35,34,37,42,32,39,27,42)
    if i==2:
        profile(22,[13,13,12,11,10,10,9,9,8,8,8,8,8,8,8,8,9,9,10,10,11,11])
        for x in [19,29,39]:
            rect(shade,x,15,x+6,22)
            rect(ivory,x,15,x+4,21)
            rect(white,x,15,x+6,16)
        collar(27,11)
        rect(ink,30,34,34,40)
        rect(ink,31,33,33,34)
        line(gold,31,34,31,39)
    if i==3:
        pic=Image.new('RGBA',sky.size)
        d=ImageDraw.Draw(pic)
        poly(dark,19,45,20,37,22,32,19,32,24,25,20,26,26,19,34,16,41,10,40,21,49,32,47,38,42,38,36,34,40,44)
        poly(ivory,23,44,28,33,31,27,27,25,34,17,39,13,38,21,47,32,45,36,37,31,33,30,36,43)
        poly(shade,29,44,34,32,38,34,42,44)
        line(white,23,41,26,35,30,30,30,26,35,19,n=2)
        line(sun,20,37,24,30,22,30,28,23,25,23,32,17,n=2)
        poly(ink,34,24,40,23,38,26,35,26)
        rect(ink,44,32,45,33)
        line(gold,42,27,37,32,30,28,n=2)
        line(sun,42,26,37,31)
        rect(pal[4],31,28,33,30)
        rect(white,31,28,31,28)
    if i==4:
        ball(32,23,10)
        collar(33,9)
    if i==5:
        rect(gold,30,7,34,20)
        rect(gold,27,12,37,15)
        rect(sun,30,7,32,19)
        rect(white,27,12,36,13)
        profile(19,[6,10,12,13,13,13,12,11,10,9,8])
        line(white,20,23,24,21,29,21,n=2)
        collar(29,11)
        jewel(26)
    collar(44,12 if i!=4 else 10)
    profile(47,[10,11,12,12] if i!=4 else [8,9,10,10])
    collar(50,11 if i!=4 else 10)
    rect(ink,22,53,42,53)
    if diagonal:
        # Work in axial coordinates. One foot and one pivot for all six dies.
        cut=[33,34,31,38,37,33][i]
        top=[15,18,24,18,22,14][i]
        neck=[60,61,55,68,61,59][i]
        head=pic.crop((0,[8,10,15,10,13,7][i],64,cut))
        long=Image.new('RGBA',(160,160))
        long.paste(head.resize((128,neck-top),0),(15,top))
        d=ImageDraw.Draw(long)
        def band(y,r,metal=False):
            shades=('#ae5424','#fffab6','#ffde69','#f69e31','#ad5127','#ffe491') if metal else (shade,white,ivory,shade,dark,ivory)
            for x in range(-r,r):
                t=(x+.5)/r
                d.point((80+x,y),shades[0 if t<-.89 else 1 if t<-.42 else 2 if t<.12 else 3 if t<.44 else 4 if t<.91 else 5])
        for y in range(neck,122):
            t=(y-neck)/(121-neck)
            waist=[6,6,10,8,6,7][i]
            flare=[9,9,10,12,8,9][i]
            radius=waist+flare*(1-t)**4+(21-waist)*t**3.1
            band(y,round(radius))
        if i==2:
            rect(ink,77,65,82,79)
            rect(ink,78,63,81,65)
            line(gold,78,66,78,76)
        if i==1:
            poly(pal[4],74,61,85,61,84,78,80,74,75,78)
            line(pal[6],76,62,76,73)
        for y,r in enumerate([21,23,24,24,23,21,20,21,22,23,24,25,26,26,26,25,24,23],122):
            band(y,r,y<=126 or y>=134)
        pic=long.rotate(-45,Image.Resampling.NEAREST).crop((16,16,144,144))
    elif tilted:
        # Keep the head and foot proportions, lengthening only the carved shaft.
        extra=[7,9,10,9,11,7][i]
        long=Image.new('RGBA',(64,64+extra))
        cut=[33,34,31,37,37,33][i]
        long.paste(pic.crop((0,0,64,cut)))
        long.paste(pic.crop((0,44,64,54)).resize((54,9),0),(5,44+extra))
        d=ImageDraw.Draw(long)
        height=44+extra-cut
        for j in range(height):
            t=j/(height-1)
            width=round(4+2*(1-t)**5+6*t**3)
            if i==2:width=round(7+3*t**4)
            if i==3:width=round(8+1*(1-t)**4+3*t**3)
            profile(cut+j,[width])
        if i==1:
            poly(pal[4],29,34,35,34,36,46,32,42,28,46)
            line(pal[6],30,34,30,42)
        if i==2:
            rect(ink,30,36,34,45)
            rect(ink,31,35,33,36)
            line(gold,31,36,31,44)
        if i==3:
            poly(dark,21,35,29,34,25,47,20,50,23,43,19,44)
            line(sun,20,37,22,36,20,43,23,41,21,49)
        angle=[28,29,30,30,29,27][i]
        long=long.resize((128,128+2*extra),0)
        pic=long.rotate(-angle,Image.Resampling.NEAREST,center=(64,64+extra),translate=(0,-extra))
        pic=pic.crop((0,0,128,128))
        pic=pic.transform((128,128),Image.Transform.AFFINE,(1.04,-.053,-2 if i==0 else 0,0,1.045,-3),resample=0)
    outline=Image.new('RGBA',pic.size,ink)
    outline.putalpha(pic.getchannel('A').filter(ImageFilter.MaxFilter(5 if tilted else 3)))
    outline.alpha_composite(pic)
    fx=Image.new('RGBA',sky.size)
    d=ImageDraw.Draw(fx)
    for j in range(52):
        x,y=rng.randrange(4,60),rng.randrange(14,46)
        if not outline.getpixel((x*2,y*2) if tilted else (x,y))[3]:d.point((x,y),pal[rng.choice([3,5,6])])
    for x,y in ([(10,22),(53,43)] if tilted else [(12,28),(51,36)]):
        line(sun,x-2,y,x+2,y)
        line(white,x,y-3,x,y+3)
    return sky,outline,fx





