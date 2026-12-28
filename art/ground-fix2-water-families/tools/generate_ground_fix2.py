#!/usr/bin/env python3
"""Eclipsia ground fix round 2, Maker C: water rework + animated hooks +
owed families (field/graves/shrine/ford/bridge/millrace/cleansed scar).
Candidate only, 0 final. Pure 2D, 512x256 diamond, 256 PPU, hard alpha.
All fields periodic in diamond-lattice (s,t) so tiles tessellate:
  x = 256 + 256(s-t), y = 128(s+t); mask = pixel centres with s,t in [0,1).
Palette law: no pure/near white (Elyra crystals), no purple (corruption),
no red (danger/heraldic), no navy (church). Ground value below actors.
Deterministic seeds. PIL + numpy only.
"""
import json, math, os, hashlib
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 512, 256
ys, xs = np.mgrid[0:H, 0:W]
cx, cy = xs + 0.5, ys + 0.5
_u, _v = (cx - 256) / 256.0, cy / 128.0
S, T = (_u + _v) / 2, (_v - _u) / 2          # diamond lattice coords
MASK = (S >= 0) & (S < 1) & (T >= 0) & (T < 1)
WRAP = [(0, 0), (256, 128), (-256, 128), (256, -128), (-256, -128)]


def rng(seed):
    return np.random.default_rng(seed)


def pnoise(seed, cells_s, cells_t=None):
    """Periodic value noise in (s,t), smoothstep interpolated."""
    cells_t = cells_t or cells_s
    r = rng(seed)
    grid = r.random((cells_t, cells_s))
    fs, ft = S * cells_s, T * cells_t
    is0, it0 = np.floor(fs).astype(int), np.floor(ft).astype(int)
    ps, pt = fs - is0, ft - it0
    ps, pt = ps * ps * (3 - 2 * ps), pt * pt * (3 - 2 * pt)
    g = lambda i, j: grid[j % cells_t, i % cells_s]
    return ((g(is0, it0) * (1 - ps) + g(is0 + 1, it0) * ps) * (1 - pt)
            + (g(is0, it0 + 1) * (1 - ps) + g(is0 + 1, it0 + 1) * ps) * pt)


def fbm(seed, base=3, octaves=3):
    out, amp, tot = 0, 1.0, 0.0
    for o in range(octaves):
        out = out + amp * pnoise(seed + o * 131, base * (2 ** o))
        tot += amp; amp *= 0.55
    return out / tot


def blocks(seed, cells):
    """Blocky cluster noise (pixel-art clumps), periodic."""
    r = rng(seed)
    grid = r.random((cells, cells))
    return grid[(T * cells).astype(int) % cells, (S * cells).astype(int) % cells]


def qmask(field, frac):
    """Top-frac mask by quantile: equalises variant coverage (anti-checker)."""
    return field >= np.quantile(field[MASK], 1 - frac)


def band(field, stops):
    """Posterize field into palette stops [(threshold, rgb), ...] ascending."""
    img = np.zeros((H, W, 3), np.uint8)
    img[:] = stops[0][1]
    for th, col in stops[1:]:
        img[field >= th] = col
    return img


def speckle(img, seed, cells, thresh, col, also=None):
    m = blocks(seed, cells) > thresh
    if also is not None:
        m &= also
    img[m & MASK] = col
    return img


def to_img(rgb, alpha_mask=None):
    a = np.where(MASK if alpha_mask is None else alpha_mask, 255, 0).astype(np.uint8)
    return Image.fromarray(np.dstack([rgb, a]).astype(np.uint8), "RGBA")


def st_to_xy(s, t):
    return 256 + 256 * (s - t), 128 * (s + t)


class Canvas:
    """Draw on RGB array with periodic wrap so marks continue into neighbours."""
    def __init__(self, rgb):
        self.im = Image.fromarray(rgb.copy(), "RGB")
        self.d = ImageDraw.Draw(self.im)

    def _each(self, fn):
        for dx, dy in WRAP:
            fn(dx, dy)

    def disc_st(self, s, t, r, col):
        x, y = st_to_xy(s, t)
        self._each(lambda dx, dy: self.d.ellipse(
            [x + dx - r, y + dy - r * 0.62, x + dx + r, y + dy + r * 0.62], fill=col))

    def dash_st(self, s0, t0, length, width, col, along="s"):
        """Short broken flow/wear dash along s (or t). length in lattice units."""
        n = max(3, int(length * 220))
        for i in range(n + 1):
            f = i / n
            taper = math.sin(math.pi * min(1, max(0, f))) ** 0.5
            r = max(0.8, width * (0.35 + 0.65 * taper))
            if along == "s":
                self.disc_st(s0 + length * f, t0, r, col)
            else:
                self.disc_st(s0, t0 + length * f, r, col)

    def stroke_xy(self, x, y, dx, dy, width, col):
        self._each(lambda ox, oy: self.d.line(
            [x + ox, y + oy, x + ox + dx, y + oy + dy], fill=col, width=width))

    def stone_st(self, s, t, r, col, hi, dark):
        x, y = st_to_xy(s, t)
        def one(dx, dy):
            self.d.ellipse([x+dx-r, y+dy-r*0.6, x+dx+r, y+dy+r*0.6], fill=col)
            self.d.ellipse([x+dx-r*0.55, y+dy-r*0.42, x+dx+r*0.1, y+dy-r*0.08], fill=hi)
            self.d.arc([x+dx-r, y+dy-r*0.6, x+dx+r, y+dy+r*0.6], 20, 160, fill=dark, width=1)
        self._each(one)

    def finish(self):
        return np.array(self.im)


# ---------------------------------------------------------------- palettes
DEEP = [(0, (38, 78, 84)), (0.38, (44, 90, 96)), (0.62, (50, 100, 104)), (0.82, (56, 108, 110))]
DEEP_FLOW, DEEP_DARK, DEEP_SPARK = (86, 128, 126), (32, 66, 72), (108, 144, 138)
SHAL = [(0, (64, 106, 102)), (0.4, (76, 122, 116)), (0.68, (90, 138, 128)), (0.86, (102, 150, 138))]
SHAL_FLOW, SHAL_BED = (112, 152, 142), (102, 92, 68)
MARSH_W = [(0, (56, 96, 94)), (0.55, (66, 110, 104)), (0.85, (78, 124, 114))]
SILT = [(0, (104, 84, 60)), (0.35, (120, 98, 70)), (0.62, (132, 110, 80)), (0.85, (142, 120, 88))]
REED, REED_L, REED_HEAD = (48, 86, 52), (68, 108, 62), (136, 116, 82)
FOAM, FOAM_D = (148, 172, 162), (120, 146, 136)   # muted, never white


def flow_dashes(cv, seed, count, col, dark, phase=0.0, along="s",
                len_rng=(0.04, 0.11), width=2.1):
    """Broken short flow marks: staggered rows, gaps longer than dashes.
    No full-length lines by construction (max dash 0.16 of tile)."""
    r = rng(seed)
    rows = np.linspace(0.08, 0.92, 6) + r.uniform(-0.03, 0.03, 6)
    for ri, t0 in enumerate(rows):
        s = r.uniform(0, 0.25) + phase + (0.13 if ri % 2 else 0.0)
        while s < 1.05:
            ln = r.uniform(*len_rng)
            c = dark if r.random() < 0.38 else col
            if along == "s":
                cv.dash_st(s % 1.0, float(t0), ln, width * r.uniform(0.7, 1.15), c, "s")
            else:
                cv.dash_st(float(t0), s % 1.0, ln, width * r.uniform(0.7, 1.15), c, "t")
            s += ln + r.uniform(0.16, 0.38)          # gap > dash, always
    # rare tiny sparkles, 2-4 px, muted
    for _ in range(14):
        cv.disc_st(r.random(), r.random(), r.uniform(1.0, 2.0),
                   DEEP_SPARK if col == DEEP_FLOW else SHAL_FLOW)


def reeds(cv, seed, density_field, count=90, h_rng=(13, 30)):
    r = rng(seed); placed = 0; tries = 0
    while placed < count and tries < count * 30:
        tries += 1
        s, t = r.random(), r.random()
        x, y = st_to_xy(s, t)
        xi, yi = int(x) % W, int(y) % H
        if not MASK[yi, xi] or r.random() > density_field[yi, xi]:
            continue
        for k in range(r.integers(2, 5)):            # clump, not single stipple
            bx = x + r.uniform(-7, 7); by = y + r.uniform(-3, 3)
            h = r.uniform(*h_rng); lean = r.uniform(-4, 5)
            cv.stroke_xy(bx, by, lean, -h, 2, REED if k % 2 else REED_L)
            if r.random() < 0.16:
                cv.stroke_xy(bx + lean, by - h, 0, -5, 3, REED_HEAD)
        placed += 1


# ---------------------------------------------------------------- water
def water_deep(seed, phase=0.0):
    img = band(fbm((seed // 100) * 100, 3), DEEP)
    img = speckle(img, (seed // 100) * 100 + 7, 128, 0.94, (48, 96, 100))
    cv = Canvas(img)
    flow_dashes(cv, seed + 11, 0, DEEP_FLOW, DEEP_DARK, phase=phase)
    return cv.finish()


def water_shallow(seed, phase=0.0):
    img = band(fbm((seed // 100) * 100, 3), SHAL)
    bed = qmask(fbm((seed // 100) * 100 + 21, 2), 0.16)                   # silt bed showing through
    img[bed & MASK] = SHAL_BED
    img[(fbm(seed + 22, 4) > 0.72) & bed & MASK] = (96, 84, 60)
    cv = Canvas(img)
    r = rng(seed + 23)
    for _ in range(18):                              # bed pebbles, quiet
        cv.stone_st(r.random(), r.random(), r.uniform(2.5, 5),
                    (104, 100, 88), (126, 122, 106), (72, 70, 60))
    flow_dashes(cv, seed + 11, 0, SHAL_FLOW, (58, 98, 96), phase=phase,
                len_rng=(0.04, 0.12), width=2.2)
    return cv.finish()


def marsh(seed, phase=0.0):
    """De-checkered: one large irregular pool field, mud islands, reed
    habitat by moisture; no straight foam, no equal patches."""
    moist = fbm((seed // 100) * 100, 2) * 0.72 + fbm((seed // 100) * 100 + 31, 5) * 0.28
    q = lambda f: float(np.quantile(moist[MASK], f))
    img = band(moist, [(0, (78, 66, 48)), (q(0.24), (88, 74, 54)),
                       (q(0.40), (72, 90, 62)), (q(0.50), (62, 104, 100)),
                       (q(0.82), (72, 116, 108))])
    wet = (moist > q(0.38)) & (moist < q(0.52))
    img[wet & MASK] = (60, 66, 50)                   # wet fringe, not a border line
    img = speckle(img, seed + 5, 80, 0.94, (88, 74, 52))
    cv = Canvas(img)
    r = rng(seed + 41)
    # broken foam flecks only where pool meets mud, short arcs
    edge = np.abs(moist - q(0.50)) < 0.02
    ys_e, xs_e = np.where(edge & MASK)
    for i in r.choice(len(ys_e), size=min(55, len(ys_e)), replace=False):
        if r.random() < 0.55:
            cv.disc_st(S[ys_e[i], xs_e[i]], T[ys_e[i], xs_e[i]],
                       r.uniform(1.2, 2.6), FOAM_D)
    # still-water ripple arcs (broken, phase expands for anim)
    for k in range(5):
        s0, t0 = r.random(), r.random()
        rad = 0.05 + 0.035 * ((k + phase * 4) % 4) / 3
        for a in np.linspace(0.2, 2.4, 16):
            if (a * 7 + k) % 3 < 1.6:                # gaps in the arc
                cv.disc_st(s0 + rad * math.cos(a), t0 + rad * 0.62 * math.sin(a),
                           1.3, (92, 132, 124))
    dens = np.clip((moist - 0.36) * 2.4, 0.03, 0.95)
    reeds(cv, seed + 51, dens, count=64)
    return cv.finish()


def silt(seed, wet=0.0):
    f = fbm((seed // 100) * 100, 3)
    img = band(f, SILT)
    damp = qmask(fbm(seed + 61, 2), 0.20 + wet * 0.16)   # damp patches, causal low ground
    img[damp & MASK] = (98, 80, 58)
    img[(fbm(seed + 62, 5) > 0.7) & damp & MASK] = (86, 68, 50)
    # ripple ridges: broken short arcs, never ruled lines
    cv = Canvas(img); r = rng(seed + 63)
    for _ in range(26):
        cv.dash_st(r.random(), r.random(), r.uniform(0.03, 0.08), 1.4,
                   (146, 122, 90) if r.random() < 0.5 else (108, 88, 64), "s")
    for _ in range(70):
        cv.stone_st(r.random(), r.random(), r.uniform(2, 4.5),
                    (118, 110, 96), (140, 132, 114), (82, 76, 64))
    dens = np.where(damp, 0.5, 0.05)
    reeds(cv, seed + 64, dens, count=16, h_rng=(9, 18))
    return cv.finish()


def foam_decal(edge, seed, phase=0.0):
    """Transparent broken foam clusters along one render edge.
    edge e=NE (t~0), n=NW (s~0), s=SE (t~1), w=SW (s~1): neighbour-dir naming
    matches GroundField (east neighbour shares NE edge, etc.)."""
    rgb = np.zeros((H, W, 3), np.uint8)
    cv = Canvas(rgb); r = rng(seed)
    pos = r.uniform(0, 0.18) + phase * 0.05
    while pos < 1.0:
        seg = r.uniform(0.09, 0.22)                  # cluster length
        inset = r.uniform(0.025, 0.075)
        n = int(seg * 260)
        for i in range(n):
            f = i / max(1, n - 1)
            wob = 0.018 * math.sin(f * 9 + seed) + r.uniform(-0.008, 0.008)
            along, inn = pos + seg * f, inset + wob
            # density tapers at cluster ends; holes inside cluster
            if r.random() > 0.45 + 0.55 * math.sin(math.pi * f):
                continue
            s, t = {"e": (along, inn), "n": (inn, along),
                    "s": (along, 1 - inn), "w": (1 - inn, along)}[edge]
            cv.disc_st(s % 1, t % 1, r.uniform(2.2, 4.8),
                       FOAM if r.random() < 0.6 else FOAM_D)
        pos += seg + r.uniform(0.10, 0.26)           # gap > cluster
    out = cv.finish()
    alpha = (out.sum(axis=2) > 0) & MASK
    return out, alpha


# ---------------------------------------------------------------- families
def field(seed, mode="crop", axis="s"):
    """Furrows along axis; crop rows on ridges / fallow / stubble."""
    along, across = (S, T) if axis == "s" else (T, S)
    wob = 0.05 * (fbm(seed, 2) - 0.5)
    ph = (across * 6 + wob) % 1.0                    # 6 ridges per tile
    ridge = np.sin(ph * 2 * math.pi) * 0.5 + 0.5
    img = band(ridge * 0.8 + fbm(seed + 71, 4) * 0.2,
               [(0, (70, 54, 38)), (0.35, (86, 66, 46)),
                (0.62, (102, 80, 54)), (0.85, (114, 92, 62))])
    cv = Canvas(img); r = rng(seed + 72)
    for _ in range(90):                              # clods
        cv.disc_st(r.random(), r.random(), r.uniform(1.6, 3.4),
                   (96, 74, 50) if r.random() < 0.5 else (78, 60, 42))
    crest = ridge > 0.82
    if mode == "crop":
        # sprout tufts on crests, staggered, gaps where crop failed
        fail = fbm(seed + 73, 2)
        ys_c, xs_c = np.where(crest & MASK & (fail > 0.34))
        for i in r.choice(len(ys_c), size=min(340, len(ys_c)), replace=False):
            x, y = xs_c[i], ys_c[i]
            h = r.uniform(7, 15)
            cv.stroke_xy(x, y, r.uniform(-3, 3), -h, 2,
                         (62, 104, 56) if r.random() < 0.6 else (80, 122, 66))
            cv.stroke_xy(x, y, r.uniform(-5, 5), -h * 0.7, 2, (54, 94, 50))
    elif mode == "stubble":
        ys_c, xs_c = np.where(crest & MASK)
        for i in r.choice(len(ys_c), size=min(420, len(ys_c)), replace=False):
            cv.stroke_xy(xs_c[i], ys_c[i], r.uniform(-2, 2), -r.uniform(4, 8), 2,
                         (152, 130, 86) if r.random() < 0.6 else (134, 112, 72))
        img2 = cv.finish()
        img2[(fbm(seed + 74, 3) > 0.7) & MASK] = (96, 104, 62)  # weed reclaim
        return img2
    else:  # fallow: sparse weeds in troughs
        dens = np.where(ridge < 0.3, 0.35, 0.05)
        reeds(cv, seed + 75, dens, count=20, h_rng=(6, 12))
    return cv.finish()


def field_headland(seed):
    """Turning strip: crosswise worn packed earth, furrow ends, straw."""
    img = band(fbm(seed, 3), [(0, (96, 76, 54)), (0.5, (110, 88, 62)),
                              (0.8, (122, 100, 70))])
    cv = Canvas(img); r = rng(seed + 76)
    for k in range(6):                               # furrow mouths along t
        t0 = (k + 0.5) / 6
        cv.dash_st(0.02, t0, 0.16, 5.5, (80, 62, 44), "s")
        cv.dash_st(0.82, t0, 0.16, 5.5, (80, 62, 44), "s")
    for _ in range(120):                             # straw scatter
        cv.dash_st(r.random(), r.random(), r.uniform(0.015, 0.04), 1.3,
                   (154, 132, 88), "s" if r.random() < 0.7 else "t")
    for _ in range(24):                              # cart wear
        cv.dash_st(r.random(), r.choice([0.3, 0.7]) + r.uniform(-0.03, 0.03),
                   r.uniform(0.08, 0.2), 3.2, (88, 70, 50), "s")
    return cv.finish()


def graves(seed, density=1.0):
    """Ground only (headstones are props): mound rows, sunken graves,
    moss, flush stones, worn path between rows."""
    img = band(fbm(seed, 3), [(0, (46, 72, 42)), (0.45, (54, 84, 48)),
                              (0.75, (64, 96, 54)), (0.92, (72, 104, 60))])
    cv = Canvas(img); r = rng(seed + 81)
    rows = [0.18, 0.5, 0.82]
    for ri, t0 in enumerate(rows):
        s = 0.06 + (0.16 if ri % 2 else 0)
        while s < 0.92:
            if r.random() < 0.82 * density:
                sunken = r.random() < 0.3
                col = (44, 68, 40) if sunken else (70, 102, 56)
                hi = (54, 82, 46) if sunken else (84, 118, 66)
                for f in np.linspace(0, 1, 22):      # elongated mound along s
                    rr = 13 * math.sin(math.pi * (0.12 + 0.76 * f)) ** 0.7
                    cv.disc_st(s + 0.20 * f, t0 + r.uniform(-0.004, 0.004), rr, col)
                for f in np.linspace(0.15, 0.85, 14):
                    cv.disc_st(s + 0.20 * f, t0 - 0.028, 6.5, hi)
                if r.random() < 0.7:                 # flush foot stone
                    cv.stone_st(s + 0.225, t0, r.uniform(5, 8),
                                (112, 110, 100), (134, 132, 120), (78, 78, 70))
                if r.random() < 0.4:                 # bare earth patch
                    cv.disc_st(s + r.uniform(0.04, 0.16), t0, r.uniform(6, 11),
                               (88, 70, 50))
            s += 0.34
    for t0 in (0.34, 0.66):                          # worn paths between rows
        for _ in range(16):
            cv.dash_st(r.random(), t0 + r.uniform(-0.02, 0.02),
                       r.uniform(0.06, 0.16), 4.2, (92, 84, 58), "s")
    dens = np.full((H, W), 0.16)
    reeds(cv, seed + 82, dens, count=26, h_rng=(6, 13))   # grass tufts
    return cv.finish()


def shrine_ground(seed, worn=0.0):
    """Packed apron, flush slab ring, ash patch, offering stones, moss."""
    img = band(fbm(seed, 3), [(0, (98, 80, 58)), (0.5, (112, 92, 66)),
                              (0.82, (124, 104, 76))])
    cv = Canvas(img); r = rng(seed + 83)
    # slab ring (flush paving) around centre
    for k in range(10):
        a = k / 10 * 2 * math.pi + r.uniform(-0.06, 0.06)
        s, t = 0.5 + 0.30 * math.cos(a), 0.5 + 0.30 * math.sin(a)
        cv.stone_st(s, t, r.uniform(17, 23), (124, 118, 104),
                    (142, 136, 120), (88, 84, 74))
    cv.disc_st(0.5, 0.5, 34, (104, 86, 62))          # worn centre
    cv.disc_st(0.5, 0.5, 20, (96, 78, 56))
    for _ in range(40):                              # ash + wax flecks (muted)
        a, rad = r.random() * 6.28, r.random() * 0.09
        cv.disc_st(0.5 + rad * math.cos(a), 0.5 + rad * math.sin(a),
                   r.uniform(1.4, 3), (132, 128, 118) if r.random() < 0.7
                   else (164, 148, 110))
    for _ in range(26):                              # offering pebbles on ring
        a = r.random() * 6.28
        cv.stone_st(0.5 + 0.30 * math.cos(a), 0.5 + 0.30 * math.sin(a),
                    r.uniform(2.5, 4.5), (120, 114, 100), (140, 134, 118),
                    (84, 80, 70))
    img2 = cv.finish()
    moss = (fbm(seed + 84, 4) > 0.68)
    img2[moss & MASK] = (70, 98, 60)
    if worn:
        img2[(fbm(seed + 85, 2) > 0.66) & MASK] = (88, 72, 52)
    return img2


def ford_gravel(seed, wet=0.5):
    img = band(fbm((seed // 100) * 100, 3), [(0, (76, 66, 52)), (0.5, (90, 78, 60)),
                              (0.82, (102, 90, 70))])
    sheen = qmask(fbm((seed // 100) * 100 + 91, 2), 0.30 + wet * 0.14)   # shallow water over bar
    img[sheen & MASK] = (70, 108, 104)
    img[(fbm(seed + 92, 5) > 0.72) & sheen & MASK] = (82, 122, 114)
    cv = Canvas(img); r = rng(seed + 93)
    for _ in range(150):
        g = r.integers(96, 140)
        cv.stone_st(r.random(), r.random(), r.uniform(3, 7.5),
                    (g, g - 6, g - 18), (min(168, g + 26), g + 18, g + 4),
                    (64, 58, 48))
    for k in range(5):                               # stepping stones, broken line
        s = 0.14 + k * 0.18 + r.uniform(-0.02, 0.02)
        t = 0.5 + (0.09 if k % 2 else -0.09) + r.uniform(-0.02, 0.02)
        cv.stone_st(s, t, r.uniform(13, 18), (118, 112, 98),
                    (140, 134, 118), (80, 76, 66))
        for a in np.linspace(0, 6.28, 14):           # broken foam collar
            if (a * 5 + k) % 2.4 < 1.3:
                cv.disc_st(s + 0.055 * math.cos(a), t + 0.075 * math.sin(a),
                           1.7, FOAM_D)
    dens = np.where(sheen, 0.22, 0.04)
    reeds(cv, seed + 94, dens, count=14, h_rng=(8, 16))
    return cv.finish()


def cleansed(seed, scar=0.0):
    """Recovery scar: pale ash soil, grey scar heart, young growth,
    dead roots. No purple residue, no white crystal."""
    f = fbm((seed // 100) * 100, 2)
    img = band(f * 0.7 + fbm((seed // 100) * 100 + 101, 4) * 0.3,
               [(0, (116, 104, 86)), (0.4, (128, 116, 96)),
                (0.65, (104, 118, 80)), (0.85, (88, 120, 72))])
    heart = qmask(fbm((seed // 100) * 100 + 102, 2), 0.20 + scar * 0.22)
    img[heart & MASK] = (112, 106, 96)               # grey scar soil
    img[(fbm(seed + 103, 5) > 0.7) & heart & MASK] = (98, 94, 86)
    cv = Canvas(img); r = rng(seed + 104)
    for _ in range(10):                              # cracks in scar
        s, t = r.random(), r.random()
        for k in range(r.integers(3, 7)):
            cv.dash_st(s, t, r.uniform(0.03, 0.07), 1.5, (82, 76, 66),
                       "s" if r.random() < 0.5 else "t")
            s += r.uniform(-0.04, 0.04); t += r.uniform(-0.04, 0.04)
    for _ in range(7):                               # dead root lines
        cv.dash_st(r.random(), r.random(), r.uniform(0.06, 0.14), 1.8,
                   (70, 60, 50), "s")
    young = np.where(heart, 0.10, 0.42)              # young shoots reclaim edges
    ys_y, xs_y = np.where(MASK & (blocks(seed + 105, 110) > 0.86))
    for i in r.choice(len(ys_y), size=min(300, len(ys_y)), replace=False):
        if r.random() < young[ys_y[i], xs_y[i]] + 0.25:
            cv.stroke_xy(xs_y[i], ys_y[i], r.uniform(-3, 3), -r.uniform(5, 11), 2,
                         (102, 136, 84) if r.random() < 0.5 else (84, 120, 70))
    for _ in range(30):                              # pale stones / bone-grey flecks
        cv.stone_st(r.random(), r.random(), r.uniform(2, 4),
                    (136, 130, 116), (152, 146, 130), (100, 96, 86))
    return cv.finish()


# ---------------------------------------------------------------- pieces
def approach(seed, edge="se", kind="bridge"):
    """Worn funnel toward a crossing at named edge; abutment stones for
    bridge, gravel ramp + wet lip for ford."""
    img = band(fbm(seed, 3), [(0, (96, 78, 56)), (0.5, (110, 90, 64)),
                              (0.82, (122, 102, 74))])
    cv = Canvas(img); r = rng(seed + 111)
    # funnel wear: dashes converge toward edge centre
    for k in range(30):
        f = r.random()
        spread = 0.34 * (1 - f * 0.72)
        off = r.uniform(-spread, spread)
        if edge == "se":   s, t = 0.5 + off, 0.08 + f * 0.8
        elif edge == "sw": s, t = 0.08 + f * 0.8, 0.5 + off
        elif edge == "ne": s, t = 0.5 + off, 0.92 - f * 0.8
        else:              s, t = 0.92 - f * 0.8, 0.5 + off
        cv.dash_st(s, t, r.uniform(0.04, 0.09), 3.0, (94, 76, 54),
                   "t" if edge in ("se", "ne") else "s")
    # wheel/foot ruts pair
    for off in (-0.11, 0.11):
        for k in range(9):
            f = k / 9
            if edge == "se":   s, t = 0.5 + off * (1 - f * 0.4), 0.06 + f * 0.88
            elif edge == "sw": s, t = 0.06 + f * 0.88, 0.5 + off * (1 - f * 0.4)
            elif edge == "ne": s, t = 0.5 + off * (1 - f * 0.4), 0.94 - f * 0.88
            else:              s, t = 0.94 - f * 0.88, 0.5 + off * (1 - f * 0.4)
            cv.dash_st(s, t, 0.07, 2.6, (80, 64, 46),
                       "t" if edge in ("se", "ne") else "s")
    if kind == "bridge":
        for k in range(5):                           # abutment stone row at edge
            f = 0.18 + k * 0.107
            s, t = {"se": (f, 0.955), "sw": (0.955, f),
                    "ne": (f, 0.045), "nw": (0.045, f)}[edge]
            cv.stone_st(s, t, r.uniform(13, 18), (116, 110, 96),
                        (138, 132, 116), (78, 74, 64))
        for _ in range(60):
            cv.stone_st(r.random(), r.random(), r.uniform(2.5, 5),
                        (118, 110, 94), (140, 132, 114), (82, 76, 64))
    else:  # ford ramp: gravel thickens + wet lip at edge
        for _ in range(170):
            f = r.random() ** 0.6
            s, t = {"se": (r.random(), 0.35 + f * 0.63),
                    "sw": (0.35 + f * 0.63, r.random()),
                    "ne": (r.random(), 0.65 - f * 0.63),
                    "nw": (0.65 - f * 0.63, r.random())}[edge]
            g = r.integers(96, 138)
            cv.stone_st(s, t, r.uniform(3, 7), (g, g - 6, g - 18),
                        (min(166, g + 24), g + 16, g + 2), (64, 58, 48))
        img2 = cv.finish()
        lip = {"se": T > 0.90, "sw": S > 0.90, "ne": T < 0.10, "nw": S < 0.10}[edge]
        img2[lip & MASK & (fbm(seed + 112, 5) > 0.42)] = (72, 106, 100)
        return img2
    return cv.finish()


def millrace_bank(seed, edge="ne"):
    """Stone revetment along named edge (water beyond it), wet silt band,
    grass/silt top inside. Intake above wheel, outflow below: see spec."""
    img = band(fbm(seed, 3), [(0, (62, 88, 52)), (0.45, (72, 98, 58)),
                              (0.75, (96, 96, 66))])
    cv = Canvas(img); r = rng(seed + 121)
    coord = {"ne": T, "se": 1 - T, "nw": S, "sw": 1 - S}[edge]  # 0 at water edge
    img2 = cv.finish()
    img2[(coord < 0.30) & MASK] = (96, 80, 58)       # silt shoulder
    img2[(coord < 0.17) & MASK] = (80, 66, 48)       # wet band
    img2[(coord < 0.07) & MASK & (fbm(seed + 122, 6) > 0.4)] = (66, 100, 96)
    cv = Canvas(img2)
    for k in range(9):                               # revetment stones, two courses
        for course, inn in enumerate((0.055, 0.135)):
            f = (k + (0.5 if course else 0.0)) / 9 + r.uniform(-0.012, 0.012)
            s, t = {"ne": (f, inn), "se": (f, 1 - inn),
                    "nw": (inn, f), "sw": (1 - inn, f)}[edge]
            cv.stone_st(s % 1, t % 1, r.uniform(12, 17), (108, 104, 92),
                        (130, 126, 112), (72, 70, 60))
    dens = np.where(coord < 0.3, 0.4, 0.08)
    reeds(cv, seed + 123, dens, count=22, h_rng=(9, 19))
    for _ in range(20):                              # maintenance wear path
        f = r.random()
        s, t = {"ne": (f, 0.42), "se": (f, 0.58),
                "nw": (0.42, f), "sw": (0.58, f)}[edge]
        cv.dash_st(s, t + r.uniform(-0.02, 0.02), r.uniform(0.05, 0.12), 3.6,
                   (100, 84, 60), "s" if edge in ("ne", "se") else "t")
    return cv.finish()


def millrace_race(seed, outflow=False, phase=0.0):
    """Race channel surface: faster broken flow, foam flecks at edges;
    outflow adds broken foam fan. Direction: flow along +s."""
    img = band(fbm(seed, 3), [(0, (44, 90, 94)), (0.55, (54, 104, 106)),
                              (0.85, (64, 116, 114))])
    cv = Canvas(img); r = rng(seed + 131)
    flow_dashes(cv, seed + 132, 0, (110, 152, 146), (34, 70, 74), phase=phase,
                len_rng=(0.06, 0.17), width=2.4)
    for t0 in (0.05, 0.95):
        pos = r.uniform(0, 0.2)
        while pos < 1:
            seg = r.uniform(0.04, 0.11)
            for i in range(int(seg * 200)):
                if r.random() < 0.6:
                    cv.disc_st(pos + seg * i / max(1, int(seg * 200)),
                               t0 + r.uniform(-0.015, 0.015),
                               r.uniform(1.3, 2.6), FOAM_D)
            pos += seg + r.uniform(0.12, 0.28)
    if outflow:
        for k in range(30):
            a = r.uniform(-0.7, 0.7); rad = r.random() ** 0.7 * 0.34
            cv.disc_st(0.08 + rad * math.cos(a), 0.5 + rad * math.sin(a) * 0.8,
                       r.uniform(1.5, 3.2), FOAM if r.random() < 0.5 else FOAM_D)
    return cv.finish()


# ---------------------------------------------------------------- build
ENTRIES = []


def save(rgb, rel, role, note, alpha=None):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im = to_img(rgb, alpha)
    im.save(path)
    px = np.array(im)
    opaque = px[:, :, 3] > 0
    lum = (0.299 * px[:, :, 0] + 0.587 * px[:, :, 1] + 0.114 * px[:, :, 2])[opaque]
    ENTRIES.append({
        "path": rel, "name": os.path.splitext(os.path.basename(rel))[0],
        "role": role, "note": note, "size": [W, H], "ppu": 256,
        "status": "candidate", "mean_luminance": round(float(lum.mean()), 1),
        "max_luminance": int(lum.max()), "colours": int(len(np.unique(
            px[opaque].reshape(-1, 4), axis=0))),
        "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]})
    return im


def main():
    # 1 water rework
    for i, v in enumerate("abc"):
        save(water_deep(1000 + i * 17), f"tiles/water/ground_water_deep_{v}.png",
             "base", "deep water, broken short flow marks, value below actors")
        save(water_shallow(2000 + i * 17), f"tiles/water/ground_water_shallow_{v}.png",
             "base", "shallow water over silt bed/pebbles, broken flow marks")
        save(marsh(3000 + i * 17), f"tiles/water/ground_marsh_pool_{v}.png",
             "base", "marsh de-checkered: irregular pool/mud, reed habitat")
        save(silt(4000 + i * 17, wet=i * 0.45), f"tiles/water/ground_silt_{v}.png",
             "base", f"silt bank variant {v} (dry->wet), ripple arcs, pebbles")
    for d in "ensw":
        for i, v in enumerate("ab"):
            rgb, alpha = foam_decal(d, 5000 + ord(d) * 7 + i * 101)
            save(rgb, f"tiles/decals/decal_foam_edge_{d}_{v}.png", "decal",
                 f"broken foam clusters, {d} neighbour edge", alpha)
    # 2 animated flipbooks (4-frame loop)
    for f in range(4):
        save(water_deep(1000, phase=f * 0.055),
             f"tiles/anim/anim_water_deep_a_f{f}.png", "anim",
             "deep water flipbook frame; flow marks advance +s")
        save(water_shallow(2000, phase=f * 0.055),
             f"tiles/anim/anim_water_shallow_a_f{f}.png", "anim",
             "shallow water flipbook frame; flow marks advance +s")
        save(marsh(3000, phase=f * 0.25),
             f"tiles/anim/anim_marsh_pool_a_f{f}.png", "anim",
             "marsh flipbook frame; ripple arcs expand, reeds static")
        save(millrace_race(6000, outflow=False, phase=f * 0.07),
             f"tiles/anim/anim_millrace_a_f{f}.png", "anim",
             "millrace flipbook frame; fast flow marks advance +s")
        for d in "ensw":
            rgb, alpha = foam_decal(d, 5000 + ord(d) * 7, phase=f)
            save(rgb, f"tiles/anim/decal_foam_edge_{d}_f{f}.png", "anim-decal",
                 f"foam flipbook frame, {d} edge; clusters drift/pulse", alpha)
    # 3 owed families
    save(field(7000, "crop", "s"), "tiles/families/ground_field_a.png", "base",
         "crop field: furrows along s, sprout rows on ridges")
    save(field(7017, "fallow", "s"), "tiles/families/ground_field_b.png", "base",
         "fallow field: bare furrows along s, weed troughs")
    save(field(7034, "stubble", "s"), "tiles/families/ground_field_c.png", "base",
         "stubble field: harvested rows along s, weed reclaim")
    save(field(7051, "crop", "t"), "tiles/families/ground_field_t_a.png", "base",
         "crop field, furrows along t (plough-direction variant)")
    save(field(7068, "fallow", "t"), "tiles/families/ground_field_t_b.png", "base",
         "fallow field, furrows along t")
    save(field_headland(7085), "tiles/families/ground_field_headland_a.png", "base",
         "headland turning strip: furrow mouths, straw, cart wear")
    for i, v in enumerate("abc"):
        save(graves(8000 + i * 17, density=1.0 - i * 0.18),
             f"tiles/families/ground_graves_{v}.png", "base",
             "graves ground: mound/sunken rows, flush stones, worn paths")
        save(ford_gravel(9000 + i * 17, wet=0.35 + i * 0.3),
             f"tiles/families/ground_ford_gravel_{v}.png", "base",
             "ford gravel bar: wet sheen, stepping stones, foam collars")
        save(cleansed(10000 + i * 17, scar=i * 0.4),
             f"tiles/families/ground_cleansed_{v}.png", "base",
             "cleansed ground: pale scar soil, young growth, dead roots")
    save(shrine_ground(8100), "tiles/families/ground_shrine_ground_a.png", "base",
         "shrine ground: slab ring, worn centre, ash/offering stones")
    save(shrine_ground(8117, worn=1), "tiles/families/ground_shrine_ground_b.png",
         "base", "shrine ground, worn/mossy variant")
    save(cleansed(10051, scar=1.0), "tiles/families/ground_cleansed_scar_a.png",
         "base", "cleansed scar heart: grey cracked soil, sparse shoots")
    # crossing / millrace pieces
    save(approach(11000, "se", "bridge"), "tiles/pieces/piece_bridge_approach_se_a.png",
         "piece", "bridge approach funnel to SE edge, abutment stones")
    save(approach(11017, "sw", "bridge"), "tiles/pieces/piece_bridge_approach_sw_a.png",
         "piece", "bridge approach funnel to SW edge, abutment stones")
    save(approach(11034, "se", "bridge"), "tiles/pieces/piece_bridge_approach_se_b.png",
         "piece", "bridge approach SE, alternate wear")
    save(approach(11100, "se", "ford"), "tiles/pieces/piece_ford_approach_se_a.png",
         "piece", "ford approach ramp to SE edge, gravel + wet lip")
    save(approach(11117, "sw", "ford"), "tiles/pieces/piece_ford_approach_sw_a.png",
         "piece", "ford approach ramp to SW edge, gravel + wet lip")
    for d in ("ne", "nw", "se", "sw"):
        save(millrace_bank(12000 + hash(d) % 97, d),
             f"tiles/pieces/piece_millrace_bank_{d}_a.png", "piece",
             f"millrace bank: stone revetment on {d} edge, wet silt, grass top")
    save(millrace_race(6000), "tiles/pieces/piece_millrace_race_a.png", "piece",
         "millrace channel surface, flow +s, broken edge foam")
    save(millrace_race(6017, outflow=True), "tiles/pieces/piece_millrace_outflow_a.png",
         "piece", "millrace outflow below wheel: broken foam fan")
    save(millrace_race(6034), "tiles/pieces/piece_millrace_intake_a.png", "piece",
         "millrace intake above wheel: race surface (pair with bank pieces)")

    manifest = {"pack": "ground-fix2-water-families", "status": "candidate",
                "final": 0, "ppu": 256, "tile_px": [W, H],
                "palette_law": "no near-white/purple/red/navy; ground below actors",
                "count": len(ENTRIES), "assets": ENTRIES}
    json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w"), indent=1)
    print(f"{len(ENTRIES)} tiles written")


if __name__ == "__main__":
    main()
