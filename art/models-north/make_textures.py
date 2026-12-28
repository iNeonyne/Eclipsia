#!/usr/bin/env python3
"""North atlas 512x256 (8x4 cells, 64px) + 7 ground sets 256. PIL, deterministic.
Colour law: white crystal = sanctuary only; snow/ice env white kept matte blue-grey;
purple = corruption/black-ice cracks; red = danger only; NO navy (West/church)."""
import random, os
from PIL import Image, ImageDraw
OUT=os.path.dirname(os.path.abspath(__file__)); rng=random.Random(77)
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
CELLS=[ # name, base, dark, light, style
 ("pale_marble","#e6ebe4","#bfcbc2","#f4f8f2","marble"),("pale_aged","#cfd8cc","#a7b5a6","#e6eee2","marble"),
 ("mint_stone","#9fc4b2","#739a87","#c2ddcd","block"),("mint_dark","#4d7a68","#37594c","#6b9a85","block"),
 ("slate_roof","#4a5a66","#35434e","#657987","shingle"),("pine_dark","#1f4034","#142c24","#2f5c48","leaf"),
 ("pine","#2c5a44","#1e4232","#427a5c","leaf"),("snow","#eef3f6","#ccd9e2","#ffffff","snow"),
 ("ice","#b9d6e2","#8fb4c6","#dff0f6","ice"),("ice_deep","#6f9db4","#4d7a92","#9cc4d8","ice"),
 ("black_ice","#14181f","#090b10","#2a3442","blackice"),("corruption","#3d2158","#28143e","#8a4fc0","corr"),
 ("wood","#7d5636","#5f4026","#9c7148","plank"),("dwood","#4f3620","#3a2716","#684a2e","plank"),
 ("stone_grey","#8f979c","#6e777d","#adb6ba","block"),("dstone","#5c666d","#434d54","#78838a","block"),
 ("cream_cloth","#e8e2cc","#c9bd9c","#f6f0dc","cloth"),("mint_cloth","#8fc7ae","#649c82","#b8e0cc","cloth"),
 ("amber_glow","#f2a83b","#d9821e","#ffc46b","glass"),("iron","#363c42","#262b30","#4e565e","metal"),
 ("pale_gold","#c8b06a","#9c843f","#e8d194","metal"),("crystal_white","#f2f8fa","#c8dde6","#ffffff","glass"),
 ("sea_water","#2a5a66","#1c424c","#47808e","water"),("sand","#d8c8a4","#b8a47e","#eee0be","speck"),
 ("shingle","#9aa0a0","#767e7e","#bcc2c0","speck"),("mud","#5c4a36","#443626","#77624a","speck"),
 ("herb","#6f9a58","#527a40","#94bc7a","leaf"),("bloom","#e8c8d8","#c49ab2","#f8e8f0","flower"),
 ("red_danger","#b03030","#862222","#cf5048","cloth"),("bark","#4a3826","#34261a","#644c34","bark"),
 ("thatch","#a8905c","#84703f","#c4ac78","speck"),("rope","#b8a078","#94805c","#d4be94","cloth"),
]
img=Image.new("RGB",(512,256)); d=ImageDraw.Draw(img)
for idx,(name,base,dark,light,style) in enumerate(CELLS):
    cx,cy=(idx%8)*64,(idx//8)*64
    d.rectangle([cx,cy,cx+63,cy+63],fill=hx(base))
    for _ in range(64):
        x=cx+rng.randrange(16)*4; y=cy+rng.randrange(16)*4
        d.rectangle([x,y,x+3,y+3],fill=hx(rng.choice([dark,light,base])))
    if style=="marble":
        for _ in range(6):
            x,y=cx+rng.randrange(64),cy
            while y<cy+64:
                d.rectangle([x,y,x+1,y+3],fill=hx(dark)); x=max(cx,min(cx+62,x+rng.choice([-2,0,2]))); y+=4
        d.rectangle([cx,cy,cx+63,cy+1],fill=hx(dark)); d.rectangle([cx,cy,cx+1,cy+63],fill=hx(dark))
    elif style in("block","shingle"):
        for y in range(0,64,16):
            d.rectangle([cx,cy+y,cx+63,cy+y+2],fill=hx(dark))
            off=16 if (y//16)%2 else 0
            for x in range(off,64,32): d.rectangle([cx+x,cy+y,cx+x+2,cy+y+15],fill=hx(dark))
        if style=="shingle":
            for _ in range(14):
                x=cx+rng.randrange(56); y=cy+rng.randrange(16)*4
                d.rectangle([x,y,x+7,y+2],fill=hx(light))
    elif style=="plank":
        for y in range(0,64,16): d.rectangle([cx,cy+y,cx+63,cy+y+2],fill=hx(dark))
        for x in(20,44): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
    elif style=="cloth":
        for x in range(0,64,8): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
    elif style=="leaf":
        for _ in range(70):
            x=cx+rng.randrange(60); y=cy+rng.randrange(60)
            d.rectangle([x,y,x+3,y+2],fill=hx(rng.choice([dark,light])))
    elif style=="snow":
        for _ in range(22):
            x=cx+rng.randrange(52); y=cy+rng.randrange(60)
            d.rectangle([x,y,x+9,y+2],fill=hx(dark))
    elif style in("ice","blackice"):
        for _ in range(9):  # cracks
            x,y=cx+rng.randrange(64),cy+rng.randrange(64)
            for _ in range(9):
                d.rectangle([x,y,x+2,y+1],fill=hx(light if style=="ice" else "#5a3a8a"))
                x=max(cx,min(cx+61,x+rng.choice([-4,0,4]))); y=max(cy,min(cy+62,y+rng.choice([-2,2,4])))
        if style=="blackice":
            for _ in range(12):
                x=cx+rng.randrange(56); y=cy+rng.randrange(60)
                d.rectangle([x,y,x+6,y+1],fill=hx(light))
    elif style=="corr":
        for _ in range(12):
            x,y=cx+rng.randrange(64),cy+rng.randrange(64)
            for _ in range(8):
                d.rectangle([x,y,x+2,y+2],fill=hx(light)); x=max(cx,min(cx+61,x+rng.choice([-4,0,4]))); y=max(cy,min(cy+61,y+rng.choice([-4,4])))
    elif style=="water":
        for _ in range(18):
            x=cx+rng.randrange(50); y=cy+rng.randrange(16)*4
            d.rectangle([x,y,x+11,y+2],fill=hx(light))
    elif style=="flower":
        for _ in range(30):
            x=cx+rng.randrange(58); y=cy+rng.randrange(58)
            d.rectangle([x,y,x+4,y+4],fill=hx(light)); d.rectangle([x+1,y+1,x+3,y+3],fill=hx(dark))
    elif style=="glass":
        d.rectangle([cx+14,cy+8,cx+30,cy+44],fill=hx(light))
        d.rectangle([cx+38,cy+20,cx+46,cy+52],fill=hx(light))
    elif style=="bark":
        for x in range(0,64,10): d.rectangle([cx+x,cy,cx+x+2,cy+63],fill=hx(dark))
os.makedirs(os.path.join(OUT,"textures"),exist_ok=True)
img.save(os.path.join(OUT,"textures","north_atlas_512.png")); print("atlas")

def ground(name,base,fn):
    im=Image.new("RGB",(256,256)); dd=ImageDraw.Draw(im); dd.rectangle([0,0,255,255],fill=hx(base)); fn(dd)
    os.makedirs(os.path.join(OUT,"ground"),exist_ok=True)
    im.save(os.path.join(OUT,"ground",name)); print(name)
def speck(dd,cols,n=1100,s=4):
    for _ in range(n):
        x=rng.randrange(64)*4; y=rng.randrange(64)*4
        for ox in(0,-256,256):
            for oy in(0,-256,256): dd.rectangle([x+ox,y+oy,x+ox+s-1,y+oy+s-1],fill=hx(rng.choice(cols)))
def cracks(dd,col,n=14,seg=12):
    for _ in range(n):
        x,y=rng.randrange(256),rng.randrange(256)
        for _ in range(seg):
            for ox in(0,-256,256):
                for oy in(0,-256,256): dd.rectangle([x+ox,y+oy,x+ox+3,y+oy+1],fill=hx(col))
            x=(x+rng.choice([-8,-4,0,4,8]))%256; y=(y+rng.choice([-4,0,4,8]))%256
ground("tex_north_ground_snow_256.png","#edf2f5",lambda dd:(speck(dd,["#dbe6ee","#ffffff","#cddce8"],700),cracks(dd,"#d3e0ea",6,8)))
def pine_floor(dd):
    speck(dd,["#3a4a3a","#2c3a2e","#55604a","#e8eef2"],1300)
    for _ in range(40):  # fallen needles / twigs
        x,y=rng.randrange(240),rng.randrange(256); dd.rectangle([x,y,x+12,y+2],fill=hx("#4a3826"))
ground("tex_north_ground_pine_floor_256.png","#46523f",pine_floor)
ground("tex_north_ground_frozen_lake_256.png","#a9c9d8",lambda dd:(speck(dd,["#c4dde9","#8fb4c6","#e2f0f6"],800),cracks(dd,"#eaf6fb",16),cracks(dd,"#6f9db4",8)))
ground("tex_north_ground_black_ice_256.png","#12161d",lambda dd:(speck(dd,["#1e2632","#0a0d12","#2a3442"],700),cracks(dd,"#6a3fae",14),cracks(dd,"#3d2158",10)))
def mud(dd):
    speck(dd,["#6e5638","#443626","#8a9aa2","#dfe9ee"],1000)
    for _ in range(12):
        x,y=rng.randrange(220),rng.randrange(240); dd.ellipse([x,y,x+34,y+12],fill=hx("#7fa8b8"))
ground("tex_north_ground_meltwater_mud_256.png","#5c4a36",mud)
ground("tex_north_ground_shore_shingle_256.png","#b4ac98",lambda dd:speck(dd,["#9aa0a0","#c8bfa8","#767e7e","#e0d8c2"],1500,5))
def marble(dd):
    for ty in range(4):
        for tx in range(4):
            dd.rectangle([tx*64,ty*64,tx*64+63,ty*64+63],outline=hx("#a7b5a6"),width=3)
    speck(dd,["#dfe8de","#f4f8f2","#bfcbc2"],500); cracks(dd,"#b9c8bc",7,9)
ground("tex_north_ground_archive_marble_256.png","#e2eae0",marble)
