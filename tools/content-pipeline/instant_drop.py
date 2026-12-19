"""Horizontal close-up for the two instant cards. Same example as instant_stamp_test.gd."""
from pathlib import Path
from PIL import Image, ImageDraw
import math
import battle_horizontal as board
from stamp_stats import draw_stats, NUMBERS
from sword_strike import glint

W,H=400,328
left,right=(72,56),(200,56)
tray=[(103,228),(215,228)]
folder=board.out.parents[1]/'instant'
cards=[Image.open(folder/f'stamp_{key}.png').convert('RGBA') for key in ['apple','fist']]
mark=Image.open(folder/'ui_postmark.png').convert('RGBA')
tints=['#1b7757','#b73629']
deltas=[3,-2]


def stage():
    with Image.open(board.out/'bg_letter.png') as paper:
        board.canvas=paper.crop((290,220,290+W,220+H))
    board.d=ImageDraw.Draw(board.canvas)
    for x in range(5,390,16):
        board.poly('#b77e65' if x%32==5 else '#799391',x,9,x+3,6,x+11,6,x+8,9)
    board.rect(0,209,W,119,'#164942')
    board.rect(0,205,W,4,'#5a281b')
    board.rect(0,206,W,2,'#ca9146')
    for x in range(4,W,8):
        board.rect(x,215,4,1,'#cbb071')
    for x,y in tray:
        board.box(x-2,y-2,86,86,'#0e3434')
        board.diamond(x+41,y+41,7,'#38625a')
    for x in (61,339):
        board.line('#cba665',x-22,268,x+22,268,w=1)
        board.diamond(x,268,5,'#cba665')
    units={left:board.sprite('sword').transpose(Image.Transpose.FLIP_LEFT_RIGHT),
           right:board.sprite('shield').transpose(Image.Transpose.FLIP_LEFT_RIGHT)}
    for pt,im in units.items():board.paste(im,*pt)
    board.interlock(units)
    return board.canvas


def frame(paper,i,t):
    im=paper.copy()
    target=[left,right][i]
    x,y=target
    cx,cy=x+64,y+64
    delta=deltas[i]
    color=tints[i]
    draw_stats(im,*left,4,5 if i or t>=0 else 2)
    draw_stats(im,*right,1,3 if i and t>=0 else 5)
    d=ImageDraw.Draw(im)
    if -7<=t<0:
        for u,v,dx,dy in [(x-3,y-3,1,1),(x+130,y-3,-1,1),(x-3,y+130,1,-1),(x+130,y+130,-1,-1)]:
            d.line([(u+15*dx,v),(u,v),(u,v+15*dy)],fill=color,width=3)
    for idx,(px,py) in enumerate(tray):
        if idx>i or (idx==i and t<=-10):
            im.alpha_composite(cards[idx].resize((82,82),0),(px,py))
    if -10<t<=9:
        s=min(1,(t+10)/10)
        u=s*s*(3-2*s)
        w=round(82+24*u) if t<0 else round(88-2*max(0,t-5))
        origin=tray[i]
        a=round((origin[0]+41)*(1-u)+cx*u+(-12 if i==0 else 12)*math.sin(math.pi*u))
        b=round((origin[1]+41)*(1-u)+(cy-13)*u-18*math.sin(math.pi*u))
        stamp=cards[i].copy()
        if t>=2:stamp.alpha_composite(mark)
        stamp=stamp.resize((w,w),0)
        alpha=0.86 if t<0 else max(0,min(1,(10-t)/5))
        stamp.putalpha(stamp.getchannel('A').point(lambda n:int(n*alpha)))
        shadow=Image.new('RGBA',(w,w),'#281a1c')
        shadow.putalpha(stamp.getchannel('A').point(lambda n:int(n*.38)))
        im.alpha_composite(shadow,(a-w//2+2,b-w//2+(6 if t<0 else 2)))
        im.alpha_composite(stamp,(a-w//2,b-w//2))
    if 0<=t<13:
        for j in range(8):
            ang=math.pi*j/4+.18
            r=41+min(t,6)*4
            px=round(cx+math.cos(ang)*r)
            py=round(cy+math.sin(ang)*r-(t*2 if i==0 else 0))
            if py>=y+95:continue
            n=max(2,6-t//2)
            if i==0:
                for a,c in [(n+1,color),(n,'#b8ff87')]:
                    d.rectangle((px-a,py-a//3,px+a,py+a//3),fill=c)
                    d.rectangle((px-a//3,py-a,px+a//3,py+a),fill=c)
            else:
                glint(d,px,py,n+2,color)
                glint(d,px,py,n,'#ffcc52')
    if t>=0:
        v=round(29+27*math.exp(-.33*t))
        d.rounded_rectangle((cx-25,v-14,cx+25,v+15),radius=5,fill='#372135')
        d.rounded_rectangle((cx-25,v-16,cx+25,v+13),radius=5,fill=color,outline='#fff9db',width=2)
        d.rectangle((cx-15,v-3,cx-5,v-1),fill='#fff9db')
        if delta>0:d.rectangle((cx-11,v-7,cx-9,v+3),fill='#fff9db')
        im.alpha_composite(NUMBERS[abs(delta)],(cx+1,v-10))
    return im.convert('RGB')


def main():
    bg=stage()
    frames=[frame(bg,i,t) for i in (0,1) for t in range(-10,17)]
    path=board.out/'instant_drop.gif'
    preview=Image.new('RGB',(800,656))
    for n,k in enumerate((12,26,39,53)):
        preview.paste(frames[k],(n%2*W,n//2*H))
    preview.save(board.out/'instant_drop_frames.png')
    big=[f.resize((W*2,H*2),0) for f in frames]
    big[0].save(path,save_all=True,append_images=big[1:],loop=0,disposal=1,
                duration=([620]+[50]*25+[740])*2)
    with Image.open(path) as gif:
        assert gif.n_frames>=46
        print(gif.n_frames,gif.size)


if __name__=='__main__':
    main()
