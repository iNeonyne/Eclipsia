#!/usr/bin/env python3
"""Sanctuary shrine v3 (QC fix pass 2026-12-26): true 192x256 @ PPU48.
Fixes QC-SHRINE.md FAIL items 1-5 + minors:
 1. tassels navy/black + gold tips, ZERO purple px (no curtains in v3)
 2. slate-navy rim/value step on outer arch walls + interior value step
    so the silhouette reads on near-black/battlefield
 3. states: idle (2 candles lit, crystal normal) / resonance-lit
    (6 lit, crystal bright, gold rays) / secured (6 steady lit, bright
    crystal + steady gold halo ring) -- readable by candle count +
    crystal brightness + halo shape, not colour alone; 3-frame candle
    flicker loop per state (f1..f3, f2 = canonical)
 4. footprint 2.4x1.6 u on record (authored Gate1A + banner-road props;
    SPEC E-04 updated to match; interact radius 2.5 u in front)
 5. previews: actual size + enlarged on white / light marble / dark /
    battlefield, 50%/25% shrink, greyscale, states sheet
Minors: vines clustered/connected + balanced, candle shade darkened.
Authored polygons, limited palette, 1px dark-plum outline, no AA,
no semi-alpha, no baked shadow. PIL authoring/packing per pipeline."""
import json, math, os, shutil, uuid
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.expanduser("~/workspace/Eclipsia")
INST = os.path.join(ROOT, "Assets/Presentation/Production/SanctuaryShrine")
RES = os.path.join(ROOT, "Assets/Resources/Production")
W, H = 192, 256
P = {
 "outline": (26,15,36), "black_hi": (46,39,61), "black": (30,25,43),
 "black_sh": (19,15,28), "sideface": (40,36,58),
 "rim": (82,96,140), "rim_sh": (56,66,102),          # QC fix 2 value step
 "marble_hi": (246,238,220), "marble": (227,215,190),
 "marble_mid": (201,185,155), "marble_sh": (160,140,110),
 "marble_deep": (126,110,85),
 "gold_hi": (246,212,122), "gold": (217,168,60),
 "gold_sh": (168,118,31), "gold_deep": (110,78,18),
 "navy_hi": (42,58,110), "navy": (28,42,82), "navy_sh": (18,30,60),
 "interior": (16,24,46), "interior_sh": (11,17,34),
 "red": (193,39,58), "red_sh": (142,27,42),
 "crys_hi": (255,255,255), "crys": (238,240,247),
 "crys_sh": (211,217,232), "crys_deep": (174,184,208),
 "leaf_hi": (94,138,60), "leaf": (62,97,40), "leaf_sh": (39,64,26),
 "candle": (245,230,196), "candle_sh": (190,158,108),  # darkened shade
 "flame": (255,200,77), "flame_sh": (240,138,36),
}
# candle x positions; idle lights only the tall centre pair (count read)
CANDLES = [(50,15),(59,22),(68,12),(124,12),(133,22),(142,15)]
IDLE_LIT = {59, 133}

def build(state, flick):
    """state: idle|resonance|secured ; flick: 0,1,2 (f1..f3)."""
    lit_all = state != "idle"
    bright = state != "idle"
    img = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(img)
    def poly(pts, fill, outline=None, width=1):
        d.polygon(pts, fill=P[fill]+(255,),
                  outline=(P[outline]+(255,)) if outline else None, width=width)
    def rect(x0,y0,x1,y1,fill,outline=None):
        d.rectangle([x0,y0,x1,y1], fill=P[fill]+(255,),
                    outline=(P[outline]+(255,)) if outline else None)
    def line(pts, fill, width=1):
        d.line(pts, fill=P[fill]+(255,), width=width)
    def diamond(cx,cy,hw,hh,fill,outline=None):
        poly([(cx,cy-hh),(cx+hw,cy),(cx,cy+hh),(cx-hw,cy)], fill, outline)
    def arch_pts(cx,cy,rx,ry,ybot):
        pts=[(cx-rx,ybot),(cx-rx,cy)]
        for i in range(1,17):
            a=math.pi-math.pi*i/16
            pts.append((cx+rx*math.cos(a), cy-ry*math.sin(a)))
        return pts+[(cx+rx,cy),(cx+rx,ybot)]

    # ---- marble stepped platform ----
    def slab(cy,hw,hh,thick,top,left,right):
        poly([(96-hw,cy),(96,cy+hh),(96,cy+hh+thick),(96-hw,cy+thick)],left,"outline")
        poly([(96+hw,cy),(96,cy+hh),(96,cy+hh+thick),(96+hw,cy+thick)],right,"outline")
        diamond(96,cy,hw,hh,top,"outline")
    slab(198,88,44,9,"marble","marble_mid","marble_sh")
    slab(182,74,37,8,"marble_hi","marble","marble_mid")
    slab(168,60,30,7,"marble_hi","marble","marble_mid")
    for x,y in [(40,214),(66,228),(126,228),(152,214)]: line([(x,y),(x,y+7)],"marble_deep")
    for x,y in [(52,196),(140,196)]: line([(x,y),(x,y+6)],"marble_sh")
    line([(30,206),(82,232)],"marble_sh"); line([(162,206),(110,232)],"marble_deep")
    line([(48,176),(84,194)],"marble_mid"); line([(144,176),(108,194)],"marble_sh")
    inlay = "gold" if state=="secured" else "gold_sh"
    line([(14,202),(92,241)],inlay); line([(178,202),(100,241)],"gold_deep")

    # ---- arch body + rim value step (QC fix 2) ----
    poly(arch_pts(96,94,62,72,178),"black","outline")
    rect(35,94,44,177,"black_hi"); rect(148,94,157,177,"black_sh")
    rect(45,120,52,177,"black_hi"); rect(140,120,147,177,"black_sh")
    # outer rim: slate-navy strip just inside outline, both walls + crown
    rect(36,100,38,165,"rim"); rect(154,100,156,165,"rim_sh")
    rect(36,100,36,165,"rim_sh"); rect(156,100,156,165,"rim")
    pts=[(96+59*math.cos(math.pi-math.pi*i/32),94-69*math.sin(math.pi-math.pi*i/32))
         for i in range(33)]
    line(pts,"rim",3)
    pts=[(96+55*math.cos(math.pi-math.pi*i/32),94-65*math.sin(math.pi-math.pi*i/32))
         for i in range(33)]
    line(pts,"rim_sh",1)
    # interior opening with value-step band (navy) inside dark interior
    poly(arch_pts(96,98,38,60,178),"interior","outline")
    poly(arch_pts(96,98,34,56,178),"navy_sh")
    poly(arch_pts(96,98,30,52,178),"interior_sh")
    pts=[(96+33*math.cos(math.pi-math.pi*i/24),98-55*math.sin(math.pi-math.pi*i/24))
         for i in range(25)]
    line(pts,"gold" if bright else "gold_deep",2 if bright else 1)
    for deg in (35,60,90,120,145):  # rays: muted idle, gold when lit
        a=math.radians(deg)
        line([(96+16*math.cos(a),104-22*math.sin(a)),
              (96+30*math.cos(a),104-42*math.sin(a))],
             "gold" if bright else "gold_deep", 3 if bright else 2)
    for deg in (150,120,90,60,30):
        a=math.radians(deg)
        line([(96+44*math.cos(a),96-58*math.sin(a)),
              (96+54*math.cos(a),94-64*math.sin(a))],"black_sh",2)
    for rx,ry,col,w in [(57,67,"gold",3),(50,61,"gold_sh",1)]:
        pts=[(96+rx*math.cos(math.pi-math.pi*i/24),94-ry*math.sin(math.pi-math.pi*i/24))
             for i in range(25)]
        line(pts,col,w)
    for x0,x1 in [(34,60),(132,158)]:
        rect(x0,92,x1,99,"gold","outline"); rect(x0,100,x1,102,"gold_sh")
        rect(x0,166,x1,173,"gold","outline"); rect(x0,174,x1,177,"gold_sh")
        line([(x0+3,92),(x0+3,99)],"gold_hi",2)
    diamond(96,16,11,15,"gold","outline"); diamond(96,16,6,9,"black","gold_hi")
    diamond(96,16,2,4,"gold_hi")

    # ---- drapes + tassels: navy/black, gold tips, ZERO purple (fix 1) ----
    for s in (-1,1):
        x=lambda v: 96+s*v
        poly([(x(38),62),(x(30),84),(x(27),118),(x(31),146),(x(38),150)],"black_sh","outline")
        poly([(x(36),66),(x(31),88),(x(29),116),(x(32),142),(x(36),144)],"navy_sh")
        line([(x(27),88),(x(25),136)],"navy_hi",2)      # tassel strip
        line([(x(25),100),(x(24),132)],"navy",1)
        line([(x(33),80),(x(31),140)],"navy_hi",1)
        diamond(x(25),141,3,5,"gold","outline")          # gold tassel tip
        diamond(x(25),141,1,2,"gold_hi")
        diamond(x(27),86,2,3,"gold","outline")           # gold bead
        rect(min(x(38),x(26)),116,max(x(38),x(26)),120,"gold","outline")

    # ---- banners ----
    border = "gold_hi" if state=="secured" else "gold"
    for cx in (54,138):
        line([(cx-16,101),(cx+16,101)],"gold_sh",3)
        diamond(cx-17,101,3,3,"gold","outline"); diamond(cx+17,101,3,3,"gold","outline")
        poly([(cx-12,103),(cx+12,103),(cx+12,150),(cx,161),(cx-12,150)],"navy","outline")
        poly([(cx-9,106),(cx+9,106),(cx+9,148),(cx,156),(cx-9,148)],"navy")
        line([(cx-9,106),(cx+9,106),(cx+9,148),(cx,156),(cx-9,148),(cx-9,106)],border)
        rect(cx-2,112,cx+2,143,"red"); rect(cx-7,120,cx+7,125,"red")
        rect(cx+1,112,cx+2,143,"red_sh")

    # ---- pedestal ----
    poly([(72,156),(96,168),(96,188),(72,176)],"black","outline")
    poly([(120,156),(96,168),(96,188),(120,176)],"sideface","outline")
    diamond(96,156,24,12,"black_hi","gold")
    diamond(96,156,14,6,"gold" if bright else "gold_sh")
    diamond(96,156,11,5,"interior_sh")
    line([(72,176),(96,188),(120,176)],"gold",2)
    diamond(96,176,5,7,"gold_hi" if state=="secured" else "gold","outline")
    diamond(96,176,2,3,"gold_hi")

    # ---- secured: steady gold halo ring behind crystal (shape read) ----
    if state=="secured":
        d.ellipse([96-26,58,96+26,142], outline=P["gold"]+(255,), width=3)
        d.ellipse([96-26,58,96+26,142], outline=P["gold_hi"]+(255,), width=1)

    # ---- white crystal: normal idle, bright facets when lit ----
    sh  = "crys"    if bright else "crys_sh"
    dep = "crys_sh" if bright else "crys_deep"
    poly([(96,52),(110,98),(96,154),(82,98)],"crys","outline")
    poly([(96,52),(96,154),(82,98)],"crys_hi")
    poly([(96,52),(110,98),(96,120)],sh)
    poly([(96,120),(110,98),(96,154)],dep)
    line([(96,52),(96,154)],dep)
    line([(88,78),(92,108)],"crys_hi",2)
    for cx,cy,hw,hh in [(74,112,5,11),(118,112,5,11)]:
        diamond(cx,cy,hw,hh,"crys_hi" if bright else "crys","outline")
        poly([(cx,cy-hh),(cx,cy+hh),(cx-hw,cy)],"crys_hi")
    spark = 4 if bright else 3
    for x,y in [(74,72),(118,66),(112,132)]:
        line([(x-spark,y),(x+spark,y)],"gold_hi",2)
        line([(x,y-spark),(x,y+spark)],"gold_hi",2)

    # ---- candles + flicker (fix 3): flame h/lean by frame & index ----
    for i,(x,h) in enumerate(CANDLES):
        base=194
        rect(x-3,base-h,x+2,base,"candle","outline")
        rect(x+1,base-h,x+2,base,"candle_sh")
        rect(x-4,base,x+3,base+2,"gold_sh","outline")
        if lit_all or x in IDLE_LIT:
            fh = [4,5,4][(flick+i)%3] if state!="secured" else [5,5,4][(flick+i)%3]
            lean = [-1,0,1][(flick+i)%3] if state!="secured" else 0
            diamond(x+lean,base-h-1-fh,3,fh+1,"flame_sh")
            diamond(x+lean,base-h-1-fh,1,fh-1,"flame")
        else:
            rect(x,base-h-3,x,base-h-1,"outline")  # unlit wick

    # ---- vines: connected clustered masses, both sides (minor) ----
    def leaves(cx,cy,n,seed):
        for i in range(n):
            dx=((seed*(i+3)*37)%15)-7; dy=((seed*(i+5)*23)%13)-6
            col=["leaf_hi","leaf","leaf_sh"][i%3]
            d.ellipse([cx+dx-4,cy+dy-3,cx+dx+4,cy+dy+3],fill=P[col]+(255,))
            line([(cx+dx-2,cy+dy),(cx+dx+2,cy+dy)],"leaf_sh")
    line([(38,152),(32,112),(36,72),(50,46)],"leaf_sh",3)
    line([(154,152),(160,112),(156,76),(144,50)],"leaf_sh",3)
    for cx,cy,s in [(44,52,3),(34,80,5),(34,110,7),(38,138,11),
                    (148,56,13),(158,84,17),(158,114,19),(154,142,23),
                    (30,196,29),(162,196,31)]:
        leaves(cx,cy,7,s)

    # right side face (iso volume) lightened for dark read
    poly([(158,100),(166,94),(166,170),(158,178)],"sideface","outline")
    line([(164,96),(164,168)],"rim_sh",2)
    rect(158,92,166,97,"gold_sh","outline")
    for deg in (135,105,75,45):
        a=math.radians(deg); cx,cy=96+53*math.cos(a),94-63*math.sin(a)
        d.ellipse([cx-6,cy-3,cx+6,cy+3],fill=P["black_hi"]+(255,))

    # ---- 1px dark-plum outer outline ----
    px=img.load(); edge=[]
    for y in range(H):
        for x in range(W):
            if px[x,y][3]==255 and any(
                not (0<=x+dx<W and 0<=y+dy<H) or px[x+dx,y+dy][3]==0
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))):
                edge.append((x,y))
    for x,y in edge: px[x,y]=P["outline"]+(255,)
    return img

def measure(img):
    cols={}; semi=opaque=purple=flame=0
    for r,g,b,a in img.getdata():
        if a==0: continue
        opaque+=1; semi+= a!=255
        cols[(r,g,b)]=cols.get((r,g,b),0)+1
        # purple: blue>red>green with real saturation (excl. navy/slate)
        if b>r>g and r-g>18 and b-g>35: purple+=1
        if (r,g,b) in (P["flame"],P["flame_sh"]): flame+=1
    return cols,semi,opaque,purple,flame

STATES=["idle","resonance","secured"]
sprites={}
for st in STATES:
    for f in range(3):
        sprites[f"{st}_f{f+1}"]=build(st,f)
sprites["idle"]=sprites["idle_f2"]  # canonical installed sprite

os.makedirs(INST,exist_ok=True); os.makedirs(RES,exist_ok=True)
def install(name,img):
    """Write to preview dir + Production + Resources (byte-identical),
    creating a .meta (unique GUID, cloned importer) where missing."""
    fn=f"sanctuary_shrine_v3{'' if name=='idle' else '_'+name}.png"
    p=os.path.join(OUT,fn.replace("sanctuary_shrine_v3","sanctuary-shrine-v3"))
    img.save(p)
    for dst_dir in (INST,RES):
        dst=os.path.join(dst_dir,fn); shutil.copyfile(p,dst)
        meta=dst+".meta"
        if not os.path.exists(meta):
            tmpl=open(os.path.join(RES,"sanctuary_shrine_v3.png.meta")).read()
            lines=tmpl.splitlines(True)
            lines=[("guid: "+uuid.uuid4().hex+"\n") if l.startswith("guid:") else l
                   for l in lines]
            open(meta,"w").writelines(lines)
    return fn

files={name:install(name,img) for name,img in sprites.items() if name!="idle_f2"}
files["idle_f2"]=files["idle"]
# remove stale hyphen-named idle from preview dir (snake_case aligned)
for stale in ("sanctuary-shrine-sprite-v3.png",):
    sp=os.path.join(OUT,stale)
    if os.path.exists(sp): os.remove(sp)

stats={}
for name,img in sprites.items():
    cols,semi,opaque,purple,flame=measure(img)
    stats[name]={"colours":len(cols),"semi_alpha_px":semi,"purple_px":purple,
                 "flame_px":flame,"bbox":list(img.getbbox())}
    assert purple==0 and semi==0 and len(cols)<=64, (name,stats[name])
assert stats["idle"]["flame_px"] < stats["resonance_f2"]["flame_px"]
assert sprites["resonance_f1"].tobytes()!=sprites["resonance_f2"].tobytes()
assert sprites["secured_f2"].tobytes()!=sprites["resonance_f2"].tobytes()

cols,_,opaque,_,_=measure(sprites["idle"])
meta={
 "name":"sanctuary_shrine_v3",
 "class":"production candidate (QC fix pass landed, re-QC pending)",
 "cell":[W,H],"ppu":48,"pivot":[0.5,round((H-198)/H,4)],
 "pivot_px_from_top":[96,198],
 "footprint_units":[2.4,1.6],
 "footprint_decision":"2.4x1.6 u WINS on record (2026-12-26 QC fix): "
   "matches authored Gate1A shrine + banner-road shrine props and the "
   "176px base diamond; SPEC E-04 updated from 3x2 to 2.4x1.6. "
   "Interact/rest radius 2.5 u (SanctuaryService.Radius) reaches in "
   "front of the footprint; shrine height 4.0u authored / 4.125u sprite.",
 "height_above_pivot_units":round(198/48,3),
 "states":{
   "idle":"2/6 candles lit, crystal normal facets, muted rays",
   "resonance":"6/6 candles lit, crystal bright, gold rays+sparkles",
   "secured":"6/6 steady candles, crystal bright, gold halo ring + bright inlay",
   "flicker":"3-frame loop per state (f1..f3, f2 canonical), flame h/lean"},
 "files":files,"stats":stats,
 "bbox":list(sprites["idle"].getbbox()),"opaque_colours":len(cols),
 "semi_alpha_px":0,"purple_px":0,
 "palette_hex":["#%02X%02X%02X"%c for c in sorted(cols)],
 "rules":"white crystal only; ZERO purple (tassels navy/black + gold "
   "tips); red=banner crosses only; navy banners; marble/gold/black; "
   "slate-navy rim value step for dark read; 1px dark-plum outline; "
   "no AA/gradients/baked shadow",
 "source":"make_shrine_v3.py (authored polygons; QC-SHRINE fix pass)",
 "supersedes":"sanctuary_shrine_v2 (concept only) + pre-fix v3 idle "
   "(163 purple px, no states)",
}
for dst in (os.path.join(OUT,"sanctuary-shrine-v3.json"),
            os.path.join(INST,"sanctuary_shrine_v3.json")):
    json.dump(meta,open(dst,"w"),indent=2)

# ---- previews (fix 5): actual + enlarged x4 backgrounds, shrink, grey ----
BGS={"white":(255,255,255),"light marble":(232,226,210),
     "dark":(18,18,28),"battlefield":(58,50,38)}
def panel(img,bg,scale):
    p=Image.new("RGB",(W*scale,H*scale),bg)
    big=img.resize((W*scale,H*scale),Image.NEAREST)
    p.paste(big,(0,0),big); return p
# sheet A: idle actual-size 1x across 4 backgrounds
sheet=Image.new("RGB",(W*4+30,H+12),(40,40,48))
for i,(label,bg) in enumerate(BGS.items()):
    sheet.paste(panel(sprites["idle"],bg,1),(i*(W+6)+6,6))
sheet.save(os.path.join(OUT,"sanctuary-shrine-v3-actual-size.png"))
# enlarged true 2x, 2x2 backgrounds
enl=Image.new("RGB",(W*4+18,H*4+18),(40,40,48))
for i,(label,bg) in enumerate(BGS.items()):
    enl.paste(panel(sprites["idle"],bg,2),
              ((i%2)*(W*2+6)+6,(i//2)*(H*2+6)+6))
enl.save(os.path.join(OUT,"sanctuary-shrine-v3-preview.png"))
# actual + shrink + greyscale: rows 1x/50%/25%, cols white|dark|grey
shr=Image.new("RGB",(W*3+24,H+H//2+H//4+24),(40,40,48))
panels=[panel(sprites["idle"],(255,255,255),1),
        panel(sprites["idle"],(18,18,28),1)]
panels.append(panels[1].convert("L").convert("RGB"))
for i,base in enumerate(panels):
    x=i*(W+6)+6
    shr.paste(base,(x,6))
    shr.paste(base.resize((W//2,H//2),Image.NEAREST),(x+W//4,H+12))
    shr.paste(base.resize((W//4,H//4),Image.NEAREST),
              (x+W//2-W//8,H+H//2+18))
shr.save(os.path.join(OUT,"sanctuary-shrine-v3-shrink-grey.png"))
# states sheet: idle/resonance/secured actual on dark + white, flicker row
st_sheet=Image.new("RGB",(W*3+48,H*2+H//2+24),(40,40,48))
for i,st in enumerate(STATES):
    st_sheet.paste(panel(sprites[f"{st}_f2"],(18,18,28),1),(i*(W+6)+6,6))
    st_sheet.paste(panel(sprites[f"{st}_f2"],(255,255,255),1),(i*(W+6)+6,H+12))
for i in range(3):  # resonance flicker f1..f3 at 50% (flame read)
    fr=panel(sprites[f"resonance_f{i+1}"],(18,18,28),1).resize((W//2,H//2),Image.NEAREST)
    st_sheet.paste(fr,(i*(W//2+6)+6,H*2+18))
    fr2=panel(sprites[f"secured_f{i+1}"],(18,18,28),1).resize((W//2,H//2),Image.NEAREST)
    st_sheet.paste(fr2,(W+18+i*(W//2+6),H*2+18))
st_sheet.save(os.path.join(OUT,"sanctuary-shrine-v3-states.png"))
print(json.dumps(stats,indent=1)); print("files:",files)
