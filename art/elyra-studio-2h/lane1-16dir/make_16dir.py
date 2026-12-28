#!/usr/bin/env python3
"""Lane1: Elyra 16-dir detailed 256x384. Existing 8 from elyra-8dir (baked shards
subtracted via rig_layers shard mask), 8 intermediates sliced from raw sheet."""
from PIL import Image, ImageDraw, ImageFont
import os, json, math, hashlib

OUT = os.path.expanduser('~/workspace/your_files/elyra-studio-2h/lane1-16dir')
SRC8 = os.path.expanduser('~/workspace/your_files/elyra-8dir')
RAW = os.path.join(OUT, 'raw/media-generation-create-one-clean-sprite-sheet-0-f2d11fde-009b-498c-abc8-46f5cb536725.webp')
CELL = (256, 384); BASELINE = 368; SPRITE_H = 350
DIRS = ['s','sse','se','ese','e','ene','ne','nne','n','nnw','nw','wnw','w','wsw','sw','ssw']
EXISTING = {'s','se','e','ne','n','nw','w','sw'}
INTER_ORDER = ['sse','ese','ene','nne','nnw','wnw','wsw','ssw']  # raw sheet 4x2 reading order
os.makedirs(f'{OUT}/directions', exist_ok=True)
os.makedirs(f'{OUT}/layers', exist_ok=True)

def key_magenta(im):
    im = im.convert('RGB'); px = im.load(); w, h = im.size
    out = Image.new('RGBA', (w, h), (0,0,0,0)); op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r > 150 and b > 120 and g < 130 and r-g > 70 and b-g > 50:
                continue
            if r > 110 and b > 90 and g < 140:  # despill fringe
                r = min(r, g+80); b = min(b, g+70)
            op[x, y] = (r, g, b, 255)
    return out

def fit_cell(sprite):
    bb = sprite.getbbox(); sprite = sprite.crop(bb)
    scale = min(SPRITE_H/sprite.height, 240/sprite.width)
    nw, nh = max(1, round(sprite.width*scale)), max(1, round(sprite.height*scale))
    sprite = sprite.resize((nw, nh), Image.LANCZOS)
    a = sprite.split()[3].point(lambda v: 255 if v > 110 else 0)
    sprite.putalpha(a)
    cell = Image.new('RGBA', CELL, (0,0,0,0))
    cell.alpha_composite(sprite, ((CELL[0]-nw)//2, BASELINE-nh))
    return cell

bodies = {}
# existing 8: subtract baked-shard mask
for d in EXISTING:
    im = Image.open(f'{SRC8}/directions/elyra_{d}.png').convert('RGBA')
    mask = Image.open(f'{SRC8}/rig_layers/elyra_{d}_shards.png').convert('RGBA').split()[3]
    a = im.split()[3]
    a = Image.composite(Image.new('L', CELL, 0), a, mask.point(lambda v: 255 if v > 40 else 0))
    im.putalpha(a.point(lambda v: 255 if v > 110 else 0))
    bodies[d] = im
# intermediates from raw sheet
sheet = Image.open(RAW)
cw, ch = sheet.width//4, sheet.height//2
for i, d in enumerate(INTER_ORDER):
    cellimg = sheet.crop(((i % 4)*cw, (i//4)*ch, (i % 4+1)*cw, (i//4+1)*ch))
    bodies[d] = fit_cell(key_magenta(cellimg))

# 12 white shards, separate layer per dir (ring phase rotates with facing)
def shard_layer(idx):
    im = Image.new('RGBA', CELL, (0,0,0,0)); dr = ImageDraw.Draw(im)
    for k in range(12):
        ang = math.radians(idx*22.5 + k*30)
        cx = 128 + 102*math.sin(ang); cy = 190 - 168*math.cos(ang)*0.92 + (18 if k % 2 else -6)
        cx = max(14, min(242, cx)); cy = max(16, min(356, cy))
        s = 7 if k % 3 == 0 else 5
        dr.polygon([(cx,cy-s*2),(cx+s,cy),(cx,cy+s*2),(cx-s,cy)], fill=(248,250,255,255), outline=(150,162,205,255))
        dr.line([(cx,cy-s*2),(cx,cy+s*2)], fill=(195,205,235,255))
    return im

manifest = {'asset': 'elyra_16dir_detailed', 'status': 'candidate', 'cell': list(CELL),
            'baseline_y': BASELINE, 'directions': DIRS, 'frames': []}
composites = {}
for i, d in enumerate(DIRS):
    body, sh = bodies[d], shard_layer(i)
    comp = body.copy(); comp.alpha_composite(sh); composites[d] = comp
    body.save(f'{OUT}/directions/elyra_{d}_body_256x384.png')
    sh.save(f'{OUT}/layers/elyra_{d}_shards_256x384.png')
    comp.save(f'{OUT}/directions/elyra_{d}_256x384.png')
    manifest['frames'].append({'dir': d, 'angle_deg': i*22.5,
        'source': 'elyra-8dir detailed (shard mask subtracted)' if d in EXISTING else 'generated intermediate sheet, magenta-keyed',
        'body': f'directions/elyra_{d}_body_256x384.png', 'shards': f'layers/elyra_{d}_shards_256x384.png',
        'composite': f'directions/elyra_{d}_256x384.png', 'bbox': list(comp.getbbox())})

# atlas 4x4 composite + body-only atlas
for name, src in [('elyra_16dir_atlas_256x384.png', composites), ('elyra_16dir_body_atlas_256x384.png', bodies)]:
    atlas = Image.new('RGBA', (CELL[0]*4, CELL[1]*4), (0,0,0,0))
    for i, d in enumerate(DIRS):
        atlas.alpha_composite(src[d], ((i % 4)*CELL[0], (i//4)*CELL[1]))
    atlas.save(f'{OUT}/{name}')

# contact sheet: dark top 2 rows / light bottom 2 rows, labelled, 1x cells
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
except Exception: font = ImageFont.load_default()
prev = Image.new('RGB', (CELL[0]*4, (CELL[1]+28)*4), (18,16,28))
prev.paste((240,238,232), (0, prev.height//2, prev.width, prev.height))
dr = ImageDraw.Draw(prev)
for i, d in enumerate(DIRS):
    x, y = (i % 4)*CELL[0], (i//4)*(CELL[1]+28)
    prev.paste(composites[d], (x, y+28), composites[d])
    dr.text((x+12, y+4), d.upper(), font=font, fill=(255,210,90) if i//4 < 2 else (60,40,90))
prev.save(f'{OUT}/elyra_16dir_contact_sheet.png')
with open(f'{OUT}/manifest.json', 'w') as f: json.dump(manifest, f, indent=2)
print('built', len(DIRS), 'dirs; atlas', CELL[0]*4, CELL[1]*4)
