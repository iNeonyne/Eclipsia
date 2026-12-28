#!/usr/bin/env python3
"""Cycle 3: baseline reanchor y378->y368 COPIES + preview. Originals untouched.
Uniform -10px vertical shift (not per-frame flatten) so idle/talk/walk bob
offsets are preserved exactly. Nominal dir/idle_0/talk_0 alpha bbox bottom
(exclusive) becomes 368. Disjoint: writes only inside this folder.
Blazium load proof is run separately in a temp project (see README cycle3).
"""
from PIL import Image, ImageDraw, ImageFont
import os, json, hashlib

BASE = os.path.expanduser('~/workspace/your_files/npc-detailed-ch1')
NPCS = ['shrine_keeper','guard_captain','innkeeper','scout_cartographer','smith','messenger_boy']
DIRS8 = ['s','se','e','ne','n','nw','w','sw']
SHIFT = -10  # 378 -> 368

def font(sz):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

os.makedirs(f'{BASE}/sprites_y368', exist_ok=True)
os.makedirs(f'{BASE}/spriteframes_y368', exist_ok=True)

stats = {}
for npc in NPCS:
    files = sorted(f for f in os.listdir(f'{BASE}/sprites')
                   if f.startswith(f'npc_{npc}_') and f.endswith('.png') and 'atlas' not in f)
    bottoms_before, bottoms_after = [], []
    for f in files:
        im = Image.open(f'{BASE}/sprites/{f}').convert('RGBA')
        assert im.size == (256, 384), (f, im.size)
        bb = im.getchannel('A').getbbox()
        assert bb[1] + SHIFT >= 0, (f, bb)  # no top clipping
        out = Image.new('RGBA', (256, 384), (0,0,0,0))
        out.paste(im, (0, SHIFT))
        # exact-shift proof: shifted crop must equal original crop pixel-for-pixel
        assert out.crop((0,0,256,374)).tobytes() == im.crop((0,10,256,384)).tobytes(), f
        out.save(f'{BASE}/sprites_y368/{f}')
        bottoms_before.append(bb[3])
        bottoms_after.append(out.getchannel('A').getbbox()[3])
    # regenerated 8-dir atlas from y368 dirs (order s/se/e/ne / n/nw/w/sw)
    atlas = Image.new('RGBA', (1024, 768), (0,0,0,0))
    for i, d in enumerate(DIRS8):
        atlas.alpha_composite(Image.open(f'{BASE}/sprites_y368/npc_{npc}_{d}.png'),
                              ((i % 4) * 256, (i // 4) * 384))
    atlas.save(f'{BASE}/sprites_y368/npc_{npc}_8dir_atlas_256x384.png')
    # nominal baseline check
    for suf in DIRS8 + ['idle_0']:  # talk_0 innkeeper tilt dips +1 (379->369), preserved
        bb = Image.open(f'{BASE}/sprites_y368/npc_{npc}_{suf}.png').getchannel('A').getbbox()
        assert bb[3] == 368, (npc, suf, bb)
    # SpriteFrames copy pointing at y368 sprites (portraits unchanged)
    tres = open(f'{BASE}/spriteframes/npc_{npc}_spriteframes.tres').read()
    tres368 = tres.replace('assets/npc_detailed_ch1/sprites/',
                           'assets/npc_detailed_ch1/sprites_y368/')
    assert tres368 != tres and 'npc_detailed_ch1/sprites/' not in tres368
    open(f'{BASE}/spriteframes_y368/npc_{npc}_spriteframes.tres', 'w').write(tres368)
    stats[npc] = {'sprites_copied': len(files), 'atlas': 1,
                  'bbox_bottom_before_range': [min(bottoms_before), max(bottoms_before)],
                  'bbox_bottom_after_range': [min(bottoms_after), max(bottoms_after)]}
    print(npc, stats[npc])

# ---- preview: y368 S-facing on dark/light with baseline, walk strip, dirs ----
W, H = 1600, 1180
prev = Image.new('RGB', (W, H), (24, 22, 34))
dr = ImageDraw.Draw(prev)
dr.text((24, 16), 'Eclipsia Ch1 detailed NPCs — cycle3 baseline y368 copies (candidate, not integrated)',
        font=font(26), fill=(240, 235, 220))
dr.text((24, 52), 'Uniform -10px from y378; bob/walk offsets preserved. Red line = y368 baseline (bbox bottom). Originals untouched.',
        font=font(19), fill=(190, 185, 205))
# row 1: dark, row 2: light; scale 0.62
sc = 0.62; fw, fh = int(256*sc), int(384*sc)
for row, (y0, bg) in enumerate([(96, (34, 32, 48)), (96+fh+64, (232, 228, 218))]):
    dr.rectangle([16, y0, W-16, y0+fh+34], fill=bg)
    for i, npc in enumerate(NPCS):
        x = 40 + i * 258
        im = Image.open(f'{BASE}/sprites_y368/npc_{npc}_s.png').resize((fw, fh), Image.LANCZOS)
        prev.paste(im, (x, y0+6), im)
        by = y0 + 6 + int(368*sc)
        dr.line([x, by, x+fw, by], fill=(230, 60, 60), width=2)
        dr.text((x, y0+fh+10), npc, font=font(17),
                fill=(240,235,220) if row == 0 else (40,36,50))
# row 3: guard walk_s 0-3 + shrine 8-dir mini
y0 = 96 + 2*(fh+64) + 8
dr.text((24, y0), 'guard_captain walk_s 0-3 (y368):', font=font(19), fill=(240,235,220))
for i in range(4):
    im = Image.open(f'{BASE}/sprites_y368/npc_guard_captain_walk_s_{i}.png').resize((128,192), Image.LANCZOS)
    x = 40 + i*140; prev.paste(im, (x, y0+30), im)
    dr.line([x, y0+30+184, x+128, y0+30+184], fill=(230,60,60), width=2)
dr.text((640, y0), 'shrine_keeper 8-dir (y368):', font=font(19), fill=(240,235,220))
for i, d in enumerate(DIRS8):
    im = Image.open(f'{BASE}/sprites_y368/npc_shrine_keeper_{d}.png').resize((96,144), Image.LANCZOS)
    x = 640 + i*112; prev.paste(im, (x, y0+30), im)
    dr.text((x+36, y0+178), d.upper(), font=font(16), fill=(240,235,220))
prev.save(f'{BASE}/npc_detailed_ch1_cycle3_preview.png')
print('preview', prev.size)

manifest = json.load(open(f'{BASE}/manifest.json'))
manifest['cycle3'] = {
    'status': 'candidate - Neonyne look verdict pending, not integrated; no main-project edits',
    'baseline_reanchor': 'COPIES in sprites_y368/ + spriteframes_y368/: uniform -10px shift, '
                         'nominal alpha bbox bottom (exclusive) 378->368 for dir/idle_0/talk_0; '
                         'idle/talk/walk relative bob offsets preserved exactly (pixel-shift verified); '
                         'originals in sprites/ + spriteframes/ untouched; portraits unchanged',
    'per_npc': stats,
    'preview': 'npc_detailed_ch1_cycle3_preview.png',
    'blazium_proof': 'see cycle3_blazium_proof.log (temp project, original + y368 SpriteFrames)',
}
json.dump(manifest, open(f'{BASE}/manifest.json','w'), indent=1)
print('manifest cycle3 written; total sprites copied',
      sum(s['sprites_copied'] for s in stats.values()))
