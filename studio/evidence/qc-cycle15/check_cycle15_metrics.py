#!/usr/bin/env python3
"""Independent QC cycle15: recompute Elyra weapon/idle/walk/validator
metrics claims from PNGs/manifests. QC-only; writes nothing.
Exit 1 if any encoded maker claim mismatches."""
import hashlib, json, math, pathlib, re
from collections import Counter
import numpy as np
from PIL import Image
from scipy import ndimage

REPO = pathlib.Path.home() / "workspace/Eclipsia"
BASE = REPO / "studio/evidence/elyra-final-cycle15"
REFS = pathlib.Path.home() / "workspace/elyra-res"
fails, nchecks = [], 0

def check(name, ok, detail=""):
    global nchecks; nchecks += 1
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok: fails.append(name)

def arr(p): return np.array(Image.open(p).convert("RGBA"))
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def comps(mask, conn=4):
    st = None if conn == 4 else np.ones((3, 3))
    lab, n = ndimage.label(mask, structure=st)
    if not n: return lab, []
    return lab, sorted((int(x) for x in np.bincount(lab.ravel())[1:]), reverse=True)
def colours_rgb(a, mask):
    if not mask.any(): return set()
    v = np.unique(a[mask][:, :3].astype(np.int32) @ [65536, 256, 1])
    return {(int(c >> 16 & 255), int(c >> 8 & 255), int(c & 255)) for c in v}

# ---------------- weapon-dual ----------------
print("== weapon-dual ==")
wd = BASE / "weapon-dual"
man = json.loads((wd / "manifest.json").read_text())
disk = {str(p.relative_to(wd)) for p in wd.rglob("*.png")}
check("weapon manifest file set == disk PNGs (83)",
      disk == {e["file"] for e in man["files"]} and len(disk) == 83,
      f"disk={len(disk)} manifest={len(man['files'])}")
bad = []
for e in man["files"]:
    p = wd / e["file"]; a = arr(p); op = a[:, :, 3] > 16
    ys, xs = np.where(op)
    got = dict(size=list(Image.open(p).size), sha256=sha(p),
               opaque_px=int(op.sum()),
               colours_rgba=len(np.unique(a[op].reshape(-1, 4), axis=0)),
               bbox=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
               padding_lr_tb=[int(xs.min()), int(a.shape[1] - 1 - xs.max()),
                              int(ys.min()), int(a.shape[0] - 1 - ys.max())])
    for k, v in got.items():
        if e[k] != v: bad.append((e["file"], k, e[k], v))
check("weapon manifest metrics exact (size/sha/opaque>16/colours_rgba/bbox-excl/padding)",
      not bad, f"mismatches={bad[:5]}")
cats = Counter()
for f in disk:
    cats[f.split("/")[0] if "/" in f else "root"] += 1
print(" weapon categories", dict(sorted(cats.items())))
check("weapon counts attack11+11 preview11 weapon22 trail6 dagger10+10 pair1 contact1",
      len(list((wd/'attack/master512').glob('*.png'))) == 11 and
      len(list((wd/'attack/cell256').glob('*.png'))) == 11 and
      len(list((wd/'attack/preview-with-trail').glob('*.png'))) == 11 and
      len(list((wd/'attack/weapon-layer').glob('*.png'))) == 22 and
      len(list((wd/'attack/trail-layer').glob('*.png'))) == 6 and
      len(list((wd/'master512').glob('dagger_*_512x512.png'))) == 10 and
      len(list((wd/'cell256').glob('*.png'))) == 10)
variants = sorted({re.sub(r'dagger_(left|right)_', '', p.name).replace('_512x512.png', '')
                   for p in (wd/'master512').glob('dagger_*_512x512.png')})
print(" dagger variants", variants)
check("dagger variants g0/g1-std/g1-c0/g1-c2/g2 (README c0/c1/c2: standard=c1 unnamed)",
      variants == ['g0_dim-crack', 'g1_crack-c0', 'g1_crack-c2', 'g1_standard', 'g2_flare'])
labels = [s["frame"] for s in man["sequence"]]
heights, bottoms, single = [], [], []
for label in labels:
    a = arr(wd/f"attack/master512/elyra_dual_{label}_512x768.png")
    w = arr(wd/f"attack/weapon-layer/elyra_dual_{label}_weapon_512x768.png")
    op, wop = a[:, :, 3] > 16, w[:, :, 3] > 16
    rgb = w[:, :, :3].astype(int)
    _, sizes = comps(wop, 4)
    got = {"components_px": sizes,
           "purple_px": int((wop & (rgb[:,:,2] > 90) & (rgb[:,:,2] > rgb[:,:,1]+30) & (rgb[:,:,0] > rgb[:,:,1]+20)).sum()),
           "gold_metal_px": int((wop & (rgb[:,:,0] > 150) & (rgb[:,:,1] > 100) & (rgb[:,:,2] < 90)).sum()),
           "bright_white_crack_glow_px": int((wop & (rgb.min(axis=2) > 235)).sum())}
    check(f"weapon layer {label} checks exact", got == man["weapon_layer_checks"][label], str(got))
    check(f"weapon {label} semi=0 + layer pixel-exact subset of composite",
          int(((a[:,:,3]>0)&(a[:,:,3]<255)).sum()) == 0 and
          int(((w[:,:,3]>0)&(w[:,:,3]<255)).sum()) == 0 and
          int((wop & ~op).sum()) == 0 and
          int((wop & op & (np.abs(a[:,:,:3].astype(int)-w[:,:,:3].astype(int)).max(axis=2) > 0)).sum()) == 0)
    ys, _ = np.where(op); heights.append(int(ys.max()-ys.min()+1)); bottoms.append(int(ys.max()))
    if len(sizes) == 1: single.append(label)
    prev = arr(wd/f"attack/preview-with-trail/elyra_dual_{label}_512x768.png")
    trail_p = wd/f"attack/trail-layer/elyra_dual_{label}_trail_512x768.png"
    if trail_p.exists():
        t = arr(trail_p)
        check(f"weapon {label} preview adds only trail-layer area",
              int((np.any(prev != a, axis=2) & ~(t[:, :, 3] > 0)).sum()) == 0,
              f"diff={int(np.any(prev != a, axis=2).sum())}")
    else:
        check(f"weapon {label} no-trail preview == composite", np.array_equal(prev, a))
print(" attack bbox heights", heights, "bottoms", bottoms, "single-component", single)
check("README merged-component attribution (claims cross-finisher blades touch)",
      single == ["f09_hit4_finisher"], f"actual single={single}")
check("README figure approx625px tall in attack frames (tol +-25)",
      all(abs(h-625) <= 25 for h in heights), f"heights={heights}")
check("feet baseline y=736 approx (bbox bottom 733-738)", all(733 <= b <= 738 for b in bottoms), str(bottoms))

# ---------------- idle8 ----------------
print("== idle8 ==")
idle = BASE / "idle8"
iman = json.loads((idle / "manifest.json").read_text())
pngs = list(idle.rglob("*.png"))
check("idle counts 219 PNG = 36 master + 144 layers + 36 cell + 3 contact",
      len(pngs) == 219 and
      len([p for p in pngs if 'master512' in str(p) and '/layers/' not in str(p)]) == 36 and
      len([p for p in pngs if '/layers/' in str(p)]) == 144 and
      len([p for p in pngs if 'cell256' in str(p)]) == 36)
check("idle grounded s/n/w only, owed se/e/ne/nw/sw absent",
      sorted(p.name for p in (idle/'master512/A').iterdir()) == ['n', 's', 'w'] and
      iman["grounded_dirs"] == ['s', 'n', 'w'] and iman["owed_dirs"] == ['se', 'e', 'ne', 'nw', 'sw'])
src_pal = {}
for d, src in iman["sources"].items():
    im = np.array(Image.open(REFS/src).convert("RGB"))
    src_pal[d] = {tuple(c) for c in np.unique(im.reshape(-1, 3), axis=0)}
bad, cell_cols, halo_vals, core_by_dir = [], [], set(), {}
detached_info = []
for e in iman["entries"]:
    pose, d, fr = e["pose"], e["dir"], e["frame"]
    for kind, p in (("master", idle/f"master512/{pose}/{d}/elyra_idle{pose}_{d}_f{fr}_512x768.png"),
                    ("cell", idle/f"cell256/{pose}/{d}/elyra_idle{pose}_{d}_f{fr}_256x384.png")):
        a = arr(p); m = a[:, :, 3] > 0; ys, xs = np.where(m)
        got = dict(opaque_px=int(m.sum()), colours=len(colours_rgb(a, m)),
                   semi_transparent=int(((a[:,:,3]>0)&(a[:,:,3]<255)).sum()),
                   bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())])
        if got != e[kind]: bad.append((pose, d, fr, kind, e[kind], got))
        if kind == "cell": cell_cols.append(got["colours"])
        if kind == "master":
            check(f"idle {pose}{d}f{fr} master colours subset source128",
                  colours_rgb(a, m) <= src_pal[d]) if False else None
            if not colours_rgb(a, m) <= src_pal[d]: bad.append((pose, d, fr, "palette-subset"))
            master_pal = colours_rgb(a, m)
        else:
            if not colours_rgb(a, m) <= master_pal: bad.append((pose, d, fr, "cell-not-subset-master"))
    layers = {}
    for k in ["body", "scarf", "core", "halo"]:
        la = arr(idle/f"master512/{pose}/{d}/layers/elyra_idle{pose}_{d}_f{fr}_{k}_512x768.png")
        layers[k] = la
        if int((la[:, :, 3] > 0).sum()) != e["layers"][k]:
            bad.append((pose, d, fr, k, e["layers"][k], int((la[:,:,3]>0).sum())))
    halo_vals.add(e["layers"]["halo"]); core_by_dir.setdefault(d, set()).add(e["layers"]["core"])
    comp = arr(idle/f"master512/{pose}/{d}/elyra_idle{pose}_{d}_f{fr}_512x768.png")
    rec = np.zeros_like(comp)
    for k in ["body", "scarf", "core", "halo"]:
        m = layers[k][:, :, 3] > 0; rec[m] = layers[k][m]
    if not np.array_equal(rec, comp): bad.append((pose, d, fr, "recon"))
    lab, sizes = comps(comp[:, :, 3] > 128, 4)
    if len(sizes) > 1:
        # identify largest detached component's layer overlap
        counts = np.bincount(lab.ravel()); counts[0] = 0
        order = np.argsort(-counts)
        det = lab == order[1]
        ov = {k: int((det & (layers[k][:, :, 3] > 0)).sum()) for k in layers}
        detached_info.append((pose, d, fr, sizes[1], ov))
check("idle 36 entries metrics/layers/recon/palette-subset exact", not bad, f"mismatches={bad[:5]}")
print(f" idle cell colours {min(cell_cols)}-{max(cell_cols)} halo {sorted(halo_vals)} core {core_by_dir}")
big=[x for x in detached_info if x[3]>=200]
print(" idle detached>=200 frames:", [(x[0],x[1],x[2],x[3]) for x in big])
print(" idle detached 1-199 max:", max([x[3] for x in detached_info if x[3]<200], default=0))
check("idle elyra-final detached gate: no detached component >=200px (halo in composite, not exempt)",
      not big, f"{len(big)}/36 frames >=200, max={max([x[3] for x in big], default=0)}")
check("README idle cell colours 103-113", (min(cell_cols), max(cell_cols)) == (103, 113),
      f"actual {min(cell_cols)}-{max(cell_cols)}")
check("idle halo 761-1321 + core only n (1342-1343, s/w 0)",
      halo_vals == {761, 1222, 1321} and core_by_dir == {'s': {0}, 'n': {1342, 1343}, 'w': {0}})
# reimplement maker extraction removed-count (border flood + largest + gold-top)
for d, src in iman["sources"].items():
    im = np.array(Image.open(REFS/src).convert("RGB")).astype(int)
    near = im.sum(2) < 42; lab, _ = ndimage.label(near)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border))
    lab2, n = ndimage.label(fg); sizes = ndimage.sum(fg, lab2, range(1, n+1))
    keep = {int(np.argmax(sizes)) + 1}
    r, g, b = im[:,:,0], im[:,:,1], im[:,:,2]
    gold_top = (r > 110) & (g > 70) & (b < 110) & (np.arange(768)[:, None] < 110)
    for c in np.unique(lab2[gold_top]):
        if c and sizes[c-1] > 200: keep.add(int(c))
    mask = np.isin(lab2, list(keep))
    bright = mask & (im.sum(2) > 500); lab3, n3 = ndimage.label(bright)
    for c in range(1, n3+1):
        ys, xs = np.where(lab3 == c)
        if len(ys) > 30 and (xs.min() > 345 or xs.max() < 150):
            mask[max(0, ys.min()-4):ys.max()+5, max(0, xs.min()-4):xs.max()+5] = False
    removed = int(fg.sum() - mask.sum())
    check(f"idle {d} shard removed ~5.2-5.6k", 5200 <= removed <= 5700, f"removed={removed}")

# ---------------- walk ----------------
print("== walk ==")
walk = BASE / "walk"
wman = json.loads((walk / "metrics.json").read_text())
check("walk counts 163 PNG = 64 frames + 96 layers + 2 contact + 1 plan; 4 GIF",
      len(list(walk.rglob('*.png'))) == 163 and
      len(list((walk/'frames').rglob('*.png'))) == 64 and
      len(list((walk/'layers').rglob('*.png'))) == 96 and
      len(list(walk.glob('preview_walk_*.gif'))) == 4)
check("walk built S/N/W/E, diagonals plan-only absent",
      wman["directions_built"] == ['S', 'N', 'W', 'E'] and
      wman["directions_plan_only_NOT_RUN"] == ['SE', 'SW', 'NE', 'NW'] and
      sorted(p.name for p in (walk/'frames').iterdir()) == ['E', 'N', 'S', 'W'])
for d in "SNW":
    v = wman["views"][d]; ref = pathlib.Path(v["ref"])
    a = np.array(Image.open(ref).convert("RGB")); mask = a.max(axis=2) > 0
    lab, sizes = comps(mask, 8)
    ys, xs = np.where(lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1))
    extra = ""
    if d == "W":
        Y, X = np.mgrid[0:768, 0:512]
        white = (a.min(axis=2) > 150) & (X > 415) & (Y > 370)
        body = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
        extra = f" side_shard_tip_erased={int((white & body).sum())}"
    check(f"walk {d} ref sha/bbox-incl/removed/components exact",
          sha(ref) == v["ref_sha256"] and
          [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] == v["ref_bbox"] and
          int(mask.sum() - sizes[0]) == v["detached_crystal_speck_px_removed"] and
          len(sizes) == v["components_in_ref"],
          f"removed={int(mask.sum()-sizes[0])} ncomp={len(sizes)}{extra}")
bad = []
for d in "SNWE":
    for st in wman["views"][d]["frame_stats"]:
        fr = st["frame"]
        a = arr(walk/f"frames/{d}/elyra_walk_{d}_f{fr}_512x768.png")
        m = a[:, :, 3] > 0; ys, xs = np.where(m); _, sizes = comps(m, 8)
        got = dict(frame=fr, bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                   opaque_px=int(m.sum()), components=len(sizes),
                   largest_detached_px=sizes[1] if len(sizes) > 1 else 0,
                   colours=len(colours_rgb(a, m)))
        if got != st: bad.append((d, st, got))
        # reconstruction skirt->body->scarf + runtime
        rec = arr(walk/f"layers/{d}/elyra_walk_{d}_f{fr}_skirt_512x768.png").copy()
        for k in ["body", "scarf"]:
            la = arr(walk/f"layers/{d}/elyra_walk_{d}_f{fr}_{k}_512x768.png")
            mm = la[:, :, 3] > 0; rec[mm] = la[mm]
        if not np.array_equal(rec, a): bad.append((d, fr, "recon"))
        rt = arr(walk/f"frames/{d}/elyra_walk_{d}_f{fr}_256x384.png")
        rm = rt[:, :, 3] > 0
        if int(((rt[:,:,3]>0)&(rt[:,:,3]<255)).sum()) or not colours_rgb(rt, rm) <= colours_rgb(a, m):
            bad.append((d, fr, "runtime semi/palette"))
        if d == "E":
            for kind, p, q in (("frame", walk/f"frames/E/elyra_walk_E_f{fr}_512x768.png", walk/f"frames/W/elyra_walk_W_f{fr}_512x768.png"),
                               ("runtime", walk/f"frames/E/elyra_walk_E_f{fr}_256x384.png", walk/f"frames/W/elyra_walk_W_f{fr}_256x384.png")):
                if not np.array_equal(arr(p), arr(q)[:, ::-1]): bad.append((fr, kind, "E!=mirror W"))
            for k in ["body", "skirt", "scarf"]:
                if not np.array_equal(arr(walk/f"layers/E/elyra_walk_E_f{fr}_{k}_512x768.png"),
                                      arr(walk/f"layers/W/elyra_walk_W_f{fr}_{k}_512x768.png")[:, ::-1]):
                    bad.append((fr, k, "E layer != mirror W"))
check("walk 32 frame_stats exact + recon + runtime binary/subset + E mirror exact",
      not bad, f"mismatches={bad[:5]}")
for d in "SNWE":
    im = Image.open(walk/f"preview_walk_{d}.gif")
    durs = []
    for i in range(im.n_frames):
        im.seek(i); durs.append(im.info.get("duration"))
    check(f"walk GIF {d} 8f 256x384 120ms", im.n_frames == 8 and im.size == (256, 384) and durs == [120]*8,
          f"n={im.n_frames} size={im.size} durations={durs}")
# identify large detached components in N
for fr in range(8):
    a = arr(walk/f"frames/N/elyra_walk_N_f{fr}_512x768.png")
    lab, sizes = comps(a[:, :, 3] > 0, 8)
    if len(sizes) > 1 and sizes[1] >= 200:
        counts = np.bincount(lab.ravel()); order = np.argsort(-counts[1:]) + 1
        det = lab == order[1]; ys, xs = np.where(det)
        ov = {k: int((det & (arr(walk/f"layers/N/elyra_walk_N_f{fr}_{k}_512x768.png")[:, :, 3] > 0)).sum())
              for k in ["body", "skirt", "scarf"]}
        print(f" walk N f{fr} largest_detached={sizes[1]} bbox_incl={[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]} layer_overlap={ov}")

# ---------------- validator palette ----------------
print("== validator palette ==")
val = BASE / "validator"
vman = json.loads((val / "metrics.json").read_text())
pal_json = json.loads((val / "elyra-shared-128.json").read_text())["colours"]
pal = {tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) for h in pal_json}
hexes = [l.strip() for l in (val/"elyra-shared-128.hex").read_text().splitlines() if l.strip()]
gpl = set()
for line in (val/"elyra-shared-128.gpl").read_text().splitlines():
    m = re.match(r"\s*(\d+)\s+(\d+)\s+(\d+)\b", line)
    if m: gpl.add(tuple(int(x) for x in m.groups()))
sw = {px[:3] for px in Image.open(val/"elyra-shared-128-swatch.png").convert("RGBA").getdata() if px[3] > 128}
check("palette 128 identical json/hex/gpl/swatch, black reserved",
      len(pal) == 128 and (0, 0, 0) in pal and set(hexes) == set(pal_json) and gpl == pal and sw == pal)
def identity(counter):
    def cnt(pred): return sum(n for (r, g, b), n in counter.items() if pred(r, g, b))
    return {"purple": cnt(lambda r,g,b: r>50 and b>r+10 and b>g+30 and r>g),
            "blue": cnt(lambda r,g,b: b>100 and b>r+40 and b>g+25 and r<=g+10),
            "navy": cnt(lambda r,g,b: b>=50 and b>r+25 and b>g+15 and r<100 and g<120 and r<=g+10),
            "white": cnt(lambda r,g,b: r>200 and g>200 and b>200),
            "red": cnt(lambda r,g,b: r>120 and r>g+50 and r>b+50)}
check("palette identity colours exact", identity(Counter(pal)) == vman["palette"]["identity_colours"],
      str(identity(Counter(pal))))
counters, sets = {}, {}
for view, e in vman["sources"].items():
    p = REFS / e["file"]; im = Image.open(p).convert("RGB")
    counter = Counter(im.getdata()); counters[view] = counter; sets[view] = set(counter)
    def cbbox(pred):
        pts = [(i % 512, i // 512) for i, px in enumerate(im.getdata()) if pred(*px)]
        return [min(x for x,y in pts), min(y for x,y in pts), max(x for x,y in pts)+1, max(y for x,y in pts)+1] if pts else None
    check(f"validator source {view} sha/size/colours/identity/bboxes exact",
          sha(p) == e["sha256"] and list(im.size) == e["size"] and len(counter) == e["colours"] and
          identity(counter) == e["identity_px"] and
          cbbox(lambda r,g,b: b>100 and b>r+40 and b>g+25 and r<=g+10) == e["blue_bbox"] and
          cbbox(lambda r,g,b: r>50 and b>r+10 and b>g+30 and r>g) == e["purple_bbox"])
    rem = np.array(Image.open(val/f"{view}-shared128.png").convert("RGB"))
    nearest = {c: min(pal, key=lambda q: sum((c[i]-q[i])**2 for i in range(3))) for c in set.union(*sets.values())}
    expect = np.array([nearest[px] for px in im.getdata()], dtype=np.uint8).reshape(768, 512, 3)
    dists = [(math.sqrt(sum((c[i]-nearest[c][i])**2 for i in range(3))), n)
             for c, n in counter.items() if c != (0, 0, 0)]
    total = sum(n for _, n in dists)
    got_remap = {"colours_used": len({tuple(c) for c in np.unique(rem.reshape(-1,3), axis=0)}),
                 "mean_rgb_distance_nonblack": round(sum(d*n for d,n in dists)/total, 3),
                 "max_rgb_distance_nonblack": round(max(d for d,_ in dists), 2),
                 "identity_px": identity(Counter(map(tuple, rem.reshape(-1,3))))}
    check(f"validator remap {view} pixels=nearest-palette + metrics exact",
          np.array_equal(rem, expect) and got_remap == e["remap"], str(got_remap))
    print(f" {view}: source off-palette colours={len(sets[view]-pal)} remap off={len({tuple(c) for c in np.unique(rem.reshape(-1,3),axis=0)}-pal)}")
pool = Counter()
for c in counters.values(): pool.update({k: n for k, n in c.items() if k != (0,0,0)})
check("validator union370/intersection4/pooled335002px/369colours exact",
      len(set.union(*sets.values())) == vman["union_colours"] == 370 and
      len(set.intersection(*sets.values())) == vman["intersection_colours"] == 4 and
      sum(pool.values()) == vman["pooled_nonblack_px"] == 335002 and
      len(pool) == vman["pooled_nonblack_colours"] == 369)

print(f"\nQC-METRICS checks={nchecks} failures={len(fails)} {fails}")
print("VERDICT", "PASS" if not fails else "FAIL")
raise SystemExit(1 if fails else 0)
