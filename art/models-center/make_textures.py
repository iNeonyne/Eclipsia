#!/usr/bin/env python3
"""Center atlas 512x256 (8x4x64px cells) + 6 ground sets 256. Deterministic PIL.
Colour law: white crystal sanctuary only; purple corruption/rift; red danger only; no navy."""
import random, os
from PIL import Image, ImageDraw
OUT=os.path.dirname(os.path.abspath(__file__)); rng=random.Random(1112)
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
CELLS=[
 ("ash_marble","#ece7da","#c6bda9","#faf6ea","marble"),("marble_aged","#d9d0ba","#b2a487","#efe6cc","marble"),
 ("marble_dark","#7e7a88","#5d5968","#9d99a8","marble"),("gold","#c9a227","#967613","#f0d25e","metal"),
 ("roof_slate","#4a4a63","#35354a","#666682","shingle"),("roof_patina","#4e7d74","#386158","#6fa396","shingle"),
 ("wood","#8a5a33","#6b4222","#aa7646","plank"),("dwood","#54371f","#3e2815","#6e4c2c","plank"),
 ("stone","#9b968d","#7b766d","#b8b3a9","block"),("ash_dark","#4c4750","#35323a","#655f6b","speck"),
 ("cream","#eadfc4","#cdbb96","#f8f0dc","cloth"),("cloth_sage","#7d8f66","#5f7050","#9cae84","cloth"),
 ("iron","#3a3d42","#27292d","#585c63","metal"),("amber","#f2a83b","#d9821e","#ffc96e","glass"),
 ("moss","#5c7a3a","#45602b","#7a9c4e","leaf"),("leaf","#4e7d35","#386026","#6fa04c","leaf"),
 ("leaf_dark","#2f4d28","#20381c","#456b3a","leaf"),("herb","#84aa55","#648840","#a8c87c","leaf"),
 ("water","#2a4a52","#1c343a","#406c74","water"),("clay","#a66a4a","#85543a","#c48c64","speck"),
 ("straw","#c9a961","#a98a48","#e4c884","speck"),("bronze","#8c6a34","#6b4f24","#b48e4e","metal"),
 ("corruption","#3d2158","#26123c","#7a3fae","corr"),("rift_bright","#8a4fc0","#5e2f8c","#c99af2","corr"),
 ("danger_red","#a83232","#7e2222","#cc5555","cloth"),("white_flower","#f2ecdc","#d6ccb4","#ffffff","flower"),
 ("plaster","#e2d2b2","#c4ac86","#f4e6c8","speck"),("dead_bark","#5a4a3e","#40342c","#776354","plank"),
 ("dirt","#6e5638","#534026","#8c7250","speck"),("gravel_ash","#a8a094","#888174","#c4beb2","speck"),
 ("crystal_white","#eef4f6","#c2d4dc","#ffffff","glass"),("cloth_rust","#a85c3c","#87452a","#c47c52","cloth"),
]
os.makedirs(os.path.join(OUT,"textures"),exist_ok=True); os.makedirs(os.path.join(OUT,"ground"),exist_ok=True)
img=Image.new("RGB",(512,256)); d=ImageDraw.Draw(img)
for idx,(name,base,dark,light,style) in enumerate(CELLS):
    cx,cy=(idx%8)*64,(idx//8)*64
    d.rectangle([cx,cy,cx+63,cy+63],fill=hx(base))
    for _ in range(80):
        x=cx+rng.randrange(16)*4; y=cy+rng.randrange(16)*4
        d.rectangle([x,y,x+3,y+3],fill=hx(rng.choice([dark,light,base])))
    if style=="marble":
        for _ in range(6):
            x,y=cx+rng.randrange(64),cy
            while y<cy+64:
                d.rectangle([x,y,x+1,y+3],fill=hx(dark)); x=max(cx,min(cx+62,x+rng.choice([-2,0,2]))); y+=4
        d.rectangle([cx,cy,cx+63,cy+1],fill=hx(dark)); d.rectangle([cx,cy,cx+1,cy+63],fill=hx(dark))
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
        for _ in range(70):
            x=cx+rng.randrange(60); y=cy+rng.randrange(60)
            d.rectangle([x,y,x+3,y+2],fill=hx(rng.choice([dark,light])))
    elif style=="water":
        for _ in range(16):
            x=cx+rng.randrange(52); y=cy+rng.randrange(16)*4; d.rectangle([x,y,x+9,y+2],fill=hx(light))
    elif style=="corr":
        for _ in range(12):
            x,y=cx+rng.randrange(64),cy+rng.randrange(64)
            for _ in range(9):
                d.rectangle([x,y,x+2,y+2],fill=hx(light)); x=max(cx,min(cx+61,x+rng.choice([-4,0,4]))); y=max(cy,min(cy+61,y+rng.choice([-4,4])))
    elif style=="flower":
        for _ in range(26):
            x=cx+rng.randrange(58); y=cy+rng.randrange(58)
            d.rectangle([x,y,x+4,y+4],fill=hx(light)); d.rectangle([x+1,y+1,x+3,y+3],fill=hx("#c9a227"))
    elif style=="glass":
        d.rectangle([cx+12,cy+8,cx+28,cy+42],fill=hx(light))
img.save(os.path.join(OUT,"textures","center_atlas_512.png")); print("atlas")

def ground(name,fn):
    im=Image.new("RGB",(256,256)); dd=ImageDraw.Draw(im); fn(dd)
    im.save(os.path.join(OUT,"ground",name)); print(name)
def speck(dd,cols,n=900,s=4):
    for _ in range(n):
        x=rng.randrange(64)*4; y=rng.randrange(64)*4
        dd.rectangle([x,y,x+s-1,y+s-1],fill=hx(rng.choice(cols)))
def veins(dd,col,n=14,steps=20):
    for _ in range(n):
        x,y=rng.randrange(256),rng.randrange(256)
        for _ in range(steps):
            dd.rectangle([x,y,x+3,y+3],fill=hx(col)); x=(x+rng.choice([-8,-4,4,8]))%256; y=(y+rng.choice([-4,4,8]))%256
def g_marble(dd):
    dd.rectangle([0,0,255,255],fill=hx("#e6dfd0"))
    for ty in range(4):
        for tx in range(4):
            dd.rectangle([tx*64+2,ty*64+2,tx*64+61,ty*64+61],fill=hx(["#ece7da","#ded5c0","#e6dfd0","#d9d0ba"][(tx+ty)%4]))
            dd.rectangle([tx*64+28,ty*64+28,tx*64+35,ty*64+35],fill=hx("#c9a227"))
    speck(dd,["#c6bda9","#faf6ea","#9b968d"],650); veins(dd,"#8d8574",8,14)
    for i in range(0,257,64): dd.line([(i,0),(i,255)],fill=hx("#a89e86"),width=3); dd.line([(0,i),(255,i)],fill=hx("#a89e86"),width=3)
def g_crater(dd):
    dd.rectangle([0,0,255,255],fill=hx("#5b554e")); speck(dd,["#4c4750","#6e675e","#7e766a","#3d3a40"],1300)
    veins(dd,"#2e2b33",18,16)
    for _ in range(30):
        x,y=rng.randrange(248),rng.randrange(248); dd.rectangle([x,y,x+7,y+5],fill=hx("#8a8276"))
def g_dead(dd):
    dd.rectangle([0,0,255,255],fill=hx("#4a4038")); speck(dd,["#3a322c","#5a4c40","#65584a","#2f2a26"],1200)
    for _ in range(60):  # twigs
        x,y=rng.randrange(240),rng.randrange(256); dd.line([(x,y),(x+rng.choice([-14,14]),y+rng.choice([-4,4]))],fill=hx("#776354"),width=2)
    speck(dd,["#5c6b4a"],120)
def g_rift(dd):
    dd.rectangle([0,0,255,255],fill=hx("#241238")); speck(dd,["#3d2158","#180c2a","#4c2a6e"],900)
    veins(dd,"#8a4fc0",20,24); veins(dd,"#c99af2",8,14)
    for _ in range(36):
        x,y=rng.randrange(250),rng.randrange(250); dd.rectangle([x,y,x+5,y+5],fill=hx("#b47ae0"))
def g_soil(dd):
    dd.rectangle([0,0,255,255],fill=hx("#5e4630"))
    for y in range(0,256,32):
        dd.rectangle([0,y,255,y+14],fill=hx("#6e5638")); dd.rectangle([0,y+14,255,y+17],fill=hx("#453322"))
    speck(dd,["#7a6244","#4a3826","#8c7250"],800)
    for y in range(7,256,32):
        for x in range(8,256,24):
            dd.rectangle([x,y,x+5,y+5],fill=hx(rng.choice(["#84aa55","#5c7a3a","#a8c87c"])))
def g_memorial(dd):
    dd.rectangle([0,0,255,255],fill=hx("#4e7d35")); speck(dd,["#3a6127","#6a9c4a","#5c8a3e"],1400)
    for _ in range(90):
        x,y=rng.randrange(252),rng.randrange(252)
        dd.rectangle([x,y,x+3,y+3],fill=hx(rng.choice(["#ffffff","#f0d25e","#e8dcc0"])))
    for _ in range(16):
        x,y=rng.randrange(244),rng.randrange(244); dd.rectangle([x,y,x+9,y+7],fill=hx("#6fa04c"))
ground("tex_center_ground_ash_marble_256.png",g_marble)
ground("tex_center_ground_crater_ash_256.png",g_crater)
ground("tex_center_ground_dead_forest_256.png",g_dead)
ground("tex_center_ground_rift_scorched_256.png",g_rift)
ground("tex_center_ground_garden_soil_256.png",g_soil)
ground("tex_center_ground_memorial_grass_256.png",g_memorial)
