#!/usr/bin/env python3
"""Eclipsia ground overhaul CANDIDATE pack generator.

Pure 2D procedural pixel-cluster authoring (PIL + numpy), deterministic.
Tile: 512x256 diamond, 256 PPU, centre pivot, hard alpha.
All fields are periodic in diamond-lattice coords (s,t) in [0,1]^2:
  x = 256 + 256*(s-t) ; y = 128*(s+t)
so opposite edges continue into neighbours (s+1 -> offset (256,128),
t+1 -> offset (-256,128)). Stamps wrap by those lattice offsets.
Palette law: no pure white (Elyra crystals), purple only corruption,
no bright red (danger/heraldic), navy only church inlay tile.
Ground is deliberately darker/quieter than actors/telegraphs.
No pixels copied from earlier packs; palette direction referenced from
ch1-env-vfx-256 and the ch1-ground-textures-needed audit, then darkened.
Status: candidate only. Independent QC decides final. Not integrated.
"""
import json, math, os, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 512, 256

# ---------- lattice coords + diamond mask (matches existing 512x256 tiles) ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
u = (xx + 0.5 - 256) / 256.0
v = (yy + 0.5 - 128) / 128.0
S = ((u + v + 1) / 2).astype(np.float32)
T = ((v - u + 1) / 2).astype(np.float32)
_row = np.minimum(np.arange(H), 255 - np.arange(H))
MASK = np.abs(xx - 255.5) <= (1 + 2 * _row)[:, None]
assert MASK.sum() == 65536, MASK.sum()

def xy(s, t):
    return (256 + 256 * (s - t), 128 * (s + t))

# ---------- palettes (shared ramps -> small pack palette) ----------
def C(h):
    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
RAMPS = {
 "grass":   ["#20301c","#2a4024","#354f2b","#405e32","#4c6d3a","#587c43","#678a4c","#769856"],
 "lush":    ["#1c3222","#254129","#2e5031","#38603a","#447044","#51804e","#5f9058"],
 "drygrass":["#3a4023","#4a5029","#5c6132","#6e703c","#82804a","#97915a"],
 "dirt":    ["#3a2a1e","#4a3626","#5a4330","#6b5138","#7c6042","#8d7050","#9c8060"],
 "packed":  ["#4c3b2a","#5d4934","#6e573f","#7f654a","#907457","#a08464"],
 "mud":     ["#2a2019","#382a20","#473628","#574434","#67543f"],
 "puddle":  ["#374a4e","#475e62","#5c7476","#738c8c"],
 "soil_dark":["#332b22","#40362a","#4d4234"],
 "stone":   ["#4a4a44","#5a5a52","#6b6b62","#7c7c72","#8d8d82","#9e9e92","#afafa2"],
 "stone_warm":["#5e554a","#6f6456","#807463","#91836f","#a2947e"],
 "mortar":  ["#2f2d28","#3a3833","#45423b"],
 "rock":    ["#363835","#464845","#565852","#67695f","#787a6e","#8a8c7e"],
 "moss":    ["#21301c","#2a4024","#344f2c","#3f5f34","#4c703e","#5a8149"],
 "sand":    ["#7a6547","#8d7654","#a08862","#b39a72","#c2ab84","#cfbc96"],
 "silt_wet":["#57452f","#68553c","#7a6649","#8c7857"],
 "snow":    ["#677b88","#8296a2","#9aabb4","#aebcc2","#c0cbce","#cfd8d6"],
 "marble":  ["#8d867a","#a29a8c","#b5ad9e","#c6bfae","#d4cdbd"],
 "marble_vein":["#6f675a","#857b6a","#978c76"],
 "ash":     ["#2c2a26","#3d3a34","#4f4c44","#625f55","#767368","#8b887c"],
 "charcoal":["#1f1d1b","#2a2724"],
 "scar":    ["#6e6350","#7d7260","#91866e","#a3987e"],
 "young":   ["#435e35","#527040","#62824c","#749458"],
 "corrupt": ["#2b2130","#3a2a40","#4a3450","#5c4062"],
 "corrupt_pool":["#4e2c5c","#5e356e","#703f80","#845294"],
 "deadgrass":["#575046","#6a6258","#7d766a"],
 "shallow": ["#3f6e6a","#4d7d7a","#5f948c","#74a89e","#8cbcae"],
 "deep":    ["#1d3f42","#265055","#306268","#3c757c","#4b878c"],  # teal, not navy
 "water_hi":["#5f9294","#7fa8a4","#a4c2b4","#b4c8c0"],
 "algae":   ["#3d5a3c","#4a6a44","#5a7d50"],
 "cream":   ["#c9bd96","#d8cfae"],
 "navy":    ["#26355c","#324a7a"],
 "leaf":    ["#6b5133","#7a4a32","#5c6132","#8a6a3e"],
}
RAMP = {k: np.array([C(h) for h in v], dtype=np.uint8) for k, v in RAMPS.items()}
def col(ramp, i):
    return tuple(int(x) for x in RAMP[ramp][i % len(RAMP[ramp])])

# ---------- periodic noise ----------
_cache = {}
def _lattice(n, seed):
    key = (n, seed)
    if key not in _cache:
        _cache[key] = np.random.default_rng(seed).random((n, n), dtype=np.float32)
    return _cache[key]
def vnoise(s, t, n, seed):
    L = _lattice(n, seed)
    x, y = s * n, t * n
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    fx, fy = x - i, y - j
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a = L[i % n, j % n]; b = L[(i + 1) % n, j % n]
    c = L[i % n, (j + 1) % n]; d = L[(i + 1) % n, (j + 1) % n]
    return (a * (1 - ux) + b * ux) * (1 - uy) + (c * (1 - ux) + d * ux) * uy
def fbm(s, t, seed, octs=((3, .45), (6, .28), (12, .17), (24, .10))):
    tot = np.zeros_like(s); wsum = 0.0
    for k, (n, w) in enumerate(octs):
        tot += w * vnoise(s, t, n, seed + 101 * k); wsum += w
    return tot / wsum
def fbm_aniso(s, t, seed, pairs):
    # pairs: (ns, nt, w) integer freqs -> periodic, elongated grain
    tot = np.zeros_like(s); wsum = 0.0
    for k, (ns, nt, w) in enumerate(pairs):
        # sample vnoise on stretched coords via separate lattices
        L = _lattice(max(ns, nt), seed + 77 * k)
        x, y = s * ns, t * nt
        i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
        fx, fy = x - i, y - j
        ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
        m = L.shape[0]
        a = L[i % m, j % m]; b = L[(i + 1) % m, j % m]
        c = L[i % m, (j + 1) % m]; d = L[(i + 1) % m, (j + 1) % m]
        tot += w * ((a * (1 - ux) + b * ux) * (1 - uy) + (c * (1 - ux) + d * ux) * uy)
        wsum += w
    return tot / wsum
def cellhash(s, t, n, seed):
    L = _lattice(n, seed)
    return L[np.floor(s * n).astype(np.int32) % n, np.floor(t * n).astype(np.int32) % n]
def ramp_map(val, ramp, lo=0.18, hi=0.82):
    r = RAMP[ramp]
    idx = np.clip(((val - lo) / max(hi - lo, 1e-6) * len(r)).astype(np.int32), 0, len(r) - 1)
    return r[idx], idx
def patch_val(seed, big=3, grain_n=56, grain_w=0.16):
    v = 0.52 * fbm(S, T, seed, ((big, .55), (big * 2, .30), (big * 4, .15)))
    v += 0.32 * fbm(S, T, seed + 5000, ((11, .6), (23, .4)))
    v += grain_w * cellhash(S, T, grain_n, seed + 9000)
    return v / (0.84 + grain_w)
def blend(a, b, m):
    out = a.copy(); out[m] = b[m]; return out
def dither_mask(m, seed, amt=0.035):
    return m + (cellhash(S, T, 40, seed) - 0.5) * amt > 0

# global boundary wiggle: same field for every transition so edge/corner
# profiles match exactly where tiles meet (periodic in s and t).
BN = (fbm(S, T, 777, ((4, .62), (9, .38))) - 0.5) * 0.15
BN2 = (fbm(S, T, 778, ((4, .62), (9, .38))) - 0.5) * 0.15  # b-variant edges

# ---------- stamps (pixel clusters, wrapped on the lattice) ----------
def _offsets(s, t, margin=0.10):
    offs = [(0, 0)]
    ds = [(256, 128)] if s < margin else ([(-256, -128)] if s > 1 - margin else [])
    dt = [(-256, 128)] if t < margin else ([(256, -128)] if t > 1 - margin else [])
    for o in ds + dt:
        offs.append(o)
    for a in ds:
        for b in dt:
            offs.append((a[0] + b[0], a[1] + b[1]))
    return offs
def stamp_img(rgb):
    im = Image.fromarray(rgb.astype(np.uint8), "RGB")
    return im, ImageDraw.Draw(im)
def finish(im):
    return np.asarray(im).astype(np.uint8)

def blades(rgb, seed, count, ramp, hmin=6, hmax=12, soil=None, soil_n=0):
    count = int(count * 0.55)
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    r = RAMP[ramp]
    for _ in range(soil_n):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        w = rng.uniform(6, 16)
        for ox, oy in _offsets(s, t):
            dr.ellipse([cx+ox-w/2, cy+oy-w/4, cx+ox+w/2, cy+oy+w/4], fill=soil)
    for _ in range(count):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        base_i = rng.integers(1, max(2, len(r) - 1))
        for ox, oy in _offsets(s, t):
            for _k in range(rng.integers(3, 6)):
                bx = cx + ox + rng.uniform(-9, 9); by = cy + oy + rng.uniform(-3, 3)
                h = rng.uniform(hmin, hmax); lean = rng.uniform(-3.5, 3.5)
                ci = int(np.clip(base_i + rng.integers(-1, 2), 0, len(r) - 1))
                dr.line([bx, by, bx + lean, by - h], fill=tuple(int(x) for x in r[ci]), width=2)
                dr.point((bx + lean, by - h - 1), fill=tuple(int(x) for x in r[min(ci + 1, len(r)-1)]))
    return finish(im)

def pebbles(rgb, seed, count, ramps=("stone", "stone_warm"), wmin=4, wmax=10, shadow=True):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    for _ in range(count):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        w = rng.uniform(wmin, wmax); h = w * rng.uniform(0.42, 0.58)
        ramp = ramps[rng.integers(0, len(ramps))]; r = RAMP[ramp]
        ci = int(rng.integers(1, len(r) - 1))
        for ox, oy in _offsets(s, t):
            if shadow:
                dr.ellipse([cx+ox-w/2+1, cy+oy-h/2+2, cx+ox+w/2+1, cy+oy+h/2+2], fill=col("mortar", 0))
            dr.ellipse([cx+ox-w/2, cy+oy-h/2, cx+ox+w/2, cy+oy+h/2],
                       fill=tuple(int(x) for x in r[ci]))
            dr.ellipse([cx+ox-w/4, cy+oy-h/2, cx+ox+w/8, cy+oy-h/6],
                       fill=tuple(int(x) for x in r[min(ci + 1, len(r)-1)]))
    return finish(im)

def clods(rgb, seed, count, ramp="dirt", wmin=7, wmax=18):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed); r = RAMP[ramp]
    for _ in range(count):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        w = rng.uniform(wmin, wmax); ci = int(rng.integers(0, len(r) - 1))
        for ox, oy in _offsets(s, t):
            dr.ellipse([cx+ox-w/2, cy+oy-w/4+2, cx+ox+w/2, cy+oy+w/4+2],
                       fill=tuple(int(x) for x in r[max(ci-1,0)]))
            dr.ellipse([cx+ox-w/2, cy+oy-w/4, cx+ox+w/2, cy+oy+w/4],
                       fill=tuple(int(x) for x in r[ci]))
            dr.ellipse([cx+ox-w/4, cy+oy-w/4, cx+ox+w/6, cy+oy-w/10],
                       fill=tuple(int(x) for x in r[min(ci+1,len(r)-1)]))
    return finish(im)

def cracks(rgb, seed, count, color, width=2, steps=(6, 14), step=0.035, branch=True):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    def walk(s, t, ang, n):
        pts = [(s, t)]
        for _ in range(n):
            ang += rng.uniform(-0.55, 0.55)
            s += math.cos(ang) * step * rng.uniform(0.6, 1.4)
            t += math.sin(ang) * step * rng.uniform(0.6, 1.4)
            pts.append((s, t))
        return pts
    for _ in range(count):
        s, t = rng.random(), rng.random()
        main = walk(s, t, rng.uniform(0, 6.28), int(rng.integers(*steps)))
        allpts = [main]
        if branch and len(main) > 5:
            bs, bt = main[len(main)//2]
            allpts.append(walk(bs, bt, rng.uniform(0, 6.28), int(rng.integers(3, 7))))
        for pts in allpts:
            for ox, oy in _offsets(s, t, 0.22):
                px = [(xy(a, b)[0] + ox, xy(a, b)[1] + oy) for a, b in pts]
                dr.line(px, fill=color, width=width)
    return finish(im)

def streaks(rgb, seed, count, colors, length=(26, 80), width=(2, 4), axis="se"):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    d = (0.894, 0.447) if axis == "se" else (-0.894, 0.447)
    for _ in range(count):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        L = rng.uniform(*length); wdt = int(rng.integers(width[0], width[1] + 1))
        c = colors[rng.integers(0, len(colors))]
        for ox, oy in _offsets(s, t, 0.18):
            dr.line([cx+ox-d[0]*L/2, cy+oy-d[1]*L/2, cx+ox+d[0]*L/2, cy+oy+d[1]*L/2],
                    fill=c, width=wdt)
    return finish(im)

def dots(rgb, seed, count, colors, rmin=1.5, rmax=3.5):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    for _ in range(count):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        r = rng.uniform(rmin, rmax); c = colors[rng.integers(0, len(colors))]
        for ox, oy in _offsets(s, t):
            dr.ellipse([cx+ox-r, cy+oy-r*0.6, cx+ox+r, cy+oy+r*0.6], fill=c)
    return finish(im)

def chunks(rgb, seed, count, colors, wmin=6, wmax=16):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    for _ in range(count):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t)
        w = rng.uniform(wmin, wmax); c = colors[rng.integers(0, len(colors))]
        pts = []
        for k in range(6):
            a = k / 6 * 6.283 + rng.uniform(-0.3, 0.3)
            pts.append((math.cos(a) * w/2, math.sin(a) * w/4))
        for ox, oy in _offsets(s, t):
            dr.polygon([(cx+ox+px, cy+oy+py) for px, py in pts], fill=c)
    return finish(im)

def footprints(rgb, seed, trails=3, color=None, hi=None):
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed)
    for _ in range(trails):
        s, t = rng.random(), rng.random(); ang = rng.uniform(0, 6.28)
        for k in range(14):
            ss = s + math.cos(ang) * k * 0.045 + (0.018 if k % 2 else -0.018) * math.sin(ang)
            tt = t + math.sin(ang) * k * 0.045 - (0.018 if k % 2 else -0.018) * math.cos(ang)
            cx, cy = xy(ss % 1, tt % 1)
            for ox, oy in _offsets(ss % 1, tt % 1):
                dr.ellipse([cx+ox-5, cy+oy-3, cx+ox+5, cy+oy+3], fill=color)
                if hi:
                    dr.arc([cx+ox-5, cy+oy-4, cx+ox+5, cy+oy+2], 180, 330, fill=hi, width=2)
    return finish(im)

# ---------- structured fields ----------
def voronoi(nx, ny, seed, jitter=0.34):
    rng = np.random.default_rng(seed)
    seeds = []
    for i in range(nx):
        for j in range(ny):
            seeds.append(((i + 0.5 + rng.uniform(-jitter, jitter)) / nx,
                          (j + 0.5 + rng.uniform(-jitter, jitter)) / ny))
    seeds = np.array(seeds, dtype=np.float32)
    d1 = np.full(S.shape, 9, np.float32); d2 = np.full(S.shape, 9, np.float32)
    idx = np.zeros(S.shape, np.int32); ds = np.zeros(S.shape, np.float32); dt = np.zeros(S.shape, np.float32)
    for k, (a, b) in enumerate(seeds):
        da = S - a; da -= np.round(da)
        db = T - b; db -= np.round(db)
        d = np.sqrt(da * da + db * db)
        upd = d < d1
        d2 = np.where(upd, d1, np.minimum(d2, d))
        ds = np.where(upd, da, ds); dt = np.where(upd, db, dt)
        idx = np.where(upd, k, idx); d1 = np.where(upd, d, d1)
    tint = np.random.default_rng(seed + 31).random(len(seeds), dtype=np.float32)
    return idx, d1, d2, ds, dt, tint

def cobble_field(seed, nx=7, moss=0.35, patched=False, warm=False):
    idx, d1, d2, ds, dt, tint = voronoi(nx, nx, seed)
    edge = d2 - d1
    v = 0.52 * tint[idx] + 0.34 * np.clip(0.5 - (ds + dt) * 2.4, 0, 1) \
        + 0.14 * cellhash(S, T, 64, seed + 7)
    ramp = "stone_warm" if warm else "stone"
    rgb, ii = ramp_map(v, ramp, 0.08, 0.92)
    if patched:  # repair stones in warm tint
        warm_rgb, _ = ramp_map(v, "stone_warm", 0.08, 0.92)
        rgb = blend(rgb, warm_rgb, tint[idx] > 0.82)
    # bevel: north edge highlight, south edge shadow (light from north vertex)
    north = (ds + dt) < -0.02; south = (ds + dt) > 0.02
    hi = RAMP[ramp][np.clip(ii + 1, 0, len(RAMP[ramp]) - 1)]
    lo = RAMP[ramp][np.clip(ii - 1, 0, len(RAMP[ramp]) - 1)]
    rgb = blend(rgb, hi, (edge > 0.014) & (edge < 0.030) & north)
    rgb = blend(rgb, lo, (edge > 0.014) & (edge < 0.030) & south)
    rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][1], rgb.shape).copy(), edge <= 0.014)
    rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][0], rgb.shape).copy(), edge <= 0.006)
    if moss > 0:
        m = (edge < 0.022) & (fbm(S, T, seed + 99, ((5, .6), (13, .4))) > 1 - moss)
        moss_rgb, _ = ramp_map(patch_val(seed + 55), "moss", 0.55, 1.45)
        rgb = blend(rgb, moss_rgb, m)
    rgb = pebbles(rgb, seed + 3, 90, wmin=3, wmax=6)
    return rgb

def paving_field(seed, ns=3, nt=6, moss=0.25, cracked=False, church=False):
    row = np.floor(T * nt).astype(np.int32)
    off = (row % 2) * 0.5
    colf = S * ns + off
    coli = np.floor(colf).astype(np.int32)
    fs, ft = colf - coli, T * nt - row
    rng = np.random.default_rng(seed)
    tint = rng.random((64, 64), dtype=np.float32)
    v = 0.55 * tint[coli % 64, row % 64] + 0.25 * (1 - (fs + ft) / 2) \
        + 0.20 * cellhash(S, T, 56, seed + 4)
    rgb, ii = ramp_map(v, "stone", 0.05, 0.95)
    grout = (fs < 0.045) | (fs > 0.955) | (ft < 0.07) | (ft > 0.93)
    rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][1], rgb.shape).copy(), grout)
    hi = RAMP["stone"][np.clip(ii + 1, 0, 6)]; lo = RAMP["stone"][np.clip(ii - 1, 0, 6)]
    rgb = blend(rgb, hi, ((fs >= 0.045) & (fs < 0.10)) | ((ft >= 0.07) & (ft < 0.14)))
    rgb = blend(rgb, lo, ((fs > 0.90) & (fs <= 0.955)) | ((ft > 0.86) & (ft <= 0.93)))
    if moss > 0:
        m = grout & (fbm(S, T, seed + 88, ((5, .6), (13, .4))) > 1 - moss)
        moss_rgb, _ = ramp_map(patch_val(seed + 56), "moss", 0.55, 1.45)
        rgb = blend(rgb, moss_rgb, m)
    if church:  # navy inlay diamond motif, church only, sparing
        d = np.abs(S - T) + np.abs(S + T - 1)  # screen-diamond motif
        rgb = blend(rgb, np.broadcast_to(RAMP["navy"][0], rgb.shape).copy(),
                    (d > 0.20) & (d < 0.245))
        rgb = blend(rgb, np.broadcast_to(RAMP["navy"][1], rgb.shape).copy(),
                    (d > 0.215) & (d < 0.232))
        rgb = blend(rgb, np.broadcast_to(RAMP["navy"][0], rgb.shape).copy(), d < 0.035)
    if cracked:
        rgb = cracks(rgb, seed + 21, 7, col("mortar", 0), width=3)
        rgb = pebbles(rgb, seed + 22, 140, wmin=3, wmax=7)
    else:
        rgb = pebbles(rgb, seed + 22, 60, wmin=3, wmax=5)
    return rgb

def marble_field(seed, cracked=False, n=2):
    fs, ft = (S * n) % 1, (T * n) % 1
    ci, cj = np.floor(S * n).astype(np.int32), np.floor(T * n).astype(np.int32)
    tint = np.random.default_rng(seed).random((16, 16), dtype=np.float32)
    v = 0.35 * tint[ci % 16, cj % 16] + 0.45 * fbm(S, T, seed + 1, ((3, .6), (7, .4))) \
        + 0.20 * cellhash(S, T, 48, seed + 2)
    rgb, ii = ramp_map(v, "marble", 0.05, 0.95)
    vein = np.abs(fbm(S, T, seed + 40, ((4, .55), (9, .45))) - 0.5)
    rgb = blend(rgb, np.broadcast_to(RAMP["marble_vein"][2], rgb.shape).copy(), vein < 0.010)
    rgb = blend(rgb, np.broadcast_to(RAMP["marble_vein"][1], rgb.shape).copy(), vein < 0.004)
    grout = (fs < 0.02) | (fs > 0.98) | (ft < 0.02) | (ft > 0.98)
    rgb = blend(rgb, np.broadcast_to(RAMP["marble_vein"][0], rgb.shape).copy(), grout)
    stain = fbm(S, T, seed + 60, ((3, .7), (8, .3))) > 0.72
    scar_rgb, _ = ramp_map(patch_val(seed + 61), "scar")
    rgb = blend(rgb, scar_rgb, stain & dither_mask(fbm(S, T, seed + 62) - 0.45, seed + 63, 0.2))
    if cracked:
        rgb = cracks(rgb, seed + 21, 9, col("mortar", 0), width=3, steps=(8, 16))
        rgb = cracks(rgb, seed + 23, 6, col("moss", 2), width=2)
        rgb = pebbles(rgb, seed + 24, 160, wmin=3, wmax=8)
        rgb = blades(rgb, seed + 25, 70, "grass", hmin=5, hmax=9)
    return rgb

def rock_field(seed, moss=0.3):
    idx, d1, d2, ds, dt, tint = voronoi(4, 5, seed, jitter=0.42)
    edge = d2 - d1
    strata = 0.5 + 0.5 * np.sin(6.283 * (3 * (S + T) + 1.4 * fbm(S, T, seed + 5, ((3, .7), (7, .3)))))
    v = 0.45 * tint[idx] + 0.30 * np.clip(0.5 - (ds + dt) * 1.8, 0, 1) \
        + 0.15 * strata + 0.10 * cellhash(S, T, 56, seed + 6)
    rgb, ii = ramp_map(v, "rock", 0.05, 0.95)
    rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][0], rgb.shape).copy(), edge < 0.007)
    rgb = blend(rgb, np.broadcast_to(RAMP["rock"][0], rgb.shape).copy(),
                (edge >= 0.007) & (edge < 0.016))
    if moss > 0:
        m = (edge < 0.03) & (fbm(S, T, seed + 91, ((5, .6), (12, .4))) > 1 - moss)
        moss_rgb, _ = ramp_map(patch_val(seed + 57), "moss", 0.55, 1.45)
        rgb = blend(rgb, moss_rgb, m)
    rgb = cracks(rgb, seed + 11, 6, col("mortar", 0), width=2)
    rgb = pebbles(rgb, seed + 12, 150, wmin=3, wmax=8)
    rgb = dots(rgb, seed + 13, 90, [col("algae", 2), col("scar", 2)], 1.5, 3)
    return rgb

def water_field(seed, deep=True, shallow_bed=False):
    v = fbm_aniso(S, T, seed, [(2, 6, .5), (4, 12, .32), (9, 24, .18)])
    v = 0.75 * v + 0.25 * cellhash(S, T, 56, seed + 3)
    rgb, ii = ramp_map(v, "deep" if deep else "shallow", 0.10, 0.90)
    if shallow_bed:
        bed, _ = ramp_map(patch_val(seed + 70), "sand", 0.42, 1.25)
        m = dither_mask(fbm(S, T, seed + 71, ((3, .6), (8, .4))) - 0.66, seed + 72, 0.12)
        rgb = blend(rgb, bed, m)
        caus = np.abs(fbm(S, T, seed + 73, ((6, .55), (13, .45))) - 0.5) < 0.013
        rgb = blend(rgb, np.broadcast_to(RAMP["water_hi"][1], rgb.shape).copy(), caus & ~m)
    rgb = streaks(rgb, seed + 5, 34 if deep else 26,
                  [col("water_hi", 0)], length=(26, 72), width=(2, 3))
    rgb = streaks(rgb, seed + 6, 20, [col("deep", 0) if deep else col("shallow", 0)],
                  length=(22, 58), width=(3, 4))
    rgb = dots(rgb, seed + 7, 22, [col("water_hi", 2)], 1.5, 2.6)
    return rgb

# ---------- material bases ----------
FIELDS = {}
def field(name, fn):
    if name not in FIELDS:
        FIELDS[name] = fn()
    return FIELDS[name]

def grass_base(seed, ramp="grass", density=950, soil_n=0, soil=col("dirt", 2),
               tone=(0.16, 0.84), flowers=0):
    rgb, _ = ramp_map(patch_val(seed), ramp, *tone)
    rgb = blades(rgb, seed + 1, density, ramp, soil=soil, soil_n=soil_n)
    if flowers:
        rgb = dots(rgb, seed + 2, flowers, [col("cream", 0), col("cream", 1)], 1.5, 2.6)
    return rgb
def dirt_base(seed, clod_n=130, peb_n=110, crack_n=4, tone=(0.15, 0.85)):
    rgb, _ = ramp_map(patch_val(seed), "dirt", *tone)
    rgb = clods(rgb, seed + 1, clod_n, "dirt")
    rgb = pebbles(rgb, seed + 2, peb_n, wmin=3, wmax=7)
    rgb = cracks(rgb, seed + 3, crack_n, col("dirt", 0), width=2)
    rgb = streaks(rgb, seed + 4, 26, [col("drygrass", 4), col("dirt", 5)],
                  length=(8, 22), width=(2, 2))
    return rgb
def packed_base(seed, tone=(0.16, 0.84), crack_n=2):
    v = 0.6 * fbm(S, T, seed, ((3, .55), (6, .30), (12, .15))) \
        + 0.25 * fbm_aniso(S, T, seed + 9, [(3, 10, .6), (7, 20, .4)]) \
        + 0.15 * cellhash(S, T, 64, seed + 10)
    rgb, _ = ramp_map(v, "packed", *tone)
    rgb = streaks(rgb, seed + 1, 20, [col("packed", 3), col("packed", 1)],
                  length=(30, 80), width=(2, 3))
    rgb = pebbles(rgb, seed + 2, 150, wmin=3, wmax=6)
    rgb = cracks(rgb, seed + 3, crack_n, col("packed", 0), width=2)
    rgb = clods(rgb, seed + 4, 40, "packed", wmin=6, wmax=12)
    return rgb
def mud_base(seed, puddle_amt=0.66, churn=26):
    rgb, _ = ramp_map(patch_val(seed), "mud", 0.10, 0.90)
    pm = dither_mask(fbm(S, T, seed + 20, ((3, .6), (7, .4))) - puddle_amt, seed + 21, 0.10)
    pud, _ = ramp_map(fbm_aniso(S, T, seed + 22, [(3, 9, .6), (7, 18, .4)]), "puddle", 0.15, 0.85)
    rgb = blend(rgb, pud, pm)
    rgb = streaks(rgb, seed + 1, 18, [col("puddle", 2), col("mud", 3)], length=(18, 48), width=(2, 3))
    rgb = clods(rgb, seed + 2, 90, "mud", wmin=8, wmax=20)
    rgb = footprints(rgb, seed + 3, trails=3, color=col("mud", 0), hi=col("mud", 3))
    # churn arcs
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed + 4)
    for _ in range(churn):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t); w = rng.uniform(24, 60)
        for ox, oy in _offsets(s, t):
            dr.arc([cx+ox-w/2, cy+oy-w/4, cx+ox+w/2, cy+oy+w/4],
                   rng.uniform(0, 180), rng.uniform(200, 360), fill=col("mud", 0), width=3)
            dr.arc([cx+ox-w/2, cy+oy-w/4-2, cx+ox+w/2, cy+oy+w/4-2],
                   rng.uniform(0, 180), rng.uniform(200, 360), fill=col("mud", 3), width=2)
    return finish(im)
def gravel_base(seed, count=1050, big=60):
    rgb, _ = ramp_map(patch_val(seed), "soil_dark", 0.12, 0.88)
    dirt_rgb, _ = ramp_map(patch_val(seed + 30), "dirt")
    rgb = blend(rgb, dirt_rgb, dither_mask(fbm(S, T, seed + 31) - 0.62, seed + 32, 0.12))
    rgb = pebbles(rgb, seed + 1, count, wmin=4, wmax=10)
    rgb = pebbles(rgb, seed + 2, big, wmin=10, wmax=18)
    rgb = blades(rgb, seed + 3, 70, "drygrass", hmin=5, hmax=9)
    return rgb
def sand_base(seed, wet=False, dry=False):
    ripple = 0.5 + 0.5 * np.sin(6.283 * (7 * S + 1.6 * fbm(S, T, seed + 1, ((3, .7), (7, .3)))))
    v = 0.45 * patch_val(seed) + 0.35 * ripple + 0.20 * cellhash(S, T, 64, seed + 2)
    rgb, _ = ramp_map(v, "silt_wet" if wet else "sand",
                      0.18 if dry else 0.10, 0.92 if dry else 0.86)
    rgb = pebbles(rgb, seed + 3, 90, wmin=3, wmax=6)
    rgb = dots(rgb, seed + 4, 130, [col("cream", 0), col("stone", 4), col("sand", 5)], 1.5, 3)
    if wet:
        rgb = streaks(rgb, seed + 5, 16, [col("puddle", 1), col("silt_wet", 3)],
                      length=(26, 80), width=(2, 3))
    else:
        rgb = blades(rgb, seed + 6, 60, "drygrass", hmin=6, hmax=11)
    return rgb
def snow_base(seed, mode="fresh"):
    v = 0.55 * fbm(S, T, seed, ((3, .55), (6, .30), (12, .15))) \
        + 0.30 * fbm_aniso(S, T, seed + 8, [(2, 7, .6), (5, 14, .4)]) \
        + 0.15 * cellhash(S, T, 56, seed + 9)
    rgb, _ = ramp_map(v, "snow", 0.08, 0.92)
    if mode == "patchy":
        g = field("grass_worn_a", lambda: grass_base(1401, density=520, soil_n=150))
        d = field("dirt_a", lambda: dirt_base(2101))
        m = dither_mask(fbm(S, T, seed + 20, ((3, .6), (8, .4))) - 0.56, seed + 21, 0.14)
        rgb = blend(rgb, g, m)
        m2 = dither_mask(fbm(S, T, seed + 22, ((4, .6), (9, .4))) - 0.68, seed + 23, 0.10)
        rgb = blend(rgb, d, m2)
        rgb = blades(rgb, seed + 1, 130, "drygrass", hmin=5, hmax=10)
    if mode == "trampled":
        rgb = footprints(rgb, seed + 2, trails=5, color=col("snow", 0), hi=col("snow", 4))
        rgb = dots(rgb, seed + 3, 160, [col("dirt", 3), col("scar", 1)], 1.5, 3.5)
        rgb = streaks(rgb, seed + 4, 30, [col("snow", 1)], length=(30, 90), width=(3, 5))
    rgb = dots(rgb, seed + 5, 70, [col("snow", 5)], 1.2, 2.2)  # muted sparkle, never pure white
    return rgb
def ash_base(seed, crater=False):
    idx, d1, d2, ds, dt, tint = voronoi(6, 6, seed, jitter=0.4)
    v = 0.5 * patch_val(seed) + 0.3 * tint[idx] + 0.2 * cellhash(S, T, 56, seed + 3)
    rgb, _ = ramp_map(v, "ash", 0.10, 0.90)
    rgb = blend(rgb, np.broadcast_to(RAMP["charcoal"][1], rgb.shape).copy(), (d2 - d1) < 0.006)
    scorch = dither_mask(fbm(S, T, seed + 20, ((3, .65), (7, .35))) - (0.52 if crater else 0.66),
                         seed + 21, 0.12)
    rgb = blend(rgb, np.broadcast_to(RAMP["charcoal"][0], rgb.shape).copy(), scorch)
    rgb = chunks(rgb, seed + 1, 150, [col("charcoal", 0), col("charcoal", 1), col("ash", 1)])
    rgb = dots(rgb, seed + 2, 120, [col("scar", 3), col("ash", 5)], 1.5, 3)
    rgb = blades(rgb, seed + 4, 90, "deadgrass", hmin=5, hmax=10)
    return rgb
def cleansed_base(seed):
    scar_rgb, _ = ramp_map(patch_val(seed), "scar", 0.12, 0.88)
    young_rgb, _ = ramp_map(patch_val(seed + 40), "young", 0.14, 0.86)
    m = dither_mask(fbm(S, T, seed + 41, ((3, .6), (8, .4))) - 0.54, seed + 42, 0.16)
    rgb = blend(scar_rgb, young_rgb, m)
    rgb = blades(rgb, seed + 1, 460, "young", hmin=5, hmax=10)
    rgb = dots(rgb, seed + 2, 70, [col("cream", 1), col("cream", 0)], 1.5, 2.6)
    rgb = pebbles(rgb, seed + 3, 70, wmin=3, wmax=6)
    return rgb
def corrupted_base(seed):
    idx, d1, d2, ds, dt, tint = voronoi(5, 5, seed, jitter=0.42)
    v = 0.5 * patch_val(seed) + 0.3 * tint[idx] + 0.2 * cellhash(S, T, 52, seed + 3)
    rgb, _ = ramp_map(v, "corrupt", 0.08, 0.92)
    pool_m = dither_mask(fbm(S, T, seed + 20, ((3, .6), (7, .4))) - 0.66, seed + 21, 0.10)
    pool, _ = ramp_map(fbm_aniso(S, T, seed + 22, [(3, 8, .6), (6, 16, .4)]),
                       "corrupt_pool", 0.12, 0.88)
    rgb = blend(rgb, pool, pool_m)
    vein = np.abs(fbm(S, T, seed + 30, ((4, .55), (10, .45))) - 0.5)
    rgb = blend(rgb, np.broadcast_to(RAMP["corrupt_pool"][2], rgb.shape).copy(),
                (vein < 0.016) & ~pool_m)
    rgb = blend(rgb, np.broadcast_to(RAMP["charcoal"][0], rgb.shape).copy(), (d2 - d1) < 0.006)
    rgb = blades(rgb, seed + 1, 300, "deadgrass", hmin=5, hmax=11)
    rgb = chunks(rgb, seed + 2, 80, [col("corrupt", 1), col("charcoal", 1)])
    rgb = dots(rgb, seed + 4, 60, [col("corrupt_pool", 3)], 1.5, 3)
    return rgb
def moss_base(seed):
    soil, _ = ramp_map(patch_val(seed), "soil_dark", 0.10, 0.90)
    moss_rgb, _ = ramp_map(patch_val(seed + 40), "moss", 0.10, 0.90)
    m = dither_mask(fbm(S, T, seed + 41, ((3, .55), (8, .45))) - 0.38, seed + 42, 0.16)
    rgb = blend(soil, moss_rgb, m)
    # cushion clusters
    im, dr = stamp_img(rgb); rng = np.random.default_rng(seed + 1)
    for _ in range(420):
        s, t = rng.random(), rng.random(); cx, cy = xy(s, t); w = rng.uniform(8, 22)
        ci = int(rng.integers(1, 5))
        for ox, oy in _offsets(s, t):
            dr.ellipse([cx+ox-w/2, cy+oy-w/4, cx+ox+w/2, cy+oy+w/4], fill=col("moss", ci))
            dr.ellipse([cx+ox-w/4, cy+oy-w/4, cx+ox+w/6, cy+oy-w/12], fill=col("moss", ci + 1))
    rgb = finish(im)
    rgb = dots(rgb, seed + 2, 80, [col("leaf", 3), col("moss", 5)], 1.2, 2.4)
    rgb = pebbles(rgb, seed + 3, 60, wmin=4, wmax=9)
    return rgb
def marsh_base(seed):
    mud = mud_base(seed, puddle_amt=0.55)
    shal = water_field(seed + 50, deep=False, shallow_bed=True)
    m = dither_mask(fbm(S, T, seed + 51, ((3, .6), (8, .4))) - 0.52, seed + 52, 0.14)
    rgb = blend(mud, shal, m)
    alg, _ = ramp_map(patch_val(seed + 53), "algae")
    rgb = blend(rgb, alg, m & dither_mask(fbm(S, T, seed + 54) - 0.60, seed + 55, 0.12))
    rgb = blades(rgb, seed + 1, 420, "lush", hmin=9, hmax=18)
    rgb = dots(rgb, seed + 2, 60, [col("cream", 0)], 1.5, 2.6)
    return rgb

# ---------- asset registry ----------
ASSETS = []
def save_tile(name, category, rgb, note="", material="", variant="", role="tile"):
    path = f"{category}/{name}.png"
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[:, :, :3] = rgb; rgba[:, :, 3] = MASK * 255
    Image.fromarray(rgba, "RGBA").save(os.path.join(ROOT, path), optimize=True)
    ASSETS.append(dict(name=name, path=path, category=category, material=material,
                       variant=variant, role=role, status="candidate", ppu=256,
                       width=W, height=H, pivot=[0.5, 0.5], note=note,
                       credit="fresh procedural authoring; palette direction referenced "
                              "from ch1-env-vfx-256 / ch1-ground-textures-needed audit, "
                              "no pixels copied"))
    return rgb
def save_decal(name, rgba_img, note="", material=""):
    path = f"decals/{name}.png"
    rgba_img.save(os.path.join(ROOT, path), optimize=True)
    ASSETS.append(dict(name=name, path=path, category="decals", material=material,
                       variant="", role="decal_transparent", status="candidate", ppu=256,
                       width=W, height=H, pivot=[0.5, 0.5], note=note,
                       credit="fresh procedural authoring, no pixels copied"))

BASE_DEFS = [
 # name, material, variant, builder, note
 ("grass_meadow_a","grass_meadow","a", lambda: grass_base(1101, density=950), "dominant meadow, weighted highest"),
 ("grass_meadow_b","grass_meadow","b", lambda: grass_base(1102, density=820, tone=(0.20,0.88), flowers=36), "slightly paler, sparse cream flowers"),
 ("grass_meadow_c","grass_meadow","c", lambda: grass_base(1103, density=1080, tone=(0.12,0.80)), "denser, deeper tone"),
 ("grass_meadow_d","grass_meadow","d", lambda: grass_base(1104, density=700, soil_n=70, flowers=90), "flower drift variant, rare"),
 ("grass_lush_a","grass_lush","a", lambda: grass_base(1201, ramp="lush", density=1300, tone=(0.12,0.82)), "damp hollow, dense"),
 ("grass_lush_b","grass_lush","b", lambda: grass_base(1202, ramp="lush", density=1150, flowers=60), "damp, clover-cream flecks"),
 ("grass_dry_a","grass_dry","a", lambda: grass_base(1301, ramp="drygrass", density=560, soil_n=110), "battlefield scrub, sparse straw"),
 ("grass_dry_b","grass_dry","b", lambda: grass_base(1302, ramp="drygrass", density=430, soil_n=170, tone=(0.20,0.90)), "drier, more soil showing"),
 ("grass_worn_a","grass_worn","a", lambda: grass_base(1401, density=520, soil_n=150), "traffic-thinned"),
 ("grass_worn_b","grass_worn","b", lambda: grass_base(1402, density=400, soil_n=220, tone=(0.20,0.88)), "heavily worn, soil dominant patches"),
 ("dirt_loose_a","dirt","a", lambda: dirt_base(2101), "loose soil, clods+pebbles"),
 ("dirt_loose_b","dirt","b", lambda: dirt_base(2102, clod_n=90, crack_n=7, tone=(0.20,0.90)), "drier, cracked"),
 ("dirt_loose_c","dirt","c", lambda: dirt_base(2103, clod_n=170, peb_n=170, tone=(0.10,0.80)), "stony, darker"),
 ("packed_earth_a","packed_earth","a", lambda: packed_base(2201), "yard/path centre, sweep streaks"),
 ("packed_earth_b","packed_earth","b", lambda: packed_base(2202, tone=(0.22,0.90)), "paler, sun-baked"),
 ("packed_earth_c","packed_earth","c", lambda: packed_base(2203, tone=(0.10,0.80), crack_n=6), "darker, cracked"),
 ("mud_wet_a","mud","a", lambda: mud_base(2301, puddle_amt=0.70), "wet mud, puddle sheen, churn"),
 ("mud_wet_b","mud","b", lambda: mud_base(2302, puddle_amt=0.64, churn=40), "wetter, more puddle"),
 ("mud_wet_c","mud","c", lambda: mud_base(2303, puddle_amt=0.78, churn=16), "drying, prints dominant"),
 ("gravel_a","gravel","a", lambda: gravel_base(2401), "dense pebble field"),
 ("gravel_b","gravel","b", lambda: gravel_base(2402, count=850, big=110), "coarser stones"),
 ("gravel_c","gravel","c", lambda: gravel_base(2403, count=1250, big=30), "fine gravel, yard/ford bar"),
 ("cobblestone_a","cobblestone","a", lambda: cobble_field(3101, moss=0.30), "plaza cobble, bevelled stones"),
 ("cobblestone_b","cobblestone","b", lambda: cobble_field(3102, moss=0.55), "mossier mortar"),
 ("cobblestone_c","cobblestone","c", lambda: cobble_field(3103, nx=8, moss=0.18), "smaller setts, regional road grade"),
 ("cobblestone_d","cobblestone","d", lambda: cobble_field(3104, moss=0.45, patched=True), "patched repair stones, rare"),
 ("stone_paving_a","stone_paving","a", lambda: paving_field(3201, moss=0.22), "large slabs, brick offset"),
 ("stone_paving_b","stone_paving","b", lambda: paving_field(3202, ns=2, nt=4, moss=0.35), "bigger slabs, mossy grout"),
 ("stone_paving_c","stone_paving","c", lambda: paving_field(3203, moss=0.5, cracked=True), "cracked, mossy, ruin plaza"),
 ("stone_paving_church","stone_paving","church", lambda: paving_field(3204, ns=2, nt=4, moss=0.08, church=True), "navy inlay motif - church ground only"),
 ("natural_rock_a","natural_rock","a", lambda: rock_field(3301, moss=0.30), "bedrock facets, strata"),
 ("natural_rock_b","natural_rock","b", lambda: rock_field(3302, moss=0.55), "moss in crevices, shaded"),
 ("natural_rock_c","natural_rock","c", lambda: rock_field(3303, moss=0.12), "bare, lichen flecks"),
 ("moss_ground_a","moss","a", lambda: moss_base(3401), "moss cushions over dark soil"),
 ("moss_ground_b","moss","b", lambda: moss_base(3402), "moss carpet variant"),
 ("sand_a","sand_silt","a", lambda: sand_base(4101, dry=True), "dry sand, wind ripples"),
 ("silt_b","sand_silt","b", lambda: sand_base(4102), "river silt, rippled"),
 ("silt_wet_c","sand_silt","c", lambda: sand_base(4103, wet=True), "wet silt, sheen streaks"),
 ("snow_a","snow","a", lambda: snow_base(4201, "fresh"), "fresh muted snow (not pure white)"),
 ("snow_b","snow","b", lambda: snow_base(4202, "trampled"), "trampled, footprints, grit"),
 ("snow_c","snow","c", lambda: snow_base(4203, "patchy"), "patchy melt, grass/dirt showing"),
 ("marble_a","marble","a", lambda: marble_field(5101), "intact slabs, veins, stains"),
 ("marble_b","marble","b", lambda: marble_field(5102, n=3), "smaller slabs"),
 ("marble_cracked_a","marble_cracked","a", lambda: marble_field(5201, cracked=True), "cracks, chips, grass in cracks"),
 ("marble_cracked_b","marble_cracked","b", lambda: marble_field(5202, cracked=True, n=3), "cracked small slabs"),
 ("marble_cracked_c","marble_cracked","c", lambda: marble_field(5203, cracked=True), "cracked variant, rare"),
 ("ash_a","ash","a", lambda: ash_base(6101), "ash crust, charcoal, dead grass"),
 ("ash_b","ash","b", lambda: ash_base(6102), "ash variant"),
 ("ash_c","ash","c", lambda: ash_base(6103, crater=True), "scorched crater centre patches, rare"),
 ("cleansed_a","cleansed","a", lambda: cleansed_base(6201), "pale scar soil, young growth"),
 ("cleansed_b","cleansed","b", lambda: cleansed_base(6202), "cleansed variant"),
 ("cleansed_c","cleansed","c", lambda: cleansed_base(6203), "cleansed variant, more scar"),
 ("corrupted_a","corrupted","a", lambda: corrupted_base(6301), "purple pools/veins - corruption only"),
 ("corrupted_b","corrupted","b", lambda: corrupted_base(6302), "corrupted variant"),
 ("corrupted_c","corrupted","c", lambda: corrupted_base(6303), "corrupted variant"),
 ("water_shallow_a","water_shallow","a", lambda: water_field(7101, deep=False, shallow_bed=True), "sandy bed, caustics"),
 ("water_shallow_b","water_shallow","b", lambda: water_field(7102, deep=False, shallow_bed=True), "shallow variant"),
 ("water_shallow_c","water_shallow","c", lambda: water_field(7103, deep=False), "clear shallow, no bed patches"),
 ("water_deep_a","water_deep","a", lambda: water_field(7201, deep=True), "deep teal, current streaks"),
 ("water_deep_b","water_deep","b", lambda: water_field(7202, deep=True), "deep variant"),
 ("water_deep_c","water_deep","c", lambda: water_field(7203, deep=True), "deep variant"),
 ("marsh_pool_a","marsh_pool","a", lambda: marsh_base(7301), "mud/shallow/algae, reed bases"),
 ("marsh_pool_b","marsh_pool","b", lambda: marsh_base(7302), "marsh variant"),
]
BASE_RGB = {}
def build_bases():
    for name, mat, var, fn, note in BASE_DEFS:
        rgb = field(name, fn)
        BASE_RGB[name] = rgb
        save_tile(name, "materials", rgb, note=note, material=mat, variant=var, role="material_base")
    print(f"bases {len(BASE_DEFS)}")

# ---------- transitions ----------
# Edge dir = side material B occupies: se=s_hi, nw=s_lo, sw=t_hi, ne=t_lo.
# Corner dir = vertex B (convex) / A-notch (concave) occupies: n/e/s/w.
EDGES = ["se", "nw", "sw", "ne"]
CORNERS = {"n": (0, 0), "e": (1, 0), "s": (1, 1), "w": (0, 1)}
def signed(kind, direction, bn=BN):
    if kind == "edge":
        m = {"se": S - 0.5, "nw": 0.5 - S, "sw": T - 0.5, "ne": 0.5 - T}[direction]
    else:
        cs, ct = CORNERS[direction]
        dist = np.sqrt((S - cs) ** 2 + (T - ct) ** 2)
        m = (0.5 - dist) if kind == "convex" else (dist - 0.5)
    return m + bn
def transition_rgb(a_name, b_name, kind, direction, fringe_name=None,
                   fringe_w=0.055, seed=900, bn=BN, kerb=False):
    a, b = BASE_RGB[a_name], BASE_RGB[b_name]
    m = signed(kind, direction, bn)
    rgb = blend(a, b, dither_mask(m, seed, 0.045))
    if fringe_name:
        w = fringe_w * (0.65 + 0.7 * cellhash(S, T, 34, seed + 1))
        rgb = blend(rgb, BASE_RGB[fringe_name], np.abs(m) < w)
        # frayed fringe edge: sprinkle fringe clusters just outside band
        rgb = blend(rgb, BASE_RGB[fringe_name],
                    (np.abs(m) < w * 1.9) & (cellhash(S, T, 44, seed + 2) > 0.78))
    if kerb:
        rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][0], rgb.shape).copy(), np.abs(m) < 0.012)
        rgb = blend(rgb, np.broadcast_to(RAMP["stone"][5], rgb.shape).copy(),
                    (np.abs(m) >= 0.012) & (np.abs(m) < 0.024) & (m < 0))
    return rgb

TRANS_PAIRS = [
 # a, b, a_base, b_base, fringe, fringe_w, kerb, edge_b_variant
 ("grass","dirt","grass_meadow_a","dirt_loose_a",None,0,False,("grass_meadow_b","dirt_loose_b")),
 ("dirt","cobble","dirt_loose_a","cobblestone_a","gravel_c",0.05,False,("dirt_loose_b","cobblestone_b")),
 ("grass","cobble","grass_meadow_a","cobblestone_a","packed_earth_a",0.045,True,None),
 ("gravel","dirt","gravel_a","dirt_loose_a",None,0,False,None),
 ("grass","mud","grass_meadow_a","mud_wet_a","silt_wet_c",0.05,False,None),
 ("grass","paving","grass_meadow_a","stone_paving_a","gravel_c",0.04,True,None),  # natural->constructed
 ("grass","packed","grass_meadow_a","packed_earth_a",None,0,False,None),
 ("packed","cobble","packed_earth_a","cobblestone_a","gravel_c",0.04,True,None),
 ("rock","paving","natural_rock_a","stone_paving_a","moss_ground_a",0.04,False,None),
]
def build_transitions():
    n0 = len(ASSETS)
    for pi, (a, b, ab, bb, fringe, fw, kerb, bvar) in enumerate(TRANS_PAIRS):
        seed = 900 + pi * 37
        for d in EDGES:
            rgb = transition_rgb(ab, bb, "edge", d, fringe, fw, seed)
            save_tile(f"trans_{a}_{b}_edge_{d}", "transitions", rgb,
                      note=f"{b} occupies {d} side; irregular boundary, "
                           f"{'fringe '+fringe if fringe else 'direct fray'}; pure {a}/{b} at opposite edges",
                      material=f"{a}->{b}", role="transition_edge")
            if bvar:
                rgb = transition_rgb(bvar[0], bvar[1], "edge", d, fringe, fw, seed + 5, bn=BN2)
                save_tile(f"trans_{a}_{b}_edge_{d}_b", "transitions", rgb,
                          note="b-variant straight edge (use in b runs; corners are a-profile)",
                          material=f"{a}->{b}", variant="b", role="transition_edge")
        for kind in ("convex", "concave"):
            for d in CORNERS:
                rgb = transition_rgb(ab, bb, kind, d, fringe, fw, seed)
                save_tile(f"trans_{a}_{b}_{kind}_{d}", "transitions", rgb,
                          note=f"{kind} corner at {d} vertex; profile matches edge tiles",
                          material=f"{a}->{b}", role=f"transition_{kind}")
    print(f"transitions {len(ASSETS)-n0}")

def build_water_edges():
    n0 = len(ASSETS)
    # bank chain: grass -> wet silt -> shallow -> deep, water on B side
    def bank(kind, direction, bn=BN):
        m = signed(kind, direction, bn)  # >0 water side, boundary at 0
        rgb = BASE_RGB["grass_meadow_a"].copy()
        rgb = blend(rgb, BASE_RGB["silt_wet_c"], dither_mask(m + 0.20, 1201, 0.04))
        rgb = blend(rgb, BASE_RGB["water_shallow_a"], dither_mask(m + 0.02, 1202, 0.04))
        foam = (np.abs(m + 0.02) < 0.014) & (cellhash(S, T, 52, 1204) > 0.40)
        rgb = blend(rgb, np.broadcast_to(RAMP["water_hi"][3], rgb.shape).copy(), foam)
        return rgb
    for d in EDGES:
        save_tile(f"bank_chain_edge_{d}", "water", bank("edge", d),
                  note="grass->wet silt->shallow (deep via shallow-deep tiles); water on "+d+" side; foam line",
                  material="grass->water", role="water_bank_edge")
        save_tile(f"bank_chain_edge_{d}_b", "water", bank("edge", d, BN2),
                  note="b-variant bank chain straight edge", material="grass->water",
                  variant="b", role="water_bank_edge")
    for kind in ("convex", "concave"):
        for d in CORNERS:
            save_tile(f"bank_chain_{kind}_{d}", "water", bank(kind, d),
                      note=f"bank chain {kind} corner at {d} vertex",
                      material="grass->water", role=f"water_bank_{kind}")
    for d in EDGES:  # shallow -> deep for wide water
        m = signed("edge", d)
        rgb = blend(BASE_RGB["water_shallow_a"], BASE_RGB["water_deep_a"],
                    dither_mask(m, 1210, 0.05))
        foam = (np.abs(m) < 0.014) & (cellhash(S, T, 52, 1211) > 0.45)
        rgb = blend(rgb, np.broadcast_to(RAMP["water_hi"][3], rgb.shape).copy(), foam)
        save_tile(f"trans_shallow_deep_edge_{d}", "water", rgb,
                  note="deep on "+d+" side; foam flecks on boundary",
                  material="shallow->deep", role="water_transition_edge")
    print(f"water edges {len(ASSETS)-n0}")

# ---------- roads ----------
def seg_dist(p1, p2):
    ax, ay = p1; bx, by = p2
    dx, dy = bx - ax, by - ay
    tt = np.clip(((S - ax) * dx + (T - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.sqrt((S - (ax + tt * dx)) ** 2 + (T - (ay + tt * dy)) ** 2)
def road_dist(shape, direction="se"):
    # se = runs along s axis; sw = along t axis. Arms from centre (0.5,0.5).
    arms = {"se": [(0, .5), (1, .5)], "sw": [(.5, 0), (.5, 1)],
            "n": [(.5, 0)], "e": [(1, .5)], "s": [(.5, 1)], "w": [(0, .5)]}
    if shape == "straight":
        a, b = arms[direction]; return seg_dist(a, b)
    if shape == "cross":
        return np.minimum(seg_dist((0, .5), (1, .5)), seg_dist((.5, 0), (.5, 1)))
    if shape == "corner":  # direction = two arm letters, e.g. "es"
        return np.minimum(seg_dist((.5, .5), arms[direction[0]][0]),
                          seg_dist((.5, .5), arms[direction[1]][0]))
    if shape == "tee":  # direction = missing arm
        ds = [seg_dist((.5, .5), arms[a][0]) for a in "nesw" if a != direction]
        return np.minimum(np.minimum(ds[0], ds[1]), ds[2])
    if shape == "end":
        return seg_dist((.5, .5), arms[direction][0])
    raise ValueError(shape)

ROAD_TYPES = {
 # key: surface base, outside, halfwidth, fringe, wiggle, ruts, kerb, ditch
 "regional": dict(surf="cobblestone_c", out="grass_meadow_a", w=0.30, fringe="gravel_c",
                  wig=0.012, ruts=False, kerb=True, ditch=True),
 "local":    dict(surf="packed_earth_a", out="grass_meadow_a", w=0.235, fringe="gravel_c",
                  wig=0.02, ruts=True, kerb=False, ditch=False),
 "desire":   dict(surf="grass_worn_a", out="grass_meadow_a", w=0.15, fringe="dirt_loose_a",
                  wig=0.05, ruts=False, kerb=False, ditch=False),
 "service":  dict(surf="mud_wet_a", out="dirt_loose_a", w=0.21, fringe="packed_earth_a",
                  wig=0.03, ruts=True, kerb=False, ditch=False),
}
def road_rgb(kind, shape, direction, variant="a"):
    cfg = ROAD_TYPES[kind]
    surf_name = cfg["surf"]
    if variant == "b":
        surf_name = {"regional": "cobblestone_a", "local": "packed_earth_b",
                     "desire": "grass_worn_b", "service": "mud_wet_b"}[kind]
    dist = road_dist(shape, direction) + BN * cfg["wig"] / 0.075 * 0.5
    rgb = BASE_RGB[cfg["out"]].copy()
    # shoulder fringe
    rgb = blend(rgb, BASE_RGB[cfg["fringe"]],
                dither_mask(cfg["w"] + 0.055 - dist, 2100, 0.05))
    rgb = blend(rgb, BASE_RGB[surf_name], dither_mask(cfg["w"] - dist, 2101, 0.035))
    if kind == "desire":  # worn dirt centre fraying into grass
        rgb = blend(rgb, BASE_RGB["dirt_loose_a"],
                    dither_mask(cfg["w"] * 0.34 - dist, 2102, 0.09))
    if cfg["ruts"]:
        rut = np.abs(dist - cfg["w"] * 0.48) < 0.014
        rgb = blend(rgb, np.broadcast_to(RAMP["mud" if kind == "service" else "dirt"][1],
                                         rgb.shape).copy(), rut)
        rgb = blend(rgb, np.broadcast_to(RAMP["packed"][3], rgb.shape).copy(),
                    (np.abs(dist - cfg["w"] * 0.48 + 0.024) < 0.008) & (cellhash(S, T, 40, 2106) > 0.4))
        centre = dist < 0.035  # grassy/worn centre ridge
        rgb = blend(rgb, BASE_RGB["grass_worn_a"] if kind == "local" else BASE_RGB["packed_earth_a"],
                    centre & (cellhash(S, T, 40, 2103) > 0.3))
    if cfg["kerb"]:
        rgb = blend(rgb, np.broadcast_to(RAMP["stone"][4], rgb.shape).copy(),
                    np.abs(dist - cfg["w"]) < 0.011)
        rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][0], rgb.shape).copy(),
                    (np.abs(dist - cfg["w"]) >= 0.016) & (np.abs(dist - cfg["w"]) < 0.028))
    if cfg["ditch"] and shape == "straight":
        # drainage ditch on the downhill (t_hi for se-run / s_hi for sw-run) side only
        side = (T > 0.5) if direction == "se" else (S > 0.5)
        ditch = side & (dist > cfg["w"] + 0.07) & (dist < cfg["w"] + 0.13)
        rgb = blend(rgb, BASE_RGB["mud_wet_c"], ditch)
        rgb = blend(rgb, np.broadcast_to(RAMP["puddle"][1], rgb.shape).copy(),
                    ditch & (cellhash(S, T, 36, 2104) > 0.62))
    if shape in ("cross", "tee", "corner"):  # worn junction apron
        dc = np.sqrt((S - 0.5) ** 2 + (T - 0.5) ** 2)
        rgb = blend(rgb, BASE_RGB["packed_earth_b"] if kind != "regional" else BASE_RGB["cobblestone_d"],
                    (dc < cfg["w"] * 0.85) & (cellhash(S, T, 38, 2105) > 0.45))
    return rgb
def build_roads():
    n0 = len(ASSETS)
    for kind in ROAD_TYPES:
        for axis in ("se", "sw"):
            for var in ("a", "b"):
                save_tile(f"road_{kind}_straight_{axis}_{var}", "roads",
                          road_rgb(kind, "straight", axis, var),
                          note=f"{kind} road running {axis}; shoulders"
                               + (", ruts+centre ridge" if ROAD_TYPES[kind]['ruts'] else "")
                               + (", kerb+ditch downhill side" if ROAD_TYPES[kind]['kerb'] else ""),
                          material=f"road_{kind}", variant=var, role="road_straight")
        for corner in ("ne", "es", "sw", "wn"):
            save_tile(f"road_{kind}_corner_{corner}", "roads",
                      road_rgb(kind, "corner", corner),
                      note=f"{kind} bend, arms to {corner[0]} and {corner[1]} vertices; worn apron",
                      material=f"road_{kind}", role="road_corner")
        if kind in ("regional", "local"):
            for missing in "nesw":
                save_tile(f"road_{kind}_tee_no{missing}", "roads",
                          road_rgb(kind, "tee", missing),
                          note=f"{kind} T-junction, no arm to {missing}; flared worn apron",
                          material=f"road_{kind}", role="road_tee")
        save_tile(f"road_{kind}_cross", "roads", road_rgb(kind, "cross", "se"),
                  note=f"{kind} crossroads; worn junction apron",
                  material=f"road_{kind}", role="road_cross")
        for end in ("e", "s"):
            save_tile(f"road_{kind}_end_{end}", "roads", road_rgb(kind, "end", end),
                      note=f"{kind} road end/apron, arm to {end} (gate/yard threshold)",
                      material=f"road_{kind}", role="road_end")
    print(f"roads {len(ASSETS)-n0}")

# ---------- slope / cliff / terrace trim ----------
def edge_dist(direction):
    return {"se": 1 - S, "nw": S, "sw": 1 - T, "ne": T,
            "s": np.minimum(1 - S, 1 - T), "n": np.minimum(S, T),
            "e": np.minimum(1 - S, T), "w": np.minimum(S, 1 - T)}[direction]
def trim_rgb(kind, direction):
    d = edge_dist(direction) + BN * 0.35
    grass = BASE_RGB["grass_meadow_a"]
    if kind == "slope":
        rgb = grass.copy()
        rgb = blend(rgb, BASE_RGB["natural_rock_b"], dither_mask(0.42 - d, 3100, 0.06))
        rgb = blend(rgb, BASE_RGB["dirt_loose_a"], dither_mask(0.26 - d, 3101, 0.06))
        rgb = blend(rgb, BASE_RGB["grass_lush_a"], dither_mask(0.09 - d, 3102, 0.04))
        rgb = blend(rgb, BASE_RGB["gravel_a"],
                    (np.abs(d - 0.44) < 0.035) & (cellhash(S, T, 40, 3103) > 0.35))  # foot rubble
    elif kind == "cliff":
        rgb = grass.copy()
        rgb = blend(rgb, BASE_RGB["gravel_a"], dither_mask(0.40 - d, 3110, 0.04))  # foot rubble
        face, _ = ramp_map(0.35 + 0.65 * np.clip(d / 0.30, 0, 1) *
                           (0.6 + 0.4 * cellhash(S, T, 44, 3111)), "rock", 0.05, 0.95)
        strata = (np.sin(6.283 * (d * 7 + 1.3 * fbm(S, T, 3112, ((4, .6), (9, .4))))) > 0.72)
        face = blend(face, np.broadcast_to(RAMP["rock"][0], face.shape).copy(), strata)
        rgb = blend(rgb, face, dither_mask(0.30 - d, 3113, 0.03))
        rgb = blend(rgb, np.broadcast_to(RAMP["stone"][4], rgb.shape).copy(),
                    (d > 0.045) & (d < 0.070))  # top lip highlight
        rgb = blend(rgb, BASE_RGB["grass_meadow_a"], dither_mask(0.045 - d, 3114, 0.03))
        rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][0], rgb.shape).copy(),
                    (np.abs(d - 0.315) < 0.014))  # foot shadow line
    else:  # terrace steps: 3 treads descending away from direction edge
        rgb = grass.copy()
        rgb = blend(rgb, BASE_RGB["stone_paving_a"], dither_mask(0.42 - d, 3120, 0.03))
        for k, dd in enumerate((0.14, 0.28, 0.42)):
            rgb = blend(rgb, np.broadcast_to(RAMP["mortar"][0], rgb.shape).copy(),
                        np.abs(d - dd) < 0.013)  # riser shadow
            rgb = blend(rgb, np.broadcast_to(RAMP["stone"][4], rgb.shape).copy(),
                        (d > dd - 0.028) & (d < dd - 0.013))  # tread nosing highlight
        rgb = blend(rgb, BASE_RGB["grass_meadow_a"], dither_mask(0.10 - d, 3121, 0.03))
    return rgb
def build_trim():
    n0 = len(ASSETS)
    for kind in ("slope", "cliff"):
        for d in EDGES:
            save_tile(f"{kind}_skirt_edge_{d}" if kind == "slope" else f"cliff_trim_edge_{d}",
                      "terrain-trim", trim_rgb(kind, d),
                      note=f"{kind} band along {d} edge; high ground at {d}, foot rubble/shadow, grass beyond",
                      material=kind, role=f"{kind}_edge")
        for d in CORNERS:
            save_tile(f"{kind}_skirt_corner_{d}" if kind == "slope" else f"cliff_trim_corner_{d}",
                      "terrain-trim", trim_rgb(kind, d),
                      note=f"{kind} corner at {d} vertex", material=kind, role=f"{kind}_corner")
    for d in EDGES:
        save_tile(f"terrace_steps_edge_{d}", "terrain-trim", trim_rgb("steps", d),
                  note=f"3 stone treads descending away from {d} edge; height is data, steps are the read",
                  material="terrace_steps", role="steps_edge")
    print(f"trim {len(ASSETS)-n0}")

# ---------- decals (transparent, hard alpha) ----------
def decal_canvas():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)
def blob_points(rng, cx, cy, rx, ry, n=14, rough=0.35):
    pts = []
    for k in range(n):
        a = k / n * 6.283
        r = 1 + rng.uniform(-rough, rough)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    return pts
def build_decals():
    n0 = len(ASSETS)
    # foundation aprons: diamond ring (full + inset), stone + packed
    for name, inset, base, tick in [
            ("foundation_apron_stone", 0.0, "stone", col("mortar", 0)),
            ("foundation_apron_stone_inset", 0.16, "stone", col("mortar", 0)),
            ("foundation_apron_packed", 0.0, "packed", col("packed", 0)),
            ("foundation_apron_packed_inset", 0.16, "packed", col("packed", 0))]:
        im, dr = decal_canvas(); rng = np.random.default_rng(hash(name) % 10000)
        cx, cy = 256, 128
        rx, ry = 256 * (1 - inset), 128 * (1 - inset)
        band = 42
        outer = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
        inner = [(cx, cy - ry + band), (cx + rx - band * 2, cy),
                 (cx, cy + ry - band), (cx - rx + band * 2, cy)]
        dr.polygon(outer, fill=col(base, 2) + (255,))
        # slab variation dots + ticks along ring
        for k in range(320):
            e = int(rng.integers(0, 4)); f = rng.random(); rr = rng.uniform(0.84, 0.985)
            ex = outer[e][0] + (outer[(e+1) % 4][0] - outer[e][0]) * f
            ey = outer[e][1] + (outer[(e+1) % 4][1] - outer[e][1]) * f
            px = cx + (ex - cx) * rr; py = cy + (ey - cy) * rr
            dr.ellipse([px-5, py-2, px+5, py+2],
                       fill=col(base, int(rng.integers(1, 5))) + (255,))
        for k in range(16):
            a = k / 16 * 6.283
            p1 = (cx + math.cos(a) * rx * 0.99, cy + math.sin(a) * ry * 0.99)
            p2 = (cx + math.cos(a) * rx * 0.82, cy + math.sin(a) * ry * 0.82)
            dr.line([p1, p2], fill=tick + (255,), width=3)
        for k in range(70):  # moss flecks on the ring only
            e = int(rng.integers(0, 4)); f = rng.random(); rr = rng.uniform(0.85, 0.98)
            ex = outer[e][0] + (outer[(e+1) % 4][0] - outer[e][0]) * f
            ey = outer[e][1] + (outer[(e+1) % 4][1] - outer[e][1]) * f
            px = cx + (ex - cx) * rr; py = cy + (ey - cy) * rr
            dr.ellipse([px-3, py-2, px+3, py+2], fill=col("moss", 2) + (255,))
        dr.polygon(inner, fill=(0, 0, 0, 0))
        # hard-alpha: clear interior fully (polygon fill above may leave ring AA-free)
        arr = np.asarray(im).copy()
        ii, jj = np.mgrid[0:H, 0:W]
        inside = (np.abs(jj - cx) / max(rx - band * 2, 1) + np.abs(ii - cy) / max(ry - band, 1)) < 1
        arr[inside] = (0, 0, 0, 0)
        arr[~MASK] = (0, 0, 0, 0)
        save_decal(name, Image.fromarray(arr, "RGBA"),
                   note="building foundation apron ring; transparent centre for footprint; "
                        "place under walls, contact shadow decal on top of ground",
                   material="foundation")
    # threshold slab
    im, dr = decal_canvas()
    dr.polygon([(256, 74), (364, 128), (256, 182), (148, 128)], fill=col("stone", 3) + (255,))
    dr.polygon([(256, 86), (340, 128), (256, 170), (172, 128)], fill=col("stone", 4) + (255,))
    dr.line([(148, 128), (364, 128)], fill=col("mortar", 0) + (255,), width=3)
    dr.line([(256, 74), (256, 182)], fill=col("mortar", 1) + (255,), width=2)
    save_decal("threshold_slab", im, note="door/gate/shrine threshold slab, worn centre",
               material="foundation")
    # contact shadows: hard-alpha dithered blobs (density gradient, no semi alpha)
    for name, rx, ry, seed in [("contact_shadow_s", 70, 34, 41), ("contact_shadow_m", 120, 58, 42),
                               ("contact_shadow_l", 185, 88, 43)]:
        im, dr = decal_canvas(); rng = np.random.default_rng(seed)
        for _ in range(2600):
            a = rng.uniform(0, 6.283); rr = math.sqrt(rng.random())
            if rng.random() > (1 - rr * rr) * 1.15:
                continue
            px = 256 + math.cos(a) * rx * rr; py = 138 + math.sin(a) * ry * rr
            dr.ellipse([px-3, py-2, px+3, py+2], fill=(35, 32, 28, 255))
        arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
        save_decal(name, Image.fromarray(arr, "RGBA"), note="dithered contact shadow (hard alpha); integrator may "
                                  "tint/alpha via material if softer shadow wanted",
                   material="shadow")
    # wall shadow strips along south edges (light from north)
    for name, edges in [("wall_shadow_se", ["se"]), ("wall_shadow_sw", ["sw"]),
                        ("wall_shadow_south", ["se", "sw"])]:
        im, dr = decal_canvas(); rng = np.random.default_rng(50 + len(name))
        arr = np.zeros((H, W, 4), np.uint8)
        d = np.minimum(*[edge_dist(e) for e in edges]) if len(edges) > 1 else edge_dist(edges[0])
        dens = np.clip(1 - d / 0.20, 0, 1)
        keep = (cellhash(S, T, 90, 51) < dens * 0.92) & MASK & (d < 0.20)
        arr[keep] = (35, 32, 28, 255)
        save_decal(name, Image.fromarray(arr, "RGBA"),
                   note="building wall shadow band on south edge(s), dithered falloff",
                   material="shadow")
    # crack / moss / puddle / litter / flower / stressed / burn / straw decals
    def blob_decal(name, seed, fill_colors, dot_colors, note, material, rx=150, ry=72, dots_n=240):
        im, dr = decal_canvas(); rng = np.random.default_rng(seed)
        cx, cy = 256 + rng.uniform(-30, 30), 128 + rng.uniform(-14, 14)
        dr.polygon(blob_points(rng, cx, cy, rx, ry), fill=fill_colors[0] + (255,))
        for _ in range(dots_n):
            a = rng.uniform(0, 6.283); rr = math.sqrt(rng.random()) * 0.92
            px = cx + math.cos(a) * rx * rr; py = cy + math.sin(a) * ry * rr
            c = dot_colors[rng.integers(0, len(dot_colors))]
            w = rng.uniform(4, 13)
            dr.ellipse([px-w/2, py-w/4, px+w/2, py+w/4], fill=c + (255,))
        arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
        save_decal(name, Image.fromarray(arr, "RGBA"), note=note, material=material)
    for i, seed in enumerate((601, 602, 603, 604)):
        im, dr = decal_canvas(); rng = np.random.default_rng(seed)
        # branching crack from centre-ish, transparent elsewhere
        def walk(px, py, ang, n, wdt):
            pts = [(px, py)]
            for _ in range(n):
                ang += rng.uniform(-0.5, 0.5)
                px += math.cos(ang) * rng.uniform(14, 30); py += math.sin(ang) * rng.uniform(7, 15)
                pts.append((px, py))
            dr.line([(x+2, y+2) for x, y in pts], fill=col("stone", 5) + (255,), width=wdt)
            dr.line(pts, fill=col("mortar", 0) + (255,), width=wdt)
            return pts
        pts = walk(110, 92, rng.uniform(-0.3, 0.3), 11, 5)
        walk(*pts[4], rng.uniform(0.6, 1.4), 5, 3)
        walk(*pts[6], rng.uniform(-1.4, -0.6), 5, 3)
        arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
        save_decal(f"crack_decal_{'abcd'[i]}", Image.fromarray(arr, "RGBA"),
                   note="crack overlay to break marble/paving repetition; rotate by placement only if light survives",
                   material="crack")
    for i, seed in enumerate((611, 612, 613)):
        blob_decal(f"moss_patch_{'abc'[i]}", seed, [col("moss", 1)],
                   [col("moss", 2), col("moss", 3), col("moss", 4), col("moss", 5)],
                   "moss cushion patch, shaded stone/soil", "moss")
    for i, seed in enumerate((621, 622, 623)):
        im, dr = decal_canvas(); rng = np.random.default_rng(seed)
        dr.polygon(blob_points(rng, 256, 128, 150, 70), fill=col("mud", 0) + (255,))
        dr.polygon(blob_points(rng, 256, 126, 138, 62), fill=col("puddle", 1) + (255,))
        for _ in range(26):
            px, py = rng.uniform(150, 362), rng.uniform(88, 168)
            L = rng.uniform(18, 54)
            dr.line([px-L/2, py-L/4, px+L/2, py+L/4], fill=col("puddle", 2) + (255,), width=3)
        arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
        save_decal(f"puddle_{'abc'[i]}", Image.fromarray(arr, "RGBA"),
                   note="puddle with mud rim and sky streaks; no hazard colour", material="puddle")
    for i, seed in enumerate((631, 632, 633)):
        blob_decal(f"leaf_litter_{'abc'[i]}", seed, [col("soil_dark", 1)],
                   [col("leaf", 0), col("leaf", 1), col("leaf", 2), col("leaf", 3)],
                   "leaf litter under trees/forest margin", "litter")
    for i, seed in enumerate((641, 642)):
        blob_decal(f"flower_drift_{'ab'[i]}", seed, [col("grass", 2)],
                   [col("grass", 4), col("grass", 5), col("cream", 0), col("cream", 1)],
                   "muted cream flower drift in unmown grass (no red/purple)", "flowers",
                   dots_n=170)
    for i, seed in enumerate((651, 652)):
        im, dr = decal_canvas(); rng = np.random.default_rng(seed)
        dr.polygon(blob_points(rng, 256, 128, 170, 80), fill=col("dirt", 1) + (255,))
        rgb = np.asarray(im)[:, :, :3].copy()
        rgb = blades(rgb, seed + 1, 950, "deadgrass", hmin=5, hmax=11)
        arr = np.asarray(im).copy(); arr[:, :, :3] = rgb; arr[~MASK] = (0, 0, 0, 0)
        # keep blades only inside blob: alpha from original
        save_decal(f"stressed_grass_{'ab'[i]}", Image.fromarray(arr, "RGBA"),
                   note="corruption-front stressed grass (no purple in decal itself)",
                   material="stressed")
    for i, seed in enumerate((661, 662)):
        blob_decal(f"burn_scar_{'ab'[i]}", seed, [col("charcoal", 1)],
                   [col("charcoal", 0), col("ash", 1), col("ash", 3)],
                   "burn scar, charcoal chunks; no ember red", "burn")
    for i, seed in enumerate((671, 672)):
        im, dr = decal_canvas(); rng = np.random.default_rng(seed)
        for _ in range(420):
            px, py = rng.normal(256, 105), rng.normal(128, 48)
            if abs(px-256)/256 + abs(py-128)/128 > 0.95:
                continue
            a = rng.uniform(0, 6.283); L = rng.uniform(9, 24)
            dr.line([px, py, px+math.cos(a)*L, py+math.sin(a)*L*0.5],
                    fill=col("drygrass", int(rng.integers(3, 6))) + (255,), width=2)
        arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
        save_decal(f"straw_scatter_{'ab'[i]}", Image.fromarray(arr, "RGBA"),
                   note="threshing/yard straw scatter", material="straw")
    # rut + drainage strip decals (periodic endpoints)
    for axis in ("se", "sw"):
        for var, seed in (("a", 681), ("b", 682)):
            im, dr = decal_canvas(); rng = np.random.default_rng(seed + (axis == "sw"))
            for off in (-34, 34):
                pts = []
                for k in range(17):
                    f = k / 16
                    wig = math.sin(f * 6.283 * 2 + seed) * 4
                    if axis == "se":
                        pts.append((f * 512, 128 + f * 0 + off * 0.5 + wig + (f - 0.5) * 0))
                        pts[-1] = (128 + f * 256 + off * -0.45, 64 + f * 128 + off * 0.9 + wig)
                    else:
                        pts.append((384 - f * 256 + off * 0.45, 64 + f * 128 + off * 0.9 + wig))
                dr.line(pts, fill=col("dirt", 0) + (255,), width=7)
                dr.line([(x, y-3) for x, y in pts], fill=col("packed", 4) + (255,), width=2)
            arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
            save_decal(f"wheel_ruts_{axis}_{var}", Image.fromarray(arr, "RGBA"),
                       note=f"wheel rut pair running {axis}; never flip directional wear",
                       material="ruts")
        im, dr = decal_canvas(); rng = np.random.default_rng(690 + (axis == "sw"))
        pts = []
        for k in range(17):
            f = k / 16; wig = math.sin(f * 6.283 * 2) * 3
            pts.append((128 + f * 256, 64 + f * 128 + wig) if axis == "se"
                       else (384 - f * 256, 64 + f * 128 + wig))
        dr.line(pts, fill=col("mud", 0) + (255,), width=13)
        dr.line(pts, fill=col("puddle", 1) + (255,), width=6)
        for (px, py) in pts[::3]:
            dr.ellipse([px-13, py-4, px-7, py+1], fill=col("stone", 2) + (255,))
            dr.ellipse([px+7, py-1, px+13, py+4], fill=col("stone", 1) + (255,))
        arr = np.asarray(im).copy(); arr[~MASK] = (0, 0, 0, 0)
        save_decal(f"drainage_ditch_{axis}", Image.fromarray(arr, "RGBA"),
                   note=f"drainage ditch strip running {axis}; run downhill to ford/pond",
                   material="drainage")
    # shoulder fringe decals + foam edges
    for d in EDGES:
        arr = np.zeros((H, W, 4), np.uint8)
        dist = edge_dist(d)
        band = (dist < 0.16) & MASK
        base = BASE_RGB["grass_worn_a"]
        keep = band & (cellhash(S, T, 46, 701) > dist / 0.16 * 0.85)
        arr[keep, :3] = base[keep]; arr[keep, 3] = 255
        save_decal(f"shoulder_fringe_{d}", Image.fromarray(arr, "RGBA"),
                   note=f"worn grass fringe along {d} edge (road/path shoulder)",
                   material="fringe")
        arr = np.zeros((H, W, 4), np.uint8)
        m = signed("edge", d)
        foam = (np.abs(m) < 0.020) & (cellhash(S, T, 54, 702) > 0.32) & MASK
        arr[foam, :3] = RAMP["water_hi"][3]; arr[foam, 3] = 255
        fleck = (np.abs(m) < 0.055) & (cellhash(S, T, 60, 703) > 0.86) & MASK
        arr[fleck, :3] = RAMP["water_hi"][2]; arr[fleck, 3] = 255
        save_decal(f"foam_edge_{d}", Image.fromarray(arr, "RGBA"),
                   note=f"static foam line for {d} water edge (animated version owed)",
                   material="foam")
    print(f"decals {len(ASSETS)-n0}")

# ---------- contact sheets + field proofs ----------
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def load_asset(a):
    return Image.open(os.path.join(ROOT, a["path"])).convert("RGBA")
def contact_sheet(assets, out, cols=6, tw=256, bg=(24, 26, 28)):
    th = tw // 2; label = 20
    rows = math.ceil(len(assets) / cols)
    sheet = Image.new("RGB", (cols * tw, rows * (th + label)), bg)
    dr = ImageDraw.Draw(sheet); font = ImageFont.truetype(FONT, 13)
    for i, a in enumerate(assets):
        cx, cy = (i % cols) * tw, (i // cols) * (th + label)
        im = load_asset(a).resize((tw, th), Image.NEAREST)
        sheet.paste(im, (cx, cy), im)
        dr.text((cx + 4, cy + th + 3), a["name"][:38], fill=(220, 220, 210), font=font)
    sheet.save(os.path.join(ROOT, "proofs", out), optimize=True)
    return out
def place(canvas, img, i, j, ox, oy):
    # tile (i=s index, j=t index): origin offset i*(256,128)+j*(-256,128)
    canvas.alpha_composite(img, (ox + (i - j) * 256, oy + (i + j) * 128))
def field_proof(pick, n, out, scale=0.5):
    # pick(i,j)->asset name; canvas sized for n x n diamond field
    cw, ch = n * 512, n * 256
    canvas = Image.new("RGBA", (cw, ch), (18, 20, 22, 255))
    by_name = {a["name"]: a for a in ASSETS}
    cache = {}
    for i in range(n):
        for j in range(n):
            name = pick(i, j)
            if name not in cache:
                cache[name] = load_asset(by_name[name])
            place(canvas, cache[name], i, j, (n - 1) * 256, 0)
    if scale != 1:
        canvas = canvas.resize((int(cw * scale), int(ch * scale)), Image.NEAREST)
    canvas.convert("RGB").save(os.path.join(ROOT, "proofs", out), optimize=True)
    return out
def weighted(names_weights, seed):
    rng = np.random.default_rng(seed)
    names = [n for n, w in names_weights]; p = np.array([w for n, w in names_weights], float)
    p /= p.sum()
    grid = {}
    def pick(i, j):
        if (i, j) not in grid:
            grid[(i, j)] = names[rng.choice(len(names), p=p)]
        return grid[(i, j)]
    return pick
def build_proofs():
    mats = [a for a in ASSETS if a["category"] == "materials"]
    trans = [a for a in ASSETS if a["category"] in ("transitions", "water")]
    roads = [a for a in ASSETS if a["category"] in ("roads", "terrain-trim")]
    decals = [a for a in ASSETS if a["category"] == "decals"]
    contact_sheet(mats, "contact_materials.png", cols=6)
    contact_sheet(mats, "contact_materials_white.png", cols=6, bg=(238, 238, 232))
    contact_sheet(trans, "contact_transitions.png", cols=8, tw=192)
    contact_sheet(roads, "contact_roads_trim.png", cols=8, tw=192)
    contact_sheet(decals, "contact_decals.png", cols=6, bg=(52, 58, 48))
    # grayscale materials (value hierarchy / quiet combat ground)
    g = Image.open(os.path.join(ROOT, "proofs/contact_materials.png")).convert("L")
    g.save(os.path.join(ROOT, "proofs/contact_materials_grayscale.png"), optimize=True)
    # repetition proofs: 3x3 single-variant + large mixed-variant fields
    field_proof(lambda i, j: "grass_meadow_a", 3, "proof_3x3_grass.png", scale=0.75)
    field_proof(lambda i, j: "dirt_loose_a", 3, "proof_3x3_dirt.png", scale=0.75)
    field_proof(lambda i, j: "cobblestone_a", 3, "proof_3x3_cobble.png", scale=0.75)
    field_proof(lambda i, j: "stone_paving_a", 3, "proof_3x3_plaza.png", scale=0.75)
    field_proof(weighted([("grass_meadow_a", .45), ("grass_meadow_b", .25),
                          ("grass_meadow_c", .20), ("grass_meadow_d", .10)], 11),
                7, "field_grass_7x7.png")
    field_proof(weighted([("dirt_loose_a", .5), ("dirt_loose_b", .3), ("dirt_loose_c", .2)], 12),
                7, "field_dirt_7x7.png")
    field_proof(weighted([("cobblestone_a", .5), ("cobblestone_b", .3),
                          ("cobblestone_c", .12), ("cobblestone_d", .08)], 13),
                7, "field_cobble_7x7.png")
    field_proof(weighted([("stone_paving_a", .55), ("stone_paving_b", .3),
                          ("stone_paving_c", .15)], 14),
                7, "field_plaza_7x7.png")
    # mixed scene: cobble plaza block in grass with autotile ring + road + apron
    def scene(i, j):
        # plaza cells i,j in 3..5 ; ring transitions; local road along j=1 row (se run)
        if j == 1 and i not in (3, 4, 5):
            return "road_local_straight_se_a" if i % 2 == 0 else "road_local_straight_se_b"
        if j == 1:
            return "road_regional_straight_se_a"
        in_i, in_j = 3 <= i <= 5, 3 <= j <= 5
        if in_i and in_j:
            return ["cobblestone_a", "cobblestone_b", "stone_paving_a"][(i + j) % 3]
        if not (2 <= i <= 6 and 2 <= j <= 6):
            return ["grass_meadow_a", "grass_meadow_b", "grass_meadow_c"][(i * 3 + j) % 3]
        # ring: B=cobble toward plaza
        di = 0 if in_i else (1 if i < 3 else -1)   # plaza is +s side if i<3
        dj = 0 if in_j else (1 if j < 3 else -1)
        if di and dj:
            corner = {(1, 1): "s", (1, -1): "e", (-1, 1): "w", (-1, -1): "n"}[(di, dj)]
            return f"trans_grass_cobble_convex_{corner}"
        if di:
            return "trans_grass_cobble_edge_se" if di > 0 else "trans_grass_cobble_edge_nw"
        if dj:
            return "trans_grass_cobble_edge_sw" if dj > 0 else "trans_grass_cobble_edge_ne"
        return ["grass_meadow_a", "grass_meadow_b", "grass_meadow_c"][(i * 3 + j) % 3]
    field_proof(scene, 9, "scene_plaza_road_grass.png")
    g = Image.open(os.path.join(ROOT, "proofs/scene_plaza_road_grass.png")).convert("L")
    g.save(os.path.join(ROOT, "proofs/scene_plaza_road_grass_grayscale.png"), optimize=True)
    # water course scene: grass / bank / shallow / deep rows
    def water_scene(i, j):
        if j <= 1:
            return ["grass_meadow_a", "grass_meadow_b"][(i + j) % 2]
        if j == 2:
            return "bank_chain_edge_sw"  # water on sw (t_hi) side
        if j == 3:
            return "water_shallow_a" if i % 2 == 0 else "water_shallow_b"
        if j == 4:
            return "trans_shallow_deep_edge_sw"
        return ["water_deep_a", "water_deep_b", "water_deep_c"][i % 3]
    field_proof(water_scene, 7, "scene_water_course.png")
    print("proofs done")

def main():
    for d in ("materials", "transitions", "water", "roads", "terrain-trim", "decals", "proofs"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    build_bases(); build_transitions(); build_water_edges()
    build_roads(); build_trim(); build_decals(); build_proofs()
    # per-asset colour counts + hashes into manifest
    pack_palette = set()
    for a in ASSETS:
        im = load_asset(a); arr = np.asarray(im)
        opaque = arr[arr[:, :, 3] > 0][:, :3]
        cols = np.unique(opaque.reshape(-1, 3), axis=0)
        a["colours"] = int(len(cols))
        a["opaque_px"] = int(len(opaque))
        pack_palette.update(map(tuple, cols.tolist()))
        a["sha256"] = hashlib.sha256(open(os.path.join(ROOT, a["path"]), "rb").read()).hexdigest()[:16]
    manifest = dict(
        pack="Eclipsia ground overhaul - CANDIDATE (not final, not integrated)",
        status="candidate only; independent QC (consistency + measured rubric + "
               "in-engine playtest) decides final; maker does not self-promote",
        ppu=256, tile_px=[512, 256], world_units=[2.0, 1.0], pivot=[0.5, 0.5],
        alpha="hard (0/255 only)", count=len(ASSETS),
        pack_palette_colours=len(pack_palette),
        palette_law="white crystals=Elyra only (no pure white in ground); purple=corruption "
                    "only; red=danger/heraldic (none used); navy=church inlay tile only",
        naming="edge dir = side material B occupies (se=s_hi, nw=s_lo, sw=t_hi, ne=t_lo); "
               "corner dir = vertex (n/e/s/w); road straight_se runs along s axis, "
               "straight_sw along t axis; directional wear/ruts/flow never flip",
        variant_weights="a dominant (~45-55%), b ~25-30%, c ~15-20%, d rare (~10%)",
        credit="Fresh PIL procedural pixel-cluster authoring. Palette direction referenced "
               "from ch1-env-vfx-256 and ch1-ground-textures-needed audit (54 candidates), "
               "darkened for quiet combat ground; no pixels copied from any earlier pack.",
        assets=ASSETS)
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    from collections import Counter
    print("TOTAL", len(ASSETS), Counter(a["category"] for a in ASSETS))
    print("pack palette", len(pack_palette), "max colours/tile", max(a["colours"] for a in ASSETS))

if __name__ == "__main__":
    main()
