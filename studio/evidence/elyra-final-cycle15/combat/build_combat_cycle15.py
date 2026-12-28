#!/usr/bin/env python3
"""Elyra cycle15 lane4: attack pose sheets (Dual/Sword/Scythe) + hurt/death.
CANDIDATE only, not integrated, no git. Crystals DITCHED: no floating
crystals/shards in any frame (verified by component analysis + visual).
Weapon SOURCE IS OPEN (user decision pending): held weapons below are
pose-readability placeholders only - they do NOT imply crystal assembly,
conventional gear, summoning, or any other source. Do not lock.
Combat design NOT changed: frame counts/timings reference existing spec
(Dual 4 hits/0.92s, Sword 3/1.16s, Scythe 3/1.45s); hurt/death holds are
animation-candidate suggestions only.
Sources: locked refs ~/workspace/elyra-res/front-fixed-512x768-128c.png +
side-fixed2-512x768-128c.png (identity/costume), generated pose sheets in raw/.
"""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

OUT = Path(__file__).resolve().parent
RAW = OUT / "raw"
MASTER, RUNTIME, FEET = (768, 768), (384, 384), 736  # wide swings exceed 512 cell; anchor cx=384

SHEETS = {
 "dual": ("dual_raw.webp", ["ready","hit1_slash","hit2_backhand","hit3-4_cross_finisher","recover"],
          {"chain_hits":4,"chain_seconds":0.92,"note":"cross frame covers hits 3-4 as one pose candidate; a distinct hit-3 pose is still needed if 4 unique poses are required"}),
 "sword": ("sword_raw.webp", ["ready","hit1_sweep","hit2_overhead_cleave","hit3_rising_cut","recover"],
           {"chain_hits":3,"chain_seconds":1.16}),
 "scythe": ("scythe_raw.webp", ["ready","hit1_reap_sweep","hit2_overhead_reap","hit3_spin_sweep","recover"],
            {"chain_hits":3,"chain_seconds":1.45}),
 "hurt_death": ("hurt_death_raw.webp", ["hurt_flinch","hurt_stagger","death_kneel","death_collapse","death_down"],
                {"note":"no weapons; halo dims/tilts on death_down; holds are candidate only"}),
}

def key_black(img):
    """Flood-fill black background from borders -> transparent; keep black costume."""
    a = np.array(img.convert("RGB")).astype(int)
    dark = a.max(axis=2) < 28
    lab, n = ndimage.label(dark)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
    bg = np.isin(lab, list(border))
    rgba = np.dstack([a.astype(np.uint8), np.where(bg, 0, 255).astype(np.uint8)])
    return Image.fromarray(rgba, "RGBA"), bg

def slice_poses(img):
    """Assign connected components to the 5 body components (weapons overlap
    in x, so column cuts fail). Halo/specks go to nearest body centroid."""
    a = np.array(img); mask = a[:,:,3] > 0
    lab, n = ndimage.label(mask, structure=np.ones((3,3)))
    sizes = np.bincount(lab.ravel(), minlength=n+1)
    cx = ndimage.center_of_mass(mask, lab, range(1,n+1))
    cx = np.array([c[1] for c in cx])  # per label-1
    bodies = [i+1 for i in np.argsort(-sizes[1:])[:5] if sizes[i+1] > 8000]
    assert len(bodies)==5, f"expected 5 bodies, sizes={sorted(sizes[1:],reverse=True)[:8]}"
    cents = np.array([cx[b-1] for b in bodies])
    order = np.argsort(cents); bodies=[bodies[i] for i in order]; cents=cents[order]
    assign = np.argmin(np.abs(cx[:,None]-cents[None,:]), axis=1)  # per label-1
    poses=[]
    for bi in range(5):
        keep_labels = [i+1 for i in range(n) if assign[i]==bi and sizes[i+1]>=25]
        keep = np.isin(lab, keep_labels)
        out = a.copy(); out[~keep,3]=0
        poses.append(Image.fromarray(out,"RGBA"))
    return poses, [round(float(c)) for c in cents]

def normalize(pose, scale):
    bbox = pose.getbbox(); p = pose.crop(bbox)
    nw, nh = max(1,round(p.width*scale)), max(1,round(p.height*scale))
    p = p.resize((nw,nh), Image.LANCZOS)
    arr = np.array(p); arr[:,:,3] = np.where(arr[:,:,3] > 110, 255, 0)
    p = Image.fromarray(arr, "RGBA")
    cell = Image.new("RGBA", MASTER, (0,0,0,0))
    cell.alpha_composite(p, ((MASTER[0]-nw)//2, FEET-nh))
    return cell

def components(cell):
    a = np.array(cell)[:,:,3] > 0
    lab, n = ndimage.label(a, structure=np.ones((3,3)))
    sizes = sorted((int(x) for x in np.bincount(lab.ravel())[1:]), reverse=True)
    return {"components": n, "sizes_px": sizes[:6],
            "detached_ge200px_excl_largest": [x for x in sizes[1:] if x >= 200]}

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if Path(p).exists(): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

manifest = {"status":"CANDIDATE pose sheets - not integrated, look verdict pending",
  "crystals":"DITCHED - no floating crystals/shards in any frame",
  "weapon_source":"OPEN - user decision pending. Held weapons are pose-readability placeholders only; no implication of crystal assembly, conventional gear, summoning, or other source. DO NOT LOCK.",
  "combat_redesign":"none - timings/counts reference existing spec only",
  "refs":["~/workspace/elyra-res/front-fixed-512x768-128c.png","~/workspace/elyra-res/side-fixed2-512x768-128c.png"],
  "cell":{"master":MASTER,"runtime":RUNTIME,"feet_baseline_master":FEET,"anchor_cx_master":384,"note":"768 wide because wide swings exceed the 512 cell; common scale per sheet from ready pose; integrator to decide atlas packing"},
  "forms":{}}
all_frames = {}
for form,(raw,labels,meta) in SHEETS.items():
    src = Image.open(RAW/raw)
    keyed,_ = key_black(src)
    poses,cuts = slice_poses(keyed)
    ready_h = poses[0].getbbox()[3]-poses[0].getbbox()[1]
    scale = 680/ready_h
    # cap only if a frame would overflow the 768 canvas (death_down)
    frames = []
    for i,(pose,label) in enumerate(zip(poses,labels)):
        pw = pose.getbbox()[2]-pose.getbbox()[0]
        cell = normalize(pose, min(scale, 740/pw))
        name = f"elyra_{form}_{i}_{label}_768x768.png"
        cell.save(OUT/name)
        cell.resize(RUNTIME, Image.LANCZOS).save(OUT/name.replace("768x768","384x384"))
        frames.append({"index":i,"label":label,"file":name,
                       "sha256":hashlib.sha256((OUT/name).read_bytes()).hexdigest(),
                       **components(cell)})
        all_frames.setdefault(form,[]).append((label,cell))
    manifest["forms"][form] = {**meta,"raw_source":f"raw/{raw}","slice_cuts_x":cuts,"frames":frames}
    # labelled sheet (dark)
    sheet = Image.new("RGB",(1280, 350),(10,10,14))
    d = ImageDraw.Draw(sheet)
    d.text((12,8), f"ELYRA {form.upper()} - CANDIDATE  |  no floating crystals  |  weapon source OPEN (placeholder only)",
           fill=(240,201,106), font=font(17))
    for i,(label,cell) in enumerate(all_frames[form]):
        thumb = cell.resize((256,256), Image.LANCZOS)
        sheet.paste(thumb,(i*256,40),thumb)
        d.text((i*256+10,306), f"{i} {label}", fill=(230,230,235), font=font(16))
    sheet.save(OUT/f"pose_sheet_{form}.png")

# contact sheet all forms
contact = Image.new("RGB",(1280,350*4),(10,10,14))
for r,form in enumerate(SHEETS):
    contact.paste(Image.open(OUT/f"pose_sheet_{form}.png"),(0,r*350))
contact.save(OUT/"contact_sheet_all_forms.png")
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2))
for form,f in manifest["forms"].items():
    print(form, [(fr["label"],fr["components"],fr["detached_ge200px_excl_largest"]) for fr in f["frames"]])
print("done", OUT)
