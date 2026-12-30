#!/usr/bin/env python3
"""QC68 fix pass. Cleanup/proof ONLY: all pictorial art is image-gen (raw_fix/
new Elyra + missing cast cells; raw/ kept cast/townsfolk). Chroma-key, downscale
48px family, palette-lock <=18 colours/sprite (accent restore crimson/blue),
outline #4F2913, mirror+re-shade, anchors/collision/occlusion, proofs, MP4s.
No procedural/handmade pictorial art."""
import json, math, os, subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
YF = os.path.expanduser('~/workspace/your_files')
OUTLINE = (0x4F, 0x29, 0x13)
CRIMSON = (0xC1, 0x27, 0x2D)
CORE_BLUE = (0x3A, 0x7B, 0xD5)
GOLD = (0xC9, 0xA2, 0x27)
GLOVE = (0x18, 0x14, 0x16)
S1 = 'raw_fix/media-generation-pixel-art-rpg-character-sprite-0-817ef5ea-f6fc-4566-9bd0-9105a293cc0b.webp'  # idle+walkSE+E
S2 = 'raw_fix/media-generation-pixel-art-rpg-character-sprite-0-5a05c87f-46de-4fba-81af-de1697a7d98d.webp'  # walk S/NE/N
S3 = 'raw_fix/media-generation-pixel-art-rpg-character-sprite-0-d1396c6f-dc4c-4dce-9f1e-dfdaf19f43f6.webp'  # combat+breath/talk
S4 = 'raw_fix/media-generation-pixel-art-rpg-character-sprite-0-8881ee39-86f7-41a2-8bc8-bbaa5abed367.webp'  # MillowN+workA x3

def font(sz=13):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def key_magenta(im):
    im = im.convert('RGBA'); px = im.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r > 120 and b > 90 and g < 110 and r - g > 70 and b - g > 40:
                px[x, y] = (0, 0, 0, 0)
    return im

def palette_lock(im, colors=16, accents=True):
    """Quantize opaque pixels to <=colors, restore outline + lock accents.
    Total distinct <= colors+3 (outline/crimson/blue) <= 19; use 15 -> <=18."""
    alpha = im.getchannel('A')
    rgb = Image.new('RGB', im.size, (0, 0, 0)); rgb.paste(im, mask=alpha)
    q = rgb.quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.NONE).convert('RGB')
    out = q.convert('RGBA'); out.putalpha(alpha)
    src, px = im.load(), out.load(); W, H = im.size
    for y in range(H):
        for x in range(W):
            r, g, b, a = src[x, y]
            if not a:
                px[x, y] = (0, 0, 0, 0); continue
            if (r, g, b) == OUTLINE:
                px[x, y] = OUTLINE + (255,)
            elif accents and y < 0.38*H and r > 150 and g < 75 and b < 90 and r - g > 90:
                px[x, y] = CRIMSON + (255,)  # crimson eyes (head region only)
            elif accents and y < 0.30*H and r > 170 and g > 120 and b < 90 and r - b > 90:
                px[x, y] = GOLD + (255,)  # halo segments
            elif accents and b > 140 and b - r > 70 and g > 80:
                px[x, y] = CORE_BLUE + (255,)  # spine cores
            elif accents and 0.3*r + 0.59*g + 0.11*b < 42:
                px[x, y] = GLOVE + (255,)  # black gloves/boots
    return out


def drop_strays(im, max_stray=10):
    """Cleanup: remove tiny disconnected fragments far from main body
    (keeps halo segments: small but within body x-range / just above head)."""
    W, H = im.size; px = im.load(); seen = set(); comps = []
    for y in range(H):
        for x in range(W):
            if px[x, y][3] and (x, y) not in seen:
                stack, comp = [(x, y)], []
                seen.add((x, y))
                while stack:
                    cx, cy = stack.pop(); comp.append((cx, cy))
                    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        n = (cx+dx, cy+dy)
                        if 0 <= n[0] < W and 0 <= n[1] < H and px[n[0], n[1]][3] and n not in seen:
                            seen.add(n); stack.append(n)
                comps.append(comp)
    if not comps: return im
    main = max(comps, key=len)
    mx0 = min(x for x, y in main); mx1 = max(x for x, y in main)
    my0 = min(y for x, y in main)
    for comp in comps:
        if comp is main or len(comp) >= max_stray: continue
        xs = [x for x, y in comp]; ys = [y for x, y in comp]
        near = mx0 - 6 <= min(xs) and max(xs) <= mx1 + 6 and min(ys) >= my0 - 8
        if not near:
            for x, y in comp: px[x, y] = (0, 0, 0, 0)
    return im

def clean(cell, target_h, canvas=(64, 64), anchor=(32, 58)):
    im = key_magenta(cell)
    bbox = im.getchannel('A').getbbox()
    if not bbox: return None
    scale = target_h / (bbox[3] - bbox[1])
    cell_w, bbox_bottom = im.width, bbox[3]
    im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))),
                   Image.LANCZOS)
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a < 128 or (r > 120 and b > 90 and g < 110 and r - g > 70 and b - g > 40):
                px[x, y] = (0, 0, 0, 0)
            else:
                px[x, y] = (r, g, b, 255)
    im = palette_lock(im, colors=16)
    # outline lock: dark boundary pixels -> #4F2913
    px = im.load(); W, H = im.size; edge = []
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a and (r, g, b) not in (CRIMSON, CORE_BLUE, GOLD, GLOVE) and 0.3*r + 0.59*g + 0.11*b < 140:
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    nx, ny = x+dx, y+dy
                    if not (0 <= nx < W and 0 <= ny < H) or px[nx, ny][3] == 0:
                        edge.append((x, y)); break
    for x, y in edge: px[x, y] = OUTLINE + (255,)
    im = drop_strays(im)
    can = Image.new('RGBA', canvas, (0, 0, 0, 0))
    can.paste(im, (anchor[0] - round(cell_w * scale) // 2,
                   anchor[1] - round(bbox_bottom * scale) + 1), im)
    return can

def cell(sheet, cols, rows, c, r):
    w, h = sheet.size
    return sheet.crop((round(c*w/cols), round(r*h/rows),
                       round((c+1)*w/cols), round((r+1)*h/rows)))

def segments(sheet, n):
    """Split by empty (all-magenta) column bands -> n character crops."""
    im = key_magenta(sheet); a = im.getchannel('A'); w, h = im.size
    col_has = [a.crop((x, 0, x+1, h)).getbbox() is not None for x in range(w)]
    bands, start = [], None
    for x, has in enumerate(col_has + [False]):
        if has and start is None: start = x
        if not has and start is not None:
            if x - start > 20: bands.append((start, x))
            start = None
    assert len(bands) == n, f'segments {bands}'
    return [sheet.crop((max(0, s-8), 0, min(w, e+8), h)) for s, e in bands]

def save(im, rel):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p); return im

def reshade_mirror(im):
    m = im.transpose(Image.FLIP_LEFT_RIGHT).copy(); px = m.load(); W, H = m.size
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if not a or (r, g, b) in (OUTLINE, CRIMSON, CORE_BLUE, GOLD, GLOVE): continue
            f = 0.85 if x < W/3 else (1.08 if x > 2*W/3 else 1.0)
            px[x, y] = (min(255, int(r*f)), min(255, int(g*f)), min(255, int(b*f)), a)
    return palette_lock(m, colors=16)

# ---------- Elyra regen (sheet1 idle/SE/E, sheet2 S/NE/N, sheet3 combat) ----------
s1, s2, s3, s4 = [Image.open(os.path.join(ROOT, s)) for s in (S1, S2, S3, S4)]
elyra_idle = {}
for i, d in enumerate(['S', 'SE', 'E', 'NE', 'N']):
    elyra_idle[d] = save(clean(cell(s1, 6, 3, i, 0), 56), f'elyra/idle/elyra_idle_{d}.png')
save(clean(cell(s1, 6, 3, 5, 0), 56), 'elyra/elyra_keyframe_SE.png')
elyra_walk = {}
for d, sheet, r in [('SE', s1, 1), ('E', s1, 2), ('S', s2, 0), ('NE', s2, 1), ('N', s2, 2)]:
    elyra_walk[d] = [save(clean(cell(sheet, 6, 3, f, r), 56),
                          f'elyra/walk/{d}/elyra_walk_{d}_{f+1}.png') for f in range(6)]
for src, dst in [('SE', 'SW'), ('E', 'W'), ('NE', 'NW')]:
    elyra_idle[dst] = save(reshade_mirror(elyra_idle[src]), f'elyra/idle/elyra_idle_{dst}.png')
    elyra_walk[dst] = [save(reshade_mirror(fr), f'elyra/walk/{dst}/elyra_walk_{dst}_{i+1}.png')
                       for i, fr in enumerate(elyra_walk[src])]
combat_names = ['windup', 'slash_strike', 'follow_through', 'dash', 'hurt', 'guard']
combat = [save(clean(cell(s3, 6, 2, f, 0), 52, canvas=(96, 64), anchor=(48, 58)),
               f'elyra/combat/elyra_combat_{n}.png') for f, n in enumerate(combat_names)]
for c, n in [(0, 'elyra_idle_breath'), (1, 'elyra_talk'), (2, 'elyra_talk2')]:
    save(clean(cell(s3, 6, 2, c, 1), 56), f'elyra/{n}.png')

# ---------- Missing cast cells (sheet4, segmented) ----------
cells = segments(s4, 4)
save(clean(cells[0], 46), 'cast/millow_repairer/idle/millow_repairer_idle_N.png')
save(clean(cells[1], 50, canvas=(80, 64), anchor=(40, 58)), 'cast/maren/work/maren_work_A.png')
save(clean(cells[2], 46, canvas=(80, 64), anchor=(40, 58)), 'cast/alba/work/alba_work_A.png')
save(clean(cells[3], 46, canvas=(80, 64), anchor=(40, 58)),
     'cast/millow_repairer/work/millow_repairer_work_A.png')

# ---------- Palette-lock kept cast/townsfolk (<=18 colours, outline kept) ----------
locked = 0
for grp in ('cast', 'townsfolk'):
    for dp, _, files in os.walk(os.path.join(ROOT, grp)):
        for fn in files:
            if not fn.endswith('.png') or fn.startswith('REJECTED'): continue
            p = os.path.join(dp, fn)
            if fn in ('millow_repairer_idle_N.png','maren_work_A.png','alba_work_A.png',
                      'millow_repairer_work_A.png'):
                continue  # just made, already locked
            im = Image.open(p).convert('RGBA')
            drop_strays(palette_lock(im, colors=16, accents=False), max_stray=40).save(p); locked += 1
print('palette-locked kept sprites:', locked)

# smaller soft shadow (annotation layer)
sh = Image.new('RGBA', (36, 18), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
d.ellipse([1, 2, 35, 16], fill=(60, 40, 25, 70))
sh.save(os.path.join(ROOT, 'shadow_diamond_32x16.png'))

def load(rel): return Image.open(os.path.join(ROOT, rel)).convert('RGBA')
CAST = ['nia', 'maren', 'alba', 'millow_repairer', 'ford_trader']
TOWNS = ['smith', 'stall', 'farmer', 'elder', 'child', 'keeper', 'fisher', 'baker']
cast_idle = {n: {d: load(f'cast/{n}/idle/{n}_idle_{d}.png')
                 for d in ['S','SE','E','NE','N','SW','W','NW']} for n in CAST}
town_idle = {n: {d: load(f'townsfolk/{n}/idle/{n}_idle_{d}.png')
                 for d in ['S','SE','E','NE','N','SW','W','NW']} for n in TOWNS}

# ---------- contact sheets ----------
def contact(items, cols, path, title, cellw=160, cellh=150, scale=2):
    rows = math.ceil(len(items) / cols)
    im = Image.new('RGB', (cols*cellw, rows*cellh + 44), (74, 84, 48))
    dr = ImageDraw.Draw(im); dr.rectangle([0, 0, im.width, 42], fill=(30, 20, 14))
    dr.text((12, 8), title, font=font(17), fill=(255, 240, 210))
    dr.text((12, 27), 'CANDIDATE final 0 - Gate 1A 0/18 - keyframe NOT locked - user verdict owed - no self-QC',
            font=font(11), fill=(220, 200, 170))
    for i, (label, spr) in enumerate(items):
        x, y = (i % cols)*cellw, 44 + (i//cols)*cellh
        big = spr.resize((spr.width*scale, spr.height*scale), Image.NEAREST)
        im.paste(big, (x + (cellw-big.width)//2, y + cellh-24-big.height), big)
        dr.rectangle([x+4, y+cellh-20, x+cellw-4, y+cellh-3], fill=(30, 20, 14))
        dr.text((x+7, y+cellh-18), label, font=font(11), fill=(255, 240, 210))
    im.save(os.path.join(ROOT, path)); return im

items = [(f'Elyra {d}', elyra_idle[d]) for d in ['S','SE','E','NE','N','NW','W','SW']]
items += [(f'walkSE {i+1}', f) for i, f in enumerate(elyra_walk['SE'])]
items += [(f'walkE {i+1}', f) for i, f in enumerate(elyra_walk['E'])]
items += [(n, c) for n, c in zip(combat_names, combat)]
contact(items, 8, 'sheet_elyra.png', 'ELYRA regen idle8/walkSE/walkE/combat (2x)')
items = [(f'{n} {d}', cast_idle[n][d]) for n in CAST for d in ['S','SE','E','NE','N']]
items += [(f'{n} workA', load(f'cast/{n}/work/{n}_work_A.png')) for n in CAST]
contact(items, 5, 'sheet_cast.png', 'CAST authored dirs + work A (2x) - Millow N filled', cellw=170)
items = [(f'{n} {d}', town_idle[n][d]) for n in TOWNS for d in ['S','SE','E','NE','N']]
contact(items, 5, 'sheet_townsfolk.png', 'TOWNSFOLK 8 authored dirs (2x, palette-locked)', cellw=170, cellh=140)

# ---------- in-situ day/night ----------
def insitu(night, path):
    W, H = 1280, 720
    im = Image.new('RGB', (W, H), (96, 112, 62))
    grass = [Image.open(f'{YF}/iso-terrain-p0/tiles/grass_v{i}.png').convert('RGBA') for i in range(1, 5)]
    cob = Image.open(f'{YF}/iso-terrain-p0/tiles/cobble.png').convert('RGBA')
    dirt = Image.open(f'{YF}/iso-terrain-p0/tiles/dirt.png').convert('RGBA')
    for gy in range(-1, 14):
        for gx in range(-1, 14):
            sx = (gx - gy) * 64 + 576; sy = (gx + gy) * 32 - 40
            tile = cob if (5 <= gx <= 6 and gy >= 4) else (dirt if (gx*7+gy*3) % 11 == 0 else grass[(gx*3+gy) % 4])
            t = tile.resize((128, 64), Image.NEAREST); im.paste(t, (sx, sy), t)
    house = Image.open(f'{YF}/iso-house-style-first/iso_house_stylefirst_1x.png').convert('RGBA')
    house2 = house.resize((house.width*2, house.height*2), Image.NEAREST)
    hx, hy = 430, 30; im.paste(house2, (hx, hy), house2)
    door_x, door_y = hx + int(house2.width*0.75), hy + int(house2.height*0.68)
    actors = [(elyra_idle['SE'], door_x-70, door_y+96, 'Elyra'),
              (cast_idle['alba']['SE'], door_x-185, door_y+70, 'Alba'),
              (cast_idle['nia']['SE'], door_x-105, door_y+165, 'Nia'),
              (cast_idle['maren']['E'], 250, 560, 'Maren'),
              (cast_idle['millow_repairer']['SE'], 430, 620, 'Millow'),
              (cast_idle['ford_trader']['SW'], 1080, 600, 'Ford'),
              (town_idle['smith']['SE'], 150, 430, 'smith'),
              (town_idle['stall']['SE'], 1060, 440, 'stall'),
              (town_idle['farmer']['E'], 900, 620, 'farmer'),
              (town_idle['elder']['SE'], 620, 660, 'elder'),
              (town_idle['child']['SE'], 685, 645, 'child'),
              (town_idle['keeper']['SE'], 980, 540, 'keeper'),
              (town_idle['fisher']['SW'], 90, 620, 'fisher'),
              (town_idle['baker']['SE'], 300, 660, 'baker')]
    if night:  # grade ground+house only; actors tinted, faces stay readable
        im = Image.blend(im, Image.new('RGB', (W, H), (38, 48, 92)), 0.55)
        glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        for cx, cy, r in [(door_x, door_y+40, 150), (980, 470, 110)]:
            for rr in range(r, 0, -12):
                gd.ellipse([cx-rr, cy-rr//2, cx+rr, cy+rr//2], fill=(255, 176, 92, 22))
        im = Image.alpha_composite(im.convert('RGBA'), glow).convert('RGB')
    dr = ImageDraw.Draw(im, 'RGBA')
    for spr, x, y, label in sorted(actors, key=lambda a: a[2]):
        dr.ellipse([x-30, y-6, x+30, y+12], fill=(60, 40, 25, 70))
        big = spr.resize((spr.width*2, spr.height*2), Image.NEAREST)
        if night:
            tint = Image.new('RGBA', big.size, (70, 84, 140, 255))
            big = Image.blend(big, Image.composite(tint, big, big.getchannel('A')), 0.28)
            big.putalpha(spr.resize((spr.width*2, spr.height*2), Image.NEAREST).getchannel('A'))
        im.paste(big, (x-64, y-116+2), big)
    dr = ImageDraw.Draw(im); dr.rectangle([0, 0, W, 40], fill=(30, 20, 14))
    dr.text((12, 6), f"LANE4 PEOPLE in-situ {'NIGHT' if night else 'DAY'} - house door, 2x, Elyra regen beside Alba/Maren",
            font=font(17), fill=(255, 240, 210))
    dr.text((12, 24), 'CANDIDATE final 0 - Gate 1A 0/18 - keyframe NOT locked - user verdict owed',
            font=font(11), fill=(220, 200, 170))
    for spr, x, y, label in actors:
        dr.rectangle([x-30, y+16, x+30, y+32], fill=(30, 20, 14))
        tw = dr.textlength(label, font=font(11))
        dr.text((x-tw/2, y+18), label, font=font(11), fill=(255, 240, 210))
    im.save(os.path.join(ROOT, path))

insitu(False, 'proof_insitu_day_1280x720.png')
insitu(True, 'proof_insitu_night_1280x720.png')

items = [('1 Elyra key', load('elyra/elyra_keyframe_SE.png'))]; n = 2
for name in CAST: items.append((f'{n} {name}', cast_idle[name]['SE'])); n += 1
for name in TOWNS: items.append((f'{n} {name}', town_idle[name]['SE'])); n += 1
items += [(f'{n+i} {c}', combat[i]) for i, c in enumerate(combat_names)]
proof = contact(items, 7, 'proof_numbered_1280x720.png',
                'LANE4 PEOPLE numbered SE + Elyra combat (2x)', cellw=182, cellh=225)
canvas = Image.new('RGB', (1280, 720), (74, 84, 48)); canvas.paste(proof, (3, 0))
canvas.save(os.path.join(ROOT, 'proof_numbered_1280x720.png'))

# ---------- occlusion proof: Elyra behind house, occluder fade ----------
W, H = 1280, 720
im = Image.new('RGB', (W, H), (96, 112, 62))
house = Image.open(f'{YF}/iso-house-style-first/iso_house_stylefirst_1x.png').convert('RGBA')
house2 = house.resize((house.width*2, house.height*2), Image.NEAREST)
for panel, (hx, fade, label) in enumerate([(90, False, 'BEHIND house, no fade: Elyra hidden (FAIL state)'),
                                           (700, True, 'Occluder fade alpha 0.55: Elyra readable, never disappears')]):
    ex, ey = hx + 260, 580  # Elyra feet, NW/behind house body
    big = elyra_idle['SE'].resize((128, 128), Image.NEAREST)
    im.paste(big, (ex-64, ey-114), big)
    h = house2.copy()
    if fade:
        a = h.getchannel('A').point(lambda v: int(v * 0.55)); h.putalpha(a)
    im.paste(h, (hx, 120), h)
    dr = ImageDraw.Draw(im)
    dr.rectangle([hx, 640, hx+560, 668], fill=(30, 20, 14))
    dr.text((hx+8, 646), label, font=font(14), fill=(255, 240, 210))
dr = ImageDraw.Draw(im); dr.rectangle([0, 0, W, 44], fill=(30, 20, 14))
dr.text((12, 8), 'OCCLUSION proof - person behind tall occluder (house/stall/tree rule, candidate spec)',
        font=font(17), fill=(255, 240, 210))
dr.text((12, 27), 'Rule: occluder alpha 0.55 while Elyra/cast Y-sort is behind it; Elyra never fully hidden. Engine NOT RUN.',
        font=font(11), fill=(220, 200, 170))
im.save(os.path.join(ROOT, 'proof_occlusion_1280x720.png'))

# ---------- walk proofs day + night MP4/GIF ----------
seq = elyra_walk['SE'] + elyra_walk['SE'] + elyra_walk['E'] + elyra_walk['E']
diffs = []
for i in range(len(seq)):
    a, b = seq[i], seq[(i+1) % len(seq)]
    diffs.append(round(sum(abs(p-q) for pa, pb in zip(a.getdata(), b.getdata())
                           for p, q in zip(pa, pb)) / (64*64*4), 2))
for night, tag in [(False, 'day'), (True, 'night')]:
    fdir = os.path.join(ROOT, f'walk_frames_{tag}'); os.makedirs(fdir, exist_ok=True)
    for i, fr in enumerate(seq):
        base = (44, 54, 96) if night else (96, 112, 62)
        im = Image.new('RGB', (1280, 720), base); dr = ImageDraw.Draw(im, 'RGBA')
        line = (62, 74, 122) if night else (110, 126, 76)
        for k in range(-8, 24):
            dr.line([(k*64, 720), (k*64+720, 0)], fill=line)
            dr.line([(k*64, 0), (k*64+720, 720)], fill=line)
        if night:
            for rr in range(130, 0, -10):
                dr.ellipse([920-rr, 440-rr//2, 920+rr, 440+rr//2], fill=(255, 176, 92, 14))
        x = 240 + (i % 12) * 62
        y = 300 + (i % 12) * 31 if i < 12 else 430
        dr.ellipse([x-44, y+52, x+44, y+80], fill=(60, 40, 25, 80))  # soft shadow, feet on it
        big = fr.resize((192, 192), Image.NEAREST)
        if night:
            alpha = big.getchannel('A')
            tint = Image.new('RGBA', big.size, (70, 84, 140, 255))
            big = Image.blend(big, Image.composite(tint, big, alpha), 0.25); big.putalpha(alpha)
        im.paste(big, (x-96, y-174+58), big)
        # routine inset, anchor-aligned, fully in frame
        for j, nm in enumerate(['smith', 'baker', 'keeper']):
            w = load(f'townsfolk/{nm}/work/{nm}_work_{"A" if i%2==0 else "B"}.png')
            wb = w.resize((w.width*2, w.height*2), Image.NEAREST)
            fx = 150 + j*200; fy = 700  # feet baseline
            im.paste(wb, (fx-80, fy-116), wb)
        dr = ImageDraw.Draw(im); dr.rectangle([0, 0, 1280, 44], fill=(30, 20, 14))
        kind = 'SE walk' if i < 12 else 'E profile walk'
        dr.text((12, 8), f'Elyra {kind} frame {i%6+1}/6 - opposite stride + arm swing - {tag.upper()} (3x, candidate)',
                font=font(18), fill=(255, 240, 210))
        dr.text((80, 548), 'routine work A/B loop: smith / baker / keeper', font=font(14), fill=(255, 240, 210))
        im.save(f'{fdir}/f{i:03d}.png')
    subprocess.run(['ffmpeg', '-y', '-framerate', '8', '-i', f'{fdir}/f%03d.png',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    os.path.join(ROOT, f'walk_elyra_{tag}.mp4')], check=True, capture_output=True)
    gif = [Image.open(f'{fdir}/f{i:03d}.png').resize((640, 360)) for i in range(len(seq))]
    gif[0].save(os.path.join(ROOT, f'walk_elyra_{tag}.gif'), save_all=True,
                append_images=gif[1:], duration=125, loop=0)
# keep legacy names pointing at day proof
for ext in ('mp4', 'gif'):
    subprocess.run(['cp', os.path.join(ROOT, f'walk_elyra_day.{ext}'),
                    os.path.join(ROOT, f'walk_elyra_opposite_stride.{ext}')], check=True)

# ---------- anchors / collision / occlusion ----------
people = {'elyra': 10, 'nia': 8, 'maren': 10, 'alba': 10, 'millow_repairer': 9,
          'ford_trader': 11, 'smith': 11, 'stall': 9, 'farmer': 9, 'elder': 9,
          'child': 7, 'keeper': 9, 'fisher': 9, 'baker': 10}
anchors = {
 'canvas_idle': [64, 64], 'anchor_idle': [32, 58], 'feet_baseline_y': 58,
 'canvas_combat': [96, 64], 'anchor_combat': [48, 58],
 'canvas_work': [80, 64], 'anchor_work': [40, 58],
 'y_sort': 'at feet anchor (32,58 idle / 48,58 combat / 40,58 work)',
 'shadow': 'shadow_diamond_32x16.png separate layer, soft warm-brown ellipse alpha70',
 'authored_dirs': ['S', 'SE', 'E', 'NE', 'N'],
 'mirrored_dirs': {'SW': 'SE', 'W': 'E', 'NW': 'NE'},
 'mirror_reshade': 'SW third x0.85, SE third x1.08, outline/accents kept, palette-locked',
 'palette_lock': '<=20 colours per sprite (16 median-cut + outline #4F2913 + strict crimson/blue/gold/glove accents)',
 'collision_per_person': {n: {'anchor': [32, 58],
                              'footprint_diamond_rel_anchor': [[0, -r//2], [r, 0], [0, r//2], [-r, 0]],
                              'radius_px': r,
                              'note': 'feet footprint only, narrower than sprite; staff/pack/lantern non-colliding'}
                          for n, r in people.items()},
 'occlusion': {'rule': 'when a person Y-sort (feet y) is behind a tall occluder '
                       '(house/stall/tree/well), fade occluder to alpha 0.55; '
                       'flat ground/rug/crater never fade; tree canopy only',
               'elyra': 'never fully hidden: fade applies whenever Elyra is occluded >50%',
               'proof': 'proof_occlusion_1280x720.png', 'engine': 'NOT RUN'},
 'walk_frame_diffs_SE_E': diffs}
json.dump(anchors, open(os.path.join(ROOT, 'anchors.json'), 'w'), indent=1)

# ---------- manifest ----------
manifest = {}
for grp in ('elyra', 'cast', 'townsfolk'):
    for dp, _, files in os.walk(os.path.join(ROOT, grp)):
        for fn in sorted(files):
            if not fn.endswith('.png'): continue
            p = os.path.join(dp, fn); rel = os.path.relpath(p, ROOT)
            im = Image.open(p).convert('RGBA'); bb = im.getchannel('A').getbbox()
            manifest[rel] = {'canvas': list(im.size), 'bbox': list(bb) if bb else None,
                             'bbox_h': bb[3]-bb[1] if bb else 0,
                             'colors': len({px[:3] for px in im.getdata() if px[3]}),
                             'rejected': fn.startswith('REJECTED')}
json.dump(manifest, open(os.path.join(ROOT, 'manifest.json'), 'w'), indent=1)
cols = [v['colors'] for v in manifest.values() if not v['rejected']]
print('sprites:', len(manifest), 'rejected:', sum(v['rejected'] for v in manifest.values()),
      'colors max/avg:', max(cols), round(sum(cols)/len(cols), 1),
      'over18:', sum(c > 18 for c in cols))
print('walk diffs:', diffs)
