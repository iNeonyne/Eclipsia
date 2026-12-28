"""Elyra human-look + low-health robot reveal sprite states (candidate).

Base: colder less-gold production sprite sheet (48 frames, 8 dirs x idle2+walk4,
96x128 cell, 48 PPU, foot pivot 0.5/0.125).
States by health:  >50% human look, 26-50% hurt (robot parts start showing),
<=25% critical (robot mostly revealed). Same silhouette/frames in every state,
so animation, collision and sorting never change — only the sheet/overlay swaps.
Outputs full sheets per state plus transparent robot-reveal overlays aligned
frame-for-frame with the human sheet. White crystals only; purple = lining,
red = eyes/gems; no blood/gore (synthetic skin tears, sparks).
"""
from PIL import Image, ImageDraw, ImageFont
import json, os, shutil

SRC = '/home/hatch/workspace/your_files/elyra-colder/elyra-colder-sprite-sheet.png'
OUT = '/home/hatch/workspace/your_files/elyra-human-damage'
DIRS = ['s', 'se', 'e', 'ne', 'n', 'nw', 'w', 'sw']
COLS = ['idle_0', 'idle_1', 'walk_0', 'walk_1', 'walk_2', 'walk_3']
FRONT = {'s', 'se', 'sw'}
BACK = {'n', 'ne', 'nw'}

SKIN_OLD = (246, 232, 222, 255)
SKIN = (253, 219, 188, 255); SKIN_SH = (236, 188, 152, 255)
SKIN_PALE = (242, 228, 216, 255); BLUSH = (246, 186, 172, 255)
HAIR = (240, 240, 248, 255); HAIR_SH = (176, 180, 202, 255)
ANTIque = (176, 138, 74, 255); ANTIQUE_HI = (214, 182, 110, 255)
SILVER = (150, 156, 170, 255); SILVER_HI = (208, 213, 224, 255)
TRIM = (104, 100, 122, 255); TRIM_HI = (142, 138, 158, 255)
OUTLINE = (34, 30, 46, 255); DRESS = (24, 24, 34, 255)
GUN = (54, 56, 68, 255); GUN_D = (27, 28, 38, 255)
STEEL = (150, 156, 170, 255); STEEL_HI = (214, 219, 230, 255)
RED = (198, 30, 48, 255); WHITE = (255, 255, 255, 255)
SPARK = (255, 242, 190, 255); PURPLE = (104, 54, 168, 255); PURPLE_D = (66, 36, 112, 255)


def human_cell(cell, d):
    """Colder robot-look cell -> human-look cell (same silhouette)."""
    im = cell.copy(); px = im.load()
    for y in range(128):
        for x in range(96):
            p = px[x, y]
            if p[3] == 0:
                continue
            hand = 68 <= y <= 86 and (x <= 34 or x >= 62)
            if p == SKIN_OLD:
                px[x, y] = SKIN
            elif p in (ANTIque, ANTIQUE_HI) and 46 <= y <= 58 and (x <= 37 or x >= 59):
                px[x, y] = HAIR_SH if p == ANTIque else HAIR  # ear units -> hair over ears
            elif 46 <= y <= 58 and (x <= 37 or x >= 59) and p in (SILVER, SILVER_HI, (36, 32, 48, 255)):
                # ear-unit ring -> hair; erase outer bulge so bob silhouette is human
                px[x, y] = (0, 0, 0, 0) if (x <= 31 or x >= 65) else HAIR_SH
            elif p in (SILVER, SILVER_HI):
                if x > 70 and y < 60:
                    pass  # white shard outline stays
                elif hand:
                    px[x, y] = OUTLINE
                elif 90 <= y <= 97 and 35 <= x <= 61:
                    px[x, y] = SKIN_SH if y < 93 else SKIN  # bare thigh above stocking
                elif y >= 109:
                    px[x, y] = (92, 92, 104, 255)  # shoe sole
                elif 57 <= y <= 63:
                    px[x, y] = (36, 32, 48, 255)  # shoulder pads -> fabric
                else:
                    px[x, y] = TRIM if p == SILVER else TRIM_HI  # armour trim -> fabric trim
            elif p == (56, 58, 74, 255) and hand:
                px[x, y] = SKIN  # mechanical glove -> human hand
    # human ears peeking from hair + finger lines
    ears = []
    if d in FRONT: ears = [(33, 52), (63, 52)]
    elif d == 'e': ears = [(63, 52)]
    elif d == 'w': ears = [(33, 52)]
    for cx, cy in ears:
        for dy in range(-2, 3):
            for dx in range(0, 2):
                if im.getpixel((cx + dx, cy + dy))[3]:
                    px[cx + dx, cy + dy] = SKIN_SH if dx == 0 and abs(dy) < 2 else SKIN
    for hx in (28, 65):  # finger separations on both hands
        for fx in (hx, hx + 3):
            for y in range(78, 83):
                if 0 <= fx < 96 and px[fx, y] == SKIN:
                    px[fx, y] = SKIN_SH
    if d in FRONT:  # faint blush, colder expression kept
        for bx in (40, 53):
            for dx in range(4):
                if px[bx + dx, 57] == SKIN:
                    px[bx + dx, 57] = BLUSH
    return im


def mech_hand(im, side):
    px = im.load()
    for y in range(68, 87):
        for x in range(96):
            if side == 'r' and x < 62: continue
            if side == 'l' and x > 34: continue
            p = px[x, y]
            if p[3] == 0: continue
            if p in (SKIN, SKIN_SH):
                px[x, y] = STEEL_HI if (y // 2) % 2 else STEEL
                if x % 4 == 0: px[x, y] = GUN_D  # finger joints
    # forearm strip above the hand
    xs = range(63, 67) if side == 'r' else range(30, 34)
    for y in range(63, 70):
        for x in xs:
            if px[x, y][3] and px[x, y] not in (PURPLE, PURPLE_D):
                px[x, y] = STEEL_HI if y in (65, 68) else STEEL


def mech_leg(im, side, full=False):
    px = im.load()
    y0 = 90 if full else 97
    for y in range(y0, 109):
        for x in range(96):
            if side == 'l' and x >= 48: continue
            if side == 'r' and x < 48: continue
            p = px[x, y]
            if p[3] == 0 or p in (PURPLE, PURPLE_D): continue
            if y >= 106: continue  # shoe stays
            px[x, y] = STEEL if (y // 3) % 2 else GUN
            if x in (41, 55): px[x, y] = STEEL_HI  # centre highlight
    # knee disc
    cx = 41 if side == 'l' else 55
    for dy in (-1, 0, 1):
        for dx in (-2, -1, 0, 1, 2):
            if px[cx + dx, 99 + dy][3]:
                px[cx + dx, 99 + dy] = STEEL_HI if dx == 0 and dy == 0 else GUN_D


def sparks(im, points, phase):
    px = im.load()
    for (x, y) in points:
        x += phase; y -= phase
        for dx, dy, c in ((0, 0, WHITE), (1, 0, SPARK), (-1, 0, SPARK), (0, 1, SPARK), (0, -1, SPARK)):
            if 0 <= x + dx < 96 and 0 <= y + dy < 128:
                px[x + dx, y + dy] = c


def tear_lining(im, side, big=False):
    px = im.load()
    for y in range(92, 106):
        for x in range(96):
            if px[x, y] in (PURPLE, PURPLE_D):
                edge = (x + y) % (5 if big else 7)
                if (side == 'r' and x >= 60 and edge == 0) or (side == 'l' and x <= 36 and edge == 0):
                    px[x, y] = (0, 0, 0, 0)


def hurt_cell(human, d, phase):
    im = human.copy(); px = im.load()
    mech_hand(im, 'r')
    mech_leg(im, 'l')
    if d in FRONT or d == 'e':
        for (x, y) in [(56, 53), (57, 55), (58, 57), (57, 59), (56, 61)]:
            if px[x, y][3]: px[x, y] = GUN_D  # cheek crack
        for dy in range(4):
            for dx in range(3):
                if px[56 + dx, 54 + dy][3]: px[56 + dx, 54 + dy] = STEEL if (dx + dy) % 3 else GUN  # metal patch
    elif d == 'w':
        for (x, y) in [(39, 53), (38, 55), (37, 57), (38, 59)]:
            if px[x, y][3]: px[x, y] = GUN_D
        for dy in range(4):
            for dx in range(3):
                if px[37 + dx, 54 + dy][3]: px[37 + dx, 54 + dy] = STEEL if (dx + dy) % 3 else GUN
    else:  # back: exposed spine segments
        for y in range(64, 82):
            for x in (46, 47, 48, 49):
                if px[x, y][3]:
                    px[x, y] = STEEL if (y // 3) % 2 else GUN_D
    tear_lining(im, 'r')
    sparks(im, [(71, 74), (33, 101)], phase)
    return im


def critical_cell(human, d, phase):
    im = human.copy(); px = im.load()
    mech_hand(im, 'r'); mech_hand(im, 'l')
    mech_leg(im, 'l', full=True); mech_leg(im, 'r', full=True)
    # remaining skin paler
    for y in range(128):
        for x in range(96):
            if px[x, y] == SKIN: px[x, y] = SKIN_PALE
            elif px[x, y] == SKIN_SH and y < 64: px[x, y] = (226, 204, 188, 255)
    if d in BACK:
        # torn hair / skull plate + full spine
        for y in range(44, 62):
            for x in range(50, 66):
                if px[x, y] in (HAIR, HAIR_SH) and x >= 52 + ((y // 3) % 2):
                    px[x, y] = GUN if (x + y) % 5 else STEEL
        for y in range(62, 88):
            for x in (45, 46, 47, 48, 49, 50):
                if px[x, y][3]:
                    px[x, y] = STEEL if (y // 3) % 2 else GUN_D
    else:
        # half face: synthetic skin gone, gunmetal plating (mirror for w)
        for y in range(42, 64):
            for x in range(96):
                if px[x, y] in (SKIN_PALE, (226, 204, 188, 255), BLUSH):
                    jag = (y // 3) % 2
                    hit = x >= 50 + jag if d != 'w' else x <= 45 - jag
                    if hit:
                        px[x, y] = GUN if (x + y) % 6 else STEEL
        # glowing eye core on the metal side
        ex = 54 if d != 'w' else 41
        if px[ex, 53][3]: px[ex, 53] = WHITE
    # chest: red gem cracks open to white crystal core
    for y in range(63, 82):
        for x in range(38, 59):
            if px[x, y] == RED:
                px[x, y] = WHITE if 45 <= x <= 51 and 68 <= y <= 74 else (222, 224, 240, 255)
    for (x, y) in [(42, 66), (40, 64), (54, 66), (56, 64), (44, 78), (42, 81), (52, 78), (54, 81)]:
        if px[x, y][3]: px[x, y] = GUN_D  # torso cracks
    # halo flicker: gaps + steel patches
    for y in range(16, 34):
        for x in range(96):
            if px[x, y] in (ANTIque, ANTIQUE_HI):
                if x % 7 == 0: px[x, y] = (0, 0, 0, 0)
                elif x % 5 == 0: px[x, y] = STEEL
    tear_lining(im, 'r', big=True); tear_lining(im, 'l', big=True)
    sparks(im, [(71, 72), (24, 76), (33, 100), (63, 103), (58, 50)], phase)
    return im


def overlay_of(base, state):
    """Transparent overlay: only pixels that differ (robot reveal layer)."""
    ov = Image.new('RGBA', base.size, (0, 0, 0, 0))
    bp, sp, op = base.load(), state.load(), ov.load()
    for y in range(base.height):
        for x in range(base.width):
            if sp[x, y] != bp[x, y] and sp[x, y][3]:
                op[x, y] = sp[x, y]
    return ov


src = Image.open(SRC).convert('RGBA')
assert src.size == (576, 1024), src.size
sheets = {k: Image.new('RGBA', src.size, (0, 0, 0, 0)) for k in
          ('human', 'hurt', 'critical', 'hurt_overlay', 'critical_overlay')}
for r, d in enumerate(DIRS):
    for c, col in enumerate(COLS):
        cell = src.crop((c * 96, r * 128, c * 96 + 96, r * 128 + 128))
        human = human_cell(cell, d)
        hurt = hurt_cell(human, d, c % 2)
        crit = critical_cell(human, d, c % 2)
        sheets['human'].alpha_composite(human, (c * 96, r * 128))
        sheets['hurt'].alpha_composite(hurt, (c * 96, r * 128))
        sheets['critical'].alpha_composite(crit, (c * 96, r * 128))
        sheets['hurt_overlay'].alpha_composite(overlay_of(human, hurt), (c * 96, r * 128))
        sheets['critical_overlay'].alpha_composite(overlay_of(human, crit), (c * 96, r * 128))

names = {'human': 'elyra-human-sheet.png', 'hurt': 'elyra-hurt-sheet.png',
         'critical': 'elyra-critical-sheet.png',
         'hurt_overlay': 'elyra-damage-hurt-overlay-sheet.png',
         'critical_overlay': 'elyra-damage-critical-overlay-sheet.png'}
for k, fn in names.items():
    sheets[k].save(os.path.join(OUT, fn))

# concept copy with a clean name
for f in os.listdir(OUT):
    if f.startswith('media-generation-') and f.endswith('.webp'):
        shutil.copy(os.path.join(OUT, f), os.path.join(OUT, 'elyra-human-damage-concept.webp'))

# preview: S idle, 3 states, dark + white, labels, actual-size strip
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 27)
    small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
except Exception:
    font = small = ImageFont.load_default()
states = [('100% HUMAN', sheets['human']), ('50% HURT', sheets['hurt']), ('25% CRITICAL', sheets['critical'])]
prev = Image.new('RGBA', (96 * 3 * 3, 128 * 3 * 2 + 150), (24, 24, 36, 255))
dr = ImageDraw.Draw(prev)
dr.rectangle([0, 128 * 3 + 70, 96 * 9, 128 * 6 + 150], fill=(245, 245, 248, 255))
for i, (label, sheet) in enumerate(states):
    cell = sheet.crop((0, 0, 96, 128)).resize((288, 384), Image.NEAREST)
    prev.alpha_composite(cell, (i * 288, 60))
    prev.alpha_composite(cell, (i * 288, 128 * 3 + 130))
    dr.text((i * 288 + 20, 12), label, fill=(255, 255, 255, 255), font=font)
    dr.text((i * 288 + 20, 128 * 3 + 82), label, fill=(30, 30, 40, 255), font=font)
prev.save(os.path.join(OUT, 'elyra-human-damage-sprite-preview.png'))

# all-directions critical check
prev2 = Image.new('RGBA', (96 * 8 * 3, 128 * 3 + 50), (24, 24, 36, 255))
dr2 = ImageDraw.Draw(prev2)
for r, d in enumerate(DIRS):
    cell = sheets['critical'].crop((0, r * 128, 96, r * 128 + 128)).resize((288, 384), Image.NEAREST)
    prev2.alpha_composite(cell, (r * 288, 50))
    dr2.text((r * 288 + 110, 10), d.upper(), fill=(255, 255, 255, 255), font=font)
prev2.save(os.path.join(OUT, 'elyra-critical-directions-preview.png'))

json.dump({
    "cell": [96, 128], "body": [48, 72], "ppu": 48, "pivot": [0.5, 0.125],
    "directions": DIRS, "frames_per_direction": "idle x2 + walk x4 (48 frames per sheet)",
    "states": {
        "human": {"health": ">50%", "sheet": names['human'],
                  "look": "normal human girl: warm skin, human ears/hands, bare thighs + stockings, fabric dress, no robot parts visible"},
        "hurt": {"health": "26-50%", "sheet": names['hurt'], "overlay": names['hurt_overlay'],
                 "look": "synthetic skin torn: one mechanical arm/hand, one mechanical shin, cheek crack + metal patch (spine on back view), torn lining, sparks"},
        "critical": {"health": "<=25%", "sheet": names['critical'], "overlay": names['critical_overlay'],
                     "look": "half face gunmetal plating + glowing red eye, both arms/legs mechanical, chest cracked open to white crystal core, halo flickering, dress torn, sparks"}},
    "switching": "same silhouette/frames every state; swap sheet or toggle overlay by health fraction; suggested hysteresis: enter hurt at <=50, leave at >55; enter critical at <=25, leave at >30 (healing visibly repairs her)",
    "canon": "white crystals only, purple = lining only, red = eyes/gems, no blood/gore; colder expression and less-gold palette kept",
    "status": "candidate awaiting Neonyne verdict; not integrated into Unity, not Final Assets",
}, open(os.path.join(OUT, 'elyra-human-damage.json'), 'w'), indent=2)
print('done', sorted(names.values()))
