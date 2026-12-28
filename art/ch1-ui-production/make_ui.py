#!/usr/bin/env python3
"""Eclipsia Ch1 UI production-candidate sprites. Original, flat palette:
navy-black plate / gold trim / white crystal (canon s26). Purple = corruption
only (boss bar/marker, corruption icon); never general UI trim (QC-UI-AUDIO #3)."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

OUT = os.path.expanduser("~/workspace/your_files/ch1-ui-production")
os.makedirs(OUT, exist_ok=True)
SS = 3
INK=(8,10,18,255); PLATE=(16,20,34,255); PLATE2=(28,36,58,255)
NAVY=(38,52,88,255); NAVY_L=(86,110,160,255)
GOLD=(217,164,65,255); GOLD_L=(245,214,140,255); GOLD_D=(133,90,28,255)
PUR=(110,64,164,255); PUR_D=(56,34,90,255); PUR_L=(158,110,214,255)
WHT=(255,255,255,255); CRY=(222,231,252,255); CRY_SH=(168,184,228,255)
RED=(198,43,58,255); TRANS=(0,0,0,0)

def canvas(w,h): return Image.new("RGBA",(w*SS,h*SS),TRANS)
def fin(img,w,h): return img.resize((w,h),Image.LANCZOS)
def S(v): return v*SS
def pts(p): return [(x*SS,y*SS) for x,y in p]

def diamond(d,cx,cy,rx,ry,fill,outline=None,width=3):
    p=[(cx,cy-ry),(cx+rx,cy),(cx,cy+ry),(cx-rx,cy)]
    d.polygon(pts(p),fill=fill)
    if outline: d.line(pts(p+[p[0]]),fill=outline,width=S(width),joint="curve")

def crystal(d,cx,cy,rx,ry):
    """White crystal shard: lit left facet, shaded right facet."""
    d.polygon(pts([(cx,cy-ry),(cx,cy+ry),(cx-rx,cy)]),fill=WHT)
    d.polygon(pts([(cx,cy-ry),(cx+rx,cy),(cx,cy+ry)]),fill=CRY_SH)
    d.line(pts([(cx,cy-ry),(cx+rx,cy),(cx,cy+ry),(cx-rx,cy),(cx,cy-ry)]),fill=GOLD_D,width=S(3),joint="curve")
    d.line(pts([(cx,cy-ry),(cx,cy+ry)]),fill=CRY,width=S(2))

def blade(d,cx,cy,length,width,angle_deg):
    a=math.radians(angle_deg); dx,dy=math.cos(a),math.sin(a); px,py=-dy,dx
    tip=(cx+dx*length,cy+dy*length); base=(cx-dx*length*0.55,cy-dy*length*0.55)
    l=(cx+px*width,cy+py*width); r=(cx-px*width,cy-py*width)
    d.polygon(pts([tip,l,base]),fill=WHT); d.polygon(pts([tip,base,r]),fill=CRY_SH)
    d.line(pts([tip,l,base,r,tip]),fill=GOLD_D,width=S(3),joint="curve")
    # gold guard stud at base
    d.ellipse([S(base[0]-9),S(base[1]-9),S(base[0]+9),S(base[1]+9)],fill=GOLD,outline=GOLD_D,width=S(3))

# ---------- glyphs (drawn in 256 box, centre 128,128) ----------
def g_basic(d):
    blade(d,109,113,80,16,-52); blade(d,147,143,80,16,-52)  # parallel dual shard-blades
def g_dash(d):
    for i,off in enumerate((-52,0,52)):
        col=[GOLD,CRY,WHT][i]
        d.line(pts([(92+off,72),(148+off,128),(92+off,184)]),fill=col,width=S(22),joint="curve")
    crystal(d,196,128,14,24)
def g_skill1(d):  # Dawnbrand: branded diamond + rays
    for k in range(8):
        a=math.radians(k*45); r1,r2=58,88
        d.line(pts([(128+math.cos(a)*r1,128+math.sin(a)*r1),(128+math.cos(a)*r2,128+math.sin(a)*r2)]),fill=GOLD,width=S(11))
    diamond(d,128,128,44,58,GOLD,outline=GOLD_L,width=4)
    crystal(d,128,128,20,34)
def g_skill2(d):  # sweeping arc wave
    d.arc([S(38),S(38),S(218),S(218)],start=300,end=150,fill=WHT,width=S(20))
    d.arc([S(66),S(66),S(190),S(190)],start=315,end=135,fill=GOLD,width=S(13))
    blade(d,140,116,74,14,-38); crystal(d,84,182,12,21)
def g_skill3(d):  # star burst
    p=[]
    for k in range(8):
        a=math.radians(k*45-90); r=92 if k%2==0 else 34
        p.append((128+math.cos(a)*r,128+math.sin(a)*r))
    d.polygon(pts(p),fill=WHT); d.line(pts(p+[p[0]]),fill=GOLD_D,width=S(3),joint="curve")
    diamond(d,128,128,22,30,GOLD,outline=GOLD_L,width=3)
    for k in range(4):
        a=math.radians(k*90+45)
        d.ellipse([S(128+math.cos(a)*84-8),S(128+math.sin(a)*84-8),S(128+math.cos(a)*84+8),S(128+math.sin(a)*84+8)],fill=GOLD)
def g_ult(d):  # eclipse ring + crystal
    d.ellipse([S(40),S(40),S(216),S(216)],outline=GOLD,width=S(17))
    d.ellipse([S(40),S(40),S(216),S(216)],outline=GOLD_L,width=S(4))
    for k in range(12):
        a=math.radians(k*30)
        d.line(pts([(128+math.cos(a)*94,128+math.sin(a)*94),(128+math.cos(a)*106,128+math.sin(a)*106)]),fill=GOLD,width=S(7))
    crystal(d,128,128,30,52)
def g_form(d):  # cycle arrows around crystal
    d.arc([S(44),S(44),S(212),S(212)],start=300,end=140,fill=GOLD,width=S(15))
    d.arc([S(44),S(44),S(212),S(212)],start=120,end=320,fill=CRY,width=S(15))
    for ang,col in ((140,GOLD),(320,CRY)):
        a=math.radians(ang); x,y=128+math.cos(a)*84,128+math.sin(a)*84
        t=a+math.pi/2
        p=[(x+math.cos(t)*26,y+math.sin(t)*26),(x-math.cos(a)*18-math.cos(t)*14,y-math.sin(a)*18-math.sin(t)*14),
           (x+math.cos(a)*18-math.cos(t)*14,y+math.sin(a)*18-math.sin(t)*14)]
        d.polygon(pts(p),fill=col)
    crystal(d,128,128,26,46)
def g_repair(d):
    crystal(d,128,132,36,62)
    d.line(pts([(128,96),(112,128),(140,150),(124,182)]),fill=GOLD,width=S(8),joint="curve")
    d.line(pts([(196,58),(196,98)]),fill=GOLD_L,width=S(13)); d.line(pts([(176,78),(216,78)]),fill=GOLD_L,width=S(13))
def g_sanctuary(d):  # shrine arch + crystal (icon box 256)
    d.polygon(pts([(52,214),(52,110),(128,44),(204,110),(204,214),(168,214),(168,122),(128,88),(88,122),(88,214)]),fill=PLATE2)
    d.line(pts([(52,214),(52,110),(128,44),(204,110),(204,214)]),fill=GOLD,width=S(10),joint="curve")
    d.polygon(pts([(88,214),(88,122),(128,88),(168,122),(168,214)]),fill=INK)
    d.line(pts([(88,214),(88,122),(128,88),(168,122),(168,214)]),fill=GOLD_L,width=S(7),joint="curve")
    crystal(d,128,158,22,40)
    d.line(pts([(40,222),(216,222)]),fill=GOLD,width=S(10))
def g_objective(d):
    diamond(d,128,112,52,72,PLATE2,outline=GOLD,width=8)
    crystal(d,128,112,24,42)
    d.polygon(pts([(104,196),(152,196),(128,238)]),fill=GOLD)
def g_interact(d):
    d.ellipse([S(48),S(48),S(208),S(208)],fill=PLATE2,outline=GOLD,width=S(9))
    d.line(pts([(128,78),(128,146)]),fill=WHT,width=S(20))
    d.ellipse([S(117),S(164),S(139),S(186)],fill=GOLD_L)
def g_pause(d):
    d.ellipse([S(40),S(40),S(216),S(216)],fill=PLATE2,outline=GOLD,width=S(9))
    d.rounded_rectangle([S(76),S(62),S(112),S(194)],radius=S(10),fill=WHT)
    d.rounded_rectangle([S(144),S(62),S(180),S(194)],radius=S(10),fill=WHT)
def g_map(d):
    d.polygon(pts([(44,66),(96,46),(160,66),(212,46),(212,190),(160,210),(96,190),(44,210)]),fill=PLATE2)
    d.line(pts([(44,66),(96,46),(160,66),(212,46),(212,190),(160,210),(96,190),(44,210),(44,66)]),fill=GOLD,width=S(8),joint="curve")
    d.line(pts([(96,46),(96,190)]),fill=NAVY_L,width=S(6)); d.line(pts([(160,66),(160,210)]),fill=NAVY_L,width=S(6))
    diamond(d,128,122,20,28,WHT,outline=GOLD_D,width=3)

BUTTONS=[("btn_basic",g_basic),("btn_dash",g_dash),("btn_skill1_dawnbrand",g_skill1),
         ("btn_skill2",g_skill2),("btn_skill3",g_skill3),("btn_ultimate",g_ult),
         ("btn_form",g_form),("btn_repair",g_repair)]
ICONS=[("icon_sanctuary",g_sanctuary),("icon_objective",g_objective),
       ("icon_interact",g_interact),("icon_pause",g_pause),("icon_map",g_map)]

def button(glyph,state="normal",size=256):
    img=canvas(size,size); d=ImageDraw.Draw(img); c=size/2; r=size/2-8
    plate=PLATE if state!="pressed" else (10,13,24,255)
    d.ellipse([S(c-r),S(c-r),S(c+r),S(c+r)],fill=plate)
    # navy/gold trim arcs (purple is corruption-only, QC-UI-AUDIO #3)
    d.arc([S(c-r+14),S(c-r+14),S(c+r-14),S(c+r-14)],start=25,end=155,fill=GOLD,width=S(10))
    d.arc([S(c-r+14),S(c-r+14),S(c+r-14),S(c+r-14)],start=200,end=340,fill=NAVY,width=S(6))
    # glyph layer scaled to fit
    g=canvas(256,256); glyph(ImageDraw.Draw(g))
    gs=int(size*0.78*(0.94 if state=="pressed" else 1.0))
    g=fin(g,gs,gs); img.alpha_composite(g.resize((gs*SS,gs*SS),Image.NEAREST) if False else
        Image.fromarray(__import__("numpy").array(g)).resize((gs*SS,gs*SS),Image.LANCZOS),
        (int((size-gs)/2*SS),int((size-gs)/2*SS)))
    d=ImageDraw.Draw(img)
    ring=GOLD_L if state=="pressed" else GOLD
    d.ellipse([S(c-r),S(c-r),S(c+r),S(c+r)],outline=GOLD_D,width=S(13))
    d.ellipse([S(c-r+5),S(c-r+5),S(c+r-5),S(c+r-5)],outline=ring,width=S(6))
    for k in range(4):  # crystal studs
        a=math.radians(k*90+45); x,y=c+math.cos(a)*(r-2),c+math.sin(a)*(r-2)
        diamond(d,x,y,9,13,WHT,outline=GOLD_D,width=2)
    out=fin(img,size,size)
    if state=="disabled":
        out=ImageEnhance.Color(out).enhance(0.25); out=ImageEnhance.Brightness(out).enhance(0.55)
        a=out.split()[3].point(lambda v:int(v*0.75)); out.putalpha(a)
    return out

manifest={"set":"Eclipsia Ch1 UI production-candidate","status":"production-candidate (awaiting Neonyne verdict; not wired)",
 "style":"navy-black plate / gold trim / white crystal (canon s26); purple = corruption only (boss bar/marker, corruption icon); flat palette, supersampled edges; UI tier (not 48PPU world sprites)",
 "filtering_decision":"AA/supersampled UI tier uses BILINEAR filtering + mipmaps in Unity (filterMode=1 on installed UI .meta) to avoid shimmer at non-integer scale; world pixel sprites stay point-filtered at PPU 48. Decided QC-UI-AUDIO #7, 2026-12-26.",
 "palette":{"plate_navy_black":"#101422","plate2_navy":"#1C243A","gold":"#D9A441","gold_light":"#F5D68C","corruption_purple_only":"#6E40A4","crystal_white":"#FFFFFF","crystal_shade":"#A8B8E8"},
 "assets":[]}
def save(img,name,kind,note="",border=None):
    img.save(os.path.join(OUT,name))
    e={"id":name[:-4],"file":name,"kind":kind,"size":list(img.size),"note":note}
    if border: e["sprite_border_lrtb"]=border
    manifest["assets"].append(e); return img

saved={}
for name,g in BUTTONS:
    for state,suffix in (("normal",""),("pressed","_pressed"),("disabled","_disabled")):
        saved[name+suffix]=save(button(g,state),name+suffix+".png","hud_button",
            "256px authored; display ~144-152 ref-px (HudLayout), >=64dp target")
# cooldown overlay (radial-fill in Unity Image, fillMethod=Radial360)
img=canvas(256,256); d=ImageDraw.Draw(img)
d.ellipse([S(10),S(10),S(246),S(246)],fill=(8,6,14,165))
saved["cooldown_overlay"]=save(fin(img,256,256),"cooldown_overlay.png","overlay","Unity Image Radial360 fill = cooldown fraction remaining")
# ready flash ring
img=canvas(256,256); d=ImageDraw.Draw(img)
d.ellipse([S(8),S(8),S(248),S(248)],outline=GOLD_L,width=S(12))
d.ellipse([S(22),S(22),S(234),S(234)],outline=(255,255,255,200),width=S(5))
saved["ready_flash_ring"]=save(fin(img,256,256),"ready_flash_ring.png","overlay","cooldown-ready pop (flash+sound per spec)")

for name,g in ICONS:
    img=canvas(192,192); gg=canvas(256,256); g(ImageDraw.Draw(gg))
    img.alpha_composite(gg.resize((192*SS,192*SS),Image.LANCZOS),(0,0))
    saved[name]=save(fin(img,192,192),name+".png","icon","silhouette-readable; pair with label, never colour-alone")

# ---- map markers 128: DISTINCT silhouettes (QC-UI-AUDIO #5), readable at
# 32px/greyscale by shape alone; dark outline + gold/white for light+dark maps.
# Purple only on boss (corruption). No red X.
def marker(draw_fn,name,note):
    img=canvas(128,128); d=ImageDraw.Draw(img)
    draw_fn(d); saved[name]=save(fin(img,128,128),name+".png","map_marker",note)
def _ol(d,p,w=6,col=INK): d.line(pts(p+[p[0]]),fill=col,width=S(w),joint="curve")
# player: white heading arrow (chevron) in gold ring
def _player(d):
    d.ellipse([S(14),S(14),S(114),S(114)],fill=PLATE,outline=GOLD,width=S(8))
    p=[(64,30),(92,94),(64,74),(36,94)]; d.polygon(pts(p),fill=WHT); _ol(d,p,5,GOLD_D)
marker(_player,"marker_player","heading arrow in ring; rotate to facing")
# sanctuary: shrine arch (tall arch silhouette) + crystal, gold = safe
def _sanct(d):
    p=[(28,112),(28,58),(64,18),(100,58),(100,112),(80,112),(80,64),(64,46),(48,64),(48,112)]
    d.polygon(pts(p),fill=PLATE); _ol(d,p,7,GOLD)
    crystal(d,64,84,13,24); d.line(pts([(20,118),(108,118)]),fill=GOLD,width=S(8))
marker(_sanct,"marker_sanctuary","shrine arch; same glyph family as HUD sanctuary icon; gold=safe")
# objective: tall crystal pin (only diamond silhouette) with point tail
def _obj(d):
    p=[(64,10),(94,52),(64,118),(34,52)]; d.polygon(pts(p),fill=PLATE); _ol(d,p,7,GOLD)
    crystal(d,64,52,17,30)
marker(_obj,"marker_objective","crystal pin; edge-clamp + distance in HUD; fade when close")
# boss: spiked corruption star (purple allowed) + white crack
def _boss(d):
    p=[]
    for k in range(16):
        a=math.radians(k*22.5-90); r=56 if k%2==0 else 34
        p.append((64+math.cos(a)*r,64+math.sin(a)*r))
    d.polygon(pts(p),fill=PUR_D); _ol(d,p,6,PUR_L)
    d.line(pts([(64,34),(54,62),(72,80),(60,100)]),fill=(230,200,255,255),width=S(7),joint="curve")
marker(_boss,"marker_boss","spiked corruption star; purple=corruption, shape distinct from all others")
# settlement: house (roof + walls + door)
def _settle(d):
    roof=[(18,62),(64,24),(110,62)]; d.polygon(pts(roof),fill=GOLD); _ol(d,roof,6,GOLD_D)
    d.rectangle([S(32),S(62),S(96),S(110)],fill=PLATE,outline=GOLD,width=S(7))
    d.rectangle([S(54),S(80),S(74),S(110)],fill=GOLD_L)
    d.rectangle([S(38),S(72),S(50),S(84)],fill=CRY); d.rectangle([S(78),S(72),S(90),S(84)],fill=CRY)
marker(_settle,"marker_settlement","house silhouette")
# fast travel: portal ring + crystal (circle silhouette)
def _ft(d):
    d.ellipse([S(18),S(18),S(110),S(110)],fill=PLATE,outline=GOLD,width=S(10))
    d.ellipse([S(34),S(34),S(94),S(94)],outline=NAVY_L,width=S(6))
    crystal(d,64,64,15,27)
marker(_ft,"marker_fast_travel","portal ring; sanctuary-only fast travel (Ch1 single-node locked)")
# secret: key silhouette (ring + shaft + teeth)
def _secret(d):
    d.ellipse([S(22),S(22),S(78),S(78)],fill=PLATE,outline=GOLD,width=S(10))
    d.ellipse([S(42),S(42),S(58),S(58)],fill=GOLD_L)
    d.line(pts([(70,70),(106,106)]),fill=GOLD,width=S(13))
    d.line(pts([(92,92),(108,84)]),fill=GOLD,width=S(10))
    d.line(pts([(102,102),(116,94)]),fill=GOLD,width=S(10))
marker(_secret,"marker_secret","key silhouette; undiscovered = hidden by default")
# enemy pack: three claw slashes (no red X; reads as danger by shape)
def _enemy(d):
    for i,off in enumerate((-30,0,30)):
        p=[(64+off+2,18),(64+off+24,18),(64+off-10,108),(64+off-24,108)]
        d.polygon(pts(p),fill=WHT); _ol(d,p,5,INK)
    d.line(pts([(18,116),(110,116)]),fill=GOLD,width=S(7))
marker(_enemy,"marker_enemy_pack","three claw slashes (no red X); encounter/debug + analysis use")

# ---- bars: frame + fill + ghost, 9-slice borders ----
def bar_shape(d,w,h,inset=0):
    c=18
    return [(c+inset,inset),(w-inset,inset),(w-c-inset,h-inset),(inset,h-inset)]
def make_bar(name,w,h,fill_col,fill_hi,note,ticks=0):
    img=canvas(w,h); d=ImageDraw.Draw(img)
    d.polygon(pts(bar_shape(d,w,h)),fill=INK)
    d.line(pts(bar_shape(d,w,h)+[bar_shape(d,w,h)[0]]),fill=GOLD_D,width=S(7),joint="curve")
    d.line(pts(bar_shape(d,w,h,6)+[bar_shape(d,w,h,6)[0]]),fill=GOLD,width=S(3),joint="curve")
    diamond(d,26,h/2,13,17,WHT,outline=GOLD_D,width=3)
    save(fin(img,w,h),name+"_frame.png","bar_frame",note,border=[40,12,40,12])
    for suffix,col,hi in (("fill",fill_col,fill_hi),("ghost",(120,118,140,255),(160,158,180,255))):
        img=canvas(w,h); d=ImageDraw.Draw(img)
        d.polygon(pts(bar_shape(d,w,h,9)),fill=col)
        d.polygon(pts([(27,11),(w-11,11),(w-22,h//2),(18,h//2)]),fill=hi)
        for i in range(1,ticks+1):
            x=w*i/(ticks+1); d.line(pts([(x,8),(x,h-8)]),fill=INK,width=S(5))
        save(fin(img,w,h),name+"_"+suffix+".png","bar_"+suffix,"clip/fillAmount from left; ghost = recent-loss drain",border=[40,12,40,12])
make_bar("bar_hp",640,72,(234,246,228,255),(255,255,255,255),"HP: white crystal fill (shape+position, not colour-alone)")
make_bar("bar_repair",640,64,GOLD,GOLD_L,"Repair energy: GOLD fill (SPEC F-01; purple is corruption, never a resource)")
make_bar("bar_ult",640,64,(216,204,240,255),(240,234,255,255),"Ultimate gauge: white-violet fill, LOCKED in Ch1 (Ch.8) - use bar_ult_locked_fill + reason label")
make_bar("bar_boss",960,60,PUR_D,PUR,"Boss: corruption-purple, phase ticks (3 phases Ch1 remnant)",ticks=2)

# ---- dialogue plate + name plate + choice plate ----
def plate(w,h,name,note,border):
    img=canvas(w,h); d=ImageDraw.Draw(img)
    d.rounded_rectangle([S(6),S(6),S(w-6),S(h-6)],radius=S(26),fill=(13,17,30,238))
    d.rounded_rectangle([S(6),S(6),S(w-6),S(h-6)],radius=S(26),outline=GOLD_D,width=S(9))
    d.rounded_rectangle([S(18),S(18),S(w-18),S(h-18)],radius=S(18),outline=GOLD,width=S(3))
    if h>=180: d.line(pts([(44,h-34),(w-44,h-34)]),fill=GOLD,width=S(7))
    cr=13 if h>=180 else 8
    for x,y in ((34,34),(w-34,34),(34,h-34),(w-34,h-34)):
        diamond(d,x,y,cr,cr+5,WHT,outline=GOLD_D,width=3)
    save(fin(img,w,h),name+".png","plate",note,border=border)
plate(1280,360,"dialogue_plate","9-slice; text safe inset >=56px sides; speaker name plate overlaps top-left",[64,48,64,48])
plate(460,96,"dialogue_name_plate","speaker name; overlaps dialogue_plate top edge",[48,32,48,32])
plate(760,110,"dialogue_choice_plate","choice row (fixed story: confirm/advance only, no branching)",[48,36,48,36])
img=canvas(96,96); d=ImageDraw.Draw(img)
d.line(pts([(30,24),(66,48),(30,72)]),fill=GOLD_L,width=S(15),joint="curve")
save(fin(img,96,96),"dialogue_advance_chevron.png","icon","pulse on ready-to-advance; tap anywhere also advances")

# ---- stick ----
img=canvas(320,320); d=ImageDraw.Draw(img)
d.ellipse([S(12),S(12),S(308),S(308)],fill=(13,17,30,150),outline=GOLD_D,width=S(9))
d.ellipse([S(30),S(30),S(290),S(290)],outline=NAVY_L,width=S(6))
for k in range(4):
    a=math.radians(k*90); x,y=160+math.cos(a)*128,160+math.sin(a)*128
    diamond(d,x,y,10,15,CRY,outline=GOLD_D,width=2)
save(fin(img,320,320),"stick_base.png","stick","left thumb; mirrored layout option reuses same art")
img=canvas(192,192); d=ImageDraw.Draw(img)
d.ellipse([S(10),S(10),S(182),S(182)],fill=PLATE2,outline=GOLD,width=S(10))
crystal(d,96,96,26,44)
save(fin(img,192,192),"stick_knob.png","stick","")

# ---- sheets ----
def sheet(names,cols,cell,bg,name):
    rows=math.ceil(len(names)/cols)
    img=Image.new("RGBA",(cols*cell,rows*cell),bg)
    for i,n in enumerate(names):
        im=Image.open(os.path.join(OUT,n)).convert("RGBA")
        im.thumbnail((cell-16,cell-16),Image.LANCZOS)
        img.alpha_composite(im,((i%cols)*cell+(cell-im.width)//2,(i//cols)*cell+(cell-im.height)//2))
    img.save(os.path.join(OUT,name)); return name
btn=[n+".png" for n,_ in BUTTONS]+["cooldown_overlay.png","ready_flash_ring.png"]
sheet(btn,5,280,(16,20,34,255),"sheet_buttons_dark.png")
sheet(btn,5,280,(244,242,238,255),"sheet_buttons_light.png")
icn=[n+".png" for n,_ in ICONS]+[f for f in sorted(os.listdir(OUT)) if f.startswith("marker_")]
sheet(icn,5,220,(16,20,34,255),"sheet_icons_markers_dark.png")
sheet(icn,5,220,(244,242,238,255),"sheet_icons_markers_light.png")

with open(os.path.join(OUT,"ui_manifest.json"),"w") as f: json.dump(manifest,f,indent=1)
print("UI assets:",len(manifest["assets"]))
