"""Original pixel starfield for the 1280x720 viewport."""
import numpy as np
from PIL import Image,ImageDraw
from pathlib import Path
rng=np.random.default_rng(1733)
w,h=640,360
y,x=np.mgrid[:h,:w]
def noise(k):
    return np.asarray(Image.fromarray(rng.standard_normal((h//k+2,w//k+2)).astype('f')).resize((w,h),3))
n=sum(noise(k)*a for k,a in [(64,.56),(32,.35),(16,.27),(8,.19),(4,.14),(2,.09)])
side=np.clip(abs(x-320)/240,0,1)**1.8
v=y-335+.51*x+32*np.sin(x/95)+n*28
q=(.25+side)*(.34+.27*n+np.exp(-(v/60)**2)*(.67+.29*n)-.48*np.exp(-((v+6)/13)**2))
q+=rng.random((h,w))*.10
pal=np.array([list(bytes.fromhex(s)) for s in '040615 070a20 090e29 0c1333 111940 16204a 1e285c 29336c 343c7d 49468c 635198 875ca1 b375ae d391b3'.split()],dtype='uint8')
im=Image.fromarray(pal[np.clip((q*6).astype(int),0,len(pal)-1)])
d=ImageDraw.Draw(im)
for _ in range(4100):
    i,j=rng.integers([w,h])
    if rng.random()>.18+.42*side[j,i]+.46*q[j,i]: continue
    c=rng.random()**4
    d.point((i,j),['#313960','#485389','#697cb2','#abbfe0','#ffe1c2'][int(c*5)])
for i,j in [(53,89),(165,243),(540,123),(615,51),(450,284),(91,312),(267,53),(30,210),(573,317),(200,136),(498,48)]:
    size=2+int(side[j,i]*2)
    for a in range(size,0,-1):
        color=['#fff5d9','#a2d9ff','#708cd7','#4f5db0'][a-1]
        d.line((i,j-a,i,j+a),color)
        d.line((i-a+1,j,i+a-1,j),color)
im.resize((1280,720),0).save(Path(__file__).resolve().parents[2]/'assets/art/backgrounds/bg_stellar.png')
