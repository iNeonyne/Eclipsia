#!/usr/bin/env python3
"""Ch3/Ch9 atlas (512x256, 8x4 cells, 64px/m pixel) + 3 Ch9 ground sets (256).
Colour law: navy+small red cross church/West only; purple=corruption;
white crystal cell used ONLY for cleansed sanctuary pool."""
import random, os
from PIL import Image, ImageDraw
OUT = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(39)
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
CELLS = [
 ("stone_light","#cfc6ae","#a89e86","#e6ddc6","block"),("stone_mid","#9a958c","#7c776e","#b3aea4","block"),
 ("stone_dark","#6f6a61","#57534b","#858076","block"),("marble_pale","#e9e4d8","#c9c2b2","#f7f3e8","marble"),
 ("slate_roof","#46536b","#333f55","#5d6d8a","shingle"),("terracotta","#a85a3c","#86452c","#c4744e","shingle"),
 ("wood","#8a5a33","#6e4423","#a87444","plank"),("dwood","#5d3d22","#46301a","#75512e","plank"),
 ("plaster_cream","#e8dcc0","#cdbb96","#f6eeda","speck"),("plaster_warm","#dfc9a8","#c2a87f","#f2e2c4","speck"),
 ("navy_cloth","#1d2c52","#16223f","#2a3d6b","cloth"),("red_cloth","#9c2f2f","#7a2222","#bc4747","cloth"),
 ("gold","#c9a227","#9a7a18","#eccd55","metal"),("iron","#3a3d42","#2a2c30","#54575e","metal"),
 ("bronze","#8c6a34","#6b4f24","#b08c4a","metal"),("amber_glass","#f2a83b","#d9821e","#ffc46b","glass"),
 ("navy_glass","#2a3d6b","#1d2c52","#46609c","glass"),("moss","#5c7a3a","#47602c","#76984c","leaf"),
 ("leaf","#4e7d35","#3a6127","#6a9c4a","leaf"),("leaf_dark","#33512a","#243d1e","#476b3a","leaf"),
 ("herb","#7fa653","#5f843c","#a3c476","leaf"),("straw","#c9a961","#a98a48","#e0c07c","speck"),
 ("canvas","#d8c9a3","#b8a67e","#ece0c0","cloth"),("canvas_grey","#a8a294","#888274","#c2bcac","cloth"),
 ("dirt","#6e5638","#554027","#88704c","speck"),("gravel","#a39a8a","#857c6c","#beb4a2","speck"),
 ("scorched","#2e2a28","#1c1917","#4a423c","speck"),("corruption","#3d2158","#28143e","#7a3fae","corr"),
 ("water_teal","#274b52","#1a363c","#3d6b73","water"),("water_clear","#7fb3b8","#5d9299","#a8d4d8","water"),
 ("parchment","#ece0c0","#d4c49c","#f8f0d8","speck"),("crystal_white","#eef2f4","#c4d2da","#ffffff","glass"),
]
img = Image.new("RGB",(512,256)); d = ImageDraw.Draw(img)
for idx,(name,base,dark,light,style) in enumerate(CELLS):
    cx,cy = (idx%8)*64,(idx//8)*64
    d.rectangle([cx,cy,cx+63,cy+63],fill=hx(base))
    for _ in range(70):
        x=cx+rng.randrange(16)*4; y=cy+rng.randrange(16)*4
        d.rectangle([x,y,x+3,y+3],fill=hx(rng.choice([dark,light,base])))
    if style=="marble":
        for _ in range(7):
            x,y=cx+rng.randrange(64),cy
            while y<cy+64:
                d.rectangle([x,y,x+1,y+3],fill=hx(dark)); x=max(cx,min(cx+62,x+rng.choice([-2,0,2]))); y+=4
    elif style in ("block","shingle"):
        for y in range(0,64,16):
            d.rectangle([cx,cy+y,cx+63,cy+y+2],fill=hx(dark))
            off=16 if (y//16)%2 else 0
            for x in range(off,64,32): d.rectangle([cx+x,cy+y,cx+x+2,cy+y+15],fill=hx(dark))
    elif style=="plank":
        for y in range(0,64,16): d.rectangle([cx,cy+y,cx+63,cy+y+2],fill=hx(dark))
        for x in (20,44): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
    elif style=="cloth":
        for x in range(0,64,8): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
    elif style=="leaf":
        for _ in range(60):
            x=cx+rng.randrange(60); y=cy+rng.randrange(60)
            d.rectangle([x,y,x+3,y+2],fill=hx(rng.choice([dark,light])))
    elif style=="water":
        for _ in range(16):
            x=cx+rng.randrange(52); y=cy+rng.randrange(16)*4
            d.rectangle([x,y,x+9,y+2],fill=hx(light))
    elif style=="corr":
        for _ in range(12):
            x,y=cx+rng.randrange(64),cy+rng.randrange(64)
            for _ in range(8):
                d.rectangle([x,y,x+2,y+2],fill=hx(light)); x+=rng.choice([-4,0,4]); y+=rng.choice([-4,4])
    elif style=="glass":
        d.rectangle([cx+12,cy+8,cx+28,cy+42],fill=hx(light))
        d.rectangle([cx+36,cy+20,cx+46,cy+52],fill=hx(light))
img.save(os.path.join(OUT,"textures","ch3_ch9_atlas_512.png"))

def ground(name, fn):
    im=Image.new("RGB",(256,256)); dd=ImageDraw.Draw(im); fn(dd)
    im.save(os.path.join(OUT,"textures",name)); print(name)
def speck(dd,cols,n=900,s=4):
    for _ in range(n):
        x=rng.randrange(64)*4; y=rng.randrange(64)*4
        dd.rectangle([x,y,x+s-1,y+s-1],fill=hx(rng.choice(cols)))
def g_plaza(dd):  # church plaza: pale slabs, navy diamond + gold dot inlay
    dd.rectangle([0,0,255,255],fill=hx("#ddd4bf"))
    for ty in range(4):
        for tx in range(4):
            dd.rectangle([tx*64+2,ty*64+2,tx*64+61,ty*64+61],
                         fill=hx(["#e6ddc6","#d8d0bc","#e0d6c0","#cfc6ae"][(tx+ty)%4]))
            cx,cy=tx*64+32,ty*64+32
            dd.polygon([(cx,cy-14),(cx+14,cy),(cx,cy+14),(cx-14,cy)],fill=hx("#1d2c52"))
            dd.rectangle([cx-3,cy-3,cx+3,cy+3],fill=hx("#c9a227"))
    speck(dd,["#c9c2b2","#f2ecdc","#a89e86"],500)
    for i in range(0,257,64):
        dd.line([(i,0),(i,255)],fill=hx("#9a8f74"),width=3); dd.line([(0,i),(255,i)],fill=hx("#9a8f74"),width=3)
def g_road(dd):  # pilgrim road: worn cobbles, dirt wheel ruts, grass edges
    dd.rectangle([0,0,255,255],fill=hx("#8a7c5c"))
    for ty in range(8):
        for tx in range(4):
            off=16 if ty%2 else 0
            x=(tx*64+off)%256
            dd.rectangle([x+3,ty*32+3,x+58,ty*32+28],fill=hx(["#b3a98e","#a89e86","#beb4a2"][(tx+ty)%3]))
    speck(dd,["#9a8f74","#cfc6ae","#6e5638"],700)
    for x in (52,196): dd.rectangle([x,0,x+10,255],fill=hx("#6e5638"))  # ruts
    for _ in range(160):
        x=rng.choice([rng.randrange(18),238+rng.randrange(18)]); y=rng.randrange(252)
        dd.rectangle([x,y,x+3,y+5],fill=hx(rng.choice(["#5c7a3a","#76984c","#47602c"])))
def g_graveyard(dd):  # tended graveyard: mown grass rows, gravel path band
    dd.rectangle([0,0,255,255],fill=hx("#4e7d35"))
    for ty in range(4):
        if ty%2: dd.rectangle([0,ty*64,255,ty*64+63],fill=hx("#557f3a"))
    speck(dd,["#3a6127","#6a9c4a","#5c7a3a","#76984c"],1100)
    dd.rectangle([104,0,151,255],fill=hx("#a39a8a"))  # gravel path
    speck(dd,["#857c6c","#beb4a2"],250)
    for _ in range(46):  # small tended flowers, off-path
        x=rng.choice([rng.randrange(96),160+rng.randrange(90)]); y=rng.randrange(250)
        dd.rectangle([x,y,x+4,y+4],fill=hx(rng.choice(["#f0ead8","#b03a3a","#e8c84a"])))
    for i in range(0,257,64): dd.line([(0,i),(255,i)],fill=hx("#3a6127"),width=2)
ground("tex_ch9_ground_church_plaza_256.png",g_plaza)
ground("tex_ch9_ground_pilgrim_road_256.png",g_road)
ground("tex_ch9_ground_graveyard_256.png",g_graveyard)
print("textures done")
