#!/usr/bin/env python3
"""Eclipsia environment benchmark (MAKER B) — modular tiles + props.

Candidate, not final. Deterministic, palette-exact PIL authoring.
Scale: display 1.0, iso tile 80x40, 2:1 dimetric, light top-left.
Tiles are 160x80 diamonds (2x1 tiles). Tile material functions are
periodic under the iso lattice translations (80,40)/(80,-40) and all
scatter features are drawn with lattice-wrapped copies, so tiles
adjacency-tile without a dark diamond outline or visible seam.
Props: transparent, binary alpha, contact shadow NOT baked.
"""
import hashlib, math, random
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/world/west/benchmark"

def C(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) + (255,)
OUTLINE = C("#241a20")
TIMBER = [C(h) for h in ("#4a2f22", "#65402a", "#7d5433", "#96683d")]
FOL = [C(h) for h in ("#2e4a26", "#3f6130", "#557a38", "#739647", "#93b356", "#c2c46a")]
STONE = [C(h) for h in ("#6b6259", "#8a7f70", "#a89a85", "#c9bba3")]
WARM = [C("#e8b45a"), C("#f6d98a")]
DIRT = [C(h) for h in ("#5d4230", "#75543a", "#8f6d47", "#ab8759", "#c6a36e", "#dec08a")]
CREAM = C("#efe3c8")  # plaster ramp, sparing (flower petals)

# ---------- periodic value noise in iso-lattice coordinates ----------
def _hash(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 2246822519) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0

def vnoise(a, b, cells, seed):
    """Value noise, period 1 in both a and b (iso lattice)."""
    x, y = a * cells, b * cells
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    sx, sy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    v00 = _hash(ix % cells, iy % cells, seed)
    v10 = _hash((ix + 1) % cells, iy % cells, seed)
    v01 = _hash(ix % cells, (iy + 1) % cells, seed)
    v11 = _hash((ix + 1) % cells, (iy + 1) % cells, seed)
    return (v00 * (1 - sx) + v10 * sx) * (1 - sy) + (v01 * (1 - sx) + v11 * sx) * sy

def fbm(x, y, seed, scales=(3, 6, 11)):
    a = (x + 2 * y) / 160.0
    b = (x - 2 * y) / 160.0
    tot, amp, norm = 0.0, 1.0, 0.0
    for i, s in enumerate(scales):
        tot += amp * vnoise(a, b, s, seed + i * 101)
        norm += amp; amp *= 0.55
    return tot / norm

def in_diamond(x, y):
    return abs(x - 79.5) / 80.0 + abs(y - 39.5) / 40.0 <= 1.0

WRAPS = [(0, 0), (80, 40), (80, -40), (-80, 40), (-80, -40),
         (160, 0), (-160, 0), (0, 80), (0, -80)]

def put(img, x, y, col):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < img.width and 0 <= y < img.height and in_diamond(x, y):
        img.putpixel((x, y), col)

def blob(img, cx, cy, rx, ry, col, wrap=True):
    for ox, oy in (WRAPS if wrap else [(0, 0)]):
        for y in range(int(cy + oy - ry), int(cy + oy + ry) + 1):
            for x in range(int(cx + ox - rx), int(cx + ox + rx) + 1):
                if ((x - cx - ox) / max(rx, .1)) ** 2 + ((y - cy - oy) / max(ry, .1)) ** 2 <= 1:
                    put(img, x, y, col)

# ---------- shared material fields ----------
def grass_col(x, y, variant):
    seed = 11 if variant == "a" else 47
    n = fbm(x, y, seed)
    dapple = fbm(x, y, seed + 500, scales=(2, 4))
    fine = fbm(x, y, seed + 900, scales=(13, 21))
    dark = 0.40 if variant == "a" else 0.46
    if n < dark - 0.17: col = FOL[0]
    elif n < dark: col = FOL[1]
    elif n < 0.64: col = FOL[2]
    elif n < 0.79: col = FOL[3]
    else: col = FOL[4]
    if dapple > 0.72 and n > 0.45: col = FOL[5] if dapple > 0.80 else FOL[4]
    if fine > 0.86 and col in (FOL[2], FOL[3]): col = FOL[4]
    if fine < 0.14 and col in (FOL[2], FOL[3]): col = FOL[1]
    return col

def path_col(x, y):
    n = fbm(x, y, 23)
    dapple = fbm(x, y, 523, scales=(2, 4))
    fine = fbm(x, y, 923, scales=(13, 21))
    if n < 0.08: col = DIRT[0]
    elif n < 0.30: col = DIRT[1]
    elif n < 0.60: col = DIRT[2]
    elif n < 0.76: col = DIRT[3]
    else: col = DIRT[4]
    if dapple > 0.70 and n > 0.40: col = DIRT[5] if dapple > 0.79 else DIRT[4]
    if fine > 0.88: col = DIRT[5]
    if fine < 0.12 and col in (DIRT[2], DIRT[3]): col = DIRT[1]
    return col

def stone_col(x, y):
    a = (x + 2 * y) / 160.0 * 3
    b = (x - 2 * y) / 160.0 * 3
    wob = (fbm(x, y, 71, scales=(5, 9)) - 0.5) * 0.34
    a += wob; b -= wob
    ca, cb = math.floor(a), math.floor(b)
    fa, fb = a - ca, b - cb
    edge = min(fa, 1 - fa, fb, 1 - fb)
    moss_n = fbm(x, y, 171, scales=(6, 11, 17))
    if edge < 0.045:  # joint: dark earth/stone, mossy in places
        if moss_n > 0.58: return FOL[1] if moss_n < 0.72 else FOL[2]
        return DIRT[0] if moss_n < 0.35 else STONE[0]
    h = _hash(ca % 3, cb % 3, 99)
    n = fbm(x, y, 31)
    idx = 1 if h < 0.22 else (2 if h < 0.85 else 3)
    if n < 0.30: idx = max(0, idx - 1)
    if n > 0.78: idx = min(3, idx + 1)
    col = STONE[idx]
    # bevel: NW cell edges catch top-left light, SE edges fall dark
    if fa < 0.13 or fb > 0.87: col = STONE[min(3, idx + 1)]
    if fa > 0.87 or fb < 0.13: col = STONE[max(0, idx - 1)]
    if moss_n > 0.80: col = FOL[2] if moss_n < 0.88 else FOL[3]  # moss creep
    if fbm(x, y, 531, scales=(2, 4)) > 0.80 and idx >= 2: col = DIRT[5]  # sun pool
    return col

# ---------- scatter features (wrapped => seamless) ----------
def tuft(img, cx, cy, rng, tall=9, lush=1.0):
    blades = int(rng.randint(6, 10) * lush)
    for _ in range(blades):
        bx = cx + rng.randint(-5, 5)
        h = rng.randint(tall - 4, tall + 3)
        lean = rng.randint(-3, 2)
        base = rng.choice([FOL[0], FOL[1], FOL[1]])
        mid = rng.choice([FOL[2], FOL[3]])
        tip = rng.choice([FOL[3], FOL[3], FOL[4], FOL[4]])
        for ox, oy in WRAPS:
            for i in range(h):
                x = bx + ox + round(lean * i / max(h - 1, 1))
                y = cy + oy - i
                col = base if i < h * 0.35 else (mid if i < h * 0.75 else tip)
                put(img, x, y, col)
                if i < h - 2: put(img, x + 1, y, col)

def clover(img, cx, cy, rng):
    for _ in range(rng.randint(4, 7)):
        x, y = cx + rng.randint(-7, 7), cy + rng.randint(-3, 3)
        blob(img, x, y, 3, 2, rng.choice([FOL[2], FOL[3]]))
        blob(img, x - 1, y - 1, 2, 1, FOL[4])

def litter(img, cx, cy, rng):
    for _ in range(rng.randint(3, 6)):
        x, y = cx + rng.randint(-8, 8), cy + rng.randint(-3, 3)
        blob(img, x, y, rng.randint(2, 4), rng.randint(1, 2),
             rng.choice([TIMBER[3], DIRT[3], DIRT[4], WARM[0]]))

def pebbles(img, cx, cy, rng):
    for _ in range(rng.randint(3, 6)):
        x, y = cx + rng.randint(-8, 8), cy + rng.randint(-3, 3)
        blob(img, x, y, rng.randint(2, 4), rng.randint(1, 2), STONE[1])
        blob(img, x - 1, y - 1, 2, 1, STONE[3])

def tiny_flower(img, cx, cy, rng):
    col = rng.choice([CREAM, WARM[1], WARM[0]])
    blob(img, cx, cy, 2, 2, col)
    put(img, cx, cy, WARM[0]); put(img, cx + 1, cy, WARM[0])

def cobble(img, cx, cy, rng):
    rx, ry = rng.randint(6, 10), rng.randint(3, 5)
    blob(img, cx, cy + 1, rx, ry, STONE[0])            # SE shadow lip
    blob(img, cx, cy, rx, ry, rng.choice([STONE[1], STONE[2]]))
    blob(img, cx - rx // 3, cy - ry // 3, rx * 2 // 3, max(2, ry // 2), STONE[2])
    blob(img, cx - rx // 2, cy - ry // 2, rx // 3, max(1, ry // 3), STONE[3])
    if rng.random() < 0.5:  # moss on NW shoulder
        blob(img, cx - rx // 2, cy - 1, 4, 2, FOL[2])
        blob(img, cx - rx // 2 - 1, cy - 2, 2, 1, FOL[3])

def scatter(img, rng, tufts=0, clovers=0, litters=0, pebble_n=0, flowers=0, cobbles=0, tall=9):
    def pt():
        while True:
            x, y = rng.uniform(0, 159), rng.uniform(0, 79)
            if abs(x - 80) / 80 + abs(y - 40) / 40 < 0.97:
                return x, y
    for _ in range(cobbles): cobble(img, *pt(), rng)
    for _ in range(litters): litter(img, *pt(), rng)
    for _ in range(pebble_n): pebbles(img, *pt(), rng)
    for _ in range(clovers): clover(img, *pt(), rng)
    for _ in range(tufts): tuft(img, *pt(), rng, tall=tall)
    for _ in range(flowers): tiny_flower(img, *pt(), rng)

def make_tile(name, colfn, seed, **sc):
    img = Image.new("RGBA", (160, 80), (0, 0, 0, 0))
    for y in range(80):
        for x in range(160):
            if in_diamond(x, y):
                img.putpixel((x, y), colfn(x, y))
    scatter(img, random.Random(seed), **sc)
    return img

def edge_col(x, y):
    # boundary runs along NE iso axis (2,-1): grass NW half, path SE half
    t = ((x - 80) + 2 * (y - 40)) / 80.0
    b = (x - 2 * y) / 160.0
    thr = (vnoise(0.37, b, 3, 777) - 0.5) * 0.55 + (vnoise(0.71, b, 7, 778) - 0.5) * 0.25
    if t > thr + 0.10: return path_col(x, y)
    if t < thr - 0.06: return grass_col(x, y, "a")
    n = fbm(x, y, 61, scales=(9, 15))
    if n > 0.62: return FOL[2]
    if n > 0.45: return DIRT[2]
    return DIRT[1]

def make_edge():
    img = make_tile("edge", edge_col, 1234)
    rng = random.Random(4321)
    # fringe along the wavy boundary: tufts overhang path, pebbles spill to grass
    for i in range(46):
        s = rng.uniform(-0.95, 0.95)          # along-boundary position
        cx = 80 + s * 72
        cy = 40 - s * 36
        b = (cx - 2 * cy) / 160.0
        thr = (vnoise(0.37, b, 3, 777) - 0.5) * 0.55 + (vnoise(0.71, b, 7, 778) - 0.5) * 0.25
        off = thr * 80 / math.sqrt(5)  # along normal (1,2)/sqrt5, toward path
        bx, by = cx + off / math.sqrt(5), cy + 2 * off / math.sqrt(5)
        if rng.random() < 0.75:
            tuft(img, bx + rng.randint(-3, 3), by + rng.randint(0, 5), rng, tall=10)
        if rng.random() < 0.5:
            pebbles(img, bx + rng.randint(-4, 4), by + rng.randint(-6, 2), rng)
        if rng.random() < 0.35:
            clover(img, bx + rng.randint(-5, 5), by + rng.randint(-7, -2), rng)
    scatter(img, rng, litters=8, flowers=5)
    return img

# ---------- props ----------
def outline(img, col=OUTLINE):
    px = img.load(); src = img.copy(); sp = src.load()
    for y in range(img.height):
        for x in range(img.width):
            if sp[x, y][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < img.width and 0 <= ny < img.height and sp[nx, ny][3]:
                        px[x, y] = col; break
    return img

def leaf_pad(d, cx, cy, rx, ry, shade, rng):
    """One grouped leaf-pad shelf: scalloped edge, dark lip, lit top-left."""
    for k in range(9):  # perimeter bumps break the smooth ellipse
        ang = k / 9 * math.tau + rng.uniform(-0.15, 0.15)
        bx, by = cx + math.cos(ang) * rx * 0.82, cy + math.sin(ang) * ry * 0.82
        br = max(3, rx // 3)
        d.ellipse([bx - br, by - br // 2 + 2, bx + br, by + br // 2 + 2],
                  fill=FOL[max(0, shade - 2)] if math.sin(ang) > 0 else FOL[shade])
    d.ellipse([cx - rx, cy - ry + 2, cx + rx, cy + ry + 2], fill=FOL[max(0, shade - 2)])
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=FOL[shade])
    d.ellipse([cx - rx, cy - ry, cx + rx // 2, cy], fill=FOL[min(5, shade + 1)])
    for _ in range(11):
        x = cx + rng.randint(-max(1, rx - 3), max(1, rx - 4)); y = cy + rng.randint(-max(1, ry - 2), max(1, ry - 3))
        c = FOL[min(5, shade + rng.choice([0, 1, 1, 2]))] if x < cx else FOL[max(0, shade - rng.choice([0, 1, 1]))]
        d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=c)

def fern(d, cx, cy, rng, scale=1.0, flip=1):
    for k in range(5):
        ang = math.radians(200 + k * 32) if flip > 0 else math.radians(-20 - k * 32)
        length = rng.randint(16, 26) * scale
        for i in range(int(length)):
            t = i / length
            x = cx + math.cos(ang) * i
            y = cy + math.sin(ang) * i * 0.55 - math.sin(t * math.pi) * 5 * scale
            w = max(1, int((1 - t) * 4 * scale))
            c = FOL[2] if t < 0.6 else FOL[3]
            d.line([x - w, y, x + w, y], fill=c, width=2)

def make_shrub():
    rng = random.Random(202)
    img = Image.new("RGBA", (104, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    # twiggy base
    for dx in (-10, -4, 3, 9):
        d.line([52 + dx // 3, 74, 52 + dx, 58], fill=TIMBER[0], width=3)
    lobes = [  # cx, cy, rx, ry, shade — back/dark to front/lit, irregular
        (26, 38, 17, 11, 1), (78, 36, 17, 11, 1), (52, 26, 20, 12, 2),
        (18, 52, 14, 9, 1), (86, 50, 14, 9, 1), (40, 44, 18, 11, 2),
        (64, 42, 18, 11, 1), (34, 28, 15, 9, 3), (68, 25, 15, 9, 2),
        (52, 54, 19, 11, 2), (28, 60, 13, 8, 1), (76, 59, 13, 8, 1),
        (48, 16, 14, 8, 3), (62, 18, 11, 7, 2), (38, 58, 13, 8, 2),
        (66, 57, 13, 8, 1), (52, 36, 16, 10, 3),
    ]
    for cx, cy, rx, ry, sh in lobes:
        leaf_pad(d, cx, cy, rx, ry, sh, rng)
    fern(d, 24, 72, rng, 0.8); fern(d, 80, 72, rng, 0.8, flip=-1)
    for _ in range(9):  # warm berries, sparse clusters
        x, y = rng.randint(20, 84), rng.randint(20, 58)
        if img.getpixel((x, y))[3]:
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=WARM[0])
            d.point((x - 1, y - 1), fill=WARM[1])
    for _ in range(6):
        x, y = rng.randint(24, 80), rng.randint(16, 44)
        if img.getpixel((x, y))[3]:
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=CREAM)
            d.point((x, y), fill=WARM[0])
    return outline(img, FOL[0])

def make_rock():
    rng = random.Random(303)
    img = Image.new("RGBA", (92, 64), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.polygon([(8, 52), (16, 30), (34, 16), (58, 12), (76, 24), (84, 44), (78, 54), (20, 56)], fill=STONE[1])
    d.polygon([(16, 30), (34, 16), (58, 12), (66, 26), (44, 34), (24, 38)], fill=STONE[2])   # top plane
    d.polygon([(24, 38), (44, 34), (66, 26), (76, 24), (84, 44), (78, 54), (46, 56)], fill=STONE[0])  # SE face
    d.polygon([(8, 52), (16, 30), (24, 38), (46, 56), (20, 56)], fill=STONE[1])              # SW face
    d.line([16, 30, 34, 16, 58, 12], fill=STONE[3], width=3)                                 # lit rim
    d.line([24, 38, 44, 34, 66, 26], fill=STONE[3], width=2)
    for _ in range(26):  # facet chips
        x, y = rng.randint(16, 78), rng.randint(18, 50)
        if img.getpixel((x, y))[3]:
            c = rng.choice(STONE)
            d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=c)
    d.line([40, 34, 48, 44, 46, 52], fill=OUTLINE, width=2)                                  # crack
    d.line([62, 28, 68, 38], fill=OUTLINE, width=2)
    for cx, cy, rx, ry, sh in [(30, 19, 10, 5, 3), (46, 15, 9, 4, 3), (58, 17, 7, 4, 2), (22, 27, 7, 4, 2), (66, 23, 6, 3, 2), (38, 24, 6, 3, 2)]:
        leaf_pad(d, cx, cy, rx, ry, sh, rng)                                                 # moss cap
    for x, y, r in [(12, 56, 6), (80, 56, 7), (68, 58, 5)]:                                  # foot stones
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=STONE[1])
        d.ellipse([x - r, y - r // 2, x, y], fill=STONE[3])
    fern(d, 78, 58, rng, 0.6, flip=-1)
    return outline(img)

def make_flowers():
    rng = random.Random(404)
    img = Image.new("RGBA", (84, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for _ in range(46):  # dense blade base
        bx = rng.randint(8, 76); h = rng.randint(14, 30); lean = rng.randint(-5, 5)
        for i in range(h):
            x = bx + round(lean * i / h); y = 56 - i
            c = FOL[1] if i < h * .4 else (FOL[2] if i < h * .75 else FOL[4])
            d.line([x, y, x + 1, y], fill=c)
    fern(d, 18, 54, rng, 0.9); fern(d, 66, 54, rng, 0.9, flip=-1)
    for _ in range(16):  # leaves
        x, y = rng.randint(12, 72), rng.randint(34, 52)
        d.ellipse([x - 6, y - 3, x + 6, y + 3], fill=rng.choice([FOL[2], FOL[3]]))
        d.ellipse([x - 6, y - 3, x, y], fill=FOL[4])
    heads = []
    for _ in range(15):
        x, y = rng.randint(10, 74), rng.randint(6, 38)
        d.line([x, 54, x + rng.randint(-3, 3), y + 4], fill=FOL[1], width=2)
        heads.append((x, y))
    for x, y in heads:
        petal = rng.choice([CREAM, CREAM, CREAM, WARM[1]])
        for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, -2)]:
            d.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2], fill=petal)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=WARM[0])
        d.point((x - 1, y - 1), fill=WARM[1])
    for _ in range(7):  # buds
        x, y = rng.randint(14, 70), rng.randint(14, 38)
        d.ellipse([x - 2, y - 3, x + 2, y + 3], fill=FOL[3])
        d.ellipse([x - 2, y - 3, x + 1, y], fill=WARM[1])
    return outline(img, FOL[0])

def timber_plank(d, x, top, base, w, rng, pointed=True):
    if pointed:
        d.polygon([(x, base), (x, top + 7), (x + w // 2, top), (x + w, top + 7), (x + w, base)], fill=TIMBER[2])
    else:
        d.rectangle([x, top, x + w, base], fill=TIMBER[2])
    d.rectangle([x, top + 6, x + 2, base], fill=TIMBER[3])          # lit left edge
    d.rectangle([x + w - 2, top + 6, x + w, base], fill=TIMBER[0])  # dark right edge
    gx = x + rng.randint(3, max(3, w - 4))
    d.line([gx, top + 10, gx, base - 6], fill=TIMBER[1], width=2)   # grain
    if rng.random() < 0.6:
        ky = rng.randint(top + 16, base - 12)
        d.ellipse([gx - 2, ky - 2, gx + 2, ky + 2], fill=TIMBER[0])

def make_fence():
    rng = random.Random(505)
    img = Image.new("RGBA", (120, 108), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    # rails behind pickets, along SE iso axis (slope 0.5), posts dx80 dy40
    for off in (26, 46):
        d.line([14, 60 - off, 106, 100 - off], fill=TIMBER[1], width=7)
        d.line([14, 57 - off, 106, 97 - off], fill=TIMBER[3], width=2)
    for i in range(8):  # pickets
        cx = 25 + i * 10
        base = 60 + (cx - 20) * 0.5 + 4
        timber_plank(d, int(cx - 3), int(base - rng.randint(42, 56)), int(base), 7, rng)
    for cx, base in [(20, 62), (100, 102)]:  # end posts (chain offset 80,40)
        timber_plank(d, cx - 6, base - 60, base, 12, rng, pointed=False)
        d.polygon([(cx - 9, base - 58), (cx, base - 68), (cx + 9, base - 58)], fill=TIMBER[1])
        d.line([cx - 9, base - 58, cx, base - 68], fill=TIMBER[3], width=3)
        d.rectangle([cx - 7, base - 44, cx + 7, base - 40], fill=OUTLINE)  # iron band
        leaf_pad(d, cx - 4, base - 60, 8, 4, 3, rng)                       # moss cap
    # ivy vine winding along top rail
    pts = [(18 + i * 4, 60 - 30 + i * 2 + int(4 * math.sin(i * 1.3))) for i in range(22)]
    d.line(pts, fill=FOL[0], width=3)
    for x, y in pts[::2]:
        leaf_pad(d, x + rng.randint(-3, 3), y + rng.randint(-4, 4), rng.randint(4, 6), 3,
                 rng.choice([2, 3]), rng)
    for x, y in [(34, 52), (70, 70), (92, 82)]:  # hanging ivy strands
        d.line([x, y, x + 2, y + 16], fill=FOL[0], width=2)
        for k in range(3):
            leaf_pad(d, x + rng.randint(-3, 4), y + 5 + k * 6, 5, 3, 2, rng)
    return outline(img)

def make_lamp():
    rng = random.Random(606)
    img = Image.new("RGBA", (76, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    # stone foot
    d.polygon([(16, 132), (20, 118), (44, 118), (48, 132)], fill=STONE[1])
    d.polygon([(20, 118), (44, 118), (42, 124), (22, 124)], fill=STONE[3])
    d.line([32, 118, 32, 132], fill=STONE[0], width=2)
    d.line([18, 126, 46, 126], fill=STONE[0], width=2)
    leaf_pad(d, 22, 120, 9, 4, 3, rng)
    # timber post, tapered, grain + iron bands
    d.polygon([(27, 120), (29, 34), (37, 34), (39, 120)], fill=TIMBER[2])
    d.polygon([(27, 120), (29, 34), (32, 34), (31, 120)], fill=TIMBER[3])
    d.polygon([(36, 34), (37, 34), (39, 120), (36, 120)], fill=TIMBER[0])
    d.line([34, 44, 34, 108], fill=TIMBER[1], width=2)
    for y in (52, 96):
        d.rectangle([27, y, 39, y + 5], fill=OUTLINE)
        d.point((30, y + 2), fill=STONE[3]); d.point((36, y + 2), fill=STONE[3])
    # crossarm + brace + finial
    d.rectangle([24, 26, 62, 33], fill=TIMBER[1])
    d.line([24, 26, 62, 26], fill=TIMBER[3], width=3)
    d.line([36, 52, 56, 33], fill=TIMBER[1], width=5)
    d.polygon([(28, 26), (33, 12), (38, 26)], fill=TIMBER[1])
    d.ellipse([30, 6, 36, 13], fill=WARM[0])
    # hanging lantern
    d.line([56, 33, 56, 42], fill=OUTLINE, width=3)
    d.polygon([(42, 52), (56, 40), (70, 52)], fill=TIMBER[0])
    d.line([42, 52, 56, 40], fill=TIMBER[3], width=3)
    d.rectangle([45, 52, 67, 76], fill=WARM[0])
    d.rectangle([49, 55, 63, 73], fill=WARM[1])
    d.rectangle([53, 59, 59, 69], fill=CREAM)
    for x in (45, 55, 66):
        d.line([x, 52, x, 76], fill=OUTLINE, width=3)
    d.line([45, 63, 67, 63], fill=OUTLINE, width=2)
    d.rectangle([43, 76, 69, 81], fill=TIMBER[0])
    d.polygon([(52, 81), (60, 81), (56, 88)], fill=OUTLINE)
    # ivy climbing post
    pts = [(28 + int(5 * math.sin(i * 0.9)), 116 - i * 5) for i in range(14)]
    d.line(pts, fill=FOL[0], width=3)
    for x, y in pts[::2]:
        leaf_pad(d, x - 3, y, rng.randint(3, 5), 3, rng.choice([2, 3]), rng)
    return outline(img)

IMPORT = """[remap]

importer="texture"
type="CompressedTexture2D"
path="res://.godot/imported/{name}-{digest}.ctex"
metadata={{
"vram_texture": false
}}

[deps]

source_file="res://assets/world/west/benchmark/{name}"
dest_files=["res://.godot/imported/{name}-{digest}.ctex"]

[params]

compress/mode=0
compress/high_quality=false
compress/high_quality_mode=0
compress/lossy_quality=0.7
compress/uastc_level=0
compress/rdo_quality_loss=0.0
compress/hdr_compression=1
compress/normal_map=0
compress/channel_pack=0
mipmaps/generate=false
mipmaps/limit=-1
mipmaps/preserve_alpha_test_coverage=false
mipmaps/alpha_test_threshold=0.5
roughness/mode=0
roughness/src_normal=""
process/channel_remap/red=0
process/channel_remap/green=1
process/channel_remap/blue=2
process/channel_remap/alpha=3
process/fix_alpha_border=true
process/premult_alpha=false
process/normal_map_invert_y=false
process/hdr_as_srgb=false
process/hdr_clamp_exposure=false
process/size_limit=0
detect_3d/compress_to=1
"""

def despeckle(img, passes=2):
    for _ in range(passes):
        src = img.copy(); sp, px = src.load(), img.load()
        for y in range(img.height):
            for x in range(img.width):
                if not sp[x, y][3]:
                    continue
                neigh = [sp[x + dx, y + dy] for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))
                         if 0 <= x + dx < img.width and 0 <= y + dy < img.height and sp[x + dx, y + dy][3]]
                if neigh and all(n != sp[x, y] for n in neigh):
                    px[x, y] = max(set(neigh), key=neigh.count)
    return img

def pad(img, w, h, ox, oy):
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.alpha_composite(img, (ox, oy))
    return out

def save(img, name):
    img = despeckle(img)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / name)
    digest = hashlib.md5(f"res://assets/world/west/benchmark/{name}".encode()).hexdigest()
    (OUT / (name + ".import")).write_text(IMPORT.format(name=name, digest=digest))
    cols = {p for p in img.getdata() if p[3]}
    alphas = {p[3] for p in img.getdata()}
    print(f"{name} {img.width}x{img.height} colours={len(cols)} alphas={sorted(alphas)} "
          f"bytes={(OUT / name).stat().st_size}")

def main():
    save(make_tile("grass_a", lambda x, y: grass_col(x, y, "a"), 1001,
                   tufts=58, clovers=20, litters=10, pebble_n=6, flowers=4, tall=9),
         "env_tile_grass_a.png")
    save(make_tile("grass_b", lambda x, y: grass_col(x, y, "b"), 2002,
                   tufts=70, clovers=28, litters=8, pebble_n=5, flowers=8, tall=11),
         "env_tile_grass_b.png")
    save(make_tile("path", path_col, 3003,
                   tufts=14, litters=15, pebble_n=20, cobbles=13, tall=7),
         "env_tile_path.png")
    save(make_tile("stone", stone_col, 4004,
                   tufts=18, clovers=9, litters=12, pebble_n=8, flowers=3, tall=7),
         "env_tile_stone.png")
    save(make_edge(), "env_tile_grass_path_edge.png")
    save(pad(make_fence(), 120, 112, 0, 4), "env_fence.png")
    save(pad(make_shrub(), 112, 84, 4, 2), "env_shrub.png")
    save(pad(make_rock(), 96, 64, 0, 0), "env_rock.png")
    save(make_flowers(), "env_flowers.png")
    save(make_lamp(), "env_lamp_post.png")

if __name__ == "__main__":
    main()
