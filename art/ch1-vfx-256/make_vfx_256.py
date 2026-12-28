#!/usr/bin/env python3
"""Eclipsia Ch1 VFX re-author @256 PPU. Pure 2D, hard alpha (0/255 only),
palette-clean: white crystal + gold Radiance, red=danger only, purple=corruption only.
Distance-field shapes quantized into flat bands (no gradients, no AA)."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
PPU = 256

# ---- locked palettes (RGBA) ----
W   = (255,255,255,255)  # crystal core
W2  = (238,240,248,255)  # crystal shade
G1  = (255,224,138,255)  # pale gold
G2  = (232,178, 62,255)  # gold
G3  = (176,116, 28,255)  # deep gold edge
PL  = ( 58, 38, 66,255)  # plum outline (white-on-white readability)
R1  = (255, 84, 72,255)  # danger bright
R2  = (205, 32, 40,255)  # danger mid
R3  = (122, 14, 26,255)  # danger dark / edge
R4  = ( 70,  8, 18,255)  # danger darkest hatch
P1  = (214, 92,255,255)  # corruption magenta edge
P2  = (128, 44,196,255)  # corruption mid
P3  = ( 62, 20,104,255)  # corruption dark
P4  = ( 24, 10, 40,255)  # corruption core black-violet
TR  = (0,0,0,0)

def canvas(w,h): return np.zeros((h,w,4),dtype=np.uint8)
def grid(w,h):
    y,x=np.mgrid[0:h,0:w].astype(np.float64); return x,y
def put(img,mask,col):
    img[mask]=col
def save(img,name):
    Image.fromarray(img,'RGBA').save(os.path.join(OUT,name)); return name
def sheet(cells):  # cells: list of rows, each list of arrays same size
    rows=len(cells); cols=len(cells[0]); h,w=cells[0][0].shape[:2]
    s=canvas(w*cols,h*rows)
    for r,row in enumerate(cells):
        for c,cell in enumerate(row): s[r*h:(r+1)*h,c*w:(c+1)*w]=cell
    return s

def crescent(w,h,cx,cy,rad,thick,a0,a1,flip=1):
    """Tapered arc band. Returns signed band coordinate t in [-1,1] inside, angle frac."""
    x,y=grid(w,h); dx=x-cx; dy=(y-cy)*1.55  # iso squash
    r=np.hypot(dx,dy); ang=np.arctan2(-dy*flip,dx)  # screen-up positive
    # normalize angle into [a0,a1] sweep
    span=a1-a0
    rel=((ang-a0)%(2*math.pi))
    frac=rel/span
    taper=np.sin(np.clip(frac,0,1)*math.pi)**0.65
    half=(thick/2)*np.maximum(taper,0.001)
    t=(r-rad)/np.maximum(half,0.001)
    inside=(frac>=0)&(frac<=1)&(np.abs(t)<=1)&(taper>0.02)
    return inside,t,frac

def paint_blade(img,inside,t):
    a=np.abs(t)
    put(img,inside&(a>0.82),PL)          # outline band
    put(img,inside&(a<=0.82)&(a>0.58),G3)
    put(img,inside&(a<=0.58)&(a>0.34),G2)
    put(img,inside&(a<=0.34)&(a>0.14),G1)
    put(img,inside&(a<=0.14),W)
    # crystal facet ticks: darker gold notches along outer band
    x,y=grid(img.shape[1],img.shape[0])
    put(img,inside&(a>0.58)&(a<=0.82)&(((x//14)+(y//14))%7==0),G2)

def shards(img,pts,size,col_core=W,col_edge=PL):
    """Diamond crystal shards at pts [(x,y,scale)]."""
    h,w=img.shape[:2]; x,y=grid(w,h)
    for (px,py,s) in pts:
        d=np.abs(x-px)/(size*s)+np.abs(y-py)/(size*1.7*s)
        put(img,d<=1.0,col_edge); put(img,d<=0.72,col_core); put(img,d<=0.34,W)

def iso_ellipse(w,h,cx,cy,rx):
    x,y=grid(w,h); return np.hypot((x-cx)/rx,(y-cy)/(rx*0.5))  # normalized r

# ================= 1. DAWNBRAND ARC (2 crossing arcs) =================
def dawnbrand():
    w,h=512,384; frames=[]
    prog=[0.18,0.45,0.75,1.0,0.92,0.70,0.42,0.16]
    for i,p in enumerate(prog):
        img=canvas(w,h); cx,cy=w/2,h/2+10
        # main arc sweeps upper-right, second crosses lower-left, completes at peak
        span=math.radians(185)*min(p*1.25,1)
        ins,t,_=crescent(w,h,cx,cy,138,62*p+10,math.radians(-95),math.radians(-95)+span)
        paint_blade(img,ins,t)
        p2=max(0.0,(p-0.25)/0.75)
        if p2>0:
            span2=math.radians(175)*min(p2*1.3,1)
            ins2,t2,_=crescent(w,h,cx,cy,104,46*p2+8,math.radians(85),math.radians(85)+span2)
            paint_blade(img,ins2,t2)
        # shard motes trailing arc tips
        n=int(3+7*p); pts=[]
        for k in range(n):
            a=math.radians(-95)+span*(k/max(n-1,1)); rr=138+34+((k*37)%25)
            pts.append((cx+rr*math.cos(a),cy-rr*math.sin(a)/1.55,0.5+0.5*((k*29)%10)/10))
        shards(img,pts,11)
        frames.append(img)
    return [frames],(w,h)

# ================= 2. DUAL-BLADE RIBBONS (4 combo rows) =================
def dual():
    w,h=384,320; rows=[]
    # row: (start angle deg, sweep deg, radius, flip)
    specs=[(-80,160,112,1),(100,160,112,1),(-160,140,118,1),(-30,300,104,1)]  # L->R, R->L, rising, finisher spin
    prog=[0.25,0.6,1.0,0.85,0.5,0.22]
    for (a0d,sweep,rad,fl) in specs:
        row=[]
        for p in prog:
            img=canvas(w,h); cx,cy=w/2,h/2+6
            span=math.radians(abs(sweep))*min(p*1.3,1)
            a0=math.radians(a0d) if sweep>0 else math.radians(a0d)-span
            ins,t,frac=crescent(w,h,cx,cy,rad,44*p+8,a0,a0+span)
            paint_blade(img,ins,t)
            # twin echo ribbon inside (second blade), offset radius, thinner
            ins2,t2,_=crescent(w,h,cx,cy,rad-42,20*p+5,a0+span*0.12,a0+span*0.92)
            a=np.abs(t2)
            put(img,ins2&(a>0.7),PL); put(img,ins2&(a<=0.7)&(a>0.35),G1); put(img,ins2&(a<=0.35),W)
            pts=[]
            for k in range(int(2+5*p)):
                aa=a0+span*k/max(int(2+5*p)-1,1)
                pts.append((cx+(rad+26)*math.cos(aa),cy-(rad+26)*math.sin(aa)/1.55,0.45))
            shards(img,pts,9)
            row.append(img)
        rows.append(row)
    return rows,(w,h)

# ================= 3. SANCTUARY HEAL RING (loop) =================
def heal():
    w,h=512,320; frames=[]
    for i in range(8):
        img=canvas(w,h); cx,cy=w/2,h/2+34
        ph=i/8
        # rising light columns (banded, behind ring) - drawn first
        x,y=grid(w,h)
        streaks=[]
        for k in range(9):
            sx=cx-160+((k*43)%320); sy=cy-20-((i*26+k*61)%140)
            streaks.append((sx,sy,0.55))
        shards(img,streaks,7,G1,G3)
        # iso rings: outer gold, inner white, pulsing radius
        for (rx,cols) in [(196+8*math.sin(ph*2*math.pi),(PL,G3,G2,G1,W)),
                          (150+6*math.sin(ph*2*math.pi+1.2),(PL,G2,G1,W,W))]:
            r=iso_ellipse(w,h,cx,cy,rx); d=np.abs(r-1)*rx
            put(img,d<13,cols[0]); put(img,d<10,cols[1]); put(img,d<7,cols[2])
            put(img,d<4,cols[3]); put(img,d<2,cols[4])
        # rune diamonds on outer ring, rotating
        pts=[]
        for k in range(8):
            a=ph*2*math.pi+k*math.pi/4
            pts.append((cx+196*math.cos(a),cy+98*math.sin(a),0.8))
        shards(img,pts,12,G1,PL)
        # rising motes
        pts=[]
        for k in range(14):
            mx=cx-170+((k*67)%340); my=cy-((i*30+k*47)%150)
            pts.append((mx,my,0.35+0.3*((k*31)%10)/10))
        shards(img,pts,9,W,G3)
        # central shard bobbing
        shards(img,[(cx,cy-64+8*math.sin(ph*2*math.pi),1.5)],16,G1,PL)
        frames.append(img)
    return [frames],(w,h)

# ================= 4. ENEMY TELEGRAPHS (red only, drawn==true) =================
def telegraph_shape(kind,w,h):
    x,y=grid(w,h); cx,cy=w/2,h/2
    if kind=='circle': return iso_ellipse(w,h,cx,cy,200)<=1
    if kind=='targeted': # iso diamond
        return (np.abs(x-cx)/190+np.abs(y-cy)/95)<=1
    if kind=='lane':
        dx,dy=x-cx,y-cy
        along=(dx+2*dy)/math.sqrt(5)*2.236/2  # projection on iso axis (2,1)/sqrt5 scaled
        along=(2*dx+dy)/math.sqrt(5)
        perp=(-dx+2*dy)/math.sqrt(5)
        return (np.abs(perp)<=46)&(np.abs(along)<=205)
    if kind=='cone':
        dx=x-(cx-170); dy=(y-cy)*2.0
        r=np.hypot(dx,dy); ang=np.abs(np.arctan2(dy,dx))
        return (r<=360)&(ang<=math.radians(34))&(dx>=0)
    raise ValueError(kind)

def edge_of(mask):
    m=mask.copy()
    er=np.ones_like(m); er[1:,:]&=m[:-1,:]; er[:-1,:]&=m[1:,:]; er[:,1:]&=m[:,:-1]; er[:,:-1]&=m[:,1:]
    # thicken edge: two erosion passes
    m2=er.copy(); er2=np.ones_like(m2); er2[1:,:]&=m2[:-1,:]; er2[:-1,:]&=m2[1:,:]; er2[:,1:]&=m2[:,:-1]; er2[:,:-1]&=m2[:,1:]
    return m & ~er2

def telegraphs():
    w,h=512,320; rows=[]
    x,y=grid(w,h)
    for kind in ['circle','cone','lane','targeted']:
        shape=telegraph_shape(kind,w,h); edge=edge_of(shape)
        # iso hatch inside only: diagonal stripes in ground space
        hatch=(((x+2*y)//22)%2==0)
        row=[]
        # stages: 0 fill-in, 1 warn, 2 lock (bright edge+pulse), 3 active flash
        fills=[0.35,0.65,1.0,1.0]
        for s in range(4):
            img=canvas(w,h)
            if kind=='circle':
                r=iso_ellipse(w,h,w/2,h/2,200); inner=shape&(r<=fills[s])
            elif kind=='targeted':
                d=np.abs(x-w/2)/190+np.abs(y-h/2)/95; inner=shape&(d<=fills[s])
            elif kind=='lane':
                inner=shape&(((2*(x-w/2)+(y-h/2))/math.sqrt(5))<=-205+410*fills[s])
            else:
                dx=x-(w/2-170); dy=(y-h/2)*2; inner=shape&(np.hypot(dx,dy)<=360*fills[s])
            put(img,shape,R4)                       # true area always fully marked dark
            put(img,shape&hatch,R3)
            put(img,inner,R2); put(img,inner&hatch,R3)
            put(img,edge,R3 if s<2 else R1)         # lock = bright edge
            if s==3: put(img,inner,R1); put(img,inner&hatch,R2); put(img,edge,W if False else R1)
            # direction ticks inside boundary only (cone/lane arrowhead zone)
            row.append(img)
        rows.append(row)
    return rows,(w,h)

# ================= 5. BOSS SWEEP / SLAM =================
def boss():
    w,h=640,384; rows=[]
    x,y=grid(w,h); cx,cy=w/2,h/2
    # sweep: wide iso sector; slam: big circle
    dx=x-cx; dy=(y-cy)*2.0; r=np.hypot(dx,dy); ang=np.arctan2(dy,dx)
    sweep=(r<=285)&(r>=48)&(np.abs(ang)<=math.radians(74))
    slam=iso_ellipse(w,h,cx,cy,240)<=1
    for shape in [sweep,slam]:
        edge=edge_of(shape); hatch=(((x+2*y)//24)%2==0); row=[]
        # cols 0-3 telegraph (red), 4 impact, 5 dissipate
        for s in range(6):
            img=canvas(w,h)
            if s<4:
                f=[0.3,0.55,0.85,1.0][s]
                if shape is sweep: inner=shape&(np.abs(ang)<=math.radians(74)*f)
                else: inner=shape&(iso_ellipse(w,h,cx,cy,240)<=f)
                put(img,shape,R4); put(img,shape&hatch,R3)
                put(img,inner,R2); put(img,inner&hatch,R3)
                put(img,edge,R1 if s==3 else R3)
            else:
                # corruption impact fills FULL true shape, irregular cracks
                crack=(((x*3+y*7)//17)%11==0)|(((x-y*2)//23)%13==0)
                blotch=(((x//34)*7+(y//17)*13)%5<2)
                put(img,shape,P3); put(img,shape&blotch,P2)
                put(img,shape&crack,P4)
                put(img,edge,P1)
                if s==4:
                    # corruption spikes/shards bursting inside shape
                    pts=[(cx+((k*89)%360-180),cy+((k*57)%160-80),0.7) for k in range(10)]
                    # clip shards to shape by re-masking after
                    before=img.copy(); shards(img,pts,15,P2,P4)
                    img[~shape]=before[~shape]
                    put(img,edge,P1)
                else:
                    put(img,shape&(((x//18)+(y//18))%3==0),P4)  # breaking up
            row.append(img)
        rows.append(row)
    return rows,(w,h)

# ================= 6. HIT FLASH / DAMAGE FEEDBACK =================
def hit():
    w,h=256,256; rows=[]
    x,y=grid(w,h); cx,cy=w/2,h/2
    # row0 hit spark (white/gold starburst), row1 crit (bigger, gold ring), row2 player hurt (red shards inward)
    for kind in ['hit','crit','hurt']:
        row=[]
        for i in range(6):
            p=[0.3,0.7,1.0,0.8,0.5,0.25][i]; img=canvas(w,h)
            if kind in ('hit','crit'):
                n=8 if kind=='hit' else 12
                for k in range(n):
                    a=k*2*math.pi/n + (0.2 if kind=='crit' else 0)
                    L=(86 if kind=='hit' else 104)*p; Wd=13*p+3
                    # tapered spike: distance to ray
                    dx,dy=x-cx,y-cy; along=dx*math.cos(a)+dy*math.sin(a); perp=np.abs(-dx*math.sin(a)+dy*math.cos(a))
                    m=(along>=0)&(along<=L)&(perp<=Wd*(1-along/max(L,1)))
                    put(img,m,PL); 
                    m2=(along>=0)&(along<=L*0.92)&(perp<=Wd*0.68*(1-along/max(L,1)))
                    put(img,m2,G2)
                    m3=(along>=0)&(along<=L*0.8)&(perp<=Wd*0.36*(1-along/max(L,1)))
                    put(img,m3,W)
                r=np.hypot(x-cx,y-cy)
                put(img,r<20*p+4,PL); put(img,r<16*p+3,G1); put(img,r<10*p+2,W)
                if kind=='crit':
                    ring=np.abs(r-72*p)<6; put(img,ring,PL); put(img,np.abs(r-72*p)<3,G2)
                pts=[(cx+70*p*math.cos(k*2.4),cy+70*p*math.sin(k*2.4),0.5) for k in range(6)]
                shards(img,pts,9)
            else:
                # hurt: red shard ring converging + dark red edge vignette corners inside cell
                for k in range(10):
                    a=k*2*math.pi/10; rr=104-46*p
                    px,py=cx+rr*math.cos(a),cy+rr*math.sin(a)
                    d=np.abs(x-px)/14+np.abs(y-py)/22
                    put(img,d<=1,R4); put(img,d<=0.7,R2); put(img,d<=0.36,R1)
                r=np.hypot((x-cx)/120,(y-cy)/120)
                ring=(r>0.86)&(r<=1.0); put(img,ring,R3); put(img,ring&(r>0.94),R1)
            row.append(img)
        rows.append(row)
    return rows,(w,h)

EFFECTS=[
 ("vfx_dawnbrand_arc_sheet.png",dawnbrand,12,"one-shot, rotate to facing; peak f3 = hit frame"),
 ("vfx_dual_blade_ribbons_sheet.png",dual,18,"rows: combo1 L>R, combo2 R>L, combo3 rising, finisher; peak f2"),
 ("vfx_sanctuary_heal_ring_sheet.png",heal,10,"loop; pivot foot-centre"),
 ("vfx_enemy_telegraphs_sheet.png",telegraphs,0,"rows circle/cone/lane/targeted; cols fill/warn/lock/active; hold lock col until strike"),
 ("vfx_boss_sweep_slam_sheet.png",boss,0,"rows sweep/slam; cols 0-3 red telegraph, 4 corruption impact, 5 dissipate"),
 ("vfx_hit_flash_damage_sheet.png",hit,24,"rows hit/crit/hurt; peak f2; hurt row screen-space or on Elyra"),
]

def main():
    manifest={"ppu":PPU,"alpha":"hard 0/255 only","status":"candidate (maker pass; independent QC + in-engine + POCO owed; NOT final)",
      "colour_language":{"white_crystal":"#FFFFFF/#EEF0F8","gold_radiance":"#FFE08A/#E8B23E/#B0741C","plum_outline":"#3A2642",
        "red_danger_only":"#FF5448/#CD2028/#7A0E1A/#460812","purple_corruption_only":"#D65CFF/#802CC4/#3E1468/#180A28"},
      "effects":[]}
    previews=[]
    for name,fn,fps,note in EFFECTS:
        cells,(cw,ch)=fn(); s=sheet(cells); save(s,name)
        manifest["effects"].append({"file":name,"cell_px":[cw,ch],"cell_world_units":[cw/PPU,ch/PPU],
          "rows":len(cells),"cols":len(cells[0]),"fps":fps,"pivot":[0.5,0.5],"note":note})
        previews.append((name,cells))
        print(name,s.shape)
    with open(os.path.join(OUT,"ch1-vfx-256.json"),"w") as f: json.dump(manifest,f,indent=2)
    # contact preview: peak frame of each row on white / dark / marble, phone-ish scale
    tiles=[]
    for name,cells in previews:
        for row in cells:
            if 'telegraph' in name: peak=row[2]
            elif 'boss' in name: peak=row[4]
            else: peak=max(row,key=lambda im:int((im[:,:,3]>0).sum()))
            tiles.append((name,peak))
    tw,th=256,192; cols=4; rows_n=math.ceil(len(tiles)/cols)
    for bg_name,bg in [("white",(255,255,255)),("dark",(24,20,32)),("marble",(214,208,196))]:
        contact=Image.new('RGB',(cols*tw,rows_n*(th+18)),bg); d=ImageDraw.Draw(contact)
        for idx,(name,peak) in enumerate(tiles):
            im=Image.fromarray(peak).resize((tw,th),Image.NEAREST)
            px,py=(idx%cols)*tw,(idx//cols)*(th+18)
            contact.paste(im,(px,py),im)
            d.text((px+4,py+th+3),name.replace("vfx_","").replace("_sheet.png",""),fill=(0,0,0) if bg_name!="dark" else (255,255,255))
        contact.save(os.path.join(OUT,f"preview-contact-{bg_name}.png"))
    # phone-size strip: all peaks downscaled to 96px wide tiles
    strip=Image.new('RGB',(96*6,72*3),(30,26,40))
    for idx,(name,peak) in enumerate(tiles[:18]):
        im=Image.fromarray(peak).resize((96,72),Image.NEAREST)
        strip.paste(im,((idx%6)*96,(idx//6)*72),im)
    strip.save(os.path.join(OUT,"preview-phone-size.png"))
    print("done",len(tiles),"row-peaks")

if __name__=="__main__": main()
