#!/usr/bin/env python3
"""Elyra chibi layers v2 — fixes from 3 independent reviews (2026-12-29).

Reads the v1 set ../elyra-chibi-scarf-cape-layers-2026-12-29/ cells and
writes this directory only. Authored directions S/SE/E/NE/N; SW/W/NW are
exact horizontal flips of SE/E/NE (mirror diff asserted 0). Cell 108x162,
pivot (54,157), 1px outline, no weapon/VFX, no size variants.
Candidate only, Gate 1A 0/18. User-verdict items NOT decided here:
B1 halo diamond colour stays purple (flagged), B2 proportions ~3 heads
(flagged), B3 gold simplification (flagged).
Walk/run are spring/transform placeholders, NOT limb animation.
Usage: python3 make_chibi_layers_v2.py [--verify]
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(ROOT),
                   "elyra-chibi-scarf-cape-layers-2026-12-29")
CELL = (108, 162); PIVOT = (54, 157)
DIRS = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
AUTHORED = ["S", "SE", "E", "NE", "N"]
MIRROR_OF = {"SW": "SE", "W": "E", "NW": "NE"}
FACING = {"S": (0.0, 1.0), "SE": (0.707, 0.707), "E": (1.0, 0.0),
          "NE": (0.707, -0.707), "N": (0.0, -1.0),
          "NW": (-0.707, -0.707), "W": (-1.0, 0.0), "SW": (-0.707, 0.707)}
OUTLINE = (26, 10, 48, 255)
PANEL = (30, 22, 46, 255)          # centre-panel colour (back fixes)
SCARF_BASE = (126, 54, 196, 255)   # lighter / more saturated than lining
SCARF_SHADE = (86, 30, 152, 255)
SCARF_HI = (176, 104, 232, 255)
LINING = (92, 32, 150, 255)        # deeper cape lining

# ---------------------------------------------------------------- helpers
def clean(im):
    """Transparent pixels get RGB 0 everywhere (cells == sheets)."""
    a = np.array(im.convert("RGBA"))
    a[a[:, :, 3] == 0] = 0
    return Image.fromarray(a)

def arr(im):
    return np.array(im.convert("RGBA")).astype(int)

def components(mask):
    lab, n = ndimage.label(mask, structure=np.ones((3, 3)))
    if n == 0:
        return []
    return sorted((int((lab == k).sum()) for k in range(1, n + 1)),
                  reverse=True)

def keep_largest(im):
    a = np.array(im.convert("RGBA"))
    lab, n = ndimage.label(a[:, :, 3] > 0, structure=np.ones((3, 3)))
    if n > 1:
        sizes = [(lab == k).sum() for k in range(1, n + 1)]
        a[lab != 1 + int(np.argmax(sizes))] = 0
    return Image.fromarray(a)

def drop_small(im, min_size=10):
    a = np.array(im.convert("RGBA"))
    lab, n = ndimage.label(a[:, :, 3] > 0, structure=np.ones((3, 3)))
    for k in range(1, n + 1):
        if (lab == k).sum() < min_size:
            a[lab == k] = 0
    return Image.fromarray(a)

def poly_mask(polys):
    m = Image.new("L", CELL, 0)
    d = ImageDraw.Draw(m)
    for p in polys:
        d.polygon(p, fill=255)
    return np.array(m) > 0

def paint_poly(a, poly, base, shade=None, hi=None):
    """Filled polygon with 1px outline border inside its silhouette."""
    mask = poly_mask([poly])
    border = mask & ~ndimage.binary_erosion(mask)
    a[mask] = base
    if shade is not None:  # left part of each row = shade side
        for y in range(CELL[1]):
            xs = np.where(mask[y] & ~border[y])[0]
            if len(xs) >= 3:
                a[y, xs[:len(xs) // 2]] = shade
                if hi is not None and len(xs) >= 4:
                    a[y, xs[len(xs) // 2]] = hi
    a[border] = OUTLINE
    return mask

def shift(im, dx, dy):
    dx, dy = int(round(dx)), int(round(dy))
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    out.paste(im, (dx, dy))
    return out

def composite(halo, cape, body, scarf):
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    for layer in (halo, cape, body, scarf):
        out.alpha_composite(layer)
    return clean(out)

def sheet(rows, path):
    h = len(rows) * CELL[1]; w = max(len(r) for r in rows) * CELL[0]
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for j, row in enumerate(rows):
        for i, im in enumerate(row):
            out.paste(clean(im), (i * CELL[0], j * CELL[1]))
    out.save(path)
    return out

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

# ------------------------------------------------------------------- body
def fix_body(im, dn):
    im = keep_largest(im)  # NE detached 217px cape piece removed (dup of cape)
    a = arr(im)
    r, g, b, al = [a[:, :, i] for i in range(4)]
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]

    if dn in ("N", "NE"):
        # second purple gem below open back -> centre panel colour
        gem = (al > 0) & (yy >= 82) & (yy <= 88) & (xx >= 49) & (xx <= 57) \
            & (b > r + 25) & (r > g + 8)
        gem = ndimage.binary_dilation(gem) & (al > 0) & (yy >= 81) & (yy <= 89)
        a[gem] = PANEL
        # stray skin patch at hip -> centre panel colour
        skin = (al > 0) & (r > 55) & (r > g + 15) & (r > b + 10)  # incl. shaded skin
        if dn == "N":
            patch = skin & (yy >= 98) & (yy <= 112) & (xx >= 47) & (xx <= 61)
        else:
            patch = skin & (yy >= 95) & (yy <= 112) & (xx >= 44) & (xx <= 57)
        a[patch] = PANEL

    # hair: whiten the top, kill lavender cast near crown
    r, g, b, al = [a[:, :, i] for i in range(4)]
    hair = (al > 0) & (yy <= 42) & (r > 150) & (b >= r - 5) & (g > 130)
    t = np.clip((42 - yy) / 21.0, 0, 1) * 0.42
    for i, target in enumerate((246, 244, 250)):
        ch = a[:, :, i].astype(float)
        a[:, :, i] = np.where(hair, ch + (target - ch) * t, ch)

    # lift dark dress value so arms/legs separate from cape mass
    r, g, b, al = [a[:, :, i] for i in range(4)]
    dark = (al > 0) & (yy > 64) & (np.max(a[:, :, :3], axis=2) < 78) \
        & ~((r == 26) & (g == 10) & (b == 48))
    for i, add in enumerate((7, 5, 11)):
        ch = a[:, :, i].astype(float)
        a[:, :, i] = np.where(dark, np.minimum(255, ch * 1.16 + add), ch)

    # widen bare upper-arm skin column by 1px into adjacent dark cloth
    r, g, b, al = [a[:, :, i] for i in range(4)]
    skin = (al > 0) & (r > 150) & (g > 100) & (b > 80) & (yy >= 68) & (yy <= 94)
    grow = ndimage.binary_dilation(skin, structure=np.array([[0, 1, 0],
                                                              [1, 1, 1],
                                                              [0, 1, 0]]))
    fill = grow & ~skin & (al > 0) & (np.max(a[:, :, :3], axis=2) < 95) \
        & (yy >= 68) & (yy <= 94)
    a[fill] = (224, 168, 156, 255)

    # glove cuff band lighter (wrist rows, existing dark pixels only)
    cuffs = {"S": [(34, 40), (68, 74)], "SE": [(37, 43), (65, 71)],
             "E": [(58, 65)], "NE": [(34, 40), (68, 74)],
             "N": [(34, 40), (68, 74)]}[dn]
    for x0, x1 in cuffs:
        band = (al > 0) & (yy >= 94) & (yy <= 95) & (xx >= x0) & (xx <= x1) \
            & (np.max(a[:, :, :3], axis=2) < 100)
        a[band] = (96, 80, 120, 255)

    # 1px rim just inside arm/leg silhouette edges (separates from cape)
    al = a[:, :, 3]
    edge = (al > 0) & (yy >= 72) & (yy <= 118) & ~((xx >= 46) & (xx <= 62) & (yy < 108))
    neigh_transp = np.zeros_like(edge)
    neigh_transp[:, 1:] |= al[:, :-1] == 0
    neigh_transp[:, :-1] |= al[:, 1:] == 0
    inner = edge & ~neigh_transp
    inner_neigh = np.zeros_like(edge)
    inner_neigh[:, 1:] |= (edge & neigh_transp)[:, :-1]
    inner_neigh[:, :-1] |= (edge & neigh_transp)[:, 1:]
    rim = inner & inner_neigh & (np.max(a[:, :, :3], axis=2) < 85)
    a[rim] = (76, 66, 100, 255)

    if dn in ("N", "NE"):  # pointed back-hair tips at the sides
        tips = [(37, 52), (40, 52), (38, 61)], [(68, 52), (71, 52), (70, 61)]
        if dn == "NE":
            tips = [(36, 52), (39, 52), (37, 61)], [(67, 52), (70, 52), (69, 61)]
        for tri in tips:
            paint_poly(a, list(tri), (212, 204, 230, 255),
                       shade=(186, 176, 208, 255))
    return clean(keep_largest(Image.fromarray(a.astype(np.uint8))))

def strip_underpaint_outline(body, cape, scarf):
    """Remove dark outline from the painted-under band edge (where the
    outline sits under cape/scarf material, not on the silhouette)."""
    a = arr(body)
    under = ndimage.binary_dilation(
        (np.array(cape)[:, :, 3] > 0) | (np.array(scarf)[:, :, 3] > 0))
    is_outline = (a[:, :, 0] == 26) & (a[:, :, 1] == 10) & (a[:, :, 2] == 48)
    a[is_outline & under] = (40, 32, 58, 255)
    return clean(Image.fromarray(a.astype(np.uint8))), int((is_outline & under).sum())

# ------------------------------------------------------------------ scarf
TAIL_POLY = {  # narrow tapered tails; mass normalised ~400-460px/dir
    # S: stub over (viewer-left) shoulder down to hip
    "S":  [(42, 63), (46, 65), (45, 84), (43, 100), (42, 102), (41, 80), (41, 70)],
    "SE": [(46, 63), (49, 65), (44, 80), (41, 93), (39, 94), (40, 78), (43, 68)],
    "E":  [(53, 62), (56, 64), (49, 84), (44, 101), (42, 102), (43, 84), (48, 68)],
    # NE: ramped tail (between N back tail and E side tail)
    "NE": [(45, 63), (49, 65), (46, 80), (44, 89), (42, 90), (42, 76), (43, 68)],
    # N: tail down the back to waist, offset from centre panel
    "N":  [(46, 63), (50, 65), (49, 82), (47, 94), (46, 95), (44, 80), (44, 70)],
}
# wrap rows trimmed per direction so total scarf mass lands ~400-460px
# in every direction once the tail exists (wrap re-outlined after trim)
WRAP_TRIM_ROWS = {"S": (56, 67, 68, 69), "SE": (56, 68, 69),
                  "E": (56, 67, 68, 69), "NE": (68, 69),
                  "N": (56, 67, 68, 69)}

def fix_scarf(im, dn):
    a = arr(im)
    a[70:, :, :] = 0                      # old tail removed, redrawn below
    for row in WRAP_TRIM_ROWS[dn]:        # mass normalisation (see above)
        a[row, :, :] = 0
    wrap = a[:, :, 3] > 0
    a[wrap & ~ndimage.binary_erosion(wrap)] = OUTLINE  # fresh 1px outline
    # lighter / more saturated than cape lining; interior fold-outline
    # colour becomes deep purple so wrap does not merge with lining
    r, g, b, al = [a[:, :, i] for i in range(4)]
    edge = (al > 0) & ~ndimage.binary_erosion(al > 0)
    fold = (al > 0) & ~edge & (r == 26) & (g == 10) & (b == 48)
    a[fold] = SCARF_SHADE
    purple = (al > 0) & ~edge & (b > r + 8)
    for i, (mul, add) in enumerate([(1.28, 20), (1.05, 8), (1.20, 24)]):
        ch = a[:, :, i].astype(float)
        a[:, :, i] = np.where(purple, np.minimum(255, ch * mul + add), ch)
    paint_poly(a, TAIL_POLY[dn], SCARF_BASE, shade=SCARF_SHADE, hi=SCARF_HI)
    return clean(drop_small(Image.fromarray(a.astype(np.uint8))))

def underpaint_tail_root(body, scarf):
    """Paint body under the scarf tail root (E/SE) within 3px of body so
    spring shift opens no background gap; keeps body 1 component."""
    a = arr(body)
    tail = np.array(scarf)[:, :, 3] > 0
    tail[:60, :] = False; tail[82:, :] = False
    near = ndimage.distance_transform_edt(a[:, :, 3] == 0) <= 3
    zone = ndimage.binary_dilation(tail) & near & (a[:, :, 3] == 0)
    a[zone] = (36, 28, 54, 255)
    return clean(keep_largest(Image.fromarray(a.astype(np.uint8))))

# ------------------------------------------------------------------- cape
YOKE = {  # shoulder yoke connecting front panels to the shoulders
    "S":  [(42, 64), (66, 64), (74, 70), (80, 79), (71, 85), (64, 74),
           (44, 74), (37, 85), (28, 79), (34, 70)],
    "SE": [(43, 64), (65, 64), (73, 71), (79, 80), (70, 86), (63, 75),
           (45, 75), (38, 86), (29, 80), (35, 71)],
    "E":  [(46, 63), (57, 65), (56, 78), (42, 80), (41, 70)],
    "NE": [(42, 62), (66, 62), (73, 68), (76, 74), (64, 78), (44, 78),
           (32, 74), (35, 68)],
    "N":  [(42, 62), (66, 62), (73, 68), (76, 74), (64, 78), (44, 78),
           (32, 74), (35, 68)],
}
CAPE_ANCHOR = {"S": (40, 70), "SE": (41, 71), "E": (48, 71),
               "NE": (44, 70), "N": (44, 70)}  # on cape material (yoke)

def fix_cape(im, dn):
    a = arr(im)
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]
    if dn in ("N", "NE"):  # remove back centre strip x53-55
        a[(yy >= 102) & (xx >= 52) & (xx <= 56)] = 0
    # lining deeper; dark cape cloth lifted slightly
    r, g, b, al = [a[:, :, i] for i in range(4)]
    lining = (al > 0) & (b > r + 25) & (r > g + 5) & (b > 80)
    for i, mul in enumerate((0.76, 0.68, 0.88)):
        ch = a[:, :, i].astype(float)
        a[:, :, i] = np.where(lining, ch * mul, ch)
    dark = (al > 0) & (np.max(a[:, :, :3], axis=2) < 70) \
        & ~((r == 26) & (g == 10) & (b == 48))
    for i, add in enumerate((6, 4, 10)):
        ch = a[:, :, i].astype(float)
        a[:, :, i] = np.where(dark, np.minimum(255, ch * 1.14 + add), ch)
    # shoulder yoke (behind body; visible at shoulders, joins panels)
    paint_poly(a, YOKE[dn], (38, 30, 56, 255), shade=(28, 21, 44, 255))
    if dn == "S":  # flame tongues up both inner cape edges
        left = [(42, 150), (46, 134), (43, 120), (46, 105), (42, 114),
                (41, 132)]
        paint_poly(a, left, LINING, shade=(64, 20, 108, 255))
        paint_poly(a, [(107 - x, y) for x, y in left], LINING,
                   shade=(64, 20, 108, 255))
    if dn == "SE":
        paint_poly(a, [(64, 148), (68, 132), (65, 118), (68, 106),
                       (64, 114), (63, 132)], LINING,
                   shade=(64, 20, 108, 255))
    return clean(drop_small(Image.fromarray(a.astype(np.uint8))))

# ------------------------------------------------------------------- halo
# Binary-alpha redrawn ring: 1px outline, gold core, purple diamond pinned
# at the ring's topmost point (colour = verdict item B1, stays purple).
# Centres move <=1px between adjacent directions; ring bottom keeps a
# constant 2-3px gap above hair top (y=21); tilt capped at 8 degrees.
HALO = {  # dn: (cx, cy, rx, ry, tilt_deg)
    "S": (54.0, 12.5, 17.0, 6.0, 0.0),
    "SE": (53.6, 12.0, 16.0, 6.0, -5.0),
    "E": (53.2, 11.5, 15.0, 6.0, -8.0),
    "NE": (53.6, 12.0, 16.0, 6.0, -5.0),
    "N": (54.0, 12.5, 17.0, 6.0, 0.0),
}

def make_halo(dn):
    cx, cy, rx, ry, tilt = HALO[dn]
    SS = 8
    big = Image.new("RGBA", (CELL[0] * SS, CELL[1] * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    th = math.radians(tilt)
    def ellipse_pts(rrx, rry):
        pts = []
        for k in range(180):
            t = 2 * math.pi * k / 180
            u, v = rrx * math.cos(t), rry * math.sin(t)
            pts.append(((cx + u * math.cos(th) - v * math.sin(th)) * SS,
                        (cy + u * math.sin(th) + v * math.cos(th)) * SS))
        return pts
    d.polygon(ellipse_pts(rx, ry), fill=OUTLINE)          # outer outline
    d.polygon(ellipse_pts(rx - 3.2, ry - 3.2), fill=(0, 0, 0, 0))
    # gold core band, leaving ~1px outline on both edges; shade by height
    core = Image.new("L", big.size, 0)
    cd = ImageDraw.Draw(core)
    cd.polygon(ellipse_pts(rx - 1.1, ry - 1.1), fill=255)
    cd.polygon(ellipse_pts(rx - 2.5, ry - 2.5), fill=0)
    # topmost point of the ring (diamond pin)
    top = min(ellipse_pts(rx, ry), key=lambda p: p[1])
    tx, ty = top[0] / SS, top[1] / SS
    # downsample by block majority -> binary alpha, no semi-transparent px
    ba = np.array(big); ca = np.array(core) > 0
    H, W = CELL[1], CELL[0]
    cover = (ba[:, :, 3] > 0).reshape(H, SS, W, SS).mean(axis=(1, 3))
    core_cov = ca.reshape(H, SS, W, SS).mean(axis=(1, 3))
    a = np.zeros((H, W, 4), dtype=np.uint8)
    mask = cover >= 0.5
    a[mask] = OUTLINE
    gold = mask & (core_cov >= 0.5)
    yy = np.mgrid[:H, :W][0]
    shade = np.clip((yy - (cy - ry)) / (2 * ry), 0, 1)
    for i, (hi_c, lo_c) in enumerate([(252, 176), (214, 138), (128, 64)]):
        a[:, :, i] = np.where(gold, hi_c + (lo_c - hi_c) * shade,
                              a[:, :, i]).astype(np.uint8)
    a[:, :, 3] = np.where(mask, 255, 0)
    # purple diamond pinned at topmost point (B1 flagged, not decided)
    dx, dy = int(round(tx)), int(round(ty)) - 1
    diamond = [(dx, dy - 4), (dx + 3, dy), (dx, dy + 4), (dx - 3, dy)]
    a_int = a.astype(int)
    paint_poly(a_int, diamond, (150, 70, 210, 255),
               shade=(104, 40, 164, 255), hi=(196, 140, 240, 255))
    a = a_int.astype(np.uint8)
    im = clean(keep_largest(Image.fromarray(a)))
    anchor = {"centre_xy": [cx, cy], "diamond_xy": [dx, dy],
              "ring_topmost_xy": [round(tx, 2), round(ty, 2)],
              "tilt_deg": tilt, "rx": rx, "ry": ry}
    return im, anchor

# ------------------------------------------------------------ shadow/dash
def make_shadow():
    """Soft ellipse fully inside the cell (no clipped bottom row)."""
    a = np.zeros((CELL[1], CELL[0], 4), dtype=np.uint8)
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]
    q = ((xx - 54) / 30.0) ** 2 + ((yy - 154) / 5.0) ** 2
    alpha = np.clip(1.15 - q, 0, 1) * 115
    a[:, :, 3] = alpha.astype(np.uint8)
    a[a[:, :, 3] == 0] = 0
    return Image.fromarray(a)  # RGB stays 0, only alpha carries the shadow

def make_dash(body_s):
    """Placeholder dash afterimage: BODY-ONLY silhouette, S only.
    Not part of the general draw order."""
    a = np.zeros((CELL[1], CELL[0], 4), dtype=np.uint8)
    m = np.array(body_s)[:, :, 3] > 0
    a[m] = (150, 90, 220, 90)
    return Image.fromarray(a)

# -------------------------------------------------------------- animation
# Integer offsets + NEAREST resampling only: alpha stays binary, semi-px
# per frame ~0 (was 613-1426). Placeholder transform/spring motion, NOT
# limb redraw. Springs direction-aware, amplitudes reduced, hard-capped.
ANIM = {  # mode: frames, ms, cape_amp, scarf_amp, rot_deg, stride_px
    "idle": (12, 190, 1.2, 1.0, 0.0, 0),
    "walk": (6, 140, 1.6, 1.0, 0.8, 28),
    "run": (8, 80, 2.2, 1.5, 1.4, 48),
}

def spring_offset(mode, amp, phi, facing, phase=0.0):
    fx, fy = facing
    if mode == "idle":
        ox = 0.8 * amp * math.sin(phi + phase) \
            + 0.3 * amp * math.sin(2 * phi + phase)  # 2nd harmonic: no dup poses
        oy = 0.6 * amp * math.sin(phi - 1.1 + phase) \
            + 0.2 * amp * math.cos(2 * phi + phase)
    else:
        trail = 0.5 + 0.5 * math.sin(phi - 1.0)      # lag behind facing
        flutter = 0.4 * amp * math.sin(2 * phi + 0.7)
        ox = -fx * 0.6 * amp * trail + (-fy) * flutter
        oy = -fy * 0.6 * amp * trail + fx * flutter \
            + 0.45 * amp * math.sin(phi - 1.3)
    mag = math.hypot(ox, oy)
    if mag > amp:                                     # hard cap
        ox, oy = ox * amp / mag, oy * amp / mag
    ix, iy = int(round(ox)), int(round(oy))
    while math.hypot(ix, iy) > amp + 1e-9:           # cap after rounding
        if abs(ix) >= abs(iy) and ix:
            ix -= int(math.copysign(1, ix))
        elif iy:
            iy -= int(math.copysign(1, iy))
        else:
            break
    return ix, iy

def frame_params(mode, k, n, facing):
    phi = 2 * math.pi * k / n
    fx, fy = facing
    if mode == "idle":
        return {"phi": phi, "bob": 0.0, "breath_dy": -1 if math.sin(phi) > 0.3 else 0,
                "squash": 1.0, "rot_deg": 0.0, "sway_dx": 0, "shear_px": 0.0}
    if mode == "walk":
        squash = 1 - 0.012 * math.cos(2 * phi)
        bob = -1.2 * (0.5 - 0.5 * math.cos(2 * phi)) + 0.4 * math.cos(phi)
        rot = 0.8 * (0.7 * math.sin(phi) + 0.3 * math.cos(phi))
        shear = 1.5 * fx
    else:
        squash = 1 - 0.020 * math.cos(2 * phi)
        bob = max(-4.0, -4.0 * max(0.0, math.sin(phi + 0.3))
                  + 0.5 * math.cos(phi))              # run bob capped -4
        rot = 1.4 * (0.7 * math.sin(phi) + 0.3 * math.cos(phi))
        shear = 3.0 * fx                              # total 3px, band below
    sign = fx if abs(fx) > 0.3 else 1.0
    return {"phi": phi, "bob": bob, "breath_dy": 0, "squash": squash,
            "rot_deg": rot * sign,
            "sway_dx": int(round(1.3 * math.sin(phi + 0.4)
                                 * (1 - 0.5 * abs(fx)))),
            "shear_px": shear}

def transform_layer(im, p, mode):
    """Shear (band y115-135) -> rotate about hips (54,110) -> squash with
    paste-y round(158-158*squash) -> integer bob/sway. NEAREST only."""
    if mode == "idle":
        return im
    a = np.array(im.convert("RGBA"))
    if p["shear_px"]:
        out = np.zeros_like(a)
        for y in range(CELL[1]):
            t = min(1.0, max(0.0, (135 - y) / 20.0))  # 0 below 135, 1 above 115
            dx = int(round(p["shear_px"] * t))
            out[y] = np.roll(a[y], dx, axis=0)
            if dx > 0:
                out[y, :dx] = 0
            elif dx < 0:
                out[y, dx:] = 0
        im = Image.fromarray(out)
    if p["rot_deg"]:
        im = im.rotate(p["rot_deg"], resample=Image.NEAREST, center=(54, 110))
    squash = p["squash"]
    new_h = int(round(CELL[1] * squash))
    resized = im.resize((CELL[0], new_h), Image.NEAREST)
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    canvas.paste(resized, (0, int(round(158 - 158 * squash))))
    return shift(canvas, p["sway_dx"], int(round(p["bob"])))

def clamp_bottom(im, max_bottom=158, min_bottom=None):
    a = np.array(im)[:, :, 3] > 0
    if not a.any():
        return im
    bottom = int(np.where(a)[0].max())
    if bottom > max_bottom:
        im = shift(im, 0, max_bottom - bottom)
    elif min_bottom is not None and bottom < min_bottom:
        im = shift(im, 0, min_bottom - bottom)
    return im

def breath_shift(im, dy, split_y):
    """Idle: upper body breathes, feet planted (lower part untouched)."""
    if dy == 0:
        return im
    a = np.array(im.convert("RGBA"))
    out = a.copy()
    out[:split_y] = 0
    upper = Image.fromarray(a[:split_y].copy())
    canvas = Image.new("RGBA", (CELL[0], split_y), (0, 0, 0, 0))
    canvas.paste(upper, (0, dy))
    out[:split_y] = np.array(canvas)
    return Image.fromarray(out)

def anim_frame(mode, k, n, dn, layers):
    facing = FACING[dn]
    p = frame_params(mode, k, n, facing)
    phi = p["phi"]
    _, _, cape_amp, scarf_amp, _, _ = ANIM[mode]
    coff = spring_offset(mode, cape_amp, phi, facing, phase=0.4)
    soff = spring_offset(mode, scarf_amp, phi, facing, phase=-0.6)
    # halo follows bob with lag, relative move capped
    lag = math.sin(phi - 1.0)
    cap = {"idle": 1, "walk": 2, "run": 3}[mode]
    halo_dy = int(np.clip(round(p["bob"] * 0.9 + lag * 0.5
                                + p["breath_dy"]), -cap, cap)) \
        if mode != "idle" else int(np.clip(p["breath_dy"]
                                           + round(lag * 0.5), -1, 1))
    halo_dx = int(round(0.9 * math.cos(phi + 0.4) + 0.3 * math.cos(2 * phi)))
    if mode == "idle":
        body = breath_shift(layers["body"], p["breath_dy"], 68)
        cape = breath_shift(layers["cape"], p["breath_dy"], 80)
        scarf = shift(layers["scarf"], soff[0], p["breath_dy"] + soff[1])
        cape = shift(cape, coff[0], coff[1])
    else:
        body = transform_layer(layers["body"], p, mode)
        cape = shift(transform_layer(layers["cape"], p, mode), *coff)
        scarf = shift(transform_layer(layers["scarf"], p, mode), *soff)
    body = clamp_bottom(body, 158, 156 if mode == "walk" else None)
    cape = clamp_bottom(cape, 159)
    halo = shift(layers["halo"], halo_dx, halo_dy)
    frame = composite(halo, cape, body, scarf)
    info = {"bob_px": round(p["bob"], 2), "squash": round(p["squash"], 4),
            "rot_deg": round(p["rot_deg"], 2), "sway_dx": p["sway_dx"],
            "shear_px": round(p["shear_px"], 2),
            "cape_spring_offset_px": list(coff),
            "scarf_spring_offset_px": list(soff),
            "halo_offset_px": [halo_dx, halo_dy]}
    return frame, info

# ------------------------------------------------------------- measurement
def measure(im):
    a = np.array(im.convert("RGBA"))
    al = a[:, :, 3]
    ys, xs = np.where(al > 0)
    return {"px": int((al > 0).sum()),
            "semi_px": int(((al > 0) & (al < 255)).sum()),
            "components": components(al > 0),
            "bbox": [int(xs.min()), int(ys.min()), int(xs.max()),
                     int(ys.max())] if len(xs) else None,
            "centroid": [round(float(xs.mean()), 2),
                         round(float(ys.mean()), 2)] if len(xs) else None,
            "transparent_rgb_nonzero": int(((al == 0)
                                            & (a[:, :, :3] != 0).any(axis=2)).sum())}

def load_cells(root):
    layers = {name: {} for name in ("body", "scarf", "cape", "halo")}
    for name in layers:
        for i, dn in enumerate(DIRS, 1):
            layers[name][dn] = Image.open(os.path.join(
                root, f"cells_{name}", f"{i}_{dn}_{name}_108x162.png"))
    return layers

def verify(root=ROOT, verbose=True):
    """Assertions + measurements on the written files. Maker measurements
    only — independent QC is separate."""
    layers = load_cells(root)
    comps = {dn: composite(layers["halo"][dn], layers["cape"][dn],
                           layers["body"][dn], layers["scarf"][dn])
             for dn in DIRS}
    v = {}
    # mirror diff exactly 0 for every layer + composite
    v["mirror_max_abs_diff"] = {}
    for name in list(layers) + ["composite"]:
        src = layers[name] if name in layers else comps
        v["mirror_max_abs_diff"][name] = max(
            int(np.abs(np.array(src[m]).astype(int)
                       - np.array(src[a].transpose(Image.FLIP_LEFT_RIGHT))
                       .astype(int)).max())
            for m, a in MIRROR_OF.items())
    assert all(d == 0 for d in v["mirror_max_abs_diff"].values()), v
    # body exactly 1 component per direction
    v["body_components"] = {dn: components(np.array(layers["body"][dn])[:, :, 3] > 0)
                            for dn in DIRS}
    assert all(len(c) == 1 for c in v["body_components"].values()), v
    # scarf mass + tail below wrap in every direction
    v["scarf_px"] = {dn: measure(layers["scarf"][dn])["px"] for dn in DIRS}
    v["scarf_tail_px_below_wrap"] = {
        dn: int((np.array(layers["scarf"][dn])[70:, :, 3] > 0).sum())
        for dn in DIRS}
    assert all(400 <= p <= 480 for p in v["scarf_px"].values()), v["scarf_px"]
    assert all(t > 30 for t in v["scarf_tail_px_below_wrap"].values())
    # halo: binary alpha, centroid jump between adjacent dirs <=1px
    cents = [measure(layers["halo"][dn])["centroid"] for dn in DIRS]
    jumps = [round(math.hypot(cents[i][0] - cents[(i + 1) % 8][0],
                              cents[i][1] - cents[(i + 1) % 8][1]), 3)
             for i in range(8)]
    v["halo_centroid_adjacent_jumps_px"] = jumps
    v["halo_semi_px"] = {dn: measure(layers["halo"][dn])["semi_px"]
                         for dn in DIRS}
    assert max(jumps) <= 1.0, jumps
    assert all(s == 0 for s in v["halo_semi_px"].values())
    # composite reconstruction from cells == composite sheet cells
    sheet_im = Image.open(os.path.join(
        root, "elyra_chibi_composite_8dir_108x162.png"))
    diffs = []
    for i, dn in enumerate(DIRS):
        cell = sheet_im.crop((i * CELL[0], 0, (i + 1) * CELL[0], CELL[1]))
        diffs.append(int(np.abs(np.array(cell).astype(int)
                                - np.array(comps[dn]).astype(int)).max()))
    v["composite_reconstruction_max_abs_diff"] = max(diffs)
    assert v["composite_reconstruction_max_abs_diff"] == 0
    # transparent RGB consistent (zero) in cells and sheets
    v["transparent_rgb_nonzero_cells"] = sum(
        measure(layers[n][dn])["transparent_rgb_nonzero"]
        for n in layers for dn in DIRS)
    assert v["transparent_rgb_nonzero_cells"] == 0
    # animation: feet bottom, semi px, unique poses, GIF timing
    v["anim"] = {}
    for mode, (n, ms, *_rest) in ANIM.items():
        sh = Image.open(os.path.join(
            root, "anim", f"elyra_chibi_{mode}_8dir_{n}frames_108x162.png"))
        bottoms, semis, hashes = [], [], set()
        for j, dn in enumerate(DIRS):
            for k in range(n):
                cell = sh.crop((k * CELL[0], j * CELL[1],
                                (k + 1) * CELL[0], (j + 1) * CELL[1]))
                m = measure(cell)
                bottoms.append(m["bbox"][3]); semis.append(m["semi_px"])
                if dn == "S":
                    hashes.add(hash(np.array(cell).tobytes()))
        gif = Image.open(os.path.join(root, "anim", f"S_{mode}_preview.gif"))
        durations = []
        for k in range(gif.n_frames):
            gif.seek(k); durations.append(gif.info.get("duration"))
        v["anim"][mode] = {
            "frames": n, "ms_per_frame": ms,
            "feet_bbox_bottom_min": min(bottoms),
            "feet_bbox_bottom_max": max(bottoms),
            "semi_px_max_per_frame": max(semis),
            "unique_S_frames": len(hashes),
            "gif_frames": gif.n_frames, "gif_durations_ms": durations}
        assert max(bottoms) <= 158, (mode, bottoms)
        assert max(semis) <= 300, (mode, semis)
        assert len(hashes) == n, (mode, "duplicate poses")
        assert gif.n_frames == n and all(d == ms for d in durations)
    if verbose:
        print(json.dumps(v, indent=2))
    return v

# -------------------------------------------------------------------- main
def main():
    for sub in ("cells_body", "cells_scarf", "cells_cape", "cells_halo",
                "layers", "anim"):
        os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    layers = {name: {} for name in ("body", "scarf", "cape", "halo")}
    halo_anchors, under_outline_removed = {}, {}
    for dn in AUTHORED:
        i = DIRS.index(dn) + 1
        def src_cell(name):
            return Image.open(os.path.join(
                SRC, f"cells_{name}", f"{i}_{dn}_{name}_108x162.png"))
        body = fix_body(src_cell("body"), dn)
        scarf = fix_scarf(src_cell("scarf"), dn)
        cape = fix_cape(src_cell("cape"), dn)
        if dn in ("E", "SE"):
            body = underpaint_tail_root(body, scarf)
        body, removed = strip_underpaint_outline(body, cape, scarf)
        under_outline_removed[dn] = removed
        body = keep_largest(body)
        layers["body"][dn], layers["scarf"][dn], layers["cape"][dn] = \
            body, scarf, cape
        layers["halo"][dn], halo_anchors[dn] = make_halo(dn)
    for m, a in MIRROR_OF.items():  # exact flips, asserted in verify()
        for name in layers:
            layers[name][m] = layers[name][a].transpose(Image.FLIP_LEFT_RIGHT)
        ha = dict(halo_anchors[a])
        ha["centre_xy"] = [107 - ha["centre_xy"][0], ha["centre_xy"][1]]
        ha["diamond_xy"] = [107 - ha["diamond_xy"][0], ha["diamond_xy"][1]]
        ha["ring_topmost_xy"] = [107 - ha["ring_topmost_xy"][0],
                                 ha["ring_topmost_xy"][1]]
        ha["tilt_deg"] = -ha["tilt_deg"]
        halo_anchors[m] = ha
    comps = {dn: composite(layers["halo"][dn], layers["cape"][dn],
                           layers["body"][dn], layers["scarf"][dn])
             for dn in DIRS}
    for name in layers:
        for i, dn in enumerate(DIRS, 1):
            clean(layers[name][dn]).save(os.path.join(
                ROOT, f"cells_{name}", f"{i}_{dn}_{name}_108x162.png"))
        sheet([[layers[name][dn] for dn in DIRS]], os.path.join(
            ROOT, f"elyra_chibi_{name}_8dir_108x162.png"))
    sheet([[comps[dn] for dn in DIRS]], os.path.join(
        ROOT, "elyra_chibi_composite_8dir_108x162.png"))

    shadow = make_shadow()
    dash = make_dash(layers["body"]["S"])
    shadow.save(os.path.join(ROOT, "layers", "0_shadow.png"))
    dash.save(os.path.join(
        ROOT, "layers", "1_dash_afterimage_S_placeholder_body_only.png"))
    for idx, name in [(2, "halo"), (3, "cape"), (4, "body"), (5, "scarf")]:
        clean(layers[name]["S"]).save(os.path.join(
            ROOT, "layers", f"{idx}_{name}_S.png"))

    # animation: authored dirs generated, mirrored dirs = exact frame flips
    anim_info, s_frames = {}, {}
    for mode, (n, ms, cape_amp, scarf_amp, rot, stride) in ANIM.items():
        rows, per_dir = {}, {}
        for dn in AUTHORED:
            row, infos = [], []
            for k in range(n):
                frame, info = anim_frame(
                    mode, k, n, dn,
                    {name: layers[name][dn] for name in layers})
                row.append(frame); infos.append(info)
            rows[dn] = row; per_dir[dn] = infos
        for m, a in MIRROR_OF.items():
            rows[m] = [f.transpose(Image.FLIP_LEFT_RIGHT) for f in rows[a]]
            per_dir[m] = [dict(info,
                               cape_spring_offset_px=[-info["cape_spring_offset_px"][0],
                                                      info["cape_spring_offset_px"][1]],
                               scarf_spring_offset_px=[-info["scarf_spring_offset_px"][0],
                                                       info["scarf_spring_offset_px"][1]],
                               halo_offset_px=[-info["halo_offset_px"][0],
                                               info["halo_offset_px"][1]],
                               sway_dx=-info["sway_dx"],
                               shear_px=-info["shear_px"],
                               rot_deg=-info["rot_deg"])
                          for info in per_dir[a]]
        sheet([rows[dn] for dn in DIRS], os.path.join(
            ROOT, "anim", f"elyra_chibi_{mode}_8dir_{n}frames_108x162.png"))
        sheet([rows["S"]], os.path.join(
            ROOT, "anim", f"S_{mode}_{n}frames_108x162.png"))
        s_frames[mode] = rows["S"]
        gif = []
        for k, frame in enumerate(rows["S"]):
            bob = per_dir["S"][k]["bob_px"]
            scale = 1 + bob * 0.03            # airborne -> smaller shadow
            sw, sh_h = int(CELL[0] * scale), int(CELL[1] * scale)
            sh_im = shadow.resize((sw, sh_h), Image.BILINEAR)
            alpha = np.array(sh_im)[:, :, 3].astype(float) \
                * max(0.55, 1 + bob * 0.08)  # airborne -> fainter shadow
            sh_arr = np.array(sh_im); sh_arr[:, :, 3] = alpha.astype(np.uint8)
            bg = Image.new("RGBA", CELL, (86, 104, 78, 255))
            bg.alpha_composite(Image.fromarray(sh_arr),
                               ((CELL[0] - sw) // 2, CELL[1] - sh_h))
            bg.alpha_composite(frame)
            gif.append(bg.convert("RGB"))
        gif[0].save(os.path.join(ROOT, "anim", f"S_{mode}_preview.gif"),
                    save_all=True, append_images=gif[1:], duration=ms, loop=0)
        cycle_s = n * ms / 1000.0
        anim_info[mode] = {
            "frames": n, "ms_per_frame": ms,
            "layout": {"rows": DIRS, "cols": f"{n} frames",
                       "cell": list(CELL),
                       "sheet": f"anim/elyra_chibi_{mode}_8dir_{n}frames_108x162.png",
                       "sheet_size": [n * CELL[0], 8 * CELL[1]]},
            "S_preview_gif": f"anim/S_{mode}_preview.gif",
            "stride_px_per_cycle": stride,
            "move_speed_px_per_s": round(stride / cycle_s, 1) if stride else 0,
            "spring_amplitudes_px": {"cape": cape_amp, "scarf": scarf_amp},
            "spring_hard_max_offset_px": {"cape": cape_amp,
                                          "scarf": scarf_amp},
            "per_direction_frame_params": per_dir,
            "note": "spring/transform placeholder, NOT limb animation; "
                    "engine spring NOT RUN"}

    verification = verify(ROOT, verbose=False)

    def anchor_mirror(anchors):
        out = dict(anchors)
        for m, a in MIRROR_OF.items():
            out[m] = [107 - anchors[a][0], anchors[a][1]]
        return out
    cape_anchors = anchor_mirror({d: list(CAPE_ANCHOR[d]) for d in AUTHORED})
    for dn in DIRS:  # anchors must sit on cape material
        assert np.array(layers["cape"][dn])[cape_anchors[dn][1],
                                           cape_anchors[dn][0], 3] > 0, dn
    scarf_anchors = anchor_mirror({"S": [54, 62], "SE": [54, 62],
                                   "E": [56, 62], "NE": [54, 62],
                                   "N": [54, 62]})
    counts = {name: {dn: measure(layers[name][dn]) for dn in DIRS}
              for name in layers}
    counts["composite"] = {dn: measure(comps[dn]) for dn in DIRS}
    counts["shadow"] = measure(shadow)
    counts["dash_afterimage_S_placeholder_body_only"] = measure(dash)

    manifest = {
        "cell": list(CELL), "pivot_in_cell": list(PIVOT),
        "baseline_y": PIVOT[1], "directions": DIRS,
        "authored_directions": AUTHORED,
        "mirrored_directions": {m: f"exact flip of {a}"
                                for m, a in MIRROR_OF.items()},
        "outline": {"color_rgba": list(OUTLINE), "width_px_at_game_size": 1},
        "source_set": "elyra-chibi-scarf-cape-layers-2026-12-29 (kept, not overwritten)",
        "layers_order_general": ["0_shadow", "2_halo", "3_cape", "4_body",
                                 "5_scarf"],
        "dash_afterimage": "PLACEHOLDER, body-only silhouette, S only, "
                           "NOT in general draw order "
                           "(layers/1_dash_afterimage_S_placeholder_body_only.png)",
        "layers_note": "weapon/VFX excluded (user: not yet); no size variants",
        "body": {"sheet": "elyra_chibi_body_8dir_108x162.png",
                 "cells_dir": "cells_body",
                 "note": "exactly 1 component/dir; painted-under band from "
                         "v1 (3px cape / 4px scarf) retained, outline "
                         "removed from underpaint band edge",
                 "underpaint_outline_px_removed": under_outline_removed},
        "scarf": {"sheet": "elyra_chibi_scarf_8dir_108x162.png",
                  "cells_dir": "cells_scarf",
                  "draw_order": "above body",
                  "anchors_wrap_xy": scarf_anchors,
                  "spring": {"model": "direction-aware lag -facing*0.6amp + "
                                      "flutter 0.4amp, baked integer offsets",
                             "hard_max_offset_px": {"idle": 1.0, "walk": 1.0,
                                                    "run": 1.5}}},
        "cape": {"sheet": "elyra_chibi_cape_8dir_108x162.png",
                 "cells_dir": "cells_cape",
                 "draw_order": "behind body, shoulder yoke added, back "
                               "centre strips removed (N/NE/NW)",
                 "anchors_shoulder_xy_on_material": cape_anchors,
                 "spring": {"model": "direction-aware lag -facing*0.6amp + "
                                      "flutter 0.4amp, baked integer offsets",
                            "hard_max_offset_px": {"idle": 1.2, "walk": 1.6,
                                                   "run": 2.2}}},
        "halo": {"sheet": "elyra_chibi_halo_8dir_108x162.png",
                 "cells_dir": "cells_halo",
                 "draw_order": "behind cape/body",
                 "note": "binary alpha redrawn ring, 1px outline, diamond "
                         "pinned at ring topmost point, tilt capped 8deg, "
                         "2-3px gap above hair; diamond colour PURPLE = "
                         "verdict item B1, not decided",
                 "anchors": halo_anchors},
        "composite_sheet": "elyra_chibi_composite_8dir_108x162.png",
        "pixel_counts_measured_final_pngs": counts,
        "animation": anim_info,
        "verification_maker_measurements": verification,
        "verdict_items_not_decided": {
            "B1": "halo diamond colour stays purple",
            "B2": "proportions ~3 heads",
            "B3": "gold simplification"},
        "method": "procedural fixes on v1 cells; authored S/SE/E/NE/N + "
                  "exact mirrors; integer offsets + NEAREST transforms; "
                  "walk/run spring placeholder, NOT limb redraw; "
                  "engine spring NOT RUN",
        "status": "candidate only, not final, Gate 1A 0/18",
    }
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)

    # numbered proof, single size (native 108x162 cells, no upscale)
    rows_def = [("1  BODY no halo/scarf/cape 8-DIR",
                 [layers["body"][x] for x in DIRS]),
                ("2  SCARF LAYER ALONE 8-DIR (tail every dir)",
                 [layers["scarf"][x] for x in DIRS]),
                ("3  CAPE LAYER ALONE 8-DIR (yoke, no centre strip)",
                 [layers["cape"][x] for x in DIRS]),
                ("4  HALO LAYER ALONE 8-DIR (binary alpha)",
                 [layers["halo"][x] for x in DIRS]),
                ("5  COMPOSITE halo+cape+body+scarf",
                 [comps[x] for x in DIRS]),
                ("6  S RUN 8 FRAMES spring placeholder (not limb anim)",
                 s_frames["run"])]
    proof = Image.new("RGB", (CELL[0] * 8, CELL[1] * 6 + 180), (86, 104, 78))
    d = ImageDraw.Draw(proof)
    y = 6
    for title, ims in rows_def:
        d.text((8, y), title, fill=(255, 255, 255), font=font(17)); y += 24
        for i, im in enumerate(ims):
            proof.paste(im, (i * CELL[0], y), im)
            label = f"{i+1} {DIRS[i]}" if len(ims) == 8 and title[0] != "6" \
                else str(i + 1)
            d.text((i * CELL[0] + 4, y + 2), label,
                   fill=(255, 220, 120), font=font(15))
        y += CELL[1] + 8
    proof.crop((0, 0, CELL[0] * 8, y)).save(
        os.path.join(ROOT, "numbered_proof_chibi_layers_v2.png"))

    va = verification["anim"]
    readme = f"""# Elyra chibi layers v2 (2026-12-29) — review fixes

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Source v1 `elyra-chibi-scarf-cape-layers-2026-12-29/` kept untouched.
Cell 108x162, pivot (54,157), 1px outline, 8 dirs, no weapon/VFX,
no size variants. Authored S/SE/E/NE/N; SW/W/NW exact flips.
Regenerate: `python3 make_chibi_layers_v2.py` · check: `--verify`.

## Fixed (maker measurements, independent QC separate)
- NE detached 217px piece removed (duplicate of cape); body exactly
  1 component/dir (asserted).
- Feet: bbox bottom max {max(va[m]['feet_bbox_bottom_max'] for m in va)} in every
  idle/walk/run frame (clamp <=158, contact y<=157).
- Resampling blur gone: integer offsets + NEAREST only; semi-transparent
  px max/frame idle {va['idle']['semi_px_max_per_frame']}, walk
  {va['walk']['semi_px_max_per_frame']}, run {va['run']['semi_px_max_per_frame']}
  (was 613-1426).
- Halo redrawn binary-alpha, 1px outline, diamond pinned at ring
  topmost point, tilt capped 8deg, 2-3px hair gap, anchors in manifest;
  centroid jump between adjacent dirs max
  {max(verification['halo_centroid_adjacent_jumps_px'])}px (was 6.8px).
- Cape shoulder yoke joins front panels to shoulders; per-direction
  anchors on cape material; back centre strips removed (N/NE/NW);
  flame tongues up inner cape edges (S, SE).
- Scarf tail every direction (S stub over shoulder to hip, N down back
  to waist, NE ramped, E/SE narrowed); scarf mass
  {min(verification['scarf_px'].values())}-{max(verification['scarf_px'].values())}px/dir;
  tail-root underpaint E/SE. Scarf lighter/more saturated, cape lining
  deeper so they no longer merge.
- Mirrors exact: max abs diff 0 for body/scarf/cape/halo/composite.
- Manifest counts measured from final PNGs (incl. halo/composite/
  shadow/dash), anim layout, authored/mirror flags, anchors; `--verify`
  assertion mode in the script.
- Spring maxima hard-capped in manifest (cape run 2.2px, scarf 1.5px;
  walk 1.6/1.0) inside the painted-under band; outline removed from
  underpaint band edge.
- Shadow redrawn fully inside cell; dash afterimage is now a labelled
  body-only S placeholder, removed from the general draw order.
- Transparent RGB = 0 in cells and sheets; idle GIF regenerated
  12f @190ms (walk 6f @140ms, run 8f @80ms), durations verified.
- Back view: second purple gem below open back removed, stray hip skin
  patch painted centre-panel colour (N/NE, NW by mirror).
- Black-mass separation: bare upper-arm skin widened 1px, glove cuff
  band lightened, dress/cape values lifted, 1px rim inside arm/leg
  edges. Hair top whitened, pointed back-hair tips added. Debris
  components <10px dropped from scarf/cape.
- Animation: cos(phi) asymmetry + phase offset (all S frames unique,
  asserted); squash 1-0.012cos2phi walk / 1-0.020cos2phi run with
  paste-y round(158-158*squash); run bob capped -4; halo follows bob
  (dy=round(bob*0.9+lag*0.5), capped +-2 walk / +-3 run);
  direction-aware springs lag=-facing*0.6amp+flutter0.4 at reduced
  amplitudes; per-facing sway, rotation 0.8deg walk / 1.4deg run about
  hips (54,110), run shear total 3px across band y115-135; idle feet
  planted with upper-body breath; GIF shadow scale/alpha by bob;
  stride/move speed in manifest (walk 28px/cycle, run 48px/cycle).

## Remaining / not decided
- Walk/run are spring/transform **placeholders, not limb animation** —
  true limb redraw still owed.
- B1 halo diamond colour stays purple — user verdict, not decided.
- B2 proportions ~3 heads — user verdict, not decided.
- B3 gold simplification — user verdict, not decided.
- Painted-under remains procedural; engine spring NOT RUN; Unity
  import/arena/device/FPS/touch/listening/playtest NOT RUN.
- Composite reconstruction from layers: max abs diff
  {verification['composite_reconstruction_max_abs_diff']} (asserted).
"""
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write(readme)
    print("done. scarf_px", verification["scarf_px"])
    print("halo jumps", verification["halo_centroid_adjacent_jumps_px"])
    print("anim", json.dumps(va))

if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
        print("VERIFY PASS")
    else:
        main()
