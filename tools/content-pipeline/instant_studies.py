"""Draw the two instant stamp studies with the basic series' pixel primitives."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import random, math, ast

# Load drawing helpers without running the original batch exporter.
base = Path(__file__).with_name('base_stamps.py')
tree = ast.parse(base.read_text(encoding='utf8'))
tree.body = [n for n in tree.body if 15 <= n.lineno < 91 and isinstance(n,(ast.Assign,ast.FunctionDef))]
tilted=pieces=False
exec(compile(tree, str(base), 'exec'))
out=base.parents[2]/'design/assets/instant'
out.mkdir(parents=True,exist_ok=True)
mask=Image.open(base.parents[2]/'assets/art/aseprite/stamp-templates/stamps128-v3/1x1_128x128_mask.png')
def apple():
    dark='#651435'
    poly(dark,12,30,16,24,23,21,32,23,41,21,48,24,52,31,51,41,46,51,40,55,32,53,25,55,19,52,14,44)
    poly('#af163c',13,31,17,25,23,22,33,24,41,22,47,25,51,31,50,41,45,50,40,54,32,52,25,54,20,51,15,44)
    poly('#f12b42',14,31,19,25,23,23,32,26,42,23,48,27,50,34,47,44,40,49,28,50,20,46,16,40)
    poly('#ff6659',14,32,18,26,23,23,30,26,23,27,17,36,16,39)
    poly('#ff7764',24,48,36,44,46,36,49,32,48,41,44,48,39,52,33,51)
    poly('#ffb588',31,49,40,46,47,39,45,46,40,51)
    line(W,36,50,40,50,44,46)
    line('#ff9480',35,26,41,24,45,25)
    line(dark,27,26,32,28,38,26,n=2)
    poly('#532136',30,26,32,17,37,11,41,12,36,18,33,27)
    line('#ffc16b',32,24,34,17,38,13)
    poly('#10402f',32,21,24,21,19,18,15,10,24,10,30,14)
    poly('#50ab39',30,19,24,20,19,16,17,11,24,11,29,14)
    poly('#c4ed65',18,11,24,11,28,14,29,17)
    line('#236637',20,14,31,21)
    poly(W,18,31,22,27,25,27,20,34,18,34)
    rect(W,17,36,18,37)
    glint(24,29)
    line('#ffbd9b',41,25,44,26)
    for x,y in [(24,40),(27,42),(21,39),(43,31),(40,33)]:
        rect('#ff9477',x,y,x,y)
def fist():
    # Foreshortened knuckles and curled thumb above a wrapped wrist.
    shade='#852e2b'; mid='#dc5930'; lit='#ff9841'; hi='#ffda77'
    for x,y,u,v in [(9,22,16,27),(9,41,16,38),(13,15,18,18),(44,14,42,17),(56,17,51,22),(58,36,53,35)]:
        poly(Y,x,y,u,v,u+2,v+2)
    poly(shade,15,31,44,25,50,35,45,44,48,52,28,57,24,48,16,42)
    poly(mid,16,32,45,27,48,35,43,43,44,49,29,53,24,45,17,41)
    poly(lit,17,34,34,35,39,44,28,49,19,42)
    for x,y,b in [(42,21,33),(33,16,34),(24,14,33),(15,18,32)]:
        poly(shade,x,y+2,x+3,y,x+8,y,x+10,y+3,x+10,b-2,x+7,b+2,x+2,b+1,x,b-2)
        poly(mid,x+1,y+3,x+3,y+1,x+7,y+1,x+9,y+4,x+9,b-2,x+6,b,x+2,b-1)
        poly(lit,x+1,y+3,x+3,y+1,x+7,y+1,x+8,y+5,x+6,b-5,x+2,b-4)
        rect(hi,x+2,y+3,x+6,y+5)
        line(W,x+3,y+2,x+5,y+2)
        line(shade,x+5,b-3,x+8,b-4)
    poly(shade,13,29,18,26,30,30,33,34,30,39,24,39,28,44,20,42,14,37)
    poly(lit,14,30,18,28,30,31,31,34,28,37,21,36,24,42,17,38)
    poly(hi,15,30,18,28,28,31,26,34,21,32,16,35)
    line(W,17,30,20,30)
    line(shade,24,31,23,34)
    # Woven cotton wraps, with warm shadows where the strips overlap.
    cotton,fold,shadow='#fff7df','#eacba9','#b98065'
    poly(shadow,24,46,44,41,47,51,28,57)
    poly(fold,25,46,44,42,46,51,28,56)
    poly(cotton,25,46,40,43,32,48,26,49)
    poly(cotton,28,53,44,48,45,51,29,56)
    poly(shadow,26,48,37,51,46,48,46,51,38,54,27,51)
    poly(cotton,25,47,44,49,45,51,38,53,26,50)
    poly(fold,39,49,45,49,45,51,41,52)
    poly(shadow,26,50,42,42,44,45,28,55)
    poly(cotton,26,49,43,42,44,45,28,54)
    poly(fold,40,44,43,42,44,45,41,47)
    line('#ffffff',28,49,37,45)
    line('#ba856a',26,49,42,42)
    line('#ba856a',28,54,44,46)
    line('#ba856a',39,49,46,50)
    line('#ba856a',32,53,37,54)
ink=Image.new('RGBA',(128,128))
rng=random.Random(11)
for x in range(128):
    for y in range(128):
        u=(x-88)*.96-(y-84)*.28
        v=(x-88)*.28+(y-84)*.96
        r=math.hypot(u,v)
        if (32<r<35 or 27<r<28.6 or
            (u<-33 and abs(v)<17 and abs((v-3*math.sin(u/7)+4)%8-4)<1.35) or
            (abs(u)<26 and 11<abs(v)<13.5) or
            (abs(u)<15 and abs(v)<9 and (abs(u)>12 or abs(v)>6 or abs(abs(u)*.65+v-2)<1.55)) or
            (abs(u)+abs(abs(v)-20)<4)):
            if rng.random()>.07:ink.putpixel((x,y),(18,27,60,rng.randrange(180,255)))
ink.save(out/'ui_postmark.png')
sheet=Image.new('RGBA',(288,288),'#252335')
for i,(name,draw) in enumerate([('apple',apple),('fist',fist)]):
    rng=random.Random(45+i)
    sky=landscape([1,0][i])
    art=canvas()
    draw()
    if not i:
        shifted=canvas()
        shifted.alpha_composite(art,(0,3))
        art=shifted
    edge=Image.new('RGBA',art.size,K)
    edge.putalpha(art.getchannel('A').filter(ImageFilter.MaxFilter(3)))
    edge.alpha_composite(art)
    fx=canvas()
    for x,y in ([(10,25),(49,18),(53,46),(16,54)] if not i else [(9,30),(53,42),(36,10)]):glint(x,y)
    for _ in range(18):
        x,y=rng.randrange(5,59),rng.randrange(14,51)
        if not edge.getpixel((x,y))[3]:d.point((x,y),Y)
    stem='stamp_'+name
    pic=Image.new('RGBA',mask.size)
    for key,l in [('sky',sky),('subject',edge),('fx',fx),('id',corner('ID','I-0'+str(4+i))),('cost',corner('Cost',str(10+10*i)))]:
        layer=l.resize(mask.size,0)
        layer.save(out/(stem+'_'+key+'.png'))
        pic.alpha_composite(layer)
        pic.putalpha(mask)
        if key=='fx':pic.save(out/(stem+'_art.png'))
    pic.save(out/(stem+'.png'))
    sheet.alpha_composite(pic,(10,10+i*140))
    used=Image.alpha_composite(pic,Image.new('RGBA',pic.size,(201,193,175,87)))
    used.alpha_composite(ink)
    used.putalpha(mask)
    used.save(out/(stem+'_used.png'))
    sheet.alpha_composite(used,(150,10+i*140))
sheet.resize((864,864),0).save(out/'preview.png')

