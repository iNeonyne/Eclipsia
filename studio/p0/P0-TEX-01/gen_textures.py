#!/usr/bin/env python3
"""P0-TEX-01 TEST CARDS ONLY - not final art.
Same world-space pattern authored natively at 32/64/128 px/m.
Tile covers 2m x 2m -> texture px = density*2 (64/128/256).
Stone course 0.25m, block 0.5m; wood plank 0.25m; paving slab 1m.
Palette: small hue-shifted ramps (stone cool, wood warm), no reserved colours.
"""
import random, os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "project", "textures")
os.makedirs(OUT, exist_ok=True)

STONE = [(58,62,72),(84,90,102),(112,118,128),(142,146,150),(172,170,158)]  # shadow->highlight
MORTAR = (44,46,54)
WOOD  = [(62,40,28),(96,62,38),(130,88,52),(164,116,70),(196,150,96)]
WOOD_D= (48,30,20)
PAVE  = [(70,72,76),(96,98,100),(122,122,118),(148,146,136)]
GROUT = (52,54,52)
MOSS  = (74,96,58)

def stone(density):
    s = density*2; img = Image.new("RGB",(s,s),MORTAR); dr = ImageDraw.Draw(img)
    rng = random.Random(7)
    course = density//4; block = density//2; mortar = max(1, density//32)
    rows = s//course
    for r in range(rows):
        off = (block//2) if r % 2 else 0
        for bx in range(-1, s//block+1):
            x0 = bx*block+off; y0 = r*course
            base = STONE[1+rng.randrange(3)]  # mid ramp steps
            dr.rectangle([x0+mortar, y0+mortar, x0+block-mortar-1, y0+course-mortar-1], fill=base)
            # 1-texel top highlight, 1-texel bottom shade (edge lines)
            dr.line([x0+mortar, y0+mortar, x0+block-mortar-1, y0+mortar], fill=STONE[4])
            dr.line([x0+mortar, y0+course-mortar-1, x0+block-mortar-1, y0+course-mortar-1], fill=STONE[0])
            # clustered speckle: 2-texel clusters, count scales with area in texels
            for _ in range(max(2, density//16)):
                cx = rng.randrange(x0+mortar+1, x0+block-mortar-2)
                cy = rng.randrange(y0+mortar+1, y0+course-mortar-2)
                c = STONE[rng.choice([0,3])]
                cx %= (s-2)
                dr.rectangle([cx, cy, cx+1, cy], fill=c)
            if rng.random() < 0.18:  # moss patch in a corner
                dr.rectangle([x0+mortar, y0+course-mortar-3, x0+mortar+3, y0+course-mortar-1], fill=MOSS)
    return img

def wood(density):
    s = density*2; img = Image.new("RGB",(s,s),WOOD_D); dr = ImageDraw.Draw(img)
    rng = random.Random(11)
    plank = density//4; gap = max(1, density//32)
    for p in range(s//plank):
        x0 = p*plank; base = WOOD[1+rng.randrange(3)]
        dr.rectangle([x0+gap,0,x0+plank-gap-1,s-1], fill=base)
        dr.line([x0+gap,0,x0+gap,s-1], fill=WOOD[4])          # edge highlight
        for _ in range(max(2, density//16)):                    # grain lines, 1 texel
            gx = rng.randrange(x0+gap+1, x0+plank-gap-1)
            gy = rng.randrange(0, s//2); gl = rng.randrange(s//6, s//2)
            dr.line([gx,gy,gx,min(s-1,gy+gl)], fill=WOOD[rng.choice([0,3])])
        if rng.random() < 0.7:                                   # knot
            kx = x0+plank//2; ky = rng.randrange(s//4, 3*s//4); kr = max(1,density//32)
            dr.ellipse([kx-kr,ky-kr,kx+kr,ky+kr], fill=WOOD[0])
            dr.point((kx,ky), fill=WOOD_D)
        # plank end joint
        jy = rng.randrange(s//4, 3*s//4)
        dr.line([x0+gap,jy,x0+plank-gap-1,jy], fill=WOOD_D)
    return img

def paving(density):
    s = density*2; img = Image.new("RGB",(s,s),GROUT); dr = ImageDraw.Draw(img)
    rng = random.Random(23)
    slab = density; grout = max(1, density//16)
    for sy in range(2):
        for sx in range(2):
            x0,y0 = sx*slab, sy*slab; base = PAVE[rng.randrange(3)]
            dr.rectangle([x0+grout,y0+grout,x0+slab-grout-1,y0+slab-grout-1], fill=base)
            dr.line([x0+grout,y0+grout,x0+slab-grout-1,y0+grout], fill=PAVE[3])
            for _ in range(max(4, density//8)):
                cx = rng.randrange(x0+grout+1, x0+slab-grout-2)
                cy = rng.randrange(y0+grout+1, y0+slab-grout-2)
                dr.rectangle([cx,cy,cx+1,cy], fill=PAVE[rng.choice([0,3])])
    return img

for d in (32,64,128):
    for name, fn in (("stone",stone),("wood",wood),("paving",paving)):
        im = fn(d); p = os.path.join(OUT, f"test_{name}_{d}pxm.png"); im.save(p)
        print(p, im.size, "colours", len(im.getcolors(100000)))
