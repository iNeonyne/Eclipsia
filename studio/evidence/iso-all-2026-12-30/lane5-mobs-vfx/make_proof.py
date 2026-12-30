#!/usr/bin/env python3
"""Proof assembly ONLY: existing terrain tiles + lane sprites at integer 2x.
Night = grade overlay, then telegraphs/VFX redrawn unshaded (never hidden)."""
import os, random
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.abspath(__file__))
YF = os.path.expanduser('~/workspace/your_files')
TER = os.path.expanduser('~/workspace/Eclipsia/arena-blazium/iso_candidate/assets/terrain')
random.seed(5)
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
except: F = ImageFont.load_default()
try: FS = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except: FS = F

def load(p, scale=2):
    im = Image.open(os.path.join(ROOT, p)).convert('RGBA')
    return im.resize((int(im.width*scale), int(im.height*scale)), Image.NEAREST) if scale != 1 else im

def paste_anchor(c, p, x, y, scale=2, anchor=None):
    im = load(p, scale)
    ax, ay = anchor or (im.width//(2*scale), im.height//scale - 5)
    c.alpha_composite(im, (int(x - ax*scale), int(y - ay*scale)))
    return im

def ground(night):
    c = Image.new('RGBA', (1280, 720), (60, 66, 40, 255))
    tiles = [Image.open(f'{TER}/grass_v{i}.png').convert('RGBA') for i in range(1, 5)]
    cob = Image.open(f'{TER}/cobble.png').convert('RGBA'); dirt = Image.open(f'{TER}/dirt.png').convert('RGBA')
    tw, th = tiles[0].width*2, tiles[0].height*2
    for row in range(-1, 26):
        for col in range(-1, 12):
            x = col*tw + (tw//2 if row % 2 else 0); y = row*(th//2)
            t = cob if 3 <= col <= 7 and 4 <= row <= 9 else (dirt if (col+row) % 7 == 0 else random.choice(tiles))
            c.alpha_composite(t.resize((tw, th), Image.NEAREST), (x, y))
    # raised terrace E1 (right): top face + cliff face, 32px step at 2x = 64
    d = ImageDraw.Draw(c, 'RGBA')
    d.polygon([(920, 330), (1070, 255), (1220, 330), (1070, 405)], fill=(104, 96, 66, 255))
    d.polygon([(920, 330), (1070, 405), (1220, 330), (1220, 394), (1070, 469), (920, 394)], fill=(74, 54, 38, 255))
    d.line([(920, 330), (1070, 405), (1220, 330)], fill=(150, 128, 88, 255), width=4)
    for i in range(1, 5):
        d.line([(920+i*60, 330+i*15), (1070+i*30, 405-i*15)], fill=(88, 80, 54, 160), width=2)
    return c

def scene(night):
    c = ground(night)
    # ground telegraphs first (fill), sprites, then edges redrawn via second pass list
    paste_anchor(c, '07-telegraphs/telegraph_wedge_swipe.png', 330, 470, 1, (160, 96))
    paste_anchor(c, '07-telegraphs/telegraph_ellipse_192x96.png', 1070, 330, 1.25, (96, 48))  # on terrace, boss scale
    paste_anchor(c, '07-telegraphs/telegraph_lane_256x128.png', 640, 610, 1, (128, 64))
    # actors / props (Y order rough)
    paste_anchor(c, '04-dawnbrand/dawnbrand_3_beam.png', 150, 300, 1.6, (48, 123))
    paste_anchor(c, '08-smoke-forge-hearth/forge_fire.png', 180, 560, 1, (48, 91))
    paste_anchor(c, '08-smoke-forge-hearth/smoke_2_cloud.png', 185, 485, 0.9, (48, 48))
    paste_anchor(c, '08-smoke-forge-hearth/hearth_fire.png', 520, 250, 1, (48, 91))
    paste_anchor(c, '09-hit-death-crystal-weather/crystal_2_glow.png', 760, 260, 1, (48, 91))
    paste_anchor(c, '02-remnant/new/remnant_p2_roar.png', 1070, 342, 1.12, (128, 229))  # QC78-matched scale
    paste_anchor(c, '03-brute/brute_slam_1_windup.png', 700, 470, 2, (56, 91))
    paste_anchor(c, '01-husk/new/husk_walk_N_2.png', 430, 380, 2, (24, 59))
    paste_anchor(c, '01-husk/new/husk_attack_S_2.png', 330, 470, 2, (38, 59))
    paste_anchor(c, '01-husk/keep/idle/husk_idle_SE.png', 560, 540, 2, (24, 59))
    # Elyra + dash afterimages + slash shards (attack-only)
    el = Image.open(f'{YF}/elyra-iso-family/elyra_iso_SE_key.png').convert('RGBA').resize((66, 128), Image.NEAREST)
    # dash afterimage sprite itself (white-hair/violet Elyra, distinct from grey husks)
    paste_anchor(c, '06-dash-afterimage/05_dash_1_afterimage.png', 372, 368, 1.0, (64, 40))
    c.alpha_composite(el, (470, 470-118))
    paste_anchor(c, '05-blade-shards/03_slash_3_peak_shards.png', 568, 412, 1.45, (48, 48))  # resized 96 canvas
    paste_anchor(c, '09-hit-death-crystal-weather/hit_2_burst.png', 612, 392, 0.65, (48, 48))
    paste_anchor(c, '09-hit-death-crystal-weather/death_1_dissolve.png', 860, 600, 1, (48, 91))
    paste_anchor(c, '04-dawnbrand/dawnbrand_4_ring.png', 150, 305, 1, (64, 31))
    # weather particles (existing atlas, tiled streaks = proof placement)
    rain = Image.open(os.path.join(ROOT, '09-hit-death-crystal-weather/weather/rain_streak.png')).convert('RGBA')
    for _ in range(90):
        c.alpha_composite(rain, (random.randint(0, 1260), random.randint(0, 680)))
    if night:
        overlay = Image.new('RGBA', c.size, (18, 26, 66, 150)); c.alpha_composite(overlay)
        # static light pools + unshaded redraw: telegraphs & key VFX never hidden/dimmed
        pool = Image.new('RGBA', c.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(pool)
        for x, y, r in [(180, 560, 95), (520, 250, 75), (150, 300, 100), (760, 260, 65)]:
            pd.ellipse([x-r, y-r//2, x+r, y+r//2], fill=(255, 190, 90, 34))
        c.alpha_composite(pool)
        paste_anchor(c, '07-telegraphs/telegraph_wedge_swipe.png', 330, 470, 1, (160, 96))
        paste_anchor(c, '02-remnant/new/remnant_p2_roar.png', 1070, 342, 1.12, (128, 229))
        paste_anchor(c, '07-telegraphs/telegraph_ellipse_192x96.png', 1070, 330, 1.25, (96, 48))
        paste_anchor(c, '06-dash-afterimage/05_dash_1_afterimage.png', 372, 368, 1.0, (64, 40))
        paste_anchor(c, '05-blade-shards/03_slash_3_peak_shards.png', 568, 412, 1.45, (48, 48))
        paste_anchor(c, '07-telegraphs/telegraph_lane_256x128.png', 640, 610, 1, (128, 64))
        paste_anchor(c, '04-dawnbrand/dawnbrand_3_beam.png', 150, 300, 1.6, (48, 123))
        paste_anchor(c, '08-smoke-forge-hearth/forge_fire.png', 180, 560, 1, (48, 91))
        paste_anchor(c, '08-smoke-forge-hearth/hearth_fire.png', 520, 250, 1, (48, 91))
    d = ImageDraw.Draw(c)
    title = 'LANE5 MOBS/BOSS+VFX — ' + ('NIGHT (telegraph/VFX unshaded, rain)' if night else 'DAY (rain particles)')
    d.rectangle([0, 0, 1280, 34], fill=(20, 16, 12, 235)); d.text((12, 7), title, font=F, fill=(255, 240, 210))
    d.rectangle([0, 686, 1280, 720], fill=(20, 16, 12, 235))
    d.text((12, 694), 'CANDIDATE final0 Gate0/18 · RED telegraph contains=damage incl. terrace ellipse · shards attack-only A-114 · proof assembly, not in-engine',
           font=FS, fill=(255, 240, 210))
    labels = [(150, 90, 'Dawnbrand'), (330, 540, 'husk atk S + RED wedge'), (430, 300, 'husk N walk'),
              (700, 300, 'brute slam'), (1070, 150, 'Remnant P2 + ellipse'), (640, 650, 'RED lane'),
              (180, 600, 'forge+smoke'), (300, 300, 'dash ghost'), (520, 320, 'slash shards'), (520, 190, 'hearth'), (760, 200, 'crystal glow')]
    for x, y, t in labels:
        d.rectangle([x-4, y-2, x+len(t)*8+4, y+18], fill=(0, 0, 0, 160)); d.text((x, y), t, font=FS, fill=(255, 255, 255))
    return c.convert('RGB')

scene(False).save(os.path.join(ROOT, 'proof_day_1280x720.png'))
scene(True).save(os.path.join(ROOT, 'proof_night_1280x720.png'))

# numbered sheet: new sprites at 2x on dark, numbered
groups = [('1 HUSK new', '01-husk/new'), ('3 BRUTE', '03-brute'), ('2 REMNANT phases', '02-remnant/new'),
          ('4 DAWNBRAND', '04-dawnbrand'), ('8 SMOKE/FORGE/HEARTH', '08-smoke-forge-hearth'),
          ('9 HIT/DEATH/CRYSTAL', '09-hit-death-crystal-weather'), ('7 TELEGRAPHS', '07-telegraphs')]
c = Image.new('RGB', (1280, 720), (34, 38, 46)); d = ImageDraw.Draw(c)
d.text((12, 8), 'LANE5 NUMBERED — new/kept candidate sprites (2x mobs, 1x VFX) · final0 Gate0/18', font=F, fill=(255, 240, 210))
y = 44; n = 0
for title, sub in groups:
    files = sorted(os.listdir(os.path.join(ROOT, sub)), key=lambda f: (0 if 'walk_N' in f else 1, f))
    files = [f for f in files if f.endswith('.png')]
    d.text((12, y), title, font=FS, fill=(255, 210, 120)); x = 210
    for f in files[:14]:
        im = Image.open(os.path.join(ROOT, sub, f)).convert('RGBA')
        s = 76 / max(im.height, 1); im2 = im.resize((max(1, int(im.width*s)), 76), Image.NEAREST)
        if x + im2.width > 1270: break
        c.paste(im2, (x, y), im2); n += 1
        d.text((x, y+76), str(n), font=FS, fill=(255, 255, 255)); x += im2.width + 14
    y += 94
c.save(os.path.join(ROOT, 'proof_numbered_1280x720.png'))
print('proofs done, numbered items shown:', n)
