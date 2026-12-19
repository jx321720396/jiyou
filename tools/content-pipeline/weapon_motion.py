"""Sword and archery cut-ins. Run with Python, Pillow and numpy.
All artwork is drawn from the base stamp recipes. No flattened weapon cutouts.
"""
import math
import random
from PIL import Image, ImageDraw, ImageChops
import base_stamps as art
import battle_horizontal as board
from stamp_stats import NUMBERS, draw_stats
from sword_strike import glint

OUT = board.out / 'weapons'
ASSETS = board.root / 'assets/art/sprites/battle'
MASK = Image.open(str(art.base)+'_mask.png').convert('L')
NEAR = Image.Resampling.NEAREST
FLIP = Image.Transpose.FLIP_LEFT_RIGHT
A = (48, 72)
FPS = 25


def layer(draw):
    image = art.canvas()
    draw()
    return image.resize((128,128), NEAR)


def over(*images):
    result = images[0].copy()
    for image in images[1:]:
        result.alpha_composite(image)
    return result


def clipped(image):
    image = image.copy()
    image.putalpha(ImageChops.multiply(image.getchannel('A'), MASK))
    return Image.alpha_composite(Image.new('RGBA', image.size), image)


def split(kind):
    sword = kind == 'sword'
    idx = 0 if sword else 1
    art.rng = random.Random(idx + 305)
    sky = art.landscape(idx).resize((128,128), NEAR)
    silhouette = art.canvas()
    art.weapon(idx)
    fx = art.canvas()
    star = layer(lambda: art.glint(*[(23,19),(54,21)][idx]))
    art.d = ImageDraw.Draw(fx)
    for _ in range(15):
        x,y = art.rng.randrange(4,60),art.rng.randrange(14,49)
        if silhouette.getpixel((x,y))[3] == 0:
            art.d.point((x,y),art.Y)
    fx = fx.resize((128,128), NEAR)
    actor = layer(art.sword_actor if sword else art.archer)
    back = clipped(over(sky, actor))
    prop = layer(art.blade if sword else art.arrow)
    front = layer(art.gauntlet if sword else art.bow_frame)
    prop = over(prop,star)
    if sword:
        back,prop,front,fx = [i.transpose(FLIP) for i in (back,prop,front,fx)]
        # Preserve published blade details where they are visible under the glove.
        visible = ImageChops.subtract(prop.getchannel('A'),front.getchannel('A'))
        prop.paste(board.sprite(kind).transpose(FLIP),(0,0),visible)
        static = clipped(over(back,prop,front,fx))
    else:
        static = clipped(over(back,layer(art.bow_string),prop,front,fx))
    master = board.sprite(kind)
    if sword:
        master = master.transpose(FLIP)
    assert static.tobytes()==master.tobytes(), (kind,ImageChops.difference(static,master).convert('RGB').getbbox())
    return back,prop,front,fx,master



def point(p, angle, scale, vec):
    a = math.radians(angle)
    cs,sn = math.cos(a)*scale, math.sin(a)*scale
    return (p[0]+cs*vec[0]-sn*vec[1], p[1]+sn*vec[0]+cs*vec[1])


def rigid(image, size, pivot, p, angle, scale=1):
    # Inverse map with a single nearest-neighbour sample about the grip/nock.
    a = math.radians(angle)
    c,s = math.cos(a)/scale, math.sin(a)/scale
    matrix = c,s,pivot[0]-c*p[0]-s*p[1],-s,c,pivot[1]+s*p[0]-c*p[1]
    return image.transform(size,Image.Transform.AFFINE,matrix,NEAR)


def tween(keys,t):
    for (i,*start),(j,*end) in zip(keys,keys[1:]):
        if i<=t<=j:
            return tuple(a+(b-a)*(t-i)/(j-i) for a,b in zip(start,end))
    return keys[-1][1:]


def shadow(dst,body,h):
    if h<=0:return
    shade=Image.new('RGBA',dst.size,'#28162b')
    shade.putalpha(body.getchannel('A').point(lambda n: int(n*.34)))
    dst.alpha_composite(shade,(round(h*.45),round(h)))


# t, guard displacement, rotation (clockwise), scale
SWING=[(0,0,0,0,1),(2,-4,1,-8,1.02),(5,6,-14,-31,1.12),
       (8,26,-27,-58,1.19),(10,34,-28,-61,1.20),
       (11,47,-34,-43,1.23),(12,60,-37,-17,1.27),
       (13,71,-36,15,1.30),(14,78,-32,46,1.31),(15,78,-32,46,1.31),
       (16,83,-26,68,1.26),(17,85,-22,85,1.21),(19,70,-18,93,1.11),
       (21,33,-14,91,.97),(23,5,-9,70,.95),(25,-4,-9,24,.98),(27,4,-12,-4,1.03),
       (29,-1,-2,-3,1),(30,0,0,0,1),(31,0,0,0,1)]


def pose(t):
    dx,dy,rot,mag=tween(SWING,t)
    return (A[0]+47+dx,A[1]+81+dy),rot,mag


def sweep(layer,t):
    d=ImageDraw.Draw(layer)
    start=max(10,t-4.25)
    end=min(18,t)
    if start>=end:return
    for outer,width,col in ((1.12,.40,'#ed5b2380'),(1.07,.25,'#ffa327ee'),
                            (1.02,.14,'#fffba6ff'),(.88,.045,'#fff6e3dd')):
        path=[]
        for step in range(21):
            u=step/20
            p,angle,s=pose(start+(end-start)*u)
            k=width*math.sin(u*math.pi*.88)
            path.append((point(p,angle,s*outer,(64,-52)),point(p,angle,s*(outer-k),(64,-52))))
        d.polygon([z[0] for z in path]+[z[1] for z in reversed(path)],fill=col)


def sword_anim(layer,t,prop,front,fx):
    p,angle,scale=pose(t)
    blade=rigid(prop,layer.size,(47,81),p,angle,scale)
    lift=max(0,min(1,t/6,(30-t)/5))
    shadow(layer,blade,14*lift)
    layer.alpha_composite(front,A)
    sweep(layer,t)
    layer.alpha_composite(blade)
    if t<=2 or t>=28:
        layer.alpha_composite(front,A)
    layer.alpha_composite(fx,A)
    if 3<=t<=12 or 26<=t<=29:
        x,y=point(p,angle,scale,(60,-49))
        r=[5,8,12,8,9,12,16,13,9,5][t-3] if t<=12 else 6
        d=ImageDraw.Draw(layer)
        glint(d,round(x),round(y),r,'#55ddff')
        glint(d,round(x),round(y),r*2//3,'#fffbe7')


# t, nock x/y relative to archer, arrow rotation
SHOT=[(0,20,72,0),(4,13,69,1),(7,9,66,2),(8,9,66,2),
      (9,34,59,4),(10,76,49,8),(11,126,40,14),
      (12,172,37,20),(13,204,41,25),(14,215,46,28),
      (15,215,46,28),(17,213,49,26),(20,213,49,26)]
STRING=[(0,20,72),(4,13,69),(7,9,66),(8,9,66),(9,34,59),
        (10,70,72),(11,57,71),(12,66,71),(14,61,71),(16,63,71),
        (21,63,71),(24,48,72),(27,26,72),(29,20,72),(31,20,72)]


def bow_anim(layer,t,prop,front,fx):
    sx,sy=tween(STRING,t)
    if t in (0,29,30,31):
        layer.alpha_composite(layer_string,A)
    else:
        d=ImageDraw.Draw(layer)
        d.line([(100,100),(round(sx)+48,round(sy)+72),(120,180)],fill='#fff5de',width=2)
    if t<=20:
        x,y,angle=tween(SHOT,t)
        nock=(48+x,72+y)
        shaft=rigid(prop,layer.size,(20,72),nock,angle)
        if 10<=t<=14:
            tail=ImageDraw.Draw(layer)
            for i in range(3):
                line_y=round(nock[1])+i*7-7
                x0=round(nock[0])-16
                tail.line((x0-56+i*12,line_y+3,x0,line_y),fill=['#ffc65bba','#fffcbeff','#6ee8cdcc'][i],width=2)
        if t>=18:
            shaft.putalpha(shaft.getchannel('A').point(lambda a:a*(21-t)//4))
        shadow(layer,shaft,max(0,min(8,(t-8)*3,(20-t)*2)))
        layer.alpha_composite(shaft)
        if 4<=t<=9:
            px,py=point(nock,angle,1,(101,-31))
            glint(ImageDraw.Draw(layer),round(px),round(py),10-abs(7-t)*2,'#ffffd6')
    if t>=22:
        # A fresh arrow forms along the pulled string, from nock to point.
        shift=round(sx-20)
        extent=min(128,18+(t-22)*17)
        if extent+shift>127 and t<29:extent=127-shift
        layer.alpha_composite(prop.crop((0,0,extent,128)),(48+shift,72))
        if t<29:
            glint(ImageDraw.Draw(layer),48+shift+extent,145-round((extent-20)*.3),6,'#faffbe')
    layer.alpha_composite(front,A)
    layer.alpha_composite(fx,A)


layer_string = layer(art.bow_string)


def sparks(dst,age,x,y):
    d=ImageDraw.Draw(dst)
    for i in range(11):
        a=math.pi*2*i/11+.15
        dx,dy=math.cos(a),math.sin(a)
        r=17+(age+1)*(6+i%4)
        px,py=round(x+dx*r),round(y+dy*r+.42*age**2)
        if age<3:
            w=4-age
            d.polygon([(x-dy*w,y+dx*w),(px,py),(x+dy*w,y-dx*w)],fill='#ffac24')
        if i%2 or age<5:
            glint(d,px,py,max(2,6-age//2),'#ff972d')
            glint(d,px,py,max(1,4-age//2),'#fff8b0')
    if age<4:
        glint(d,x,y,28-6*age,'#fffde2')
        glint(d,x,y,15-4*age,'#fff18f')

def make_scene(kind,back):
    sword=kind=='sword'
    size=(352 if sword else 480,248)
    b=(size[0]-176,72)
    with Image.open(board.out/'bg_letter.png') as paper:
        board.canvas=paper.crop((300,230,300+size[0],230+size[1]))
    board.d=ImageDraw.Draw(board.canvas)
    for x in range(4,size[0]-8,16):
        for y in (4,240):
            board.poly('#b77e65' if x%32==4 else '#799391',x,y+3,x+3,y,x+11,y,x+8,y+3)
    tiles={A:back,b:board.sprite('shield').transpose(FLIP)}
    for pos,im in tiles.items():
        board.paste(im,*pos)
    board.interlock(tiles)
    return board.canvas,b


def preview(scene,overlay,t,sword,b):
    damage=4 if sword else 2
    dst=scene.copy()
    age=t-14
    if 0<=age<3:
        flash=Image.new('RGBA',(128,128),'#ffe79a')
        flash.putalpha(MASK.point(lambda a:a*(134-46*age)//255))
        dst.alpha_composite(flash,b)
    dst.alpha_composite(overlay)
    # Keep UI and numbers independent of all transformations.
    stats = Image.new('RGBA',scene.size)
    draw_stats(stats,*A,damage,5 if sword else 3)
    draw_stats(stats,*b,1,9 if age<0 else 9-damage)
    dst.paste(scene,(0,0),stats.getchannel('A').point(lambda a: 255 if a else 0))
    dst.alpha_composite(stats)
    if age>=0:
        x,y=b[0]+69,round(46+34*math.exp(-age*.43)-age*.6)
        d=ImageDraw.Draw(dst)
        d.rounded_rectangle((x-26,y-15,x+26,y+17),radius=6,fill='#3e2027')
        d.rounded_rectangle((x-26,y-17,x+26,y+14),radius=6,fill='#ba3031',outline='#fff9db',width=2)
        d.rectangle((x-16,y-3,x-6,y),fill='#fff9db')
        dst.alpha_composite(NUMBERS[damage],(x+1,y-10))
    return dst.convert('RGB')


def run(kind):
    sword=kind=='sword'
    back,prop,front,fx,master=split(kind)
    scene,b=make_scene(kind,back)
    w,h=scene.size
    atlas=Image.new('RGBA',(w*8,h*4))
    frames=[]
    for t in range(32):
        overlay=Image.new('RGBA',scene.size)
        (sword_anim if sword else bow_anim)(overlay,t,prop,front,fx)
        if 14<=t<=21:
            sparks(overlay,t-14,b[0]+70,b[1]+65)
        x0,y0,x1,y1=overlay.getbbox()
        assert x0>0 and y0>0 and x1<w and y1<h, (kind,t,'clipped')
        if t in (0,31):
            rested=clipped(over(back,overlay.crop((48,72,176,200))))
            assert rested.tobytes()==master.tobytes(), (kind,t,'rest')
        atlas.paste(overlay,((t%8)*w,(t//8)*h))
        frames.append(preview(scene,overlay,t,sword,b))
    # Check icon and numeral pixels only, so the sword can pass behind them.
    for t,frame in enumerate(frames):
        reference=frames[0] if t<14 else frames[-1]
        mask=Image.new('RGBA',scene.size)
        draw_stats(mask,*A,4 if sword else 2,5 if sword else 3)
        draw_stats(mask,*b,1,9 if t<14 else (5 if sword else 7))
        delta=ImageChops.difference(frame,reference)
        assert not Image.composite(delta,Image.new('RGB',scene.size),mask.getchannel('A')).getbbox()
    assert frames[0].crop((b[0]+84,172,b[0]+118,190)).tobytes()!=frames[-1].crop((b[0]+84,172,b[0]+118,190)).tobytes()
    back.save(ASSETS/f'stamp_{kind}_release_base.png')
    atlas.save(ASSETS/f'stamp_{kind}_release.png')
    prop.save(ASSETS/f'stamp_{kind}_projectile.png')
    study=Image.new('RGB',(w*2,h*3))
    for i,t in enumerate((0,8,12,14,18,30)):
        study.paste(frames[t],(w*(i%2),h*(i//2)))
    study.save(OUT/f'{kind}_poses.png')
    enlarged=[f.resize((w*2,h*2),NEAR) for f in frames]
    path=OUT/f'{kind}_release.gif'
    enlarged[0].save(path,save_all=True,append_images=enlarged[1:],
                     duration=[780]+[1000//FPS]*30+[1040],loop=0,disposal=1)
    with Image.open(path) as gif:
        print(kind,gif.n_frames,gif.size,atlas.size)


if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    ASSETS.mkdir(parents=True,exist_ok=True)
    for kind in ('sword','bow'):
        run(kind)

