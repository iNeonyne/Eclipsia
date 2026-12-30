#!/usr/bin/env python3
"""Cleanup/proof ONLY. All pictorial art is image-gen (raw/) or existing candidate
sprites (old-QC74 house, terrain P0 tiles). No procedural/handmade art.
Chroma-key magenta, downscale to 48px family, palette quantize, outline lock,
mirror+re-shade SW/W/NW, anchors, proofs, walk mp4/gif."""
import json, math, os, subprocess
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
YF = os.path.expanduser('~/workspace/your_files')
RAW = {
 'elyra': 'raw/media-generation-pixel-art-rpg-character-sprite-0-63b8f8da-599f-4b31-a70e-5536310a5f07.webp',
 'cast': 'raw/media-generation-pixel-art-rpg-character-sprite-0-3f172620-c53d-4c91-8834-0128fc480077.webp',
 'towns': 'raw/media-generation-pixel-art-rpg-townsfolk-sprite-0-83ecaccd-7feb-4ca6-9293-9b9ffe22a1d4.webp',
 'work': 'raw/media-generation-pixel-art-rpg-townsfolk-work-a-0-1b223c26-8fa2-4d04-8c8c-ed7c8e5ee7eb.webp',
}
OUTLINE = (0x4F, 0x29, 0x13)
DIRS5 = ['S', 'SE', 'E', 'NE', 'N']
manifest = {}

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
            if r > 140 and b > 140 and g < 115 and r - g > 70 and b - g > 70:
                px[x, y] = (0, 0, 0, 0)
    return im

def clean(cell, target_h, canvas=(64, 64), anchor=(32, 58), colors=22):
    im = key_magenta(cell)
    bbox = im.getchannel('A').getbbox()
    if not bbox: return None
    im = im.crop(bbox)
    scale = target_h / im.height
    nw = max(1, round(im.width * scale))
    im = im.resize((nw, target_h), Image.LANCZOS)
    # binary alpha + despill fringe
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a < 128 or (r > 150 and b > 150 and g < 120):
                px[x, y] = (0, 0, 0, 0)
            else:
                px[x, y] = (r, g, b, 255)
    # palette quantize (cleanup only)
    rgb = Image.new('RGB', im.size, (0, 0, 0)); rgb.paste(im, mask=im.getchannel('A'))
    q = rgb.quantize(colors=colors, method=Image.MEDIANCUT).convert('RGB')
    out = q.convert('RGBA'); out.putalpha(im.getchannel('A'))
    # outline lock: dark boundary pixels -> #4F2913
    px = out.load(); W, H = out.size
    edge = []
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a and 0.3*r + 0.59*g + 0.11*b < 150:
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    nx, ny = x+dx, y+dy
                    if not (0 <= nx < W and 0 <= ny < H) or px[nx, ny][3] == 0:
                        edge.append((x, y)); break
    for x, y in edge: px[x, y] = OUTLINE + (255,)
    # place on canvas, feet at anchor
    can = Image.new('RGBA', canvas, (0, 0, 0, 0))
    bb = out.getchannel('A').getbbox(); out = out.crop(bb)
    can.paste(out, (anchor[0] - out.width // 2, anchor[1] - out.height + 1), out)
    return can

def cell(sheet, cols, rows, c, r):
    w, h = sheet.size
    return sheet.crop((round(c*w/cols), round(r*h/rows),
                       round((c+1)*w/cols), round((r+1)*h/rows)))

def save(im, rel, source):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p)
    bb = im.getchannel('A').getbbox()
    cols = len({px[:3] for px in im.getdata() if px[3]})
    manifest[rel] = {'source': source, 'canvas': im.size, 'bbox': bb,
                     'bbox_h': bb[3]-bb[1] if bb else 0, 'colors': cols}
    return im

def reshade_mirror(im):
    """Mirror + re-shade: SW third darkened, SE third lifted, outline kept."""
    m = im.transpose(Image.FLIP_LEFT_RIGHT).copy(); px = m.load(); W, H = m.size
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if not a or (r, g, b) == OUTLINE: continue
            f = 0.82 if x < W/3 else (1.10 if x > 2*W/3 else 1.0)
            px[x, y] = (min(255, int(r*f)), min(255, int(g*f)), min(255, int(b*f)), a)
    return m

def add_mirrors(person_dir, name, idle):
    for src, dst in [('SE', 'SW'), ('E', 'W'), ('NE', 'NW')]:
        if src in idle:
            idle[dst] = save(reshade_mirror(idle[src]),
                             f'{person_dir}/idle/{name}_idle_{dst}.png',
                             f'mirror+re-shade of authored {src}')

# ---------- Elyra ----------
sheet = Image.open(os.path.join(ROOT, RAW['elyra']))
elyra_idle = {}
for i, d in enumerate(DIRS5):
    elyra_idle[d] = save(clean(cell(sheet, 6, 7, i, 0), 57),
                         f'elyra/idle/elyra_idle_{d}.png', 'image-gen sheet1 row1')
save(clean(cell(sheet, 6, 7, 5, 0), 57), 'elyra/elyra_keyframe_SE.png',
     'image-gen sheet1 row1 col6 (keyframe candidate, NOT locked)')
add_mirrors('elyra', 'elyra', elyra_idle)
walk_rows = {'S': 1, 'SE': 2, 'E': 3, 'NE': 4, 'N': 5}
elyra_walk = {}
for d, r in walk_rows.items():
    frames = []
    for f in range(6):
        im = save(clean(cell(sheet, 6, 7, f, r), 57),
                  f'elyra/walk/{d}/elyra_walk_{d}_{f+1}.png',
                  f'image-gen sheet1 walk {d} f{f+1}')
        frames.append(im)
    elyra_walk[d] = frames
for src, dst in [('SE', 'SW'), ('E', 'W'), ('NE', 'NW')]:
    elyra_walk[dst] = [save(reshade_mirror(fr), f'elyra/walk/{dst}/elyra_walk_{dst}_{i+1}.png',
                            f'mirror+re-shade of walk {src}') for i, fr in enumerate(elyra_walk[src])]
combat_names = ['windup', 'slash_strike', 'follow_through', 'dash', 'hurt', 'guard']
combat = []
for f, n in enumerate(combat_names):
    combat.append(save(clean(cell(sheet, 6, 7, f, 6), 50, canvas=(96, 64), anchor=(48, 58)),
                       f'elyra/combat/elyra_combat_{n}.png', 'image-gen sheet1 row7'))

# ---------- Cast ----------
CAST = [('nia', 40), ('maren', 54), ('alba', 46), ('millow_repairer', 46), ('ford_trader', 48)]
sheet = Image.open(os.path.join(ROOT, RAW['cast']))
cast_idle = {}
for r, (name, th) in enumerate(CAST):
    idle = {}
    for i, d in enumerate(DIRS5):
        # known wrong-identity cell: millow N is Maren's back -> keep flagged, do not ship as idle
        if name == 'millow_repairer' and d == 'N':
            save(clean(cell(sheet, 6, 5, i, r), th),
                 f'cast/{name}/REJECTED_wrong_identity_N.png',
                 'image-gen sheet2: WRONG PERSON (Maren back), rejected')
            continue
        idle[d] = save(clean(cell(sheet, 6, 5, i, r), th),
                       f'cast/{name}/idle/{name}_idle_{d}.png', 'image-gen sheet2')
    add_mirrors(f'cast/{name}', name, idle); cast_idle[name] = idle
    # work col6: only Nia + Ford are correct identity; others are Nia -> rejected
    if name in ('nia', 'ford_trader'):
        save(clean(cell(sheet, 6, 5, 5, r), th, canvas=(80, 64), anchor=(40, 58)),
             f'cast/{name}/work/{name}_work_A.png', 'image-gen sheet2 work col')
    else:
        save(clean(cell(sheet, 6, 5, 5, r), th, canvas=(80, 64), anchor=(40, 58)),
             f'cast/{name}/REJECTED_wrong_identity_work.png',
             'image-gen sheet2 work col: WRONG PERSON (Nia), rejected')

# ---------- Townsfolk ----------
TOWNS = [('smith', 47), ('stall', 46), ('farmer', 47), ('elder', 44),
         ('child', 34), ('keeper', 52), ('fisher', 47), ('baker', 47)]
sheet = Image.open(os.path.join(ROOT, RAW['towns']))
town_idle = {}
for r, (name, th) in enumerate(TOWNS):
    idle = {}
    for i, d in enumerate(DIRS5):
        idle[d] = save(clean(cell(sheet, 6, 8, i, r), th),
                       f'townsfolk/{name}/idle/{name}_idle_{d}.png', 'image-gen sheet3')
    add_mirrors(f'townsfolk/{name}', name, idle); town_idle[name] = idle
    save(clean(cell(sheet, 6, 8, 5, r), th, canvas=(80, 64), anchor=(40, 58)),
         f'townsfolk/{name}/work/{name}_work_A.png', 'image-gen sheet3 work col')

# ---------- Routine / work frame B ----------
sheet = Image.open(os.path.join(ROOT, RAW['work']))
routine_order = [('cast', 'nia', 40), ('cast', 'maren', 50), ('cast', 'alba', 46),
                 ('cast', 'millow_repairer', 46), ('cast', 'ford_trader', 48),
                 ('townsfolk', 'smith', 44), ('townsfolk', 'stall', 44),
                 ('townsfolk', 'farmer', 46), ('townsfolk', 'elder', 40),
                 ('townsfolk', 'child', 36)]
for idx, (grp, name, th) in enumerate(routine_order):
    r, c = divmod(idx, 5)
    save(clean(cell(sheet, 5, 3, c, r), th, canvas=(80, 64), anchor=(40, 58)),
         f'{grp}/{name}/work/{name}_work_B.png', 'image-gen sheet4 routine')
bottom = [('townsfolk', 'keeper', 46), ('townsfolk', 'fisher', 42), ('townsfolk', 'baker', 42)]
for c, (grp, name, th) in enumerate(bottom):
    save(clean(cell(sheet, 6, 3, c, 2), th, canvas=(80, 64), anchor=(40, 58)),
         f'{grp}/{name}/work/{name}_work_B.png', 'image-gen sheet4 routine')
for c, n in [(3, 'elyra_idle_breath'), (4, 'elyra_talk'), (5, 'elyra_talk2')]:
    save(clean(cell(sheet, 6, 3, c, 2), 55), f'elyra/{n}.png',
         'image-gen sheet4 (halo broken-segmented here, dress differs)')

# shadow diamond (annotation layer, separate)
sh = Image.new('RGBA', (40, 24), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
d.polygon([(20, 2), (38, 12), (20, 22), (2, 12)], fill=(60, 40, 25, 90))
sh.save(os.path.join(ROOT, 'shadow_diamond_32x16.png'))

# ---------- sheets (contact) ----------
def contact(items, cols, path, title, cellw=150, cellh=150, scale=2):
    rows = math.ceil(len(items) / cols)
    im = Image.new('RGB', (cols*cellw, rows*cellh + 44), (74, 84, 48))
    dr = ImageDraw.Draw(im); dr.rectangle([0, 0, im.width, 42], fill=(30, 20, 14))
    dr.text((12, 8), title, font=font(17), fill=(255, 240, 210))
    dr.text((12, 27), 'CANDIDATE final 0 - Gate 1A 0/18 - user verdict NOT RUN - no self-QC',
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
contact(items, 8, 'sheet_elyra.png', 'ELYRA keyframe/idle8/walk/combat (2x)', cellw=160)
items = []
for name, _ in CAST:
    for d in ['S','SE','E','NE','N']:
        if d in cast_idle[name]: items.append((f'{name} {d}', cast_idle[name][d]))
        else: items.append((f'{name} {d} MISSING', Image.new('RGBA', (64, 64), (0,0,0,0))))
contact(items, 5, 'sheet_cast.png', 'CAST Nia/Maren/Alba/Millow/Ford authored dirs (2x)', cellw=170)
items = []
for name, _ in TOWNS:
    for d in ['S','SE','E','NE','N']:
        items.append((f'{name} {d}', town_idle[name][d]))
contact(items, 5, 'sheet_townsfolk.png', 'TOWNSFOLK 8 authored dirs (2x)', cellw=170, cellh=140)

# ---------- in-situ day/night 1280x720 ----------
def insitu(night, path):
    W, H = 1280, 720
    im = Image.new('RGB', (W, H), (96, 112, 62))
    grass = [Image.open(f'{YF}/iso-terrain-p0/tiles/grass_v{i}.png').convert('RGBA') for i in range(1, 5)]
    cob = Image.open(f'{YF}/iso-terrain-p0/tiles/cobble.png').convert('RGBA')
    dirt = Image.open(f'{YF}/iso-terrain-p0/tiles/dirt.png').convert('RGBA')
    # iso diamond ground at 2x (128x64 tiles)
    for gy in range(-1, 14):
        for gx in range(-1, 14):
            sx = (gx - gy) * 64 + 576; sy = (gx + gy) * 32 - 40
            lane = 5 <= gx <= 6 and gy >= 4
            tile = cob if lane else (dirt if (gx*7+gy*3) % 11 == 0 else grass[(gx*3+gy) % 4])
            t = tile.resize((128, 64), Image.NEAREST)
            im.paste(t, (sx, sy), t)
    house = Image.open(f'{YF}/iso-house-style-first/iso_house_stylefirst_1x.png').convert('RGBA')
    house2 = house.resize((house.width*2, house.height*2), Image.NEAREST)
    hx, hy = 430, 30
    im.paste(house2, (hx, hy), house2)
    door_x, door_y = hx + int(house2.width*0.75), hy + int(house2.height*0.68)
    actors = [  # (sprite, x, y-feet, label)
        (elyra_idle['SE'], door_x-70, door_y+96, 'Elyra'),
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
        (town_idle['baker']['SE'], 300, 660, 'baker'),
    ]
    dr = ImageDraw.Draw(im, 'RGBA')
    for spr, x, y, label in sorted(actors, key=lambda a: a[2]):
        dr.polygon([(x, y-14), (x+34, y+3), (x, y+20), (x-34, y+3)], fill=(60, 40, 25, 80))
        big = spr.resize((spr.width*2, spr.height*2), Image.NEAREST)
        im.paste(big, (x-64, y-116+2), big)  # anchor (32,58)*2
    if night:
        grade = Image.new('RGB', (W, H), (38, 48, 92))
        im = Image.blend(im, grade, 0.62)
        glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        for cx, cy, r in [(door_x, door_y+40, 150), (980, 470, 110), (hx+int(house2.width*0.67), hy+int(house2.height*0.64), 90)]:
            for rr in range(r, 0, -12):
                gd.ellipse([cx-rr, cy-rr//2, cx+rr, cy+rr//2], fill=(255, 176, 92, 22))
        im = Image.alpha_composite(im.convert('RGBA'), glow).convert('RGB')
        # re-paste keeper lantern-side actor readable
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, W, 40], fill=(30, 20, 14))
    dr.text((12, 6), f"LANE4 PEOPLE in-situ {'NIGHT' if night else 'DAY'} - old-QC74 house door, 2x integer, 48px family",
            font=font(17), fill=(255, 240, 210))
    dr.text((12, 24), 'CANDIDATE final 0 - Gate 1A 0/18 - verdict NOT RUN - Elyra beside door',
            font=font(11), fill=(220, 200, 170))
    for spr, x, y, label in actors:
        dr.rectangle([x-30, y+16, x+30, y+32], fill=(30, 20, 14))
        tw = dr.textlength(label, font=font(11))
        dr.text((x-tw/2, y+18), label, font=font(11), fill=(255, 240, 210))
    im.save(os.path.join(ROOT, path))

insitu(False, 'proof_insitu_day_1280x720.png')
insitu(True, 'proof_insitu_night_1280x720.png')

# numbered proof 1280x720: SE keyframes all 14 people + combat
items = [('1 Elyra key', elyra_idle['SE'])]
n = 2
for name, _ in CAST: items.append((f'{n} {name}', cast_idle[name]['SE'])); n += 1
for name, _ in TOWNS: items.append((f'{n} {name}', town_idle[name]['SE'])); n += 1
items += [(f'{n+i} {c}', combat[i]) for i, c in enumerate(combat_names)]
proof = contact(items, 7, 'proof_numbered_1280x720.png',
                'LANE4 PEOPLE numbered SE + Elyra combat (2x)', cellw=182, cellh=225)
canvas=Image.new('RGB',(1280,720),(74,84,48)); canvas.paste(proof,(3,0)); canvas.save(os.path.join(ROOT,'proof_numbered_1280x720.png'))

# ---------- walk proof mp4/gif: opposite stride ----------
frames_dir = os.path.join(ROOT, 'walk_frames'); os.makedirs(frames_dir, exist_ok=True)
seq = elyra_walk['SE'] + elyra_walk['SE'] + elyra_walk['E'] + elyra_walk['E']
diffs = []
for i in range(len(seq)):
    a, b = seq[i], seq[(i+1) % len(seq)]
    diffs.append(round(sum(abs(p-q) for pa, pb in zip(a.getdata(), b.getdata())
                           for p, q in zip(pa, pb)) / (64*64*4), 2))
for i, fr in enumerate(seq):
    im = Image.new('RGB', (1280, 720), (96, 112, 62))
    dr = ImageDraw.Draw(im)
    for k in range(-8, 24):  # iso lane lines (annotation)
        dr.line([(k*64, 720), (k*64+720, 0)], fill=(110, 126, 76))
        dr.line([(k*64, 0), (k*64+720, 720)], fill=(110, 126, 76))
    dr.rectangle([0, 0, 1280, 44], fill=(30, 20, 14))
    kind = 'SE walk' if i < 12 else 'E walk'
    dr.text((12, 8), f'Elyra {kind} frame {i%6+1}/6 - opposite stride check (3x, candidate)',
            font=font(18), fill=(255, 240, 210))
    x = 240 + (i % 12) * 62 if i < 12 else 240 + (i-12) * 62
    y = 300 + (i % 12) * 31 if i < 12 else 430
    dr.polygon([(x, y+44), (x+52, y+70), (x, y+96), (x-52, y+70)], fill=(60, 40, 25))
    big = fr.resize((192, 192), Image.NEAREST)
    im.paste(big, (x-96, y-174+58), big)
    # townsfolk work loop inset
    for j, nm in enumerate(['smith', 'baker', 'keeper']):
        wpath = os.path.join(ROOT, f'townsfolk/{nm}/work/{nm}_work_{"A" if i%2==0 else "B"}.png')
        if os.path.exists(wpath):
            w = Image.open(wpath).convert('RGBA')
            wb = w.resize((w.width*2, w.height*2), Image.NEAREST)
            im.paste(wb, (80+j*180, 560), wb)
    dr.text((80, 540), 'routine work A/B loop: smith / baker / keeper', font=font(14), fill=(255,240,210))
    im.save(f'{frames_dir}/f{i:03d}.png')
subprocess.run(['ffmpeg', '-y', '-framerate', '8', '-i', f'{frames_dir}/f%03d.png',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                os.path.join(ROOT, 'walk_elyra_opposite_stride.mp4')],
               check=True, capture_output=True)
gif_frames = [Image.open(f'{frames_dir}/f{i:03d}.png').resize((640, 360)) for i in range(len(seq))]
gif_frames[0].save(os.path.join(ROOT, 'walk_elyra_opposite_stride.gif'),
                   save_all=True, append_images=gif_frames[1:], duration=125, loop=0)

anchors = {'canvas_idle': [64, 64], 'anchor_idle': [32, 58], 'feet_baseline_y': 58,
           'canvas_combat': [96, 64], 'anchor_combat': [48, 58],
           'canvas_work': [80, 64], 'anchor_work': [40, 58],
           'y_sort': 'at feet anchor', 'shadow': 'shadow_diamond_32x16.png separate layer',
           'authored_dirs': DIRS5, 'mirrored_dirs': {'SW': 'SE', 'W': 'E', 'NW': 'NE'},
           'mirror_reshade': 'SW third x0.82, SE third x1.10, outline #4F2913 kept',
           'walk_frame_diffs_SE_E': diffs}
json.dump(anchors, open(os.path.join(ROOT, 'anchors.json'), 'w'), indent=1)
json.dump(manifest, open(os.path.join(ROOT, 'manifest.json'), 'w'), indent=1)
print('sprites:', len(manifest), 'walk diffs:', diffs)
