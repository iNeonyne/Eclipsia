#!/usr/bin/env python3
"""Cycle 2: defringe + walk-bob frames + SpriteFrames .tres + manifest/preview.
Disjoint: writes only inside this folder. No project/main edits, no import.
Playbooks: 41 asset pipeline, 47 ambient NPC, 25 animation feel, 31/67 (cycle1).
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, os, json, hashlib
from scipy import ndimage

BASE = os.path.expanduser('~/workspace/your_files/npc-detailed-ch1')
NPCS = ['shrine_keeper','guard_captain','innkeeper','scout_cartographer','smith','messenger_boy']
DIRS8 = ['s','se','e','ne','n','nw','w','sw']
WALK_DIRS = ['s','se','e','ne','n']  # w/sw/nw = flip_h of e/se/ne (existing mirror convention)
RES_ROOT = 'res://assets/npc_detailed_ch1'  # assumed integrator destination; NOT imported

def stats(a):
    al = a[:,:,3]; mn = a[:,:,:3].min(2)
    semi = (al > 18) & (al < 250)
    return {'semi_px': int(semi.sum()), 'light_semi_px': int((semi & (mn > 200)).sum())}

def defringe(im):
    """White-background decontamination: unmultiply white from semi-transparent
    pixels, trim faint halo alpha<=18, bleed edge colour 3px into transparency
    (alpha stays 0) so linear/mip filtering does not pull black/white fringe."""
    a = np.array(im.convert('RGBA')).astype(np.float32)
    before = stats(a.astype(np.uint8))
    alpha = a[:,:,3] / 255.0
    semi = (alpha > 0) & (alpha < 0.98)
    if semi.any():
        fg = (a[:,:,:3] - (1 - alpha)[...,None] * 255.0) / np.maximum(alpha, 0.04)[...,None]
        a[:,:,:3] = np.where(semi[...,None], np.clip(fg, 0, 255), a[:,:,:3])
    a[:,:,3] = np.clip((a[:,:,3] - 18) * 255.0 / 237.0, 0, 255)
    out = a.astype(np.uint8)
    # colour bleed into transparent band
    transp = out[:,:,3] == 0
    if transp.any() and (~transp).any():
        dist, idx = ndimage.distance_transform_edt(transp, return_indices=True)
        band = transp & (dist <= 3)
        nearest = out[idx[0], idx[1]]
        out[band, :3] = nearest[band, :3]
    return Image.fromarray(out, 'RGBA'), before, stats(out)

def walk_frame(im, dx, dy, tilt, squash):
    # squash/stretch anchored at feet (y=378), tilt around feet, sway/bob
    h = int(round(384 * squash))
    r = im.resize((256, h), Image.LANCZOS)
    c = Image.new('RGBA', (256, 384), (0,0,0,0))
    c.alpha_composite(r, (0, 378 - int(round(378 * squash))))
    if tilt:
        c = c.rotate(tilt, resample=Image.BICUBIC, center=(128, 378))
    out = Image.new('RGBA', (256, 384), (0,0,0,0))
    out.alpha_composite(c, (dx, dy))
    return out

# capture a before-crop for the preview (guard shield/spear edge on dark)
guard_before = Image.open(os.path.join(BASE,'sprites/npc_guard_captain_s.png')).convert('RGBA')

manifest = json.load(open(os.path.join(BASE,'manifest.json')))
if 'cycle2' in manifest: raise SystemExit('cycle2 already applied - defringe is not idempotent, refusing rerun')
cycle2 = {'status':'candidate - Neonyne look verdict pending, not integrated/imported',
  'defringe':'white unmultiply semi-transparent px + alpha trim <=18 + 3px colour bleed into transparency',
  'walk':'4-frame transform bob/sway/tilt/squash per S/SE/E/NE/N; NOT leg-redrawn; W/SW/NW = flip_h of E/SE/NE walk anims',
  'spriteframes_res_root_assumed': RES_ROOT,
  'spriteframes_note':'ext_resource paths assume folder copied to RES_ROOT in project; integrator remaps if placed elsewhere. Import NOT RUN.',
  'animations':{}, 'defringe_stats':{}}
# walk cycle: contact-L, passing-up, contact-R, passing-up
WALK = [(-3,0,1.1,0.992),(0,-4,0.0,1.008),(3,0,-1.1,0.992),(0,-4,0.0,1.008)]

for name in NPCS:
    amp = manifest['npcs'][name]['target_height_px'] / 340.0
    dirs = {}
    tot_b = {'semi_px':0,'light_semi_px':0}; tot_a = dict(tot_b)
    for d in DIRS8:
        p = os.path.join(BASE, f'sprites/npc_{name}_{d}.png')
        im, b, af = defringe(Image.open(p)); im.save(p, optimize=True); dirs[d] = im
        for k in tot_b: tot_b[k] += b[k]; tot_a[k] += af[k]
    for suffix in ['portrait_384','portrait_talk_384']:
        p = os.path.join(BASE, f'portraits/npc_{name}_{suffix}.png')
        im, b, af = defringe(Image.open(p)); im.save(p, optimize=True)
        for k in tot_b: tot_b[k] += b[k]; tot_a[k] += af[k]
    cycle2['defringe_stats'][name] = {'before':tot_b,'after':tot_a}
    # regenerate idle/talk + atlas from defringed art (same transforms as cycle 1)
    for kind, dy, ang in [('idle_0',0,0),('idle_1',-3,0),('talk_0',0,0.7),('talk_1',-2,-0.7)]:
        im = dirs['s'].rotate(ang, resample=Image.BICUBIC, center=(128,378)) if ang else dirs['s']
        c = Image.new('RGBA',(256,384),(0,0,0,0)); c.alpha_composite(im,(0,dy))
        c.save(os.path.join(BASE,f'sprites/npc_{name}_{kind}.png'), optimize=True)
    atlas = Image.new('RGBA',(1024,768),(0,0,0,0))
    for j,d in enumerate(['s','se','e','ne','n','nw','w','sw']):
        atlas.alpha_composite(dirs[d], ((j%4)*256,(j//4)*384))
    atlas.save(os.path.join(BASE,f'sprites/npc_{name}_8dir_atlas_256x384.png'), optimize=True)
    # walk-bob frames
    walk_files = []
    for d in WALK_DIRS:
        for i,(dx,dy,tilt,sq) in enumerate(WALK):
            f = walk_frame(dirs[d], int(round(dx*amp)), int(round(dy*amp)), tilt*amp, 1+(sq-1)*amp)
            rel = f'sprites/npc_{name}_walk_{d}_{i}.png'
            f.save(os.path.join(BASE,rel), optimize=True); walk_files.append(rel)
    # ---- SpriteFrames .tres ----
    anims = []  # (name, [relpaths], speed, loop)
    anims.append(('idle', [f'sprites/npc_{name}_idle_{i}.png' for i in range(2)], 2.0, True))
    anims.append(('talk', [f'sprites/npc_{name}_talk_{i}.png' for i in range(2)], 4.0, True))
    for d in DIRS8:
        anims.append((f'dir_{d}', [f'sprites/npc_{name}_{d}.png'], 1.0, True))
        anims.append((f'idle_{d}', [f'sprites/npc_{name}_{d}.png'] if d!='s'
                      else [f'sprites/npc_{name}_idle_{i}.png' for i in range(2)], 2.0, True))
    for d in WALK_DIRS:
        anims.append((f'walk_{d}', [f'sprites/npc_{name}_walk_{d}_{i}.png' for i in range(4)], 8.0, True))
    anims.append(('portrait', [f'portraits/npc_{name}_portrait_384.png'], 1.0, True))
    anims.append(('portrait_talk', [f'portraits/npc_{name}_portrait_384.png',
                                    f'portraits/npc_{name}_portrait_talk_384.png'], 3.0, True))
    rels = []
    for _, fs, _, _ in anims:
        for f in fs:
            if f not in rels: rels.append(f)
    ids = {r: f"{i+1}_{hashlib.md5(r.encode()).hexdigest()[:5]}" for i,r in enumerate(rels)}
    lines = [f'[gd_resource type="SpriteFrames" load_steps={len(rels)+1} format=3]', '']
    for r in rels:
        lines.append(f'[ext_resource type="Texture2D" path="{RES_ROOT}/{r}" id="{ids[r]}"]')
    lines += ['', '[resource]', 'animations = [{']
    blocks = []
    for aname, fs, speed, loop in anims:
        frames = ', '.join('{"duration": 1.0, "texture": ExtResource("%s")}' % ids[f] for f in fs)
        blocks.append('"frames": [%s],\n"loop": %s,\n"name": &"%s",\n"speed": %s'
                      % (frames, 'true' if loop else 'false', aname, speed))
    lines.append('}, {'.join(blocks))
    lines.append('}]')
    tres_rel = f'spriteframes/npc_{name}_spriteframes.tres'
    os.makedirs(os.path.join(BASE,'spriteframes'), exist_ok=True)
    open(os.path.join(BASE,tres_rel),'w').write('\n'.join(lines)+'\n')
    cycle2['animations'][name] = {a:{'frames':len(fs),'speed_fps':sp,'loop':lp} for a,fs,sp,lp in anims}
    files = manifest['npcs'][name]['files']
    for f in walk_files + [tres_rel]:
        if f not in files: files.append(f)
    manifest['npcs'][name]['spriteframes'] = tres_rel
    manifest['npcs'][name]['walk_dirs'] = WALK_DIRS
    manifest['npcs'][name]['walk_flip_h'] = {'walk_w':'walk_e','walk_sw':'walk_se','walk_nw':'walk_ne'}

manifest['cycle2'] = cycle2
json.dump(manifest, open(os.path.join(BASE,'manifest.json'),'w'), indent=1)

# ---- preview ----
W,H = 1792,1500
sheet = Image.new('RGB',(W,H),(238,238,242)); dr = ImageDraw.Draw(sheet)
dr.rectangle([0,0,W,560],fill=(18,16,28))
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',27)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
labels = ['Shrine Keeper','Guard Captain','Innkeeper','Scout','Smith','Messenger']
dr.text((W//2,26),'Eclipsia Ch1 NPCs cycle 2 - defringed, walk-bob + SpriteFrames (candidate)',fill=(255,255,255),font=font,anchor='mm')
for j,(n,lab) in enumerate(zip(NPCS,labels)):
    im = Image.open(os.path.join(BASE,f'sprites/npc_{n}_s.png'))
    x = 128 + j*256
    sheet.paste(im,(x,60),im)
    dr.text((x+128,478),lab,fill=(255,255,255),font=small,anchor='mm')
dr.text((W//2,530),'S facing on dark after defringe (white halo removed)',fill=(200,200,215),font=small,anchor='mm')
# walk strips
dr.text((40,585),'Walk-bob 4f: Guard E',fill=(20,20,30),font=small)
dr.text((940,585),'Walk-bob 4f: Messenger S',fill=(20,20,30),font=small)
for i in range(4):
    for base_x, rel in [(40,f'sprites/npc_guard_captain_walk_e_{i}.png'),
                        (940,f'sprites/npc_messenger_boy_walk_s_{i}.png')]:
        im = Image.open(os.path.join(BASE,rel)).resize((192,288),Image.LANCZOS)
        x = base_x + i*205
        sheet.paste(im,(x,620),im)
        dr.text((x+96,925),str(i),fill=(20,20,30),font=small,anchor='mm')
# fringe zoom before/after (guard shield edge crop, 3x nearest, on dark)
crop_box = (150,150,250,250)
for j,(src,lab) in enumerate([(guard_before,'BEFORE fringe'),
    (Image.open(os.path.join(BASE,'sprites/npc_guard_captain_s.png')),'AFTER defringe')]):
    x = 120 + j*360
    dr.rectangle([x,985,x+300,1285],fill=(18,16,28))
    z = src.crop(crop_box).resize((300,300),Image.NEAREST)
    sheet.paste(z,(x,985),z)
    dr.text((x+150,1315),lab,fill=(20,20,30),font=small,anchor='mm')
notes = ['Per NPC: spriteframes/npc_<name>_spriteframes.tres',
 'Anims: idle, talk, dir_s..dir_sw, idle_<dir>,',
 'walk_s/se/e/ne/n (8fps), portrait, portrait_talk',
 'Walk = bob/sway/tilt/squash, legs not redrawn.',
 'W/SW/NW walk = flip_h of E/SE/NE.',
 'SE/NE shear, W/NW/SW mirrors.',
 'Not imported in Blazium, no device test - NOT RUN.']
for i,t in enumerate(notes):
    dr.text((880,1010+i*42),t,fill=(20,20,30),font=small)
sheet.save(os.path.join(BASE,'npc_detailed_ch1_cycle2_preview.png'), optimize=True)
print(json.dumps(cycle2['defringe_stats'],indent=1))
print('walk files', 6*5*4, 'tres', 6)
