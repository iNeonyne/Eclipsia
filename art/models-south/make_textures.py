#!/usr/bin/env python3
"""South atlas 512x256 (8x4 cells, clan colours, no navy) + 7 ground 256. PIL deterministic."""
import random, os
from PIL import Image, ImageDraw
OUT=os.path.dirname(os.path.abspath(__file__)); rng=random.Random(45)
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
CELLS=[ # name base dark light style
 ("sandstone","#c99a5e","#a67c44","#e2bc82","block"),("sand_dark","#9a6f3e","#7c5730","#b98a52","block"),
 ("sand_light","#e0b878","#c29858","#f2d49c","block"),("amber_stone","#b57a34","#8f5c24","#d49a4c","speck"),
 ("wood","#8a5a33","#6e4423","#a87444","plank"),("dwood","#5d3d22","#46301a","#75512e","plank"),
 ("hide","#c8a878","#a88858","#e0c498","cloth"),("hide_dark","#96754a","#775a36","#b08e5e","cloth"),
 ("cloth_rust","#b0502e","#8c3c20","#cc6c44","cloth"),("cloth_ochre","#d19a2e","#a8781e","#eab84c","cloth"),
 ("cloth_teal","#2e7d7a","#21605e","#429c96","cloth"),("cloth_plum","#7a3a56","#5c2a40","#98506e","cloth"),
 ("bone","#e6dbc2","#c4b694","#f6efdc","speck"),("clay","#a66a4a","#87543a","#bf8663","speck"),
 ("terracotta","#a85a3c","#86452c","#c4744e","shingle"),("straw","#c9a961","#a98a48","#e0c07c","speck"),
 ("leaf_warm","#6d8a34","#54702a","#8aa84a","leaf"),("leaf_dark","#445c28","#33461e","#5a7838","leaf"),
 ("dry_grass","#b3a04e","#8f7f3a","#cdbc6a","leaf"),("thorn_bark","#4a3626","#38281a","#5f4832","plank"),
 ("water_teal","#2a7d84","#1e5c62","#45a3a8","water"),("mud","#6e4e30","#543c24","#886444","speck"),
 ("corruption","#3d2158","#28143e","#8a4fc0","corr"),("ember","#e06a1e","#b44c10","#f59a3c","glass"),
 ("ash","#8a847c","#6a655e","#a8a29a","speck"),("iron","#3a3d42","#2a2c30","#54575e","metal"),
 ("bronze","#9a7434","#775824","#bc924c","metal"),("rope","#b09468","#8c744c","#c8b084","cloth"),
 ("crystal","#eef2f4","#c4d2da","#ffffff","glass"),("danger_red","#a82e24","#822018","#c44a3a","cloth"),
 ("sand","#dcb87e","#c09c5e","#f0d4a2","speck"),("gravel","#a89070","#887254","#c2aa88","speck")]
img=Image.new("RGB",(512,256)); d=ImageDraw.Draw(img)
for idx,(name,base,dark,light,style) in enumerate(CELLS):
    cx,cy=(idx%8)*64,(idx//8)*64
    d.rectangle([cx,cy,cx+63,cy+63],fill=hx(base))
    for _ in range(70):
        x=cx+rng.randrange(16)*4; y=cy+rng.randrange(16)*4
        d.rectangle([x,y,x+3,y+3],fill=hx(rng.choice([dark,light,base])))
    if style in ("block","shingle"):
        for y in range(0,64,16):
            d.rectangle([cx,cy+y,cx+63,cy+y+2],fill=hx(dark))
            off=16 if (y//16)%2 else 0
            for x in range(off,64,32): d.rectangle([cx+x,cy+y,cx+x+2,cy+y+15],fill=hx(dark))
    elif style=="plank":
        for y in range(0,64,16): d.rectangle([cx,cy+y,cx+63,cy+y+2],fill=hx(dark))
        for x in (20,44): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
    elif style=="cloth":
        for x in range(0,64,8): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
        d.rectangle([cx,cy+52,cx+63,cy+57],fill=hx(light))  # woven trim band
    elif style=="leaf":
        for _ in range(60):
            x=cx+rng.randrange(60); y=cy+rng.randrange(60)
            d.rectangle([x,y,x+3,y+2],fill=hx(rng.choice([dark,light])))
    elif style=="water":
        for _ in range(16):
            x=cx+rng.randrange(52); y=cy+rng.randrange(16)*4
            d.rectangle([x,y,x+9,y+2],fill=hx(light))
    elif style=="corr":
        for _ in range(10):
            x,y=cx+rng.randrange(64),cy+rng.randrange(64)
            for _ in range(8):
                d.rectangle([x,y,x+2,y+2],fill=hx(light)); x+=rng.choice([-4,0,4]); y+=rng.choice([-4,4])
    elif style=="glass":
        d.rectangle([cx+12,cy+8,cx+28,cy+42],fill=hx(light))
img.save(os.path.join(OUT,"textures","south_atlas_512.png"))

def speck(dd,cols,n=900,s=4):
    for _ in range(n):
        x=rng.randrange(64)*4; y=rng.randrange(64)*4
        dd.rectangle([x,y,x+s-1,y+s-1],fill=hx(rng.choice(cols)))
def cracks(dd,col,n=14,w=3):
    for _ in range(n):
        x,y=rng.randrange(256),rng.randrange(256)
        for _ in range(20):
            dd.rectangle([x,y,x+w,y+w],fill=hx(col)); x=(x+rng.choice([-8,-4,4,8]))%256; y=(y+rng.choice([-4,4,8]))%256
def ground(name,fn):
    im=Image.new("RGB",(256,256)); dd=ImageDraw.Draw(im); fn(dd)
    im.save(os.path.join(OUT,"ground",name)); print(name)
def g_badland(dd):
    dd.rectangle([0,0,255,255],fill=hx("#c08a4e")); speck(dd,["#a8743c","#d8a862","#8f5c2e","#e2bc82"],1100)
    for y in range(0,256,64): dd.rectangle([0,y,255,y+5],fill=hx("#9a6a38"))  # strata bands
def g_cracked(dd):
    dd.rectangle([0,0,255,255],fill=hx("#b98a52")); speck(dd,["#a07544","#cfa468","#8c6236"],800)
    cracks(dd,"#5c3d20",18,4); cracks(dd,"#7a3fae",5,2)  # drought + faint corruption
def g_forest(dd):
    dd.rectangle([0,0,255,255],fill=hx("#7a6a34")); speck(dd,["#5f702c","#8f843e","#6e5638","#a89a4c"],1200)
    for _ in range(70):
        x,y=rng.randrange(250),rng.randrange(250); dd.rectangle([x,y,x+5,y+2],fill=hx(rng.choice(["#8aa84a","#b3a04e","#54702a"])))
def g_riverbank(dd):
    dd.rectangle([0,0,255,255],fill=hx("#dcb87e")); speck(dd,["#c09c5e","#f0d4a2","#a89070"],900)
    for _ in range(50):
        x,y=rng.randrange(248),rng.randrange(248); dd.rectangle([x,y,x+7,y+5],fill=hx(rng.choice(["#a89070","#8c744c","#c2aa88"])))
    dd.rectangle([0,196,255,255],fill=hx("#9a7a4e")); speck(dd,["#7c5f3a","#b08e5e"],250)  # damp band
def g_road(dd):
    dd.rectangle([0,0,255,255],fill=hx("#c49a5e")); speck(dd,["#a87e48","#dcb87e","#8c6236"],900)
    for x in (52,188): dd.rectangle([x,0,x+16,255],fill=hx("#9a7440"))  # wheel ruts
    speck(dd,["#a89070","#c2aa88"],300)
def g_wet(dd):
    dd.rectangle([0,0,255,255],fill=hx("#5f5a34")); speck(dd,["#47602c","#6e5638","#2a7d84","#76984c"],1000)
    for _ in range(26):
        x,y=rng.randrange(240),rng.randrange(240); dd.ellipse([x,y,x+18,y+8],fill=hx("#2e7d84"))
def g_ash(dd):
    dd.rectangle([0,0,255,255],fill=hx("#6a625a")); speck(dd,["#524c46","#8a847c","#3d3833"],1100)
    for _ in range(60):
        x,y=rng.randrange(250),rng.randrange(250); dd.rectangle([x,y,x+4,y+4],fill=hx(rng.choice(["#e06a1e","#f59a3c","#b44c10"])))
    cracks(dd,"#2e2a26",10,3)
ground("tex_south_ground_badland_earth_256.png",g_badland)
ground("tex_south_ground_cracked_dry_256.png",g_cracked)
ground("tex_south_ground_warm_forest_floor_256.png",g_forest)
ground("tex_south_ground_riverbank_sand_256.png",g_riverbank)
ground("tex_south_ground_caravan_road_256.png",g_road)
ground("tex_south_ground_spring_wet_256.png",g_wet)
ground("tex_south_ground_ash_ember_256.png",g_ash)
print("south textures done")
