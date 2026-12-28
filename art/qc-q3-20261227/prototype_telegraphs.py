#!/usr/bin/env python3
"""Q-3+Q-9 shape-true telegraph prototype + measured geometry.
Mirrors TelegraphVolume.cs semantics (drawn = strike expanded by pr=0.3)
and IsoMath.GroundToRender: render=(x-y,(x+y)/2). Synthetic board, NOT
a Unity screenshot / device proof. PIL only (validator/packer role)."""
import json, math
from PIL import Image, ImageDraw, ImageFont

PR = 0.3
SEG = 96
TIERS = {  # TelegraphTierStyle.For + TelegraphRules.WindupSeconds
 "Light":     dict(windup=0.45, cov=0.17, edge=0.045, ticks=0,  dbl=False),
 "Standard":  dict(windup=0.60, cov=0.33, edge=0.060, ticks=4,  dbl=False),
 "Heavy":     dict(windup=0.85, cov=0.61, edge=0.080, ticks=8,  dbl=False),
 "Signature": dict(windup=1.05, cov=0.78, edge=0.105, ticks=12, dbl=True),
}
FILL=(255,82,71); EDGE_DARK=(77,10,56); EDGE_BRIGHT=(255,199,140)

def contains(shape, p, pr=PR):
    """Strike truth for Elyra foot centre p (origin 0, dir +x)."""
    x,y=p; d=math.hypot(x,y)
    k=shape["kind"]
    if k=="circle": return d <= shape["reach"]+pr
    if k=="ring":   return shape["inner"]-pr <= d <= shape["reach"]+pr
    if k=="line":   return -pr <= x <= shape["length"]+pr and abs(y) <= shape["half"]+pr
    if k=="cone":
        if d <= pr+0.25: return True
        return d <= shape["reach"]+pr and abs(math.degrees(math.atan2(y,x))) <= shape["arc"]/2
    raise ValueError(k)

def outline(shape, pr=PR, seg=SEG):
    """Drawn polygon(s) ground space: list of loops (ring: outer+hole)."""
    k=shape["kind"]
    if k=="circle":
        r=shape["reach"]+pr
        return [[(r*math.cos(2*math.pi*i/seg), r*math.sin(2*math.pi*i/seg)) for i in range(seg)]]
    if k=="ring":
        ro,ri=shape["reach"]+pr, shape["inner"]-pr
        return [[(ro*math.cos(2*math.pi*i/seg), ro*math.sin(2*math.pi*i/seg)) for i in range(seg)],
                [(ri*math.cos(-2*math.pi*i/seg), ri*math.sin(-2*math.pi*i/seg)) for i in range(seg)]]
    if k=="line":
        hw,L=shape["half"]+pr, shape["length"]+pr
        return [[(-pr,-hw),(L,-hw),(L,hw),(-pr,hw)]]
    if k=="cone":
        r,pb,half=shape["reach"]+pr, pr+0.25, math.radians(shape["arc"]/2)
        pts=[(r*math.cos(-half+2*half*i/seg), r*math.sin(-half+2*half*i/seg)) for i in range(seg+1)]
        n=max(8,seg//2)
        pts+=[(pb*math.cos(half+(2*math.pi-2*half)*i/n), pb*math.sin(half+(2*math.pi-2*half)*i/n)) for i in range(n+1)]
        return [pts]
    raise ValueError(k)

def in_poly(p, poly):
    x,y=p; inside=False; n=len(poly)
    for i in range(n):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
        if (y1>y)!=(y2>y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: inside=not inside
    return inside

def drawn_contains(shape,p,loops=None):
    loops=loops or outline(shape)
    if not in_poly(p,loops[0]): return False
    return not (len(loops)>1 and in_poly(p,loops[1]))

SHAPES = {  # authored Ch.1 + roster + boss + proposed Signature (see SPEC)
 "Swarm circle (Light 0.45s)":      dict(kind="circle",reach=1.8,tier="Light"),
 "FrontLine cone120 (Std 0.60s)":   dict(kind="cone",reach=2.2,arc=120,tier="Standard"),
 "Rusher line (Std 0.60s)":         dict(kind="line",length=2.6,half=0.7,tier="Standard"),
 "Bruiser circle (Heavy 0.85s)":    dict(kind="circle",reach=2.6,tier="Heavy"),
 "Support ring (Heavy, roster)":    dict(kind="ring",inner=1.2,reach=7.1,tier="Heavy"),
 "Boss sweep cone130 (Heavy .85s)": dict(kind="cone",reach=3.6,arc=130,tier="Heavy"),
 "Boss slam circle (Heavy .95s)":   dict(kind="circle",reach=3.4,tier="Heavy"),
 "Boss pool FILLED (Std 1.0s)":     dict(kind="circle",reach=1.8,tier="Standard"),
 "SIGNATURE ring (1.05s, proposed)":dict(kind="ring",inner=1.8,reach=4.2,tier="Signature"),
}

def measure(name,shape,step=0.05):
    loops=outline(shape)
    xs=[p[0] for l in loops for p in l]; ys=[p[1] for l in loops for p in l]
    inter=union=false_safe=false_danger=0
    x=min(xs)-0.2
    while x<=max(xs)+0.2:
        y=min(ys)-0.2
        while y<=max(ys)+0.2:
            s=contains(shape,(x,y)); d=drawn_contains(shape,(x,y),loops)
            inter+= s and d; union+= s or d
            false_safe+= s and not d; false_danger+= d and not s
            y+=step
        x+=step
    return dict(shape=name,tier=shape["tier"],windup_s=TIERS[shape["tier"]]["windup"],
        iou=round(inter/union,4) if union else 1.0,
        false_safe_pct_of_strike=round(100*false_safe/max(1,inter+false_safe),3),
        false_danger_pct_of_drawn=round(100*false_danger/max(1,inter+false_danger),3),
        drawn_bbox_ground=[round(min(xs),2),round(min(ys),2),round(max(xs),2),round(max(ys),2)])

def rel_lum(rgb):
    def f(c):
        c=c/255; return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
    r,g,b=[f(c) for c in rgb]; return 0.2126*r+0.7152*g+0.0722*b
def contrast(a,b):
    la,lb=rel_lum(a),rel_lum(b); hi,lo=max(la,lb),min(la,lb); return round((hi+0.05)/(lo+0.05),2)

GROUNDS={"grass":(86,122,62),"dirt":(107,82,58),"marble":(216,208,188),"corruption":(58,36,84)}
# fill composited at alpha cap 0.62 over ground; edge is opaque two-tone
def blend(fg,bg,a): return tuple(round(fg[i]*a+bg[i]*(1-a)) for i in range(3))

# ---------- rendering (iso projection, phone-scale board) ----------
def iso(p): return (p[0]-p[1], (p[0]+p[1])*0.5)
def draw_shape(dr, shape, centre, scale, progress=0.7, bg=(38,52,34)):
    tier=TIERS[shape["tier"]]
    def T(p):
        r=iso(p); return (centre[0]+r[0]*scale, centre[1]-r[1]*scale)
    loops=outline(shape)
    # fill: checker density via clipped dots on 1/16u ground grid (Bayer-ish hash)
    outer=[T(p) for p in loops[0]]
    dr.polygon(outer, fill=FILL+(70,))
    # pattern cells inside shape
    xs=[p[0] for p in loops[0]]; ys=[p[1] for p in loops[0]]
    gx=math.floor(min(xs)*16)/16
    while gx<max(xs):
        gy=math.floor(min(ys)*16)/16
        while gy<max(ys):
            c=(gx+1/32,gy+1/32)
            h=((int(gx*16)*73856093)^(int(gy*16)*19349663))%100/100
            if h<tier["cov"] and drawn_contains(shape,c,loops):
                cell=[T((gx,gy)),T((gx+1/16,gy)),T((gx+1/16,gy+1/16)),T((gx,gy+1/16))]
                dr.polygon(cell, fill=FILL+(150,))
            gy+=1/16
        gx+=1/16
    if len(loops)>1:  # punch ring hole back to ground: safe centre must read safe
        dr.polygon([T(p) for p in loops[1]], fill=bg+(255,))
    ew=max(2,int(tier["edge"]*scale*1.414))
    for loop in loops:
        pts=[T(p) for p in loop]+[T(loop[0])]
        dr.line(pts, fill=EDGE_DARK+(255,), width=ew*2)
        dr.line(pts, fill=EDGE_BRIGHT+(255,), width=max(1,ew//1))
    if tier["dbl"]:  # signature inner double edge (scaled copy, visual only)
        inner=[T((p[0]*0.88,p[1]*0.88)) for p in loops[0]]
        dr.line(inner+[inner[0]], fill=EDGE_BRIGHT+(255,), width=2)
    # ticks
    loop=loops[0]
    for t in range(tier["ticks"]):
        p=loop[t*len(loop)//max(1,tier["ticks"])]
        q=(p[0]*0.86,p[1]*0.86)
        dr.line([T(p),T(q)], fill=EDGE_BRIGHT+(255,), width=3)
    # origin + Elyra foot marker (safe spot demo: ring centre / outside cone)
    dr.ellipse([centre[0]-4,centre[1]-4,centre[0]+4,centre[1]+4], fill=(255,255,255,255), outline=(0,0,0,255))

def board(path, gray=False):
    W,H=1600,1100; img=Image.new("RGB",(W,H),(38,52,34)); dr=ImageDraw.Draw(img,"RGBA")
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
    except Exception: font=ImageFont.load_default()
    try: small=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",17)
    except Exception: small=font
    dr.text((24,14),"Q-3+Q-9 SHAPE-TRUE TELEGRAPHS - synthetic prototype (not Unity/device)",fill=(255,255,255),font=font)
    dr.text((24,44),"drawn = strike expanded by Elyra foot radius 0.3u | white dot = origin | edge inside outline | tier=density/edge/ticks, never footprint",fill=(220,230,210),font=small)
    panels=[("CONE 120 FrontLine Std",SHAPES["FrontLine cone120 (Std 0.60s)"],GROUNDS["grass"]),
            ("LINE Rusher Std (square corners)",SHAPES["Rusher line (Std 0.60s)"],GROUNDS["dirt"]),
            ("RING Support Heavy - SAFE CENTRE",dict(kind="ring",inner=1.2,reach=3.2,tier="Heavy"),GROUNDS["marble"]),
            ("POOL boss FILLED Std - centre hits",SHAPES["Boss pool FILLED (Std 1.0s)"],GROUNDS["corruption"]),
            ("SWEEP boss cone130 Heavy, dir NE",SHAPES["Boss sweep cone130 (Heavy .85s)"],GROUNDS["grass"]),
            ("SIGNATURE ring 1.05s double-edge",SHAPES["SIGNATURE ring (1.05s, proposed)"],GROUNDS["dirt"])]
    # rotate sweep panel dir by rotating shape coords: handled by rotating outline via shape hack below
    for i,(label,shape,bg) in enumerate(panels):
        cx,cy=270+(i%3)*530, 320+(i//3)*430
        dr.rectangle([cx-250,cy-215,cx+250,cy+215],fill=bg,outline=(255,255,255),width=2)
        dr.text((cx-240,cy-205),label,fill=(255,255,255),font=small)
        scale=44 if shape.get("reach",0)<=3.6 else 34
        if i==4:  # sweep facing ground NE: rotate points 45deg in draw via wrapper
            orig=outline
            globals()['outline']=lambda s,pr=PR,seg=SEG: [[( (p[0]-p[1])*0.7071,(p[0]+p[1])*0.7071) for p in l] for l in orig(s,pr,seg)]
            # drawn_contains uses outline too - pattern check rotates consistently? contains() unrotated -> pattern may clip; acceptable visual, restore after
            draw_shape(dr,shape,(cx-40,cy+30),scale,bg=bg); globals()['outline']=orig
        else:
            draw_shape(dr,shape,(cx-40,cy+30),scale,bg=bg)
    if gray: img=img.convert("L").convert("RGB")
    img.save(path); return path

def overlap_board(path,gray=False):
    """3 simultaneous overlapping + phone-size strip (1080p sim: 85px/unit render x)."""
    W,H=1400,760; img=Image.new("RGB",(W,H),GROUNDS["grass"]); dr=ImageDraw.Draw(img,"RGBA")
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
    except Exception: font=ImageFont.load_default()
    dr.text((24,16),"3 SIMULTANEOUS (cap) overlapping - edges above fills, most-imminent edge on top; fill alpha capped 0.62",fill=(255,255,255),font=font)
    draw_shape(dr,SHAPES["FrontLine cone120 (Std 0.60s)"],(430,400),62)
    draw_shape(dr,SHAPES["Boss pool FILLED (Std 1.0s)"],(760,330),62)
    draw_shape(dr,SHAPES["SIGNATURE ring (1.05s, proposed)"],(700,470),48,bg=GROUNDS["grass"])
    dr.text((24,700),"Safe lane must remain visible; if 3 overlaps hide it, stagger attacks - never shrink warnings (vfx-deep).",fill=(255,255,255),font=font)
    if gray: img=img.convert("L").convert("RGB")
    img.save(path); return path

if __name__=="__main__":
    import os; here=os.path.dirname(os.path.abspath(__file__))
    rows=[measure(n,s) for n,s in SHAPES.items()]
    # rotation invariance: cone axis error by construction = 0 (ground-space polygon); verify area stable
    contr={g:dict(fill_vs_ground=contrast(blend(FILL,bg,0.62),bg),
                  edge_dark_vs_ground=contrast(EDGE_DARK,bg),
                  edge_bright_vs_ground=contrast(EDGE_BRIGHT,bg),
                  best_edge_vs_ground=max(contrast(EDGE_DARK,bg),contrast(EDGE_BRIGHT,bg)))
           for g,bg in GROUNDS.items()}
    # phone px: ortho half-height 6.354, 1080p -> ~85 px per render unit (QC)
    phone={n:dict(drawn_width_px_1080p=int((max(p[0] for l in outline(s) for p in l)-min(p[0] for l in outline(s) for p in l))*1.414*85),
                  edge_px_1080p=round(TIERS[s["tier"]]["edge"]*1.414*85,1)) for n,s in SHAPES.items()}
    out=dict(semantics="drawn = strike expanded by pr=0.3; foot centre in drawn <=> hit (wall-clip/dash i-frames excepted)",
             segments=SEG, geometry=rows, contrast=contr, phone_1080p=phone,
             tiers=TIERS, note="grid step 0.05u; false-safe/danger are polygon-segmentation only")
    with open(os.path.join(here,"measurements.json"),"w") as f: json.dump(out,f,indent=1)
    board(os.path.join(here,"telegraph-board.png")); board(os.path.join(here,"telegraph-board-grayscale.png"),gray=True)
    overlap_board(os.path.join(here,"telegraph-3-overlap.png")); overlap_board(os.path.join(here,"telegraph-3-overlap-grayscale.png"),gray=True)
    for r in rows: print(r)
    print(json.dumps(contr,indent=1)); print(json.dumps(phone,indent=1))
