#!/usr/bin/env python3
"""Chibi Elyra 16-direction whole-sprite sheets: idle/walk/run/dash.

Whole sprite only, no layers (user direction 2026-12-29).
Base authored directions S/SE/E/NE/N come from the layers-v2 composite sheet
(108x162 cells, 1px outline). The 4 in-between east directions
(SSE/ESE/ENE/NNE) are derived whole-sprite turns (horizontal squash + shear
of the nearest authored sprite) -- candidate interpolation, not hand-drawn.
West half (SSW/SW/WSW/W/WNW/NW/NNW) is exact mirror of the east half.
Cells are 108x166 (4px top pad added so halo never clips during bob);
pivot (54,161), feet baseline y=161.
Animation stride is baked into each whole-sprite frame (leg/arm region
rotation + bob/lean/squash), same method as the S whole-sprite set.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser('~/workspace/Eclipsia/art')
SRC = os.path.join(ROOT, 'elyra-chibi-layers-v2-2026-12-29/elyra_chibi_composite_8dir_108x162.png')
OUT = os.path.join(ROOT, 'elyra-chibi-16dir-whole-sprite-2026-12-29')
os.makedirs(OUT, exist_ok=True)
W, H, PAD = 108, 166, 4
PIVOT = (54, 157 + PAD)
DARK = (24, 14, 44, 255)

def binarize(im):
    a = im.getchannel('A').point(lambda v: 255 if v >= 128 else 0)
    im.putalpha(a)
    return im

def pad_cell(im):
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    c.alpha_composite(im, (0, PAD))
    return c

src = Image.open(SRC).convert('RGBA')
AUTHORED = {}
for i, name in enumerate(['S', 'SE', 'E', 'NE', 'N']):
    AUTHORED[name] = pad_cell(src.crop((i * 108, 0, (i + 1) * 108, 162)))

def turn(im, xscale, shear):
    """Derived in-between direction: squash horizontally around pivot x and
    shear so the top of the sprite shifts toward the turn direction."""
    # affine: x' = pivot + (x-pivot)*xscale + shear*(pivot_y - y)
    # PIL AFFINE maps output -> input, so invert manually via transform data.
    # input x = pivot + (out_x - pivot - shear*(pivot_y-out_y)) / xscale
    a = 1.0 / xscale
    b = shear / xscale
    c = PIVOT[0] - PIVOT[0] / xscale - shear * PIVOT[1] / xscale
    out = im.transform((W, H), Image.AFFINE, (a, b, c, 0, 1, 0),
                       resample=Image.BILINEAR)
    return binarize(out)

BASES = {}
PROVENANCE = {}
for name, im in AUTHORED.items():
    BASES[name] = im
    PROVENANCE[name] = 'authored'
BASES['SSE'] = turn(AUTHORED['S'], 0.94, 0.016)
BASES['ESE'] = turn(AUTHORED['SE'], 0.90, 0.020)
BASES['ENE'] = turn(AUTHORED['NE'], 0.92, 0.018)
BASES['NNE'] = turn(AUTHORED['N'], 0.96, 0.014)
for name, frm in [('SSE', 'S'), ('ESE', 'SE'), ('ENE', 'NE'), ('NNE', 'N')]:
    PROVENANCE[name] = f'derived-turn-from-{frm}'
MIRROR = {'SSW': 'SSE', 'SW': 'SE', 'WSW': 'ESE', 'W': 'E',
          'WNW': 'ENE', 'NW': 'NE', 'NNW': 'NNE'}
for name, frm in MIRROR.items():
    BASES[name] = BASES[frm].transpose(Image.FLIP_LEFT_RIGHT)
    PROVENANCE[name] = f'mirror-of-{frm}'

DIRS = ['S', 'SSE', 'SE', 'ESE', 'E', 'ENE', 'NE', 'NNE',
        'N', 'NNW', 'NW', 'WNW', 'W', 'WSW', 'SW', 'SSW']
# angle from south, east positive (screen: dx=sin, dy=cos with y down)
ANGLES = {d: (i * 22.5 if i <= 8 else i * 22.5 - 360) for i, d in enumerate(DIRS)}

def rotate_region(base, box, pivot, angle):
    if abs(angle) < 0.01:
        return base
    region = base.crop(box)
    fill = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(fill)
    d.rectangle(box, fill=DARK)
    mask = base.getchannel('A')
    fill.putalpha(Image.composite(fill.getchannel('A'),
                                  Image.new('L', base.size, 0), mask))
    out = base.copy()
    out.alpha_composite(fill)
    out.paste(fill.crop(box), box)
    pad = 44
    big = Image.new('RGBA', (region.width + 2 * pad, region.height + 2 * pad),
                    (0, 0, 0, 0))
    big.alpha_composite(region, (pad, pad))
    cx, cy = pivot[0] - box[0] + pad, pivot[1] - box[1] + pad
    rot = big.rotate(angle, resample=Image.BILINEAR, center=(cx, cy))
    out.alpha_composite(rot, (box[0] - pad, box[1] - pad))
    return out

def shift(im, dx, dy):
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.alpha_composite(im, (dx, dy))
    return out

def make_frame(base, dx, leg=0.0, arm=0.0, bob=0, lean=0.0, squash=0):
    im = base.copy()
    hip_y, sh_y = 114 + PAD, 74 + PAD
    im = rotate_region(im, (41, hip_y, 54, 159 + PAD), (47, hip_y), leg)
    im = rotate_region(im, (54, hip_y, 67, 159 + PAD), (61, hip_y), -leg)
    im = rotate_region(im, (29, sh_y, 43, 112 + PAD), (39, sh_y), -arm)
    im = rotate_region(im, (65, sh_y, 80, 112 + PAD), (69, sh_y), arm)
    if lean:
        im = im.rotate(lean, resample=Image.BILINEAR, center=PIVOT)
    if squash:
        im = im.resize((W, H - squash), Image.BILINEAR)
        canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        canvas.alpha_composite(im, (0, squash))
        im = canvas
    if bob:
        im = shift(im, 0, bob)
    im = binarize(im)
    bb = im.getbbox()
    if bb and bb[3] - 1 > PIVOT[1]:  # feet never below pivot
        im = shift(im, 0, PIVOT[1] - (bb[3] - 1))
    return im

def anim_frames(name, base, dx):
    if name == 'idle':
        return [make_frame(base, dx, bob=(-1 if i in (2, 3) else 0),
                           arm=1.5 * math.sin(2 * math.pi * i / 6))
                for i in range(6)]
    if name == 'walk':
        return [make_frame(base, dx,
                           leg=16 * math.sin(2 * math.pi * i / 8),
                           arm=10 * math.sin(2 * math.pi * i / 8),
                           bob=-round(2 * abs(math.cos(2 * math.pi * i / 8))),
                           lean=-1.5 * dx)
                for i in range(8)]
    if name == 'run':
        return [make_frame(base, dx,
                           leg=28 * math.sin(2 * math.pi * i / 8),
                           arm=18 * math.sin(2 * math.pi * i / 8),
                           bob=-round(3 * abs(math.cos(2 * math.pi * i / 8))),
                           lean=-3.0 * dx)
                for i in range(8)]
    if name == 'dash':
        return [make_frame(base, dx, leg=14, arm=18, squash=5, lean=-2 * dx),
                make_frame(base, dx, leg=34, arm=24, bob=-2, lean=-5 * dx),
                make_frame(base, dx, leg=18, arm=18, bob=-3, lean=-4 * dx),
                make_frame(base, dx, leg=4, arm=6, squash=3, lean=-1 * dx)]
    raise ValueError(name)

ANIMS = {'idle': 190, 'walk': 130, 'run': 80, 'dash': 70}
ALL = {}  # ALL[anim][dir] = [frames]
for anim in ANIMS:
    ALL[anim] = {}
    for d in DIRS:
        if d in MIRROR:
            # west rows are exact mirrors of the east rows, frame for frame
            ALL[anim][d] = [f.transpose(Image.FLIP_LEFT_RIGHT)
                            for f in ALL[anim][MIRROR[d]]]
        else:
            dx = math.sin(math.radians(ANGLES[d]))
            ALL[anim][d] = anim_frames(anim, BASES[d], dx)

def sheet(rows, path):
    cols = max(len(r) for r in rows)
    s = Image.new('RGBA', (W * cols, H * len(rows)), (0, 0, 0, 0))
    for r, row in enumerate(rows):
        for c, f in enumerate(row):
            s.alpha_composite(f, (c * W, r * H))
    s.save(path)
    return s

manifest = {
    'character': 'elyra-chibi', 'whole_sprite_only': True, 'layers': False,
    'cell': [W, H], 'pivot': list(PIVOT), 'baseline_y': PIVOT[1],
    'direction_order': DIRS,
    'directions': {}, 'anims': {},
    'source': 'elyra-chibi-layers-v2-2026-12-29 composite 8dir (authored S/SE/E/NE/N)',
    'status': 'candidate only, Gate 1A 0/18, strictly-final art 0, user look verdict owed',
}
for i, d in enumerate(DIRS):
    bb = BASES[d].getbbox()
    manifest['directions'][d] = {
        'row': i, 'angle_from_south_deg': ANGLES[d],
        'provenance': PROVENANCE[d],
        'standing_bbox': list(bb), 'standing_height_px': bb[3] - bb[1],
    }
sheet([[BASES[d]] for d in DIRS],
      os.path.join(OUT, 'elyra_chibi_standing_16dir_108x166.png'))
for anim, ms in ANIMS.items():
    rows = [ALL[anim][d] for d in DIRS]
    n = len(rows[0])
    sheet(rows, os.path.join(
        OUT, f'elyra_chibi_{anim}_16dir_{n}frames_108x166.png'))
    feet = [f.getbbox()[3] - 1 for row in rows for f in row]
    semi = sum(1 for row in rows for f in row
               for a in f.getchannel('A').getdata() if 0 < a < 255)
    uniq = len({f.tobytes() for row in rows for f in row})
    manifest['anims'][anim] = {
        'frames_per_direction': n, 'ms_per_frame': ms, 'rows': 16,
        'feet_max_y': max(feet), 'semi_alpha_px': semi,
        'unique_frames': uniq, 'total_frames': 16 * n,
    }

# ---- proofs ----
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
    font_s = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
except Exception:
    font = font_s = ImageFont.load_default()
GREEN = (96, 150, 84)

def cell_bg(f):
    c = Image.new('RGBA', (W, H), GREEN + (255,))
    d = ImageDraw.Draw(c)
    d.ellipse([PIVOT[0] - 24, PIVOT[1] - 4, PIVOT[0] + 24, PIVOT[1] + 4],
              fill=(60, 100, 55, 255))
    c.alpha_composite(f)
    return c.convert('RGB')

# numbered 16-dir standing proof, 2 rows x 8, 2x nearest
proof = Image.new('RGB', (8 * W * 2, 2 * (H * 2 + 34)), (32, 28, 48))
d = ImageDraw.Draw(proof)
tag = {'authored': 'A', 'derived': 'D', 'mirror': 'M'}
for i, name in enumerate(DIRS):
    x, y = (i % 8) * W * 2, (i // 8) * (H * 2 + 34)
    t = tag[PROVENANCE[name].split('-')[0]]
    d.text((x + 8, y + 5), f'{i+1} {name} [{t}]', fill=(255, 255, 255), font=font)
    proof.paste(cell_bg(BASES[name]).resize((W * 2, H * 2), Image.NEAREST),
                (x, y + 34))
proof.save(os.path.join(OUT, 'numbered_proof_16dir_standing.png'))

# numbered anim proof: rows = anims, cols = 16 dirs, sample frame each
sample = {'idle': 0, 'walk': 1, 'run': 1, 'dash': 1}
proof2 = Image.new('RGB', (16 * W, 4 * (H + 30)), (32, 28, 48))
d = ImageDraw.Draw(proof2)
for r, anim in enumerate(ANIMS):
    y = r * (H + 30)
    d.text((8, y + 4), f'{r+1} {anim.upper()}', fill=(255, 255, 255), font=font)
    for c, name in enumerate(DIRS):
        proof2.paste(cell_bg(ALL[anim][name][sample[anim]]), (c * W, y + 30))
        d.text((c * W + 4, y + 33), f'{c+1}{name}', fill=(255, 255, 120),
               font=font_s)
proof2.save(os.path.join(OUT, 'numbered_proof_16dir_anim.png'))

def gif(frames, path, ms):
    imgs = [cell_bg(f) for f in frames]
    imgs[0].save(path, save_all=True, append_images=imgs[1:],
                 duration=ms, loop=0)

# turning previews: cycle through all 16 directions per anim
for anim, ms in ANIMS.items():
    frames = [ALL[anim][name][i % len(ALL[anim][name])]
              for i, name in enumerate(DIRS)]
    gif(frames, os.path.join(OUT, f'turn16_{anim}_preview.gif'), 160)
# S and E cycle previews
for name in ('S', 'E', 'N', 'W'):
    for anim, ms in ANIMS.items():
        gif(ALL[anim][name], os.path.join(OUT, f'{name}_{anim}_preview.gif'), ms)

# arena circle-run proof: run around an ellipse, direction quantizes to 16
def arena_bg():
    im = Image.new('RGB', (1280, 720), (104, 162, 88))
    dr = ImageDraw.Draw(im)
    for y in range(0, 280):
        dr.line([(0, y), (1280, y)], fill=(150 - y // 6, 190 - y // 8, 150))
    dr.ellipse([-200, 170, 700, 410], fill=(96, 150, 84))
    dr.ellipse([600, 150, 1500, 420], fill=(88, 142, 80))
    dr.rectangle([0, 290, 1280, 720], fill=(104, 162, 88))
    dr.ellipse([190, 330, 1090, 690], fill=(196, 172, 120))
    dr.ellipse([230, 355, 1050, 665], fill=(208, 186, 134))
    for (x, y, r) in [(90, 300, 70), (1180, 290, 80), (210, 270, 50),
                      (1060, 260, 55)]:
        dr.rectangle([x - 8, y, x + 8, y + 90], fill=(100, 70, 42))
        dr.ellipse([x - r, y - r - 40, x + r, y + 30], fill=(58, 118, 62))
    import random
    random.seed(7)
    for _ in range(220):
        x, y = random.randint(0, 1279), random.randint(430, 715)
        c = random.choice([(240, 220, 120), (240, 180, 210),
                           (250, 250, 240), (200, 170, 240)])
        dr.ellipse([x, y, x + 5, y + 5], fill=c)
    return im

BG = arena_bg()
arena_frames = []
steps = 64
for i in range(steps):
    t = 2 * math.pi * i / steps
    cx, gy = 640 + 330 * math.sin(t), 520 + 105 * math.cos(t)
    # movement direction: derivative (cos t, -sin t) in screen space;
    # angle from south, east positive: atan2(dx, dy)
    ang = math.degrees(math.atan2(math.cos(t), -0.62 * math.sin(t)))
    idx = int(round(ang / 22.5)) % 16
    name = DIRS[idx]
    spr = ALL['run'][name][i % 8]
    im = BG.copy()
    dr = ImageDraw.Draw(im, 'RGBA')
    dr.ellipse([cx - 34, gy - 7, cx + 34, gy + 7], fill=(40, 70, 40, 110))
    im.paste(spr, (int(cx - W // 2), int(gy - PIVOT[1])), spr)
    dr.rectangle([16, 16, 300, 58], fill=(20, 16, 36))
    dr.text((28, 26), f'{idx+1} {name} RUN 16dir', fill=(255, 255, 255),
            font=font)
    arena_frames.append(im)
arena_frames[0].save(os.path.join(OUT, 'arena_run_circle_16dir.gif'),
                     save_all=True, append_images=arena_frames[1:],
                     duration=80, loop=0)
arena_frames[8].save(os.path.join(OUT, 'arena_16dir_still.png'))

with open(os.path.join(OUT, 'manifest.json'), 'w') as fh:
    json.dump(manifest, fh, indent=2)
print(json.dumps(manifest['anims'], indent=2))
print({d: manifest['directions'][d]['provenance'] for d in DIRS})
