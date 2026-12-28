#!/usr/bin/env python3
"""Eclipsia Ch1 interiors/night candidate set. Pure 2D, authored at half-res
pixel grid, upscaled NEAREST x2 -> 256 PPU final. Candidate, NOT final."""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
SPR = os.path.join(OUT, "sprites"); os.makedirs(SPR, exist_ok=True)
S = 2  # authoring pixel = 2 final px
O = (36,26,22,255)          # selective outline
WOOD=(122,84,50,255); WOOD_L=(158,112,66,255); WOOD_D=(84,56,34,255); WOOD_XD=(58,38,24,255)
CREAM=(232,216,184,255); PLASTER=(214,196,164,255); STONE=(138,130,118,255); STONE_D=(96,90,80,255); STONE_L=(172,162,144,255)
IRON=(52,50,54,255); IRON_L=(96,94,100,255); BRASS=(176,138,62,255)
SAGE=(112,138,96,255); SAGE_D=(74,98,64,255); LINEN=(238,230,210,255); BLANKET=(126,96,72,255); BLANKET_D=(96,70,52,255)
AMBER=(255,176,72,255); FLAME=(240,116,36,255); FLAME_Y=(255,204,92,255); GLOW=(255,190,96,70)
GLASS_D=(70,88,84,255); GLASS_N=(30,44,52,255); BREAD=(196,140,76,255); BREAD_L=(224,176,104,255)
CLAY=(156,96,66,255); SACK=(178,152,110,255)
rng = random.Random(20261226)

def canvas(w,h): return Image.new("RGBA",(w//S,h//S),(0,0,0,0))
def finish(img): return img.resize((img.width*S,img.height*S),Image.NEAREST)

def box(d,x,y,w,h,top,front,side,dx=None,dy=None,ow=1):
    dx = dx if dx is not None else max(4,int(w*0.16)); dy = dy if dy is not None else max(3,int(dx*0.55))
    d.polygon([(x+w,y),(x+w+dx,y-dy),(x+w+dx,y+h-dy),(x+w,y+h)],fill=side,outline=O)
    d.polygon([(x,y),(x+dx,y-dy),(x+w+dx,y-dy),(x+w,y)],fill=top,outline=O)
    d.rectangle([x,y,x+w,y+h],fill=front,outline=O)
    return dx,dy
def planks(d,x,y,w,h,n=4,col=WOOD_D,horiz=True):
    for i in range(1,n):
        if horiz: d.line([(x+1,y+h*i//n),(x+w-1,y+h*i//n)],fill=col)
        else: d.line([(x+w*i//n,y+1),(x+w*i//n,y+h-1)],fill=col)
def stones(d,x,y,w,h):
    for r in range(0,h,9):
        off = 8 if (r//9)%2 else 0
        d.line([(x+1,y+r),(x+w-1,y+r)],fill=STONE_D)
        for cx in range(x+off,x+w,16): d.line([(cx,y+r),(cx,y+min(r+9,h))],fill=STONE_D)
def jar(d,x,y,w,h,col):
    d.rounded_rectangle([x,y,x+w,y+h],2,fill=col,outline=O)
    d.rectangle([x+1,y-2,x+w-1,y+1],fill=WOOD_D,outline=O)
    d.line([(x+2,y+3),(x+2,y+h-3)],fill=(255,255,255,120))
def book_row(d,x,y,w,h,n=None):
    cols=[SAGE_D,CLAY,BLANKET_D,(110,84,52,255),(88,104,88,255),WOOD_D]
    cx=x
    while cx < x+w-4:
        bw=rng.choice([3,4,4,5]); bh=h-rng.choice([0,2,4])
        d.rectangle([cx,y+h-bh,cx+bw,y+h],fill=rng.choice(cols),outline=O)
        d.line([(cx+1,y+h-bh+2),(cx+bw-1,y+h-bh+2)],fill=CREAM); cx+=bw+1
def flame(d,cx,cy,s=1.0):
    for col,sc in [(FLAME,1.0),(AMBER,0.68),(FLAME_Y,0.4)]:
        w,h=7*sc*s,13*sc*s
        d.polygon([(cx-w,cy),(cx-w*0.4,cy-h*0.55),(cx,cy-h),(cx+w*0.55,cy-h*0.5),(cx+w,cy)],fill=col)
def glow(img,cx,cy,r,alpha=64):
    ov=Image.new("RGBA",img.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
    for i in range(5,0,-1):
        rr=r*i/5; od.ellipse([cx-rr,cy-rr*0.72,cx+rr,cy+rr*0.72],fill=(255,186,92,int(alpha*(6-i)/15)))
    img.alpha_composite(ov)
def shadow(d,cx,cy,rx):
    d.ellipse([cx-rx,cy-rx*0.22,cx+rx,cy+rx*0.22],fill=(0,0,0,72))
def nightify(img,keep_warm=True):
    px=img.load()
    for yy in range(img.height):
        for xx in range(img.width):
            r,g,b,a=px[xx,yy]
            if a==0: continue
            if keep_warm and r>170 and g>95 and b<150:  # lamp/flame/amber stays
                px[xx,yy]=(min(255,int(r*1.05)),g,int(b*0.8),a); continue
            nr=int(r*0.42+14); ng=int(g*0.46+20); nb=int(b*0.5+26)
            px[xx,yy]=(nr,ng,nb,a)
    return img

# ---------- painters (authoring coords = final/2) ----------
def stove(lit=False):
    im=canvas(256,320); d=ImageDraw.Draw(im); shadow(d,62,150,52)
    box(d,24,86,72,58,IRON_L,IRON,(40,38,42,255))
    d.rectangle([52,26,68,88],fill=IRON,outline=O); d.rectangle([48,20,72,28],fill=IRON_L,outline=O)  # pipe
    d.ellipse([34,74,86,94],fill=(30,28,32,255),outline=O); d.ellipse([44,78,76,90],fill=IRON_L if not lit else FLAME,outline=O)
    if lit: flame(d,60,86,0.8)
    d.rectangle([38,104,82,134],fill=(24,22,26,255),outline=IRON_L)  # firebox
    if lit:
        glow(im,60,120,44,80); d=ImageDraw.Draw(im); flame(d,52,132,1.1); flame(d,68,132,0.85)
        d.rectangle([42,132,78,136],fill=WOOD_XD)
    else:
        d.rectangle([44,124,76,130],fill=(70,66,62,255)); d.line([(46,118),(74,128)],fill=WOOD_D,width=3)
    for lx in (30,84): d.rectangle([lx,144,lx+7,156],fill=IRON,outline=O)
    d.ellipse([86,96,94,104],fill=BRASS,outline=O)
    jar(d,88,58,12,16,CLAY)  # kettle-ish pot beside pipe
    return im
def hearth(lit=False):
    im=canvas(384,384); d=ImageDraw.Draw(im); shadow(d,92,182,84)
    box(d,18,58,140,118,STONE_L,STONE,STONE_D); stones(d,19,59,139,117)
    d.rectangle([58,10,118,60],fill=STONE,outline=O); stones(d,59,11,117,59)  # chimney breast
    d.rectangle([10,52,168,62],fill=WOOD_L,outline=O); planks(d,10,52,158,10,2)  # mantel
    jar(d,26,34,11,17,CLAY); jar(d,132,36,10,15,SAGE_D)
    d.rectangle([84,38,92,52],fill=CREAM,outline=O); flame(d,88,42,0.35) if lit else None  # candle
    d.polygon([(48,176),(48,104),(88,82),(128,104),(128,176)],fill=(26,20,18,255),outline=O)  # arch opening
    d.rectangle([34,172,146,184],fill=STONE_D,outline=O)
    if lit:
        glow(im,88,146,66,86); d=ImageDraw.Draw(im)
        for i,(lx,ly) in enumerate([(62,168),(80,172),(98,168)]): d.line([(lx,ly),(lx+22,ly-5)],fill=WOOD_XD,width=5)
        flame(d,72,166,1.5); flame(d,90,170,1.9); flame(d,108,166,1.3)
    else:
        for lx in (64,84,100): d.line([(lx,170),(lx+20,164)],fill=WOOD_D,width=5)
        d.ellipse([70,164,112,174],fill=(96,90,84,255))
    return im
def table(set_=True,night=False):
    im=canvas(384,256); d=ImageDraw.Draw(im); shadow(d,92,118,84)
    for lx,ly in [(28,86),(140,86)]: d.rectangle([lx,ly,lx+9,116],fill=WOOD_D,outline=O)
    box(d,18,58,140,12,WOOD_L,WOOD,WOOD_D,dx=22,dy=12); planks(d,18,58,140,12,2)
    d.rectangle([26,70,150,84],fill=WOOD_D,outline=O)
    if set_:
        for cx in (52,96,128):
            d.ellipse([cx-13,44,cx+13,56],fill=CREAM,outline=O); d.ellipse([cx-8,46,cx+8,54],fill=BREAD_L)
        jar(d,72,32,14,20,CLAY); d.rectangle([108,40,122,52],fill=BREAD,outline=O)
    if night:
        im=nightify(im); glow(im,88,44,58,90); d=ImageDraw.Draw(im)
        d.rectangle([82,34,94,52],fill=IRON,outline=O); d.rectangle([84,36,92,48],fill=AMBER); flame(d,88,46,0.7)
    return im
def chair(cushion=False):
    im=canvas(160,256); d=ImageDraw.Draw(im); shadow(d,40,120,34)
    d.rectangle([22,14,30,72],fill=WOOD_D,outline=O); d.rectangle([54,14,62,72],fill=WOOD_D,outline=O)
    for yy in (24,40,56): d.rectangle([22,yy,62,yy+7],fill=WOOD,outline=O)
    box(d,16,70,54,10,WOOD_L,WOOD,WOOD_D,dx=10,dy=6)
    if cushion: d.rounded_rectangle([20,62,70,76],4,fill=SAGE,outline=O)
    for lx in (20,62): d.rectangle([lx,80,lx+7,118],fill=WOOD_D,outline=O)
    d.line([(24,100),(66,100)],fill=WOOD_D,width=3)
    return im
def bench():
    im=canvas(320,192); d=ImageDraw.Draw(im); shadow(d,78,88,70)
    box(d,14,44,124,12,WOOD_L,WOOD,WOOD_D,dx=18,dy=10); planks(d,14,44,124,12,2)
    for lx in (22,122): d.rectangle([lx,56,lx+10,86],fill=WOOD_D,outline=O)
    d.rounded_rectangle([44,32,96,48],5,fill=BLANKET,outline=O); planks(d,44,32,52,16,2,BLANKET_D)
    return im
def counter(kind="sink"):
    im=canvas(384,288); d=ImageDraw.Draw(im); shadow(d,92,136,84)
    box(d,16,62,140,66,WOOD_L,WOOD,WOOD_D,dx=22,dy=14)
    planks(d,16,62,140,66,3); 
    for cx in (34,86): d.rectangle([cx,80,cx+38,116],outline=WOOD_XD,width=2); d.ellipse([cx+30,96,cx+36,102],fill=BRASS)
    if kind=="sink":
        d.polygon([(44,58),(66,46),(118,46),(96,58)],fill=STONE_D,outline=O)
        d.polygon([(54,56),(70,49),(108,49),(92,56)],fill=GLASS_D)
        d.line([(104,48),(104,30),(92,30)],fill=IRON_L,width=4); d.ellipse([88,28,96,36],fill=BRASS,outline=O)
        jar(d,126,38,13,18,CLAY)
    else:
        d.rectangle([40,42,92,56],fill=BREAD,outline=O); d.line([(48,46),(84,46)],fill=BREAD_L,width=3)
        for i,cx in enumerate((104,118,132)): d.ellipse([cx,42,cx+14,56],fill=[SAGE,CLAY,AMBER][i],outline=O)
        d.line([(58,38),(84,50)],fill=IRON_L,width=3)
    return im
def shelves(stock="full",kind="pantry"):
    im=canvas(320,384); d=ImageDraw.Draw(im); shadow(d,78,184,66)
    d.rectangle([22,16,30,182],fill=WOOD_D,outline=O); d.rectangle([126,16,134,182],fill=WOOD_D,outline=O)
    d.rectangle([18,10,140,20],fill=WOOD,outline=O)
    for si,yy in enumerate((58,102,146,182)):
        d.rectangle([18,yy-6,140,yy],fill=WOOD_L,outline=O)
        if stock=="empty" and si<3: continue
        x=34
        while x<116:
            if kind=="books": book_row(d,x,yy-34,116-x,28); break
            elif kind=="herb":
                col=rng.choice([SAGE_D,GLASS_D,CLAY,(96,120,80,255)])
                jar(d,x,yy-24,rng.choice([10,12]),20,col); x+=17
            elif kind=="bread":
                d.rounded_rectangle([x,yy-18,x+24,yy-4],6,fill=BREAD,outline=O)
                d.line([(x+5,yy-14),(x+19,yy-14)],fill=BREAD_L,width=2); x+=30
            elif kind=="shop":
                if rng.random()<0.5: jar(d,x,yy-22,12,18,rng.choice([CLAY,SAGE_D,BRASS])); x+=17
                else: d.rectangle([x,yy-20,x+16,yy-4],fill=rng.choice([SACK,BLANKET,SAGE]),outline=O); x+=21
            else:
                jar(d,x,yy-24,rng.choice([11,13]),20,rng.choice([CLAY,SAGE_D,CREAM,BRASS])); x+=18
            if stock=="sparse" and rng.random()<0.45: x+=16
    return im
def hanging_pots():
    im=canvas(256,256); d=ImageDraw.Draw(im)
    d.rectangle([14,18,114,26],fill=WOOD_D,outline=O)
    for cx,r in [(34,15),(64,19),(96,14)]:
        d.line([(cx,26),(cx,44)],fill=IRON,width=2)
        d.ellipse([cx-r,44,cx+r,44+r*1.5],fill=IRON,outline=O)
        d.ellipse([cx-r+3,47,cx+r-3,54],fill=IRON_L)
        d.line([(cx-r+4,52),(cx-r+4,44+r)],fill=(200,200,200,110))
    for cx in (48,82): d.line([(cx,26),(cx+6,58)],fill=BRASS,width=3); d.ellipse([cx+2,56,cx+12,66],fill=BRASS,outline=O)
    return im
def herb_bundle():
    im=canvas(128,192); d=ImageDraw.Draw(im)
    d.line([(32,4),(32,26)],fill=WOOD_D,width=2); d.rectangle([24,24,40,34],fill=SACK,outline=O)
    for i in range(9):
        x=14+i*4.5; d.line([(32,34),(x,78+rng.randint(-6,8))],fill=SAGE_D,width=3)
        d.ellipse([x-4,58,x+4,74],fill=SAGE if i%2 else SAGE_D)
    return im
def barrel(quench=False):
    im=canvas(192,256); d=ImageDraw.Draw(im); shadow(d,48,120,40)
    d.polygon([(24,30),(72,30),(78,74),(72,118),(24,118),(18,74)],fill=WOOD,outline=O)
    planks(d,22,30,52,88,4,WOOD_D,horiz=False)
    d.ellipse([24,20,72,40],fill=GLASS_D if quench else WOOD_L,outline=O)
    for yy in (48,96): d.line([(19,yy),(77,yy)],fill=IRON,width=4)
    if quench: d.line([(34,28),(58,28)],fill=(220,235,230,160),width=2)
    return im
def crates():
    im=canvas(320,256); d=ImageDraw.Draw(im); shadow(d,78,120,72)
    for (x,y,w,h) in [(16,66,64,52),(84,78,52,40),(42,22,56,46)]:
        box(d,x,y,w,h,WOOD_L,WOOD,WOOD_D,dx=12,dy=8)
        d.line([(x,y),(x+w,y+h)],fill=WOOD_D); d.line([(x+w,y),(x,y+h)],fill=WOOD_D)
        d.rectangle([x,y,x+w,y+h],outline=O)
    jar(d,116,52,13,18,CLAY)
    return im
def rug(kind="kitchen"):
    im=canvas(384,192); d=ImageDraw.Draw(im)
    cols=[BLANKET,SAGE_D,CREAM] if kind=="kitchen" else [SAGE,BLANKET_D,CREAM]
    d.polygon([(96,8),(184,48),(96,88),(8,48)],fill=cols[0],outline=O)
    d.polygon([(96,20),(160,48),(96,76),(32,48)],fill=cols[1],outline=O)
    d.polygon([(96,32),(132,48),(96,64),(60,48)],fill=cols[2],outline=O)
    d.polygon([(96,40),(112,48),(96,56),(80,48)],fill=cols[0])
    for i in range(0,180,12): d.line([(8+i,86),(4+i,92)],fill=CREAM)
    return im
def window(state="day"):
    im=canvas(256,320); d=ImageDraw.Draw(im)
    d.rectangle([26,14,102,146],fill=WOOD_D,outline=O)
    pane = (196,214,196,255) if state=="day" else (AMBER if state=="night_lit" else GLASS_N)
    d.rectangle([34,22,94,138],fill=pane,outline=O)
    if state=="day":
        d.ellipse([70,30,90,50],fill=(255,240,190,255)); d.polygon([(34,138),(60,96),(82,120),(94,104),(94,138)],fill=SAGE)
    elif state=="night_lit":
        glow(im,64,80,58,70); d=ImageDraw.Draw(im)
        d.rectangle([34,22,94,138],fill=(255,196,104,255),outline=O)
        d.ellipse([48,58,62,86],fill=(90,60,40,255))  # silhouette vase/plant
        d.line([(55,58),(44,40)],fill=SAGE_D,width=3); d.line([(55,58),(66,38)],fill=SAGE_D,width=3)
    else:
        for sx,sy in [(44,36),(76,52),(56,84),(84,110)]: d.point((sx,sy),fill=CREAM); d.line([(sx-2,sy),(sx+2,sy)],fill=CREAM)
        d.ellipse([72,28,88,44],fill=CREAM); d.ellipse([78,26,92,42],fill=GLASS_N)
    d.line([(64,22),(64,138)],fill=WOOD_D,width=5); d.line([(34,80),(94,80)],fill=WOOD_D,width=5)
    d.rectangle([18,146,110,156],fill=WOOD_L,outline=O)
    jar(d,84,128,12,16,CLAY); d.ellipse([82,116,98,132],fill=SAGE)
    # curtains
    d.polygon([(26,14),(44,14),(38,96),(26,110)],fill=BLANKET,outline=O)
    d.polygon([(102,14),(84,14),(90,96),(102,110)],fill=BLANKET,outline=O)
    return im
def wall_lamp(on=False,night=False):
    im=canvas(160,224); d=ImageDraw.Draw(im)
    d.rectangle([34,10,46,86],fill=WOOD_D,outline=O)
    d.line([(40,26),(66,34)],fill=IRON,width=4)
    d.polygon([(52,34),(82,34),(76,52),(58,52)],fill=IRON,outline=O)
    d.rectangle([56,52,78,84],fill=AMBER if on else GLASS_D,outline=O)
    if on: flame(d,67,78,0.9)
    d.rectangle([54,84,80,90],fill=IRON,outline=O)
    if night and on:
        glow(im,67,66,52,110)
    return im
def bed(state="made"):
    im=canvas(448,320); d=ImageDraw.Draw(im); shadow(d,110,150,100)
    d.rectangle([18,34,34,128],fill=WOOD_D,outline=O); d.rectangle([18,28,196,44],fill=WOOD,outline=O)
    for x in range(44,190,24): d.rectangle([x,44,x+7,86],fill=WOOD_D,outline=O)
    box(d,24,92,168,34,LINEN,CREAM,(196,182,152,255),dx=20,dy=12)
    bl = BLANKET if state!="night" else BLANKET_D
    if state=="unmade":
        d.polygon([(84,84),(196,84),(212,116),(120,128),(76,112)],fill=bl,outline=O)
        d.polygon([(120,96),(170,92),(186,116),(132,122)],fill=BLANKET_D)
        d.rounded_rectangle([34,70,86,94],8,fill=LINEN,outline=O)
    else:
        d.polygon([(92,80),(196,80),(212,104),(108,116)],fill=bl,outline=O)
        d.polygon([(92,80),(196,80),(200,90),(96,90)],fill=CREAM)
        d.rounded_rectangle([36,72,90,94],8,fill=LINEN,outline=O)
    for lx in (28,188): d.rectangle([lx,126,lx+9,146],fill=WOOD_D,outline=O)
    if state=="night":
        im=nightify(im); glow(im,196,58,46,80); d=ImageDraw.Draw(im)
        d.rectangle([190,44,202,66],fill=AMBER,outline=O); flame(d,196,62,0.7)
    return im
def nightstand(on=False):
    im=canvas(192,256); d=ImageDraw.Draw(im); shadow(d,48,120,40)
    box(d,22,66,52,48,WOOD_L,WOOD,WOOD_D,dx=12,dy=8)
    d.rectangle([30,76,66,94],outline=WOOD_XD,width=2); d.ellipse([45,83,51,89],fill=BRASS)
    book_row(d,30,96,36,16)
    d.rectangle([42,38,54,64],fill=AMBER if on else GLASS_D,outline=O)
    d.polygon([(38,38),(58,38),(54,28),(42,28)],fill=IRON,outline=O)
    if on: flame(d,48,58,0.8); glow(im,48,50,48,100)
    jar(d,64,48,11,15,CLAY)
    return im
def wardrobe(open_=False):
    im=canvas(320,448); d=ImageDraw.Draw(im); shadow(d,78,216,66)
    box(d,26,22,104,188,WOOD_L,WOOD,WOOD_D,dx=16,dy=10); planks(d,26,22,104,188,4,WOOD_D,False)
    d.rectangle([20,14,146,26],fill=WOOD_D,outline=O)
    if open_:
        d.rectangle([34,34,74,200],fill=(40,30,24,255),outline=O)
        for i,cx in enumerate((42,54,66)):
            d.polygon([(cx,44),(cx-7,96),(cx+7,96)],fill=[SAGE,BLANKET,CREAM][i],outline=O)
        d.polygon([(74,34),(102,52),(102,196),(74,200)],fill=WOOD_L,outline=O)
        d.rectangle([84,120,122,150],fill=BLANKET,outline=O)
    else:
        d.line([(78,26),(78,208)],fill=WOOD_XD,width=3)
        for cx in (38,88): d.rectangle([cx,44,cx+32,110],outline=WOOD_XD,width=2); d.rectangle([cx,126,cx+32,192],outline=WOOD_XD,width=2)
        d.ellipse([68,112,76,120],fill=BRASS,outline=O); d.ellipse([80,112,88,120],fill=BRASS,outline=O)
    return im
def dresser():
    im=canvas(320,384); d=ImageDraw.Draw(im); shadow(d,78,184,66)
    d.ellipse([48,12,108,86],fill=(196,208,196,255),outline=WOOD_D,width=5)
    d.line([(60,70),(92,26)],fill=(240,248,240,200),width=5)
    box(d,22,96,112,76,WOOD_L,WOOD,WOOD_D,dx=16,dy=10)
    for yy in (106,132):
        d.rectangle([32,yy,124,yy+20],outline=WOOD_XD,width=2); d.ellipse([73,yy+7,83,yy+13],fill=BRASS)
    jar(d,34,76,11,16,CLAY); d.rectangle([104,80,122,94],fill=SAGE_D,outline=O)
    return im
def trunk(open_=False):
    im=canvas(320,224); d=ImageDraw.Draw(im); shadow(d,78,104,68)
    if open_:
        d.polygon([(24,58),(132,58),(124,14),(32,14)],fill=WOOD_D,outline=O)
        d.polygon([(36,50),(120,50),(114,22),(42,22)],fill=BLANKET_D)
    box(d,22,58,112,42,WOOD_L,WOOD,WOOD_D,dx=16,dy=10)
    if open_:
        d.polygon([(30,58),(126,58),(118,46),(40,46)],fill=SAGE,outline=O)
        d.rectangle([58,38,96,54],fill=CREAM,outline=O)
    else:
        d.pieslice([22,34,134,82],180,360,fill=WOOD,outline=O)
    for cx in (44,104): d.rectangle([cx,52,cx+9,100],fill=IRON,outline=O)
    d.rectangle([70,66,86,84],fill=BRASS,outline=O); d.ellipse([75,71,81,77],fill=IRON)
    return im
def washbasin():
    im=canvas(224,288); d=ImageDraw.Draw(im); shadow(d,56,136,46)
    for lx in (28,78): d.rectangle([lx,78,lx+8,134],fill=WOOD_D,outline=O)
    d.rectangle([24,104,90,112],fill=WOOD,outline=O)
    d.polygon([(18,58),(94,58),(84,84),(28,84)],fill=CREAM,outline=O)
    d.ellipse([24,50,88,66],fill=GLASS_D,outline=O); d.line([(36,57),(64,57)],fill=(230,240,235,180),width=2)
    jar(d,78,24,16,28,CLAY); d.line([(86,24),(96,34)],fill=CLAY,width=4)
    d.rectangle([30,112,52,132],fill=LINEN,outline=O)  # towel
    return im
def desk(candle=True):
    im=canvas(384,288); d=ImageDraw.Draw(im); shadow(d,92,136,82)
    for lx in (26,140): d.rectangle([lx,84,lx+9,132],fill=WOOD_D,outline=O)
    box(d,16,60,144,14,WOOD_L,WOOD,WOOD_D,dx=20,dy=12)
    d.rectangle([104,74,152,104],fill=WOOD,outline=O); d.ellipse([124,86,132,92],fill=BRASS)
    d.polygon([(48,58),(84,50),(118,58),(84,66)],fill=LINEN,outline=O)  # open book/ledger
    d.line([(84,50),(84,66)],fill=STONE_D)
    for yy in (54,58,62): d.line([(56,yy),(78,yy-3)],fill=STONE_D); d.line([(90,yy-3),(110,yy)],fill=STONE_D)
    d.rectangle([126,36,134,58],fill=CREAM,outline=O)
    if candle: flame(d,130,36,0.8); glow(im,130,40,40,80)
    jar(d,34,40,11,16,IRON)
    return im
def shop_counter():
    im=canvas(448,288); d=ImageDraw.Draw(im); shadow(d,110,136,100)
    box(d,16,64,176,64,WOOD_L,WOOD,WOOD_D,dx=24,dy=14); planks(d,16,64,176,64,5,WOOD_D,False)
    d.rectangle([16,64,192,76],fill=WOOD_D,outline=O)
    # scales + goods
    d.line([(150,62),(150,26)],fill=BRASS,width=3); d.line([(126,30),(174,30)],fill=BRASS,width=3)
    for cx in (126,174):
        d.line([(cx,30),(cx-9,46)],fill=BRASS); d.line([(cx,30),(cx+9,46)],fill=BRASS)
        d.arc([cx-11,40,cx+11,56],0,180,fill=BRASS,width=3)
    jar(d,40,40,14,20,CLAY); jar(d,62,44,12,16,SAGE_D)
    d.rectangle([88,46,120,62],fill=SACK,outline=O); d.line([(92,52),(116,52)],fill=WOOD_D)
    return im
def register(open_=False):
    im=canvas(224,224); d=ImageDraw.Draw(im); shadow(d,56,104,44)
    box(d,24,52,64,44,BRASS,(150,112,54,255),(110,82,40,255),dx=12,dy=8)
    d.rectangle([40,24,72,54],fill=BRASS,outline=O)
    d.rectangle([46,30,66,44],fill=CREAM,outline=O)
    for r in range(3):
        for c in range(4): d.ellipse([34+c*13,62+r*10,41+c*13,68+r*10],fill=CREAM,outline=O)
    if open_:
        d.rectangle([28,92,84,104],fill=IRON,outline=O)
        for cx in (38,52,66): d.ellipse([cx,94,cx+10,101],fill=BRASS,outline=O)
    return im
def sacks():
    im=canvas(320,224); d=ImageDraw.Draw(im); shadow(d,78,104,68)
    for (cx,cy,w,h,col) in [(48,104,52,64,SACK),(98,104,58,76,(160,132,92,255)),(74,66,44,44,SACK)]:
        d.polygon([(cx-w//2,cy),(cx-w//2+4,cy-h+14),(cx-8,cy-h),(cx+8,cy-h),(cx+w//2-4,cy-h+14),(cx+w//2,cy)],fill=col,outline=O)
        d.rectangle([cx-9,cy-h-2,cx+9,cy-h+6],fill=WOOD_D,outline=O)
        d.ellipse([cx-12,cy-h+22,cx+12,cy-h+38],outline=WOOD_D,width=2)
    return im
def shop_window_night():
    im=window("night_lit"); d=ImageDraw.Draw(im)
    # goods silhouettes on sill shelf inside glow
    for cx in (42,58,76): jar(d,cx,108,11,18,(96,62,36,255))
    d.rectangle([30,126,98,132],fill=WOOD_XD)
    return im
def hanging_sign():
    im=canvas(256,256); d=ImageDraw.Draw(im)
    d.rectangle([10,14,118,22],fill=WOOD_D,outline=O); d.rectangle([10,14,18,66],fill=WOOD_D,outline=O)
    for cx in (44,92): d.line([(cx,22),(cx,40)],fill=IRON,width=2)
    d.rounded_rectangle([28,40,108,96],6,fill=WOOD,outline=O); planks(d,28,40,80,56,3)
    d.ellipse([54,50,82,78],fill=CREAM,outline=O)  # wheat/loaf emblem, no text
    for i in range(5): d.line([(68,74),(56+i*6,54)],fill=BREAD,width=2)
    return im
def mortar_table():
    im=canvas(320,256); d=ImageDraw.Draw(im); shadow(d,78,120,68)
    for lx in (24,122): d.rectangle([lx,74,lx+9,118],fill=WOOD_D,outline=O)
    box(d,14,52,128,12,WOOD_L,WOOD,WOOD_D,dx=18,dy=10)
    d.polygon([(52,34),(96,34),(88,54),(60,54)],fill=STONE_D,outline=O)
    d.ellipse([52,28,96,42],fill=SAGE_D,outline=O)
    d.line([(88,30),(106,12)],fill=STONE_L,width=6)
    for cx in (28,112,128): jar(d,cx,32,12,18,rng.choice([SAGE_D,GLASS_D,CLAY]))
    for i in range(6): d.ellipse([36+i*5,46,42+i*5,52],fill=SAGE)
    return im
def drying_rack():
    im=canvas(320,320); d=ImageDraw.Draw(im); shadow(d,78,150,62)
    for lx in (24,128): d.rectangle([lx,18,lx+8,148],fill=WOOD_D,outline=O)
    for yy in (34,78,122):
        d.line([(24,yy),(136,yy)],fill=WOOD,width=4)
        for cx in range(40,130,22):
            d.line([(cx,yy),(cx,yy+8)],fill=SACK,width=2)
            for i in range(5):
                x=cx-8+i*4; d.line([(cx,yy+8),(x,yy+34)],fill=SAGE_D,width=2)
                d.ellipse([x-3,yy+20,x+3,yy+32],fill=SAGE if i%2 else SAGE_D)
    return im
def oven(lit=False):
    im=canvas(384,384); d=ImageDraw.Draw(im); shadow(d,92,182,84)
    box(d,20,66,144,110,STONE_L,CLAY,STONE_D); stones(d,21,67,143,109)
    d.pieslice([20,30,164,110],180,360,fill=CLAY,outline=O)
    d.rectangle([76,12,108,44],fill=STONE,outline=O); stones(d,77,13,107,43)
    d.polygon([(52,176),(52,112),(92,92),(132,112),(132,176)],fill=(28,20,16,255),outline=O)
    d.rectangle([36,172,152,184],fill=STONE_D,outline=O)
    if lit:
        glow(im,92,148,62,86); d=ImageDraw.Draw(im); flame(d,74,168,1.4); flame(d,94,172,1.8); flame(d,112,168,1.2)
        d.rectangle([120,150,146,164],fill=BREAD,outline=O)  # loaf at mouth
    else:
        d.ellipse([66,162,120,174],fill=(96,90,84,255))
        d.line([(140,176),(116,120)],fill=WOOD_D,width=4); d.ellipse([104,108,128,124],fill=WOOD_L,outline=O)  # peel
    return im
def forge(lit=False):
    im=canvas(384,320); d=ImageDraw.Draw(im); shadow(d,92,150,84)
    box(d,22,84,140,58,STONE_L,STONE,STONE_D); stones(d,23,85,139,57)
    d.polygon([(44,84),(140,84),(118,52),(66,52)],fill=IRON,outline=O)  # hood
    d.rectangle([82,14,102,54],fill=IRON,outline=O)
    d.ellipse([48,72,136,96],fill=(26,22,20,255),outline=O)
    if lit:
        glow(im,92,84,66,96); d=ImageDraw.Draw(im)
        for cx in range(58,128,10): d.ellipse([cx,78,cx+12,90],fill=FLAME if cx%20 else AMBER)
        flame(d,76,82,1.2); flame(d,100,84,1.5)
        d.line([(120,80),(152,64)],fill=IRON_L,width=4); d.rectangle([146,58,158,66],fill=AMBER,outline=O)  # hot metal
    else:
        for cx in range(56,128,12): d.ellipse([cx,78,cx+13,90],fill=(58,54,52,255),outline=O)
    # bellows
    d.polygon([(140,118),(172,104),(172,132)],fill=BLANKET_D,outline=O); d.line([(142,118),(124,104)],fill=WOOD_D,width=4)
    return im
def anvil():
    im=canvas(256,224); d=ImageDraw.Draw(im); shadow(d,64,104,52)
    d.rectangle([36,76,92,104],fill=WOOD_D,outline=O); planks(d,36,76,56,28,3,WOOD_XD,False)
    d.polygon([(18,44),(78,44),(112,56),(78,64),(78,78),(48,78),(48,64),(24,58)],fill=IRON_L,outline=O)
    d.polygon([(18,44),(78,44),(112,56),(76,52)],fill=(168,170,176,255))
    d.line([(34,48),(84,48)],fill=(230,232,236,255),width=2)
    d.line([(92,78),(108,96)],fill=WOOD_D,width=4); d.rectangle([100,66,116,80],fill=IRON,outline=O)  # hammer
    return im
def weapon_rack():
    im=canvas(320,320); d=ImageDraw.Draw(im); shadow(d,78,150,64)
    d.rectangle([22,24,30,148],fill=WOOD_D,outline=O); d.rectangle([126,24,134,148],fill=WOOD_D,outline=O)
    d.rectangle([18,34,138,44],fill=WOOD,outline=O); d.rectangle([18,126,138,138],fill=WOOD,outline=O)
    for i,cx in enumerate((48,72,96,118)):
        d.line([(cx,118),(cx,52)],fill=IRON_L,width=5)
        d.polygon([(cx-4,54),(cx,38),(cx+4,54)],fill=(190,194,200,255),outline=O)
        d.line([(cx-10,112),(cx+10,112)],fill=BRASS,width=4)
        d.rectangle([cx-3,112,cx+3,128],fill=WOOD_XD,outline=O)
    d.ellipse([34,84,58,116],fill=WOOD,outline=O); d.ellipse([42,94,50,106],fill=IRON_L,outline=O)  # shield, no emblem colour-role
    return im
def glow_overlay():
    im=canvas(384,384); glow(im,96,96,92,120); return im

def night_of(fn,*a,**k):
    im=fn(*a,**k); return nightify(im)

# name, group, variant_of, painter
A=[]
def add(name,group,var,fn): A.append((name,group,var,fn))
add("ENV_AlbaKitchen_StoveUnlit_256","alba_kitchen",None,lambda:stove(False))
add("ENV_AlbaKitchen_StoveLit_256","alba_kitchen","ENV_AlbaKitchen_StoveUnlit_256",lambda:stove(True))
add("ENV_AlbaKitchen_StoveLitNight_256","alba_kitchen_night","ENV_AlbaKitchen_StoveLit_256",lambda:night_of(stove,True))
add("ENV_AlbaKitchen_HearthUnlit_256","alba_kitchen",None,lambda:hearth(False))
add("ENV_AlbaKitchen_HearthLit_256","alba_kitchen","ENV_AlbaKitchen_HearthUnlit_256",lambda:hearth(True))
add("ENV_AlbaKitchen_HearthLitNight_256","alba_kitchen_night","ENV_AlbaKitchen_HearthLit_256",lambda:night_of(hearth,True))
add("ENV_AlbaKitchen_TableSet_256","alba_kitchen",None,lambda:table(True))
add("ENV_AlbaKitchen_TableLampNight_256","alba_kitchen_night","ENV_AlbaKitchen_TableSet_256",lambda:table(True,True))
add("ENV_AlbaKitchen_ChairA_256","alba_kitchen",None,lambda:chair(False))
add("ENV_AlbaKitchen_ChairCushion_256","alba_kitchen","ENV_AlbaKitchen_ChairA_256",lambda:chair(True))
add("ENV_AlbaKitchen_Bench_256","alba_kitchen",None,bench)
add("ENV_AlbaKitchen_CounterSink_256","alba_kitchen",None,lambda:counter("sink"))
add("ENV_AlbaKitchen_CounterPrep_256","alba_kitchen","ENV_AlbaKitchen_CounterSink_256",lambda:counter("prep"))
add("ENV_AlbaKitchen_PantryShelvesFull_256","alba_kitchen",None,lambda:shelves("full","pantry"))
add("ENV_AlbaKitchen_PantryShelvesSparse_256","alba_kitchen","ENV_AlbaKitchen_PantryShelvesFull_256",lambda:shelves("sparse","pantry"))
add("ENV_AlbaKitchen_HangingPots_256","alba_kitchen",None,hanging_pots)
add("ENV_AlbaKitchen_HerbBundle_256","alba_kitchen",None,herb_bundle)
add("ENV_AlbaKitchen_Barrel_256","alba_kitchen",None,lambda:barrel(False))
add("ENV_AlbaKitchen_Crates_256","alba_kitchen",None,crates)
add("ENV_AlbaKitchen_Rug_256","alba_kitchen",None,lambda:rug("kitchen"))
add("ENV_Alba_WindowDay_256","alba_kitchen",None,lambda:window("day"))
add("ENV_Alba_WindowNightLit_256","alba_kitchen_night","ENV_Alba_WindowDay_256",lambda:window("night_lit"))
add("ENV_Alba_WindowNightDark_256","alba_kitchen_night","ENV_Alba_WindowDay_256",lambda:window("night_dark"))
add("ENV_Alba_WallLampOff_256","alba_kitchen",None,lambda:wall_lamp(False))
add("ENV_Alba_WallLampOn_256","alba_kitchen","ENV_Alba_WallLampOff_256",lambda:wall_lamp(True))
add("ENV_Alba_WallLampOnNight_256","alba_kitchen_night","ENV_Alba_WallLampOn_256",lambda:night_of(wall_lamp,True,True))
add("ENV_AlbaBedroom_BedMade_256","alba_bedroom",None,lambda:bed("made"))
add("ENV_AlbaBedroom_BedUnmade_256","alba_bedroom","ENV_AlbaBedroom_BedMade_256",lambda:bed("unmade"))
add("ENV_AlbaBedroom_BedNight_256","alba_bedroom_night","ENV_AlbaBedroom_BedMade_256",lambda:bed("night"))
add("ENV_AlbaBedroom_NightstandLampOff_256","alba_bedroom",None,lambda:nightstand(False))
add("ENV_AlbaBedroom_NightstandLampOnNight_256","alba_bedroom_night","ENV_AlbaBedroom_NightstandLampOff_256",lambda:night_of(nightstand,True))
add("ENV_AlbaBedroom_WardrobeClosed_256","alba_bedroom",None,lambda:wardrobe(False))
add("ENV_AlbaBedroom_WardrobeOpen_256","alba_bedroom","ENV_AlbaBedroom_WardrobeClosed_256",lambda:wardrobe(True))
add("ENV_AlbaBedroom_DresserMirror_256","alba_bedroom",None,dresser)
add("ENV_AlbaBedroom_TrunkClosed_256","alba_bedroom",None,lambda:trunk(False))
add("ENV_AlbaBedroom_TrunkOpen_256","alba_bedroom","ENV_AlbaBedroom_TrunkClosed_256",lambda:trunk(True))
add("ENV_AlbaBedroom_Bookshelf_256","alba_bedroom",None,lambda:shelves("full","books"))
add("ENV_AlbaBedroom_Washbasin_256","alba_bedroom",None,washbasin)
add("ENV_AlbaBedroom_Rug_256","alba_bedroom",None,lambda:rug("bedroom"))
add("ENV_AlbaBedroom_DeskCandleLit_256","alba_bedroom",None,lambda:desk(True))
add("ENV_AlbaBedroom_DeskCandleUnlit_256","alba_bedroom","ENV_AlbaBedroom_DeskCandleLit_256",lambda:desk(False))
add("ENV_BriarfordShop_CounterScales_256","briarford_general",None,shop_counter)
add("ENV_BriarfordShop_ShelvesStocked_256","briarford_general",None,lambda:shelves("full","shop"))
add("ENV_BriarfordShop_ShelvesEmpty_256","briarford_general","ENV_BriarfordShop_ShelvesStocked_256",lambda:shelves("empty","shop"))
add("ENV_BriarfordShop_RegisterClosed_256","briarford_general",None,lambda:register(False))
add("ENV_BriarfordShop_RegisterOpen_256","briarford_general","ENV_BriarfordShop_RegisterClosed_256",lambda:register(True))
add("ENV_BriarfordShop_Sacks_256","briarford_general",None,sacks)
add("ENV_BriarfordShop_WindowNightLit_256","briarford_general_night","ENV_Alba_WindowDay_256",shop_window_night)
add("ENV_BriarfordShop_HangingSign_256","briarford_general",None,hanging_sign)
add("ENV_BriarfordHerb_ShelvesBottles_256","briarford_herb",None,lambda:shelves("full","herb"))
add("ENV_BriarfordHerb_MortarTable_256","briarford_herb",None,mortar_table)
add("ENV_BriarfordHerb_DryingRack_256","briarford_herb",None,drying_rack)
add("ENV_BriarfordBakery_BreadShelfFull_256","briarford_bakery",None,lambda:shelves("full","bread"))
add("ENV_BriarfordBakery_BreadShelfSparse_256","briarford_bakery","ENV_BriarfordBakery_BreadShelfFull_256",lambda:shelves("sparse","bread"))
add("ENV_BriarfordBakery_OvenUnlit_256","briarford_bakery",None,lambda:oven(False))
add("ENV_BriarfordBakery_OvenLit_256","briarford_bakery","ENV_BriarfordBakery_OvenUnlit_256",lambda:oven(True))
add("ENV_BriarfordBakery_OvenLitNight_256","briarford_bakery_night","ENV_BriarfordBakery_OvenLit_256",lambda:night_of(oven,True))
add("ENV_BriarfordSmith_ForgeUnlit_256","briarford_smith",None,lambda:forge(False))
add("ENV_BriarfordSmith_ForgeLit_256","briarford_smith","ENV_BriarfordSmith_ForgeUnlit_256",lambda:forge(True))
add("ENV_BriarfordSmith_ForgeLitNight_256","briarford_smith_night","ENV_BriarfordSmith_ForgeLit_256",lambda:night_of(forge,True))
add("ENV_BriarfordSmith_Anvil_256","briarford_smith",None,anvil)
add("ENV_BriarfordSmith_WeaponRack_256","briarford_smith",None,weapon_rack)
add("ENV_BriarfordSmith_QuenchBarrel_256","briarford_smith","ENV_AlbaKitchen_Barrel_256",lambda:barrel(True))
add("ENV_Interior_GlowWarmOverlay_256","night_overlay",None,glow_overlay)

manifest=[]; imgs={}
for name,group,var,fn in A:
    rng.seed(hash(name)%99999)
    im=finish(fn()); path=os.path.join(SPR,name+".png"); im.save(path); imgs[name]=im
    bbox=im.getchannel("A").getbbox()
    wall = any(k in name for k in ("Window","WallLamp","Hanging"))
    manifest.append(dict(file="sprites/"+name+".png",name=name,group=group,variant_of=var,
        status="candidate",ppu=256,width_px=im.width,height_px=im.height,
        world_w=round(im.width/256,3),world_h=round(im.height/256,3),
        pivot=[0.5,0.5] if wall else [0.5,0.04],pivot_note="centre (wall-hung)" if wall else "foot-centre",
        alpha_bbox=list(bbox),sort="foot-Y" if not wall else "wall layer"))

# contact sheets (dark + light)
def sheet(bg,fg,fname):
    cols=8; cellw,cellh=300,330; rows=math.ceil(len(A)/cols)
    sh=Image.new("RGB",(cols*cellw,rows*cellh+64),bg); d=ImageDraw.Draw(sh)
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",17); big=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30)
    except: font=big=ImageFont.load_default()
    d.text((18,14),f"Eclipsia Ch1 INTERIORS/NIGHT candidate set — {len(A)} sprites, 256 PPU (not final)",fill=fg,font=big)
    for i,(name,group,var,_) in enumerate(A):
        x,y=(i%cols)*cellw,64+(i//cols)*cellh
        d.rectangle([x+4,y+4,x+cellw-4,y+cellh-4],outline=(120,110,96))
        im=imgs[name].copy(); im.thumbnail((cellw-24,cellh-58),Image.NEAREST)
        sh.paste(im,(x+(cellw-im.width)//2,y+8+(cellh-58-im.height)//2),im)
        label=name.replace("ENV_","").replace("_256","")
        d.text((x+10,y+cellh-46),label[:38],fill=fg,font=font)
        d.text((x+10,y+cellh-24),f"{imgs[name].width}x{imgs[name].height} {group}",fill=fg,font=font)
    sh.save(os.path.join(OUT,fname)); return fname
sheet((26,30,34),(238,230,210),"contact-sheet.png")
sheet((244,240,230),(40,32,26),"contact-sheet-light.png")

# QC
def stats(im):
    px=list(im.getdata()); opaque=[p for p in px if p[3]>10]
    lum=sum(0.299*p[0]+0.587*p[1]+0.114*p[2] for p in opaque)/max(1,len(opaque))
    purple=sum(1 for r,g,b,a in opaque if b>90 and r>70 and g<min(r,b)-25)
    satred=sum(1 for r,g,b,a in opaque if r>180 and g<70 and b<70)
    navy=sum(1 for r,g,b,a in opaque if b>80 and b>r+35 and g<90)
    return dict(opaque_px=len(opaque),mean_lum=round(lum,1),unique_colours=len(set(opaque)),
                purple_px=purple,saturated_red_px=satred,navy_px=navy)
qc={m["name"]:stats(imgs[m["name"]]) for m in manifest}
pairs=[("ENV_AlbaKitchen_StoveLit_256","ENV_AlbaKitchen_StoveLitNight_256"),
       ("ENV_AlbaKitchen_HearthLit_256","ENV_AlbaKitchen_HearthLitNight_256"),
       ("ENV_AlbaBedroom_BedMade_256","ENV_AlbaBedroom_BedNight_256"),
       ("ENV_BriarfordBakery_OvenLit_256","ENV_BriarfordBakery_OvenLitNight_256"),
       ("ENV_BriarfordSmith_ForgeLit_256","ENV_BriarfordSmith_ForgeLitNight_256")]
night_checks={f"{a}->{b}": qc[b]["mean_lum"]<qc[a]["mean_lum"] for a,b in pairs}
groups={}
for m in manifest: groups[m["group"]]=groups.get(m["group"],0)+1
doc=dict(set="ch1-interiors-256",status="candidate — NOT final, independent QC/playtest pending",
  ppu=256,authoring="pure 2D, half-res pixel grid upscaled NEAREST x2; no 3D/render",
  palette_rules="white crystal n/a (none used); no purple corruption; saturated red avoided (flame orange/amber only); navy church avoided (night = desaturated slate-teal + warm light)",
  count=len(manifest),groups=groups,variants=sum(1 for m in manifest if m["variant_of"]),
  night_darker_than_day=night_checks,assets=manifest,qc=qc)
json.dump(doc,open(os.path.join(OUT,"manifest.json"),"w"),indent=1)
lines=[f"# Ch1 Interiors/Night — candidate set ({len(manifest)} sprites, 256 PPU)","",
 "Status: **candidate, not final** — needs independent consistency QC + in-engine sorting/collision/playtest before any final/Final Assets claim. No level/code files edited.","",
 f"Groups: {groups}. Variants/states (not new base assets): {doc['variants']}.","",
 "Palette: no purple (corruption), no saturated red (danger; flame is orange/amber), no navy (church), no white crystal used. Night = slate-teal darkening + warm lamp/hearth/window light; separate warm-glow overlay included for engine-side light (additive, point-sampled).","",
 "| file | group | variant of | px | world units | pivot |","|---|---|---|---|---|---|"]
for m in manifest:
    lines.append(f"| {m['file']} | {m['group']} | {m['variant_of'] or '—'} | {m['width_px']}x{m['height_px']} | {m['world_w']}x{m['world_h']} | {m['pivot_note']} {m['pivot']} |")
lines+=["","QC: see manifest.json `qc` + `night_darker_than_day`. Contact sheets: contact-sheet.png (dark), contact-sheet-light.png (light/white presentation check).",
 "Integration notes: import Point/no-filter, 256 PPU, foot-centre pivot + foot-Y sorting for floor props, wall layer for window/lamp/hanging items; stove/hearth/oven/forge lit/unlit and lamp/window states are swap variants of one asset each."]
open(os.path.join(OUT,"manifest.md"),"w").write("\n".join(lines)+"\n")
print(len(manifest),groups,"variants",doc["variants"])
print("night_darker",night_checks)
print("purple_total",sum(v["purple_px"] for v in qc.values()),"satred",sum(v["saturated_red_px"] for v in qc.values()),"navy",sum(v["navy_px"] for v in qc.values()))
print("empty",[k for k,v in qc.items() if v["opaque_px"]<200])
