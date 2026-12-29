#!/usr/bin/env python3
"""Elyra cycle21: fix halo interior, attack grip/hand pose, hurt seam,
true separate layers, idle/walk sequence, dark-bg separation.
Source: cycle20 composites (idle/walk). Attack/hurt rebuilt from idle f0
per dir (cycle20 attack had daggers baked into body; hurt slab baked).
No Pixel Snapper. Candidate only."""
import json, os, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle20")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}

pal20 = json.load(open(os.path.join(SRC, "palette_cycle20.json")))["colours"]
EXTRA = ["#8b93a8", "#6b7288", "#b8bcc4", "#7d828c", "#cfe8ff", "#9fd4ff",
         "#17171c", "#2e2e36", "#d8b25a", "#f4e3ae", "#ffffff", "#e8ecf2"]
DROP = ["#2c60a8","#a8d6f4","#f5faff","#956cbb","#60a0d8","#110731",
        "#1a3468","#7b46ae","#915b6b","#2a3a5c","#d6a44a","#c4903e"]  # reds kept (eyes)
PAL = [c for c in pal20 if c not in DROP] + [c for c in EXTRA if c not in pal20]
assert len(PAL) == 128, len(PAL)
PALRGB = np.array([[int(c[i:i+2], 16) for i in (1, 3, 5)] for c in PAL], np.int32)
json.dump({"count": len(PAL), "colours": PAL},
          open(os.path.join(ROOT, "palette_cycle21.json"), "w"), indent=1)

def C(hexs): return tuple(int(hexs[i:i+2], 16) for i in (1, 3, 5)) + (255,)
RIM, RIM2 = C("#8b93a8"), C("#6b7288")
SILVER, SILVERD = C("#b8bcc4"), C("#7d828c")
SEAMPALE, SEAMBLUE = C("#cfe8ff"), C("#9fd4ff")  # not validator-blue (B-G<=25)
GLOVE, GLOVEL = C("#17171c"), C("#2e2e36")
GOLD, GOLDL = C("#d8b25a"), C("#f4e3ae")
CRYS, CRYSD = C("#ffffff"), C("#e8ecf2")
SKIN, SKIND = C("#e8c39a"), C("#c79a72")  # snapped below if off-palette
OUTLINE = C("#080809")
YY, XX = np.mgrid[0:768, 0:512]

_snap_cache = {}
def snap(a):
    op = a[..., 3] > 0
    out = np.zeros_like(a)
    if not op.any(): return out
    px = a[op][:, :3]
    uniq, inv = np.unique(px, axis=0, return_inverse=True)
    mapped = np.empty_like(uniq)
    for i, c in enumerate(uniq):
        key = (int(c[0])>>2, int(c[1])>>2, int(c[2])>>2)
        if key not in _snap_cache:
            d = ((PALRGB - np.array(c, np.int32)) ** 2).sum(1)
            _snap_cache[key] = PALRGB[d.argmin()].astype(np.uint8)
        mapped[i] = _snap_cache[key]
    out[op, :3] = mapped[inv]; out[op, 3] = 255
    return out

def load(p): return np.array(Image.open(p).convert("RGBA"))
def save(a, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    Image.fromarray(a).save(p, compress_level=1)

def cell(a):
    f = a.astype(np.float32).reshape(384, 2, 256, 2, 4)
    al = f[..., 3]; wsum = al.sum(axis=(1, 3))
    rgb = (f[..., :3] * al[..., None]).sum(axis=(1, 3)) / np.maximum(wsum, 1)[..., None]
    c = np.zeros((384, 256, 4), np.uint8)
    c[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    c[..., 3] = np.where(wsum / 4 >= 128, 255, 0).astype(np.uint8)
    return snap(c)

# ---------- geometry helpers ----------
def warp(a, dy_top=0.0, dx_top=0.0, scarf_dx=0.0):
    """Smooth upper-body offset, feet fixed. dy_top<0 = rise/bob."""
    h, w = a.shape[:2]
    yy, xx = YY.astype(np.float32), XX.astype(np.float32)
    t = np.clip((520 - yy) / 520, 0, 1) ** 1.5          # 1 at top, 0 at feet
    src_y = yy - dy_top * t
    src_x = xx - dx_top * t
    if scarf_dx:
        r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
        pur = (a[..., 3] > 0) & (b > r + 15) & (r > g) & (yy > 240)
        # shift only where source is purple: approximate by column offset band
        src_x = src_x - scarf_dx * np.clip((yy - 240) / 300, 0, 1) * (xx > 256)
    yi = np.clip(np.round(src_y), 0, h - 1).astype(int)
    xi = np.clip(np.round(src_x), 0, w - 1).astype(int)
    out = a[yi, xi]
    out[(src_y < 0) | (src_y > h - 1) | (src_x < 0) | (src_x > w - 1)] = 0
    return out

def shear(a, top_dx):
    return warp(a, dx_top=top_dx)

def crouch(a, amt):
    """Scale vertically about feet line y=736 by (1-amt), amt~0.03."""
    h, w = a.shape[:2]
    yy, xx = YY.astype(np.float32), XX.astype(np.float32)
    src_y = 736 - (736 - yy) / (1 - amt)
    yi = np.clip(np.round(src_y), 0, h - 1).astype(int)
    out = a[yi, xx.astype(int)]
    out[(src_y < 0) | (src_y > h - 1)] = 0
    return out

# ---------- halo ----------
def strip_halo(a):
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    gold = (a[..., 3] > 0) & (r > 130) & (g > 80) & (r > b + 50)
    gold[150:] = False
    lab, n = ndimage.label(gold)
    kill = np.zeros(gold.shape, bool)
    for i in range(1, n + 1):
        ys, _ = np.where(lab == i)
        if len(ys) and ys.min() < 62:
            kill |= lab == i
    dil = ndimage.binary_dilation(kill, iterations=1)
    dark = (a[..., :3].max(2) < 90) & (a[..., 3] > 0)
    out = a.copy(); out[(kill | (dil & dark)) & (YY < 110)] = 0
    # inpaint the killed band where it cut through hair (reconnect cap):
    # fill transparent gaps enclosed by opaque above+below, y<140
    op = out[..., 3] > 0
    for x in range(512):
        ys = np.where(op[:140, x])[0]
        if len(ys) < 2: continue
        y = ys.min()
        while y < ys.max():
            if op[y, x]: y += 1; continue
            y0 = y
            while y < ys.max() and not op[y, x]: y += 1
            # only short gaps under light hair (not streaks from remnants)
            if y - y0 <= 16 and y0 > 0 and out[y0 - 1, x, :3].max() > 140:
                for yy in range(y0, y):
                    out[yy, x] = out[y0 - 1, x]; op[yy, x] = True
    return out

def head_cx(a):
    op = a[..., 3] > 0
    band = op.copy(); band[190:] = False
    ys, xs = np.where(band)
    return float(xs.mean()), int(ys.min())

def halo_layer(a, d, dy=0):
    """Clean thin gold ellipse ring; interior fully transparent."""
    cx, hair_top = head_cx(a)
    rx = {"s": 60, "se": 54, "e": 58, "ne": 54, "n": 58, "nw": 54, "w": 58, "sw": 54}[d]
    ry = 12
    cy = max(28, hair_top + 4) + dy  # ring over hair top; interior unfilled
    tilt = {"e": -4, "w": 4, "se": -2, "sw": 2, "ne": -2, "nw": 2}.get(d, 0)
    lay = np.zeros_like(a)
    img = Image.fromarray(lay); dr = ImageDraw.Draw(img)
    for wdt, col in [(5, C("#8a6420")), (3, GOLD), (1, GOLDL)]:
        pts = []
        for t in np.linspace(0, 2 * math.pi, 140):
            x = cx + rx * math.cos(t)
            y = cy + ry * math.sin(t) + tilt * math.cos(t)
            pts.append((x, y))
        dr.line(pts + [pts[0]], fill=col, width=wdt, joint="curve")
    return np.array(img), (cx, cy, rx, ry)

# ---------- layer split ----------
def split_layers(a, d):
    """a: halo-stripped composite. Returns body/scarf/core masks+layers.
    Scarf = ALL purple (scarf+lining); core = validator-blue, back only."""
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    op = a[..., 3] > 0
    pur = op & (b > r + 14) & (r > g) & (b > 50)
    # keep sizable purple components (drop stray violet shading specks)
    lab, n = ndimage.label(pur)
    scarf_m = np.zeros_like(pur)
    for i in range(1, n + 1):
        m = lab == i
        if m.sum() >= 60: scarf_m |= m
    scarf_m |= pur & ndimage.binary_dilation(scarf_m, iterations=2)
    blue = op & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)
    core_m = np.zeros_like(blue)
    if d in BACK:
        lab2, n2 = ndimage.label(blue)
        for i in range(1, n2 + 1):
            m = lab2 == i
            ys = np.where(m)[0]
            if m.sum() >= 25 and ys.max() < 470: core_m |= m
    body = a.copy()
    if d not in BACK and blue.any():  # front/side blue -> violet (spine back only)
        body[blue] = C("#3d1e6b")
    # underpaint body beneath scarf/core with nearest body colour (offset-safe)
    hole = scarf_m | core_m
    if hole.any():
        solid = op & ~hole
        span = np.zeros_like(solid)
        for y in range(768):
            xs = np.where(solid[y])[0]
            if len(xs) > 40: span[y, xs.min():xs.max()] = True
        hole = hole & span
        body[scarf_m | core_m] = 0   # scarf/core px live only in their layers
        body[hole] = C("#211e24")  # flat dress-shadow underpaint inside torso
    def layer(mask):
        l = np.zeros_like(a); l[mask] = a[mask]; return l
    return body, layer(scarf_m), layer(core_m), scarf_m, core_m

def rim_light(layers, comp_op):
    """Cool rim on dark silhouette edges (left/top) for dark-bg separation.
    Applied inside each layer so layer ownership is preserved."""
    er = comp_op.copy()
    for _ in range(2):
        e = er.copy(); e[1:] &= er[:-1]; e[:-1] &= er[1:]; e[:,1:] &= er[:,:-1]; e[:,:-1] &= er[:,1:]; er = e
    edge = comp_op & ~er
    # left/top-facing: transparent neighbour to left or above
    transp = ~comp_op
    facing = np.zeros_like(comp_op)
    facing[:, 1:] |= transp[:, :-1]; facing[1:, :] |= transp[:-1, :]
    facing[:, :-1] |= transp[:, 1:]   # right edge too, weaker colour below
    for name in ("body", "scarf"):
        lay = layers[name]
        dark = (lay[..., 3] > 0) & (lay[..., :3].max(2) < 95)
        m = dark & edge & facing
        lay[m] = RIM
        dil = m.copy(); dil[1:] |= m[:-1]; dil[:-1] |= m[1:]; dil[:,1:] |= m[:,:-1]; dil[:,:-1] |= m[:,1:]
        inner = dark & dil & ~m & comp_op
        lay[inner] = RIM2 if name == "body" else lay[inner]
        layers[name] = lay
    return layers

# ---------- attack: arms, fists, daggers ----------
def body_cx_w(a):
    op = a[..., 3] > 0; band = op.copy(); band[:200] = False; band[520:] = False
    ys, xs = np.where(band)
    return float(np.median(xs)), float(xs.max() - xs.min())

def erase_gloves(a, d):
    """Erase original gloves (outer dark, below elbow); refill skirt rows
    behind them. Original upper arms stay (natural shading)."""
    cx, w = body_cx_w(a)
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    pur = (b > r + 12) & (r > g + 3) & (b > 48)
    dark = (a[..., :3].max(2) < 85) & (a[..., 3] > 0)
    zone = dark & ~pur & (YY > 352) & (YY < 512) & (np.abs(XX - cx) > (58 if d in ("e","w") else 90))
    out = a.copy(); out[zone] = 0
    # refill interior row gaps (skirt behind glove) with dress black
    for y in range(400, 640):
        xs = np.where(out[y, :, 3] > 0)[0]
        if len(xs) < 40: continue
        gap = np.zeros(512, bool); gap[xs.min():xs.max()] = True
        fill = gap & (out[y, :, 3] == 0) & zone[y]
        out[y, fill] = C("#151222")
    return out, cx

def tapered(dr, p0, p1, w0, w1, col, outline=True):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    v = p1 - p0; L = max(np.hypot(*v), 1); n = np.array([-v[1], v[0]]) / L
    for extra, c in [(5, OUTLINE), (0, col)] if outline else [(0, col)]:
        pts = [tuple(p0 + n * (w0 + extra) / 2), tuple(p1 + n * (w1 + extra) / 2),
               tuple(p1 - n * (w1 + extra) / 2), tuple(p0 - n * (w0 + extra) / 2)]
        dr.polygon(pts, fill=c)
    dr.ellipse([p1[0] - w1/2, p1[1] - w1/2, p1[0] + w1/2, p1[1] + w1/2], fill=col)

def draw_arm_fist(body, elbow, fist, fist_angle):
    """Glove forearm elbow->fist on BODY; fist wraps grip (weapon grip
    masked under fist). Returns fist mask."""
    img = Image.fromarray(body); dr = ImageDraw.Draw(img)
    tapered(dr, elbow, fist, 27, 31, GLOVE)
    e, f = np.array(elbow, float), np.array(fist, float)
    v = f - e; L = max(np.hypot(*v), 1); n = np.array([-v[1], v[0]]) / L
    dr.line([tuple(e + n * 8), tuple(f + n * 9)], fill=GLOVEL, width=6)  # shading
    cuff = e + v * 0.06
    tapered(dr, tuple(cuff), tuple(e + v * 0.13), 29, 29, GOLD, outline=False)
    th = math.radians(fist_angle); u = np.array([math.cos(th), math.sin(th)])
    nn = np.array([-u[1], u[0]]); fc = f
    pts = [tuple(fc + u * 19 + nn * 16), tuple(fc + u * 19 - nn * 16),
           tuple(fc - u * 19 - nn * 16), tuple(fc - u * 19 + nn * 16)]
    dr.polygon(pts, fill=GLOVE, outline=OUTLINE, width=3)
    for s_ in (-10, 0, 10):
        dr.line([tuple(fc + u * s_ + nn * 15), tuple(fc + u * s_ - nn * 15)],
                fill=GLOVEL, width=5)
    dr.line([tuple(fc + u * 17 + nn * 16), tuple(fc + u * 17 - nn * 16)],
            fill=GOLD, width=4)
    body[:] = np.array(img)
    mimg = Image.new("L", (512, 768), 0)
    small = [tuple(fc + (np.array(p) - fc) * 0.62) for p in pts]  # grip stubs stay visible
    ImageDraw.Draw(mimg).polygon(small, fill=255)
    return np.array(mimg) > 0

def dagger(weapon, grip, angle_deg, blade=108):
    """Short crystal dagger; grip centre = fist centre. Grip drawn, then
    masked under fist by caller. Blade faceted white, gold guard/pommel."""
    img = Image.fromarray(weapon); dr = ImageDraw.Draw(img)
    th = math.radians(angle_deg); u = np.array([math.cos(th), math.sin(th)])
    n = np.array([-u[1], u[0]]); gc = np.array(grip, float)
    base = gc + u * 26; tip = gc + u * (26 + blade)
    dr.polygon([tuple(base + n * 13), tuple(tip), tuple(base - n * 13)], fill=CRYSD,
               outline=OUTLINE, width=3)
    dr.polygon([tuple(base + n * 13), tuple(tip), tuple(base)], fill=CRYS)  # facet
    mid = base + u * blade * 0.45
    dr.line([tuple(base + n * 4), tuple(mid - n * 3), tuple(tip - u * 14)],
            fill=SEAMPALE, width=3)  # glowing white crack
    g1, g2 = gc + u * 22 + n * 20, gc + u * 22 - n * 20
    dr.line([tuple(g1), tuple(g2)], fill=GOLD, width=7)          # guard
    dr.line([tuple(gc - u * 24), tuple(gc + u * 22)], fill=GLOVEL, width=15)  # grip
    for s in (-16, -5, 6, 17):
        p = gc + u * s
        dr.line([tuple(p + n * 8), tuple(p - n * 8)], fill=GOLD, width=3)
    pom = gc - u * 30
    dr.ellipse([pom[0]-7, pom[1]-7, pom[0]+7, pom[1]+7], fill=GOLD, outline=OUTLINE, width=2)
    weapon[:] = np.array(img)

def slash_arc(weapon, centre, r, a0, a1):
    img = Image.fromarray(weapon); dr = ImageDraw.Draw(img)
    pts = [(centre[0] + r * math.cos(math.radians(t)),
            centre[1] + r * math.sin(math.radians(t)))
           for t in np.linspace(a0, a1, 40)]
    dr.line(pts, fill=SEAMPALE, width=6)
    dr.line(pts, fill=CRYS, width=2)
    weapon[:] = np.array(img)

# pose table: (L fist dx,dy,bladeAng, R fist dx,dy,bladeAng, shear, crouch, arc)
POSES = [
    (-122, 448, 115, 122, 448, 65, 0, 0.0, None),          # ready, blades down-out
    (-112, 292, 222, 112, 292, -42, 0, 0.035, None),       # windup both raised
    (-118, 452, 115, 62, 330, 8, 14, 0.01, ("R", -55, 35)),   # slash R across
    (-62, 330, 172, 118, 452, 65, -14, 0.01, ("L", 145, 235)), # slash L across
    (-38, 448, 38, 38, 448, 142, 0, 0.02, None),           # cross finisher low
    (-118, 458, 108, 118, 458, 72, 0, 0.0, None),          # recover
]

def build_attack(base, d, f):
    ldx, ly, lang, rdx, ry, rang, sh, cr, arc = POSES[f]
    a = shear(base, sh)
    if cr: a = crouch(a, cr)
    a, cx = erase_gloves(a, d)
    squeeze = 0.55 if d in ("e", "w") else 1.0
    _, bw = body_cx_w(a)
    edx = min(94, bw * 0.34) * squeeze
    elbows = {"L": (cx - edx, 340), "R": (cx + edx, 340)}
    fists = {"L": (cx + ldx * squeeze, ly), "R": (cx + rdx * squeeze, ry)}
    angs = {"L": lang, "R": rang}
    weapon = np.zeros_like(a); fist_masks = []
    for side_name in ("L", "R"):
        dagger(weapon, fists[side_name], angs[side_name])
        fist_masks.append(draw_arm_fist(a, elbows[side_name], fists[side_name],
                                        angs[side_name]))
    if arc:
        sname, a0, a1 = arc
        slash_arc(weapon, fists[sname], 132, a0, a1)
    for m in fist_masks:
        weapon[m] = 0
    return a, weapon, fists

# ---------- hurt ----------
def build_hurt(base, d, f):
    leans = [-16, -24, -10, -4]; crouchs = [0.015, 0.045, 0.03, 0.008]
    a = crouch(shear(base, leans[f]), crouchs[f])
    cx, w = body_cx_w(a)
    # damage panel: left torso (viewer-left), offset from spine on back dirs
    px = cx - (46 if d in BACK else 30)
    py = 252
    img = Image.fromarray(a); dr = ImageDraw.Draw(img)
    jag = [(px-30, py), (px+8, py-14), (px+30, py+22), (px+16, py+58),
           (px+28, py+96), (px-6, py+118), (px-32, py+84), (px-20, py+44)]
    dr.polygon(jag, fill=SILVERD, outline=OUTLINE, width=3)
    inner = [(x + (px - x) * 0.22, y + (py + 52 - y) * 0.18) for x, y in jag]
    dr.polygon(inner, fill=SILVER)
    # chassis plate lines + rivets
    dr.line([(px-24, py+34), (px+24, py+26)], fill=SILVERD, width=3)
    dr.line([(px-22, py+78), (px+22, py+70)], fill=SILVERD, width=3)
    for rx_, ry_ in [(px-20, py+12), (px+18, py+16), (px-18, py+100), (px+16, py+96)]:
        dr.ellipse([rx_-4, ry_-4, rx_+4, ry_+4], fill=GOLD, outline=OUTLINE, width=1)
    # glowing seam crack down panel centre (brightest f0, persists f3)
    seam = [(px+2, py-8), (px-6, py+28), (px+6, py+58), (px-4, py+90), (px+2, py+114)]
    dr.line(seam, fill=OUTLINE, width=9)
    dr.line(seam, fill=SEAMPALE, width=5 if f < 2 else 4)
    dr.line(seam, fill=SEAMBLUE, width=2)   # thin blue core, under validator cap
    for bx, by, ex, ey in [(px-4, py+30, px-26, py+44), (px+5, py+60, px+26, py+50),
                           (px-3, py+88, px-24, py+98)]:
        dr.line([(bx, by), (ex, ey)], fill=OUTLINE, width=4)
        dr.line([(bx, by), (ex, ey)], fill=SEAMPALE, width=2)
    # torn dress edge flaps over panel corners
    dr.polygon([(px-32, py+2), (px-8, py-6), (px-24, py+30)], fill=GLOVE)
    dr.polygon([(px+30, py+88), (px+8, py+116), (px+2, py+84)], fill=GLOVE)
    return np.array(img)

# ---------- emit ----------
stats = {}
def emit(state, d, f, comp_base, weapon, halo_dy=0, extra=None):
    a = strip_halo(comp_base)
    lab, n = ndimage.label(a[..., 3] > 0)  # drop remnant specks (<80px)
    for i in range(1, n + 1):
        m = lab == i
        if m.sum() < 80: a[m] = 0
    body, scarf, core, scarf_m, core_m = split_layers(a, d)
    halo, hgeom = halo_layer(a, d, halo_dy)
    layers = {"body": body, "scarf": scarf, "halo": halo, "core": core,
              "weapon": weapon}
    comp_op = (body[..., 3] > 0) | scarf_m | core_m | (weapon[..., 3] > 0) | (halo[..., 3] > 0)
    layers = rim_light(layers, comp_op)
    layers = {k: snap(v) for k, v in layers.items()}
    comp = np.zeros_like(a)
    for k in ("body", "scarf", "core", "weapon", "halo"):
        m = layers[k][..., 3] > 0; comp[m] = layers[k][m]
    base = f"elyra_{state}_{d}_f{f}"
    save(comp, os.path.join(ROOT, state, d, f"{base}_512x768.png"))
    save(cell(comp), os.path.join(ROOT, state, d, f"{base}_256x384.png"))
    for k, lay in layers.items():
        save(lay, os.path.join(ROOT, state, d, "layers", f"{base}_{k}_512x768.png"))
        save(cell(lay), os.path.join(ROOT, state, d, "layers", f"{base}_{k}_256x384.png"))
    # metrics
    cx, cy, rx, ry = hgeom
    yy, xx = YY, XX
    inner = ((xx - cx) / (rx - 13)) ** 2 + ((yy - cy) / max(ry - 10, 4)) ** 2 < 1
    r, g, b = [comp[..., i].astype(int) for i in range(3)]
    op = comp[..., 3] > 0
    pur = op & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)
    blue = op & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)
    ys, xs = np.where(op)
    st = {"bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
          "layer_px": {k: int((v[..., 3] > 0).sum()) for k, v in layers.items()},
          "halo_interior_halo_px": int(((layers["halo"][..., 3] > 0) & inner).sum()),
          "halo_interior_transparent_px": int((~op & inner).sum()),
          "purple_share": round(float(pur.sum() / op.sum()), 4),
          "blue_px": int(blue.sum()),
          "scarf_px_in_body": int(((layers["body"][..., 3] > 0) & scarf_m &
                                   (layers["body"][..., 0].astype(int) > 50)).sum()),
          "rim_px": int(((comp[..., 0] == RIM[0]) & (comp[..., 1] == RIM[1])).sum())}
    if extra: st.update(extra)
    stats[base] = st
    return comp

def src(state, d, f):
    return load(os.path.join(SRC, state, d, f"elyra_{state}_{d}_f{f}_512x768.png"))

empty = np.zeros((768, 512, 4), np.uint8)
def build_dir(d):
    global stats; stats = {}
    idle0 = src("idle", d, 0)
    # idle: 4 distinct frames, feet fixed, bob + scarf sway phase
    for f, (dy, sdx) in enumerate([(0, 0), (-2, 3), (-4, 5), (-1, -4)]):
        a = warp(src("idle", d, min(f, 2)), dy_top=dy, scarf_dx=sdx)
        emit("idle", d, f, a, empty, halo_dy=dy)
    # walk: source order kept (gait verified in checks), halo bob follows head
    for f in range(8):
        emit("walk", d, f, src("walk", d, f), empty)
    for f in range(6):
        body, weapon, fists = build_attack(idle0, d, f)
        emit("attack", d, f, body, weapon,
             extra={"fists": {k: [round(v[0]), round(v[1])] for k, v in fists.items()}})
    for f in range(4):
        emit("hurt", d, f, build_hurt(idle0, d, f), empty)
    return stats
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as p:
        for st in p.map(build_dir, DIRS): stats.update(st)

json.dump(stats, open(os.path.join(ROOT, "build_stats.json"), "w"), indent=1)
print("frames", len(stats))
print("halo interior halo px max", max(s["halo_interior_halo_px"] for s in stats.values()))
print("halo interior transparent min", min(s["halo_interior_transparent_px"] for s in stats.values()))
print("purple share max", max(s["purple_share"] for s in stats.values()))
print("blue front max", max(s["blue_px"] for k, s in stats.items()
                             if k.split("_")[2] not in BACK))
print("rim px min", min(s["rim_px"] for s in stats.values()))
