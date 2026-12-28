#!/usr/bin/env python3
"""Eclipsia Ch1 repetition-variant pack generator. Pure 2D, 256 PPU, hard alpha.
Deterministic procedural pixel art; candidate only, not integrated."""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PPU = 256
rng = random.Random(20261227)

# Palette law: white crystals only (none here), purple=corruption only (none),
# red muted/heraldic small accents, navy=church/route/cloth.
INK = (34, 38, 34, 255)
GREENS = [(38,64,36,255),(52,86,44,255),(70,112,56,255),(94,140,70,255),(126,168,92,255),(164,196,116,255)]
DRY = [(92,84,44,255),(116,104,54,255),(142,126,66,255),(170,150,84,255),(198,176,108,255)]
BARK = [(62,44,32,255),(84,60,40,255),(108,78,50,255),(136,100,64,255),(164,128,86,255)]
STONE = [(92,98,102,255),(116,122,124,255),(142,148,148,255),(170,176,172,255),(198,202,196,255)]
WOOD = [(96,64,40,255),(124,84,50,255),(152,106,62,255),(182,134,80,255),(208,164,104,255)]
CREAM=(238,228,200,255); NAVY=(38,52,92,255); NAVY_L=(58,76,124,255)
MUTED_RED=(150,62,54,255); MUTED_RED_L=(178,88,72,255); GOLD=(196,158,84,255)
SHADOW=(40,52,42,255)

def canvas(w,h): return Image.new("RGBA",(w,h),(0,0,0,0))
def dither_shadow(img,cx,cy,rx,ry):
    px=img.load()
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if 0<=x<img.width and 0<=y<img.height:
                if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1 and (x+y)%2==0:
                    px[x,y]=SHADOW
def blob(dr,cx,cy,rx,ry,col):
    dr.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=col)
def cluster(dr,cx,cy,r,ramp,seed,n=26,flat=0.78):
    r2=random.Random(seed)
    # dark base silhouette
    blob(dr,cx,cy,r,r*flat,ramp[0])
    for i in range(n):
        a=r2.uniform(0,math.tau); d=r2.uniform(0,0.82)
        x=cx+math.cos(a)*r*d; y=cy+math.sin(a)*r*flat*d
        rr=r*r2.uniform(0.22,0.42)
        # light from upper-left
        t=max(0.0,min(1.0,0.5-((x-cx)/r)*0.35-((y-cy)/(r*flat))*0.45+r2.uniform(-0.12,0.12)))
        idx=min(len(ramp)-1,int(t*len(ramp)))
        blob(dr,x,y,rr,rr*0.8,ramp[idx])
    # leaf speckle highlights + deep shade
    for i in range(int(r*1.6)):
        a=r2.uniform(0,math.tau); d=math.sqrt(r2.uniform(0,1))
        x=int(cx+math.cos(a)*r*d*0.95); y=int(cy+math.sin(a)*r*flat*d*0.95)
        col=ramp[-1] if (x<cx and y<cy and r2.random()<0.7) else ramp[1]
        s=r2.choice([2,3,3,4])
        dr.rectangle([x,y,x+s,y+s//2+1],fill=col)
def trunk(dr,cx,base,top,w,lean=0,seed=1):
    r2=random.Random(seed)
    pts=[(cx-w//2,base),(cx-w//3+lean,top),(cx+w//3+lean,top),(cx+w//2,base)]
    dr.polygon(pts,fill=BARK[1])
    for i in range(7):  # bark ridges
        t=i/6; x=cx-w//2+int(w*t)
        dr.line([(x,base),(x+lean,top+6)],fill=BARK[0] if i%2 else BARK[3],width=max(2,w//14))
    # roots
    for s in (-1,1):
        dr.polygon([(cx,base-8),(cx+s*w,base),(cx+s*w//3,base)],fill=BARK[0])
def branch(dr,x,y,ang,length,w):
    x2=x+math.cos(ang)*length; y2=y+math.sin(ang)*length
    dr.line([(x,y),(x2,y2)],fill=BARK[1],width=w)
    dr.line([(x,y-2),(x2,y2-2)],fill=BARK[3],width=max(2,w//3))
    return x2,y2

entries=[]
def save(img,cat,name,foot_y_from_top,notes,blocking):
    path=os.path.join(ROOT,cat,name+".png"); img.save(path)
    entries.append({"file":f"{cat}/{name}.png","category":cat,"variant":name,
        "width_px":img.width,"height_px":img.height,"ppu":PPU,
        "world_width_u":round(img.width/PPU,3),"world_height_u":round(img.height/PPU,3),
        "pivot":[0.5,round((img.height-foot_y_from_top)/img.height,4)],
        "foot_y_from_top_px":foot_y_from_top,"blocking":blocking,
        "status":"candidate","notes":notes})

# ---------- BUSH / HEDGEROW ----------
def bush(name,w,h,seed,ramp=GREENS,style="round"):
    img=canvas(w,h); dr=ImageDraw.Draw(img); base=h-14
    dither_shadow(img,w//2,base,w*0.42,16)
    if style=="hedge":
        for i,cx in enumerate([w*0.22,w*0.5,w*0.78]):
            cluster(dr,cx,base-h*0.34,w*0.27,ramp,seed+i,n=30,flat=0.95)
    elif style=="lean":
        cluster(dr,w*0.58,base-h*0.36,w*0.34,ramp,seed,n=30,flat=0.72)
        cluster(dr,w*0.34,base-h*0.22,w*0.24,ramp,seed+1,n=22)
    elif style=="sprout":
        for i,cx in enumerate([w*0.3,w*0.52,w*0.72]):
            cluster(dr,cx,base-h*(0.24+0.08*(i%2)),w*0.19,ramp,seed+i,n=18)
        for x in range(w//4,3*w//4,18):
            dr.line([(x,base),(x-6,base-34)],fill=ramp[2],width=3)
    else:
        cluster(dr,w//2,base-h*0.36,w*0.4,ramp,seed,n=34)
        cluster(dr,w*0.3,base-h*0.24,w*0.26,ramp,seed+1,n=22)
        cluster(dr,w*0.72,base-h*0.26,w*0.25,ramp,seed+2,n=22)
    r2=random.Random(seed+99)
    if style=="flower":
        for _ in range(46):
            x=r2.randint(w//5,4*w//5); y=r2.randint(h//4,base-30)
            dr.ellipse([x-5,y-5,x+5,y+5],fill=CREAM); dr.ellipse([x-2,y-2,x+2,y+2],fill=GOLD)
    if style=="berry":
        for _ in range(34):
            x=r2.randint(w//5,4*w//5); y=r2.randint(h//4,base-26)
            dr.ellipse([x-4,y-4,x+4,y+4],fill=MUTED_RED_L)
    if style=="mossy":
        for _ in range(10):
            x=r2.randint(w//6,5*w//6); blob(dr,x,base-8,r2.randint(16,34),9,STONE[2])
    save(img,"bush",name,base,f"bush/hedgerow variant, style={style}","soft-blocking (hedge) / walk-through edge (small)")

bush("bush_round_lush_b",384,300,11)
bush("bush_hedge_segment_b",512,320,12,style="hedge")
bush("bush_dry_scrub_b",340,240,13,ramp=DRY)
bush("bush_flower_briar_b",400,300,14,style="flower")
bush("bush_berry_briar_b",368,288,15,style="berry")
bush("bush_windswept_lean_b",448,280,16,style="lean")
bush("bush_young_sprouts_b",320,220,17,style="sprout")
bush("bush_mossy_ruin_b",416,296,18,style="mossy")

# ---------- GRAVE ----------
def grave(name,w,h,seed,style="upright"):
    img=canvas(w,h); dr=ImageDraw.Draw(img); base=h-12; cx=w//2
    dither_shadow(img,cx,base,w*0.4,13)
    # earth mound
    blob(dr,cx,base-4,w*0.42,20,(104,82,58,255)); blob(dr,cx,base-8,w*0.34,15,(128,102,70,255))
    lean={"leaning":-16,"broken":8}.get(style,0)
    top=h*0.14; sw=w*0.42
    if style=="ledger":
        dr.polygon([(cx-sw,base-6),(cx-sw+18,base-58),(cx+sw,base-74),(cx+sw-14,base-16)],fill=STONE[2])
        dr.polygon([(cx-sw+18,base-58),(cx+sw,base-74),(cx+sw-8,base-64),(cx-sw+26,base-48)],fill=STONE[3])
    elif style=="double":
        for off,hh in [(-w*0.2,0.62),(w*0.2,0.5)]:
            x=cx+off
            dr.rounded_rectangle([x-sw*0.42,base-h*hh,x+sw*0.42,base-8],radius=26,fill=STONE[2])
            dr.rounded_rectangle([x-sw*0.42,base-h*hh,x-sw*0.1,base-8],radius=20,fill=STONE[3])
    else:
        hh=h*0.52 if style=="broken" else h*0.78
        pts=[(cx-sw//2,base-6),(cx-sw//2+lean,base-hh),(cx+sw//2+lean,base-hh),(cx+sw//2,base-6)]
        dr.polygon(pts,fill=STONE[2])
        dr.ellipse([cx-sw//2+lean,base-hh-24,cx+sw//2+lean,base-hh+24],fill=STONE[2])
        dr.polygon([(cx-sw//2,base-6),(cx-sw//2+lean,base-hh),(cx-sw//2+lean+16,base-hh),(cx-sw//2+16,base-6)],fill=STONE[3])
        dr.polygon([(cx+sw//2-14,base-6),(cx+sw//2+lean-14,base-hh),(cx+sw//2+lean,base-hh),(cx+sw//2,base-6)],fill=STONE[1])
        if style=="cross":
            dr.rectangle([cx-8+lean,base-hh-58,cx+8+lean,base-hh+6],fill=STONE[3])
            dr.rectangle([cx-30+lean,base-hh-42,cx+30+lean,base-hh-26],fill=STONE[3])
        if style=="broken":
            dr.line([(cx-20,base-hh+6),(cx+6,base-hh+44),(cx-8,base-hh+86)],fill=STONE[0],width=5)
            blob(dr,cx+sw*0.55,base-16,30,16,STONE[2])  # fallen chunk
    r2=random.Random(seed)
    # carved lines + weathering, only where a tall stone face exists
    if style not in ("ledger","double"):
        face_top=base-(h*0.52 if style=="broken" else h*0.78)+34
        for i in range(4):
            y=int(face_top)+26+i*22
            if y<base-30: dr.line([(cx-34+lean,y),(cx+30+lean,y)],fill=STONE[0],width=4)
        for _ in range(26):
            x=r2.randint(cx-int(sw*0.36),cx+int(sw*0.36)); y=r2.randint(int(face_top)+8,base-24)
            dr.rectangle([x,y,x+4,y+3],fill=STONE[1] if r2.random()<0.5 else STONE[4])
    if style in ("mossy","overgrown"):
        for _ in range(16):
            x=r2.randint(cx-int(sw*0.55),cx+int(sw*0.55)); y=r2.randint(base-90,base-14)
            blob(dr,x,y,r2.randint(10,24),8,GREENS[2])
    if style=="overgrown":
        cluster(dr,cx-sw*0.55,base-26,52,GREENS,seed+5,n=16)
        cluster(dr,cx+sw*0.6,base-20,44,GREENS,seed+6,n=14)
    if style=="war":
        # navy banner scrap on a pole + muted-red cross (heraldic, small)
        dr.line([(cx+sw*0.7,base),(cx+sw*0.7,base-h*0.72)],fill=BARK[1],width=7)
        dr.polygon([(cx+sw*0.7,base-h*0.72),(cx+sw*0.7+64,base-h*0.66),(cx+sw*0.7+52,base-h*0.5),(cx+sw*0.7,base-h*0.54)],fill=NAVY)
        dr.rectangle([cx+sw*0.7+22,base-h*0.66,cx+sw*0.7+32,base-h*0.54],fill=MUTED_RED)
        dr.rectangle([cx+sw*0.7+14,base-h*0.625,cx+sw*0.7+40,base-h*0.59],fill=MUTED_RED)
    save(img,"grave",name,base,f"grave variant, style={style}","blocking (small foot-box)")

grave("grave_upright_b",256,384,21)
grave("grave_leaning_cracked_b",272,368,22,style="leaning")
grave("grave_cross_top_b",256,420,23,style="cross")
grave("grave_broken_b",288,300,24,style="broken")
grave("grave_mossy_b",264,360,25,style="mossy")
grave("grave_overgrown_b",336,352,26,style="overgrown")
grave("grave_double_b",384,340,27,style="double")
grave("grave_ledger_flat_b",320,240,28,style="ledger")
grave("grave_war_banner_b",352,400,29,style="war")

# ---------- TREE ----------
def tree(name,w,h,seed,style="oak"):
    img=canvas(w,h); dr=ImageDraw.Draw(img); base=h-16; cx=w//2
    dither_shadow(img,cx,base,w*0.4,20)
    r2=random.Random(seed)
    if style=="pine":
        trunk(dr,cx,base,h*0.42,w//14,seed=seed)
        for i in range(6):
            t=i/5; y=h*0.12+t*h*0.52; half=w*(0.14+0.3*t)
            dr.polygon([(cx,y-h*0.1),(cx-half,y+h*0.12),(cx+half,y+h*0.12)],fill=GREENS[1+i%2])
            dr.polygon([(cx,y-h*0.1),(cx-half,y+h*0.12),(cx,y+h*0.1)],fill=GREENS[3])
    elif style=="dead":
        trunk(dr,cx,base,h*0.3,w//9,lean=18,seed=seed)
        for ang,l,ww in [(-2.5,190,20),(-0.7,210,18),(-1.9,150,14),(-1.1,160,12),(-2.9,120,10)]:
            x2,y2=branch(dr,cx+14,h*0.32,ang,l,ww)
            branch(dr,x2,y2,ang-0.5,l*0.45,max(5,ww//2)); branch(dr,x2,y2,ang+0.45,l*0.4,max(5,ww//2))
    elif style=="sapling":
        trunk(dr,cx,base,h*0.45,20,lean=-8,seed=seed)
        cluster(dr,cx,h*0.34,w*0.3,GREENS,seed,n=24)
        dr.line([(cx,base),(cx-40,base+2)],fill=BARK[0],width=6)
    elif style=="birch":
        # pale trunk with dark bands
        dr.polygon([(cx-20,base),(cx-13,h*0.3),(cx+13,h*0.3),(cx+20,base)],fill=(216,212,198,255))
        for y in range(int(h*0.36),base-30,44):
            dr.rectangle([cx-16,y,cx+2,y+7],fill=INK)
        cluster(dr,cx,h*0.26,w*0.34,GREENS,seed,n=28,flat=0.9)
        cluster(dr,cx-w*0.2,h*0.4,w*0.22,GREENS,seed+1,n=18)
    else:
        lean=26 if style=="split" else 0
        trunk(dr,cx,base,h*0.46,w//10,lean=lean,seed=seed)
        if style=="split":
            trunk(dr,cx+54,base,h*0.5,w//14,lean=44,seed=seed+3)
        for ang,l in [(-2.6,170),(-0.55,180),(-1.6,130)]:
            branch(dr,cx+lean,h*0.47,ang,l,18)
        flat=1.05 if style=="willow" else 0.78
        cluster(dr,cx,h*0.3,w*0.4,GREENS,seed,n=40,flat=flat)
        cluster(dr,cx-w*0.28,h*0.42,w*0.26,GREENS,seed+1,n=24,flat=flat)
        cluster(dr,cx+w*0.28,h*0.4,w*0.27,GREENS,seed+2,n=24,flat=flat)
        if style=="willow":
            for x in range(int(cx-w*0.42),int(cx+w*0.42),26):
                ln=r2.randint(90,190)
                dr.line([(x,h*0.36),(x+r2.randint(-14,14),h*0.36+ln)],fill=GREENS[2],width=5)
        if style=="orchard":
            for _ in range(40):
                x=r2.randint(int(cx-w*0.38),int(cx+w*0.38)); y=r2.randint(int(h*0.14),int(h*0.5))
                dr.ellipse([x-6,y-6,x+6,y+6],fill=MUTED_RED_L); dr.ellipse([x-3,y-5,x+1,y-2],fill=(214,150,120,255))
    save(img,"tree",name,base,f"tree variant, style={style}","blocking (trunk foot-box only)")

tree("tree_oak_broad_b",768,820,31)
tree("tree_pine_b",560,900,32,style="pine")
tree("tree_dead_twisted_b",640,760,33,style="dead")
tree("tree_sapling_b",384,520,34,style="sapling")
tree("tree_willow_droop_b",720,780,35,style="willow")
tree("tree_split_trunk_b",700,800,36,style="split")
tree("tree_orchard_fruit_b",640,700,37,style="orchard")
tree("tree_birch_pale_b",520,840,38,style="birch")

# ---------- MARKET STALL BY GOODS ----------
def goods(dr,kind,x0,x1,y,seed):
    r2=random.Random(seed)
    if kind=="produce":
        cols=[(196,120,52,255),(150,62,54,255),(110,150,70,255),(220,180,80,255)]
        for i in range(5):
            cx=x0+(x1-x0)*(i+0.5)/5
            dr.polygon([(cx-42,y),(cx+42,y),(cx+32,y+34),(cx-32,y+34)],fill=BARK[2])
            for _ in range(12):
                gx=r2.randint(int(cx-34),int(cx+34)); gy=y-r2.randint(4,26)
                dr.ellipse([gx-9,gy-9,gx+9,gy+9],fill=r2.choice(cols))
    elif kind=="cloth":
        cols=[NAVY,CREAM,MUTED_RED,(96,120,96,255),NAVY_L]
        for i,c in enumerate(cols):
            cx=x0+(x1-x0)*(i+0.5)/5
            dr.rounded_rectangle([cx-30,y-64,cx+30,y+22],radius=12,fill=c)
            dr.rectangle([cx-30,y-64,cx-12,y+22],fill=tuple(min(255,v+28) for v in c[:3])+(255,))
    elif kind=="pottery":
        cols=[(168,96,64,255),(140,80,58,255),(188,128,84,255),(120,110,96,255)]
        for i in range(6):
            cx=x0+(x1-x0)*(i+0.5)/6; c=cols[i%4]; hh=r2.choice([52,68,44])
            blob(dr,cx,y-hh//2+16,26,hh//2,c); dr.rectangle([cx-13,y-hh-2,cx+13,y-hh+12],fill=c)
            dr.rectangle([cx-20,y-18,cx+20,y-12],fill=CREAM)
    elif kind=="bread":
        for i in range(5):
            cx=x0+(x1-x0)*(i+0.5)/5
            blob(dr,cx,y-8,42,22,(196,148,84,255)); blob(dr,cx-8,y-18,30,14,(220,178,110,255))
            for s in (-18,0,18): dr.line([(cx+s-8,y-24),(cx+s+6,y-14)],fill=(150,104,58,255),width=4)
    elif kind=="herbs":
        for i in range(6):
            cx=x0+(x1-x0)*(i+0.5)/6
            cluster(dr,cx,y-24,34,GREENS,seed+i,n=12)
            dr.polygon([(cx-20,y+20),(cx+20,y+20),(cx+14,y-6),(cx-14,y-6)],fill=(168,96,64,255))
    elif kind=="tools":
        for i in range(5):
            cx=x0+(x1-x0)*(i+0.5)/5
            dr.line([(cx-16,y+18),(cx+20,y-58)],fill=BARK[2],width=9)  # haft
            dr.polygon([(cx+6,y-66),(cx+40,y-52),(cx+18,y-34)],fill=STONE[3])  # head
        blob(dr,(x0+x1)//2,y+6,54,18,STONE[1])
    elif kind=="flowers":
        cols=[CREAM,MUTED_RED_L,(220,180,80,255),(200,150,160,255)]
        for i in range(5):
            cx=x0+(x1-x0)*(i+0.5)/5
            dr.polygon([(cx-24,y+22),(cx+24,y+22),(cx+16,y-14),(cx-16,y-14)],fill=BARK[2])
            cluster(dr,cx,y-36,36,GREENS,seed+i,n=12)
            for _ in range(10):
                gx=r2.randint(int(cx-30),int(cx+30)); gy=y-r2.randint(22,66)
                dr.ellipse([gx-6,gy-6,gx+6,gy+6],fill=r2.choice(cols))
    elif kind=="grain":
        for i in range(4):
            cx=x0+(x1-x0)*(i+0.5)/4
            blob(dr,cx,y-6,52,44,(188,164,116,255)); blob(dr,cx-10,y-26,34,24,(210,188,140,255))
            dr.rectangle([cx-26,y-40,cx+26,y-30],fill=(150,124,82,255))

def stall(name,w,h,seed,kind,canopy):
    img=canvas(w,h); dr=ImageDraw.Draw(img); base=h-16; cx=w//2
    dither_shadow(img,cx,base,w*0.46,20)
    x0,x1=w*0.1,w*0.9; counter_y=h*0.62
    # posts
    for x in (x0+16,x1-16):
        dr.rectangle([x-11,h*0.3,x+11,base],fill=BARK[1])
        dr.rectangle([x-11,h*0.3,x-3,base],fill=BARK[3])
    # back cloth
    dr.rectangle([x0+24,h*0.34,x1-24,counter_y],fill=(88,76,62,255))
    # canopy: iso sloped, striped or plain
    top=h*0.1; eave=h*0.34
    cols=[CREAM,canopy]
    n=8
    for i in range(n):
        xa=x0+(x1-x0)*i/n; xb=x0+(x1-x0)*(i+1)/n
        dr.polygon([(xa+ (cx-x0)*0.18,top),(xb+(cx-x0)*0.18,top),(xb,eave),(xa,eave)],fill=cols[i%2])
    dr.polygon([(x0,eave),(x1,eave),(x1-14,eave+30),(x0+14,eave+30)],fill=tuple(max(0,v-34) for v in canopy[:3])+(255,))
    for i in range(n):  # scalloped valance
        xa=x0+(x1-x0)*i/n; xb=x0+(x1-x0)*(i+1)/n
        dr.pieslice([xa,eave+2,xb,eave+52],0,180,fill=cols[i%2])
    # counter
    dr.polygon([(x0,counter_y),(x1,counter_y),(x1-24,counter_y+44),(x0+24,counter_y+44)],fill=WOOD[3])
    dr.rectangle([x0+24,counter_y+44,x1-24,base-36],fill=WOOD[1])
    for x in range(int(x0+60),int(x1-40),72):
        dr.line([(x,counter_y+48),(x,base-40)],fill=WOOD[0],width=5)
    goods(dr,kind,x0+40,x1-40,counter_y-6,seed)
    # side crates / barrel
    dr.rectangle([x0-6,base-84,x0+70,base-8],fill=WOOD[2])
    dr.line([(x0-6,base-84),(x0+70,base-8)],fill=WOOD[0],width=6)
    blob(dr,x1-34,base-52,36,52,BARK[2]); dr.rectangle([x1-70,base-84,x1+2,base-72],fill=INK)
    dr.rectangle([x1-70,base-34,x1+2,base-22],fill=INK)
    save(img,"stall",name,base,f"market stall variant, goods={kind}","blocking (counter foot-box)")

stall("stall_produce_b",800,640,41,"produce",(110,140,80,255))
stall("stall_cloth_b",768,660,42,"cloth",NAVY)
stall("stall_pottery_b",736,620,43,"pottery",(168,96,64,255))
stall("stall_bread_b",720,600,44,"bread",MUTED_RED)
stall("stall_herbs_b",700,620,45,"herbs",(70,112,56,255))
stall("stall_tools_b",780,640,46,"tools",(92,98,102,255))
stall("stall_flowers_b",740,640,47,"flowers",(200,150,160,255))
stall("stall_grain_b",820,660,48,"grain",(188,164,116,255))

# ---------- contact sheets ----------
def sheet(bg,path):
    cols=6; cellw,cellh=360,360
    rows=math.ceil(len(entries)/cols)
    img=Image.new("RGBA",(cols*cellw,rows*cellh),bg); dr=ImageDraw.Draw(img)
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",17)
    except Exception: font=ImageFont.load_default()
    tc=(30,30,30,255) if bg[0]>128 else (235,235,225,255)
    for i,e in enumerate(entries):
        sp=Image.open(os.path.join(ROOT,e["file"]))
        sp.thumbnail((cellw-24,cellh-52),Image.NEAREST)
        x=(i%cols)*cellw+(cellw-sp.width)//2; y=(i//cols)*cellh+8+(cellh-52-sp.height)
        img.alpha_composite(sp,(x,y))
        label=e["variant"]
        dr.text(((i%cols)*cellw+12,(i//cols)*cellh+cellh-34),label,fill=tc,font=font)
    img.convert("RGB").save(path)

sheet((246,244,238,255),os.path.join(ROOT,"contact-sheet-white.png"))
sheet((26,30,36,255),os.path.join(ROOT,"contact-sheet-dark.png"))

manifest={"pack":"ch1-repetition-variants","status":"candidate","integrated":False,
 "ppu":PPU,"art":"pure 2D isometric pixel art, hard alpha","count":len(entries),
 "palette_law":"white crystals only (none in pack); purple corruption only (none); red muted/heraldic small accents; navy cloth/banner only",
 "assets":entries}
with open(os.path.join(ROOT,"manifest.json"),"w") as f: json.dump(manifest,f,indent=1)
print(f"{len(entries)} assets")
