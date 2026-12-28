"""Deterministic detailed iso diamond tiles (128x64) for West greybox candidate.
PIL packer/generator for candidate only; final art via LibreSprite pipeline."""
from PIL import Image, ImageDraw
import hashlib, math, random
W,H=128,64
# name, base, dark, light, accent, kind
MATS=[
 ("warm_cracked",(176,138,96),(128,94,62),(214,178,128),(96,70,48),"crack"),
 ("cracked",(150,132,112),(104,90,74),(190,172,146),(76,64,54),"crack"),
 ("dirt_a",(146,108,72),(106,76,50),(182,142,98),(88,62,40),"dirt"),
 ("dirt_b",(132,96,64),(94,66,44),(168,128,88),(76,52,36),"dirt"),
 ("dirt_c",(158,118,80),(116,84,56),(194,154,108),(96,68,44),"dirt"),
 ("grass",(92,138,70),(60,98,48),(130,176,96),(44,78,38),"grass"),
 ("grass_edge",(112,132,72),(76,96,50),(150,168,98),(140,108,70),"grassedge"),
 ("stone_path",(172,148,112),(126,104,76),(208,184,142),(96,78,56),"pave"),
 ("sanctuary",(206,182,132),(160,134,92),(238,218,172),(184,148,72),"pave"),
 ("boss_floor",(122,104,116),(82,68,84),(160,140,152),(70,40,96),"crack"),
 ("corruption",(86,44,128),(52,24,84),(128,72,176),(168,96,220),"corr"),
 ("cliff",(92,84,110),(58,52,76),(128,118,146),(44,40,60),"cliff"),
 ("plaza",(188,164,124),(142,120,86),(222,200,160),(150,118,76),"pave"),
 ("corruption_deep",(62,28,100),(36,14,64),(96,48,148),(140,72,200),"corr"),
 ("road_worn",(160,132,96),(116,92,64),(196,168,128),(100,78,52),"pave"),
 ("ash",(138,118,104),(98,82,72),(176,156,140),(84,66,78),"dirt"),
]
def inside(x,y):
    return abs(x-63.5)/64.0+abs(y-31.5)/32.0<=1.0
def edge(x,y):
    return abs(x-63.5)/64.0+abs(y-31.5)/32.0>0.94
def tile(spec,seed):
    name,base,dark,light,accent,kind=spec
    rng=random.Random(seed); im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    for y in range(H):
        for x in range(W):
            if not inside(x,y): continue
            h=int(hashlib.md5(f"{seed}:{x//3}:{y//3}".encode()).hexdigest()[:6],16)/0xffffff
            c=dark if h<0.18 else light if h>0.86 else base
            if edge(x,y): c=dark
            px[x,y]=c+(255,)
    d=ImageDraw.Draw(im)
    def pt():
        for _ in range(50):
            x,y=rng.randrange(8,120),rng.randrange(4,60)
            if inside(x,y): return x,y
        return 64,32
    if kind in("grass","grassedge"):
        for _ in range(260):
            x,y=pt(); d.line([(x,y),(x+rng.choice([-2,-1,0,1,2]),y-rng.randrange(3,7))],fill=(accent if rng.random()<.5 else light)+(255,))
        if kind=="grassedge":
            for _ in range(90):
                x,y=pt(); d.ellipse([x-2,y-1,x+2,y+1],fill=(140,108,70,255))
    elif kind=="pave":
        for i in range(-2,6): d.line([(i*28,0),(i*28+64,64)],fill=dark+(255,),width=2)
        for i in range(-2,6): d.line([(i*28+64,0),(i*28,64)],fill=dark+(255,),width=2)
        for _ in range(70):
            x,y=pt(); d.point((x,y),fill=light+(255,))
    elif kind in("crack","cliff"):
        for _ in range(9 if kind=="crack" else 14):
            x,y=pt(); pts=[(x,y)]
            for _ in range(rng.randrange(4,9)):
                x+=rng.randrange(-14,15); y+=rng.randrange(-5,6)
                if inside(x,y): pts.append((x,y))
            if len(pts)>1: d.line(pts,fill=accent+(255,),width=2 if kind=="cliff" else 1)
        for _ in range(120):
            x,y=pt(); d.point((x,y),fill=(light if rng.random()<.5 else dark)+(255,))
    elif kind=="corr":
        for _ in range(26):
            x,y=pt(); r=rng.randrange(3,11); d.ellipse([x-r,y-r//2,x+r,y+r//2],fill=accent+(160,))
        for _ in range(8):
            x,y=pt(); d.line([(x,y),(x+rng.randrange(-8,9),y-rng.randrange(4,12))],fill=(200,140,255,255),width=2)
    else: # dirt/ash
        for _ in range(180):
            x,y=pt(); d.ellipse([x-2,y-1,x+2,y+1],fill=(dark if rng.random()<.6 else light)+(255,))
        for _ in range(36):
            x,y=pt(); d.line([(x,y),(x+1,y-3)],fill=(96,128,66,255))
    # re-clip to diamond
    for y in range(H):
        for x in range(W):
            if not inside(x,y): px[x,y]=(0,0,0,0)
    return im
atlas=Image.new('RGBA',(512,256),(0,0,0,0))
for i,s in enumerate(MATS):
    atlas.paste(tile(s,90210+i*137),((i%4)*128,(i//4)*64))
atlas.save('/home/hatch/workspace/Eclipsia-Godot/assets/world/west_tileset.png')
print('wrote atlas',atlas.size,[m[0] for m in MATS])
