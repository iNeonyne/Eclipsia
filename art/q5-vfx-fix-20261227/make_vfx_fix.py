#!/usr/bin/env python3
"""Q-5 VFX P0 fix round — candidate only, no live integration.
Deterministic PIL generator, seed 20261227. Pure 2D, 256 PPU, hard alpha
{0,255} everywhere EXCEPT telegraph fill (deliberate capped-alpha hatch,
audit P0: overlaps must not white-out). Shapes are silhouette-first:
no friendly effect is a closed gold ring/oval any more.
"""
import json, math, os, random
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(20261227)

WHITE=(255,255,255,255); CRYSTAL=(238,240,248,255)
GOLD_L=(255,224,138,255); GOLD=(232,178,62,255); GOLD_D=(176,116,28,255)
PLUM=(58,38,66,255)
RED_L=(255,84,72,255); RED=(205,32,40,255); RED_D=(122,14,26,255)
CORAL=(255,82,71,255); EDGE_BRIGHT=(255,199,140,255); EDGE_DARK=(76,10,56,255)
PURP_L=(214,92,255,255); PURP=(128,44,196,255); PURP_D=(62,20,104,255); PURP_X=(24,10,40,255)
MINT=(150,220,170,255); MINT_L=(216,232,168,255); MINT_D=(70,140,95,255)
EMBER_L=(255,190,90,255); EMBER=(240,110,40,255); EMBER_D=(150,45,25,255)
VOID_RIM=(200,170,255,255); VOID_CORE=(16,8,32,255)
GREY=(120,118,128,255); DULL=(90,80,105,255)

def snap(v,g=4): return int(round(v/g)*g)
def P(pts): return [(snap(x),snap(y)) for x,y in pts]

def sector_pts(cx,cy,rx,ry,a0,a1,n=28):
    return [(cx+math.cos(a0+(a1-a0)*i/n)*rx, cy+math.sin(a0+(a1-a0)*i/n)*ry) for i in range(n+1)]

def annular(d,cx,cy,rx,ry,a0,a1,w_out,w_in,fill):
    """Annular sector ribbon between radii rx*w_in..rx*w_out (iso ry scaled)."""
    outer=sector_pts(cx,cy,rx*w_out,ry*w_out,a0,a1)
    inner=sector_pts(cx,cy,rx*w_in,ry*w_in,a1,a0)
    d.polygon(P(outer+inner),fill=fill)

def ribbon(d,cx,cy,rx,ry,a0,a1,thick,core=WHITE,mid=GOLD,outline=PLUM):
    annular(d,cx,cy,rx,ry,a0,a1,1.0+thick*0.55,1.0-thick*0.55,outline)
    annular(d,cx,cy,rx,ry,a0,a1,1.0+thick*0.38,1.0-thick*0.38,mid)
    annular(d,cx,cy,rx,ry,a0,a1,1.0+thick*0.16,1.0-thick*0.16,core)

def ray(d,cx,cy,ang,r0,r1,half_w,fill,ry_scale=1.0):
    px,py=-math.sin(ang),math.cos(ang)
    pts=[(cx+math.cos(ang)*r0+px*half_w, cy+math.sin(ang)*r0*ry_scale+py*half_w),
         (cx+math.cos(ang)*r1, cy+math.sin(ang)*r1*ry_scale),
         (cx+math.cos(ang)*r0-px*half_w, cy+math.sin(ang)*r0*ry_scale-py*half_w)]
    d.polygon(P(pts),fill=fill)

def shard(d,cx,cy,ang,length,width,fill,outline=PLUM):
    # elongated diamond pointing along ang
    ux,uy=math.cos(ang),math.sin(ang); px,py=-uy,ux
    for s,col in [(1.25,outline),(1.0,fill)]:
        pts=[(cx+ux*length*s,cy+uy*length*s),(cx+px*width*s,cy+py*width*s),
             (cx-ux*length*0.45*s,cy-uy*length*0.45*s),(cx-px*width*s,cy-py*width*s)]
        d.polygon(P(pts),fill=col)

def diamond(d,cx,cy,w,h,fill,outline=PLUM):
    for s,col in [(1.3,outline),(1.0,fill)]:
        d.polygon(P([(cx,cy-h*s),(cx+w*s,cy),(cx,cy+h*s),(cx-w*s,cy)]),fill=col)

def blob_pts(cx,cy,rx,ry,seed,irr=0.35,n=26):
    r=random.Random(seed); pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1-irr/2+r.random()*irr
        pts.append((cx+math.cos(a)*rx*k,cy+math.sin(a)*ry*k))
    return pts

def tendril(d,x0,y0,ang,length,w0,fill,seed=1,curl=0.6):
    r=random.Random(seed); pts_l=[];pts_r=[];x,y=x0,y0;a=ang
    steps=8
    for i in range(steps+1):
        t=i/steps; w=w0*(1-t*0.85)
        px,py=-math.sin(a),math.cos(a)
        pts_l.append((x+px*w,y+py*w)); pts_r.append((x-px*w,y-py*w))
        a+=curl/steps*(1 if seed%2 else -1)
        x+=math.cos(a)*length/steps; y+=math.sin(a)*length/steps*0.6
    d.polygon(P(pts_l+pts_r[::-1]),fill=fill)

def sheet(rows,cols,cw,ch):
    return Image.new("RGBA",(cols*cw,rows*ch),(0,0,0,0))
def cell(img,row,col,cw,ch):
    c=Image.new("RGBA",(cw,ch),(0,0,0,0)); return c,(col*cw,row*ch)
def paste(img,c,pos): img.alpha_composite(c,pos)
def save(img,name):
    img.save(os.path.join(OUT,name)); print(name,img.size); return name

# Envelope: scale per frame; peak frame is unique max area by construction.
ENV8=[0.35,0.55,0.78,1.0,0.72,0.48,0.30,0.16]      # peak f3
ENV6=[0.55,1.0,0.66,0.42,0.24,0.12]                # peak f1 (contact)
ENV7=[0.30,0.55,0.82,1.0,0.68,0.40,0.18]           # peak f3

# ---------- 1 Dawnbrand: ONE directional sweeping arc, origin pivot left ----------
# cell 512x384 (2x1.5u), pivot (0.16,0.5)=Elyra origin; arc opens right, leading edge thick
img=sheet(1,8,512,384)
for f,s in enumerate(ENV8):
    c,pos=cell(img,0,f,512,384); d=ImageDraw.Draw(c)
    ox,oy=82,192; rx,ry=300*s,148*s
    # sweeping crescent: annular sector -72..+72 deg, tapered by extra inner cut wedge
    ribbon(d,ox,oy,rx,ry,math.radians(-74),math.radians(74),0.20)
    # leading-edge shard cluster at arc tips + centre-front (direction read)
    for ang,ln in [(-74,28),(0,46),(74,28)]:
        a=math.radians(ang)
        shard(d,ox+math.cos(a)*rx,oy+math.sin(a)*ry,a,ln*s+8,13*s+3,CRYSTAL)
    # straight Radiance rays outward from origin through arc (never a ring/star centre)
    if f>=2:
        for ang in (-48,-24,0,24,48):
            a=math.radians(ang); ray(d,ox,oy,a,rx*0.55,rx*1.22,7*s+2,GOLD_L if f==3 else GOLD,ry_scale=ry/rx)
    if f>=5:  # dissipation: motes trail behind arc, shrinking
        r=random.Random(100+f)
        for i in range(10-(f-5)*3):
            a=math.radians(r.uniform(-70,70)); rr=rx*r.uniform(0.7,1.15)
            diamond(d,ox+math.cos(a)*rr,oy+math.sin(a)*rr*0.65,6,9,GOLD_L,PLUM)
    paste(img,c,pos)
save(img,"vfx_dawnbrand_directional_sheet.png")

# ---------- 2 Dual blades: 4 DISTINCT silhouettes, no closed oval ----------
# cell 384x320, pivot (0.5,0.5) Elyra centre; rows combo1 diag-down, combo2 diag-up,
# combo3 rising cross (narrow X), finisher twin crossing arcs (open, gaps at sides)
img=sheet(4,8,384,320)
for row in range(4):
    for f,s in enumerate(ENV8):
        c,pos=cell(img,row,f,384,320); d=ImageDraw.Draw(c); cx,cy=192,160
        if row==0:   # diagonal ribbon NW->SE (arc segment centred SE)
            ribbon(d,cx-40,cy-30,172*s,172*s,math.radians(-8),math.radians(96),0.16)
            shard(d,cx+95*s,cy+105*s,math.radians(55),40*s+6,11*s+2,CRYSTAL)
        elif row==1: # mirror diagonal SW->NE
            ribbon(d,cx-40,cy+30,172*s,172*s,math.radians(-96),math.radians(8),0.16)
            shard(d,cx+95*s,cy-105*s,math.radians(-55),40*s+6,11*s+2,CRYSTAL)
        elif row==2: # rising cross: two straight crossing shard-blades, vertical emphasis
            for ang in (math.radians(-52),math.radians(-128)):
                shard(d,cx,cy+26*s,ang,118*s+8,15*s+3,CRYSTAL)
                ray(d,cx,cy+26*s,ang,20*s,150*s,7*s+2,GOLD)
            diamond(d,cx,cy-104*s,9*s+3,18*s+4,WHITE)
        else:        # finisher: twin OPEN arcs crossing top/bottom, side gaps (not oval)
            ribbon(d,cx,cy,165*s,105*s,math.radians(-160),math.radians(-20),0.15)
            ribbon(d,cx,cy,165*s,105*s,math.radians(20),math.radians(160),0.15)
            for ang in (-90,90):
                a=math.radians(ang); shard(d,cx,cy+math.sin(a)*100*s,a,32*s+6,12*s+2,CRYSTAL)
        paste(img,c,pos)
save(img,"vfx_dual_blade_distinct_sheet.png")

# ---------- 3 Hit feedback: hit fan / crit cross-star+broken arcs / block plate / hurt inward shards ----------
# cell 256x256 contact pivot centre; 6f, peak f1 = damage tick
img=sheet(4,6,256,256)
for row in range(4):
    for f,s in enumerate(ENV6):
        c,pos=cell(img,row,f,256,256); d=ImageDraw.Draw(c); cx,cy=128,128
        if row==0:   # hit: directional burst along +x impact normal (asymmetric)
            for ang,ln in [(-52,70),(-26,95),(0,112),(26,95),(52,70)]:
                a=math.radians(ang); ray(d,cx,cy,a,14,ln*s+8,11*s+2,WHITE if ang==0 else GOLD_L)
            diamond(d,cx,cy,12*s+3,16*s+3,WHITE)
        elif row==1: # crit: cross-star + 4 BROKEN ring arcs (gaps; never full ring)
            for ang in (0,90,180,270):
                a=math.radians(ang); ray(d,cx,cy,a,10,108*s+8,13*s+3,WHITE)
            for ang in (45,135,225,315):
                a=math.radians(ang); ray(d,cx,cy,a,10,66*s+6,8*s+2,GOLD_L)
            for a0 in (18,108,198,288):
                annular(d,cx,cy,92*s+10,92*s+10,math.radians(a0),math.radians(a0+54),1.06,0.94,GOLD)
        elif row==2: # block: flat vertical shield plate + sparks deflected sideways/up-down
            w,h=16*s+6,88*s+14
            d.polygon(P([(cx-w-6,cy-h),(cx+w+6,cy-h*0.8),(cx+w+6,cy+h*0.8),(cx-w-6,cy+h)]),fill=PLUM)
            d.polygon(P([(cx-w,cy-h*0.92),(cx+w,cy-h*0.74),(cx+w,cy+h*0.74),(cx-w,cy+h*0.92)]),fill=CRYSTAL)
            d.polygon(P([(cx-4,cy-h*0.7),(cx+5,cy-h*0.6),(cx+5,cy+h*0.6),(cx-4,cy+h*0.7)]),fill=GOLD_L)
            for ang in (-115,-80,80,115):
                a=math.radians(ang); ray(d,cx-w,cy,a,8,56*s+8,5*s+1,GOLD_L)
        else:        # hurt: inward red shards pointing AT centre, no ring, no ground shape
            for i in range(8):
                a=2*math.pi*i/8+0.39; rr=(86-26*s)
                shard(d,cx+math.cos(a)*rr,cy+math.sin(a)*rr,a+math.pi,42*s+8,6*s+2,RED_L if i%2 else RED)
            diamond(d,cx,cy,9,12,RED_D)
        paste(img,c,pos)
save(img,"vfx_hit_feedback_distinct_sheet.png")

# ---------- 4 Heal SPLIT: ground broken rune ring (mint-dominant) + motes above ----------
# ground cell 512x320 foot pivot centre; 8f loop, 6 separated arc segments + rune diamonds
img=sheet(1,8,512,320)
for f in range(8):
    c,pos=cell(img,0,f,512,320); d=ImageDraw.Draw(c); cx,cy=256,160; rx,ry=205,102
    rot=f*math.radians(7.5)  # slow; segment period 60deg, 8f*7.5=60 => seamless loop
    for i in range(6):
        a0=rot+math.radians(i*60+7); a1=rot+math.radians(i*60+53)
        annular(d,cx,cy,rx,ry,a0,a1,1.07,0.93,PLUM)
        annular(d,cx,cy,rx,ry,a0,a1,1.045,0.955,MINT_D)
        annular(d,cx,cy,rx,ry,a0,a1,1.02,0.98,MINT)
        am=rot+math.radians(i*60)
        diamond(d,cx+math.cos(am)*rx,cy+math.sin(am)*ry,11,16,MINT_L)
    paste(img,c,pos)
save(img,"vfx_heal_ring_ground_sheet.png")

img=sheet(1,8,512,320)  # motes layer (above actors): rising mint motes + hovering white shard
for f in range(8):
    c,pos=cell(img,0,f,512,320); d=ImageDraw.Draw(c); cx,cy=256,160
    r=random.Random(7)
    for i in range(14):
        bx=cx+r.uniform(-170,170); ph=(f/8+r.random())%1.0
        y=cy+70-ph*190; x=bx+math.sin(ph*6+i)*10
        diamond(d,x,y,5+3*(1-ph),8+4*(1-ph),MINT_L if i%3 else MINT)
    bob=math.sin(f/8*2*math.pi)*8
    shard(d,cx,cy-92+bob,math.radians(-90),30,11,CRYSTAL)
    paste(img,c,pos)
save(img,"vfx_heal_motes_above_sheet.png")

# ---------- 5 Cleanse SPLIT: irregular pool (ground) + thin broken edge (above decorative) ----------
img=sheet(1,8,640,384)
for f in range(8):
    c,pos=cell(img,0,f,640,384); d=ImageDraw.Draw(c); cx,cy=320,192
    shrink=1-f*0.115
    if shrink>0.18:
        d.polygon(P(blob_pts(cx,cy,275*shrink,150*shrink,seed=42,irr=0.4)),fill=PURP_X)
        d.polygon(P(blob_pts(cx,cy,248*shrink,134*shrink,seed=43,irr=0.45)),fill=PURP_D)
        d.polygon(P(blob_pts(cx,cy,180*shrink,86*shrink,seed=44,irr=0.5)),fill=PURP)
        # cracks: dark jagged lines widening as it breaks
        r=random.Random(9)
        for i in range(5):
            a=r.uniform(0,6.28); x,y=cx,cy; pts=[(x,y)]
            for k in range(4):
                x+=math.cos(a+r.uniform(-.5,.5))*55*shrink; y+=math.sin(a)*26*shrink; pts.append((x,y))
            d.line(P(pts),fill=PURP_X,width=4+f*2)
    # dull fragments fall outward-down, desaturated (reward = normality, no sparkle/star)
    r=random.Random(50)
    for i in range(16):
        a=r.uniform(0,6.28); rr=min(235,(60+f*26)*r.uniform(0.6,1.25))
        x=cx+math.cos(a)*rr; y=cy+math.sin(a)*rr*0.5+f*7
        sz=max(3,13-f*1.4)
        d.polygon(P([(x,y-sz),(x+sz,y),(x+sz*0.4,y+sz),(x-sz,y+sz*0.5)]),fill=DULL if i%2 else GREY)
    paste(img,c,pos)
save(img,"vfx_cleanse_pool_ground_sheet.png")

img=sheet(1,8,640,384)  # edge: thin BROKEN gold ring expanding, gaps; ends thin (normality)
for f,s in enumerate([0.25,0.45,0.65,0.85,1.0,1.0,0.98,0.95]):
    c,pos=cell(img,0,f,640,384); d=ImageDraw.Draw(c); cx,cy=320,192
    thick=0.05 if f<5 else 0.028
    for i in range(8):
        a0=math.radians(i*45+6); a1=math.radians(i*45+39)
        annular(d,cx,cy,275*s,138*s,a0,a1,1+thick,1-thick,PLUM)
        annular(d,cx,cy,275*s,138*s,a0,a1,1+thick*0.55,1-thick*0.55,GOLD_L if f==4 else GOLD)
    if f>=5:  # ordinary light motes, mint/grey, low
        r=random.Random(60+f)
        for i in range(8):
            diamond(d,cx+r.uniform(-220,220),cy+r.uniform(-80,80),5,7,MINT_L)
    paste(img,c,pos)
save(img,"vfx_cleanse_edge_sheet.png")

# ---------- 6 Boss telegraph SPLIT fill / edge (states, tick-driven, NOT fps flipbook) ----------
# rows sweep sector (apex pivot 0.22,0.5) / slam circle (centre pivot); cols state
# 0 fill 1 warn 2 lock 3 hold. Geometry full-size from state 0, never grows.
def boss_geom(row):
    if row==0: return (141,192,405,168,-65,65)   # apex cx,cy,rx,ry,deg0,deg1 (130deg sweep)
    return (320,192,265,132,0,360)
img=sheet(2,4,640,384)
for row in range(2):
    cx,cy,rx,ry,a0d,a1d=boss_geom(row)
    for st in range(4):
        mask=Image.new("L",(640,384),0); md=ImageDraw.Draw(mask)
        if row==0:
            md.polygon(P([(cx,cy)]+sector_pts(cx,cy,rx,ry,math.radians(a0d),math.radians(a1d),36)),fill=255)
        else:
            md.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=255)
        # capped-alpha Bayer-ish checker hatch; density rises with state, alpha cap 0.62
        hatch=Image.new("RGBA",(640,384),(0,0,0,0)); hd=ImageDraw.Draw(hatch)
        cellsz=16; base_a=[70,95,125,140][st]; hi_a=[110,140,158,158][st]  # <=158/255=0.62
        for yy in range(0,384,cellsz):
            for xx in range(0,640,cellsz):
                a=hi_a if ((xx//cellsz+yy//cellsz)%2==0) else base_a
                hd.rectangle([xx,yy,xx+cellsz-1,yy+cellsz-1],fill=(CORAL[0],CORAL[1],CORAL[2],a))
        c=Image.new("RGBA",(640,384),(0,0,0,0))
        c.paste(hatch,(0,0),mask)
        # shrinking inner progress shape (charging read) — pattern, not footprint change
        if st<3:
            k=0.25+0.25*st; d=ImageDraw.Draw(c)
            if row==0:
                annular(d,cx,cy,rx*k,ry*k,math.radians(a0d),math.radians(a1d),1.03,0.97,(255,199,140,150))
            else:
                d.ellipse([cx-rx*k,cy-ry*k,cx+rx*k,cy+ry*k],outline=(255,199,140,150),width=6)
        paste(img,c,(st*640,row*384))
save(img,"vfx_boss_telegraph_fill_sheet.png")

img=sheet(2,4,640,384)  # edge renderer: two-tone, lock = thick solid + ticks (pattern change)
for row in range(2):
    cx,cy,rx,ry,a0d,a1d=boss_geom(row)
    for st in range(4):
        c,pos=cell(img,row,st,640,384); d=ImageDraw.Draw(c)
        w_dark=[12,14,22,22][st]; w_bright=[5,6,10,10][st]
        if row==0:
            arc=sector_pts(cx,cy,rx,ry,math.radians(a0d),math.radians(a1d),40)
            outline=[(cx,cy)]+arc+[(cx,cy)]
        else:
            outline=sector_pts(cx,cy,rx,ry,0,2*math.pi,64)
        d.line(P(outline),fill=EDGE_DARK,width=w_dark,joint="curve")
        d.line(P(outline),fill=EDGE_BRIGHT,width=w_bright,joint="curve")
        if st>=2:  # lock ticks pointing inward — visible in greyscale, pattern change
            n=9 if row==0 else 12
            for i in range(n):
                a=math.radians(a0d+(a1d-a0d)*(i/(n-1) if row==0 else i/n))
                x1,y1=cx+math.cos(a)*rx,cy+math.sin(a)*ry
                x2,y2=cx+math.cos(a)*(rx-34),cy+math.sin(a)*(ry-17)
                d.line(P([(x1,y1),(x2,y2)]),fill=EDGE_BRIGHT,width=8)
        paste(img,c,pos)
save(img,"vfx_boss_telegraph_edge_sheet.png")

# boss impact: IRREGULAR corruption mass + tendrils + eyes + lingering residue (not Void ovals)
img=sheet(2,8,640,384)
for row in range(2):
    for f,s in enumerate([0.45,0.8,1.0,0.92,0.8,0.66,0.52,0.4]):
        c,pos=cell(img,row,f,640,384); d=ImageDraw.Draw(c)
        if row==0: cx,cy,rx,ry=340,192,240,118
        else: cx,cy,rx,ry=320,192,255,128
        # tendrils first (behind mass), asymmetric
        for i,ang in enumerate([-150,-95,-40,15,70,125,170]):
            tendril(d,cx+math.cos(math.radians(ang))*rx*0.55*s,cy+math.sin(math.radians(ang))*ry*0.55*s,
                    math.radians(ang),105*s,20*s+4,PURP_D,seed=20+i*3+row,curl=0.9)
        d.polygon(P(blob_pts(cx,cy,rx*s,ry*s,seed=70+row,irr=0.42)),fill=PURP_X)
        d.polygon(P(blob_pts(cx,cy,rx*0.82*s,ry*0.82*s,seed=71+row,irr=0.48)),fill=PURP_D)
        d.polygon(P(blob_pts(cx,cy,rx*0.55*s,ry*0.55*s,seed=72+row,irr=0.55)),fill=PURP)
        for i,ang in enumerate([-130,-70,-15,45,100,155]):
            tendril(d,cx+math.cos(math.radians(ang))*rx*0.4*s,cy+math.sin(math.radians(ang))*ry*0.4*s,
                    math.radians(ang),150*s,13*s+3,PURP,seed=30+i*5+row,curl=1.1)
        # eyes (corruption tell) — fade last frames
        if f<6:
            r=random.Random(80+row)
            for i in range(5):
                ex=cx+r.uniform(-0.5,0.5)*rx*s; ey=cy+r.uniform(-0.45,0.45)*ry*s
                d.ellipse([ex-13,ey-8,ex+13,ey+8],fill=PURP_L)
                d.ellipse([ex-4,ey-6,ex+4,ey+6],fill=PURP_X)
        # residue fragments linger to last frame
        r=random.Random(90+row)
        for i in range(14):
            a=r.uniform(0,6.28); rr=r.uniform(0.5,1.15)*rx
            x=cx+math.cos(a)*rr; y=cy+math.sin(a)*rr*0.5+f*4
            sz=max(3,12-f)
            d.polygon(P([(x,y-sz),(x+sz,y),(x,y+sz),(x-sz,y)]),fill=DULL if i%3 else PURP_D)
        paste(img,c,pos)
save(img,"vfx_boss_impact_corruption_sheet.png")

# ---------- 7 Dash: ground streaks only, 5f/250ms, no diamond stamps ----------
img=sheet(1,5,512,256)
for f,s in enumerate([1.0,0.8,0.58,0.36,0.16]):
    c,pos=cell(img,0,f,512,256); d=ImageDraw.Draw(c)
    for i,yy in enumerate([70,108,148,186]):
        ln=(360-i*45)*s; x0=430-ln
        d.polygon(P([(x0,yy-7*s-2),(430,yy),(x0,yy+7*s+2)]),fill=PLUM)
        d.polygon(P([(x0+14,yy-4*s-1),(422,yy),(x0+14,yy+4*s+1)]),fill=CRYSTAL if i%2 else GOLD_L)
    shard(d,448,128,0,34*s+6,12*s+3,WHITE)  # shard head at Elyra feet origin end
    paste(img,c,pos)
save(img,"vfx_dash_streaks_sheet.png")

# ---------- 8 V-04 ambient / shadow / dissolve ----------
img=sheet(4,6,256,256)  # rows dust dots / leaf / ash rising / pollen; distinct shapes
for row in range(4):
    for f in range(6):
        c,pos=cell(img,row,f,256,256); d=ImageDraw.Draw(c); r=random.Random(200+row)
        for i in range(12):
            bx,by=r.uniform(20,236),r.uniform(20,236)
            if row==0: x,y=bx+f*7,by+math.sin(f+i)*4; d.rectangle([x-3,y-3,x+3,y+3],fill=GREY)
            elif row==1: x,y=bx+math.sin(f*1.2+i)*14,by+f*9
            elif row==2: x,y=bx+math.sin(f+i)*8,by-f*11
            else: x,y=bx+f*5,by+math.cos(f+i)*10
            x=24+(x-24)%208; y=24+(y-24)%208
            if row==1: diamond(d,x,y,7,12,MINT_D)
            elif row==2: d.polygon(P([(x,y-8),(x+6,y+5),(x-6,y+5)]),fill=DULL)
            elif row==3: diamond(d,x,y,5,7,MINT_L)
        paste(img,c,pos)
save(img,"vfx_ambient_sheet.png")

img=sheet(1,1,256,128); d=ImageDraw.Draw(img)
d.ellipse([28,34,228,94],fill=(20,16,28,120)); d.ellipse([58,44,198,84],fill=(20,16,28,90))
save(img,"vfx_shadow_blob.png")

img=sheet(1,6,256,320)  # dissolve: silhouette breaks bottom-up into fragments
for f in range(6):
    c,pos=cell(img,0,f,256,320); d=ImageDraw.Draw(c); cx=128
    top=40+f*34  # remaining body shrinks upward
    if f<5:
        d.polygon(P([(cx-42,300),(cx-30,top+60),(cx,top),(cx+30,top+60),(cx+42,300)]),fill=PLUM)
        d.polygon(P([(cx-34,296),(cx-24,top+64),(cx,top+12),(cx+24,top+64),(cx+34,296)]),fill=GREY)
    r=random.Random(300)
    for i in range(6+f*5):
        x=cx+r.uniform(-70,70); y=min(288,top+70+r.uniform(0,60)+f*10)
        sz=max(3,11-f)
        d.polygon(P([(x,y-sz),(x+sz,y),(x,y+sz),(x-sz,y)]),fill=GOLD if i%3==0 else GREY)
    paste(img,c,pos)
save(img,"vfx_dissolve_sheet.png")

# ---------- 9 Element identity board (future forms locked now; art direction, not canon) ----------
# Radiance rays / Ember tongues / Void inverted collapse / Corruption growth — greyscale-distinct
img=sheet(1,4,384,320)
labels=["radiance","ember","void","corruption"]
for col in range(4):
    c,pos=cell(img,0,col,384,320); d=ImageDraw.Draw(c); cx,cy=192,170
    if col==0:
        for i in range(12):
            a=2*math.pi*i/12; ray(d,cx,cy,a,34,138 if i%2==0 else 96,10,GOLD_L if i%2==0 else GOLD)
        diamond(d,cx,cy,26,36,WHITE)
    elif col==1:
        for i,dx in enumerate([-95,-48,0,48,95]):
            h=[110,165,205,155,100][i]
            pts=[(cx+dx-26,cy+95),(cx+dx-14,cy+95-h*0.55),(cx+dx+16,cy+95-h),(cx+dx+24,cy+95-h*0.4),(cx+dx+26,cy+95)]
            d.polygon(P(pts),fill=EMBER_D)
            pts2=[(cx+dx-15,cy+95),(cx+dx-6,cy+95-h*0.45),(cx+dx+10,cy+95-h*0.78),(cx+dx+15,cy+95)]
            d.polygon(P(pts2),fill=EMBER)
            pts3=[(cx+dx-7,cy+95),(cx+dx+3,cy+95-h*0.45),(cx+dx+8,cy+95)]
            d.polygon(P(pts3),fill=EMBER_L)
    elif col==2:  # dark core, bright rim, inward chevrons (collapse, symmetric, no residue)
        d.ellipse([cx-105,cy-105,cx+105,cy+105],fill=VOID_RIM)
        d.ellipse([cx-88,cy-88,cx+88,cy+88],fill=VOID_CORE)
        for i in range(8):
            a=2*math.pi*i/8
            shard(d,cx+math.cos(a)*128,cy+math.sin(a)*128,a+math.pi,26,10,VOID_RIM,outline=VOID_CORE)
        diamond(d,cx,cy,14,20,VOID_RIM,outline=VOID_CORE)
    else:
        for i,ang in enumerate([-160,-105,-50,5,60,120,175]):
            tendril(d,cx,cy+40,math.radians(ang),135,22,PURP_D,seed=400+i,curl=1.0)
        d.polygon(P(blob_pts(cx,cy+30,105,72,seed=410,irr=0.45)),fill=PURP_X)
        d.polygon(P(blob_pts(cx,cy+30,80,54,seed=411,irr=0.5)),fill=PURP)
        for ex,ey in [(cx-34,cy+18),(cx+28,cy+38),(cx+2,cy-2)]:
            d.ellipse([ex-15,ey-9,ex+15,ey+9],fill=PURP_L); d.ellipse([ex-4,ey-7,ex+4,ey+7],fill=PURP_X)
    paste(img,c,pos)
save(img,"element_identity_board.png")

# ---------- 10 Reduced-effects sample sheet ----------
# rows: dawnbrand rays-only(no white peak) / crit no arcs / hurt fewer shards /
# heal static ring / dash 4 stamps / boss impact halved fragments
img=sheet(6,4,384,256)
for row in range(6):
    for f,s in enumerate([0.5,0.85,1.0,0.55]):
        c,pos=cell(img,row,f,384,256); d=ImageDraw.Draw(c); cx,cy=192,128
        if row==0:
            ribbon(d,70,cy,240*s,102*s,math.radians(-70),math.radians(70),0.15,core=GOLD_L,mid=GOLD)
        elif row==1:
            for ang in (0,90,180,270):
                ray(d,cx,cy,math.radians(ang),10,88*s+6,11,GOLD_L)
        elif row==2:
            for i in range(4):
                a=2*math.pi*i/4+0.78
                shard(d,cx+math.cos(a)*70,cy+math.sin(a)*70,a+math.pi,30*s+6,10,RED)
        elif row==3:
            for i in range(6):
                a0=math.radians(i*60+7); a1=math.radians(i*60+53)
                annular(d,cx,cy,150,75,a0,a1,1.05,0.95,MINT_D)
                annular(d,cx,cy,150,75,a0,a1,1.02,0.98,MINT)
        elif row==4:
            for i in range(4):
                diamond(d,300-i*62,cy,10,16,CRYSTAL)
        else:
            d.polygon(P(blob_pts(cx,cy,140*s,70*s,seed=70,irr=0.42)),fill=PURP_D)
            d.polygon(P(blob_pts(cx,cy,95*s,48*s,seed=71,irr=0.48)),fill=PURP)
        paste(img,c,pos)
save(img,"vfx_reduced_effects_sheet.png")
print("done")
