"""Painted pixel textures, 256px. Painted small (64px clusters) then
upscaled NEAREST so pixels stay chunky/readable at iso distance.
Run: python3 gen_textures.py"""
import os, random
from PIL import Image, ImageDraw
BASE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(BASE, 'textures')
os.makedirs(OUT, exist_ok=True)
S = 64  # paint size -> 256

def shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in c)

def tex(name, base, dark, light, seed, kind='stone', moss=0.0):
    rnd = random.Random(seed)
    im = Image.new('RGB', (S, S), base); d = ImageDraw.Draw(im, 'RGBA')
    # vertical gradient: darker/cooler at bottom, lighter at top (grounds the prop)
    for y in range(S):
        f = 1.10 - 0.28 * (y / S)
        d.line([(0, y), (S, y)], fill=shade(base, f) + (110,))
    # large soft blotches (wrapped so texture tiles)
    for _ in range(46):
        x, y, r = rnd.uniform(0, S), rnd.uniform(0, S), rnd.uniform(4, 15)
        c = rnd.choice([dark, light, shade(base, rnd.uniform(0.8, 1.18))])
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                d.ellipse([x+ox-r, y+oy-r*0.7, x+ox+r, y+oy+r*0.7], fill=c + (rnd.randint(28, 70),))
    if kind == 'wood':  # long grain streaks
        for _ in range(70):
            x = rnd.uniform(0, S); c = rnd.choice([dark, light])
            d.line([(x, -2), (x + rnd.uniform(-3, 3), S+2)], fill=c + (rnd.randint(60, 130),), width=rnd.choice([1, 1, 2]))
        for _ in range(3):  # knots
            x, y = rnd.uniform(6, S-6), rnd.uniform(6, S-6)
            for r in (4, 2.5, 1.2): d.ellipse([x-r, y-r, x+r, y+r], outline=dark + (160,))
    if kind == 'slate':  # horizontal strata
        for _ in range(26):
            y = rnd.uniform(0, S)
            d.line([(0, y), (S, y + rnd.uniform(-2, 2))], fill=rnd.choice([dark, light]) + (70,), width=1)
    if kind == 'water':
        for _ in range(60):
            x, y, w = rnd.uniform(0, S), rnd.uniform(0, S), rnd.uniform(3, 10)
            d.line([(x, y), (x+w, y)], fill=rnd.choice([light, (140, 200, 215)]) + (rnd.randint(50, 140),), width=1)
    if kind == 'rope':
        for i in range(-S, S, 5):
            d.line([(i, 0), (i+S, S)], fill=dark + (120,), width=2)
            d.line([(i+2, 0), (i+2+S, S)], fill=light + (90,), width=1)
    # pixel clusters / speckle
    for _ in range(700):
        x, y = rnd.randrange(S), rnd.randrange(S)
        c = rnd.choice([dark, light, shade(base, rnd.uniform(0.7, 1.3))])
        d.rectangle([x, y, x+rnd.choice([0, 0, 1]), y], fill=c + (rnd.randint(50, 150),))
    # cracks
    if kind in ('stone', 'slate'):
        for _ in range(4):
            x, y = rnd.uniform(0, S), rnd.uniform(0, S)
            for _ in range(rnd.randint(4, 9)):
                nx, ny = x + rnd.uniform(-5, 5), y + rnd.uniform(1, 6)
                d.line([(x, y), (nx, ny)], fill=shade(dark, 0.7) + (170,), width=1); x, y = nx, ny
    # moss creeping from bottom / joints
    if moss:
        for _ in range(int(190 * moss)):
            x = rnd.uniform(0, S); y = S - abs(rnd.gauss(0, S * 0.22))
            c = rnd.choice([(52, 84, 44), (74, 108, 54), (38, 66, 40), (96, 128, 66)])
            r = rnd.uniform(1, 3.4); d.ellipse([x-r, y-r, x+r, y+r], fill=c + (rnd.randint(60, 145),))
    im.resize((256, 256), Image.NEAREST).save(os.path.join(OUT, name + '.png'))
    print(name)

# dark-fantasy desaturated palette, mid values (headroom for light/shadow)
tex('stone',      (104, 108, 114), (66, 70, 78),   (140, 144, 148), 1, moss=0.10)
tex('stone_dark', (78, 82, 90),    (48, 52, 60),   (108, 112, 118), 2, moss=0.16)
tex('stone_light',(128, 130, 132), (90, 94, 98),   (164, 164, 160), 3, moss=0.06)
tex('tread',      (122, 110, 94),  (86, 76, 62),   (154, 142, 122), 4, moss=0.10)
tex('riser',      (104, 94, 80),   (68, 60, 50),   (136, 126, 108), 5, moss=0.18)
tex('cheek',      (74, 92, 96),    (46, 62, 68),   (104, 124, 124), 6, moss=0.20)
tex('slate',      (62, 70, 84),    (38, 44, 56),   (92, 102, 118),  7, kind='slate', moss=0.04)
tex('slate_moss', (66, 76, 80),    (42, 52, 54),   (96, 110, 104),  8, kind='slate', moss=0.30)
tex('wood',       (104, 74, 48),   (66, 44, 28),   (140, 104, 68),  9, kind='wood')
tex('wood_dark',  (76, 54, 36),    (46, 32, 20),   (106, 78, 52),  10, kind='wood')
tex('rope',       (150, 124, 88),  (104, 84, 54),  (182, 156, 116), 11, kind='rope')
tex('water',      (22, 54, 70),    (10, 30, 44),   (52, 104, 124), 12, kind='water')
tex('moss',       (48, 74, 42),    (30, 50, 30),   (76, 104, 56),  13, moss=1.0)
