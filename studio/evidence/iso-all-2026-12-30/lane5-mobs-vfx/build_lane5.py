#!/usr/bin/env python3
"""Lane5 cleanup/split/proof ONLY. Art: image-gen sheets in raw/ + existing
candidate sprites copied as-is. Telegraph shapes are code-geometry masks
(contains==damage), not pictorial art. No procedural pictorial art."""
import json, math, os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ROOT = os.path.dirname(os.path.abspath(__file__))
YF = os.path.expanduser('~/workspace/your_files')
OUTLINE = (0x4F, 0x29, 0x13)
anchors = {}

def key_magenta(im):
    im = im.convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            # magenta-ness: high r,b low g
            m = min(r, b) - g
            if m > 60 and r > 110 and b > 110:
                px[x, y] = (0, 0, 0, 0)
            elif m > 25:  # despill fringe
                px[x, y] = (max(0, r - m), g, max(0, b - m), 255)
    return im

def clean(im, sat=0.85, colors=40, outline=True):
    im = key_magenta(im)
    bbox = im.getbbox()
    if bbox: im = im.crop(bbox)
    rgb = Image.new('RGB', im.size, (0, 0, 0)); rgb.paste(im, mask=im.split()[3])
    rgb = ImageEnhance.Color(rgb).enhance(sat)
    rgb = rgb.quantize(colors=colors, method=Image.MEDIANCUT).convert('RGB')
    out = rgb.convert('RGBA'); out.putalpha(im.split()[3].point(lambda a: 255 if a > 40 else 0))
    if outline:
        a = out.split()[3]; px = out.load(); ap = a.load()
        edge = []
        for y in range(out.height):
            for x in range(out.width):
                if ap[x, y] and (x == 0 or y == 0 or x == out.width-1 or y == out.height-1
                                 or not ap[x-1, y] or not ap[x+1, y] or not ap[x, y-1] or not ap[x, y+1]):
                    edge.append((x, y))
        for x, y in edge:
            r, g, b, _ = px[x, y]
            px[x, y] = (int(r*.3+OUTLINE[0]*.7), int(g*.3+OUTLINE[1]*.7), int(b*.3+OUTLINE[2]*.7), 255)
    return out

def place(im, canvas, anchor, top=0):
    aw, ah = anchor
    maxw, maxh = canvas[0], ah + 1 - top
    s = min(maxw / im.width, maxh / im.height)
    nw, nh = max(1, round(im.width*s)), max(1, round(im.height*s))
    im2 = im.resize((nw, nh), Image.NEAREST)
    c = Image.new('RGBA', canvas, (0, 0, 0, 0))
    c.alpha_composite(im2, (aw - nw//2, ah + 1 - nh))
    return c

def split_sheet(path, cols, rows, names, canvas, anchor, subdir, sat=0.85, colors=40, outline=True, canvases=None, top=0):
    sheet = Image.open(path).convert('RGB')
    cw, ch = sheet.width // cols, sheet.height // rows
    os.makedirs(os.path.join(ROOT, subdir), exist_ok=True)
    made = []
    for i, name in enumerate(names):
        if not name: continue
        cx, cy = (i % cols) * cw, (i // cols) * ch
        cell = sheet.crop((cx, cy, cx + cw, cy + ch))
        im = clean(cell, sat=sat, colors=colors, outline=outline)
        cv, an = (canvases[i] if canvases else (canvas, anchor))
        out = place(im, cv, an, top=top)
        rel = f"{subdir}/{name}.png"
        out.save(os.path.join(ROOT, rel))
        anchors[name] = {"file": rel, "canvas": list(cv), "anchor": list(an),
                         "content_bbox": list(out.getbbox() or (0,0,0,0))}
        made.append(name)
    return made

RAW = os.path.join(ROOT, 'raw')
def rawfile(tag):
    return [os.path.join(RAW, f) for f in os.listdir(RAW) if tag in f and f.endswith('.webp')][0]

# --- 1 HUSK new: N walk 6, attack S 4 + stagger 2, attack N 3 + idle-back + death 2
husk_names = ([f'husk_walk_N_{i}' for i in range(1, 7)] +
              [f'husk_attack_S_{i}' for i in range(1, 5)] + ['husk_stagger_1', 'husk_stagger_2'] +
              [f'husk_attack_N_{i}' for i in range(1, 4)] + ['husk_idle_N_alt', 'husk_death_1', 'husk_death_2'])
husk_canvases = ([((48, 64), (24, 59))] * 6 + [((76, 64), (38, 59))] * 4 +
                 [((48, 64), (24, 59))] * 2 + [((76, 64), (38, 59))] * 3 +
                 [((48, 64), (24, 59))] + [((64, 64), (32, 59))] * 2)
split_sheet(rawfile('865dfe36'), 6, 3, husk_names, (48, 64), (24, 59),
            '01-husk/new', sat=0.9, colors=28, canvases=husk_canvases, top=9)

# --- 3 BRUTE: idle SE/S/E/N, walk SE 4, slam 3 + stagger
brute_names = (['brute_idle_SE', 'brute_idle_S', 'brute_idle_E', 'brute_idle_N'] +
               [f'brute_walk_SE_{i}' for i in range(1, 5)] +
               ['brute_slam_1_windup', 'brute_slam_2_strike', 'brute_slam_3_follow', 'brute_stagger'])
brute_canvases = [((96, 96), (48, 91))] * 8 + [((112, 96), (56, 91))] * 4
split_sheet(rawfile('7168fa38'), 4, 3, brute_names, (96, 96), (48, 91),
            '03-brute', sat=0.82, colors=36, canvases=brute_canvases, top=11)

# --- 2 REMNANT phases: P1 idle/windup/slam/stagger, P2 roar/leap/slam/death
rem_names = ['remnant_p1_idle', 'remnant_p1_windup', 'remnant_p1_slam', 'remnant_p1_stagger',
             'remnant_p2_roar', 'remnant_p2_leap', 'remnant_p2_slam', 'remnant_death']
split_sheet(rawfile('dd368412'), 4, 2, rem_names, (192, 176), (96, 169),
            '02-remnant/new', sat=0.68, colors=44, top=29)

# --- 4/8/9 VFX ambient sheet
vfx_names = ['dawnbrand_1_glow', 'dawnbrand_2_burst', 'dawnbrand_3_beam', 'dawnbrand_4_ring',
             'smoke_1_puff', 'smoke_2_cloud', 'forge_fire', 'hearth_fire',
             'hit_1_spark', 'hit_2_burst', 'death_1_dissolve', 'death_2_ash',
             'crystal_1_dim', 'crystal_2_glow', 'crystal_3_ring', 'crystal_4_motes']
vfx_canvases = ([((96, 96), (48, 91))] * 2 + [((96, 128), (48, 123)), ((128, 64), (64, 31))] +
                [((96, 96), (48, 91))] * 10 + [((128, 64), (64, 31)), ((96, 96), (48, 91))])
split_sheet(rawfile('a4a057da'), 4, 4, vfx_names, (96, 96), (48, 91),
            'vfx-new', sat=0.78, colors=40, outline=False, canvases=vfx_canvases)

# --- copy existing keeps (unchanged bytes)
def copy(src, dstrel, anchor=None):
    dst = os.path.join(ROOT, dstrel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(src, dst)
    im = Image.open(dst)
    anchors[os.path.splitext(os.path.basename(dstrel))[0]] = {
        "file": dstrel, "canvas": list(im.size),
        "anchor": anchor or [im.width // 2, im.height - 5],
        "content_bbox": list(im.convert('RGBA').getbbox() or (0, 0, 0, 0)), "kept_existing": True}

for d in ['S', 'SE', 'E', 'NE', 'N', 'SW', 'W', 'NW']:
    copy(f'{YF}/iso-husk-motion/idle/husk_idle_{d}.png', f'01-husk/keep/idle/husk_idle_{d}.png', [24, 59])
for d in ['S', 'SE', 'E', 'NE', 'SW', 'W', 'NW']:
    for i in range(1, 7):
        copy(f'{YF}/iso-husk-motion/walk/{d}/husk_walk_{d}_{i}.png', f'01-husk/keep/walk/{d}/husk_walk_{d}_{i}.png', [24, 59])
for i in range(1, 5):
    copy(f'{YF}/iso-husk-motion/attack/husk_attack_SE_{i}.png', f'01-husk/keep/attack/husk_attack_SE_{i}.png', [38, 59])
copy(f'{YF}/ch1-landmarks-boss/sprites/remnant_boss.png', '02-remnant/keep/remnant_boss_qc78.png', [120, 272])
copy(f'{YF}/ch1-landmarks-boss/sprites/sanctuary_dawnbrand.png', '04-dawnbrand/sanctuary_dawnbrand_keep.png', [168, 304])
vfxkeep = {
 '05-blade-shards': ['01_slash_1_begin', '02_slash_2_sweep', '03_slash_3_peak_shards', '04_slash_4_dissolve'],
 '06-dash-afterimage': ['05_dash_1_afterimage', '06_dash_2_trail'],
 '07-telegraphs/keep': ['11_telegraph_diamond_1_warn', '12_telegraph_diamond_2_pulse',
                        '13_telegraph_diamond_3_grow', '23_telegraph_diamond_4_peak', '14_telegraph_lane_1'],
 '09-hit-death-crystal-weather/keep': ['07_impact_1_small', '08_impact_2_medium', '09_impact_3_heavy',
                        '10_impact_4_fade_chips', '15_corruption_1_tendrils', '16_corruption_2_whip',
                        '17_corruption_3_spores', '18_corruption_4_fade', '19_heal_1_motes',
                        '20_heal_2_ring_motes', '21_heal_3_bloom', '22_heal_4_fade_motes']}
for sub, names in vfxkeep.items():
    for n in names:
        copy(f'{YF}/ch1-vfx-ui-audio/vfx/frames/{n}.png', f'{sub}/{n}.png')
for n in ['rain_streak', 'splash_crown', 'ripple_ring', 'snowflake_s', 'snowflake_m', 'snowflake_l', 'breath_puff']:
    copy(f'{YF}/weather-v2/atlas/{n}.png', f'09-hit-death-crystal-weather/weather/{n}.png')
# move new vfx into role dirs
rolemap = {'dawnbrand': '04-dawnbrand', 'smoke': '08-smoke-forge-hearth', 'forge': '08-smoke-forge-hearth',
           'hearth': '08-smoke-forge-hearth', 'hit': '09-hit-death-crystal-weather',
           'death': '09-hit-death-crystal-weather', 'crystal': '09-hit-death-crystal-weather'}
for n in vfx_names:
    sub = rolemap[n.split('_')[0]]
    dst = os.path.join(ROOT, sub); os.makedirs(dst, exist_ok=True)
    shutil.move(os.path.join(ROOT, 'vfx-new', n + '.png'), os.path.join(dst, n + '.png'))
    anchors[n]['file'] = f'{sub}/{n}.png'
os.rmdir(os.path.join(ROOT, 'vfx-new'))

# --- 7 telegraph code-geometry masks: exact 2:1, RED, contains==damage
os.makedirs(os.path.join(ROOT, '07-telegraphs'), exist_ok=True)
def telegraph(name, size, shape):
    im = Image.new('RGBA', size, (0, 0, 0, 0)); dr = ImageDraw.Draw(im, 'RGBA')
    w, h = size; cx, cy = w // 2, h // 2
    if shape == 'ellipse':
        dr.ellipse([2, 2, w-3, h-3], fill=(227, 0, 0, 110), outline=(255, 37, 62, 255), width=3)
    elif shape == 'diamond':
        pts = [(cx, 2), (w-3, cy), (cx, h-3), (2, cy)]
        dr.polygon(pts, fill=(227, 0, 0, 110)); dr.line(pts + [pts[0]], fill=(255, 37, 62, 255), width=3)
    elif shape == 'wedge':  # grid-space +-55deg, range 1.7 tiles, projected 2:1 (combat canon)
        pts = [(cx, cy)]
        for a in range(-55, 56, 5):
            gx, gy = 1.7 * math.cos(math.radians(a)), 1.7 * math.sin(math.radians(a))
            pts.append((cx + (gx - gy) * 64, cy + (gx + gy) * 32))
        dr.polygon(pts, fill=(227, 0, 0, 110)); dr.line(pts + [pts[0]], fill=(255, 37, 62, 255), width=3)
    elif shape == 'lane':  # 4x1 tiles along SE axis, 2:1 edges
        pts = [(cx-128, cy-64), (cx+64, cy-32), (cx+128, cy+64), (cx-64, cy+32)]
        dr.polygon(pts, fill=(227, 0, 0, 110)); dr.line(pts + [pts[0]], fill=(255, 37, 62, 255), width=3)
        for t in (-0.5, 0, 0.5):
            x, y = cx + t*128, cy + t*64
            dr.line([(x-16, y-8), (x+16, y+8)], fill=(255, 120, 120, 255), width=4)
    dr.ellipse([cx-3, cy-3, cx+3, cy+3], fill=(255, 255, 255, 255))  # origin pip
    im.save(os.path.join(ROOT, '07-telegraphs', name + '.png'))
    anchors[name] = {"file": f'07-telegraphs/{name}.png', "canvas": list(size),
                     "anchor": [cx, cy], "code_geometry": True,
                     "rule": "contains==damage; render above ground/props/roof-fade, never hidden; unshaded day/night/weather"}
telegraph('telegraph_ellipse_192x96', (192, 96), 'ellipse')
telegraph('telegraph_diamond_192x96', (192, 96), 'diamond')
telegraph('telegraph_wedge_swipe', (320, 192), 'wedge')
telegraph('telegraph_lane_256x128', (256, 128), 'lane')

with open(os.path.join(ROOT, 'anchors.json'), 'w') as f:
    json.dump(anchors, f, indent=1)
print('sprites:', len(anchors))
