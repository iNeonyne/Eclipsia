#!/usr/bin/env python3
"""Cycle20 candidate: Elyra portraits (android-flat -> human) decoupled into
transparent expression base + separate halo layer; dual crystal daggers split
into per-dagger layers with grip-pivot in-betweens, trail + glow layers.
Sources (read-only): cycle18 graded portraits, cycle15 weapon-dual layers.
Writes only this folder. No git/workflows/integration."""
import json, hashlib, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

ROOT = Path(__file__).resolve().parent
EV = ROOT.parent
P18 = EV / "elyra-merge-cycle18/candidates/portraits"
W15 = EV / "elyra-final-cycle15/weapon-dual"
EXPR = [("01","cold-android","H0 full"),("02","curious","H1 hairline"),
        ("03","gentle","H2 cracked"),("04","hurt","H2/H3 chip"),
        ("05","determined","H3 segment missing"),("06","wonder","H3 fractured"),
        ("07","grief","H3/H4 half"),("08","human-smile","H4 broken/gone")]
HALOS = ["h0_full","h1_hairline","h2_cracked","h3_fractured","h4_broken"]
PW, PH, SCALE, CROP_H = 512, 720, 0.86, 800   # dialogue portrait canvas

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if Path(p).exists(): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]

# ---------- portraits ----------
def extract_alpha(rgb):
    """Flood-remove edge-connected dark desaturated background; keep interior blacks."""
    a = rgb.astype(int); mx, mn = a.max(2), a.min(2)
    bg_like = (mx < 62) & ((mx - mn) < 20)
    lab, _ = ndimage.label(bg_like)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
    bg = np.isin(lab, list(edge))
    # enclosed background inside halo ring: large dark component wholly in top band
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        if i in edge or sl is None: continue
        comp = lab[sl]==i
        if sl[0].stop < 235 and comp.sum() > 600 and mx[sl][comp].mean() < 48:
            bg[sl] |= comp
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    # strip 1px dark fringe adjacent to transparency
    near_bg = ndimage.binary_dilation(bg) & ~bg
    fringe = near_bg & (mx < 78) & ((mx - mn) < 24)
    alpha[fringe] = 0
    return alpha

def reframe(rgba):
    """Crop bust (cuts oversized scarf mass), scale 0.90 centred -> hair margin, no edge clip."""
    crop = rgba.crop((0, 0, rgba.width, min(CROP_H, rgba.height)))
    w, h = round(crop.width*SCALE), round(crop.height*SCALE)
    crop = crop.resize((w, h), Image.LANCZOS)
    out = Image.new("RGBA", (PW, PH), (0,0,0,0))
    out.alpha_composite(crop, ((PW-w)//2, 6))
    return out

def split_halo(img):
    """Gold halo pixels in top band -> halo layer; base hole filled from hair below."""
    a = np.asarray(img).astype(int); r,g,b,al = a[...,0],a[...,1],a[...,2],a[...,3]
    gold = (al>0) & (r>115) & (g>75) & (b<125) & (r>b+45)
    gold[265:,:] = False                      # choker/neck gold stays on base
    gold = ndimage.binary_dilation(gold, iterations=1) & (al>0)
    halo = np.zeros_like(a, dtype=np.uint8); halo[gold] = a[gold]
    base = a.copy(); base[gold,3] = 0
    # fill only holes with opaque hair beneath (halo crossing hair); bg holes stay clear
    ys,xs = np.where(gold)
    filled = 0
    for y,x in zip(ys,xs):
        if y+9 < PH and base[y+9,x,3]>0 and base[y+9,x].max()>120:
            base[y,x] = base[y+9,x]; filled += 1
    return (Image.fromarray(base.astype(np.uint8)),
            Image.fromarray(halo), int(gold.sum()), filled)

def purple_share(img):
    a = np.asarray(img).astype(int); r,g,b,al = a[...,0],a[...,1],a[...,2],a[...,3]
    op = al>0
    pur = op & (b>r-12) & (r>g+15) & (b>55)
    return round(float(pur.sum()/max(op.sum(),1)),4), int(op.sum())

portraits, metrics = {}, {"portraits":{}, "weapon":{}}
for d in ["portraits/base","portraits/halo-layer","portraits/composite",
          "portraits/runtime256","portraits/halo-canonical","weapon/dagger-a",
          "weapon/dagger-b","weapon/trail","weapon/glow","weapon/combined",
          "weapon/ready-pulse"]:
    (ROOT/d).mkdir(parents=True, exist_ok=True)

for num,name,stage in EXPR:
    src = Image.open(P18/f"portraits/elyra_portrait_{num}_{name}.png").convert("RGB")
    rgba = Image.fromarray(np.dstack([np.asarray(src), extract_alpha(np.asarray(src))]).astype(np.uint8))
    framed = reframe(rgba)
    base, halo, halo_px, filled = split_halo(framed)
    stem = f"elyra_expr{num}_{name}"
    base.save(ROOT/f"portraits/base/{stem}_base_512x720.png")
    halo.save(ROOT/f"portraits/halo-layer/{stem}_halo_512x720.png")
    comp = base.copy(); comp.alpha_composite(halo)
    comp.save(ROOT/f"portraits/composite/{stem}_512x720.png")
    comp.resize((256,360), Image.LANCZOS).save(ROOT/f"portraits/runtime256/{stem}_256x360.png")
    # reconstruction diff vs framed (hole-fill pixels only expected)
    diff = int((np.abs(np.asarray(comp).astype(int)-np.asarray(framed).astype(int)).max(2)>8).sum())
    ps, op = purple_share(comp)
    portraits[num] = (base, halo, comp)
    metrics["portraits"][stem] = dict(stage=stage, halo_px=halo_px, hole_filled_px=filled,
        recomposite_diff_px=diff, opaque_px=op, purple_share_opaque=ps,
        alpha_bbox=comp.getchannel("A").getbbox())

# canonical H0-H4 halo layers from neutral strip, reframed to same canvas
canon = {}
for hname in HALOS:
    src = Image.open(P18/f"halo/elyra_halo_{hname}.png").convert("RGB")
    rgba = Image.fromarray(np.dstack([np.asarray(src), extract_alpha(np.asarray(src))]).astype(np.uint8))
    # neutral-strip head is smaller: scale up so halo width matches expression halo (~400px)
    _, halo, _, _ = split_halo(reframe(rgba.resize((512,922), Image.LANCZOS)))
    halo.save(ROOT/f"portraits/halo-canonical/elyra_halo_{hname}_512x720.png")
    canon[hname] = halo

def place_halo(base, halo_src):
    """Scale/align a canonical halo onto an expression base by halo bbox."""
    bb = halo_src.getchannel("A").getbbox()
    if not bb: return base.copy()
    crop = halo_src.crop(bb)
    tw = 385; th = round(crop.height*tw/crop.width)
    crop = crop.resize((tw,th), Image.LANCZOS)
    out = base.copy(); out.alpha_composite(crop, ((PW-tw)//2, 14))
    return out

# halo-swap proof: same face, different humanity stage (decoupling test)
swaps = [("01","h4_broken","cold face + H4"),("08","h0_full","human smile + H0"),
         ("03","h0_full","gentle + H0"),("03","h4_broken","gentle + H4"),
         ("06","h1_hairline","wonder + H1")]
swap_imgs = []
for num,hname,label in swaps:
    im = place_halo(portraits[num][0], canon[hname]); swap_imgs.append((im,label))

# expression-arc GIF: holds + crossfade preview frames (preview only, not production frames)
gif_frames = []
for num,name,stage in EXPR:
    comp = portraits[num][2]
    bg = Image.new("RGBA",(PW,PH),(18,17,24,255)); bg.alpha_composite(comp)
    gif_frames += [bg.convert("RGB")]*7
    nxt = EXPR[(int(num))%8][0]
    if num != "08":
        nb = Image.new("RGBA",(PW,PH),(18,17,24,255)); nb.alpha_composite(portraits[nxt][2])
        for t in (0.33,0.66):
            gif_frames.append(Image.blend(bg,nb,t).convert("RGB"))
gif_frames[0].save(ROOT/"portraits/expression_arc_android-to-human.gif",
                   save_all=True, append_images=gif_frames[1:], duration=110, loop=0)

# ---------- weapon ----------
wman = json.loads((W15/"manifest.json").read_text())
seq = {s["frame"]: s for s in wman["sequence"]}
KEYS = [f"f{i:02d}_{n}" for i,n in enumerate(
    ["ready","hit1_anticipate","hit1_slash","hit1_follow","hit2_anticipate",
     "hit2_backhand","hit2_follow","hit3_cross_windup","hit3_cross",
     "hit4_finisher","recover"])]
DUR = {"f01_hit1_anticipate":90,"f02_hit1_slash":60,"f03_hit1_follow":80,
       "f04_hit2_anticipate":90,"f05_hit2_backhand":60,"f06_hit2_follow":80,
       "f07_hit3_cross_windup":110,"f08_hit3_cross":60,"f09_hit4_finisher":90,
       "f10_recover":200}   # sums 920ms = existing 4-hit chain; ready = hold

def load_weapon(key):
    return Image.open(W15/f"attack/weapon-layer/elyra_dual_{key}_weapon_512x768.png").convert("RGBA")

def split_daggers(img, grips):
    a = np.asarray(img); mask = a[...,3]>0
    lab,n = ndimage.label(mask, structure=np.ones((3,3)))
    out = [np.zeros_like(a), np.zeros_like(a)]
    if n >= 2:
        comps = sorted(range(1,n+1), key=lambda i:-(lab==i).sum())[:2]
        cents = [ndimage.center_of_mass(mask, lab, c) for c in comps]  # (y,x)
        for gi,(gx,gy,_) in enumerate(grips):
            d = [math.hypot(c[1]-gx, c[0]-gy) for c in cents]
            pick = comps[int(np.argmin(d))]; cents[int(np.argmin(d))] = (1e9,1e9)
            out[gi][lab==pick] = a[lab==pick]
    else:  # merged blades (f07): Voronoi partition by grip distance, union stays exact
        ys,xs = np.where(mask)
        d0 = (xs-grips[0][0])**2+(ys-grips[0][1])**2
        d1 = (xs-grips[1][0])**2+(ys-grips[1][1])**2
        out[0][ys[d0<=d1],xs[d0<=d1]] = a[ys[d0<=d1],xs[d0<=d1]]
        out[1][ys[d0>d1],xs[d0>d1]] = a[ys[d0>d1],xs[d0>d1]]
    return [Image.fromarray(o) for o in out], n

def glow_layer(img, strength=1.0):
    a = np.asarray(img).astype(float)
    bright = (a[...,:3].min(2)>185) & (a[...,3]>0)
    m = Image.fromarray((bright*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    g = np.zeros((768,512,4),np.uint8); g[...,:3]=255
    g[...,3] = (np.asarray(m).astype(float)*0.55*strength).clip(0,255).astype(np.uint8)
    return Image.fromarray(g)

def rotate_about(img, grip, deg):
    if abs(deg) < 0.01: return img.copy()
    return img.rotate(deg, resample=Image.BICUBIC, center=(grip[0],grip[1]))

def shift(img, dx, dy):
    out = Image.new("RGBA", img.size, (0,0,0,0)); out.alpha_composite(img,(round(dx),round(dy)))
    return out

timeline = []   # (label, dagger_a, dagger_b, trail|None, glow_strength, duration_ms, kind)
for i,key in enumerate(KEYS):
    grips = seq[key]["grips_master_xy"]
    (da, db), ncomp = split_daggers(load_weapon(key), grips)
    trail_p = W15/f"attack/trail-layer/elyra_dual_{key}_trail_512x768.png"
    trail = Image.open(trail_p).convert("RGBA") if trail_p.exists() else None
    timeline.append(dict(label=key, a=da, b=db, trail=trail, grips=grips,
                         glow={1:0.7,2:1.0}.get(seq[key]["glow"],0.7),
                         dur=DUR.get(key,0), kind="key", components=ncomp))
    # grip-pivot in-betweens only within same body pose (no cross-cut sliding)
    if i+1 < len(KEYS):
        nk = KEYS[i+1]
        if seq[key]["pose"] == seq[nk]["pose"] and key != "f00_ready":
            ngrips = seq[nk]["grips_master_xy"]
            nda, ndb = split_daggers(load_weapon(nk), ngrips)[0]
            ntrail_p = W15/f"attack/trail-layer/elyra_dual_{nk}_trail_512x768.png"
            ntrail = Image.open(ntrail_p).convert("RGBA") if ntrail_p.exists() else None
            for j,t in enumerate((1/3,2/3),1):
                parts = []
                for cur,nxt,g,ng in [(da,nda,grips[0],ngrips[0]),(db,ndb,grips[1],ngrips[1])]:
                    dang = (ng[2]-g[2]+180)%360-180
                    # rotate current dagger about its grip toward next angle; PIL CCW = -deg
                    rot = rotate_about(cur, g, -dang*t)
                    parts.append(shift(rot,(ng[0]-g[0])*t,(ng[1]-g[1])*t))
                tr = None
                src_tr, alpha = (ntrail, t) if ntrail else (trail, 1-t)
                if src_tr:
                    tr = src_tr.copy(); tr.putalpha(tr.getchannel("A").point(lambda v:int(v*alpha)))
                timeline.append(dict(label=f"{key}_ib{j}", a=parts[0], b=parts[1], trail=tr,
                    grips=[[g[0]+(ng[0]-g[0])*t, g[1]+(ng[1]-g[1])*t,
                            g[2]+((ng[2]-g[2]+180)%360-180)*t] for g,ng in zip(grips,ngrips)],
                    glow=0.7+0.3*t if seq[nk]["glow"]==2 else 0.7,
                    dur=0, kind="inbetween", components=2))

for fr in timeline:
    lab = fr["label"]
    fr["a"].save(ROOT/f"weapon/dagger-a/elyra_dual_{lab}_dagger-a_512x768.png")
    fr["b"].save(ROOT/f"weapon/dagger-b/elyra_dual_{lab}_dagger-b_512x768.png")
    comb = Image.new("RGBA",(512,768),(0,0,0,0)); comb.alpha_composite(fr["a"]); comb.alpha_composite(fr["b"])
    comb.save(ROOT/f"weapon/combined/elyra_dual_{lab}_weapon_512x768.png")
    glow_layer(comb, fr["glow"]).save(ROOT/f"weapon/glow/elyra_dual_{lab}_glow_512x768.png")
    if fr["trail"]: fr["trail"].save(ROOT/f"weapon/trail/elyra_dual_{lab}_trail_512x768.png")
    a = np.asarray(comb).astype(int); op = a[...,3]>0
    metrics["weapon"][lab] = dict(kind=fr["kind"], components=fr["components"],
        opaque_px=int(op.sum()),
        purple_px=int((op&(a[...,2]>a[...,0])&(a[...,0]>a[...,1]+15)).sum()),
        gold_px=int((op&(a[...,0]>140)&(a[...,1]>90)&(a[...,2]<110)&(a[...,0]>a[...,2]+60)).sum()),
        bright_crack_px=int((op&(a[...,:3].min(2)>185)).sum()),
        grips=[[round(float(x),1) for x in g] for g in fr["grips"]],
        duration_ms=fr["dur"])

# idle = empty weapon layer (D24: 0 crystals)
Image.new("RGBA",(512,768),(0,0,0,0)).save(ROOT/"weapon/elyra_idle_weapon-layer_EMPTY_512x768.png")

# ready combat sway + crack-glow pulse loop (weapon layers only; hands pivot)
ready = timeline[0]; pulse_frames = []
for i,(ang,gs) in enumerate([(0,0.45),(-2,0.75),(0,1.0),(2,0.75)]*2):
    pa = rotate_about(ready["a"], ready["grips"][0], ang)
    pb = rotate_about(ready["b"], ready["grips"][1], -ang)
    pa.save(ROOT/f"weapon/ready-pulse/elyra_ready_pulse{i}_dagger-a_512x768.png")
    pb.save(ROOT/f"weapon/ready-pulse/elyra_ready_pulse{i}_dagger-b_512x768.png")
    comb = Image.new("RGBA",(512,768),(0,0,0,0)); comb.alpha_composite(pa); comb.alpha_composite(pb)
    glow_layer(comb, gs).save(ROOT/f"weapon/ready-pulse/elyra_ready_pulse{i}_glow_512x768.png")
    pulse_frames.append((comb, gs))

# ---------- previews ----------
def on_dark(img, size=None):
    bg = Image.new("RGBA", img.size, (18,17,24,255)); bg.alpha_composite(img)
    return bg.resize(size, Image.LANCZOS).convert("RGB") if size else bg.convert("RGB")

def checker(img, size):
    small = img.resize(size, Image.LANCZOS)
    bg = Image.new("RGBA", size, (70,70,78,255)); d = ImageDraw.Draw(bg); s=16
    for y in range(0,size[1],s):
        for x in range(0,size[0],s):
            if (x//s+y//s)%2: d.rectangle([x,y,x+s,y+s], fill=(105,105,112,255))
    bg.alpha_composite(small); return bg.convert("RGB")

# portrait contact sheet
W,H = 1600, 1900
sheet = Image.new("RGB",(W,H),(14,13,20)); d = ImageDraw.Draw(sheet)
d.text((24,18),"ELYRA PORTRAITS cycle20 CANDIDATE — android-flat -> human, transparent base + separate halo layer",(240,225,190),font=font(24))
d.text((24,56),"512x720 dialogue canvas, scarf mass cropped, hair margin restored. Look verdict NOT RUN.",(175,170,195),font=font(20))
for i,(num,name,stage) in enumerate(EXPR):
    x,y = 24+(i%4)*392, 100+(i//4)*610
    sheet.paste(on_dark(portraits[num][2],(368,518)),(x,y))
    d.text((x,y+524),f"{num} {name.upper()}",(245,240,230),font=font(21))
    d.text((x,y+550),stage,(230,190,110),font=font(18))
y = 100+2*610
d.text((24,y+6),"HALO SWAP PROOF (same face, stage swapped — halo is a layer, not baked):",(240,225,190),font=font(21))
for i,(im,label) in enumerate(swap_imgs):
    x = 24+i*312
    sheet.paste(checker(im,(288,405)) if i==4 else on_dark(im,(288,405)),(x,y+40))
    d.text((x,y+451),label,(200,195,215),font=font(17))
sheet = sheet.crop((0,0,W,y+485)); sheet.save(ROOT/"contact_sheet_portraits_cycle20.png")

# weapon contact sheet: timeline over body silhouette + exploded layers
sil = {}
for key in KEYS:
    comp = Image.open(W15/f"attack/master512/elyra_dual_{key}_512x768.png").convert("RGBA")
    s = Image.new("RGBA",(512,768),(0,0,0,0))
    s.putalpha(comp.getchannel("A").point(lambda v: 120 if v else 0))
    sil[key] = Image.composite(Image.new("RGBA",(512,768),(125,120,150,255)), s, s.getchannel("A"))
def frame_preview(fr):
    key = fr["label"][:3]
    base_key = next(k for k in KEYS if k.startswith(key))
    out = Image.new("RGBA",(512,768),(18,17,24,255)); out.alpha_composite(sil[base_key])
    if fr["trail"]: out.alpha_composite(fr["trail"])
    comb = Image.new("RGBA",(512,768),(0,0,0,0)); comb.alpha_composite(fr["a"]); comb.alpha_composite(fr["b"])
    out.alpha_composite(glow_layer(comb, fr["glow"])); out.alpha_composite(comb)
    return out.convert("RGB")

cols, cw, chh = 6, 260, 430
rows = math.ceil(len(timeline)/cols)
sheet = Image.new("RGB",(cols*cw+24, rows*chh+580),(14,13,20)); d = ImageDraw.Draw(sheet)
d.text((24,18),"ELYRA DUAL CRYSTAL DAGGERS cycle20 CANDIDATE — per-dagger layers + grip-pivot in-betweens",(240,225,190),font=font(26))
d.text((24,54),f"{len(timeline)} timeline frames (11 keys + {len(timeline)-11} in-betweens, same-pose only). Grey = body silhouette backdrop. Idle layer empty.",(175,170,195),font=font(19))
for i,fr in enumerate(timeline):
    x,y = 24+(i%cols)*cw, 96+(i//cols)*chh
    sheet.paste(frame_preview(fr).resize((240,360),Image.LANCZOS),(x,y))
    d.text((x,y+366),fr["label"],(245,240,230) if fr["kind"]=="key" else (150,200,230),font=font(16))
    d.text((x,y+388),fr["kind"]+ (f" {fr['dur']}ms" if fr["dur"] else ""),(190,185,205),font=font(15))
y = 96+rows*chh
d.text((24,y+8),"EXPLODED f08_hit3_cross: trail | dagger-a | dagger-b | glow | combined",(240,225,190),font=font(21))
fr = next(f for f in timeline if f["label"]=="f08_hit3_cross")
comb = Image.new("RGBA",(512,768),(0,0,0,0)); comb.alpha_composite(fr["a"]); comb.alpha_composite(fr["b"])
for i,layer in enumerate([fr["trail"],fr["a"],fr["b"],glow_layer(comb,1.0),comb]):
    sheet.paste(on_dark(layer,(240,360)) if layer else Image.new("RGB",(240,360),(30,30,36)),(24+i*cw,y+44))
sheet.save(ROOT/"contact_sheet_weapon_cycle20.png")

# attack GIF (silhouette + layers, timing from DUR, in-betweens subdivide)
gif, durs = [], []
for fr in timeline:
    if fr["label"]=="f00_ready": continue
    gif.append(frame_preview(fr).resize((384,576),Image.LANCZOS))
    durs.append(fr["dur"] if fr["kind"]=="key" else 40)
gif[0].save(ROOT/"weapon/attack_layer_loop.gif", save_all=True, append_images=gif[1:],
            duration=durs, loop=0)
# ready pulse GIF
pg = []
for comb,gs in pulse_frames:
    out = Image.new("RGBA",(512,768),(18,17,24,255)); out.alpha_composite(sil["f00_ready"])
    out.alpha_composite(glow_layer(comb,gs)); out.alpha_composite(comb)
    pg.append(out.convert("RGB").resize((384,576),Image.LANCZOS))
pg[0].save(ROOT/"weapon/ready_pulse_loop.gif", save_all=True, append_images=pg[1:],
           duration=160, loop=0)

metrics["summary"] = dict(
    portrait_canvas=[PW,PH], expressions=len(EXPR),
    max_recomposite_diff_px=max(v["recomposite_diff_px"] for v in metrics["portraits"].values()),
    purple_share_range=[min(v["purple_share_opaque"] for v in metrics["portraits"].values()),
                        max(v["purple_share_opaque"] for v in metrics["portraits"].values())],
    weapon_timeline_frames=len(timeline),
    weapon_keys=sum(1 for f in timeline if f["kind"]=="key"),
    weapon_inbetweens=sum(1 for f in timeline if f["kind"]=="inbetween"),
    attack_chain_ms=sum(DUR.values()),
    weapon_purple_px_total=sum(v["purple_px"] for v in metrics["weapon"].values()),
    weapon_gold_px_total=sum(v["gold_px"] for v in metrics["weapon"].values()),
    idle_weapon_opaque_px=0)
(ROOT/"manifest.json").write_text(json.dumps(metrics,indent=1))
print(json.dumps(metrics["summary"],indent=1))
for k,v in metrics["portraits"].items(): print(k,v)
