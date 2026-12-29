"""Generate chunky pixel-palette texture tiles for Elyra MC pixel test.
Deterministic, no external assets. Tiles are small (16x16 / 32x32) and
sampled with nearest-neighbour in Blender so texels stay hard-edged.
Colour locks: white bob, crimson iris, black gown, purple scarf+lining
ONLY, minimal gold, 3 blue spine cores back only, black gloves gold trim.
"""
import os, random
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pixel_textures")
os.makedirs(OUT, exist_ok=True)

def hx(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))

def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c)

def tile(name, size, painter, seed):
    rnd = random.Random(seed)
    im = Image.new("RGB", (size, size))
    px = im.load()
    for y in range(size):
        for x in range(size):
            px[x, y] = painter(x, y, rnd)
    im.save(os.path.join(OUT, name + ".png"))
    print("TILE", name, size)

def fabric(base, hi, lo):
    b, h, l = hx(base), hx(hi), hx(lo)
    def p(x, y, rnd):
        # 2px weave checker + occasional stitch highlight row
        if y % 8 == 7 and x % 4 in (1, 2):
            return h
        v = ((x // 2) + (y // 2)) % 2
        c = shade(b, 1.06) if v else shade(b, 0.90)
        if rnd.random() < 0.03:
            c = l if rnd.random() < 0.5 else h
        return c
    return p

def leather(base, hi, lo):
    b, h, l = hx(base), hx(hi), hx(lo)
    cells = {}
    def p(x, y, rnd):
        key = (x // 4, y // 4)
        if key not in cells:
            cells[key] = rnd.choice([0.85, 0.95, 1.0, 1.08, 1.16])
        c = shade(b, cells[key])
        if (x % 4 == 0 or y % 4 == 0) and rnd.random() < 0.55:
            c = l
        if rnd.random() < 0.03:
            c = h
        return c
    return p

def hair_p(x, y, rnd):
    # vertical strand columns, white bob with blue-grey shadow strands
    col = [1.0, 0.97, 0.92, 0.99, 0.86, 0.95, 1.0, 0.93][x % 8]
    c = shade(hx("#eef0f4"), col)
    if y % 11 == 10:
        c = shade(c, 0.82)
    if rnd.random() < 0.02:
        c = hx("#b9c4d6")
    return c

def skin_p(x, y, rnd):
    c = shade(hx("#f3d9c8"), 0.97 if (x + y) % 2 else 1.0)
    if rnd.random() < 0.03:
        c = hx("#e8c3ab")
    return c

def gold_p(x, y, rnd):
    b = hx("#c9a24d")
    if (x - y) % 8 == 0:
        return hx("#f0d488")
    if (x + y) % 13 == 0:
        return hx("#8a6c2a")
    return shade(b, 0.92 if (x // 2 + y // 2) % 2 else 1.05)

def metal_p(x, y, rnd):
    b = hx("#2e3038")
    if x % 8 == 0 or y % 8 == 0:
        return hx("#191b21")
    if rnd.random() < 0.04:
        return hx("#565d6e")
    return shade(b, 0.9 if (x // 2 + y // 2) % 2 else 1.1)

def glow(base, hi, lo):
    b, h, l = hx(base), hx(hi), hx(lo)
    def p(x, y, rnd):
        d = abs(x - 7.5) + abs(y - 7.5)
        if d < 3:
            return h
        if d < 6:
            return b
        return l
    return p

def flat_dither(base, alt):
    b, a = hx(base), hx(alt)
    def p(x, y, rnd):
        return a if (x + y) % 4 == 0 else b
    return p

tile("px_skin", 16, skin_p, 11)
tile("px_hair_white", 32, hair_p, 12)
tile("px_dress_black", 16, fabric("#2e2e36", "#4a4a56", "#17171d"), 13)
tile("px_lining_purple", 16, fabric("#633f8f", "#8a63b8", "#3a2458"), 14)
tile("px_scarf_purple", 16, fabric("#7446a3", "#9a6fc4", "#452a66"), 15)
tile("px_leather_black", 16, leather("#2c2c33", "#555562", "#141418"), 16)
tile("px_gold", 16, gold_p, 17)
tile("px_dark_metal", 16, metal_p, 18)
tile("px_spine_core_blue", 16, glow("#3d82ff", "#c4e2ff", "#1a4fc4"), 19)
tile("px_iris_crimson", 16, glow("#c91636", "#ff7085", "#6e0a1e"), 20)
tile("px_eye_white", 16, flat_dither("#ffffff", "#d8dce6"), 21)
tile("px_dark_detail", 16, flat_dither("#17171c", "#2c2c36"), 22)
tile("px_mouth", 16, flat_dither("#9c5a5e", "#7c4248"), 23)
print("DONE", OUT)
