from PIL import Image, ImageDraw
import random, math, os
S=256; PX=4
def noise_grid(rng,n):
    return [[rng.random() for _ in range(n)] for _ in range(n)]
def sample(g,x,y):
    n=len(g); fx=x/S*n; fy=y/S*n
    x0=int(fx)%n; y0=int(fy)%n; x1=(x0+1)%n; y1=(y0+1)%n
    tx=fx-int(fx); ty=fy-int(fy)
    return (g[y0][x0]*(1-tx)+g[y0][x1]*tx)*(1-ty)+(g[y1][x0]*(1-tx)+g[y1][x1]*tx)*ty
def make(path, base, dark, light, seed, style='stone', accent=None):
    rng=random.Random(seed)
    g1=noise_grid(rng,8); g2=noise_grid(rng,32); g3=noise_grid(rng,64)
    im=Image.new('RGB',(S,S),base); d=ImageDraw.Draw(im)
    for y in range(0,S,PX):
        for x in range(0,S,PX):
            v=0.55*sample(g1,x,y)+0.3*sample(g2,x,y)+0.15*sample(g3,x,y)
            # quantize for pixel look
            v=round(v*7)/7
            if v<0.5:
                t=v*2; c=tuple(int(dark[i]+(base[i]-dark[i])*t) for i in range(3))
            else:
                t=(v-0.5)*2; c=tuple(int(base[i]+(light[i]-base[i])*t) for i in range(3))
            if style=='hair' and (x//PX)%3==0: c=tuple(int(c[i]*0.82) for i in range(3))
            if style=='cloth' and ((x//PX)+(y//PX))%2==0: c=tuple(int(c[i]*0.9) for i in range(3))
            if style=='crystal' and ((x+y)//16)%3==0: c=tuple(min(255,int(c[i]*1.08)) for i in range(3))
            d.rectangle([x,y,x+PX-1,y+PX-1],fill=c)
    # speckle
    for _ in range(320):
        x=rng.randrange(0,S,PX); y=rng.randrange(0,S,PX)
        c=light if rng.random()<0.5 else dark
        d.rectangle([x,y,x+PX-1,y+PX-1],fill=c)
    if style in ('stone','block','moss'):
        # cracks
        for _ in range(7):
            x=rng.randrange(S); y=rng.randrange(S)
            for i in range(rng.randrange(8,30)):
                d.rectangle([x,y,x+2,y+2],fill=dark)
                x=(x+rng.choice([-4,0,4,4]))%S; y=(y+rng.choice([0,4,4]))%S
    if style=='block':
        # mortar courses tileable: rows 64, vertical offset
        for y in range(0,S,64):
            d.rectangle([0,y,S,y+5],fill=dark); d.rectangle([0,y+6,S,y+8],fill=light)
            off=64 if (y//64)%2 else 0
            for x in range(off,S,128):
                d.rectangle([x,y,x+5,y+64],fill=dark)
    if accent:
        for _ in range(14):
            x=rng.randrange(S); y=rng.randrange(S); r=rng.randrange(4,18)
            for dx in range(-r,r,PX):
                for dy in range(-r//2,r//2,PX):
                    if dx*dx/(r*r)+dy*dy/((r/2)**2)<1 and rng.random()<0.7:
                        d.rectangle([(x+dx)%S,(y+dy)%S,(x+dx)%S+PX-1,(y+dy)%S+PX-1],fill=accent)
    im.save(path); print(path)
# stairs palette from reference/make_stairs (sRGB approx)
D='~/workspace/your_files/stone-stairs-3d/textures/'
import os; D=os.path.expanduser(D)
make(D+'warm_stone.png',(184,145,105),(120,92,64),(222,190,143),1,'stone',accent=(92,125,58))
make(D+'riser_stone.png',(138,110,87),(84,66,52),(176,148,118),2,'block')
make(D+'teal_block.png',(38,82,96),(18,48,62),(64,118,128),3,'block',accent=(70,110,60))
make(D+'grey_block.png',(116,128,122),(72,86,82),(150,162,150),4,'block',accent=(92,125,58))
make(D+'moss.png',(78,122,52),(42,82,34),(122,158,72),5,'moss')
make(D+'dark_stone.png',(82,72,60),(48,42,36),(116,104,88),6,'stone')
E=os.path.expanduser('~/workspace/your_files/elyra-3d-model-v2/textures/')
make(E+'white_hair.png',(238,238,246),(176,182,205),(255,255,255),11,'hair')
make(E+'hair_shadow.png',(188,196,222),(132,142,178),(226,232,248),12,'hair')
make(E+'skin.png',(250,208,182),(222,164,132),(255,232,212),13,'cloth')
make(E+'cloak.png',(34,32,42),(14,13,20),(66,60,82),14,'cloth')
make(E+'armour_black.png',(42,42,52),(18,18,26),(84,86,104),15,'stone')
make(E+'mech_dark.png',(52,54,64),(24,25,32),(98,102,118),16,'stone')
make(E+'purple.png',(104,62,168),(58,30,104),(150,104,210),17,'cloth')
make(E+'gold.png',(216,164,62),(150,102,28),(250,214,120),18,'stone')
make(E+'crystal.png',(226,242,255),(168,202,236),(255,255,255),19,'crystal')
make(E+'red_eye.png',(204,32,42),(128,12,22),(255,92,92),20,'crystal')
