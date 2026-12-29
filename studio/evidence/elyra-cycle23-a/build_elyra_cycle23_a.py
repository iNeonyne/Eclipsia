#!/usr/bin/env python3
"""Elyra cycle23 lane A candidate. Fixes cycle22 artist FAILs only:
- death f1/f2 redrawn as rigid-segment collapse (buckle -> side fall),
  no chair pose, no vertical smear pillars, no head/hair elongation
  (segments rotate/translate rigidly, never stretched);
- walk n/ne/nw/se authored alternating-stride boots with clear boot
  separation, merged boot mass + grey fragments removed;
- hurt recoil+clutch: steel blade-arm recoloured to black glove,
  authored forearm+glove clutching chest, red/white flag-star impact
  effect removed (effects empty);
- turnaround e/w skirt+scarf consistency: w scarf and skirt panel are
  the exact mirror of e (idle+walk; death rebuilt from that base).
Idle otherwise kept byte-identical from cycle22-a. 8 dirs, 6 layers,
shared cycle21 canonical palette (byte-identical), MC order
body>core>scarf>halo>weapon>effects, exact recomposite master+cell.
Candidate only; Neonyne look verdict NOT RUN; nothing integrated.
"""
import json, math, os, shutil, sys
ONLY=set(sys.argv[1:]) or None
def want(st): return ONLY is None or st in ONLY
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle22-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
MC = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]

pal = json.load(open(os.path.join(ROOT, "palette_cycle21.json")))
PAL = np.array([tuple(c) for c in pal["colours_rgb"]], dtype=np.int32)
assert len(PAL) == 128
TREE = cKDTree(PAL.astype(float))

_snap_cache = {}
def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    # fast path: already palette-exact with binary alpha
    if set(np.unique(a[..., 3]).tolist()) <= {0, 255}:
        packed0 = (a[..., 0].astype(np.int32) << 16) | (a[..., 1].astype(np.int32) << 8) | a[..., 2]
        pal_packed0 = set(((PAL[:, 0] << 16) | (PAL[:, 1] << 8) | PAL[:, 2]).tolist())
        if set(np.unique(packed0[op]).tolist()) <= pal_packed0:
            out[~op] = 0; return out
    packed = (a[..., 0].astype(np.int32) << 16) | (a[..., 1].astype(np.int32) << 8) | a[..., 2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], 1)
    pal_packed = (PAL[:, 0] << 16) | (PAL[:, 1] << 8) | PAL[:, 2]
    order = np.argsort(pal_packed); sp = pal_packed[order]
    pos = np.clip(np.searchsorted(sp, uniq), 0, len(sp) - 1)
    exact = sp[pos] == uniq
    mapped = rgb.copy()
    if (~exact).any():
        need = uniq[~exact]
        miss = [u for u in need.tolist() if u not in _snap_cache]
        if miss:
            mrgb = np.stack([(np.array(miss) >> 16) & 255,
                             (np.array(miss) >> 8) & 255, np.array(miss) & 255], 1)
            _, idx = TREE.query(mrgb.astype(float))
            for u, i in zip(miss, idx):
                _snap_cache[u] = PAL[i]
        mapped[~exact] = np.array([_snap_cache[u] for u in need.tolist()])
    out[op, :3] = mapped[inv].astype(np.uint8)
    out[op, 3] = 255; out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255
    return a

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def src_layers(state, d, f):
    return {k: load(os.path.join(SRC, state, d, "layers",
            f"elyra_{state}_{d}_f{f}_{k}_512x768.png")) for k in MC}

def composite(layers):
    rec = np.zeros((H, W, 4), np.uint8)
    for k in MC:
        m = layers[k][..., 3] > 0
        rec[m] = layers[k][m]
    return rec

def cell_of(a):
    f = a.astype(np.float32).reshape(384, 2, 256, 2, 4)
    al = f[..., 3]; wsum = al.sum(axis=(1, 3))
    rgb = (f[..., :3] * al[..., None]).sum(axis=(1, 3)) / np.maximum(wsum, 1)[..., None]
    c = np.zeros((384, 256, 4), np.uint8)
    c[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    c[..., 3] = np.where(wsum / 4 >= 64, 255, 0).astype(np.uint8)
    return snap(c)

def emit(state, d, f, layers, exact_copy=False, fit=False):
    if fit and not exact_copy:
        op = np.zeros((H, W), bool)
        for k in MC:
            op |= layers[k][..., 3] > 0
        ys, xs = np.where(op)
        dx = 0; dy = 0
        if xs.max() > 503: dx = 503 - xs.max()
        if xs.min() + dx < 8: dx = 8 - xs.min()
        if ys.max() > 735: dy = 735 - ys.max()
        if dx or dy:
            for k in MC:
                a = layers[k]; out = np.zeros_like(a)
                src_x0, src_x1 = max(0, -dx), min(W, W - dx)
                src_y0, src_y1 = max(0, -dy), min(H, H - dy)
                out[src_y0 + dy:src_y1 + dy, src_x0 + dx:src_x1 + dx] = \
                    a[src_y0:src_y1, src_x0:src_x1]
                layers[k] = out
    base = f"elyra_{state}_{d}_f{f}"
    if exact_copy:  # idle kept byte-identical from cycle22
        os.makedirs(os.path.join(ROOT, state, d, "layers"), exist_ok=True)
        for size in ("512x768", "256x384"):
            shutil.copy(os.path.join(SRC, state, d, f"{base}_{size}.png"),
                        os.path.join(ROOT, state, d, f"{base}_{size}.png"))
            for k in MC:
                os.makedirs(os.path.join(ROOT, state, d, "layers"), exist_ok=True)
                shutil.copy(os.path.join(SRC, state, d, "layers", f"{base}_{k}_{size}.png"),
                            os.path.join(ROOT, state, d, "layers", f"{base}_{k}_{size}.png"))
        return
    # speckle cleanup: drop tiny detached components in body/scarf/core
    for k in ("body", "scarf", "core"):
        a = layers[k]; op = a[..., 3] > 0
        if op.any():
            lab, n = ndimage.label(op)
            if n > 1:
                sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                small = np.isin(lab, np.where(sizes < 55)[0] + 1)
                a = a.copy(); a[small] = 0; layers[k] = a
    layers = {k: snap(v) for k, v in layers.items()}
    save(composite(layers), os.path.join(ROOT, state, d, base + "_512x768.png"))
    cell = {k: cell_of(v) for k, v in layers.items()}
    rec = np.zeros((384, 256, 4), np.uint8)
    for k in MC:
        m = cell[k][..., 3] > 0
        rec[m] = cell[k][m]
    save(rec, os.path.join(ROOT, state, d, base + "_256x384.png"))
    for k in MC:
        save(layers[k], os.path.join(ROOT, state, d, "layers", f"{base}_{k}_512x768.png"))
        save(cell[k], os.path.join(ROOT, state, d, "layers", f"{base}_{k}_256x384.png"))

# ---------- rigid segment transform (rotate/translate, nearest) ----------
def affine(a, mask, pivot, angle_deg, dest):
    """Return new layer with masked segment rigidly rotated about pivot
    and pivot moved to dest. No scaling => no elongation/smear."""
    seg = np.zeros_like(a); seg[mask] = a[mask]
    th = math.radians(angle_deg); c, s = math.cos(th), math.sin(th)
    # inverse map: src = pivot + R(-th) @ (dst - dest)
    dx = XX - dest[0]; dy = YY - dest[1]
    sx = pivot[0] + c * dx + s * dy
    sy = pivot[1] - s * dx + c * dy
    out = np.zeros((H, W, 4), np.uint8)
    xi = np.round(sx).astype(int); yi = np.round(sy).astype(int)
    ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
    vals = np.zeros((H, W, 4), np.uint8)
    vals[ok] = seg[yi[ok], xi[ok]]
    return vals

def paste_over(dst, seg):
    out = dst.copy(); m = seg[..., 3] > 0; out[m] = seg[m]; return out

def rot_pt(pt, pivot, angle_deg, dest):
    th = math.radians(angle_deg); c, s = math.cos(th), math.sin(th)
    dx, dy = pt[0] - pivot[0], pt[1] - pivot[1]
    return (dest[0] + c * dx - s * dy, dest[1] + s * dx + c * dy)

# ---------- palette-sampled paint colours ----------
def col(rgb):
    _, i = TREE.query(np.array(rgb, float))
    return tuple(int(v) for v in PAL[i]) + (255,)
SKIN = col((238, 198, 168)); SKIN_SH = col((205, 160, 130))
BOOT = col((28, 25, 34)); BOOT_SH = col((58, 52, 66)); BOOT_DK = col((16, 15, 20))
GOLD = col((176, 132, 62)); OUTLINE = col((8, 8, 9)); GLOVE = col((24, 22, 28))

def draw_boot(body, cx, top_y, foot_y, width, toe_dir=0, dark=False, knee_dx=0):
    """Authored thigh+boot: skin thigh, black thigh boot, gold band and
    diamond, foot. toe_dir -1/0/+1 horizontal toe."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    w2 = width / 2; thigh_bot = top_y + 62
    knee_y = top_y + (foot_y - top_y) * 0.52
    # skin thigh
    dr.polygon([(cx - w2, top_y), (cx + w2, top_y),
                (cx + w2 - 4 + knee_dx, thigh_bot), (cx - w2 + 4 + knee_dx, thigh_bot)],
               fill=SKIN_SH if dark else SKIN)
    # boot shaft (slight knee bend)
    fill = BOOT_DK if dark else BOOT
    dr.polygon([(cx - w2 + 2 + knee_dx, thigh_bot - 8), (cx + w2 - 2 + knee_dx, thigh_bot - 8),
                (cx + w2 - 4, knee_y), (cx + w2 - 6, foot_y - 24),
                (cx - w2 + 6, foot_y - 24), (cx - w2 + 4, knee_y)], fill=fill)
    # side shade + centre highlight strip
    dr.polygon([(cx + w2 - 12 + knee_dx, thigh_bot), (cx + w2 - 3 + knee_dx, thigh_bot),
                (cx + w2 - 8, foot_y - 26), (cx + w2 - 15, foot_y - 26)],
               fill=BOOT_SH if not dark else BOOT)
    dr.line([(cx - 3 + knee_dx, thigh_bot + 6), (cx - 3, foot_y - 30)],
            fill=BOOT_SH, width=3)
    # gold top band + diamond
    dr.line([(cx - w2 + 3 + knee_dx, thigh_bot - 2), (cx + w2 - 3 + knee_dx, thigh_bot - 2)],
            fill=GOLD, width=4)
    dy = (thigh_bot + knee_y) / 2 + 18
    dr.polygon([(cx + knee_dx // 2, dy - 17), (cx + 13 + knee_dx // 2, dy),
                (cx + knee_dx // 2, dy + 17), (cx - 13 + knee_dx // 2, dy)],
               outline=GOLD, width=3)
    # foot: ankle to toe, heel
    toe_x = cx + toe_dir * (w2 + 14)
    dr.polygon([(cx - w2 + 8, foot_y - 26), (cx + w2 - 8, foot_y - 26),
                (toe_x if toe_dir else cx + w2 - 4, foot_y - 6),
                (toe_x if toe_dir else cx + w2 - 4, foot_y),
                (cx - w2 + 6, foot_y)], fill=fill)
    dr.line([(cx - w2 + 7, foot_y - 12), (cx + w2 - 7, foot_y - 12)], fill=GOLD, width=3)
    dr.rectangle([cx - w2 + 6, foot_y - 8, cx - w2 + 13, foot_y], fill=BOOT_DK)
    # outline sides
    dr.line([(cx - w2 + 2 + knee_dx, thigh_bot - 8), (cx - w2 + 7, knee_y),
             (cx - w2 + 9, foot_y - 24)], fill=OUTLINE, width=2)
    dr.line([(cx + w2 - 2 + knee_dx, thigh_bot - 8), (cx + w2 - 7, knee_y),
             (cx + w2 - 9, foot_y - 24)], fill=OUTLINE, width=2)
    return np.array(im)

def clean_grey(body, y0=470):
    """Remove blue-grey fragment pixels in leg zone (not skin/gold/boot)."""
    a = body.astype(int); op = body[..., 3] > 0
    grey = op & (YY > y0) & (a[..., 2] >= a[..., 0] + 8) & \
           ((a[...,:3].max(2) - a[...,:3].min(2)) < 55) & (a[..., 2] > 55)
    out = body.copy(); out[grey] = 0
    return out, int(grey.sum())

stats = {}

# ================= IDLE (kept; w skirt/scarf = mirror of e) =================
for d in DIRS:
    if not want("idle"): continue
    for f in range(4):
        if d != "w":
            emit("idle", d, f, None, exact_copy=True)
        else:
            layers = src_layers("idle", "w", f)
            e = src_layers("idle", "e", f)
            layers["scarf"] = e["scarf"][:, ::-1].copy()
            body = layers["body"].copy()
            zone = (XX >= 292) & (YY >= 345) & (YY <= 645)
            body[zone] = 0
            mir = e["body"][:, ::-1]
            m = zone & (mir[..., 3] > 0)
            body[m] = mir[m]
            layers["body"] = body
            emit("idle", d, f, layers)

def idle_layers(d):
    if d == "w":
        layers = src_layers("idle", "w", 0)
        e = src_layers("idle", "e", 0)
        layers["scarf"] = e["scarf"][:, ::-1].copy()
        body = layers["body"].copy()
        zone = (XX >= 292) & (YY >= 345) & (YY <= 645)
        body[zone] = 0
        mir = e["body"][:, ::-1]; m = zone & (mir[..., 3] > 0)
        body[m] = mir[m]; layers["body"] = body
        return layers
    return src_layers("idle", d, 0)

# ================= WALK =================
for d in DIRS:
    if not want("walk"): continue
    for f in range(8):
        layers = src_layers("walk", d, f)
        body, ngrey = clean_grey(layers["body"])
        layers["body"] = body
        if d == "w":  # skirt/scarf consistency with e, same frame
            e = src_layers("walk", "e", f)
            ebody, _ = clean_grey(e["body"])
            layers["scarf"] = e["scarf"][:, ::-1].copy()
            zone = (XX >= 300) & (YY >= 345) & (YY <= 640)
            b = layers["body"].copy(); b[zone] = 0
            mir = ebody[:, ::-1]; m = zone & (mir[..., 3] > 0)
            b[m] = mir[m]; layers["body"] = b
        if d in ("n", "ne", "nw", "se"):
            p = f / 8 * 2 * math.pi
            a, bph = math.sin(p), math.sin(p + math.pi)
            lift_a = 30 * max(0.0, math.sin(p)) ** 1.5
            lift_b = 30 * max(0.0, -math.sin(p)) ** 1.5
            body = layers["body"].copy()
            if d == "n":
                zone = (XX >= 182) & (XX <= 332) & (YY > 472)
                body[zone] = 0
                # far (left) then near (right); alternating lift + sway
                body = draw_boot(body, 210 + a * 9, 478, 736 - lift_b, 58,
                                 toe_dir=0, dark=True, knee_dx=int(bph * 7))
                body = draw_boot(body, 300 + bph * 9, 478, 736 - lift_a, 60,
                                 toe_dir=0, dark=False, knee_dx=int(a * 7))
            elif d in ("ne", "nw"):
                sx = 1 if d == "ne" else -1
                zone = (XX >= 178) & (XX <= 340) & (YY > 468)
                body[zone] = 0
                # far boot back/up, near boot forward/down; stride along facing
                far_cx = 256 - sx * 50 + sx * bph * 15
                near_cx = 256 + sx * 48 + sx * a * 16
                body = draw_boot(body, far_cx, 492, 736 - lift_b, 52,
                                 toe_dir=sx, dark=True, knee_dx=int(sx * bph * 8))
                body = draw_boot(body, near_cx, 478, 736 - lift_a, 60,
                                 toe_dir=sx, dark=False, knee_dx=int(sx * a * 8))
            else:  # se front diagonal
                zone = (XX >= 182) & (XX <= 342) & (YY > 458)
                body[zone] = 0
                far_cx = 206 + bph * 15
                near_cx = 304 + a * 16
                body = draw_boot(body, far_cx, 482, 736 - lift_b, 54,
                                 toe_dir=1, dark=True, knee_dx=int(bph * 8))
                body = draw_boot(body, near_cx, 468, 736 - lift_a, 62,
                                 toe_dir=1, dark=False, knee_dx=int(a * 8))
            # skirt hem points over thigh tops (breaks straight cut)
            im = Image.fromarray(body); dr = ImageDraw.Draw(im)
            sway = int(10 * math.sin(p - 0.9))
            for cxh, ln in ((206 + sway, 62), (256 + sway, 80), (306 + sway, 62)):
                dr.polygon([(cxh - 26, 462), (cxh + 26, 462), (cxh + sway // 2, 462 + ln)],
                           fill=BOOT)
                dr.line([(cxh - 26, 462), (cxh + sway // 2, 462 + ln)],
                        fill=col((67, 45, 94)), width=3)
            body = np.array(im)
            layers["body"] = body
        emit("walk", d, f, layers)

# ================= HURT =================
# elbow, hand(chest clutch), erase hanging forearm box, per direction
CLUTCH = {
    "s":  ((326, 356), (268, 292), (312, 322, 368, 480)),
    "se": ((326, 354), (276, 294), (310, 320, 372, 478)),
    "sw": ((326, 356), (272, 294), (312, 322, 368, 480)),
    "e":  ((262, 362), (290, 300), (278, 330, 312, 478)),
    "w":  ((250, 362), (222, 300), (200, 330, 234, 478)),
    "n":  ((340, 358), (320, 296), (318, 326, 368, 478)),
    "ne": ((362, 356), (338, 296), (340, 324, 392, 478)),
    "nw": ((150, 356), (174, 296), (122, 324, 176, 478)),
}
for d in DIRS:
    if not want("hurt"): continue
    for f in range(4):
        layers = src_layers("hurt", d, f)
        layers["effects"] = np.zeros((H, W, 4), np.uint8)  # flag star gone
        body = layers["body"].copy()
        # blade-arm: steel grey -> black glove shading (luminance mapped)
        a = body.astype(int); op = body[..., 3] > 0
        steel = op & (YY > 195) & (YY < 575) & \
            ((a[...,:3].max(2) - a[...,:3].min(2)) < 70) & (a[..., 2] >= a[..., 0] + 6) & \
            (a[...,:3].mean(2) > 58) & (a[...,:3].mean(2) < 205)
        lum = a[...,:3].mean(2)
        for ch, base_v in enumerate((26, 24, 30)):
            body[..., ch] = np.where(steel,
                np.clip(base_v + (lum - 62) * 0.28, 12, 72), body[..., ch])
        body, _ = clean_grey(body, y0=500)
        # clutch: erase hanging forearm, draw bent forearm + glove to chest
        (ex, ey), (hx, hy), (x0, y0, x1, y1) = CLUTCH[d]
        strength = (0.75, 1.0, 0.92, 0.45)[f]
        hx = int(ex + (hx - ex) * strength)
        hy = int(ey + (hy - ey) * strength) + (26 if f == 3 else 0)
        if f < 3:
            body[y0:y1, x0:x1] = 0
        im = Image.fromarray(body); dr = ImageDraw.Draw(im)
        # forearm (skin) elbow -> wrist, tapered
        wx, wy = int(ex + (hx - ex) * 0.72), int(ey + (hy - ey) * 0.72)
        ang = math.atan2(hy - ey, hx - ex); px, py = -math.sin(ang), math.cos(ang)
        dr.ellipse([ex - 17, ey - 17, ex + 17, ey + 17], fill=SKIN)
        dr.polygon([(ex + px * 17, ey + py * 17), (ex - px * 17, ey - py * 17),
                    (wx - px * 12, wy - py * 12), (wx + px * 12, wy + py * 12)],
                   fill=SKIN)
        dr.line([(ex + px * 17, ey + py * 17), (wx + px * 12, wy + py * 12)],
                fill=OUTLINE, width=3)
        dr.line([(ex - px * 17, ey - py * 17), (wx - px * 12, wy - py * 12)],
                fill=SKIN_SH, width=4)
        # gold cuff + black glove hand clutching chest
        dr.line([(wx + px * 14, wy + py * 14), (wx - px * 14, wy - py * 14)],
                fill=GOLD, width=6)
        dr.polygon([(wx + px * 13, wy + py * 13), (wx - px * 13, wy - py * 13),
                    (hx - px * 15, hy - py * 15), (hx + px * 4, hy + py * 4 - 16),
                    (hx + px * 16, hy + py * 16)], fill=GLOVE)
        dr.ellipse([hx - 17, hy - 20, hx + 17, hy + 16], fill=GLOVE)
        for i in range(3):  # curled fingers
            fx = hx - 11 + i * 11
            dr.arc([fx - 6, hy - 4, fx + 6, hy + 14], 300, 140, fill=GOLD, width=2)
        body = np.array(im)
        layers["body"] = body
        emit("hurt", d, f, layers)

# ================= DEATH =================
FALL = {"s": -1, "se": -1, "e": -1, "ne": -1, "n": -1, "nw": 1, "w": 1, "sw": 1}
for d in DIRS:
    if not want("death"): continue
    sx = FALL[d]
    src = idle_layers(d)
    # f0 stagger: keep cycle22, clean grey
    layers = src_layers("death", d, 0)
    layers["body"], _ = clean_grey(layers["body"], y0=500)
    emit("death", d, 0, layers)
    # ---- f1 buckle: hips drop, torso folds rigidly, knees bend ----
    layers = {}
    hip0 = (256, 400); hip1 = (256 + sx * 14, 448)
    for k in ("body", "core"):
        a = src[k]
        out = np.zeros((H, W, 4), np.uint8)
        shin = affine(a, YY >= 545, (256, 545), 0, (256 + sx * 8, 545))
        thigh = affine(a, (YY >= 340) & (YY < 560), hip0, sx * 9, hip1)
        torso = affine(a, YY < 425, hip0, sx * 12, hip1)
        out = paste_over(out, shin); out = paste_over(out, thigh)
        out = paste_over(out, torso)
        if k == "core" and d in ("n", "ne", "nw"):
            out = affine(out, YY >= 0, (256, 400), 0, (256 - sx * 22, 400))
        layers[k] = out
    a = src["scarf"]; out = np.zeros((H, W, 4), np.uint8)
    tail = affine(a, YY >= 280, hip0, sx * 8, (hip1[0] - sx * 16, hip1[1] + 14))
    neck = affine(a, YY < 340, hip0, sx * 12, hip1)
    out = paste_over(out, tail); out = paste_over(out, neck)
    layers["scarf"] = out
    layers["halo"] = affine(src["halo"], YY >= 0, (256, 45), sx * 14,
                             (256 + sx * 66, 118))
    layers["weapon"] = np.zeros((H, W, 4), np.uint8)
    eff = np.zeros((H, W, 4), np.uint8)
    im = Image.fromarray(eff); dr = ImageDraw.Draw(im)
    di = DIRS.index(d); dr.ellipse([146 + di * 4, 715 + di, 356 + di * 4, 736], fill=col((34, 34, 44)))
    layers["effects"] = np.array(im)
    emit("death", d, 1, layers, fit=True)
    # ---- f2 side collapse: torso diagonal to ground, legs folded ----
    layers = {}
    hip = (256 - sx * 68, 578)
    ang_t = sx * 47
    knee0 = (256, 545)
    knee = rot_pt(knee0, hip0, sx * 19, hip)
    for k in ("body", "core"):
        a = src[k]; out = np.zeros((H, W, 4), np.uint8)
        shin = affine(a, YY >= 530, knee0, sx * -58, knee)
        thigh = affine(a, (YY >= 340) & (YY < 560), hip0, sx * 19, hip)
        torso = affine(a, YY < 425, hip0, ang_t, hip)
        out = paste_over(out, shin); out = paste_over(out, thigh)
        out = paste_over(out, torso)
        layers[k] = out
    a = src["scarf"]; out = np.zeros((H, W, 4), np.uint8)
    neck_pt = rot_pt((256, 200), hip0, ang_t, hip)
    tail = affine(a, YY >= 280, hip0, ang_t - sx * 10,
                  (hip[0] - sx * 22, hip[1] + 26))
    neck = affine(a, YY < 340, hip0, ang_t, hip)
    out = paste_over(out, tail); out = paste_over(out, neck)
    layers["scarf"] = out
    head_pt = rot_pt((256, 90), hip0, ang_t, hip)
    layers["halo"] = affine(src["halo"], YY >= 0, (256, 45), sx * 24,
                             (head_pt[0] + sx * 8, min(700, head_pt[1] + 58)))
    layers["weapon"] = np.zeros((H, W, 4), np.uint8)
    eff = np.zeros((H, W, 4), np.uint8)
    im = Image.fromarray(eff); dr = ImageDraw.Draw(im)
    di = DIRS.index(d); dr.ellipse([42 + di * 4, 713 + di, 438 + di * 4, 736], fill=col((34, 34, 44)))
    layers["effects"] = np.array(im)
    emit("death", d, 2, layers, fit=True)
    # ---- f3 prone: keep cycle22, strip vertical smear columns ----
    layers = src_layers("death", d, 3)
    for k in ("body", "scarf", "core"):
        a = layers[k].copy(); op = a[..., 3] > 0
        # smear = long vertical run of near-identical grey/blue-grey
        arr = a.astype(int)
        grey = op & ((arr[...,:3].max(2) - arr[...,:3].min(2)) < 60) & (arr[..., 2] >= arr[..., 0]) \
               & (arr[...,:3].mean(2) > 45) & (YY > 540)
        run = np.zeros((H, W), int)
        for y in range(H):
            run[y] = np.where(grey[y], (run[y - 1] + 1) if y else 1, 0)
        smear = grey & (run > 24)
        # also whole columns that are >70% smear in lower band
        colfrac = smear[520:].mean(0)
        smear[:, colfrac > 0.35] |= grey[:, colfrac > 0.35]
        a[smear] = 0
        layers[k] = a
    layers["body"], _ = clean_grey(layers["body"], y0=600)
    emit("death", d, 3, layers)

print("built cycle23-a")
