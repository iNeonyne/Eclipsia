#!/usr/bin/env python3
"""Eclipsia ground fix2: slope/stairs/terrace candidate art. Pure 2D, 256 PPU.
Face pieces 512x384 (2u wide footprint edge, 0.5u=128px vertical drop),
pivot bottom-centre (256,384). Diamond pieces 512x256. Hard alpha."""
import random, json, hashlib
from PIL import Image, ImageDraw
import os
OUT=os.path.join(os.path.dirname(__file__),'pieces'); os.makedirs(OUT,exist_ok=True)
W,H=512,384
ROCK=[(86,88,82),(70,72,69),(103,105,95),(120,122,110),(54,56,53),(47,45,40),(138,140,126),(66,64,58)]
GRASS=[(76,109,58),(64,94,50),(88,124,67),(53,79,43),(103,138,76),(42,64,36),(118,152,86)]
DIRT=[(122,92,62),(104,76,50),(140,108,74),(88,64,42),(156,124,88),(70,52,36)]
STONE=[(150,146,136),(132,128,118),(168,164,152),(112,108,100),(186,182,168),(94,90,84)]
MOSS=[(70,96,52),(56,80,42),(86,112,62)]
SHADOW=(24,23,20)

def canvas(): return Image.new('RGBA',(W,H),(0,0,0,0))
def cluster(d,x,y,s,col,rng):
    for _ in range(rng.randint(3,7)):
        dx,dy=rng.randint(-s,s),rng.randint(-s//2,s//2)
        d.rectangle([x+dx,y+dy,x+dx+rng.randint(2,5),y+dy+rng.randint(2,4)],fill=col+(255,))
def face_poly(side): # side sw: W->S edge; se: S->E edge, extruded 128 down
    return [(0,128),(256,256),(256,384),(0,256)] if side=='sw' else [(256,256),(512,128),(512,256),(256,384)]
def in_poly(x,y,poly):
    # convex quad test via barycentric sign
    def s(a,b,p): return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    signs=[s(poly[i],poly[(i+1)%4],(x,y)) for i in range(4)]
    return all(v>=0 for v in signs) or all(v<=0 for v in signs)
def fill_face(img,side,palette,seed,strata=True,moss=0.0,dirt_streak=0.0):
    rng=random.Random(seed); d=ImageDraw.Draw(img); poly=face_poly(side)
    d.polygon(poly,fill=palette[1]+(255,))
    # strata bands following top edge slope
    for band in range(5):
        off=band*26+rng.randint(-4,4); col=palette[band%len(palette)]
        pts=[(x,y+off) for x,y in poly[:2]]+[(x,y+off+22) for x,y in poly[1::-1]]
        # clip manually by drawing then masking later
        layer=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer)
        top=[poly[0],poly[1]]; ld.polygon([(top[0][0],top[0][1]+off),(top[1][0],top[1][1]+off),
            (top[1][0],top[1][1]+off+24),(top[0][0],top[0][1]+off+24)],fill=col+(255,))
        mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).polygon(poly,fill=255)
        img.paste(Image.composite(layer,Image.new('RGBA',(W,H),(0,0,0,0)),mask),(0,0),Image.composite(layer,Image.new('RGBA',(W,H),(0,0,0,0)),mask))
    d=ImageDraw.Draw(img)
    for _ in range(900):
        x,y=rng.randint(0,511),rng.randint(0,383)
        if in_poly(x,y,poly):
            r=rng.random()
            col=rng.choice(MOSS) if r<moss else (rng.choice(DIRT) if r<moss+dirt_streak else rng.choice(palette))
            cluster(d,x,y,rng.randint(3,9),col,rng)
    # cracks
    for _ in range(7):
        x=rng.randint(30,480); y=140 if side=='sw' else 140
        pts=[]
        for i in range(6):
            px,py=x+rng.randint(-8,8),y+i*22
            if in_poly(px,py,poly): pts.append((px,py))
        if len(pts)>2: d.line(pts,fill=palette[-1]+(255,),width=3)
    # top lip highlight + base contact shadow (neutral, attached)
    d.line([poly[0],poly[1]],fill=palette[3]+(255,),width=5)
    base=[poly[3],poly[2]]
    for i in range(18):
        a=255-i*12
        d.line([(base[0][0],base[0][1]-i),(base[1][0],base[1][1]-i)],fill=SHADOW+(max(a,60),),width=1)
    return img
def harden(img):
    a=img.split()[3].point(lambda v:255 if v>=128 else 0); img.putalpha(a); return img
def save(img,name):
    harden(img).save(os.path.join(OUT,name+'.png')); print(name)

for side in ('sw','se'):
    for v in 'abc':
        save(fill_face(canvas(),side,ROCK,hash((side,v))&9999,moss=0.10 if v=='b' else 0.04,dirt_streak=0.08),f'cliff_face_{side}_{v}')
    save(fill_face(canvas(),side,GRASS,hash((side,'g'))&9999,moss=0.15,dirt_streak=0.22),f'slope_grass_{side}')
    # retaining wall: stone blocks
    img=fill_face(canvas(),side,STONE,hash((side,'r'))&9999,moss=0.08); d=ImageDraw.Draw(img); poly=face_poly(side); rng=random.Random(7)
    for row in range(4):
        off=18+row*30
        d.line([(poly[0][0],poly[0][1]+off),(poly[1][0],poly[1][1]+off)],fill=STONE[-1]+(255,),width=4)
        for k in range(5):
            t=(k+(0.5 if row%2 else 0))/5
            x=poly[0][0]+(poly[1][0]-poly[0][0])*t; y=poly[0][1]+(poly[1][1]-poly[0][1])*t+off
            d.line([(x,y),(x,y+30)],fill=STONE[-1]+(255,),width=4)
    mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).polygon(poly,fill=255)
    img.putalpha(mask); d=ImageDraw.Draw(img)
    d.line([poly[0],poly[1]],fill=STONE[4]+(255,),width=10)  # coping
    save(img,f'terrace_retaining_{side}')
    # talus skirt: scree fading down-face
    img=canvas(); d=ImageDraw.Draw(img); poly=face_poly(side); rng=random.Random(11)
    for _ in range(260):
        t=rng.random(); x=poly[0][0]+(poly[1][0]-poly[0][0])*t; top=poly[0][1]+(poly[1][1]-poly[0][1])*t
        y=top+70+rng.random()**1.6*58
        cluster(d,int(x),int(y),rng.randint(4,12),rng.choice(ROCK+DIRT),rng)
    save(img,f'talus_skirt_{side}')
    # contact shadow strip (neutral)
    img=canvas(); d=ImageDraw.Draw(img); poly=face_poly(side); rng=random.Random(3)
    for i in range(26):
        d.line([(poly[3][0],poly[3][1]-i),(poly[2][0],poly[2][1]-i)],fill=SHADOW+(255,),width=1)
    for _ in range(160):  # dithered fade edge
        t=rng.random(); x=poly[3][0]+(poly[2][0]-poly[3][0])*t; y=poly[3][1]+(poly[2][1]-poly[3][1])*t-26-rng.randint(0,14)
        d.rectangle([x,y,x+4,y+3],fill=SHADOW+(255,))
    save(img,f'contact_shadow_base_{side}')
    # coping trim only
    img=canvas(); d=ImageDraw.Draw(img); poly=face_poly(side); rng=random.Random(5)
    d.line([poly[0],poly[1]],fill=STONE[2]+(255,),width=14)
    d.line([(poly[0][0],poly[0][1]+8),(poly[1][0],poly[1][1]+8)],fill=STONE[-1]+(255,),width=4)
    for _ in range(120):
        t=rng.random(); x=poly[0][0]+(poly[1][0]-poly[0][0])*t; y=poly[0][1]+(poly[1][1]-poly[0][1])*t+rng.randint(-6,6)
        cluster(d,int(x),int(y),4,rng.choice(STONE+MOSS),rng)
    save(img,f'coping_trim_{side}')

# corner (both faces, S corner pillar)
img=canvas()
for side in ('sw','se'): fill_face(img,side,ROCK,42,moss=0.06,dirt_streak=0.06)
d=ImageDraw.Draw(img); d.line([(256,256),(256,384)],fill=ROCK[3]+(255,),width=6)
save(img,'cliff_corner_s')
img=canvas()
for side in ('sw','se'): fill_face(img,side,STONE,43,moss=0.08)
d=ImageDraw.Draw(img); d.line([(0,128),(256,256),(512,128)],fill=STONE[4]+(255,),width=10)
save(img,'terrace_corner_s')

# stairs: 4-step flight ascending away (NE for se-run, NW for sw-run mirrored)
def stairs(mirror=False):
    img=canvas(); d=ImageDraw.Draw(img); rng=random.Random(9)
    # cheek walls
    for cx in (86,386):
        d.polygon([(cx,384),(cx,312),(cx+40,292),(cx+40,384)],fill=ROCK[1]+(255,))
        for _ in range(120): cluster(d,rng.randint(cx+2,cx+38),rng.randint(300,380),4,rng.choice(ROCK+MOSS),rng)
    for i in range(4):  # bottom to top
        y0=384-i*32; inset=i*34
        # riser
        d.rectangle([110+inset//3,y0-32,402-inset//3,y0],fill=STONE[1]+(255,))
        for _ in range(90):
            cluster(d,rng.randint(115+inset//3,397-inset//3),rng.randint(y0-30,y0-3),5,rng.choice(STONE),rng)
        # tread (iso parallelogram)
        d.polygon([(110+inset//3,y0-32),(146+inset//3,y0-50),(438-inset//3,y0-50),(402-inset//3,y0-32)],fill=STONE[2]+(255,))
        for _ in range(110):  # worn centre lighter, edges moss/dirt
            x=rng.randint(130+inset//3,420-inset//3); y=y0-32-rng.randint(0,18)
            col=rng.choice(STONE[2:5]) if 190<x<330 else rng.choice(MOSS+DIRT+STONE)
            cluster(d,x,y,4,col,rng)
        d.line([(110+inset//3,y0-32),(402-inset//3,y0-32)],fill=STONE[4]+(255,),width=4)  # nosing
    if mirror: img=img.transpose(Image.FLIP_LEFT_RIGHT)
    return img
save(stairs(False),'stair_flight_se'); save(stairs(True),'stair_flight_sw')

# diamond pieces 512x256: landing, apron, foundation
def diamond(palette,seed,wear=0.3):
    img=Image.new('RGBA',(512,256),(0,0,0,0)); d=ImageDraw.Draw(img); rng=random.Random(seed)
    d.polygon([(0,128),(256,0),(512,128),(256,256)],fill=palette[1]+(255,))
    for _ in range(1000):
        x,y=rng.randint(0,511),rng.randint(0,255)
        if abs(x-256)/256+abs(y-128)/128<=1:
            centre=abs(x-256)<110 and abs(y-128)<55
            col=rng.choice(palette[2:5]) if centre and rng.random()<wear else rng.choice(palette+MOSS)
            cluster(d,x,y,rng.randint(3,8),col,rng)
    return img
for name,pal,seed in [('stair_landing_top',STONE,21),('stair_apron_bottom',DIRT,22),('foundation_apron',STONE,23),('threshold_worn',STONE,24)]:
    img=diamond(pal,seed); harden(img).save(os.path.join(OUT,name+'.png')); print(name)
print('done')
