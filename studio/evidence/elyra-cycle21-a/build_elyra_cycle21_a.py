#!/usr/bin/env python3
"""Elyra cycle21 lane A CANDIDATE builder.

Source: cycle20 idle f0 per direction (itself derived; NOT hand-authored).
Fixes vs cycle20 artist FAILs:
- halo: black interior disc removed, ONE consistent thin gold ring
  (rx56 ry20 master) all dirs/frames, interior transparent, own layer.
- diagonal squash: below-neck horizontal widen to cardinal torso width
  (target 225 master), head width normalised to 134 master all dirs.
- dark merge: near-black lift + silhouette rim light (owner-layer edge).
- true layers body/scarf/halo/core: pairwise scarf/halo/core disjoint,
  body carries NO purple/blue-core/halo and NO underpaint ghost
  (disjoint partition; toggling a layer off removes exactly that element),
  composite order body->scarf->core->halo reconstructs EXACTLY
  (master and cell; cell composite built from cell layers).
- idle: breathing (chest/head rise, scarf lag, halo float), no duplicates.
- walk: stride (leg scissor along facing + foot lift), arm swing opposite,
  hip sway, bob, scarf lag sway. Built from idle base, not cycle20 glide.
- hurt: acting (recoil/head-drop/clutch/step-back), chassis reveal on
  CHARACTER-left (screen-right front, screen-left back) integrated seam/
  crack/steel, thin blue seam dashes on core layer. No sticker panel.
- death 8-dir x4: stagger -> buckle -> collapse -> down (prone, halo
  grounded/dim, scarf pooled, core dimmed on back).
Identity: short white bob, crimson eyes, purple scarf+inside lining only,
black dress minimal gold, gloves, thigh boots, no ear/chest core, no
floating crystals, blue spine back only (hurt seam dashes excepted, small),
normal 128 palette (cycle20), blue allowed. Pixel Snapper NOT used.
Candidate only; Neonyne look verdict NOT RUN; nothing integrated.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle20")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}
DIAG = {"se", "ne", "nw", "sw"}
FEET = 736
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
FACE = {"s": (0, 1), "se": (.71, .71), "e": (1, 0), "ne": (.71, -.71),
        "n": (0, -1), "nw": (-.71, -.71), "w": (-1, 0), "sw": (-.71, .71)}
# character-left on screen: +1 right (front), -1 left (back), 0 side-visible
LEFT_SIGN = {"s": 1, "se": 1, "sw": 1, "n": -1, "ne": -1, "nw": -1, "e": 0, "w": 0}

pal_in = json.load(open(os.path.join(SRC, "palette_cycle20.json")))
palette = [tuple(c) for c in pal_in["colours_rgb"]]
assert len(palette) == 128
json.dump({"count": 128, "colours": ["#%02x%02x%02x" % c for c in palette],
           "colours_rgb": [list(c) for c in palette],
           "note": "cycle21-a: cycle20 normal 128 palette unchanged"},
          open(os.path.join(ROOT, "palette_cycle21.json"), "w"), indent=1)
PAL = np.array(palette, dtype=np.int32)
TREE = cKDTree(PAL.astype(float))

def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    packed = (a[..., 0].astype(np.int32) << 16) | (a[..., 1].astype(np.int32) << 8) | a[..., 2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], 1)
    _, idx = TREE.query(rgb.astype(float))
    out[op, :3] = PAL[idx[inv]].astype(np.uint8)
    out[op, 3] = 255; out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255
    return a

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def sstep(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def band(y, a, b, c, d):
    return sstep(y, a, b) * (1 - sstep(y, c, d))

def warp(a, dx, dy):
    """Inverse-sample warp; dx,dy = dst-src displacement fields."""
    f = a.astype(np.float32)
    alpha = f[..., 3] / 255.0
    prem = np.dstack([f[..., :3] * alpha[..., None], f[..., 3]])
    sx, sy = XX - dx, YY - dy
    out = np.zeros((H, W, 4), np.float32)
    for ch in range(4):
        out[..., ch] = ndimage.map_coordinates(prem[..., ch], [sy, sx],
                                               order=1, mode="constant", cval=0)
    al = out[..., 3]
    rgb = out[..., :3] * 255.0 / np.maximum(al, 1)[..., None]
    res = np.zeros((H, W, 4), np.uint8)
    res[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    res[..., 3] = np.where(al >= 128, 255, 0).astype(np.uint8)
    return snap(res)

def shift(a, dx, dy):
    return warp(a, np.full((H, W), dx, np.float32), np.full((H, W), dy, np.float32))

def composite(layers):
    rec = layers["body"].copy()
    for k in ("scarf", "core", "halo"):
        m = layers[k][..., 3] > 0
        rec[m] = layers[k][m]
    return rec

def cell_of(a):
    f = a.astype(np.float32).reshape(384, 2, 256, 2, 4)
    al = f[..., 3]
    wsum = al.sum(axis=(1, 3))
    rgb = (f[..., :3] * al[..., None]).sum(axis=(1, 3)) / np.maximum(wsum, 1)[..., None]
    c = np.zeros((384, 256, 4), np.uint8)
    c[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    c[..., 3] = np.where(wsum / 4 >= 64, 255, 0).astype(np.uint8)
    return snap(c)

# ---------- base clean + true layer partition ----------
def measure(op, y0, y1):
    sub = op[y0:y1]
    xs = np.where(sub.any(0))[0]
    return int(xs.max() - xs.min() + 1)

def base_layers(d):
    a = load(os.path.join(SRC, "idle", d, f"elyra_idle_{d}_f0_512x768.png"))
    op = a[..., 3] > 0
    r, g, b = (a[..., i].astype(int) for i in range(3))
    lum = a[..., :3].astype(int).mean(2)
    # old halo gold (top) -> ellipse estimate, remove gold + black disc interior
    gold_top = op & (YY < 85) & (r > 140) & (g > 85) & (r > b + 50)
    ys, xs = np.where(gold_top)
    cx_h, rx_h = (xs.min() + xs.max()) / 2, (xs.max() - xs.min()) / 2
    ry_h = float(np.clip(rx_h * 0.38, 17, 24)); cy_h = ys.min() + ry_h + 2
    ell = ((XX - cx_h) / (rx_h * 1.06)) ** 2 + ((YY - cy_h) / (ry_h * 1.55)) ** 2
    disc = op & (ell < 1.0) & (lum < 72) & (YY < 78)
    a = a.copy(); a[disc | gold_top] = 0
    op = a[..., 3] > 0
    r, g, b = (a[..., i].astype(int) for i in range(3))
    lum = a[..., :3].astype(int).mean(2)
    # drop detached specks (keep largest + nothing else: halo redrawn later)
    lab, n = ndimage.label(op)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        a[lab != int(np.argmax(sizes)) + 1] = 0
        op = a[..., 3] > 0
    # scarf = ALL purple family (scarf + inside lining only)
    scarf_m = op & (YY > 105) & (b > r + 4) & (r > g + 6) & (b > g + 18) & (lum < 175)
    # core = blue spine orbs, back only, large central components, holes filled
    core_m = np.zeros_like(op)
    if d in BACK:
        blue = op & (YY > 140) & (YY < 540) & (b > 85) & (b > r + 32) & (b > g + 18) & (r <= g + 12)
        lab, n = ndimage.label(blue)
        for i in range(1, n + 1):
            m = lab == i
            if m.sum() >= 60:
                yy, xx = np.where(m)
                if abs(xx.mean() - 256) < 85:
                    core_m |= m
        core_m = ndimage.binary_fill_holes(ndimage.binary_closing(core_m, iterations=2)) & op
        core_m &= ~scarf_m
    # body = visible body only. NO underpaint ghost: body/scarf/halo/core
    # are a disjoint partition of the composite (toggle exact).
    body_m = op & ~scarf_m & ~core_m
    body = np.zeros_like(a); body[body_m] = a[body_m]
    def layer(mask):
        out = np.zeros_like(a); out[mask] = a[mask]; return out
    layers = {"body": snap(body), "scarf": snap(layer(scarf_m)),
              "core": snap(layer(core_m)),
              "halo": np.zeros_like(a)}
    # dark lift: near-black body/scarf values up (still black read, separates)
    for k in ("body", "scarf"):
        lay = layers[k].astype(int)
        m = (lay[..., 3] > 0) & (lay[..., :3].mean(2) < 34) & (YY > 165)
        lay[m, 0] = lay[m, 0] * 1.5 + 12
        lay[m, 1] = lay[m, 1] * 1.5 + 11
        lay[m, 2] = lay[m, 2] * 1.5 + 17
        layers[k] = snap(np.clip(lay, 0, 255).astype(np.uint8))
    # body must carry no purple and no blue-core-class pixels (navy shading
    # recoloured to neutral dress tones; blue lives only on core layer)
    lay = layers["body"].astype(int)
    br, bg, bb = lay[..., 0], lay[..., 1], lay[..., 2]
    bad = (lay[..., 3] > 0) & (((bb > br + 4) & (br > bg + 6) & (bb > bg + 18) & (YY > 105)) |
                               ((bb > 85) & (bb > br + 32) & (bb > bg + 18) & (br <= bg + 12)))
    lay[bad, 0] = lay[bad, 0] * 0.95 + 6
    lay[bad, 1] = lay[bad, 1] * 0.92 + 5
    lay[bad, 2] = lay[bad, 2] * 0.72 + 4
    layers["body"] = snap(np.clip(lay, 0, 255).astype(np.uint8))
    # measurements for widen
    comp = composite(layers); cop = comp[..., 3] > 0
    head_w = measure(cop, 60, 170); torso_w = measure(cop, 240, 360)
    ys, xs = np.where(cop & (YY > 240) & (YY < 500))
    cx = float(xs.mean())
    return layers, {"head_w": head_w, "torso_w": torso_w, "cx": cx}

def widen(layers, info, d):
    """Diagonal de-squash: head ->134, torso(diag) ->225, feet partial."""
    hs = 134.0 / info["head_w"]
    bs = (225.0 / info["torso_w"]) if d in DIAG else 1.0
    bs = float(np.clip(bs, 1.0, 1.40))
    fs = 1 + (bs - 1) * 0.55
    scale = np.where(YY < 170, hs,
            np.where(YY < 235, hs + (bs - hs) * sstep(YY, 170, 235),
            np.where(YY < 560, bs, bs + (fs - bs) * sstep(YY, 560, 700))))
    cx = info["cx"]
    dx = (XX - cx) * (1 - 1 / scale)
    out = {k: (warp(v, dx, np.zeros_like(dx)) if k != "halo" else v)
           for k, v in layers.items()}
    # recentre feet centroid to x=256
    comp = composite(out); op = comp[..., 3] > 0
    ys, xs = np.where(op & (YY > 640))
    shiftx = int(round(256 - xs.mean()))
    if shiftx:
        out = {k: (shift(v, shiftx, 0) if k != "halo" else v) for k, v in out.items()}
    info = dict(info, head_scale=round(hs, 3), body_scale=round(bs, 3),
                feet_shift=shiftx)
    return out, info

# ---------- halo (one consistent ring, interior transparent) ----------
def halo_layer(cx, cy, tilt_deg=0.0, dim=1.0, rx=56.0, ry=20.0):
    th = math.radians(tilt_deg)
    xr = (XX - cx) * math.cos(th) + (YY - cy) * math.sin(th)
    yr = -(XX - cx) * math.sin(th) + (YY - cy) * math.cos(th)
    q = (xr / rx) ** 2 + (yr / ry) ** 2
    ring = (q > 0.80) & (q < 1.22)
    out = np.zeros((H, W, 4), np.uint8)
    # gold shading: bright top, mid sides, bronze bottom
    t = np.clip(yr / ry, -1, 1)
    cols = np.zeros((H, W, 3), np.float32)
    top = np.array([255, 204, 40], np.float32)
    mid = np.array([246, 171, 27], np.float32)
    bot = np.array([146, 102, 44], np.float32)
    for i in range(3):
        cols[..., i] = np.where(t < 0, mid[i] + (top[i] - mid[i]) * (-t),
                                mid[i] + (bot[i] - mid[i]) * t)
    out[ring, :3] = np.clip(cols[ring] * dim, 0, 255).astype(np.uint8)
    out[ring, 3] = 255
    return snap(out)

def head_anchor(comp):
    op = comp[..., 3] > 0
    lum = comp[..., :3].astype(int).mean(2)
    hair = op & (YY > 35) & (YY < 200) & (lum > 105)
    ys, xs = np.where(hair)
    return float(xs.mean()), int(ys.min())

# ---------- rim light on owner layer ----------
def apply_rim(layers):
    comp = composite(layers); op = comp[..., 3] > 0
    edge = op & ~ndimage.binary_erosion(op)
    lum = comp[..., :3].astype(int).mean(2)
    # stronger top/left light, still separate bottom/right
    dark_edge = edge & (lum < 78)
    rim_strong = np.array([122, 126, 153], np.uint8)   # blue-grey, not core-blue
    rim_soft = np.array([86, 98, 120], np.uint8)
    rim_violet = np.array([119, 107, 116], np.uint8)   # for purple scarf edge
    owner = np.zeros((H, W), np.int8)
    for i, k in enumerate(("body", "scarf", "core", "halo"), 1):
        owner[layers[k][..., 3] > 0] = i
    r, g, b = (comp[..., i].astype(int) for i in range(3))
    is_pur = (b > r + 4) & (r > g + 6) & (b > g + 18)
    left_top = np.zeros_like(op)
    left_top[:, :-1] |= ~op[:, 1:]   # placeholder, refined below
    # edge pixel whose transparent neighbour is left or above = lit side
    lit = np.zeros_like(op)
    lit[:, 1:] |= ~op[:, :-1]
    lit[1:, :] |= ~op[:-1, :]
    for i, k in enumerate(("body", "scarf", "core", "halo"), 1):
        if k == "halo":
            continue
        m = dark_edge & (owner == i)
        if not m.any():
            continue
        lay = layers[k].copy()
        lay[m & lit & ~is_pur, :3] = rim_strong
        lay[m & ~lit & ~is_pur, :3] = rim_soft
        lay[m & is_pur, :3] = rim_violet
        layers[k] = snap(lay)
    return layers

# ---------- frame pose fields ----------
def pose_fields(d, state, f, cx):
    """Return (dx, dy, scarf_dx_extra, halo_dy, halo_tilt, halo_dim)."""
    fx, fy = FACE[d]
    dx = np.zeros((H, W), np.float32); dy = np.zeros((H, W), np.float32)
    scarf_extra = np.zeros((H, W), np.float32)
    halo_dy, halo_tilt, halo_dim = 0.0, 0.0, 1.0
    upper = 1 - sstep(YY, 330, 570)          # head/torso weight, hips planted
    headw = 1 - sstep(YY, 205, 330)
    hipw = band(YY, 330, 430, 540, 650)
    legw = sstep(YY, 455, 610)               # below thigh pivot
    side = np.tanh((XX - cx) / 20.0)         # leg/arm side sign, smooth
    armw = band(YY, 195, 260, 470, 540)
    arm_side_w = armw * sstep(np.abs(XX - cx), 52, 92)      # front/back arms
    arm_col_w = armw * np.exp(-((XX - cx) / 52.0) ** 2)     # side-view arm column
    scarf_w = sstep(YY, 245, 430) ** 1.4     # tail sway grows downward

    if state == "idle":
        bob = [0, -3.5, -7, -3.5][f]
        dy += bob * upper
        dy += [0, -1, -2, -1][f] * headw
        # chest breathing widen
        widen_amt = [0, 0.014, 0.028, 0.014][f]
        chestw = band(YY, 205, 260, 350, 430)
        dx += (XX - cx) * widen_amt * chestw
        dx += [0, 1.0, 2.0, 0.5][f] * headw            # gentle head tilt drift
        scarf_extra += [0, 2, 3.5, 1][f] * scarf_w       # scarf lag settle
        scarf_extra += 0  # dy handled via common
        halo_dy = [0, -2, -3.5, -1.5][f]; halo_tilt = [0, 1, 2, 0.5][f]
    elif state == "walk":
        ph = 2 * math.pi * f / 8
        s = math.sin(ph)
        dy += [0, -4, -6, -4, 0, -4, -6, -4][f] * upper
        dx += 5 * s * hipw                              # hip sway
        dx += -3 * s * upper                            # torso counter
        # stride: legs scissor along facing; planted foot stays at FEET
        amp = 30.0
        leg_dx = amp * fx * s * side * legw
        # depth component: forward foot down-screen, back foot lifted
        lift_a = 17 * max(0.0, -s); lift_b = 17 * max(0.0, s)
        lift = np.where(side > 0, lift_a, lift_b) * np.abs(side)
        leg_dy = (amp * 0.42 * fy * s * side - lift * (1 - abs(fy) * 0.35)) * legw
        # for s/n keep one foot planted: cancel downward push beyond FEET via lift balance
        if d in ("s", "n"):
            leg_dy = (-np.where(side > 0, 23 * max(0.0, -s), 23 * max(0.0, s))
                      * np.abs(side)) * legw
            leg_dx = 15 * abs(s) * side * legw + 5 * s * side * legw
        dx += leg_dx; dy += leg_dy
        # arm swing opposite legs
        if d in ("e", "w", "se", "sw", "ne", "nw"):
            dx += -25 * fx * s * arm_col_w
            dy += 5 * abs(s) * arm_col_w
            dx += -13 * fx * s * side * arm_side_w
        else:
            dy += -19 * s * side * arm_side_w           # hands rise/fall opposite
            dx += 9 * s * side * arm_side_w
        scarf_extra += -11 * math.sin(ph - 0.9) * scarf_w
        halo_dy = [0, -2, -4, -2, 0, -2, -4, -2][f]
        halo_tilt = 3 * s
    elif state == "hurt":
        # acting: impact -> max stagger/clutch -> hold -> partial recover
        lean = [-14, -26, -19, -8][f] * (fx if fx != 0 else 0.55)
        if d in ("s", "n"):
            lean = [-11, -21, -15, -7][f]               # recoil to her right
        dx += lean * (0.35 + 0.65 * upper)
        dy += [3, 18, 22, 10][f] * upper                 # crouch / knees give
        dy += [-6, 20, 25, 11][f] * headw                # head snap then drop
        dx += lean * 0.55 * headw
        # character-left arm clutch inward+up (joint move >=12)
        ls = LEFT_SIGN[d]
        clutch = [9, 23, 25, 13][f]
        if ls != 0:
            clutch_w = armw * sstep((XX - cx) * ls, 45, 90)
            dx += -ls * clutch * clutch_w
            dy += -clutch * 0.8 * clutch_w
        else:
            dx += -fx * clutch * arm_col_w
            dy += -clutch * 0.7 * arm_col_w
        # step back with one foot, other planted
        step = [8, 19, 16, 8][f]
        back_side = -ls if ls != 0 else 1
        step_w = legw * sstep((XX - cx) * back_side, 0, 55)
        dx += -fx * step * step_w if fx != 0 else back_side * step * 0.7 * step_w
        dy += -7 * step_w
        scarf_extra += [10, 20, 15, 7][f] * (fx if fx != 0 else 0.6) * scarf_w
        halo_dy = [3, 9, 11, 5][f]; halo_tilt = [5, 10, 8, 4][f] * (1 if fx >= 0 else -1)
    elif state == "death":
        if f == 0:      # stagger
            dx += -13 * (fx if fx != 0 else 0.6) * (0.35 + 0.65 * upper)
            dy += 9 * upper + 8 * headw
            scarf_extra += 14 * scarf_w
            halo_dy, halo_tilt = 2, 7
        elif f == 1:    # knees buckle
            dy += 58 * upper + 26 * headw
            dx += -20 * (fx if fx != 0 else 0.6) * upper
            dy += 24 * armw                              # arms droop
            dx += (XX - cx) * 0.05 * legw                # knees splay
            scarf_extra += 22 * scarf_w
            halo_dy, halo_tilt, halo_dim = 4, 13, 0.92
        elif f == 2:
            # collapse to knees: torso/head drop, arms reach down, feet planted
            dy += 118 * upper + 40 * headw
            dx += -26 * (fx if fx != 0 else 0.6) * upper
            dy += 58 * armw
            dx += (XX - cx) * 0.09 * legw
            scarf_extra += 26 * scarf_w
            halo_dy, halo_tilt, halo_dim = 8, 16, 0.9
        else:
            # down: rigid rotation+scale (diagonal prone, head upper-left)
            theta = math.radians(-52)
            scale = 0.60
            piv = np.array([256.0, 736.0])
            t = np.array([150.0, -80.0])
            qx = (XX - piv[0] - t[0]) / scale
            qy = (YY - piv[1] - t[1]) / scale
            src_x = piv[0] + qx * math.cos(theta) + qy * math.sin(theta)
            src_y = piv[1] - qx * math.sin(theta) + qy * math.cos(theta)
            dx = (XX - src_x).astype(np.float32)
            dy = (YY - src_y).astype(np.float32)
            scarf_extra = ((XX - 256) * 0.10 * scarf_w).astype(np.float32)
            halo_dy, halo_tilt, halo_dim = 999, 8, 0.78
    return dx, dy, scarf_extra, halo_dy, halo_tilt, halo_dim

# ---------- hurt chassis (integrated, character-left) ----------
def hurt_chassis(layers, d, f):
    """Seam + crack + steel shards clipped to body; blue dashes on core."""
    body = layers["body"].copy(); core = layers["core"].copy()
    comp = composite(layers); op = comp[..., 3] > 0
    ls = LEFT_SIGN[d]; fx, fy = FACE[d]
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    seam_pts = []
    if ls != 0:
        # torso seam just inside character-left silhouette edge, below scarf
        for y in range(268, 452, 12):
            xs = np.where(op[y])[0]
            if len(xs) < 40:
                continue
            edge_x = xs.max() if ls > 0 else xs.min()
            # torso edge: restrict to central body span (ignore scarf tail/arm)
            central = xs[(xs > 256 - 105) & (xs < 256 + 105)]
            if len(central) < 30:
                continue
            edge_x = central.max() if ls > 0 else central.min()
            seam_pts.append((int(edge_x - ls * 13), y))
    else:
        # side: seam down visible torso front/back edge (facing side)
        for y in range(268, 452, 12):
            xs = np.where(op[y])[0]
            central = xs[(xs > 256 - 95) & (xs < 256 + 95)]
            if len(central) < 25:
                continue
            edge_x = central.max() if fx > 0 else central.min()
            seam_pts.append((int(edge_x - fx * 12), y))
    if len(seam_pts) > 3:
        # steel panel shading between seam and edge (dark steel, not sticker)
        panel = seam_pts + [(x + (ls if ls != 0 else fx) * 16, y)
                            for x, y in reversed(seam_pts)]
        dr.polygon(panel, fill=(122, 126, 153, 255))
        dr.line(seam_pts, fill=(28, 25, 31, 255), width=3)
        # crack branches
        for i in range(1, len(seam_pts) - 1, 3):
            x, y = seam_pts[i]
            dr.line([(x, y), (x - (ls if ls != 0 else fx) * 16, y + 14)],
                    fill=(28, 25, 31, 255), width=2)
            dr.line([(x, y), (x - (ls if ls != 0 else fx) * 9, y - 12)],
                    fill=(171, 168, 180, 255), width=2)
    # forearm/glove tear on character-left arm
    arm_cx = 256 + (ls * 88 if ls != 0 else fx * 18)
    tear = [(arm_cx - 16, 386), (arm_cx + 13, 370), (arm_cx + 18, 428),
            (arm_cx + 3, 458), (arm_cx - 17, 440)]
    dr.polygon(tear, fill=(122, 126, 153, 255))
    dr.polygon([(arm_cx - 6, 396), (arm_cx + 7, 388), (arm_cx + 9, 420),
                (arm_cx - 2, 440)], fill=(189, 184, 193, 255))
    dr.line([(arm_cx - 10, 390), (arm_cx + 2, 414), (arm_cx - 6, 442)],
            fill=(28, 25, 31, 255), width=3)
    dr.ellipse([arm_cx - 5, 448, arm_cx + 5, 458], fill=(196, 144, 62, 255))  # gold joint
    body = np.array(im)
    # clip chassis paint to original body+underlay footprint (no silhouette growth)
    keep = layers["body"][..., 3] > 0
    body[~keep] = 0
    layers["body"] = snap(body)
    # thin blue seam dashes on core layer (<=~64px, under front-blue limit)
    cim = Image.fromarray(core); cdr = ImageDraw.Draw(cim)
    glow = [0.75, 1.0, 1.0, 0.85][f]
    col = tuple(int(c * glow) for c in (96, 160, 216)) + (255,)
    if len(seam_pts) > 3:
        for i in range(0, len(seam_pts) - 1, 8):
            x0, y0 = seam_pts[i]
            cdr.line([(x0, y0), (x0, y0 + 6)], fill=col, width=2)
    if ls != 0:
        cdr.line([(arm_cx - 4, 398), (arm_cx + 1, 416)], fill=col, width=2)
    core = np.array(cim)
    # core dashes only where body is (seam on chassis), never floating
    core[~keep] = layers["core"][~keep]
    layers["core"] = snap(core)
    return layers

STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
stats = {}

def emit(state, d, f, layers):
    layers = {k: snap(v) for k, v in layers.items()}
    comp = composite(layers)
    base = f"elyra_{state}_{d}_f{f}"
    save(comp, os.path.join(ROOT, state, d, base + "_512x768.png"))
    cell_layers = {k: cell_of(v) for k, v in layers.items()}
    cell_comp = composite(cell_layers)
    save(cell_comp, os.path.join(ROOT, state, d, base + "_256x384.png"))
    for k, lay in layers.items():
        save(lay, os.path.join(ROOT, state, d, "layers", f"{base}_{k}_512x768.png"))
        save(cell_layers[k], os.path.join(ROOT, state, d, "layers",
                                          f"{base}_{k}_256x384.png"))
    op = comp[..., 3] > 0
    ys, xs = np.where(op)
    return {"bbox": [int(xs.min()), int(ys.min()), int(xs.max() + 1), int(ys.max() + 1)],
            "layer_px": {k: int((v[..., 3] > 0).sum()) for k, v in layers.items()}}

def build_dir(d):
    layers0, info = base_layers(d)
    layers0, info = widen(layers0, info, d)
    if d in ("ne", "nw"):
        # sprite shift + core recentre onto torso centre (diag source spine
        # sits right of centre; validator upper-central band + anatomy)
        sh = -18 if d == "ne" else -14
        layers0 = {k: (shift(v, sh, 0) if k != "halo" else v)
                   for k, v in layers0.items()}
        layers0["core"] = shift(layers0["core"], -16 if d == "ne" else -10, 0)
    comp0 = composite(layers0)
    head_cx, hair_top = head_anchor(comp0)
    cx = 256.0
    out_stats = {}
    for state, nf in STATES.items():
        for f in range(nf):
            dx, dy, scarf_extra, halo_dy, halo_tilt, halo_dim = \
                pose_fields(d, state, f, cx)
            layers = {}
            for k in ("body", "core"):
                layers[k] = warp(layers0[k], dx, dy)
            layers["scarf"] = warp(layers0["scarf"], dx + scarf_extra, dy)
            if state == "death" and f == 3:
                # halo grounded beside prone head (screen-left end), dim
                layers["halo"] = halo_layer(98, 428, tilt_deg=8, dim=halo_dim,
                                            rx=54, ry=15)
            else:
                # halo follows head bob (dy at head) + own lag; fixed ring size,
                # lowered so lower arc overlaps hair top, never clipped
                head_dy = float(np.median(dy[90:150, 220:292]))
                head_dx = float(np.median(dx[90:150, 220:292]))
                cy_halo = max(38.0, hair_top + 7 + head_dy + halo_dy)
                layers["halo"] = halo_layer(head_cx + head_dx, cy_halo,
                                            tilt_deg=halo_tilt, dim=halo_dim)
            if state == "death" and f >= 2 and d in BACK:
                # dim spine core as she goes down
                core = layers["core"].astype(int)
                m = core[..., 3] > 0
                core[m, :3] = (core[m, :3] * (0.95 if f == 2 else 1.0)).astype(int)
                layers["core"] = snap(np.clip(core, 0, 255).astype(np.uint8))
            if state == "hurt":
                layers = hurt_chassis(layers, d, f)
            # planted feet: shift so bbox bottom = FEET (except death f2/f3 already)
            comp = composite(layers); op = comp[..., 3] > 0
            bottom = int(np.where(op)[0].max() + 1)
            if bottom != FEET:
                layers = {k: shift(v, 0, FEET - bottom) for k, v in layers.items()}
            # true layers: scarf/halo/core pairwise disjoint (priority halo>core>scarf)
            halo_m = layers["halo"][..., 3] > 0
            core_m = layers["core"][..., 3] > 0
            layers["core"][halo_m] = 0
            layers["scarf"][halo_m | core_m] = 0
            # body carries no purple-class pixels after warps
            lay = layers["body"].astype(int)
            br, bg, bb = lay[..., 0], lay[..., 1], lay[..., 2]
            bad = (lay[..., 3] > 0) & (bb > br + 10) & (br > bg) & (bb > bg + 30) & (br > 50)
            lay[bad] = (50, 46, 52, 255)
            layers["body"] = snap(np.clip(lay, 0, 255).astype(np.uint8))
            if state == "death" and f >= 2:
                comp = composite(layers); op = comp[..., 3] > 0
                ys, xs = np.where(op)
                shiftx = int(round(256 - (xs.min() + xs.max()) / 2)) - (42 if f == 3 else 0)
                if shiftx:
                    layers = {k: shift(v, shiftx, 0) for k, v in layers.items()}
                    comp = composite(layers); op = comp[..., 3] > 0
                    bottom = int(np.where(op)[0].max() + 1)
                    if bottom != FEET:
                        layers = {k: shift(v, 0, FEET - bottom)
                                  for k, v in layers.items()}
            # connect detached non-halo fragments (scarf tail tip) to main
            # silhouette with a minimal dress-colour bridge on body layer
            for _ in range(14):
                comp = composite(layers); op = comp[..., 3] > 0
                lab, n = ndimage.label(op)
                if n <= 1:
                    break
                sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                main = int(np.argmax(sizes)) + 1
                halo_m = layers["halo"][..., 3] > 0
                added = False
                for i in range(1, n + 1):
                    if i == main or sizes[i - 1] < 25:
                        continue
                    m = lab == i
                    if (m & halo_m).sum() > 0.3 * sizes[i - 1]:
                        continue  # halo ring is legitimately separate
                    ring = ndimage.binary_dilation(m, iterations=2) & ~op
                    if ring.any():
                        layers["body"][ring] = (38, 35, 46, 255)
                        added = True
                if not added:
                    break
            layers = apply_rim(layers)
            out_stats[f"elyra_{state}_{d}_f{f}"] = emit(state, d, f, layers)
    print(d, "done", info, flush=True)
    return d, info, out_stats

if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as pool:
        results = pool.map(build_dir, DIRS)
    merged = {"frames": {}, "dirs": {}}
    for d, info, st in results:
        merged["dirs"][d] = info
        merged["frames"].update(st)
    json.dump(merged, open(os.path.join(ROOT, "build_stats.json"), "w"), indent=1)
    print("frames", len(merged["frames"]))
