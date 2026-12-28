#!/usr/bin/env python3
"""Eclipsia Ch1 West environment production-candidate set (no characters).
Hand-authored pixel shapes at 1x, PPU48, limited ramps, 1px dark-plum outline,
locked light above/front-left (left faces lighter, right faces darker).
SPEC E-01..E-14 alignment in manifest. PIL is packer/authoring canvas only;
every pixel is a flat ramp colour (no gradients/AA/semi-alpha in sprites).
"""
import json, math, os, random, hashlib, shutil
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.expanduser("~/workspace/your_files/ch1-environment-production")
UNITY = os.path.expanduser("~/workspace/Eclipsia/Assets/Presentation/Production/Environment")
os.makedirs(OUT, exist_ok=True)

def C(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,)
OUTLINE=C("#1A0F24")
# ramps: highlight, light, mid, shade, deep
STONE=[C(x) for x in ("#E8D9BC","#D3BC96","#B79B74","#93765A","#6E5744")]
MARBLE=[C(x) for x in ("#FFFFFF","#F4EFE2","#E3DAC8","#C4B9A2","#9A8F7A")]
GRASS=[C(x) for x in ("#9AA873","#7E8F5C","#65784A","#4E6039","#39492B")]  # QC: desaturated reclaim green
DIRT=[C(x) for x in ("#D8B98C","#BE9A6C","#A07C52","#7E5F3E","#5D4530")]
WOOD=[C(x) for x in ("#D2A878","#B98A5A","#966B42","#744E30","#513622")]
DARKWOOD=[C(x) for x in ("#A87C52","#86603E","#67472E","#4A3222","#332216")]
PLASTER=[C(x) for x in ("#E4D3AC","#D3BC90","#BCA075","#9A7F58","#77603F")]  # QC: weathered, darker
TERRA=[C(x) for x in ("#B98A74","#9A6A54","#7E5242","#5E3B30","#422820")]  # QC: muted roof, no red-signal dilution
THATCH=[C(x) for x in ("#D8BE8A","#BEA26C","#9E8452","#7C653C","#5A482A")]
SLATE=[C(x) for x in ("#8A9BAE","#68798E","#4E5E72","#39485C","#283444")]
NAVY=[C(x) for x in ("#3A4A86","#2A3868","#1E2A5A","#16204A","#101736")]
RED=C("#C1272D"); RED_D=C("#8F1E28")
GOLD=[C(x) for x in ("#FFE29A","#F2C14E","#D9A441","#A9782E","#7A5620")]
CORR=[C(x) for x in ("#9A7FAE","#6E4A8A","#4E3066","#331E47","#1E122E")]  # QC: desaturated black-violet, magenta only as thin edge
CORR_CORE=C("#120A1C")
CRYSTAL=[C(x) for x in ("#FFFFFF","#F4F1FA","#E2DCF2","#C6BEE2","#9E94C4")]
GREY=[C(x) for x in ("#CFC8BC","#B2AA9C","#918978","#6F6759","#4E483E")]
STEEL=[C(x) for x in ("#D8DEE6","#B4BECB","#8B97A8","#626E7E","#424C5A")]
CREAM=C("#F7EFDA"); SAGE=[C(x) for x in ("#A9B48E","#8B9A72","#6E7E58","#546344","#3E4A32")]

def img(w,h): 
    im=Image.new("RGBA",(w,h),(0,0,0,0)); return im,ImageDraw.Draw(im)
def poly(d,pts,fill,ol=OUTLINE):
    d.polygon(pts,fill=fill)
    if ol: d.line(pts+[pts[0]],fill=ol,width=1)
def line(d,pts,fill,w=1): d.line(pts,fill=fill,width=w)
def rect(d,box,fill,ol=OUTLINE):
    d.rectangle(box,fill=fill)
    if ol: d.rectangle(box,outline=ol,width=1)
def ellipse(d,box,fill,ol=OUTLINE):
    d.ellipse(box,fill=fill)
    if ol: d.ellipse(box,outline=ol,width=1)
def diamond_pts(cx,cy,a,b=None):
    b=a//2 if b is None else b
    return [(cx,cy-b),(cx+a,cy),(cx,cy+b),(cx-a,cy)]
def iso_box(d,cx,fy,a,h,left,right,top,b=None):
    """Box: footprint diamond centre (cx,fy), half-width a, wall height h."""
    b=a//2 if b is None else b
    T,R,B,L=diamond_pts(cx,fy,a,b)
    Tu=(T[0],T[1]-h); Ru=(R[0],R[1]-h); Bu=(B[0],B[1]-h); Lu=(L[0],L[1]-h)
    poly(d,[L,B,Bu,Lu],left); poly(d,[B,R,Ru,Bu],right); poly(d,[Tu,Ru,Bu,Lu],top)
    return Tu,Ru,Bu,Lu
def blob(d,cx,cy,rx,ry,fill,ol=OUTLINE):
    ellipse(d,[cx-rx,cy-ry,cx+rx,cy+ry],fill,ol)
def cluster(d,cx,cy,r,ramp,rng,n=9):
    # canopy/bush: dark silhouette blobs, mid, then top-left highlights
    pts=[]
    for i in range(n):
        ang=i/n*math.tau; rr=r*(0.55+0.35*rng.random())
        pts.append((cx+math.cos(ang)*rr*0.95,cy+math.sin(ang)*rr*0.62,rr*0.52))
    pts.append((cx,cy,r*0.72))
    for x,y,rr in pts: blob(d,x,y,rr,rr*0.78,ramp[4])            # deep underside (volume)
    for x,y,rr in pts: blob(d,x-1,y-3,rr*0.9,rr*0.68,ramp[3],None)
    for x,y,rr in pts: blob(d,x-3,y-6,rr*0.78,rr*0.56,ramp[2],None)
    for x,y,rr in pts[:7]: blob(d,x-rr*0.35,y-rr*0.55,rr*0.45,rr*0.3,ramp[1],None)
    for x,y,rr in pts[:4]: blob(d,x-rr*0.45,y-rr*0.7,rr*0.22,rr*0.14,ramp[0],None)
    for _ in range(14):
        x=cx+rng.uniform(-r,r)*0.8; y=cy+rng.uniform(-r,r)*0.45
        d.point((x,y),fill=ramp[0]); d.point((x+1,y),fill=ramp[0])
def blades(d,cx,cy,ramp,rng,n=9,spread=16,h=14):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); hh=h*rng.uniform(0.6,1.15); lean=rng.uniform(-4,4)
        poly(d,[(x-2,cy),(x+2,cy),(x+lean,cy-hh)],ramp[rng.choice((1,2,2,3))],None)
def cracks(d,cx,cy,ramp,rng,n=3,spread=26):
    for _ in range(n):
        x,y=cx+rng.uniform(-spread,spread),cy+rng.uniform(-8,8); pts=[(x,y)]
        for s in range(3):
            x+=rng.uniform(-9,9); y+=rng.uniform(-3,4); pts.append((x,y))
        line(d,pts,ramp[4],1)
def speckles(d,mask_pts,ramp,rng,n=40):
    # scatter inside diamond (cx,cy,a,b)
    cx,cy,a,b=mask_pts
    for _ in range(n):
        while True:
            x=rng.uniform(cx-a+4,cx+a-4); y=rng.uniform(cy-b+3,cy+b-3)
            if abs(x-cx)/a+abs(y-cy)/b<0.92: break
        c=rng.choice(ramp); d.rectangle([x,y,x+rng.choice((1,2,2,3)),y],fill=c)

# ---------------- TILES 96x48 ----------------
def tile_base(base):
    im,d=img(96,48); poly(d,diamond_pts(48,24,47,23),base,None); return im,d
def tile_stone(seed=1):
    rng=random.Random(seed); im,d=tile_base(STONE[2])
    # flagstone slabs: iso seams
    for off in (-24,0,24):
        line(d,[(48+off-23,24-11),(48+off,24),(48+off-23,24+11)],STONE[4])
        line(d,[(48+off,24),(48+off+23,24-11)],STONE[3])
    poly(d,[(48,2),(70,13),(48,24),(26,13)],STONE[1],None)
    poly(d,[(26,13),(48,24),(26,35),(4,24)],STONE[2],None)
    poly(d,[(70,13),(92,24),(70,35),(48,24)],STONE[3],None)
    poly(d,[(48,24),(70,35),(48,46),(26,35)],STONE[2],None)
    speckles(d,(48,24,44,21),STONE,rng,46); cracks(d,48,24,STONE,rng,3)
    blades(d,20,30,GRASS,rng,4,6,7); blades(d,76,20,GRASS,rng,3,5,6)
    return im
def tile_grass(seed=2):
    rng=random.Random(seed); im,d=tile_base(GRASS[2])
    poly(d,[(48,3),(84,20),(48,38),(12,20)],GRASS[1],None)
    poly(d,[(20,32),(48,45),(76,32),(48,24)],GRASS[3],None)
    speckles(d,(48,24,44,21),GRASS,rng,70)
    for x,y in ((24,22),(40,32),(62,18),(72,30),(48,14)): blades(d,x,y,GRASS,rng,5,7,8)
    for x,y in ((34,18),(66,34)): d.rectangle([x,y,x+1,y+1],fill=CREAM)
    return im
def tile_dirt(seed=3):
    rng=random.Random(seed); im,d=tile_base(DIRT[2])
    poly(d,[(48,4),(80,20),(48,36),(16,20)],DIRT[1],None)
    poly(d,[(24,34),(48,45),(72,34),(48,26)],DIRT[3],None)
    speckles(d,(48,24,44,21),DIRT,rng,60); cracks(d,48,22,DIRT,rng,2,20)
    for x,y in ((30,28),(58,16),(70,30)):
        blob(d,x,y,4,2,GREY[2]); d.point((x-1,y-1),fill=GREY[0])
    blades(d,18,24,GRASS,rng,3,5,6)
    return im
def tile_sanctuary(seed=4):
    # QC: weathered marble one step down so road is brightest ground; gold inlay ONLY on _b (sparing)
    rng=random.Random(seed); im,d=tile_base(MARBLE[3])
    poly(d,[(48,2),(70,13),(48,24),(26,13)],MARBLE[2],None)
    poly(d,[(26,13),(48,24),(26,35),(4,24)],MARBLE[3],None)
    poly(d,[(70,13),(92,24),(70,35),(48,24)],C("#B4A88F"),None)
    poly(d,[(48,24),(70,35),(48,46),(26,35)],MARBLE[3],None)
    for off in (-24,0,24):
        line(d,[(48+off-23,24-11),(48+off,24),(48+off-23,24+11)],MARBLE[4])
    if seed>50:  # _b variant carries the single sparing inlay
        pts=diamond_pts(48,24,18,9); line(d,pts+[pts[0]],GOLD[3])
    speckles(d,(48,24,44,21),MARBLE[2:4],rng,22); cracks(d,48,24,MARBLE,rng,1,18)
    return im

def tile_crater(seed=5):
    rng=random.Random(seed); im,d=tile_base(DIRT[3])
    poly(d,diamond_pts(48,24,38,18),DIRT[4],None)
    poly(d,diamond_pts(48,24,27,13),C("#4A3828"),None)
    poly(d,diamond_pts(48,25,16,8),C("#382A20"),None)
    # rim highlight top-left, shade bottom-right
    line(d,[(10,24),(48,5),(86,24)],STONE[1]); line(d,[(10,24),(48,43),(86,24)],STONE[4])
    speckles(d,(48,24,42,20),DIRT+STONE[2:],rng,55); cracks(d,48,24,DIRT,rng,4,30)
    for x,y in ((22,18),(74,30),(64,14)): blob(d,x,y,5,3,STONE[3])
    return im
def tile_road(seed=6):
    # QC E-02: brightest ground tile (above sanctuary/stone/dirt) = guidance by value, greyscale-safe
    rng=random.Random(seed); im,d=tile_base(C("#EFE0BE"))
    poly(d,[(48,2),(72,14),(48,26),(24,14)],C("#F7ECD2"),None)
    poly(d,[(24,14),(48,26),(24,38),(2,24)],C("#EFE0BE"),None)
    poly(d,[(72,14),(94,24),(72,38),(48,26)],C("#DEC9A0"),None)
    poly(d,[(48,26),(72,38),(48,46),(24,38)],C("#EFE0BE"),None)
    # worn pale centre band along travel axis + slab seams breaking the diagonal split
    poly(d,[(14,31),(48,14),(82,31),(48,40)],C("#FBF3DE"),None)
    for off in (-24,0,24):
        line(d,[(48+off-23,24-11),(48+off,24),(48+off-23,24+11)],STONE[3])
    speckles(d,(48,24,44,21),[C("#F7ECD2"),C("#EFE0BE"),STONE[1],STONE[2]],rng,30)
    cracks(d,60,28,STONE,rng,1,14)
    blades(d,14,28,GRASS,rng,3,4,6); blades(d,84,22,GRASS,rng,3,4,6)
    return im

def tile_plaza(seed=7):
    rng=random.Random(seed); im,d=tile_base(STONE[1])
    poly(d,diamond_pts(48,24,34,17),PLASTER[2],None)
    poly(d,diamond_pts(48,24,22,11),STONE[1],None)
    pts=diamond_pts(48,24,34,17); line(d,pts+[pts[0]],STONE[3])
    pts=diamond_pts(48,24,12,6); line(d,pts+[pts[0]],STONE[3])  # QC: no red accent in plaza
    speckles(d,(48,24,44,21),STONE[:4]+PLASTER[1:3],rng,40)
    return im
def tile_graves(seed=8):
    rng=random.Random(seed); im,d=tile_base(GRASS[3])
    poly(d,[(48,4),(80,20),(48,36),(16,20)],GRASS[2],None)
    poly(d,diamond_pts(48,26,26,12),DIRT[3],None)  # worn earth patch
    speckles(d,(48,24,44,21),GRASS[1:]+DIRT[2:],rng,55)
    for x,y in ((22,20),(74,26),(40,36)): blades(d,x,y,GRASS,rng,4,6,7)
    for x,y in ((30,16),(68,34)): d.rectangle([x,y,x+1,y+1],fill=CREAM)
    return im
def tile_corruption(seed=9):
    rng=random.Random(seed); im,d=tile_base(CORR[4])
    poly(d,diamond_pts(48,24,36,17),CORR[3],None)
    poly(d,diamond_pts(44,23,22,10),CORR_CORE,None)
    # organic tendrils + magenta cracks (irregular, not telegraph geometry)
    for pts in ([(14,28),(30,24),(44,26)],[(82,20),(64,23),(52,21)],[(48,42),(46,32),(50,26)]):
        line(d,pts,CORR[1]); line(d,[(x,y+1) for x,y in pts],CORR[2])
    speckles(d,(48,24,44,21),CORR[2:],rng,30)
    for x,y in ((36,20),(58,28),(48,16)): blob(d,x,y,3,2,CORR[2],None); d.point((x-1,y-1),fill=CORR[0])
    return im
def tile_field(seed=10):
    rng=random.Random(seed); im,d=tile_base(GRASS[2])
    # crop rows along iso axis
    for i,off in enumerate((-30,-18,-6,6,18,30)):
        y0=24+off//2
        line(d,[(48+off-22,y0-11),(48+off+22,y0+11)],DIRT[2],3)
        for t in range(5):
            x=48+off-16+t*8; y=y0-8+t*4
            blades(d,x,y,[THATCH[1],THATCH[2],GRASS[1],GRASS[2],GRASS[3]],rng,3,3,8)
    speckles(d,(48,24,44,21),GRASS,rng,26)
    return im

# ---------------- PROPS ----------------
def prop_column(broken=False):
    H=128 if broken else 192; fy=H-24; im,d=img(96,H)
    iso_box(d,48,fy,30,10,MARBLE[2],MARBLE[3],MARBLE[1])          # plinth
    iso_box(d,48,fy-10,22,8,MARBLE[1],MARBLE[3],MARBLE[0])        # base mould
    top=fy-18-(52 if broken else 118)
    # shaft: left light / centre / right shade vertical bands
    rect(d,[34,top,47,fy-18],MARBLE[1],None); rect(d,[48,top,56,fy-18],MARBLE[2],None)
    rect(d,[57,top,62,fy-18],MARBLE[3],None)
    line(d,[(34,top),(34,fy-18)],OUTLINE); line(d,[(62,top),(62,fy-18)],OUTLINE)
    for x in (40,48,55): line(d,[(x,top+4),(x,fy-22)],MARBLE[3])  # fluting
    if broken:
        poly(d,[(34,top+8),(42,top),(50,top+6),(58,top-2),(62,top+8),(62,top+12),(34,top+12)],MARBLE[0])
        cracks(d,48,top+30,MARBLE,random.Random(3),2,10)
    else:
        iso_box(d,48,top+14,24,10,MARBLE[1],MARBLE[3],MARBLE[0])  # capital
        rect(d,[30,top-2,66,top+4],MARBLE[1]); rect(d,[30,top-2,48,top+4],MARBLE[0],None)
        line(d,[(30,top+4),(66,top+4)],GOLD[2])                   # thin gold trim
    # vines reclaiming
    rng=random.Random(7)
    for x,y in ((34,fy-42),(62,fy-78) if not broken else (34,fy-36)):
        cluster(d,x,y,13,GRASS,rng,7)  # readable vine masses, not dots
    return im
def prop_banner(torn=False):
    im,d=img(96,184); fy=168
    iso_box(d,48,fy,20,8,STONE[2],STONE[3],STONE[1])
    rect(d,[45,14,50,fy-6],DARKWOOD[2]); rect(d,[45,14,47,fy-6],DARKWOOD[1],None)
    blob(d,48,11,5,5,GOLD[1])
    rect(d,[22,20,74,25],DARKWOOD[2])
    if not torn:
        bot=118
        for i,x in enumerate(range(26,70,11)):
            rect(d,[x,25,x+10,bot],NAVY[1] if i%2==0 else NAVY[2],None)
        rect(d,[26,25,69,bot],None,OUTLINE)
        poly(d,[(26,bot),(48,bot+22),(69,bot)],NAVY[2])
        poly(d,[(26,bot),(48,bot+22),(48,bot)],NAVY[1],None)
        rect(d,[43,44,52,92],RED,None); rect(d,[32,60,63,69],RED,None)
        rect(d,[43,44,46,92],C("#D94A50"),None)
        line(d,[(26,bot),(69,bot)],GOLD[2])
    else:
        # QC: torn reads at 50%/25% - lower-right third gone, diagonal rip, hole, frayed strips
        cloth=[(26,25),(69,25),(69,72),(58,88),(62,104),(50,96),(44,116),(36,98),(26,108)]
        poly(d,cloth,NAVY[2])
        for x in (26,37,48,59): line(d,[(x,25),(x,86 if x>48 else 104)],NAVY[1],3)
        rect(d,[43,44,52,84],RED,None); rect(d,[32,60,63,69],RED,None)  # cross chipped by rip
        poly(d,[(52,78),(63,72),(58,88),(50,96)],NAVY[3],None)
        # hole through cloth (transparent) upper-left of cross arm
        hole=[(33,36),(41,39),(38,48),(31,45)]
        hd=ImageDraw.Draw(im); hd.polygon(hole,fill=(0,0,0,0))
        line(d,hole+[hole[0]],NAVY[4])
        for x,y0,y1 in ((30,104,124),(40,110,132),(55,98,118)):  # hanging fray strips
            poly(d,[(x,y0),(x+5,y0),(x+2,y1)],NAVY[2])
        line(d,[(26,108),(36,98),(44,116)],GOLD[3])  # broken trim remnant
    return im

def wheel(d,cx,cy,r):
    ellipse(d,[cx-r,cy-r,cx+r,cy+r],DARKWOOD[3]); ellipse(d,[cx-r+4,cy-r+4,cx+r-4,cy+r-4],WOOD[3],None)
    for ang in (0,60,120):
        dx,dy=math.cos(math.radians(ang))*(r-4),math.sin(math.radians(ang))*(r-4)
        line(d,[(cx-dx,cy-dy),(cx+dx,cy+dy)],WOOD[1],2)
    blob(d,cx,cy,4,4,STEEL[2])
def prop_wagon():
    # QC E-07: long military bed, stake rails, big spoked wheels, shield+spear shafts, low cargo
    im,d=img(192,128); fy=104
    line(d,[(152,78),(182,92)],DARKWOOD[2],4); line(d,[(148,90),(176,106)],DARKWOOD[3],4)  # shafts
    line(d,[(176,92),(182,106)],DARKWOOD[2],4)  # yoke bar
    iso_box(d,88,fy-20,76,26,WOOD[2],WOOD[3],WOOD[1],b=32)          # long bed
    for i in range(3):  # horizontal side planks (left light / right shade)
        y=fy-40+i*9
        line(d,[(16,y+10),(88,y+30)],WOOD[4],2); line(d,[(88,y+30),(160,y+10)],WOOD[4],2)
    for x in range(28,156,16):  # vertical stake rails above bed rim
        ytop=fy-62+abs(x-88)//5
        line(d,[(x,ytop+16),(x,ytop-8)],DARKWOOD[2],4); d.point((x,ytop-9),fill=DARKWOOD[1])
    line(d,[(24,fy-56),(88,fy-40)],DARKWOOD[3],3); line(d,[(88,fy-40),(152,fy-56)],DARKWOOD[3],3)  # rail top
    # low cargo only: one crate, barrel, rolled canvas (no crate tower)
    iso_box(d,56,fy-42,20,12,WOOD[1],WOOD[3],WOOD[0],b=10)
    blob(d,104,fy-52,13,11,DARKWOOD[1]); ellipse(d,[92,fy-62,116,fy-42],None,DARKWOOD[3])
    line(d,[(92,fy-52),(116,fy-52)],STEEL[3],2)
    poly(d,[(122,fy-58),(146,fy-50),(146,fy-42),(122,fy-50)],SAGE[2])  # canvas roll
    line(d,[(122,fy-58),(146,fy-50)],SAGE[1],3)
    # round shield hung on right face (steel, no heraldic colours) + spear shafts upright
    ellipse(d,[62,56,92,86],STEEL[2]); ellipse(d,[68,62,86,80],STEEL[3],None); blob(d,77,71,5,5,STEEL[1])
    for x in (40,48):
        line(d,[(x,fy-44),(x-6,18)],DARKWOOD[2],3); poly(d,[(x-10,20),(x-6,6),(x-2,20)],STEEL[1])
    wheel(d,48,94,26); wheel(d,132,96,22)  # big wheels overlap bed = wagon read
    return im

def prop_tree(dead=False):
    im,d=img(128,192); fy=168; rng=random.Random(11 if dead else 12)
    # roots
    for dx in (-22,-10,12,24): poly(d,[(64,fy-8),(64+dx,fy+8),(64+dx//2,fy-2)],DARKWOOD[3] if not dead else GREY[3])
    # trunk tapered, left light
    poly(d,[(54,fy),(60,92),(68,92),(76,fy)],GREY[2] if dead else DARKWOOD[2])
    poly(d,[(54,fy),(60,92),(64,92),(64,fy)],GREY[1] if dead else DARKWOOD[1],None)
    if dead:
        branches=[[(64,100),(34,58),(22,30)],[(64,92),(92,52),(108,26)],[(64,110),(28,88),(12,84)],
                  [(64,104),(100,84),(118,78)],[(64,92),(64,44),(58,18)],[(40,66),(26,44)],[(88,62),(104,44)]]
        for pts in branches:
            line(d,pts,GREY[3],5); line(d,[(x-1,y) for x,y in pts],GREY[1],2)
        cracks(d,64,140,GREY,rng,2,6)
    else:
        for pts in ([(64,104),(40,72)],[(64,100),(90,68)],[(64,96),(64,58)]):
            line(d,pts,DARKWOOD[3],6)
        cluster(d,64,56,44,GRASS,rng,11); cluster(d,36,82,23,GRASS,rng,8); cluster(d,92,80,23,GRASS,rng,8)
        cluster(d,52,38,24,GRASS,rng,7)  # top-left light mass = volume, not flat blob
        for x,y in ((44,52),(78,40)): d.rectangle([x,y,x+1,y+1],fill=SAGE[0])  # restrained, no gold fruit
    return im
def prop_bush():
    im,d=img(96,128); rng=random.Random(21)
    cluster(d,48,88,34,GRASS,rng,10); cluster(d,28,100,18,GRASS,rng,7); cluster(d,70,100,18,GRASS,rng,7)
    for x,y in ((36,78),(58,70),(66,92),(30,96)): d.rectangle([x,y,x+2,y+2],fill=CREAM)
    blades(d,48,116,GRASS,rng,7,26,9)
    return im
def prop_tuft():
    im,d=img(96,128); rng=random.Random(22)
    blades(d,48,114,GRASS,rng,15,26,34); blades(d,34,116,GRASS,rng,8,14,22); blades(d,64,116,GRASS,rng,8,14,24)
    for x,y in ((40,92),(58,86)): d.rectangle([x,y,x+2,y+2],fill=CREAM); line(d,[(x+1,y+2),(x+1,112)],GRASS[3])
    return im
def prop_rubble():
    im,d=img(96,128); rng=random.Random(23)
    # QC: no baked ground diamond (sorting)
    iso_box(d,36,104,20,16,STONE[2],STONE[3],STONE[1],b=10)
    iso_box(d,62,108,24,12,MARBLE[2],MARBLE[3],MARBLE[1],b=12)
    iso_box(d,50,92,16,20,STONE[1],STONE[3],STONE[0],b=8)
    poly(d,[(18,112),(30,100),(38,112)],STONE[3]); poly(d,[(66,116),(80,104),(86,116)],STONE[2])
    cracks(d,50,96,STONE,rng,3,16); blades(d,26,114,GRASS,rng,4,8,8); blades(d,74,112,GRASS,rng,3,7,7)
    return im
def prop_grave():
    im,d=img(96,128); rng=random.Random(24)
    blob(d,48,110,26,7,DIRT[2]); blob(d,48,108,18,5,DIRT[1],None)  # low mound only, no baked diamond
    # headstone slab with side face + rounded top
    poly(d,[(58,52),(66,58),(66,102),(58,108)],GREY[3])              # side
    poly(d,[(34,108),(34,58),(40,46),(52,46),(58,58),(58,108)],GREY[1])
    poly(d,[(34,108),(34,58),(40,46),(46,46),(46,108)],GREY[0],None)
    line(d,[(46,60),(46,84)],GREY[3],3); line(d,[(39,68),(53,68)],GREY[3],3)  # carved cross
    cracks(d,46,92,GREY,rng,1,8); cluster(d,36,100,10,GRASS,rng,6)
    for x,y in ((62,112),(70,108),(28,114)): d.rectangle([x,y,x+2,y+2],fill=CREAM)
    blades(d,64,116,GRASS,rng,5,12,9)
    return im
def house(wall,roof,trim,style):
    im,d=img(192,192); cx=96
    a,b,h,fy={"briarford":(76,36,70,146),"millow":(80,38,60,144),"veywatch":(66,32,76,146)}[style]  # silhouette differs, not recolour
    Tu,Ru,Bu,Lu=iso_box(d,cx,fy,a,h,wall[1],wall[2],wall[0],b=b)
    poly(d,[(cx-a,fy),(cx,fy+b),(cx,fy+b-12),(cx-a,fy-12)],GREY[2])       # stone foundation
    poly(d,[(cx,fy+b),(cx+a,fy),(cx+a,fy-12),(cx,fy+b-12)],GREY[3])
    cracks(d,cx-30,fy-30,wall,random.Random(17),2,14)                    # weathering
    # timber / stone courses
    if style=="briarford":
        # beams on both faces
        for fx in (26,52):
            line(d,[(cx-fx,fy-fx//2),(cx-fx,fy-fx//2-h)],trim[3],3)
            line(d,[(cx+fx,fy-fx//2),(cx+fx,fy-fx//2-h)],trim[3],3)
        line(d,[(cx-a,fy-h),(cx,fy+b-h)],trim[3],3); line(d,[(cx,fy+b-h),(cx+a,fy-h)],trim[3],3)
    elif style=="veywatch":
        for i in range(4):
            y=fy-14-i*14
            line(d,[(cx-a+6,y-16),(cx,y+22)],wall[3]); line(d,[(cx,y+22),(cx+a-6,y-16)],wall[3])
    else:  # millow plaster bands
        for i in range(3):
            y=fy-16-i*16
            line(d,[(cx-a+8,y-14),(cx,y+24)],wall[3]); line(d,[(cx,y+24),(cx+a-8,y-14)],wall[3])
    # door on right face near front corner
    poly(d,[(cx+6,fy+b-3),(cx+38,fy+b-19),(cx+38,fy+b-71),(cx+6,fy+b-55)],DARKWOOD[2])
    poly(d,[(cx+11,fy+b-7),(cx+33,fy+b-18),(cx+33,fy+b-63),(cx+11,fy+b-52)],DARKWOOD[3],None)
    poly(d,[(cx+6,fy+b-55),(cx+38,fy+b-71),(cx+42,fy+b-66),(cx+10,fy+b-50)],trim[2])
    d.rectangle([cx+26,fy+b-32,cx+28,fy+b-30],fill=GOLD[1])
    # windows: left face warm, right face smaller
    def window(pts,glow=True):
        poly(d,pts,trim[3]); 
        inner=[(x+(2 if x<cx else -2),y+3) for x,y in pts]
        poly(d,inner,C("#D9B878") if glow else SLATE[1],None)  # muted amber, not sanctuary gold
        line(d,[(pts[0][0]+pts[2][0])//2,(pts[0][1]+pts[2][1])//2],trim[3])
    window([(cx-58,fy-6),(cx-34,fy+6),(cx-34,fy-24),(cx-58,fy-36)])
    window([(cx+44,fy-14),(cx+64,fy-24),(cx+64,fy-50),(cx+44,fy-40)],style!="veywatch")
    if style=="veywatch":  # arched slit window
        poly(d,[(cx-20,fy-30),(cx-8,fy-24),(cx-8,fy-52),(cx-14,fy-60),(cx-20,fy-52)],SLATE[3])  # QC: no navy decor
    # hip roof: eaves diamond expanded, ridge segment
    ea,eb=a+10,b+6; ey=fy-h
    eT,eR,eB,eL=diamond_pts(cx,ey,ea,eb)
    rL=(cx-32,ey-eb-22); rR=(cx+32,ey-eb-22)
    poly(d,[eL,eT,rL],roof[2]); poly(d,[eT,eR,rR],roof[3])           # back faces
    poly(d,[eL,eB,rR,rL],roof[1]); poly(d,[eB,eR,rR],roof[2])       # front faces (left lighter)
    line(d,[rL,rR],roof[0],4); line(d,[rL,rR],OUTLINE,1)
    # roof courses
    for t in (0.33,0.66):
        p1=(eL[0]+(rL[0]-eL[0])*t, eL[1]+(rL[1]-eL[1])*t)
        p2=(eB[0]+(rR[0]-eB[0])*t, eB[1]+(rR[1]-eB[1])*t)
        line(d,[p1,p2],roof[3])
        p3=(eR[0]+(rR[0]-eR[0])*t, eR[1]+(rR[1]-eR[1])*t)
        line(d,[p2,p3],roof[4])
    if style=="millow":  # thatch fringe
        for x in range(cx-ea+8,cx+ea-6,10):
            y=ey+eb-abs(x-cx)//2
            line(d,[(x,y),(x,y+7)],roof[3],2)
    # chimney
    iso_box(d,cx+44,ey-30,12,26,GREY[1],GREY[3],GREY[0],b=6)
    if style=="briarford":  # herb garden + fence hint at base left
        rng=random.Random(31); blades(d,cx-58,fy+26,GRASS,rng,9,20,12); blades(d,cx-36,fy+30,GRASS,rng,6,14,10)  # herb garden, limited ramp
    if style=="millow":  # hay bale
        blob(d,cx-64,fy+24,16,12,THATCH[1]); ellipse(d,[cx-76,fy+14,cx-52,fy+34],None,THATCH[3])
    if style=="veywatch":  # QC: register plaque, steel/slate only - navy/red reserved for E-09 banners
        rect(d,[cx+48,fy-58,cx+66,fy-36],SLATE[3]); rect(d,[cx+51,fy-54,cx+63,fy-40],GREY[1],None)
        line(d,[(cx+53,fy-50),(cx+61,fy-50)],GREY[3]); line(d,[(cx+53,fy-45),(cx+59,fy-45)],GREY[3])
    return im
def prop_signpost():
    im,d=img(96,128); fy=108
    iso_box(d,48,fy,18,7,STONE[2],STONE[3],STONE[1],b=9)
    rect(d,[44,30,51,fy-4],DARKWOOD[2]); rect(d,[44,30,46,fy-4],DARKWOOD[1],None)
    blob(d,48,27,5,5,WOOD[1])
    poly(d,[(48,38),(78,47),(86,53),(78,59),(48,54)],WOOD[1])       # board right-down
    poly(d,[(48,62),(20,53),(12,59),(20,65),(48,76)],WOOD[2])        # board left
    for pts in ([(56,47),(78,53)],[(40,66),(20,60)]): line(d,pts,DARKWOOD[3],2)  # carved marks, no text
    d.rectangle([46,45,48,47],fill=STEEL[3]); d.rectangle([46,67,48,69],fill=STEEL[3])
    blades(d,30,114,GRASS,random.Random(4),4,10,8)
    return im
def segment(kind,ne=False):
    """Wall/fence segment along iso axis; ne flips slope, light stays left."""
    im,d=img(96,128); s=-1 if ne else 1
    # axis from back point to front point
    x0,y0=(12,58) if not ne else (80,58); x1,y1=(78,90) if not ne else (16,90)  # >=4px padding incl cap
    if kind=="fence":
        for i in range(6):
            t=i/5; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
            poly(d,[(x-4,y+14),(x-4,y-26),(x,y-34),(x+4,y-26),(x+4,y+14)],WOOD[1] if i%2==0 else WOOD[2])
        line(d,[(x0,y0-16),(x1,y1-16)],DARKWOOD[2],5); line(d,[(x0,y0+2),(x1,y1+2)],DARKWOOD[3],5)
        line(d,[(x0,y0-18),(x1,y1-18)],WOOD[0],1)
    else:  # marble wall with cap
        # front face + top cap (thickness toward back)
        poly(d,[(x0,y0),(x1,y1),(x1,y1-44),(x0,y0-44)],MARBLE[2] if not ne else MARBLE[3])
        poly(d,[(x0,y0-44),(x1,y1-44),(x1+10*s,y1-49),(x0+10*s,y0-49)],MARBLE[0])
        poly(d,[(x1,y1),(x1+10*s,y1-5),(x1+10*s,y1-49),(x1,y1-44)],MARBLE[3])
        for i in range(1,4):
            t=i/4; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
            line(d,[(x,y),(x,y-44)],MARBLE[4])
        for yy in (-15,-30): line(d,[(x0,y0+yy),(x1,y1+yy)],MARBLE[3])
        rng=random.Random(9); cluster(d,(x0+x1)//2-14*s,66,11,GRASS,rng,6)
    return im
def prop_gate():
    im,d=img(192,256); fy=204; cx=96  # QC: >=4px padding all sides (pivot unchanged)
    # steps
    iso_box(d,cx,fy+6,80,8,MARBLE[2],MARBLE[3],MARBLE[1],b=34)
    iso_box(d,cx,fy,72,8,MARBLE[1],MARBLE[3],MARBLE[0],b=30)
    # sealed double doors (closed in Ch1)
    poly(d,[(cx-52,fy-6),(cx,fy+18),(cx,fy-92),(cx-52,fy-116)],DARKWOOD[2])
    poly(d,[(cx,fy+18),(cx+52,fy-6),(cx+52,fy-116),(cx,fy-92)],DARKWOOD[3])
    for fx in (-38,-20,20,38):
        line(d,[(cx+fx,fy-abs(fx)//2-2),(cx+fx,fy-abs(fx)//2-108)],DARKWOOD[4],2)
    for yy in (-34,-72):
        line(d,[(cx-52,fy+yy-20),(cx,fy+yy+4)],STEEL[3],4); line(d,[(cx,fy+yy+4),(cx+52,fy+yy-20)],STEEL[3],4)
    blob(d,cx-8,fy-52,5,5,GOLD[2]); blob(d,cx+8,fy-52,5,5,GOLD[2])
    # pylons
    for px in (cx-62,cx+62):
        iso_box(d,px,fy-4,22,132,MARBLE[1],MARBLE[3],MARBLE[0],b=12)
        iso_box(d,px,fy-136,25,12,MARBLE[1],MARBLE[3],MARBLE[0],b=14)
        poly(d,[(px-14,fy-148),(px,fy-178),(px+14,fy-148)],SLATE[2])  # cap spire
        line(d,[(px-14,fy-148),(px,fy-178)],SLATE[1],2)
        rect(d,[px-3,fy-188,px+3,fy-174],GOLD[2],None); blob(d,px,fy-191,4,4,GOLD[1])
    # lintel arch band
    poly(d,[(cx-62,fy-128),(cx,fy-104),(cx+62,fy-128),(cx+62,fy-148),(cx,fy-124),(cx-62,fy-148)],MARBLE[1])
    line(d,[(cx-62,fy-138),(cx,fy-114),(cx+62,fy-138)],GOLD[2],2)
    # QC: no navy banners on landmark (E-09 guidance not duplicated) - blank marble shields + gold line
    for px in (cx-62,cx+62):
        poly(d,[(px-10,fy-118),(px+10,fy-118),(px+10,fy-84),(px,fy-70),(px-10,fy-84)],MARBLE[2])
        line(d,[(px-10,fy-104),(px+10,fy-104)],GOLD[3],2)
    rng=random.Random(13); cluster(d,cx-68,fy+14,10,GRASS,rng,7); cluster(d,cx+68,fy+14,10,GRASS,rng,7)
    return im
def prop_stall():
    im,d=img(128,128); fy=97; cx=64  # QC padding
    for px,py in ((18,86),(110,86),(30,66),(98,66)):
        rect(d,[px-3,py-44,px+3,py+16],DARKWOOD[2])
    iso_box(d,cx,fy,52,26,WOOD[1],WOOD[3],WOOD[0],b=24)             # counter
    for i in range(3):
        y=fy-20+i*8; line(d,[(16,y-8),(cx,y+16)],WOOD[4]); line(d,[(cx,y+16),(112,y-8)],WOOD[4])
    # goods: bread, greens, jars (no red)
    for x,y in ((38,76),(52,82),(78,80)):
        blob(d,x,y,9,6,THATCH[1]); line(d,[(x-5,y-2),(x+5,y-2)],THATCH[3])
    cluster(d,94,76,11,SAGE,random.Random(5),6)
    for x in (30,100): iso_box(d,x,fy+8,13,14,WOOD[1],WOOD[3],WOOD[0],b=7)  # crates
    # striped canopy navy/cream, iso hip
    eT,eR,eB,eL=diamond_pts(cx,36,56,26); rL=(cx-24,12); rR=(cx+24,12)
    poly(d,[eL,eT,rL],SAGE[3]); poly(d,[eT,eR,rR],SAGE[4])  # QC: sage awning, navy reserved
    poly(d,[eL,eB,rR,rL],CREAM); poly(d,[eB,eR,rR],SAGE[2])
    for t in (0.25,0.5,0.75):
        p1=(eL[0]+(rL[0]-eL[0])*t,eL[1]+(rL[1]-eL[1])*t); p2=(eB[0]+(rR[0]-eB[0])*t,eB[1]+(rR[1]-eB[1])*t)
        line(d,[p1,p2],SAGE[2],5)
    for x in range(10,120,11):  # scalloped fringe
        y=36+26-abs(x-cx)//2; blob(d,x,y+2,5,4,SAGE[2] if (x//11)%2 else CREAM)
    blob(d,cx,58,6,8,GOLD[0]); rect(d,[cx-4,48,cx+4,52],STEEL[3])   # lantern
    return im
def prop_pool():
    im,d=img(96,128); rng=random.Random(41)
    # organic flat pool, irregular edge (never telegraph geometry)
    pts=[]
    for i in range(14):
        ang=i/14*math.tau; rr=1+0.18*math.sin(ang*3+1)
        pts.append((48+math.cos(ang)*37*rr,102+math.sin(ang)*17*rr))  # QC padding
    poly(d,pts,CORR[3]); 
    pts2=[(48+(x-48)*0.78,102+(y-102)*0.72) for x,y in pts]; poly(d,pts2,CORR[2],None)
    pts3=[(46+(x-48)*0.5,101+(y-102)*0.45) for x,y in pts]; poly(d,pts3,CORR_CORE,None)
    line(d,pts+[pts[0]],CORR[1])                                     # thin muted magenta edge only
    for x,y,r in ((34,98,5),(60,110,4),(52,96,3)):
        blob(d,x,y,r,r//2+1,CORR[1],None); d.point((x-1,y-1),fill=CORR[0])
    for pts_ in ([(8,112),(22,106),(34,108)],[(88,96),(74,100),(64,98)]):
        line(d,pts_,CORR[1],2)                                       # tendrils
    return im
def crystal_cluster(corrupt=False):
    im,d=img(96,128); rng=random.Random(42)
    if corrupt:
        # QC E-05: organic hooked thorns from cracked growth mounds - no faceted crystal planes
        for cx,cy,rx,ry in ((28,110,22,10),(64,112,26,11),(46,104,20,9)):
            blob(d,cx,cy,rx,ry,CORR[3]); blob(d,cx-5,cy-4,rx//2,ry//2,CORR[2],None)
            blob(d,cx+8,cy-2,7,4,CORR[4],None)
        # (base x, base y, tip y, half-width, hook bend) - thick bases, curved hooked tips
        thorns=[(46,110,34,13,16),(28,112,56,10,-18),(66,112,50,11,20),(20,114,80,8,-10),
                (76,114,74,8,12),(36,108,72,7,-8),(58,108,80,7,10)]
        for bx,by,ty,w,bend in thorns:
            pts_l=[]; pts_r=[]
            for t in (0,0.35,0.65,0.88,1.0):
                cx=bx+bend*t*t; cy=by+(ty-by)*t; hw=max(1,w*(1-t)**0.8)
                pts_l.append((cx-hw,cy)); pts_r.append((cx+hw*0.8,cy))
            poly(d,pts_l+pts_r[::-1],CORR[2])
            # left light along curve (organic, not a flat crystal facet)
            line(d,[(x+2,y) for x,y in pts_l[1:]],CORR[1],3)
            line(d,[pts_l[2],pts_l[3],pts_l[4]],CORR[0],1)
        cracks(d,48,106,CORR,rng,3,20)
        for x,y in ((26,102),(68,100),(48,96)): blob(d,x,y,5,4,CORR[1],None)
        for pts in ([(6,118),(20,112),(32,114)],[(88,116),(76,110),(68,112)]):
            line(d,pts,CORR[2],3)  # root tendrils
        return im
    for cx,cy,rx,ry in ((34,112,16,6),(62,113,18,6)):
        blob(d,cx,cy,rx,ry,GREY[3]); blob(d,cx-3,cy-2,rx//2,3,GREY[2],None)
    shards=[(48,22,15,86),(30,52,11,58),(66,46,12,64),(20,76,8,38),(76,72,9,42)]
    for cx,top,w,base in shards:
        poly(d,[(cx-w,base+34),(cx-w//3,top+16),(cx,top),(cx+w,base+34)],CRYSTAL[2])
        poly(d,[(cx-w,base+34),(cx-w//3,top+16),(cx,top+8),(cx,base+34)],CRYSTAL[0],None)
        poly(d,[(cx,top+8),(cx,top),(cx+w,base+34),(cx,base+34)],CRYSTAL[3],None)
    blades(d,24,116,GRASS,rng,3,8,7)
    return im

def prop_stairs():
    # QC E-03: integrated flight - landing, slab treads with risers, triangular cheek walls, padding
    im,d=img(96,128)
    iso_box(d,38,54,26,12,MARBLE[2],MARBLE[3],MARBLE[1],b=13)          # top landing
    line(d,[(16,54),(38,65),(60,54)],GOLD[3])
    for i in range(4):  # treads descending front-right, each a slab (top light, riser shade)
        cx=44+i*6; fy=74+i*10
        iso_box(d,cx,fy,26,8,MARBLE[1],MARBLE[3],MARBLE[0],b=13)
        line(d,[(cx-26,fy),(cx,fy+13),(cx+26,fy)],MARBLE[4])           # tread nosing
    line(d,[(14,62),(30,102)],MARBLE[3],4); line(d,[(62,62),(82,102)],MARBLE[3],4)  # stringers
    cluster(d,21,110,9,GRASS,random.Random(51),6); blades(d,76,112,GRASS,random.Random(53),4,8,7)
    return im

def prop_terrace():
    # QC E-03: LOW retaining-edge module along iso axis - lip slab, short wall, broken balustrade
    im,d=img(96,128)
    x0,y0,x1,y1=10,60,82,96   # axis back->front; wall height 26
    poly(d,[(x0,y0),(x1,y1),(x1,y1+26),(x0,y0+26)],MARBLE[2])          # retaining face
    poly(d,[(x1,y1),(x1+6,y1-3),(x1+6,y1+23),(x1,y1+26)],MARBLE[3])    # end return
    for i in range(1,5):
        t=i/5; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t; line(d,[(x,y),(x,y+26)],MARBLE[4])
    line(d,[(x0,y0+13),(x1,y1+13)],MARBLE[3])                          # course
    poly(d,[(x0-2,y0),(x1,y1),(x1+8,y1-5),(x0+6,y0-5)],MARBLE[0])      # lip slab top
    poly(d,[(x0-2,y0),(x1,y1),(x1,y1+5),(x0-2,y0+5)],MARBLE[1])        # lip front edge
    line(d,[(x0+8,y0+2),(x1-6,y1-2)],GOLD[3])                          # sparing inlay
    for t in (0.15,0.32,0.78):  # balusters with a broken gap in the middle
        x=x0+(x1-x0)*t+4; y=y0+(y1-y0)*t-3
        rect(d,[x-2,y-14,x+2,y],MARBLE[1]); blob(d,x,y-16,3,3,MARBLE[1])
    line(d,[(18,44),(40,55)],MARBLE[1],4); line(d,[(18,44),(40,55)],OUTLINE,1)   # rail fragment
    line(d,[(62,66),(76,73)],MARBLE[1],4); line(d,[(62,66),(76,73)],OUTLINE,1)   # snapped rail
    cluster(d,19,104,10,GRASS,random.Random(52),6); blades(d,70,114,GRASS,random.Random(54),5,12,8)
    return im

# name, fn, family, priority, placeholder_key, collision, footprint
ASSETS=[
 ("tile_stone",lambda:tile_stone(1),"E-01","Must","tile_stone","walkable","1x1"),
 ("tile_stone_b",lambda:tile_stone(101),"E-01","Must","tile_cracked_stone_b","walkable","1x1"),
 ("tile_dirt_path",lambda:tile_dirt(3),"E-01","Must","tile_dirt_path","walkable","1x1"),
 ("tile_dirt_path_b",lambda:tile_dirt(103),"E-01","Must",None,"walkable","1x1"),
 ("tile_crater",lambda:tile_crater(5),"E-01","Must","tile_crater","walkable","1x1"),
 ("tile_grass",lambda:tile_grass(2),"E-08","Must","tile_grass","walkable","1x1"),
 ("tile_grass_b",lambda:tile_grass(102),"E-08","Must","tile_grass_b","walkable","1x1"),
 ("tile_road",lambda:tile_road(6),"E-02","Must","tile_road","walkable","1x1"),
 ("tile_sanctuary_floor",lambda:tile_sanctuary(4),"E-03","Must","tile_sanctuary_floor","walkable","1x1"),
 ("tile_sanctuary_floor_b",lambda:tile_sanctuary(104),"E-03","Must","tile_sanctuary_marble_b","walkable","1x1"),
 ("tile_village_plaza",lambda:tile_plaza(7),"E-10","Must","tile_village_plaza","walkable","1x1"),
 ("tile_graves_ground",lambda:tile_graves(8),"E-12","Should (Must if graves ships)","tile_graves_ground","walkable","1x1"),
 ("tile_corruption_ground",lambda:tile_corruption(9),"E-05","Must","tile_corruption_ground","walkable_hazard_declared","1x1"),
 ("tile_field",lambda:tile_field(10),"E-13","Should","tile_field","walkable","1x1"),
 ("prop_column",lambda:prop_column(False),"E-06","Must","prop_column","blocking","1x1"),
 ("prop_column_broken",lambda:prop_column(True),"E-06","Must","prop_column_broken","blocking","1x1"),
 ("prop_banner",lambda:prop_banner(False),"E-09","Must","prop_banner","blocking_pole","0.3x0.3"),
 ("prop_banner_torn",lambda:prop_banner(True),"E-09","Must","prop_banner_navy","blocking_pole","0.3x0.3"),
 ("prop_wagon",prop_wagon,"E-07","Must","prop_wagon","blocking","2x1.5"),
 ("prop_tree",lambda:prop_tree(False),"E-08","Must","prop_tree","blocking_occluder_fade","1x1"),
 ("prop_tree_dead",lambda:prop_tree(True),"E-08","Must","prop_tree_dead","blocking_occluder_fade","1x1"),
 ("prop_bush",prop_bush,"E-08","Must","prop_bush","non_blocking_or_blocking_declared","1x1"),
 ("prop_grass_tuft",prop_tuft,"E-08","Must","prop_grass_tuft","non_blocking","0.5x0.5"),
 ("prop_rubble",prop_rubble,"E-07","Must","prop_rubble","blocking_declared","1x1"),
 ("prop_grave",prop_grave,"E-12","Should (Must if graves ships)","prop_grave","blocking","1x1"),
 ("prop_house_briarford",lambda:house(PLASTER,TERRA,DARKWOOD,"briarford"),"E-10","Must","prop_house_briarford","blocking_occluder_fade","4.5x3"),
 ("prop_house_millow",lambda:house(PLASTER,THATCH,DARKWOOD,"millow"),"E-13","Should","prop_house_millow","blocking_occluder_fade","4.5x3.5"),
 ("prop_house_veywatch",lambda:house(GREY,SLATE,DARKWOOD,"veywatch"),"E-14","Should","prop_house_veywatch","blocking_occluder_fade","4x3"),
 ("prop_signpost",prop_signpost,"E-09","Must","prop_signpost","blocking_pole","0.3x0.3"),
 ("prop_fence_wood",lambda:segment("fence",False),"E-10","Must","prop_fence_wood","blocking_segment","2x0.3"),
 ("prop_fence_wood_ne",lambda:segment("fence",True),"E-10","Must",None,"blocking_segment","0.3x2"),
 ("prop_wall_marble",lambda:segment("wall",False),"E-06","Must","prop_wall_marble","blocking_segment","2x0.3"),
 ("prop_wall_marble_ne",lambda:segment("wall",True),"E-06","Must",None,"blocking_segment","0.3x2"),
 ("prop_gate_marble",prop_gate,"E-06","Must","prop_gate_marble","blocking","4x0.6"),
 ("prop_stall_market",prop_stall,"E-10","Must","prop_stall_market","blocking","1.6x1"),
 ("prop_corruption_pool",prop_pool,"E-05","Must","prop_corruption_pool","hazard_declared","2x1"),
 ("prop_white_crystal_cluster",lambda:crystal_cluster(False),"E-05/E-08","Must","prop_white_crystal_cluster","blocking","1x1"),
 ("prop_crystal_corruption",lambda:crystal_cluster(True),"E-05","Must","prop_crystal_corruption","blocking","1x1"),
 ("prop_stairs_terrace",prop_stairs,"E-03","Must","prop_stairs_terrace","walkable_lane","2x2"),
 ("prop_terrace_edge",prop_terrace,"E-03","Must","prop_terrace_edge","blocking","2x1"),
]
PIVOT_Y={"tile":24}
def pivot_for(name,w,h):
    if name.startswith("tile_"): return (w//2,24)
    fy={"prop_column":168,"prop_banner":168,"prop_banner_torn":168,"prop_tree":168,"prop_tree_dead":168,
        "prop_house_briarford":148,"prop_house_millow":148,"prop_house_veywatch":148,
        "prop_gate_marble":216,"prop_wagon":104,"prop_stall_market":106}.get(name,104)
    return (w//2,fy)

sprites={}
for name,fn,fam,pri,key,coll,foot in ASSETS:
    im=fn()
    if name.startswith("tile_"):
        mask=Image.new("L",im.size,0); ImageDraw.Draw(mask).polygon(diamond_pts(48,24,47,23),fill=255)
        im.putalpha(mask)
    sprites[name]=im; im.save(os.path.join(OUT,name+".png"))

# ---- sheets: tiles 96x48 grid; props uniform 192x256 cells (pivot-aligned) ----
tiles=[a[0] for a in ASSETS if a[0].startswith("tile_")]
props=[a[0] for a in ASSETS if a[0].startswith("prop_")]
sheet=Image.new("RGBA",(96*7,48*2),(0,0,0,0))
for i,n in enumerate(tiles): sheet.paste(sprites[n],((i%7)*96,(i//7)*48),sprites[n])
sheet.save(os.path.join(OUT,"ch1_environment_tiles_sheet.png"))
CELL=(192,256); COLS=5; ROWS=math.ceil(len(props)/COLS)
psheet=Image.new("RGBA",(CELL[0]*COLS,CELL[1]*ROWS),(0,0,0,0)); rects={}
for i,n in enumerate(props):
    im=sprites[n]; px,py=pivot_for(n,*im.size)
    ox,oy=(i%COLS)*CELL[0],(i//COLS)*CELL[1]
    dx,dy=ox+CELL[0]//2-px, oy+216-py   # common pivot row 216 in cell
    psheet.paste(im,(dx,dy),im); rects[n]={"x":dx,"y":dy,"w":im.width,"h":im.height}
psheet.save(os.path.join(OUT,"ch1_environment_props_sheet.png"))

# ---- previews ----
def font(sz=13):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",sz)
def contact(bg,label):
    cols=7; cw,ch=150,190; rows=math.ceil(len(ASSETS)/cols)
    im=Image.new("RGBA",(cols*cw,rows*ch+34),bg); d=ImageDraw.Draw(im)
    d.text((10,8),label,fill=(20,16,24,255) if bg[0]>128 else (240,238,230,255),font=font(16))
    for i,(name,*_) in enumerate(ASSETS):
        s=sprites[name]; scale=min((cw-16)/s.width,(ch-42)/s.height,1.6)
        nw,nh=int(s.width*scale),int(s.height*scale)
        thumb=s.resize((nw,nh),Image.NEAREST)
        x=(i%cols)*cw+(cw-nw)//2; y=34+(i//cols)*ch+(ch-30-nh)
        im.paste(thumb,(x,y),thumb)
        d.text(((i%cols)*cw+6,34+(i//cols)*ch+ch-24),name.replace("prop_","").replace("tile_","t:"),
               fill=(20,16,24,255) if bg[0]>128 else (240,238,230,255),font=font(11))
    return im
contact((255,255,255,255),"PRODUCTION-CANDIDATE contact - WHITE").save(os.path.join(OUT,"preview_contact_white.png"))
contact((24,18,34,255),"PRODUCTION-CANDIDATE contact - DARK").save(os.path.join(OUT,"preview_contact_dark.png"))

# QC preview evidence: TRUE relative scale (all scale=1.0, PPU48, tile 96x48),
# sparse placement, title inside canvas; + background/shrink/greyscale evidence strips.
W,H=1700,980; scene=Image.new("RGBA",(W,H),(38,34,48,255)); d=ImageDraw.Draw(scene)
d.text((24,14),"Eclipsia Ch1 environment - production-candidate MOCK (not in-game), true relative scale, no characters",
       fill=(245,242,235,255),font=font(20))
d.text((24,44),"Road = brightest ground (guidance). Shadows = separate preview layer only. Loader/scale: integrator authority, not wired here.",
       fill=(205,200,215,255),font=font(16))
ROWS=[]
for j in range(9):
    row=[]
    for i in range(12):
        if i==5: row.append("tile_road")
        elif i>=8 and j<=2: row.append("tile_sanctuary_floor" if (i+j)%2 else "tile_sanctuary_floor_b")
        elif i>=9 and j>=6: row.append("tile_corruption_ground")
        elif i in (7,8) and j in (4,5): row.append("tile_village_plaza")
        elif (i+j)%5==0: row.append("tile_stone")
        elif (i*3+j)%7==0: row.append("tile_dirt_path")
        elif (i+j)%2: row.append("tile_grass_b")
        else: row.append("tile_grass")
    ROWS.append(row)
ox,oy=850,300
for j,row in enumerate(ROWS):
    for i,n in enumerate(row):
        x=ox+(i-j)*48-48; y=oy+(i+j)*24
        scene.paste(sprites[n],(x,y),sprites[n])
def place(name,gx,gy):
    s=sprites[name]; px,py=pivot_for(name,*s.size)
    cx=ox+(gx-gy)*48; cy=oy+(gx+gy)*24+24
    sh=Image.new("RGBA",(int(s.width*0.9),44),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.ellipse([6,12,sh.width-6,36],fill=(0,0,0,80))
    scene.paste(sh,(int(cx-sh.width//2),int(cy-16)),sh)
    scene.paste(s,(int(cx-px),int(cy-py)),s)
for name,gx,gy in [  # back-to-front, sparse, true scale (scale=1.0 for every prop)
 ("prop_tree",1.0,0.8),("prop_gate_marble",9.0,0.4),("prop_column",7.0,0.8),
 ("prop_fence_wood",3.0,1.2),("prop_terrace_edge",10.4,2.6),("prop_banner",5.9,1.6),
 ("prop_stairs_terrace",8.2,3.6),("prop_wagon",1.6,2.6),("prop_grave",11.0,4.4),
 ("prop_banner_torn",4.2,3.8),("prop_house_briarford",8.4,5.2),("prop_signpost",5.7,4.8),
 ("prop_bush",0.9,4.4),("prop_crystal_corruption",10.8,5.4),("prop_rubble",2.0,5.8),
 ("prop_stall_market",6.8,7.9),("prop_white_crystal_cluster",5.0,6.4),
 ("prop_corruption_pool",9.8,7.2),("prop_grass_tuft",3.6,7.2)]:
    place(name,gx,gy)
scene.save(os.path.join(OUT,"preview_mock_scene.png"))

# evidence strips: 4 backgrounds + 50%/25% shrink + greyscale (rubric S4-S5)
keys=["prop_banner","prop_banner_torn","prop_gate_marble","prop_house_briarford","prop_wagon",
      "prop_tree","prop_terrace_edge","prop_stairs_terrace","prop_crystal_corruption","prop_white_crystal_cluster"]
def strip(bg,label,grey=False):
    im=Image.new("RGBA",(1700,250),bg); sd=ImageDraw.Draw(im)
    tc=(20,16,24,255) if bg[0]>140 else (240,238,230,255)
    sd.text((14,10),label,fill=tc,font=font(16))
    for i,n in enumerate(keys):
        s=sprites[n].copy()
        if grey:
            g=s.convert("LA").convert("RGBA"); g.putalpha(s.getchannel("A")); s=g
        sc=min(132/s.width,190/s.height,1.0)
        th=s.resize((max(1,int(s.width*sc)),max(1,int(s.height*sc))),Image.NEAREST)
        x=30+i*166+(132-th.width)//2; y=238-th.height
        im.paste(th,(x,y),th); sd.text((30+i*166,40),n.replace("prop_",""),fill=tc,font=font(11))
    return im
def shrink_strip():
    im=Image.new("RGBA",(1700,250),(245,242,235,255)); sd=ImageDraw.Draw(im)
    sd.text((14,10),"SHRINK 100% / 50% / 25% (banner, torn, terrace, wagon, corruption spikes) - silhouette must survive",
            fill=(20,16,24,255),font=font(16))
    x=30
    for n in ("prop_banner","prop_banner_torn","prop_terrace_edge","prop_wagon","prop_crystal_corruption"):
        for sc,lab in ((1.0,"100%"),(0.5,"50%"),(0.25,"25%")):
            s=sprites[n]; th=s.resize((max(1,int(s.width*sc)),max(1,int(s.height*sc))),Image.NEAREST)
            im.paste(th,(x,232-th.height),th); sd.text((x,40),lab,fill=(20,16,24,255),font=font(11)); x+=th.width+26
        x+=30
    return im
# tile value strip: road vs sanctuary/stone/dirt/grass in colour + greyscale
def tile_strip():
    im=Image.new("RGBA",(1700,190),(245,242,235,255)); sd=ImageDraw.Draw(im)
    sd.text((14,10),"GROUND VALUE (colour | greyscale): road must be brightest - road / sanctuary / stone / dirt / grass / corruption",
            fill=(20,16,24,255),font=font(16))
    names=["tile_road","tile_sanctuary_floor","tile_stone","tile_dirt_path","tile_grass","tile_corruption_ground"]
    for half in range(2):
        for i,n in enumerate(names):
            s=sprites[n].copy()
            if half:
                g=s.convert("LA").convert("RGBA"); g.putalpha(s.getchannel("A")); s=g
            th=s.resize((192,96),Image.NEAREST); x=60+half*850+i*132
            im.paste(th,(x,60),th); sd.text((x,162),n.replace("tile_",""),fill=(20,16,24,255),font=font(11))
    return im
parts=[scene,strip((255,255,255,255),"WHITE background"),strip((24,18,34,255),"DARK background"),
       strip((227,218,200,255),"LIGHT MARBLE background"),strip((122,104,84,255),"BATTLEFIELD background"),
       shrink_strip(),strip((245,242,235,255),"GREYSCALE (value/silhouette only)",grey=True),tile_strip()]
prev=Image.new("RGBA",(1700,sum(p.height for p in parts)),(255,255,255,255)); y=0
for part in parts: prev.paste(part,(0,y)); y+=part.height
prev.save(os.path.join(OUT,"preview.png"))
prev.save(os.path.join(OUT,"preview_evidence.png"))

# ---- validation + manifest ----
entries=[]; allcol=set()
for name,fn,fam,pri,key,coll,foot in ASSETS:
    im=sprites[name]; px,py=pivot_for(name,*im.size)
    cols=set(im.getdata()); opaque=[c for c in cols if c[3]==255]; semi=[c for c in cols if 0<c[3]<255]
    allcol.update(opaque)
    entries.append({
      "id":name,"file":name+".png","spec_family":fam,"priority":pri,
      "status":"production-candidate (pending Neonyne verdict + cast-wide/in-game QC)",
      "placeholder_key_replaced":key,"size_px":[im.width,im.height],"ppu":48,
      "pivot_px":[px,py],"pivot_normalized":[round(px/im.width,4),round((im.height-py)/im.height,4)],
      "footprint_tiles":foot,"collision_role":coll,"sort":"foot_y (front-most tile for multi-tile)",
      "shadow":"separate layer, never baked","light":"above/front-left, left faces lighter",
      "outline":"1px dark plum #1A0F24 (tiles: shade-step edge, no per-tile outline)",
      "opaque_colours":len(opaque),"semi_alpha_pixels":sum(1 for c in im.getdata() if 0<c[3]<255),
      "sheet_rect_props":rects.get(name),
      "legacy_scale_multiplier":round(96/im.width,4) if name.startswith("prop_") else 1.0,
    })
manifest={
 "set":"Eclipsia Chapter 1 West environment production-candidate (NO characters)",
 "spec":"ruinlight-design/chapter1-assets/SPEC.md E-01..E-14; E-04 shrine + E-11 Alba interior excluded (other scope)",
 "ppu":48,"filter":"point/nearest","compression":"none","authored":"1x flat ramp pixel shapes, no downscaled painting",
 "counts":{"total":len(entries),"tiles":len(tiles),"props":len(props),
   "must":sum(1 for e in entries if e["priority"]=="Must"),
   "should":sum(1 for e in entries if e["priority"]!="Must")},
 "total_opaque_colours":len(allcol),
 "palette_hex":sorted("#%02X%02X%02X"%c[:3] for c in allcol),
 "sheets":{"tiles":"ch1_environment_tiles_sheet.png (7x2 cells 96x48, order = entries tile order)",
           "props":"ch1_environment_props_sheet.png (5 cols, cell 192x256, common pivot row y=216, rects in entries)"},
 "loader_note":"Not wired by this set. SCALE AUTHORITY = INTEGRATOR: authored size_px/pivot/footprint at PPU48 are the inputs; legacy_scale_multiplier is REFERENCE ONLY (96/width) and must NOT be applied on top of a native-PPU48 loader (QC-ENVIRONMENT scale risk). Map placeholder_key_replaced -> id; wall/fence use _ne variant for Y-axis segments. Tiles pivot centre; _b variants seed by cell hash.",
 "scale_authority":"integrator (loader not wired by asset set)",
 "qc_fixes_2026_12_26":"road brightest ground; terrace low lip + integrated stairs; corruption desaturated + organic thorn spikes (not crystal); gate >=4px padding, no duplicate banners; war-wagon read (stake rails/shield/spears/big wheels); grass desaturated + tree volume; torn banner unmistakable; navy/red leaks removed (stall sage, veywatch plaque, plaza/gate); houses darker/weathered, per-village silhouette; baked bases/sparkles removed; sanctuary inlay only on _b; preview = true-scale sparse mock + white/dark/marble/battlefield/shrink/greyscale/value evidence",
 "entries":entries}
with open(os.path.join(OUT,"ch1_environment_production.json"),"w") as f: json.dump(manifest,f,indent=2)
print(json.dumps(manifest["counts"]), "colours", len(allcol),
      "semi", sum(e["semi_alpha_pixels"] for e in entries),
      "max_colours_per_asset", max(e["opaque_colours"] for e in entries))
