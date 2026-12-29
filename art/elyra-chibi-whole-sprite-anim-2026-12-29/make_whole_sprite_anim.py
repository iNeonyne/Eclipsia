#!/usr/bin/env python3
"""Whole-sprite chibi Elyra anim: idle/walk/run/dash + arena proof.
No layer files are produced; every frame is one whole sprite cell.
Limb stride is baked into each frame by rotating leg/arm regions of the
whole sprite around hip/shoulder pivots and filling behind with cape-dark.
Source: layers-v2 composite S cell (108x162, pivot 54,157, 1px outline).
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser('~/workspace/Eclipsia/art')
SRC = os.path.join(ROOT, 'elyra-chibi-layers-v2-2026-12-29/elyra_chibi_composite_8dir_108x162.png')
OUT = os.path.join(ROOT, 'elyra-chibi-whole-sprite-anim-2026-12-29')
os.makedirs(OUT, exist_ok=True)
W, H, PIVOT = 108, 162, (54, 157)
BASE = Image.open(SRC).crop((0, 0, W, H)).convert('RGBA')
DARK = (24, 14, 44, 255)

def binarize(im):
    a = im.getchannel('A').point(lambda v: 255 if v >= 128 else 0)
    im.putalpha(a)
    return im

def rotate_region(base, box, pivot, angle):
    """Cut region, fill behind dark, paste rotated copy. Whole-sprite edit."""
    if abs(angle) < 0.01:
        return base
    region = base.crop(box)
    fill = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(fill)
    d.rectangle(box, fill=DARK)
    # keep fill only where base was opaque (don't paint outside silhouette much)
    mask = base.getchannel('A')
    fill.putalpha(Image.composite(fill.getchannel('A'), Image.new('L', base.size, 0), mask))
    out = base.copy(); out.alpha_composite(fill)
    # erase original region pixels that are limb-coloured: repaint box from fill
    out.paste(fill.crop(box), box)
    pad = 44
    big = Image.new('RGBA', (region.width + 2 * pad, region.height + 2 * pad), (0, 0, 0, 0))
    big.alpha_composite(region, (pad, pad))
    cx, cy = pivot[0] - box[0] + pad, pivot[1] - box[1] + pad
    rot = big.rotate(angle, resample=Image.BILINEAR, center=(cx, cy))
    out.alpha_composite(rot, (box[0] - pad, box[1] - pad))
    return out

def shift(im, dx, dy):
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.alpha_composite(im, (dx, dy))
    return out

# limb regions (S view): legs from thigh, arms shoulder->glove
LEG_L, LEG_R = (41, 114, 54, 159), (54, 114, 67, 159)
ARM_L, ARM_R = (29, 72, 43, 112), (65, 72, 80, 112)
HIP_L, HIP_R = (47, 114), (61, 114)
SH_L, SH_R = (39, 74), (69, 74)

def frame(leg=0.0, arm=0.0, bob=0, lean=0.0, squash=0):
    im = BASE.copy()
    im = rotate_region(im, LEG_L, HIP_L, leg)
    im = rotate_region(im, LEG_R, HIP_R, -leg)
    im = rotate_region(im, ARM_L, SH_L, -arm)
    im = rotate_region(im, ARM_R, SH_R, arm)
    if lean:
        im = im.rotate(lean, resample=Image.BILINEAR, center=PIVOT)
    if squash:
        im = im.resize((W, H - squash), Image.BILINEAR)
        canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        canvas.alpha_composite(im, (0, squash))
        im = canvas
    if bob:
        im = shift(im, 0, bob)
    return binarize(im)

def cycle(n, leg_amp, arm_amp, bob_amp, lean=0.0):
    frames = []
    for i in range(n):
        t = 2 * math.pi * i / n
        frames.append(frame(leg=leg_amp * math.sin(t), arm=arm_amp * math.sin(t),
                            bob=-round(bob_amp * abs(math.cos(t))), lean=lean))
    return frames

idle = [frame(bob=(-1 if i in (2, 3) else 0), arm=1.5 * math.sin(2 * math.pi * i / 6)) for i in range(6)]
walk = cycle(8, leg_amp=16, arm_amp=10, bob_amp=2)
run = cycle(8, leg_amp=28, arm_amp=18, bob_amp=3, lean=2.0)
dash = [frame(leg=14, arm=18, bob=0, squash=5),
        frame(leg=34, arm=24, bob=-2, lean=4),
        frame(leg=18, arm=18, bob=-3, lean=3),
        frame(leg=4, arm=6, bob=0, squash=3)]
ANIMS = {'idle': (idle, 190), 'walk': (walk, 130), 'run': (run, 80), 'dash': (dash, 70)}

def sheet(frames, path):
    s = Image.new('RGBA', (W * len(frames), H), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        s.alpha_composite(f, (i * W, 0))
    s.save(path)
    return s

def gif(frames, path, ms, bg=(96, 150, 84)):
    imgs = []
    for f in frames:
        c = Image.new('RGBA', (W, H), bg + (255,))
        # shadow ellipse at pivot
        d = ImageDraw.Draw(c)
        d.ellipse([PIVOT[0] - 22, PIVOT[1] - 4, PIVOT[0] + 22, PIVOT[1] + 4], fill=(60, 100, 55, 255))
        c.alpha_composite(f)
        imgs.append(c.convert('RGB'))
    imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=ms, loop=0)

manifest = {'cell': [W, H], 'pivot': list(PIVOT), 'whole_sprite_only': True, 'anims': {}}
for name, (frames, ms) in ANIMS.items():
    sheet(frames, os.path.join(OUT, f'elyra_chibi_{name}_S_{len(frames)}frames_108x162.png'))
    gif(frames, os.path.join(OUT, f'S_{name}_preview.gif'), ms)
    feet = [f.getbbox()[3] - 1 for f in frames]
    semi = sum(1 for f in frames for a in f.getchannel('A').getdata() if 0 < a < 255)
    manifest['anims'][name] = {'frames': len(frames), 'ms': ms, 'feet_max_y': max(feet), 'semi_alpha_px': semi}

# ---- arena proof (still + animated) ----
def arena_bg():
    im = Image.new('RGB', (1280, 720), (110, 168, 92))
    d = ImageDraw.Draw(im)
    for y in range(0, 300):  # sky/hills band
        d.line([(0, y), (1280, y)], fill=(150 - y // 6, 190 - y // 8, 150))
    d.ellipse([-200, 180, 700, 420], fill=(96, 150, 84))
    d.ellipse([600, 160, 1500, 430], fill=(88, 142, 80))
    d.rectangle([0, 300, 1280, 720], fill=(104, 162, 88))
    d.ellipse([240, 400, 1040, 660], fill=(196, 172, 120))  # dirt arena
    d.ellipse([280, 425, 1000, 640], fill=(208, 186, 134))
    # fence posts
    for x in range(120, 1180, 90):
        d.rectangle([x, 360, x + 10, 405], fill=(110, 78, 48))
    d.rectangle([110, 372, 1170, 380], fill=(128, 92, 56))
    # trees
    for (x, y, r) in [(90, 300, 70), (1180, 290, 80), (210, 270, 50), (1060, 260, 55)]:
        d.rectangle([x - 8, y, x + 8, y + 90], fill=(100, 70, 42))
        d.ellipse([x - r, y - r - 40, x + r, y + 30], fill=(58, 118, 62))
        d.ellipse([x - r // 2, y - r - 60, x + r // 2, y - 10], fill=(72, 136, 72))
    # flowers scatter (deterministic)
    import random
    random.seed(7)
    for _ in range(220):
        x, y = random.randint(0, 1279), random.randint(430, 715)
        c = random.choice([(240, 220, 120), (240, 180, 210), (250, 250, 240), (200, 170, 240)])
        d.ellipse([x, y, x + 5, y + 5], fill=c)
    # training dummy right
    x, y = 1155, 520
    d.rectangle([x - 6, y - 110, x + 6, y], fill=(110, 78, 48))
    d.rectangle([x - 55, y - 95, x + 55, y - 82], fill=(110, 78, 48))
    d.ellipse([x - 34, y - 150, x + 34, y - 60], fill=(214, 188, 128))
    d.ellipse([x - 20, y - 175, x + 20, y - 135], fill=(224, 200, 142))
    d.ellipse([x - 60, y - 6, x + 60, y + 8], fill=(150, 128, 88))
    return im

BG = arena_bg()
def place(bg, sprite, cx, ground_y, ghost=0):
    im = bg.copy()
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 34, ground_y - 7, cx + 34, ground_y + 7], fill=(40, 70, 40, 110))
    if ghost:
        g = sprite.copy()
        alpha = g.getchannel('A').point(lambda v: 90 if v else 0)
        tint = Image.new('RGBA', g.size, (170, 130, 255, 0)); tint.putalpha(alpha)
        im.paste(tint, (cx - ghost - W // 2, ground_y - PIVOT[1]), tint)
        im.paste(tint, (cx - ghost * 2 - W // 2, ground_y - PIVOT[1]), tint)
    im.paste(sprite, (cx - W // 2, ground_y - PIVOT[1]), sprite)
    return im

# animated arena: run in, dash past dummy
arena_frames = []
for i in range(16):
    cx = 220 + i * 38
    arena_frames.append(place(BG, run[i % 8], cx, 560))
for i in range(6):
    cx = 830 + i * 55
    arena_frames.append(place(BG, dash[min(i, 3)], cx, 560, ghost=34))
for i in range(6):
    arena_frames.append(place(BG, idle[i], 1090, 560))
arena_frames[0].save(os.path.join(OUT, 'arena_proof.gif'), save_all=True,
                     append_images=arena_frames[1:], duration=90, loop=0)

# numbered still proof: 1 idle 2 walk 3 run 4 dash in arena
still = BG.copy()
spots = [(300, idle[0], '1 IDLE'), (540, walk[1], '2 WALK'), (760, run[1], '3 RUN'), (980, dash[1], '4 DASH')]
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception:
    font = ImageFont.load_default()
for cx, spr, label in spots:
    still = place(still, spr, cx, 560, ghost=34 if 'DASH' in label else 0)
    d = ImageDraw.Draw(still)
    d.rectangle([cx - 62, 585, cx + 62, 625], fill=(20, 16, 36))
    d.text((cx, 605), label, fill=(255, 255, 255), font=font, anchor='mm')
still.save(os.path.join(OUT, 'arena_numbered_proof.png'))

# numbered frame strips proof
rows = []
for name, (frames, ms) in ANIMS.items():
    rows.append((name, frames))
PW = W * 8
proof = Image.new('RGB', (PW, H * 4 + 4 * 28), (32, 28, 48))
d = ImageDraw.Draw(proof)
for r, (name, frames) in enumerate(rows):
    y0 = r * (H + 28)
    d.text((8, y0 + 4), f'{r+1} {name.upper()} {len(frames)}f', fill=(255, 255, 255), font=font)
    for i, f in enumerate(frames):
        cell = Image.new('RGBA', (W, H), (96, 150, 84, 255))
        cell.alpha_composite(f)
        proof.paste(cell.convert('RGB'), (i * W, y0 + 28))
        d.text((i * W + 6, y0 + 32), str(i + 1), fill=(255, 255, 120), font=font)
proof.save(os.path.join(OUT, 'numbered_proof_whole_sprite_anim.png'))

with open(os.path.join(OUT, 'manifest.json'), 'w') as fh:
    json.dump(manifest, fh, indent=2)
print(json.dumps(manifest, indent=2))
