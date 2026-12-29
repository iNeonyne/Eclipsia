#!/usr/bin/env python3
"""Elyra cycle22 keyframe packet lane B: turnaround n/e/w approval keyframes.
Sources: cycle21-a idle f0 layers (n/e/w) + south keyframe style reference.
Fixes (measured in checks.json):
 1. Halo: cycle21 ring 123x45/1476px, top y46(n)/27(e,w) -> south-style thin
    ring rx58/ry16 (121x33), top y18 all dirs, transparent interior, south golds.
 2. North spine core: 1 touching component -> 8 separated blue orbs,
    gold side rails, upper-back->waist (y~181-305), back only.
 3. Dark separation rim: blue-grey sticker rim (122,126,153)/(86,98,120)
    -> south outline tones (98,92,104)/(72,70,84); edge lum<40 stays 0%.
 4. Head-top alignment: body top 59/41/41 -> ~52 all (south 48), feet 736 kept,
    mild vertical NN rescale anchored at feet.
 5. Shared palette <=128: south keyframe palette, unused slots replaced by
    core blues/rim + most-frequent n/e/w colours; every layer pixel mapped to
    nearest palette colour. Cell = NN downscale of layers, composite rebuilt
    from cell layers (exact recomposite both sizes).
Pixel Snapper NOT used. Candidate only; look verdict NOT RUN.
"""
from PIL import Image
import numpy as np, json, os
from collections import Counter
from scipy import ndimage

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
OUT = os.path.dirname(os.path.abspath(__file__))
C21 = os.path.join(ROOT, "studio/evidence/elyra-cycle21-a/idle")
SOUTH = os.path.join(ROOT, "studio/evidence/elyra-keyframe-south")
DIRS = ["n", "e", "w"]
HALO_CX = {"n": 270, "e": 265, "w": 247}   # measured cycle21 halo centres
TARGET_TOP = 52                            # body/hair top, south=48
FEET = 736

def load(p): return np.asarray(Image.open(p).convert("RGBA")).copy()
def save(a, p): Image.fromarray(a, "RGBA").save(p)

# ---------- load source layers ----------
src = {}
for d in DIRS:
    src[d] = {L: load(f"{C21}/{d}/layers/elyra_idle_{d}_f0_{L}_512x768.png")
              for L in ["body", "scarf", "halo", "core"]}
    src[d]["comp"] = load(f"{C21}/{d}/elyra_idle_{d}_f0_512x768.png")

def body_top(a):
    ys = np.where(a[:, :, 3] > 0)[0]; return int(ys.min())

# ---------- 4. vertical NN rescale anchored at feet ----------
def vscale(a, top_from, top_to):
    """Map rows so content top moves top_from->top_to, feet row FEET fixed."""
    out = np.zeros_like(a)
    f = (FEET - top_to) / (FEET - top_from)
    for y in range(768):
        sy = int(round(FEET - (FEET - y) / f))
        if 0 <= sy < 768:
            out[y] = a[sy]
    return out

layers = {}
for d in DIRS:
    top = body_top(src[d]["body"])
    layers[d] = {L: vscale(src[d][L], top, TARGET_TOP) for L in ["body", "scarf"]}
    layers[d]["old_core_mask"] = vscale(src[d]["core"], top, TARGET_TOP)[:, :, 3] > 0
    print(d, "body top", top, "->", body_top(layers[d]["body"]))

# ---------- 3. rim recolour to south outline tones ----------
RIM = {(122, 126, 153): (98, 92, 104), (86, 98, 120): (72, 70, 84)}
rim_px = {}
for d in DIRS:
    rim_px[d] = 0
    for L in ["body", "scarf"]:
        a = layers[d][L]
        for old, new in RIM.items():
            m = (a[:, :, 3] > 0) & (a[:, :, 0] == old[0]) & (a[:, :, 1] == old[1]) & (a[:, :, 2] == old[2])
            rim_px[d] += int(m.sum()); a[m, :3] = new

# ---------- 2. north spine core: 8 separated orbs + gold rails ----------
# spine centre-x curve measured on cycle21 north core (y -> cx)
SPINE = [(180, 275), (210, 275), (240, 270), (270, 262), (300, 262)]
def spine_cx(y):
    return float(np.interp(y, [p[0] for p in SPINE], [p[1] for p in SPINE]))

core_n = np.zeros((768, 512, 4), dtype=np.uint8)
Y, X = np.mgrid[0:768, 0:512]
orb_centres = []
for i in range(8):
    cy = 188 + i * 15.7
    cx = spine_cx(cy)
    orb_centres.append((round(cx, 1), round(cy, 1)))
    ell = ((X - cx) / 7.6) ** 2 + ((Y - cy) / 6.4) ** 2
    core_n[ell <= 1.0] = [18, 52, 110, 255]          # deep rim
    core_n[ell <= 0.62] = [38, 110, 200, 255]        # mid blue
    ell2 = ((X - (cx - 1.2)) / 4.6) ** 2 + ((Y - (cy - 1.2)) / 3.8) ** 2
    core_n[ell2 <= 1.0] = [110, 190, 245, 255]       # bright
    ell3 = ((X - (cx - 2.0)) / 2.2) ** 2 + ((Y - (cy - 2.0)) / 1.9) ** 2
    core_n[ell3 <= 1.0] = [220, 245, 255, 255]       # highlight
# gold rails following spine, gap from orbs (orb rx8, rails at +-12..13)
for y in range(180, 307):
    cx = spine_cx(y)
    for sgn in (-1, 1):
        x0 = int(round(cx + sgn * 12))
        core_n[y, x0] = [205, 158, 76, 255]
        core_n[y, x0 + (1 if sgn > 0 else -1)] = [150, 108, 48, 255]
for y in (179, 180, 306, 307):  # caps
    cx = spine_cx(min(max(y, 180), 300))
    core_n[y, int(cx) - 12:int(cx) + 14] = [205, 158, 76, 255]
# dress underpaint where old core showed but new core does not
body_n = layers["n"]["body"]
hole = layers["n"]["old_core_mask"] & (core_n[:, :, 3] == 0) & (body_n[:, :, 3] == 0)
body_n[hole] = [34, 31, 42, 255]
# remove old gold frame residue in body around spine (double-frame dashes)
bi = body_n.astype(int)
gold_res = (body_n[:, :, 3] > 0) & (X > 240) & (X < 300) & (Y > 170) & (Y < 320) \
    & (bi[:, :, 0] > 120) & (bi[:, :, 1] > 70) & (bi[:, :, 2] < 150) & (bi[:, :, 0] > bi[:, :, 2] + 45)
body_n[gold_res] = [34, 31, 42, 255]
print("north gold frame residue repainted", int(gold_res.sum()))
print("north core underpaint px", int(hole.sum()), "orb centres", orb_centres)
layers["n"]["core"] = core_n
for d in ["e", "w"]:
    layers[d]["core"] = np.zeros((768, 512, 4), dtype=np.uint8)

# ---------- 1. south-style thin halo, top y18, transparent interior ----------
for d in DIRS:
    halo = np.zeros((768, 512, 4), dtype=np.uint8)
    cx, cy = HALO_CX[d], 34
    ell = ((X - cx) / 58.0) ** 2 + ((Y - cy) / 16.0) ** 2
    ring = (ell > 0.72) & (ell < 1.08)
    halo[ring & (Y < cy)] = [246, 214, 140, 255]
    halo[ring & (Y >= cy)] = [205, 158, 76, 255]
    halo[ring & (ell > 0.98)] = [150, 108, 48, 255]
    layers[d]["halo"] = halo
    layers[d]["weapon"] = np.zeros((768, 512, 4), dtype=np.uint8)
    layers[d]["effects"] = np.zeros((768, 512, 4), dtype=np.uint8)


# ---------- 6. body-layer connectivity bridges under scarf/core ----------
# Scarf wrap severs head from torso in the body partition (detached ~10k px).
# Paint minimal dark underpaint paths through scarf/core-covered pixels only,
# so the composite is unchanged (scarf/core draw over body).
from collections import deque
bridge_px = {}
for d in DIRS:
    body = layers[d]["body"]
    covered = (layers[d]["scarf"][:, :, 3] > 0) | (layers[d]["core"][:, :, 3] > 0)
    painted = 0
    for _ in range(40):
        op = body[:, :, 3] > 0
        lab, ncomp = ndimage.label(op)  # 4-connectivity, strictest
        if ncomp < 2: break
        sizes = ndimage.sum(op, lab, range(1, ncomp + 1))
        main = int(np.argmax(sizes)) + 1
        others = [i + 1 for i, sz in enumerate(sizes) if i + 1 != main and sz >= 50]
        if not others: break
        target = others[0]
        passable = covered | op
        prev = -np.ones((768, 512), dtype=np.int32)
        dq = deque()
        ys, xs = np.where(lab == target)
        for y, x in zip(ys, xs):
            prev[y, x] = y * 512 + x; dq.append((y, x))
        found = None
        while dq and found is None:
            y, x = dq.popleft()
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < 768 and 0 <= nx < 512 and prev[ny, nx] < 0 and passable[ny, nx]:
                    prev[ny, nx] = y * 512 + x
                    if lab[ny, nx] == main:
                        found = (ny, nx); break
                    dq.append((ny, nx))
        if found is None:
            print(d, "bridge BFS failed for comp", target); break
        path = np.zeros((768, 512), bool)
        y, x = found
        while True:
            path[y, x] = True
            p = prev[y, x]; py, px = p // 512, p % 512
            if (py, px) == (y, x): break
            y, x = py, px
        path = ndimage.binary_dilation(path, iterations=2) & covered
        new = path & (body[:, :, 3] == 0)
        body[new] = [34, 31, 42, 255]
        painted += int(new.sum())
    bridge_px[d] = painted
    op = body[:, :, 3] > 0
    lab, ncomp = ndimage.label(op)
    sizes = sorted(ndimage.sum(op, lab, range(1, ncomp + 1)), reverse=True) if ncomp else [0]
    print(d, "bridge px", painted, "body detached max", int(sizes[1]) if len(sizes) > 1 else 0)

ORDER = ["body", "core", "scarf", "halo", "weapon", "effects"]

# ---------- 5. shared palette <=128: weighted median-cut over south+n/e/w ----------
south_comp = load(f"{SOUTH}/elyra_idle_s_f0_512x768.png")
need_counter = Counter()
for c in map(tuple, south_comp[south_comp[:, :, 3] > 0][:, :3]):
    need_counter[c] += 1
for d in DIRS:
    for L in ORDER:
        a = layers[d][L]
        for c in map(tuple, a[a[:, :, 3] > 0][:, :3]):
            need_counter[c] += 1
reserved = [(18, 52, 110), (38, 110, 200), (110, 190, 245), (220, 245, 255),
            (246, 214, 140), (205, 158, 76), (150, 108, 48),
            (98, 92, 104), (72, 70, 84), (34, 31, 42)]
items = [(np.array(c, dtype=float), n) for c, n in need_counter.items() if c not in reserved]
boxes = [items]
while len(boxes) < 128 - len(reserved):
    # split box with largest weighted colour range
    best, best_score = None, -1
    for i, box in enumerate(boxes):
        if len(box) < 2: continue
        cols = np.array([c for c, _ in box]); wts = np.array([n for _, n in box], dtype=float)
        score = float(((cols.max(0) - cols.min(0)) * np.sqrt(wts.sum())).max())
        if score > best_score: best, best_score = i, score
    box = boxes.pop(best)
    cols = np.array([c for c, _ in box])
    ch = int(np.argmax(cols.max(0) - cols.min(0)))
    box.sort(key=lambda t: t[0][ch])
    total = sum(n for _, n in box); acc = 0; cut = 1
    for i, (_, n) in enumerate(box):
        acc += n
        if acc >= total / 2: cut = max(1, min(i + 1, len(box) - 1)); break
    boxes.append(box[:cut]); boxes.append(box[cut:])
palette = list(reserved)
for box in boxes:
    cols = np.array([c for c, _ in box]); wts = np.array([n for _, n in box], dtype=float)
    mean = (cols * wts[:, None]).sum(0) / wts.sum()
    palette.append(tuple(int(round(v)) for v in mean))
palette = list(dict.fromkeys(palette))[:128]
print("palette", len(palette))
json.dump({"count": len(palette),
           "colours": ["#%02x%02x%02x" % c for c in palette],
           "note": "cycle22 turnaround shared palette: weighted median-cut over south keyframe + n/e/w, "
                   "exact reserved spine-core blues, halo golds, rim tones"},
          open(f"{OUT}/palette_turnaround.json", "w"), indent=1)

pal_arr = np.array(palette, dtype=float)
CORE_BLUES = {palette.index(c) for c in reserved[:4] if c in palette}
def quantize(a, allow_blue=True):
    out = a.copy()
    m = a[:, :, 3] > 0
    if not m.any(): return out, 0.0
    cols = a[m][:, :3].astype(float)
    cand = pal_arr if allow_blue else np.delete(pal_arr, sorted(CORE_BLUES), axis=0)
    # chunked nearest colour (weighted)
    w = np.array([0.30, 0.59, 0.11])
    idx = np.empty(len(cols), dtype=int)
    for s in range(0, len(cols), 20000):
        diff = (cols[s:s + 20000, None, :] - cand[None, :, :]) * w
        idx[s:s + 20000] = np.argmin((diff ** 2).sum(2), axis=1)
    mapped = cand[idx].astype(np.uint8)
    err = float(np.abs(cols - mapped.astype(float)).mean())
    out[m, :3] = mapped
    out[~m] = 0
    return out, err

# ---------- quantize, composite, save master + cell ----------
def composite(layerdict):
    comp = np.zeros((768, 512, 4), dtype=np.uint8) if layerdict["body"].shape[0] == 768 \
        else np.zeros((384, 256, 4), dtype=np.uint8)
    for k in ORDER:
        m = layerdict[k][:, :, 3] > 0
        comp[m] = layerdict[k][m]
    return comp

def cell_of(a):
    return np.asarray(Image.fromarray(a, "RGBA").resize((256, 384), Image.NEAREST)).copy()

os.makedirs(f"{OUT}/layers", exist_ok=True)
final = {}
for d in DIRS:
    q = {}
    errs = {}
    for L in ORDER:
        q[L], errs[L] = quantize(layers[d][L], allow_blue=(d == "n"))
    comp = composite(q)
    cell_layers = {L: cell_of(q[L]) for L in ORDER}
    if d == "n":
        # pick NN sampling phase for core cell giving exactly 8 blue orb components
        for oy in (0, 1):
            for ox in (0, 1):
                cand = np.zeros((384, 256, 4), dtype=np.uint8)
                sub = q["core"][oy::2, ox::2]
                cand[:sub.shape[0], :sub.shape[1]] = sub
                ci = cand.astype(int)
                bl = (ci[:, :, 3] > 0) & (ci[:, :, 2] > 100) & (ci[:, :, 2] > ci[:, :, 0] + 40) \
                    & (ci[:, :, 2] > ci[:, :, 1] + 25) & (ci[:, :, 0] <= ci[:, :, 1] + 10)
                if ndimage.label(bl)[1] == 8:
                    cell_layers["core"] = cand
                    print("north core cell phase", ox, oy)
                    break
            else:
                continue
            break
    cell_comp = composite(cell_layers)
    final[d] = dict(master=q, comp=comp, cell=cell_layers, cell_comp=cell_comp, errs=errs)
    save(comp, f"{OUT}/elyra_idle_{d}_f0_512x768.png")
    save(cell_comp, f"{OUT}/elyra_idle_{d}_f0_256x384.png")
    for L in ORDER:
        save(q[L], f"{OUT}/layers/elyra_idle_{d}_f0_{L}_512x768.png")
        save(cell_layers[L], f"{OUT}/layers/elyra_idle_{d}_f0_{L}_256x384.png")
    print(d, "quant err", {k: round(v, 2) for k, v in errs.items() if v})

# ---------- checks ----------
def metrics(comp, layerdict):
    a = comp.astype(int); op = a[:, :, 3] > 0
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    purple = op & (B > 40) & (B > G + 25) & (R > G + 12) & (B > R + 10)
    blue = op & (B > 100) & (B > R + 40) & (B > G + 25) & (R <= G + 10)
    edge = op & ~ndimage.binary_erosion(op)
    lum = a[:, :, :3].mean(2)
    ys, xs = np.where(op)
    halo = layerdict["halo"]; hys, hxs = np.where(halo[:, :, 3] > 0)
    cy, cx = (hys.min() + hys.max()) / 2, (hxs.min() + hxs.max()) / 2
    YY, XX = np.mgrid[0:comp.shape[0], 0:comp.shape[1]]
    ell = ((XX - cx) / ((hxs.max() - hxs.min()) / 2)) ** 2 + ((YY - cy) / ((hys.max() - hys.min()) / 2)) ** 2
    interior = ell < 0.55
    core = layerdict["core"].astype(int)
    cR, cG, cB = core[:, :, 0], core[:, :, 1], core[:, :, 2]
    core_blue = (core[:, :, 3] > 0) & (cB > 100) & (cB > cR + 40) & (cB > cG + 25) & (cR <= cG + 10)
    lab, ncomp = ndimage.label(core_blue)
    body = layerdict["body"].astype(int)
    bR, bG, bB = body[:, :, 0], body[:, :, 1], body[:, :, 2]
    body_purple = int(((body[:, :, 3] > 0) & (bB > 40) & (bB > bG + 25) & (bR > bG + 12) & (bB > bR + 10)).sum())
    recomp = composite(layerdict)
    return dict(
        bbox=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
        feet_bottom=int(ys.max()) + 1,
        colours=len(set(map(tuple, comp[op][:, :3]))),
        purple_pct=round(100 * purple.sum() / op.sum(), 2),
        blue_px=int(blue.sum()),
        edge_lum_lt40_pct=round(100 * (edge & (lum < 40)).sum() / edge.sum(), 2),
        edge_median_lum=int(np.median(lum[edge])),
        halo_bbox=[int(hxs.min()), int(hys.min()), int(hxs.max()) + 1, int(hys.max()) + 1],
        halo_px=int((halo[:, :, 3] > 0).sum()),
        halo_components=int(ndimage.label(halo[:, :, 3] > 0)[1]),
        halo_interior_dark_px=int((interior & op & (lum < 60)).sum()),
        core_px=int((core[:, :, 3] > 0).sum()),
        core_blue_components=int(ncomp),
        core_blue_sizes=sorted([int((lab == i).sum()) for i in range(1, ncomp + 1)], reverse=True),
        body_purple_leak_px=body_purple,
        scarf_px=int((layerdict["scarf"][:, :, 3] > 0).sum()),
        weapon_px=int((layerdict["weapon"][:, :, 3] > 0).sum()),
        effects_px=int((layerdict["effects"][:, :, 3] > 0).sum()),
        recomposite_exact=bool(np.array_equal(recomp, comp)),
    )

checks = {"palette_colours": len(palette), "rim_px_recoloured": rim_px, "bridge_px": bridge_px,
          "orb_centres_north": orb_centres, "dirs": {}}
all_colours = set()
for d in DIRS:
    m = metrics(final[d]["comp"], final[d]["master"])
    c = metrics(final[d]["cell_comp"], final[d]["cell"])
    checks["dirs"][d] = {"master": m, "cell": c,
                         "quant_mean_abs_err": {k: round(v, 2) for k, v in final[d]["errs"].items()}}
    all_colours |= set(map(tuple, final[d]["comp"][final[d]["comp"][:, :, 3] > 0][:, :3]))
checks["union_colours_all_dirs"] = len(all_colours)
json.dump(checks, open(f"{OUT}/checks.json", "w"), indent=1)
print(json.dumps(checks, indent=1))

# ---------- previews ----------
def on_bg(a, bg):
    base = Image.new("RGBA", (a.shape[1], a.shape[0]), bg + (255,))
    base.alpha_composite(Image.fromarray(a, "RGBA")); return base.convert("RGB")

def checker(w, h, s=16):
    yy, xx = np.mgrid[0:h, 0:w]
    c = ((xx // s + yy // s) % 2)[..., None]
    return Image.fromarray(np.where(c == 0, 200, 120).repeat(3, 2).astype(np.uint8), "RGB")

# turnaround sheet incl. south reference (labelled in README; south not rebuilt)
south = load(f"{SOUTH}/elyra_idle_s_f0_512x768.png")
order_sheet = [("s_ref", south), ("e", final["e"]["comp"]), ("n", final["n"]["comp"]), ("w", final["w"]["comp"])]
for name, bg in [("dark", (18, 20, 28)), ("light", (235, 235, 238))]:
    sheet = Image.new("RGB", (512 * 4, 768), bg)
    for i, (_, a) in enumerate(order_sheet):
        sheet.paste(on_bg(a, bg), (i * 512, 0))
    sheet.save(f"{OUT}/preview_turnaround_{name}.png")
sheet = checker(512 * 4, 768)
for i, (_, a) in enumerate(order_sheet):
    base = checker(512, 768).convert("RGBA")
    base.alpha_composite(Image.fromarray(a, "RGBA"))
    sheet.paste(base.convert("RGB"), (i * 512, 0))
sheet.save(f"{OUT}/preview_turnaround_checker.png")
# n/e/w only sheets
for name, bg in [("dark", (18, 20, 28)), ("light", (235, 235, 238))]:
    sheet = Image.new("RGB", (512 * 3, 768), bg)
    for i, d in enumerate(["n", "e", "w"]):
        sheet.paste(on_bg(final[d]["comp"], bg), (i * 512, 0))
    sheet.save(f"{OUT}/preview_new_{name}.png")
# spine zoom (north, checker + dark), halo zoom
for name, bg in [("dark", (18, 20, 28))]:
    on_bg(final["n"]["comp"], bg).crop((190, 140, 360, 380)).resize((680, 960), Image.NEAREST).save(f"{OUT}/preview_spine_zoom_{name}.png")
    base = checker(512, 768).convert("RGBA"); base.alpha_composite(Image.fromarray(final["n"]["comp"], "RGBA"))
    base.convert("RGB").crop((190, 140, 360, 380)).resize((680, 960), Image.NEAREST).save(f"{OUT}/preview_spine_zoom_checker.png")
    on_bg(final["n"]["comp"], bg).crop((170, 0, 370, 200)).resize((800, 800), Image.NEAREST).save(f"{OUT}/preview_halo_n_zoom_{name}.png")
# layers sheet north dark
sheet = Image.new("RGB", (512 * 4, 768), (24, 26, 34))
for i, L in enumerate(["body", "scarf", "halo", "core"]):
    sheet.paste(on_bg(final["n"]["master"][L], (24, 26, 34)), (i * 512, 0))
sheet.resize((1536, 576), Image.LANCZOS).save(f"{OUT}/preview_layers_n_dark.png")
# cell-size preview dark
sheet = Image.new("RGB", (256 * 3, 384), (18, 20, 28))
for i, d in enumerate(["n", "e", "w"]):
    sheet.paste(on_bg(final[d]["cell_comp"], (18, 20, 28)), (i * 256, 0))
sheet.save(f"{OUT}/preview_cell_dark.png")
print("done")
