#!/usr/bin/env python3
"""Eclipsia Ch1 UI kit generator. Navy/gold/white-crystal; red=danger only,
purple=corruption/scarf only. Rendered RGBA -> composited on per-asset key
(magenta FF00FF, absent from palette) -> pixfix chroma-key -> despill/choke.
Status: candidate, pending independent QC. variant: day."""
import json, math, os, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = os.path.expanduser("~/workspace/your_files/ch1-assets/ui")
GAME = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/ui")
PIXFIX = os.path.expanduser("~/workspace/tools/bin/pixfix")
KEY = (255, 0, 255); SS = 3
# palette
NAVY=(11,20,55,255); NAVY2=(16,30,74,255); NAVY3=(27,47,102,255); NAVY4=(43,70,140,255)
GOLD=(201,162,39,255); GOLD_L=(242,217,140,255); GOLD_D=(122,90,18,255)
CRY=(247,251,255,255); ICE=(220,238,255,255); ICE_S=(159,184,216,255)
PARCH=(239,227,200,255); PARCH_D=(205,184,143,255); INK=(38,32,24,255)
DANGER=(193,39,45,255); DANGER_L=(232,90,90,255)
CORR=(107,33,168,255); CORR_L=(168,85,247,255); SCARF=(123,79,166,255)
GREY=(110,118,135,255); GREY_D=(62,68,84,255); WHITE=(255,255,255,255)
SKIN=(240,205,178,255); SKIN_S=(214,168,138,255)
MANIFEST=[]

def font(sz,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz*SS)
    return ImageFont.load_default()

class Cv:
    def __init__(s,w,h):
        s.w,s.h=w,h; s.im=Image.new("RGBA",(w*SS,h*SS),(0,0,0,0)); s.d=ImageDraw.Draw(s.im)
    def P(s,pts): return [(x*SS,y*SS) for x,y in pts]
    def _ov(s):
        ov=Image.new("RGBA",s.im.size,(0,0,0,0)); return ov,ImageDraw.Draw(ov)
    def _blend(s,ov): s.im.alpha_composite(ov); s.d=ImageDraw.Draw(s.im)
    def poly(s,pts,fill=None,outline=None,width=1):
        if fill and len(fill)>3 and fill[3]<255:
            ov,od=s._ov(); od.polygon(s.P(pts),fill=fill); s._blend(ov)
        else: s.d.polygon(s.P(pts),fill=fill)
        if outline: s.d.line(s.P(pts+[pts[0]]),fill=outline,width=max(1,int(width*SS)),joint="curve")
    def line(s,pts,fill,width=2):
        if fill and len(fill)>3 and fill[3]<255:
            ov,od=s._ov(); od.line(s.P(pts),fill=fill,width=max(1,int(width*SS)),joint="curve"); s._blend(ov)
        else: s.d.line(s.P(pts),fill=fill,width=max(1,int(width*SS)),joint="curve")
    def rect(s,x,y,w,h,fill=None,outline=None,width=1,r=0):
        box=[x*SS,y*SS,(x+w)*SS,(y+h)*SS]
        tgt=s.d
        if fill and len(fill)>3 and fill[3]<255:
            ov,od=s._ov(); tgt=od
        if r: tgt.rounded_rectangle(box,radius=r*SS,fill=fill,outline=outline,width=max(1,int(width*SS)))
        else: tgt.rectangle(box,fill=fill,outline=outline,width=max(1,int(width*SS)))
        if tgt is not s.d: s._blend(ov)
    def ell(s,x,y,w,h,fill=None,outline=None,width=1):
        if fill and len(fill)>3 and fill[3]<255:
            ov,od=s._ov(); od.ellipse([x*SS,y*SS,(x+w)*SS,(y+h)*SS],fill=fill,outline=outline,width=max(1,int(width*SS))); s._blend(ov)
        else: s.d.ellipse([x*SS,y*SS,(x+w)*SS,(y+h)*SS],fill=fill,outline=outline,width=max(1,int(width*SS)))
    def arc(s,x,y,w,h,a0,a1,fill,width=2):
        s.d.arc([x*SS,y*SS,(x+w)*SS,(y+h)*SS],a0,a1,fill=fill,width=max(1,int(width*SS)))
    def text(s,x,y,t,sz,fill,anchor="mm",bold=True):
        s.d.text((x*SS,y*SS),t,font=font(sz,bold),fill=fill,anchor=anchor)
    def shard(s,cx,cy,w,h,ang=0,fill=CRY,edge=ICE_S):
        pts=[(0,-h/2),(w/2,-h*0.08),(w*0.22,h/2),(-w*0.22,h/2),(-w/2,-h*0.08)]
        a=math.radians(ang); pts=[(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)) for x,y in pts]
        s.poly(pts,fill=fill,outline=edge,width=1.2)
        s.line([pts[0],(cx,cy+h*0.32)],ICE_S,1)
    def gem(s,cx,cy,r,fill=GOLD_L):
        s.poly([(cx,cy-r),(cx+r*0.7,cy),(cx,cy+r),(cx-r*0.7,cy)],fill=fill,outline=GOLD_D,width=1)
    def corner(s,x,y,dx,dy,L=18):
        s.line([(x+dx*L,y),(x,y),(x,y+dy*L)],GOLD,2.5); s.gem(x+dx*4,y+dy*4,4)
    def finish(s): return s.im.resize((s.w,s.h),Image.LANCZOS)

def despill(im):
    """Choke 1px + unmix magenta tint in edge band; protect purple (B>>R)."""
    px=im.load(); w,h=im.size; src=im.copy(); sp=src.load(); fringe=0
    for y in range(h):
        for x in range(w):
            r,g,b,a=sp[x,y]
            if a==0: continue
            edge=any(sp[nx,ny][3]<200 for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)) if 0<=nx<w and 0<=ny<h)
            if edge and r>150 and b>150 and g<min(r,b)*0.6 and abs(r-b)<45:  # magenta fringe
                fringe+=1; m=min(r,b); r2,b2=int(r-(m-g)*0.85),int(b-(m-g)*0.85)
                px[x,y]=(max(r2,g),g,max(b2,g),min(a,235))
    return im,fringe

def save(im,cat,name,nine=None,emissive=False,note=""):
    d=os.path.join(ROOT,cat); os.makedirs(d,exist_ok=True)
    tmp=f"/tmp/ui_key_{name}.png"; out=os.path.join(d,name+".png")
    if name.endswith("_ghost"):
        # FREEZE FIX 2026-12-27: ghost bars are translucent by design
        # (alpha 110). Compositing on the magenta key + chroma cut
        # destroyed them (fully transparent output). Write RGBA
        # directly, no key; soft-alpha exempt in manifest.
        im.save(out)
        MANIFEST.append(dict(id=name,category=cat,file=f"{cat}/{name}.png",w=im.width,h=im.height,
            variant="day",key="none (RGBA direct, soft alpha)",fringe_after_despill=0,interior_key_px=0,
            nine_slice=nine,emissive=False,status="candidate",
            note="ghost/damage-trail bar, translucent alpha<=110, soft_alpha_exempt"))
        return out
    bg=Image.new("RGBA",im.size,KEY+(255,)); bg.alpha_composite(im); bg.convert("RGB").save(tmp)
    subprocess.run([PIXFIX,"--no-config","process",tmp,out,"--chroma-key","FF00FF",
                    "--chroma-tolerance","0.25","--no-quantize","--grid-size","2","--overwrite"],
                   check=True,capture_output=True)
    im2=Image.open(out).convert("RGBA"); im2,fr=despill(im2); im2.save(out)
    # interior key check
    interior=sum(1 for r,g,b,a in im2.getdata() if a>200 and r>200 and g<60 and b>200)
    MANIFEST.append(dict(id=name,category=cat,file=f"{cat}/{name}.png",w=im.width,h=im.height,
        variant="day",key="FF00FF",fringe_after_despill=fr,interior_key_px=interior,
        nine_slice=nine,emissive=bool(emissive),status="candidate",note=note))
    if emissive:
        glow=Image.new("RGBA",im.size,(0,0,0,0)); gp=glow.load()
        for i,(r,g,b,a) in enumerate(im2.getdata()):
            lum=(r+g+b)/3
            if a>40 and lum>150: gp[i%im.width,i//im.width]=(r,g,b,int(a*min(1,(lum-120)/135)))
        glow=glow.filter(ImageFilter.GaussianBlur(2)); en=name+"_emissive"
        glow.save(os.path.join(d,en+".png"))
        MANIFEST.append(dict(id=en,category=cat,file=f"{cat}/{en}.png",w=im.width,h=im.height,
            variant="day",key="FF00FF",fringe_after_despill=0,interior_key_px=0,
            nine_slice=None,emissive=True,status="candidate",note="emissive of "+name))
    return out

def panel(w,h,fill=NAVY2,edge=GOLD,parch=False):
    c=Cv(w,h)
    c.rect(3,3,w-6,h-6,fill=fill,outline=GOLD_D,width=2,r=10)
    c.rect(7,7,w-14,h-14,outline=edge,width=1.2,r=7)
    if parch:
        for i in range(0,w,46): c.line([(i+10,10),(i+26,h-10)],(0,0,0,14),5)
    for x,y,dx,dy in [(8,8,1,1),(w-8,8,-1,1),(8,h-8,1,-1),(w-8,h-8,-1,-1)]: c.corner(x,y,dx,dy,16)
    c.shard(w/2,9,10,16,0)
    return c

# ---------- icon glyphs (128 canvas, silhouette-first, thick strokes) ----------
def glyph(c,name):
    cx=cy=64
    if name=="dual_blades":  # countable shards, two arcs, no hilt
        for i,a in enumerate((-38,-19,0,19,38)): c.shard(cx-30+i*7,cy+26-i*13,16,46,-52+a*0.4)
        for i,a in enumerate((-38,-19,0,19,38)): c.shard(cx+30-i*7,cy+26-i*13,16,46,52-a*0.4)
        c.gem(cx,cy+38,9)
    elif name in ("sword_locked","scythe_locked","skill_locked","ult_locked","void_locked"):
        c.shard(cx,cy-6,34,74,0,fill=GREY_D,edge=GREY)
        c.rect(cx-16,cy+22,32,26,fill=NAVY3,outline=GOLD,width=3,r=5)
        c.arc(cx-11,cy+2,22,26,180,360,GOLD,5); c.ell(cx-4,cy+30,8,8,fill=GOLD_L)
    elif name=="dawnbrand":
        for a in range(0,360,45): c.line([(cx+20*math.cos(math.radians(a)),cy+20*math.sin(math.radians(a))),
            (cx+44*math.cos(math.radians(a)),cy+44*math.sin(math.radians(a)))],GOLD,6)
        c.shard(cx,cy,30,64,0); c.ell(cx-9,cy-9,18,18,fill=GOLD_L,outline=GOLD_D,width=2)
    elif name=="form_switch":
        for i,a in enumerate(range(0,360,60)): c.shard(cx+34*math.cos(math.radians(a)),cy+34*math.sin(math.radians(a)),16,34,a+90)
        c.arc(cx-46,cy-46,92,92,300,120,GOLD,5); c.poly([(cx+40,cy-28),(cx+52,cy-6),(cx+28,cy-8)],fill=GOLD)
    elif name=="dash":
        for i,dy in enumerate((-26,0,26)): c.line([(22,cy+dy),(74-i*10,cy+dy)],ICE if i!=1 else CRY,9)
        c.poly([(74,cy-20),(108,cy),(74,cy+20),(86,cy)],fill=GOLD_L,outline=GOLD_D,width=2)
    elif name=="attack":
        for a in (-35,0,35): c.shard(cx+math.sin(math.radians(a))*30,cy-math.cos(math.radians(a))*8,17,58,a)
        c.arc(cx-44,cy-44,88,88,20,160,GOLD,6)
    elif name=="interact":
        c.gem(cx,cy-16,26); c.line([(cx,cy+14),(cx,cy+40)],GOLD,7); c.ell(cx-6,cy+40,12,12,fill=GOLD_L)
    elif name=="heal":
        c.rect(cx-11,cy-38,22,76,fill=CRY,outline=ICE_S,width=2,r=4); c.rect(cx-38,cy-11,76,22,fill=CRY,outline=ICE_S,width=2,r=4)
        c.gem(cx,cy,10)
    elif name=="shield":
        c.poly([(cx,20),(100,34),(100,66),(cx,110),(28,66),(28,34)],fill=NAVY3,outline=GOLD,width=4)
        c.shard(cx,cy,24,52,0)
    elif name=="radiance":
        c.ell(cx-20,cy-20,40,40,fill=GOLD_L,outline=GOLD_D,width=3)
        for a in range(0,360,30): c.line([(cx+28*math.cos(math.radians(a)),cy+28*math.sin(math.radians(a))),
            (cx+46*math.cos(math.radians(a)),cy+46*math.sin(math.radians(a)))],GOLD,6)
    elif name=="ember":
        c.poly([(cx,18),(88,58),(80,96),(cx,110),(48,96),(40,58)],fill=(232,122,42,255),outline=GOLD_D,width=3)
        c.poly([(cx,52),(76,78),(cx,100),(52,78)],fill=GOLD_L)
    elif name=="corruption":  # purple ONLY here
        for dx,h in ((-28,56),(0,84),(28,62)): c.poly([(cx+dx,110),(cx+dx-13,110-h*0.5),(cx+dx,110-h),(cx+dx+13,110-h*0.5)],fill=CORR,outline=CORR_L,width=2)
        c.line([(cx,110),(cx-4,66),(cx+5,40)],CORR_L,4)
    elif name=="danger":
        c.poly([(cx,18),(112,104),(16,104)],fill=DANGER,outline=GOLD_L,width=4)
        c.rect(cx-5,cy-16,10,38,fill=WHITE,r=4); c.ell(cx-5,cy+30,10,10,fill=WHITE)
    elif name=="stun":
        for a in range(0,360,72): c.gem(cx+36*math.cos(math.radians(a)),cy-10+22*math.sin(math.radians(a)),11,GOLD_L)
        c.line([(cx-30,cy+34),(cx+30,cy+34)],ICE_S,6)
    elif name=="slow":
        c.ell(cx-38,cy-38,76,76,outline=ICE,width=7); c.line([(cx,cy),(cx,cy-28)],CRY,7); c.line([(cx,cy),(cx+22,cy+12)],GOLD,7)
    elif name=="regen":
        c.arc(cx-40,cy-40,80,80,300,210,GOLD,8); c.poly([(cx-34,cy+22),(cx-12,cy+30),(cx-30,cy+44)],fill=GOLD)
        c.rect(cx-6,cy-22,12,44,fill=CRY,r=3); c.rect(cx-22,cy-6,44,12,fill=CRY,r=3)
    elif name=="bread":
        c.ell(24,44,80,48,fill=(196,138,74,255),outline=(130,84,38,255),width=3)
        for dx in (-22,0,22): c.line([(cx+dx-8,56),(cx+dx+8,70)],(240,205,150,255),6)
    elif name=="herb":
        c.line([(cx,108),(cx,36)],(70,130,70,255),6)
        for i,dy in enumerate((44,64,84)):
            c.ell(cx-36,dy-12,34,20,fill=(96,168,92,255),outline=(52,102,54,255),width=2)
            c.ell(cx+2,dy-12,34,20,fill=(120,190,104,255),outline=(52,102,54,255),width=2)
    elif name=="soup_pot":
        c.ell(26,52,76,52,fill=NAVY3,outline=GOLD,width=4); c.rect(22,42,84,14,fill=GOLD_D,r=6)
        c.ell(cx-8,28,16,16,fill=GOLD_L,outline=GOLD_D,width=2)
        c.arc(cx-16,6,32,30,200,340,ICE,4)
    elif name=="crystal_shard":
        c.shard(cx-16,cy+8,26,66,-18); c.shard(cx+20,cy-4,30,84,12); c.gem(cx+2,cy+38,9)
    elif name=="relic":
        c.ell(cx-34,cy-34,68,68,fill=NAVY3,outline=GOLD,width=5); c.shard(cx,cy,24,52,0)
        for a in range(0,360,90): c.gem(cx+34*math.cos(math.radians(a)),cy+34*math.sin(math.radians(a)),7)
    elif name=="key":
        c.ell(22,34,44,44,outline=GOLD,width=10); c.line([(60,72),(104,104)],GOLD,11)
        c.line([(88,88),(104,76)],GOLD,9); c.line([(100,100),(114,88)],GOLD,9)
    elif name=="letter":
        c.rect(20,36,88,58,fill=PARCH,outline=GOLD_D,width=3,r=4)
        c.line([(20,38),(cx,74),(108,38)],GOLD_D,4); c.gem(cx,84,10,DANGER_L)
    elif name=="pouch":
        c.poly([(cx-30,52),(cx+30,52),(cx+38,96),(cx,112),(cx-38,96)],fill=(150,104,62,255),outline=(96,64,34,255),width=3)
        c.rect(cx-18,34,36,18,fill=GOLD_D,r=6); c.gem(cx,80,11)
    elif name=="rest":
        c.arc(28,26,72,72,110,340,GOLD_L,11); c.shard(88,38,15,32,20); c.gem(102,72,8)
    elif name=="repair":
        c.line([(34,96),(82,48)],GREY,13); c.arc(64,18,48,48,120,330,GOLD,12)
        c.line([(96,96),(52,52)],ICE_S,10); c.shard(40,40,16,34,-45)
    elif name=="reset_skills":
        c.arc(cx-42,cy-42,84,84,40,330,GOLD,9); c.poly([(cx+30,cy-44),(cx+52,cy-22),(cx+24,cy-16)],fill=GOLD)
        c.shard(cx,cy,24,54,0)
    elif name=="fast_travel":
        c.shard(cx,cy-14,34,76,0); c.arc(cx-44,cy+6,88,52,15,165,GOLD,7); c.gem(cx,cy+44,10)
    elif name=="save":
        c.shard(cx,cy-10,36,80,0); c.rect(28,92,72,14,fill=NAVY3,outline=GOLD,width=3,r=5)
    elif name=="quest":
        c.gem(cx,44,24); c.rect(cx-6,72,12,34,fill=GOLD,r=5)
    elif name=="codex":
        c.rect(30,24,68,84,fill=NAVY3,outline=GOLD,width=4,r=5); c.line([(cx,24),(cx,108)],GOLD,4)
        c.shard(cx,62,20,40,0)
    elif name=="map_icon":
        c.poly([(24,36),(52,26),(76,38),(104,28),(104,94),(76,104),(52,92),(24,102)],fill=PARCH,outline=GOLD_D,width=3)
        c.line([(52,26),(52,92)],GOLD_D,3); c.line([(76,38),(76,104)],GOLD_D,3); c.gem(64,62,10,DANGER_L)
    elif name=="settings":
        for a in range(0,360,45):
            x,y=cx+38*math.cos(math.radians(a)),cy+38*math.sin(math.radians(a)); c.rect(x-9,y-9,18,18,fill=GOLD,outline=GOLD_D,width=2,r=3)
        c.ell(cx-32,cy-32,64,64,fill=NAVY3,outline=GOLD,width=4); c.ell(cx-13,cy-13,26,26,fill=CRY,outline=ICE_S,width=3)
    elif name=="volume":
        c.poly([(26,52),(48,52),(78,28),(78,100),(48,76),(26,76)],fill=CRY,outline=ICE_S,width=3)
        c.arc(66,36,44,56,-55,55,GOLD,6); c.arc(58,24,62,80,-55,55,GOLD,6)
    elif name=="music":
        c.line([(52,96),(52,34),(94,24),(94,84)],GOLD,8); c.ell(30,84,26,20,fill=CRY,outline=ICE_S,width=2); c.ell(72,72,26,20,fill=CRY,outline=ICE_S,width=2)
    elif name=="brightness":
        c.ell(cx-20,cy-20,40,40,fill=GOLD_L,outline=GOLD_D,width=3)
        for a in range(0,360,45): c.line([(cx+30*math.cos(math.radians(a)),cy+30*math.sin(math.radians(a))),
            (cx+46*math.cos(math.radians(a)),cy+46*math.sin(math.radians(a)))],GOLD,7)
    elif name=="controls":
        c.rect(18,44,92,44,fill=NAVY3,outline=GOLD,width=4,r=18)
        c.line([(40,56),(40,76)],CRY,7); c.line([(30,66),(50,66)],CRY,7)
        for dx,dy in ((82,56),(94,66),(82,76),(70,66)): c.ell(dx-5,dy-5,10,10,fill=GOLD_L)
    elif name=="accessibility":
        c.ell(cx-11,16,22,22,fill=CRY,outline=ICE_S,width=2)
        c.line([(cx,40),(cx,74)],CRY,10); c.line([(34,52),(94,52)],CRY,10)
        c.line([(cx,74),(42,106)],CRY,10); c.line([(cx,74),(86,106)],CRY,10)
    elif name=="language":
        c.ell(cx-40,cy-40,80,80,outline=ICE,width=6); c.ell(cx-18,cy-40,36,80,outline=ICE,width=4)
        c.line([(cx-40,cy),(cx+40,cy)],ICE,4)
    elif name=="graphics":
        c.rect(20,30,88,58,fill=NAVY3,outline=GOLD,width=4,r=6)
        c.poly([(30,80),(54,50),(72,68),(84,54),(98,80)],fill=ICE_S); c.ell(84,38,14,14,fill=GOLD_L)
        c.line([(cx,88),(cx,102)],GOLD,6); c.line([(42,104),(86,104)],GOLD,6)
    elif name=="vibration":
        c.rect(48,22,32,84,fill=NAVY3,outline=GOLD,width=4,r=8); c.shard(cx,cy,16,36,0)
        for dx in (-30,30): c.arc(cx+dx-14,cy-26,28,52,110,250 if dx<0 else 70,GOLD,5)
    elif name=="check":
        c.line([(28,68),(54,94),(102,34)],GOLD_L,14)
    elif name=="cross":
        c.line([(36,36),(92,92)],DANGER_L,14); c.line([(92,36),(36,92)],DANGER_L,14)
    elif name=="back":
        c.line([(88,32),(44,64),(88,96)],GOLD_L,13); c.line([(44,64),(104,64)],GOLD,9)
    elif name=="pause":
        c.rect(38,28,18,72,fill=CRY,r=5); c.rect(72,28,18,72,fill=CRY,r=5)
    elif name=="play":
        c.poly([(42,28),(98,64),(42,100)],fill=GOLD_L,outline=GOLD_D,width=3)
    elif name=="offense":
        c.shard(cx-20,cy,20,76,-24); c.shard(cx+20,cy,20,76,24); c.gem(cx,cy+30,10)
    elif name=="defense":
        glyph(c,"shield")
    elif name=="mobility":
        glyph(c,"dash")
    elif name=="inn":
        c.poly([(cx,22),(104,58),(88,58),(88,104),(40,104),(40,58),(24,58)],fill=NAVY3,outline=GOLD,width=4)
        c.rect(cx-11,72,22,32,fill=GOLD_D,r=8); c.gem(cx,52,9)
    elif name=="trader":
        c.line([(cx,20),(cx,96)],GOLD,7); c.line([(28,38),(100,38)],GOLD,6)
        c.poly([(16,64),(40,64),(28,42)],fill=ICE,outline=ICE_S,width=2); c.poly([(88,64),(112,64),(100,42)],fill=ICE,outline=ICE_S,width=2)
        c.line([(42,104),(86,104)],GOLD,7)
    elif name=="boss_marker":
        c.poly([(cx,16),(84,44),(104,34),(94,84),(cx,112),(34,84),(24,34),(44,44)],fill=DANGER,outline=GOLD_L,width=3)
        c.ell(cx-7,cy-4,14,14,fill=WHITE)
    elif name=="sanctuary_marker":
        c.shard(cx,cy-12,34,78,0); c.arc(cx-42,cy+2,84,56,10,170,GOLD,7)
    elif name=="player_marker":
        c.poly([(cx,16),(92,96),(cx,76),(36,96)],fill=CRY,outline=GOLD_D,width=4); c.gem(cx,58,10)
    elif name=="poi_marker":
        c.poly([(cx,112),(30,66),(30,40),(cx,18),(98,40),(98,66)],fill=NAVY3,outline=GOLD,width=4); c.gem(cx,52,14)
    elif name=="undiscovered":
        c.text(cx,cy,"?",64,GREY); c.ell(cx-42,cy-42,84,84,outline=GREY,width=5)
    elif name=="north":
        c.poly([(cx,14),(84,84),(cx,66),(44,84)],fill=GOLD_L,outline=GOLD_D,width=3); c.text(cx,104,"N",26,CRY)
    else:
        c.shard(cx,cy,34,76,0); c.gem(cx,cy,11)
    return c

ICONS=["dual_blades","sword_locked","scythe_locked","dawnbrand","skill_locked","ult_locked","form_switch","dash","attack","interact",
"heal","shield","radiance","ember","void_locked","corruption","danger","stun","slow","regen",
"bread","herb","soup_pot","crystal_shard","relic","key","letter","pouch",
"rest","repair","reset_skills","fast_travel","save","quest","codex","map_icon",
"settings","volume","music","brightness","controls","accessibility","language","graphics","vibration",
"check","cross","back","pause","play","offense","defense","mobility","inn","trader"]
MARKERS=["player_marker","sanctuary_marker","quest","poi_marker","boss_marker","undiscovered","north","danger","fast_travel","inn","trader"]
GLOW={"dual_blades","dawnbrand","form_switch","crystal_shard","relic","sanctuary_marker","fast_travel","radiance","player_marker","quest"}

# ---------- states / buttons / bars ----------
STATES=["normal","hover","pressed","disabled","locked"]
def state_col(st,base=NAVY2):
    return {"normal":base,"hover":NAVY3,"pressed":NAVY,"disabled":(40,46,64,255),"locked":(30,34,52,255)}[st]
def button(w,h,st,kind="primary"):
    c=Cv(w,h); fill=state_col(st, NAVY3 if kind=="primary" else NAVY2)
    if kind=="danger": fill={"normal":(90,22,28,255),"hover":(120,28,34,255),"pressed":(64,14,20,255),"disabled":(52,44,48,255),"locked":(44,36,44,255)}[st]
    edge=GOLD if st in("normal","hover") else (GOLD_L if st=="pressed" else GREY)
    dy=2 if st=="pressed" else 0
    c.rect(3,3+dy,w-6,h-6,fill=fill,outline=edge,width=3 if st=="hover" else 2,r=min(14,h//3))
    c.rect(8,8+dy,w-16,h-16,outline=(255,255,255,40),width=1,r=min(10,h//3))
    c.shard(18,h/2+dy,10,20,0,fill=GREY if st in("disabled","locked") else CRY)
    c.shard(w-18,h/2+dy,10,20,0,fill=GREY if st in("disabled","locked") else CRY)
    if st=="locked":
        c.rect(w/2-13,h/2-4,26,22,fill=NAVY,outline=GOLD,width=2.5,r=4); c.arc(w/2-9,h/2-20,18,20,180,360,GOLD,4)
    return c.finish()
def round_btn(d,st):
    c=Cv(d,d); fill=state_col(st,NAVY3); edge=GOLD_L if st in("hover","pressed") else (GOLD if st=="normal" else GREY)
    c.ell(4,4,d-8,d-8,fill=fill,outline=edge,width=4 if st=="hover" else 3)
    c.ell(11,11,d-22,d-22,outline=(255,255,255,36),width=2)
    for a in range(0,360,60): c.gem(d/2+(d/2-7)*math.cos(math.radians(a)),d/2+(d/2-7)*math.sin(math.radians(a)),4,
        GOLD_L if st not in("disabled","locked") else GREY)
    if st=="locked":
        c.rect(d/2-14,d/2-2,28,24,fill=NAVY,outline=GOLD,width=3,r=4); c.arc(d/2-10,d/2-22,20,22,180,360,GOLD,4)
    return c.finish()
def bar(w,h,kind,part):
    c=Cv(w,h)
    cols={"hp":((46,160,90,255),(120,220,150,255)),"energy":(ICE_S,CRY),"ult":(GOLD,GOLD_L),
          "boss":(DANGER,DANGER_L),"xp":(NAVY4,ICE)}
    base,hi=cols[kind]
    if part=="frame":
        c.poly([(6,h/2),(20,4),(w-20,4),(w-6,h/2),(w-20,h-4),(20,h-4)],fill=NAVY,outline=GOLD,width=2.5)
        c.shard(16,h/2,12,h-6,0); c.shard(w-16,h/2,12,h-6,0)
    elif part in("fill","ghost"):
        col=hi if part=="ghost" else base
        if part=="ghost": col=col[:3]+(110,)
        c.poly([(22,h/2),(30,7),(w-30,7),(w-22,h/2),(w-30,h-7),(30,h-7)],fill=col)
        c.rect(30,8,w-60,max(3,h//4),fill=(255,255,255,70))
    elif part=="segment":
        for i in range(1,5): c.line([(w*i/5,5),(w*i/5,h-5)],NAVY,3)
    return c.finish()

def portrait(who):
    c=Cv(256,256); c.rect(0,0,256,256,fill=NAVY2)
    for i in range(8): c.line([(i*36,256),(i*36+90,0)],(255,255,255,10),14)
    c.ell(38,30,180,180,fill=NAVY3,outline=GOLD,width=3)
    if who=="elyra":
        c.arc(78,18,100,44,180,360,GOLD_L,4)  # halo
        c.ell(58,74,26,26,fill=GOLD,outline=GOLD_D,width=3); c.ell(172,74,26,26,fill=GOLD,outline=GOLD_D,width=3)  # ear units
        c.poly([(64,256),(78,178),(178,178),(192,256)],fill=(22,22,30,255),outline=ICE_S,width=2)  # black armour dress/cloak
        c.poly([(88,182),(168,182),(150,216),(106,216)],fill=SCARF)  # purple scarf ONLY
        c.ell(84,58,88,104,fill=SKIN,outline=SKIN_S,width=2)
        c.poly([(78,96),(82,48),(128,34),(176,50),(180,118),(162,92),(150,64),(108,62),(92,96)],fill=CRY,outline=ICE_S,width=2)  # white bob
        c.ell(102,106,13,17,fill=DANGER); c.ell(142,106,13,17,fill=DANGER)  # red eyes
        c.gem(128,196,9,DANGER_L); c.line([(116,140),(140,140)],(170,110,100,255),3)
        c.shard(44,150,18,44,-24); c.shard(212,150,18,44,24)
    elif who=="nia":
        c.poly([(62,256),(82,182),(174,182),(194,256)],fill=(122,84,52,255),outline=GOLD_D,width=2)
        c.rect(96,196,64,60,fill=(214,196,160,255),r=8); c.ell(150,214,34,34,fill=(96,140,80,255),outline=GOLD_D,width=2)
        c.ell(86,60,84,100,fill=(238,196,160,255),outline=SKIN_S,width=2)
        c.poly([(80,110),(84,52),(128,38),(174,54),(178,124),(158,84),(104,78),(90,116)],fill=(92,54,34,255))
        c.ell(104,108,11,15,fill=INK); c.ell(142,108,11,15,fill=INK)
        c.arc(110,126,36,24,15,165,(170,100,90,255),4)
        for dx in (-34,34): c.ell(128+dx-9,128,18,12,fill=(240,160,150,120))
    elif who=="maren":
        c.poly([(58,256),(80,176),(176,176),(198,256)],fill=(74,82,66,255),outline=GOLD_D,width=2)
        c.line([(196,256),(206,90)],(110,78,48,255),9); c.shard(206,72,16,36,10)
        c.rect(66,196,52,46,fill=(150,104,62,255),outline=GOLD_D,width=2,r=6)
        c.ell(86,56,84,104,fill=SKIN,outline=SKIN_S,width=2)
        c.poly([(82,92),(90,46),(128,38),(168,48),(176,92),(156,66),(104,64)],fill=(70,58,50,255))
        c.poly([(98,138),(158,138),(146,172),(112,172)],fill=(90,74,64,255))  # beard
        c.ell(104,104,11,13,fill=INK); c.ell(142,104,11,13,fill=INK)
        c.line([(100,96),(118,94)],INK,4); c.line([(138,94),(156,96)],INK,4)
    else:  # alba
        c.poly([(60,256),(82,180),(174,180),(196,256)],fill=(226,214,190,255),outline=GOLD_D,width=2)
        c.rect(98,192,60,64,fill=(250,246,235,255),outline=PARCH_D,width=2,r=8); c.gem(128,214,10)
        c.ell(86,58,84,102,fill=(242,210,182,255),outline=SKIN_S,width=2)
        c.poly([(78,128),(82,50),(128,36),(176,52),(180,140),(160,76),(100,74),(88,132)],fill=(150,96,52,255))
        c.ell(104,106,11,15,fill=(70,50,30,255)); c.ell(142,106,11,15,fill=(70,50,30,255))
        c.arc(108,124,40,26,15,165,(170,100,90,255),4); c.gem(128,52,8)
    return c.finish()

def main():
    # panels (9-slice, margins 28)
    for name,w,h,parch in [("panel_navy",256,256,0),("panel_parchment",256,256,1),("panel_dark",256,256,0),
        ("dialogue_box",512,160,1),("nameplate",256,64,0),("tooltip",256,128,0),("modal_confirm",384,256,0),
        ("inventory_panel",512,384,0),("map_panel",512,384,1),("skilltree_panel",512,384,0),
        ("settings_panel",512,384,0),("sanctuary_panel",384,320,0),("journal_panel",512,384,1),
        ("quest_tracker",320,128,0),("title_panel",512,192,0)]:
        fill=PARCH if parch else (NAVY if name=="panel_dark" else NAVY2)
        save(panel(w,h,fill=fill,parch=bool(parch)).finish(),"panels",name,nine=[28,28,28,28],note="9-slice")
    # buttons x states
    for kind,w,h in [("button_primary",256,72),("button_secondary",256,72),("button_danger",256,72),
                     ("button_tab",192,64),("button_small",160,56)]:
        for st in STATES: save(button(w,h,st,"danger" if "danger" in kind else "primary"),"buttons",f"{kind}_{st}",nine=[24,24,18,18])
    for st in STATES:
        save(round_btn(128,st),"buttons",f"button_round_{st}")
        save(round_btn(96,st),"buttons",f"button_round_small_{st}")
        c=Cv(72,72); c.ell(4,4,64,64,fill=state_col(st,NAVY3),outline=GOLD if st=="normal" else GREY,width=3)
        c.line([(24,24),(48,48)],DANGER_L if st!="disabled" else GREY,8); c.line([(48,24),(24,48)],DANGER_L if st!="disabled" else GREY,8)
        save(c.finish(),"buttons",f"button_close_{st}")
        c=Cv(72,72); c.ell(4,4,64,64,fill=state_col(st,NAVY3),outline=GOLD if st=="normal" else GREY,width=3)
        c.poly([(28,20),(52,36),(28,52)],fill=GOLD_L if st not in("disabled","locked") else GREY)
        save(c.finish(),"buttons",f"button_arrow_right_{st}")
    # bars
    for kind,w,h in [("hp",420,36),("energy",360,28),("ult",360,32),("boss",640,40),("xp",420,18)]:
        for part in ("frame","fill","ghost","segment"):
            save(bar(w,h,kind,part),"bars",f"bar_{kind}_{part}",nine=[28,28,8,8],emissive=(kind=="ult" and part=="fill"))
    # HUD
    c=Cv(512,128); c.poly([(8,64),(40,14),(430,14),(470,44),(430,84),(60,84),(24,104)],fill=NAVY,outline=GOLD,width=3)
    c.ell(18,18,92,92,fill=NAVY3,outline=GOLD,width=4); c.shard(64,64,30,64,0)
    save(c.finish(),"hud","hud_frame",nine=[60,60,20,20],emissive=True)
    for name,d in [("portrait_frame_round",160),("minimap_frame_round",256)]:
        c=Cv(d,d); c.ell(6,6,d-12,d-12,fill=NAVY,outline=GOLD,width=5); c.ell(16,16,d-32,d-32,outline=ICE_S,width=2)
        for a in range(0,360,45): c.gem(d/2+(d/2-8)*math.cos(math.radians(a)),d/2+(d/2-8)*math.sin(math.radians(a)),6)
        c.shard(d/2,14,16,30,0); save(c.finish(),"hud",name)
    c=Cv(256,256); c.rect(6,6,244,244,fill=NAVY,outline=GOLD,width=5,r=18); c.rect(18,18,220,220,outline=ICE_S,width=2,r=12)
    for x,y,dx,dy in [(14,14,1,1),(242,14,-1,1),(14,242,1,-1),(242,242,-1,-1)]: c.corner(x,y,dx,dy,24)
    save(c.finish(),"hud","minimap_frame_square")
    c=Cv(512,64); c.rect(4,14,504,36,fill=NAVY,outline=GOLD,width=2.5,r=16)
    for i,x in enumerate(range(48,480,54)):
        c.line([(x,24),(x,40)],ICE_S,3)
        if i%2==0: c.gem(x,32,6)
    c.poly([(256,4),(272,30),(240,30)],fill=GOLD_L,outline=GOLD_D,width=2); save(c.finish(),"hud","compass_strip",nine=[32,32,16,16])
    c=Cv(192,192); c.ell(8,8,176,176,fill=NAVY2,outline=ICE_S,width=4); c.ell(28,28,136,136,outline=(255,255,255,60),width=2)
    for a in range(0,360,90): c.gem(96+78*math.cos(math.radians(a)),96+78*math.sin(math.radians(a)),7)
    save(c.finish(),"hud","joystick_base")
    c=Cv(96,96); c.ell(6,6,84,84,fill=NAVY3,outline=GOLD,width=4); c.shard(48,48,26,52,0); save(c.finish(),"hud","joystick_knob",emissive=True)
    for pct in (25,50,75,100):
        c=Cv(128,128); c.ell(8,8,112,112,fill=(8,12,34,255),outline=GREY,width=3)
        c.arc(14,14,100,100,-90,-90+360*pct/100,GOLD_L,9); save(c.finish(),"hud",f"cooldown_sweep_{pct}")
    c=Cv(96,96); c.poly([(48,6),(62,34),(90,48),(62,62),(48,90),(34,62),(6,48),(34,34)],outline=DANGER_L,width=5)
    c.ell(40,40,16,16,fill=DANGER); save(c.finish(),"hud","target_marker",emissive=True)
    c=Cv(128,128); c.arc(16,16,96,96,0,360,GOLD_L,6); c.shard(64,64,28,60,0); save(c.finish(),"hud","interact_ring",emissive=True)
    # icons + markers
    for n in ICONS: save(glyph(Cv(128,128),n).finish(),"icons",f"icon_{n}",emissive=n in GLOW)
    for n in MARKERS: save(glyph(Cv(128,128),n).finish(),"markers",f"marker_{n}",emissive=n in GLOW)
    c=Cv(96,96); c.poly([(48,8),(78,64),(48,50),(18,64)],fill=GOLD_L,outline=GOLD_D,width=3); save(c.finish(),"markers","marker_objective_arrow",emissive=True)
    c=Cv(128,128); c.ell(14,14,100,100,fill=(107,33,168,70),outline=CORR_L,width=4); glyph(c,"corruption"); save(c.finish(),"markers","marker_danger_zone")
    # portraits + frames
    for who in ("elyra","nia","maren","alba"): save(portrait(who),"portraits",f"portrait_{who}",note="identity candidate; independent QC pending")
    c=Cv(288,288); c.rect(8,8,272,272,outline=GOLD,width=6,r=20); c.rect(22,22,244,244,outline=GOLD_L,width=2,r=14)
    for x,y,dx,dy in [(16,16,1,1),(272,16,-1,1),(16,272,1,-1),(272,272,-1,-1)]: c.corner(x,y,dx,dy,34)
    c.shard(144,16,20,38,0); save(c.finish(),"portraits","portrait_frame")
    # inventory slots / tabs
    for st in STATES:
        c=Cv(128,128); c.rect(6,6,116,116,fill=state_col(st,NAVY2),outline=GOLD_L if st=="hover" else (GOLD if st=="normal" else GREY),width=4 if st=="hover" else 3,r=14)
        c.rect(16,16,96,96,outline=(255,255,255,34),width=2,r=10)
        if st=="locked": glyph(c,"skill_locked")
        save(c.finish(),"inventory",f"slot_{st}")
    for n in ("codex","bread","herb","quest","key"): save(glyph(Cv(128,128),n).finish(),"inventory",f"tab_{n}")
    # skill tree nodes/connectors
    for kind,d in [("node_small",96),("node_major",128),("node_ult",160)]:
        for st in STATES:
            c=Cv(d,d); edge=GOLD_L if st=="hover" else (GOLD if st in("normal","pressed") else GREY)
            pts=[(d/2,6),(d-10,d/2),(d/2,d-6),(10,d/2)]
            c.poly(pts,fill=state_col(st,NAVY3),outline=edge,width=4)
            c.shard(d/2,d/2,d*0.28,d*0.52,0,fill=GREY if st in("disabled","locked") else CRY)
            if st=="locked": c.rect(d/2-13,d/2+8,26,22,fill=NAVY,outline=GOLD,width=2.5,r=4)
            save(c.finish(),"skilltree",f"{kind}_{st}",emissive=(kind=="node_ult" and st=="normal"))
    c=Cv(128,32); c.line([(4,16),(124,16)],GOLD,7); c.gem(64,16,9); save(c.finish(),"skilltree","connector_line",nine=[16,16,12,12])
    c=Cv(128,32); c.line([(4,16),(124,16)],GREY_D,7); save(c.finish(),"skilltree","connector_line_locked",nine=[16,16,12,12])
    # settings controls
    c=Cv(320,48); c.rect(8,16,304,16,fill=NAVY,outline=GOLD_D,width=2.5,r=8); save(c.finish(),"settings","slider_track",nine=[16,16,16,16])
    c=Cv(320,48); c.rect(8,16,304,16,fill=GOLD,r=8); c.rect(8,18,304,5,fill=GOLD_L,r=3); save(c.finish(),"settings","slider_fill",nine=[16,16,16,16])
    for st in STATES:
        c=Cv(56,56); c.poly([(28,4),(48,28),(28,52),(8,28)],fill=state_col(st,NAVY3),outline=GOLD if st=="normal" else GREY,width=3); c.gem(28,28,8)
        save(c.finish(),"settings",f"slider_knob_{st}")
    for on in ("on","off"):
        c=Cv(128,64); c.rect(4,8,120,48,fill=NAVY3 if on=="on" else GREY_D,outline=GOLD if on=="on" else GREY,width=3,r=24)
        c.ell(70 if on=="on" else 12,14,36,36,fill=CRY if on=="on" else GREY,outline=GOLD_D,width=2)
        if on=="on": c.shard(88,32,14,28,0)
        save(c.finish(),"settings",f"toggle_{on}")
    c=Cv(320,64); c.rect(4,4,312,56,fill=NAVY2,outline=GOLD,width=3,r=12); c.poly([(272,22),(296,22),(284,42)],fill=GOLD_L)
    save(c.finish(),"settings","dropdown",nine=[24,24,16,16])
    c=Cv(64,320); c.rect(20,8,24,304,fill=NAVY,outline=GOLD_D,width=2.5,r=12); save(c.finish(),"settings","scrollbar_track",nine=[16,16,20,20])
    c=Cv(64,128); c.rect(18,6,28,116,fill=NAVY3,outline=GOLD,width=3,r=14); c.gem(32,64,9); save(c.finish(),"settings","scrollbar_thumb",nine=[16,16,24,24])
    # sanctuary / fast travel list row + map art + title
    for st in STATES: save(button(384,80,st),"sanctuary",f"fast_travel_row_{st}",nine=[28,28,20,20])
    c=Cv(1024,640); c.rect(0,0,1024,640,fill=PARCH)
    for i in range(60): c.ell((i*173)%1000,(i*97)%620,90,40,fill=(0,0,0,10))
    c.poly([(0,470),(240,400),(430,470),(650,410),(1024,500),(1024,640),(0,640)],fill=(150,178,120,255))  # fields
    c.poly([(0,120),(300,60),(560,130),(820,70),(1024,140),(1024,0),(0,0)],fill=(196,178,150,255))  # battlefield north
    c.line([(90,540),(330,470),(560,500),(800,430),(950,380)],(240,230,205,255),34)  # road
    c.line([(90,540),(330,470),(560,500),(800,430),(950,380)],GOLD_D,4)
    c.line([(620,640),(660,500),(640,360),(700,200)],(120,180,200,255),26)  # stream/ford
    for x,y in [(820,400),(870,360),(790,350),(920,420)]:
        c.rect(x,y,54,42,fill=(250,244,228,255),outline=GOLD_D,width=3,r=4); c.poly([(x-6,y),(x+27,y-28),(x+60,y)],fill=(160,90,60,255))
    for x,y in [(180,180),(260,140),(360,200),(120,260)]:
        c.rect(x,y,16,90,fill=(245,240,230,255),outline=PARCH_D,width=2); c.line([(x-8,y),(x+24,y)],GOLD_D,5)
    c.ell(430,250,150,90,fill=(107,33,168,120),outline=CORR,width=4)  # corruption pool (purple, correct)
    c.shard(150,470,34,80,0); c.shard(850,300,34,80,0); c.gem(560,500,14,DANGER_L)
    c.text(512,44,"THE WEST",40,INK); c.text(850,486,"BRIARFORD",24,INK); c.text(210,320,"BATTLEFIELD",22,INK)
    save(c.finish(),"screens","map_west",note="U11; markers separate")
    c=Cv(1024,320)
    for i,ch in enumerate("ECLIPSIA"): c.text(150+i*104,170,ch,118,GOLD_L)
    c.ell(452,28,120,120,fill=NAVY,outline=GOLD,width=5); c.shard(512,88,44,104,0)
    c.line([(120,252),(904,252)],GOLD,4); c.gem(512,252,12)
    save(c.finish(),"screens","title_logo",emissive=True,note="U14; display font is runtime theme, logo art candidate")
    c=Cv(512,512); c.rect(0,0,512,512,fill=NAVY); c.ell(96,96,320,320,fill=(6,10,30,255),outline=GOLD,width=8)
    c.shard(256,256,130,330,0); c.arc(116,116,280,280,200,340,GOLD_L,10)
    save(c.finish(),"screens","app_icon_crystal_eclipse",emissive=True)
    c=Cv(1280,720); c.rect(0,0,1280,720,fill=NAVY)
    for i in range(90): c.gem((i*211)%1280,(i*131)%620,3+(i%3),ICE)
    c.poly([(0,560),(320,470),(640,540),(960,460),(1280,550),(1280,720),(0,720)],fill=(20,34,80,255))
    c.ell(500,90,280,280,fill=(6,10,30,255),outline=GOLD,width=7); c.shard(640,230,110,280,0)
    for i,ch in enumerate("ECLIPSIA"): c.text(350+i*84,500,ch,88,GOLD_L)
    save(c.finish(),"screens","splash",note="U14")
    # manifest + copy to game
    with open(os.path.join(ROOT,"manifest.json"),"w") as f: json.dump(MANIFEST,f,indent=1)
    with open(os.path.join(ROOT,"manifest.csv"),"w") as f:
        f.write("id,category,file,w,h,variant,key,fringe,interior_key,nine_slice,emissive,status\n")
        for m in MANIFEST: f.write(f"{m['id']},{m['category']},{m['file']},{m['w']},{m['h']},day,FF00FF,{m['fringe_after_despill']},{m['interior_key_px']},\"{m['nine_slice']}\",{m['emissive']},candidate\n")
    if os.path.isdir(GAME):
        for m in MANIFEST:
            dst=os.path.join(GAME,m["file"]); os.makedirs(os.path.dirname(dst),exist_ok=True)
            shutil.copy2(os.path.join(ROOT,m["file"]),dst)
        for extra in ("manifest.json","manifest.csv"): shutil.copy2(os.path.join(ROOT,extra),os.path.join(GAME,extra))
    print(f"TOTAL {len(MANIFEST)} fringe_max={max(m['fringe_after_despill'] for m in MANIFEST)} interior_key_total={sum(m['interior_key_px'] for m in MANIFEST)}")
    from collections import Counter; print(Counter(m['category'] for m in MANIFEST))

if __name__=="__main__": main()
