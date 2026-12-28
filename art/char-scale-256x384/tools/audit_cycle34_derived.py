#!/usr/bin/env python3
"""Audit cycle3 derived (idle8 all cast, boss phase2/3) + cycle4 derived
(talk8/walk8, whatever has settled) against 256x384 / pivot(128,368) standard.
Read-only on lanes; writes only audit_cycle34.json + preview in this folder.
Hash-guards cycle3 inputs (complete set); cycle4 is reported as-settled-count
because the lane may still be writing it."""
import hashlib, json, os, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser("~/workspace/your_files/char-scale-256x384")
LANE = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1/frames")
DIRS = ["s","se","e","ne","n","nw","w","sw"]
CHARS = ["nia","maren","alba","remnant_soldier","husk_runner","grave_mite",
         "banner_warden","pool_acolyte","standard_remnant",
         "battlefield_brute","corrupted_remnant_boss"]

def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
def bbox(p, thr):
    im = Image.open(p).convert("RGBA")
    b = im.getchannel("A").point(lambda v: 255 if v>thr else 0).getbbox()
    return (list(b) if b else None), (im.size[1],im.size[0])

def stats(paths):
    """per-set extremes: alpha>16 (visible) and alpha>180 (solid body)"""
    out={"frames":len(paths),"sizes":set(),"top16":999,"bot16":0,"w16":0,
         "margin16":999,"top180":999,"bot180":0,"w180":0,"cx_off180":0}
    for p in paths:
        b,sh = bbox(p,16); out["sizes"].add(f"{sh[1]}x{sh[0]}")
        if b: out.update(top16=min(out["top16"],b[1]),bot16=max(out["bot16"],b[3]),
                         w16=max(out["w16"],b[2]-b[0]),
                         margin16=min(out["margin16"],b[0],256-b[2]))
        b,_ = bbox(p,180)
        if b: out.update(top180=min(out["top180"],b[1]),bot180=max(out["bot180"],b[3]),
                         w180=max(out["w180"],b[2]-b[0]),
                         cx_off180=max(out["cx_off180"],abs((b[0]+b[2])/2-128)))
    out["sizes"]=sorted(out["sizes"]); out["body180"]=368-out["top180"]
    out["body16"]=368-out["top16"]; out["cx_off180"]=round(out["cx_off180"],1)
    return out

# hash guard snapshot (cycle3 complete sets only)
c3 = sorted(glob.glob(f"{LANE}/*/idle8/*.png")+
            glob.glob(f"{LANE}/corrupted_remnant_boss/phase[23]/*.png")+
            glob.glob(f"{LANE}/*/talk8/*.png")+glob.glob(f"{LANE}/*/walk8/*.png"))
before = {p:sha(p) for p in c3}

res={"standard":"256x384 pivot(128,368) pixel_size=0.0046875","idle8":{},"boss_phases":{},
     "cycle4_as_found":{},"s_identity":{}}
for c in CHARS:
    res["idle8"][c]={}
    for d in DIRS:
        ps=[f"{LANE}/{c}/idle8/{c}_idle_{d}_{i}.png" for i in range(4)]
        res["idle8"][c][d]=stats([p for p in ps if os.path.exists(p)])
    tops=[res["idle8"][c][d]["top180"] for d in DIRS]
    res["idle8"][c]["_dir_top180_spread"]=max(tops)-min(tops)
    # S must equal cycle2 front idle pixel-for-pixel
    same=[]
    for i in range(4):
        a=np.asarray(Image.open(f"{LANE}/{c}/idle8/{c}_idle_s_{i}.png").convert("RGBA"))
        b=np.asarray(Image.open(f"{LANE}/{c}/{c}_idle_{i}.png").convert("RGBA"))
        same.append(bool((a==b).all()))  # pixel-identical; PNG bytes differ
    res["s_identity"][c]=same

boss="corrupted_remnant_boss"
for ph in ("phase2","phase3"):
    res["boss_phases"][ph]={}
    for anim,n in (("idle",4),("walk",6),("attack",7),("hurt",2),("death",5)):
        ps=sorted(glob.glob(f"{LANE}/{boss}/{ph}/{boss}_{anim}_*.png"))
        res["boss_phases"][ph][anim]=stats(ps)
    res["boss_phases"][ph]["_all"]=stats(sorted(glob.glob(f"{LANE}/{boss}/{ph}/*.png")))
res["boss_phases"]["phase1_front"]=stats(
    [f"{LANE}/{boss}/{boss}_{a}_{i}.png" for a,n in
     (("idle",4),("walk",6),("attack",7),("hurt",2),("death",5)) for i in range(n)])

for sub,anim in (("talk8","talk"),("walk8","walk")):
    for c in CHARS:
        ps=sorted(glob.glob(f"{LANE}/{c}/{sub}/*.png"))
        if ps: res["cycle4_as_found"][f"{c}/{sub}"]=stats(ps)

after={p:sha(p) for p in c3}
res["derived_inputs"]={"files":len(c3),"unchanged_during_audit":before==after}
json.dump(res,open(f"{ROOT}/audit_cycle34.json","w"),indent=1)

# preview: boss+brute idle8 row, boss p1/p2/p3 idle+attack, Elyra ref height line
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",18)
small=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",14)
rows=[("Boss idle8 (cycle3)",[f"{LANE}/{boss}/idle8/{boss}_idle_{d}_0.png" for d in DIRS],DIRS),
      ("Brute idle8 (cycle3)",[f"{LANE}/battlefield_brute/idle8/battlefield_brute_idle_{d}_0.png" for d in DIRS],DIRS),
      ("Boss idle p1/p2/p3 + attack p1/p2/p3",
       [f"{LANE}/{boss}/{boss}_idle_0.png",f"{LANE}/{boss}/phase2/{boss}_idle_p2_0.png",
        f"{LANE}/{boss}/phase3/{boss}_idle_p3_0.png",f"{LANE}/{boss}/{boss}_attack_3.png",
        f"{LANE}/{boss}/phase2/{boss}_attack_p2_3.png",f"{LANE}/{boss}/phase3/{boss}_attack_p3_3.png"],
       ["idle p1","idle p2","idle p3","atk p1","atk p2","atk p3"])]
W,H=8*160+16,64+len(rows)*288
prev=Image.new("RGBA",(W,H),(18,16,28,255)); dr=ImageDraw.Draw(prev)
dr.text((14,12),"Cycle3 derived scale audit — 256x384 cell, red=baseline y368, gold=Elyra top y18 (350px)",
        font=font,fill=(245,232,200,255))
y=52
for label,ps,labs in rows:
    dr.text((14,y),label,font=small,fill=(245,232,200,255)); y+=22
    for j,(p,lab) in enumerate(zip(ps,labs)):
        x=8+j*160; im=Image.open(p).convert("RGBA").resize((152,228),Image.LANCZOS)
        dr.rectangle([x,y,x+152,y+228],outline=(70,64,105,255)); prev.alpha_composite(im,(x,y))
        dr.line([x,y+368*228//384,x+152,y+368*228//384],fill=(255,60,60,255))
        dr.line([x,y+18*228//384,x+152,y+18*228//384],fill=(255,200,60,255))
        dr.text((x+4,y+4),lab,font=small,fill=(200,195,230,255))
    y+=240
prev.convert("RGB").save(f"{ROOT}/preview_cycle34_derived.png")
print(json.dumps({"derived_inputs":res["derived_inputs"],
 "s_identity_all":all(all(v) for v in res["s_identity"].values()),
 "cycle4_sets":list(res["cycle4_as_found"])},indent=1))
for c in CHARS:
    d=res["idle8"][c]
    print(c,"body180 S/E/N",d["s"]["body180"],d["e"]["body180"],d["n"]["body180"],
          "spread",d["_dir_top180_spread"],"maxw16",max(d[x]["w16"] for x in DIRS),
          "minmargin16",min(d[x]["margin16"] for x in DIRS),
          "bot16",max(d[x]["bot16"] for x in DIRS),"cxoff",max(d[x]["cx_off180"] for x in DIRS))
for ph in ("phase1_front","phase2","phase3"):
    s=res["boss_phases"][ph] if ph=="phase1_front" else res["boss_phases"][ph]["_all"]
    print("boss",ph,s)
