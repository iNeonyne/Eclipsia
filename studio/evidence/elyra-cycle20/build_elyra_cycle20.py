#!/usr/bin/env python3
"""Elyra cycle20 CANDIDATE builder. Sources: cycle18 merged candidate
(idle B + walk, 8-dir). Fixes measurable artist FAILs: registration
(feet 736 master/368 cell, height<=724), anim scarf shortening,
deep-violet purple lift into a normal 128 palette, blue spine back
only, detached specks, semi-alpha, single-dir attack -> 8-dir dual
crystal daggers (separate weapon layer), missing hurt -> 8-dir with
left chassis reveal. Layers body/scarf/halo/core/weapon per frame,
body underpainted. Candidate only; look NOT RUN; hand-authored final
still owed (derived dirs / procedural attack+hurt poses)."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree
TREE=None

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-merge-cycle18")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}
FEET = 736
YY, XX = np.mgrid[0:768, 0:512]

# ---- normal palette: cycle18 128 with purple entries lifted out of deep violet
pal_in = json.load(open(os.path.join(SRC, "palette_cycle18.json")))
cols = [tuple(c) for c in pal_in["colours_rgb"]]
def is_purple(r, g, b): return r > 50 and b > r + 10 and b > g + 30 and r > g
def is_blue(r, g, b): return b > 100 and b > r + 40 and b > g + 25 and r <= g + 10
palette, seen = [], set()
for r, g, b in cols:
    c = (min(255, int(r * 1.03 + 2)), int(g * 0.90), min(255, int(b * 1.07 + 5))) if is_purple(r, g, b) else (r, g, b)
    if c in seen: c = (r, g, b)
    seen.add(c); palette.append(c)
assert len(palette) == 128 and len(set(palette)) == 128
json.dump({"count": 128, "colours": ["#%02x%02x%02x" % c for c in palette],
           "colours_rgb": [list(c) for c in palette],
           "note": "cycle20 normal palette: cycle18 128, purple lifted from deep violet"},
          open(os.path.join(ROOT, "palette_cycle20.json"), "w"), indent=1)
PAL = np.array(palette, dtype=np.int32)

def snap(a):
    global TREE
    if TREE is None: TREE = cKDTree(PAL.astype(float))
    out = a.copy(); op = a[..., 3] > 128
    if not op.any(): return out
    packed = (a[..., 0].astype(np.int32) << 16) | (a[..., 1].astype(np.int32) << 8) | a[..., 2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], 1)
    _, idx = TREE.query(rgb.astype(float))
    out[op, :3] = PAL[idx[inv]].astype(np.uint8)
    out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255
    return a

def shift(a, dx, dy):
    out = np.zeros_like(a); h, w = a.shape[:2]
    xs, xd = slice(max(0, -dx), w - max(0, dx)), slice(max(0, dx), w - max(0, -dx))
    ys, yd = slice(max(0, -dy), h - max(0, dy)), slice(max(0, dy), h - max(0, -dy))
    out[yd, xd] = a[ys, xs]; return out

def bbox(a):
    ys, xs = np.where(a[..., 3] > 0)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1

def clean_register(a, dx_hint=None):
    # drop detached specks (floating-crystal class), keep body+halo-sized comps
    lab, n = ndimage.label(a[..., 3] > 0)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 200])
        a = a.copy(); a[~keep] = 0
    x0, y0, x1, y1 = bbox(a)
    if y1 - y0 > 724:  # walk over-height WARN -> scale about feet centre
        s = 724 / (y1 - y0)
        im = Image.fromarray(a).resize((round(512 * s), round(768 * s)), Image.LANCZOS)
        a = np.zeros((768, 512, 4), np.uint8); arr = np.array(im)
        a[768 - arr.shape[0]:, (512 - arr.shape[1]) // 2:(512 - arr.shape[1]) // 2 + arr.shape[1]] = arr
        a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255
        x0, y0, x1, y1 = bbox(a)
    band = a[max(y0, y1 - 64):y1, :, 3] > 0
    cx = np.where(band)[1].mean() if band.any() else (x0 + x1) / 2
    dx = dx_hint if dx_hint is not None else int(round(256 - cx))
    return shift(a, int(np.clip(dx, -24, 24)), FEET - y1)

def purple_mask(a):
    r, g, b = (a[..., i].astype(int) for i in range(3))
    return (a[..., 3] > 0) & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)

def shorten_scarf(a, d):
    """Truncate scarf components (start y<300) below cut, tapered;
    side dirs also cut the long streaming tail. Interior holes inpainted
    from nearest kept colour in-row; silhouette-edge pixels removed."""
    a = a.copy(); cut = 470 if d in BACK else 430
    lab, n = ndimage.label(purple_mask(a))
    remove = np.zeros(a.shape[:2], bool)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) < 300 or ys.min() >= 300: continue
        m = lab == i
        yy, xx = YY, XX
        over = m & (yy > cut)
        # taper last 40px above cut
        for y in range(cut - 40, cut):
            row = np.where(m[y])[0]
            if len(row) < 4: continue
            c, half = row.mean(), max(2, (row.max() - row.min()) / 2 * (cut - y) / 40)
            over[y] |= m[y] & (np.abs(xx[y] - c) > half)
        if d in ("e", "w"):  # streaming tail behind body
            cx = 256; lim = cx - 105 if d == "e" else cx + 105
            over |= m & ((xx < lim) if d == "e" else (xx > lim)) & (yy > 240)
        remove |= over
    if not remove.any(): return a, 0
    kept = (a[..., 3] > 0) & ~remove
    has = kept.any(1)
    first = np.where(has, kept.argmax(1), 9999)[:, None]
    last = np.where(has, 511 - kept[:, ::-1].argmax(1), -1)[:, None]
    interior = remove & (XX > first) & (XX < last)
    if interior.any():
        _, idx = ndimage.distance_transform_edt(~kept, return_indices=True)
        a[interior] = a[tuple(idx[:, interior])]
    a[remove & ~interior] = 0
    return a, int(remove.sum())

def grade(a, d):
    a = a.copy().astype(int)
    pur = purple_mask(a.astype(np.uint8))
    a[pur, 0] = np.minimum(255, a[pur, 0] * 1.03 + 2)
    a[pur, 1] = a[pur, 1] * 0.90
    a[pur, 2] = np.minimum(255, a[pur, 2] * 1.07 + 5)
    if d not in BACK:  # blue spine back only: no chest/side core
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        blue = (a[..., 3] > 0) & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)
        a[blue, 0] = np.minimum(255, a[blue, 2] * 0.75)  # -> violet family
        a[blue, 1] = a[blue, 1] * 0.55
    return clean_detached(snap(np.clip(a, 0, 255).astype(np.uint8)))

def clean_detached(a):
    """Keep body + halo (ymin<110); drop severed scarf/skirt chunks
    (floating-fabric / detached-crystal class, D24 idle gate)."""
    lab, n = ndimage.label(a[..., 3] > 0)
    if n <= 1: return a
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = {int(np.argmax(sizes)) + 1}
    for i in range(1, n + 1):
        ys = np.where(lab == i)[0]
        if len(ys) and ys.min() < 110: keep.add(i)
    out = a.copy(); out[~np.isin(lab, list(keep))] = 0
    return out

def shear(a, top_dx):
    """Lean: horizontal shift grows from feet (planted) to head."""
    out = np.zeros_like(a)
    for y in range(768):
        dx = int(round(top_dx * max(0.0, (FEET - y)) / FEET))
        if dx: out[y] = np.roll(a[y], dx, axis=0)
        else: out[y] = a[y]
        if dx > 0: out[y, :dx] = 0
        if dx < 0: out[y, dx:] = 0
    return out

def dagger(draw, grip, angle_deg, length=150):
    """Faceted white crystal dagger, gold guard, black/gold grip.
    angle: blade direction, 0=down, + = toward viewer-left rotation ccw."""
    th = math.radians(angle_deg)
    dirv = np.array([math.sin(th), math.cos(th)])       # blade dir
    perp = np.array([dirv[1], -dirv[0]])
    g = np.array(grip, float)
    tip = g + dirv * length
    bl, br = g + perp * 13, g - perp * 13
    ml, mr = g + dirv * length * 0.55 + perp * 9, g + dirv * length * 0.55 - perp * 9
    P = lambda v: tuple(v)
    draw.polygon([P(bl), P(ml), P(tip), P(mr), P(br)], fill=(238, 240, 244, 255))
    draw.polygon([P(bl), P(ml), P(tip), P(g + dirv * length * 0.4)], fill=(205, 212, 222, 255))
    draw.polygon([P(g + dirv * 6), P(tip), P(g + dirv * length * 0.4)], fill=(252, 252, 255, 255))
    # glowing white cracks
    for t0, off in ((0.15, 5), (0.4, -4), (0.65, 3)):
        p0 = g + dirv * length * t0 + perp * off
        p1 = g + dirv * length * (t0 + 0.18) - perp * off
        draw.line([P(p0), P(p1)], fill=(255, 255, 255, 255), width=3)
        draw.line([P(p1), P(p1 + perp * 9 + dirv * 12)], fill=(255, 255, 255, 255), width=2)
    # gold guard + grip
    draw.polygon([P(g + perp * 20 - dirv * 4), P(g - perp * 20 - dirv * 4),
                  P(g - perp * 16 + dirv * 8), P(g + perp * 16 + dirv * 8)], fill=(196, 154, 74, 255))
    draw.polygon([P(g - perp * 7 - dirv * 4), P(g + perp * 7 - dirv * 4),
                  P(g + perp * 6 - dirv * 34), P(g - perp * 6 - dirv * 34)], fill=(24, 22, 28, 255))
    draw.ellipse([P(g - dirv * 42 - 7), P(g - dirv * 42 + 7)], fill=(196, 154, 74, 255))

def weapon_layer(d, f):
    """Dual daggers, 6-frame attack. Hands at body sides (registered)."""
    im = Image.new("RGBA", (512, 768), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    side = d in ("e", "w"); sgn = -1 if d in ("w", "sw", "nw") else 1
    L, R = (185, 470), (327, 470)          # gloved hands, registered
    if side: L, R = (238, 470), (274, 482)
    poses = [  # (L grip, L ang, R grip, R ang); 0=blade down
        (L, -30 * sgn, R, 30 * sgn),
        ((172, 405), -140 * sgn, (340, 405), 140 * sgn),
        (L, -25, (332, 425), -95 * sgn),
        ((180, 425), 95 * sgn, R, 25),
        ((202, 458), 62, (310, 458), -62),
        (L, -18 * sgn, R, 18 * sgn),
    ]
    lg, la, rg, ra = poses[f]
    # slash arcs on strike frames, touching blade path
    if f in (2, 3):
        cx = 256 + (70 if f == 2 else -70) * sgn
        dr.arc([cx - 150, 250, cx + 150, 520], start=300 if f == 2 else 120,
               end=60 if f == 2 else 240, fill=(240, 244, 250, 255), width=10)
        dr.arc([cx - 128, 272, cx + 128, 498], start=310 if f == 2 else 130,
               end=50 if f == 2 else 230, fill=(210, 218, 230, 255), width=5)
    dagger(dr, lg, la, 168); dagger(dr, rg, ra, 168)
    a = np.array(im); a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255
    return snap(a)

def hurt_overlay(a, d, f):
    """Left chassis damage reveal (D16): silver cracked panel clipped
    to body, small blue seam (kept under front blue-core limit)."""
    a = a.copy(); op = a[..., 3] > 0
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    x0 = 256 - (30 if d in ("e", "w") else 58); y0, y1 = 255, 350
    panel = [(x0, y0 + 18), (x0 + 34, y0), (x0 + 42, y0 + 45), (x0 + 26, y1), (x0 + 4, y1 - 22)]
    dr.polygon(panel, fill=(168, 174, 184, 255))
    dr.polygon([(x0 + 6, y0 + 30), (x0 + 30, y0 + 14), (x0 + 34, y0 + 48), (x0 + 16, y1 - 30)],
               fill=(205, 211, 220, 255))
    for pts in ([(x0 + 8, y0 + 22), (x0 + 24, y0 + 52), (x0 + 14, y0 + 78)],
                [(x0 + 24, y0 + 52), (x0 + 38, y0 + 66)]):
        dr.line(pts, fill=(30, 30, 38, 255), width=3)
    for i in range(3):  # blue seam dots along crack
        x, y = x0 + 12 + i * 4, y0 + 30 + i * 13
        dr.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(70, 160, 255, 255))
    out = np.array(im); out[~op] = 0
    return clean_detached(snap(out))

def split_layers(comp, d, weapon):
    r, g, b = (comp[..., i].astype(int) for i in range(3))
    op = comp[..., 3] > 0
    yy = np.mgrid[0:768, 0:512][0]
    halo_m = op & (yy < 100) & (r > 140) & (g > 90) & (r > b + 55)
    halo_m = ndimage.binary_dilation(halo_m, iterations=2) & op
    core_m = op & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10) if d in BACK else np.zeros_like(op)
    core_m = ndimage.binary_dilation(core_m, iterations=1) & op if core_m.any() else core_m
    lab, n = ndimage.label(purple_mask(comp))
    scarf_m = np.zeros_like(op)
    for i in range(1, n + 1):
        ys, _ = np.where(lab == i)
        if len(ys) >= 200 and ys.min() < 300: scarf_m |= lab == i
    scarf_m &= ~halo_m
    weapon_m = weapon[..., 3] > 0
    overlay = halo_m | core_m | scarf_m
    body = comp.copy()
    holes = overlay & op
    if holes.any():  # underpaint: nearest non-overlay colour
        _, idx = ndimage.distance_transform_edt(holes, return_indices=True)
        body[holes] = comp[tuple(idx[:, holes])]
    def layer(mask, src=comp):
        out = np.zeros_like(comp); out[mask] = src[mask]; return out
    return {"body": body, "scarf": layer(scarf_m), "halo": layer(halo_m),
            "core": layer(core_m), "weapon": weapon}

def cell(a):
    f = a.astype(np.float32).reshape(384, 2, 256, 2, 4)
    al = f[..., 3]
    wsum = al.sum(axis=(1, 3))
    rgb = (f[..., :3] * al[..., None]).sum(axis=(1, 3)) / np.maximum(wsum, 1)[..., None]
    c = np.zeros((384, 256, 4), np.uint8)
    c[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    c[..., 3] = np.where(wsum / 4 >= 128, 255, 0).astype(np.uint8)
    return snap(c)

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def src_idle(d, f):
    if d in ("s", "n", "w"):
        return os.path.join(SRC, f"candidates/idle/cardinal/B/{d}/elyra_idleB_{d}_f{f}_512x768.png")
    return os.path.join(SRC, f"candidates/idle/8dir/B/{d}/elyra_idleB_{d}_f{f}_512x768.png")

def src_walk(d, f):
    if d in ("s", "n", "w", "e"):
        return os.path.join(SRC, f"candidates/walk/cardinal/{d.upper()}/elyra_walk_{d.upper()}_f{f}_512x768.png")
    return os.path.join(SRC, f"candidates/walk/8dir/{d.upper()}/elyra_walk_{d.upper()}_f{f}_512x768.png")

stats = {"frames": {}, "scarf_px_removed": 0}
def emit(state, d, f, comp, weapon):
    layers = split_layers(comp, d, weapon)
    # composite = body->scarf->core->halo->weapon (exact by construction check)
    rec = layers["body"].copy()
    for k in ("scarf", "core", "halo", "weapon"):
        m = layers[k][..., 3] > 0; rec[m] = layers[k][m]
    assert np.array_equal(rec, comp), f"reconstruction {state} {d} f{f}"
    base = f"elyra_{state}_{d}_f{f}"
    save(comp, os.path.join(ROOT, state, d, base + "_512x768.png"))
    save(cell(comp), os.path.join(ROOT, state, d, base + "_256x384.png"))
    for k, lay in layers.items():
        save(lay, os.path.join(ROOT, state, d, "layers", f"{base}_{k}_512x768.png"))
        save(cell(lay), os.path.join(ROOT, state, d, "layers", f"{base}_{k}_256x384.png"))
    x0, y0, x1, y1 = bbox(comp)
    stats["frames"][base] = {"bbox": [int(x0), int(y0), int(x1), int(y1)],
        "layer_px": {k: int((v[..., 3] > 0).sum()) for k, v in layers.items()}}

empty_weapon = np.zeros((768, 512, 4), np.uint8)
def build_dir(d):
    stats["frames"] = {}; stats["scarf_px_removed"] = 0
    only = os.environ.get("ONLY", "")
    probe = clean_register(load(src_idle(d, 0)))
    for f in range(4) if only in ("", "idle") else []:
        a, rm = shorten_scarf(clean_register(load(src_idle(d, f))), d)
        stats["scarf_px_removed"] += rm
        emit("idle", d, f, grade(a, d), empty_weapon)
    for f in range(8) if only in ("", "walk") else []:
        a, rm = shorten_scarf(clean_register(load(src_walk(d, f))), d)
        stats["scarf_px_removed"] += rm
        emit("walk", d, f, grade(a, d), empty_weapon)
    base, rm = shorten_scarf(probe, d); stats["scarf_px_removed"] += rm
    base = grade(base, d)
    sgn = -1 if d in ("w", "sw", "nw") else 1
    for f, lean in enumerate([0, -8, 12, -12, 16, 2]) if only in ("", "attack") else []:
        body = shear(base, lean * sgn)
        w = weapon_layer(d, f)
        comp = body.copy(); m = w[..., 3] > 0; comp[m] = w[m]
        emit("attack", d, f, comp, w)
    for f, lean in enumerate([-14, -22, -16, -6]) if only in ("", "hurt") else []:
        body = shear(base, lean * sgn)
        if f in (1, 2):
            body = body.copy(); body[180:FEET] = np.roll(body[180:FEET], 6, axis=0)
            body[180:186] = 0
            body = clean_register(body)
        emit("hurt", d, f, hurt_overlay(body, d, f), empty_weapon)
    print(d, "done", flush=True)
    return d, stats

if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as pool:
        results = pool.map(build_dir, DIRS)
    merged = {"frames": {}, "scarf_px_removed": 0}
    for d, st in results:
        merged["frames"].update(st["frames"])
        merged["scarf_px_removed"] += st["scarf_px_removed"]
    if not os.environ.get("ONLY"):
        json.dump(merged, open(os.path.join(ROOT, "build_stats.json"), "w"), indent=1)
    print("frames", len(merged["frames"]), "scarf removed", merged["scarf_px_removed"])
