#!/usr/bin/env python3
"""Shared 256px pixel atlas, 4x4 cells of 64px. Deterministic."""
import random, os
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prop_atlas_256.png")
rng = random.Random(27)
img = Image.new("RGB", (256, 256))
d = ImageDraw.Draw(img)
# cell: (base, dark, light, style)
CELLS = [
    ("#8a5a33","#6e4423","#a87444","plank"),   #0 wood
    ("#5d3d22","#46301a","#75512e","plank"),   #1 dark wood
    ("#9a958c","#7c776e","#b3aea4","stone"),   #2 stone
    ("#6f6a61","#57534b","#858076","stone"),   #3 dark stone
    ("#e8dcc0","#cdbb96","#f6eeda","cloth"),   #4 cream canvas
    ("#b05c38","#8f4628","#c4744e","cloth"),   #5 rust canvas
    ("#1d2c52","#16223f","#2a3d6b","banner"),  #6 navy + small red cross
    ("#3a3d42","#2a2c30","#54575e","metal"),   #7 iron
    ("#f2a83b","#d9821e","#ffc46b","glass"),   #8 amber
    ("#5c7a3a","#47602c","#76984c","leaf"),     #9 moss/leaf
    ("#a66a4a","#87543a","#bf8663","clay"),    #10 clay
    ("#c9a961","#a98a48","#e0c07c","straw"),   #11 straw/sack
    ("#274b52","#1a363c","#3d6b73","water"),   #12 water
    ("#c98d4e","#a56f36","#e3ac6b","food"),    #13 bread/food
    ("#c9a227","#a3831c","#e8c84e","metal"),   #14 gold
    ("#a85a3c","#8a4630","#c4744e","shingle"), #15 roof shingle (house-anchor terracotta)
]
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
for idx,(base,dark,light,style) in enumerate(CELLS):
    cx, cy = (idx%4)*64, (idx//4)*64
    d.rectangle([cx,cy,cx+63,cy+63], fill=hx(base))
    # pixel speckle 4px blocks
    for _ in range(90):
        x = cx + rng.randrange(0,16)*4; y = cy + rng.randrange(0,16)*4
        d.rectangle([x,y,x+3,y+3], fill=hx(rng.choice([dark,light,base])))
    if style=="plank":
        for y in range(0,64,16):
            d.rectangle([cx,cy+y,cx+63,cy+y+2], fill=hx(dark))
        for x in (20,44):
            d.rectangle([cx+x,cy,cx+x+2,cy+63], fill=hx(dark))
    elif style in ("stone","shingle"):
        for y in range(0,64,16):
            d.rectangle([cx,cy+y,cx+63,cy+y+2], fill=hx(dark))
            off = 16 if (y//16)%2 else 0
            for x in range(off,64,32):
                d.rectangle([cx+x,cy+y,cx+x+2,cy+y+15], fill=hx(dark))
    elif style=="cloth":
        for x in range(0,64,8):
            d.rectangle([cx+x,cy,cx+x+2,cy+63], fill=hx(dark))
    elif style=="banner":
        # one small heraldic red cross, centred upper third
        red=(168,38,38)
        d.rectangle([cx+28,cy+10,cx+35,cy+34], fill=red)
        d.rectangle([cx+20,cy+18,cx+43,cy+25], fill=red)
        d.rectangle([cx,cy,cx+63,cy+3], fill=hx("#c9a227"))
        d.rectangle([cx,cy+60,cx+63,cy+63], fill=hx(dark))
    elif style=="glass":
        d.rectangle([cx+12,cy+8,cx+28,cy+40], fill=hx(light))
    elif style=="water":
        for _ in range(14):
            x=cx+rng.randrange(0,56); y=cy+rng.randrange(0,16)*4
            d.rectangle([x,y,x+7,y+2], fill=hx(light))
    elif style=="food":
        for _ in range(10):
            x=cx+rng.randrange(0,14)*4; y=cy+rng.randrange(0,14)*4
            d.rectangle([x,y,x+7,y+3], fill=hx(dark))
img.save(OUT)
print(OUT)
