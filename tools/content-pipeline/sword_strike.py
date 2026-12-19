"""Render an isolated sword attack on a joined pair of stamps, 25 fps."""
from PIL import Image, ImageDraw
import math
import battle_horizontal as board
from stamp_stats import draw_stats, NUMBERS

SIZE = (352, 224)
A, B = (48, 48), (176, 48)
IMPACT = 5
DAMAGE = 4
DARK, RED, IVORY = '#3e2027', '#ba3031', '#fff9db'


def stage():
    board.background(False)
    # A close-up on the paper, with the same join as the battle preview.
    board.canvas = board.canvas.crop((371, 246, 371+SIZE[0], 246+SIZE[1]))
    board.d = ImageDraw.Draw(board.canvas)
    for x in range(4, 345, 16):
        for y in (4, 216):
            board.poly('#b77e65' if x%32==4 else '#799391', x,y+3,x+3,y,x+11,y,x+8,y+3)
    sword = board.sprite('sword').transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    shield = board.sprite('shield').transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    tiles = {A:sword, B:shield}
    for pos, art in tiles.items():
        board.paste(art, *pos)
    board.interlock(tiles)
    # Fade before the stat line and the shared seam.
    flash = Image.new('L',(128,128))
    for y in range(100):
        for x in range(128):
            flash.putpixel((x,y),min(255, max(0,min(x-5,122-x,y-5,99-y)*20)))
    return board.canvas, flash


def glint(d, x, y, r, color):
    k = max(1,r//4)
    d.polygon([(x-r,y),(x-k,y-k),(x,y-r),(x+k,y-k),
               (x+r,y),(x+k,y+k),(x,y+r),(x-k,y+k)],fill=color)


def arc(d, t):
    # A short tapered crescent starts at the blade tip and cuts across the shield.
    pts = [(146,81),(166,70),(189,65),(209,65),(227,71),
           (240,81),(246,94),(244,108),(233,124),(214,140),(192,151),(169,160)]
    head = min(len(pts), 2+3*(t-2))
    tail = max(0, 2*(t-4))
    for color, width in [('#91302e',16),('#ff8b34',13),('#ffe557',10),('#fffde4',6)]:
        for i in range(tail+1,head):
            w = max(1,round(width*math.sin(math.pi*(i-tail)/(head-tail))))
            d.line([pts[i-1],pts[i]], fill=color, width=w)
            x,y = pts[i]
            d.ellipse((x-w//2,y-w//2,x+w//2,y+w//2),fill=color)
    if t <= 5:
        glint(d,*pts[head-1],8,IVORY)


def burst(d, age):
    x,y = 242,108
    for i in range(12):
        theta = i*math.pi/6+0.19
        r = (51 if i%2==0 else 36)+age*6
        a,b = math.cos(theta), math.sin(theta)
        if age < 3:
            start = age*16
            w = 6-age*2
            d.polygon([(x+a*start-b*w,y+b*start+a*w),(x+a*r,y+b*r),
                       (x+a*start+b*w,y+b*start-a*w)],fill='#ffb535')
        dx,dy = round(x+a*r),round(y+b*r+age*age)
        s = 3 if age<4 else 1
        d.rectangle((dx-s,dy-s,dx+s,dy+s),fill='#ee6c24')
        if age<4:
            d.rectangle((dx-1,dy-1,dx+1,dy+1),fill=IVORY)
    if age<3:
        glint(d,x,y,39-age*12,IVORY)
        glint(d,x,y,19-age*7,'#fff8a4')


def effect(t):
    layer = Image.new('RGBA', SIZE)
    d = ImageDraw.Draw(layer)
    age = t-IMPACT
    if 0<=t<=3:
        x,y = [(81,140),(112,113),(147,80),(150,78)][t]
        glint(d,x,y,14,'#55d6ff')
        glint(d,x,y,10,IVORY)
    if 2<=t<=9:
        arc(d,t)
    if 0<=age<=5:
        burst(d,age)
    return layer


def export_fx():
    # 4 x 3 at 25 fps. Repeat hit frame for a two-frame accent.
    atlas = Image.new('RGBA',(4*SIZE[0],3*SIZE[1]))
    for index, t in enumerate([0,1,2,3,4,5,5,6,7,8,9,10]):
        atlas.paste(effect(t),((index%4)*SIZE[0],(index//4)*SIZE[1]))
    folder = board.root/'assets/art/sprites/battle'
    folder.mkdir(parents=True,exist_ok=True)
    atlas.save(folder/'stamp_sword_strike.png')


def draw_frame(t, background, mask):
    frame = background.copy()
    age = t-IMPACT
    if age in (0,1,2):
        hit = Image.new('RGBA',(128,128),'#fff8ca')
        hit.putalpha(mask.point(lambda v: v*[158,95,34][age]//255))
        frame.alpha_composite(hit, B)
    frame.alpha_composite(effect(t))
    for px,py in (A,B):
        for dx in (10,84):
            area=(px+dx,py+100,px+dx+34,py+118)
            frame.paste(background.crop(area),area)
    d = ImageDraw.Draw(frame)

    # UI stays fixed through the effect, including on the hit frame.
    draw_stats(frame,*A,4,5)
    draw_stats(frame,*B,1,9 if age<0 else 9-DAMAGE)
    if 0<=age<=15:
        # Rise quickly, then hang before leaving the screen.
        x,y = 242,round(37+40*math.exp(-age*.43)-age*.6)
        d.rounded_rectangle((x-26,y-15,x+26,y+17),radius=6,fill=DARK)
        d.rounded_rectangle((x-26,y-17,x+26,y+14),radius=6,fill=RED,outline=IVORY,width=2)
        d.rectangle((x-16,y-3,x-6,y),fill=IVORY)
        frame.alpha_composite(NUMBERS[DAMAGE],(x+1,y-10))
    return frame.resize((704,448), Image.Resampling.NEAREST).convert('RGB')


def render():
    export_fx()
    background,mask = stage()
    frames = [draw_frame(t,background,mask) for t in range(-1,22)]
    def field(frame,x):
        return frame.crop((x*2,296,(x+34)*2,332)).tobytes()
    for frame in frames:
        for x in (58,132,186):
            assert field(frame,x)==field(frames[0],x)
    assert field(frames[IMPACT],260)!=field(frames[IMPACT+1],260)
    assert all(field(f,260)==field(frames[-1],260) for f in frames[IMPACT+1:])
    path = board.out/'sword_strike.gif'
    frames[0].save(path,save_all=True,append_images=frames[1:],
                   duration=[940]+[40]*IMPACT+[80]+[40]*15+[1380],loop=0,disposal=1)
    with Image.open(path) as gif:
        assert gif.n_frames>=18
        sample=Image.new('RGB',(1056,448))
        for i,t in enumerate([0,3,5,6,11,gif.n_frames-1]):
            gif.seek(t)
            sample.paste(gif.convert('RGB').resize(SIZE,0),(352*(i%3),224*(i//3)))
        sample.save(board.out/'sword_frames.png')
        print('GIF:',gif.n_frames,'frames at',gif.size)


if __name__=='__main__':
    render()

