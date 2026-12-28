#!/usr/bin/env python3
"""Eclipsia Ch1 VFX v2 (maker-e-v2): concept-first HD flipbooks.
Peak frames extracted/cleaned from generated concepts in concepts/ (black bg ->
silhouette-filled alpha, dark outlines preserved); animation = wedge reveal /
staggered bands / radial burst / looping mote rise / exact-cone boss sweep.
HD standard: PPU 128, Elyra 192px = 1.5u. No Unity."""
import json, math, os, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
CON = os.path.join(ROOT, "concepts")
PLAYER = os.path.join(CON, "media-generation-hd-detailed-pixel-art-vfx-conc-0-e8930d9e-6c71-4f93-ac0e-764b13cb99e5.webp")
BOSS = os.path.join(CON, "media-generation-hd-detailed-pixel-art-vfx-conc-0-15ce456a-4c7e-42dc-a1eb-822605bd7858.webp")
PPU = 128

def extract(img, box, thresh=38, glow_gain=3.0, mask_fn=None, fill_max=2500, glow_fn=None, fill_color=None, alpha_floor=24, lift=None):
    """Crop box, build alpha: opaque inside filled silhouette (keeps dark
    outlines), soft glow outside. Returns tight-cropped RGBA."""
    c = np.asarray(img.crop(box).convert("RGB")).astype(np.int32)
    lum = c.max(axis=2)
    core = mask_fn(c) if mask_fn else lum > thresh
    core = ndimage.binary_closing(core, iterations=3)
    holes = ndimage.binary_fill_holes(core) & ~core
    lab_h, nh = ndimage.label(holes)
    if nh:
        hs = ndimage.sum(holes, lab_h, range(1, nh+1))
        small = np.isin(lab_h, [i+1 for i, a in enumerate(hs) if a <= fill_max])
        if fill_color is not None:
            c[small] = fill_color
        core = core | small
    # drop tiny specks far from main mass: keep components > 0.05% or near core
    lab, n = ndimage.label(core)
    if n > 1:
        sizes = ndimage.sum(core, lab, range(1, n + 1))
        keep = np.zeros_like(core)
        for i, s in enumerate(sizes, 1):
            if s > 400:
                keep |= lab == i
        core = keep
    alpha = np.clip((lum - alpha_floor) * glow_gain, 0, 255)
    if glow_fn is not None:
        alpha = np.where(glow_fn(c), alpha, 0)
    alpha[core] = 255
    # unmultiply glow colours a little so they don't go muddy on light bg
    rgb = c.copy()
    a = np.maximum(alpha, 1)[..., None] / 255.0
    soft = (~core) & (alpha > 0)
    rgb[soft] = np.clip(c[soft] / np.maximum(a[soft], 0.25), 0, 255)
    if lift is not None:
        rgb[core] = np.clip(rgb[core] * lift[0] + np.array(lift[1]), 0, 255)
    out = np.dstack([rgb, alpha]).astype(np.uint8)
    im = Image.fromarray(out, "RGBA")
    bbox = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
    return im.crop(bbox)

def place(cell, sprite, pivot, anchor, scale=1.0, alpha=1.0, dx=0, dy=0):
    """Paste sprite so its `anchor` point (fraction) lands on pivot+offset."""
    w = max(1, round(sprite.width * scale)); h = max(1, round(sprite.height * scale))
    s = sprite.resize((w, h), Image.LANCZOS)
    if alpha < 1.0:
        a = s.getchannel("A").point(lambda v: int(v * alpha))
        s.putalpha(a)
    x = round(pivot[0] + dx - anchor[0] * w); y = round(pivot[1] + dy - anchor[1] * h)
    cell.alpha_composite(s, (x, y))
    return (x, y, w, h)

def wedge_mask(size, pivot, a0, a1, iso=0.62, feather=0.35):
    """Alpha multiplier revealing angles a0..a1 (deg, screen, iso-squashed)."""
    yy, xx = np.mgrid[0:size[1], 0:size[0]]
    ang = np.degrees(np.arctan2((yy - pivot[1]) / iso, xx - pivot[0]))
    # reveal progress: 1 inside [a0,a1], feather beyond a1
    m = np.ones_like(ang)
    m[ang < a0] = 0
    over = (ang - a1) / (feather * 60)
    m = np.where(ang > a1, np.clip(1 - over, 0, 1), m)
    return m

def apply_mask(im, m):
    arr = np.asarray(im).astype(np.float32)
    arr[..., 3] *= m
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

def quantize_alpha(im, steps=(0, 90, 150, 205, 255)):
    a = np.asarray(im.getchannel("A")).astype(np.int32)
    a = np.where(a < 45, 0, a)
    idx = np.argmin(np.abs(a[..., None] - np.array(steps)), axis=2)
    out = im.copy(); out.putalpha(Image.fromarray(np.array(steps)[idx].astype(np.uint8)))
    return out

def save_effect(eid, frames, meta):
    fdir = os.path.join(ROOT, "frames", eid); os.makedirs(fdir, exist_ok=True)
    for i, f in enumerate(frames):
        f.save(os.path.join(fdir, f"{eid}_{i:02d}.png"))
    cols = 5; rows = math.ceil(len(frames) / cols)
    cw, ch = frames[0].size
    sheet = Image.new("RGBA", (cols * cw, rows * ch), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        sheet.alpha_composite(f, ((i % cols) * cw, (i // cols) * ch))
    sheet.save(os.path.join(ROOT, f"{eid}_sheet.png"))
    frames[0].save(os.path.join(ROOT, f"{eid}_preview.gif"), save_all=True,
                   append_images=frames[1:], duration=int(1000 / meta["fps"]),
                   loop=0 if meta["loop"] else 1, disposal=2)
    meta.update(id=eid, cell_px=[cw, ch], frames=len(frames), cols=cols, rows=rows,
                ppu=PPU, duration_s=round(len(frames) / meta["fps"], 3))
    with open(os.path.join(ROOT, f"{eid}.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    return meta

player = Image.open(PLAYER); boss_img = Image.open(BOSS)
W, H = player.size  # 1600x1600, 2x2
dawn_src = extract(player, (0, 0, W // 2 + 30, H // 2 + 10))
dual_src = extract(player, (W // 2 - 30, 0, W, H // 2 + 10))
hit_src = extract(player, (0, H // 2 - 10, W // 2 + 30, H))
heal_src = extract(player, (W // 2 - 30, H // 2 - 10, W, H), thresh=62, glow_gain=3.0, fill_max=700, alpha_floor=55, lift=(1.18, (34, 26, 10)))
for name, s in [("dawn", dawn_src), ("dual", dual_src), ("hit", hit_src), ("heal", heal_src)]:
    s.save(os.path.join(CON, f"extracted_{name}.png"))
    print(name, s.size)

_ha = np.asarray(hit_src).astype(np.float32)
_yy, _xx = np.mgrid[0:hit_src.height, 0:hit_src.width]
_r = np.sqrt(((_xx-hit_src.width/2)/(hit_src.width/2))**2 + ((_yy-hit_src.height/2)/(hit_src.height/2))**2)
_ha[...,3] *= np.clip(1.25-_r, 0, 1)
hit_src = Image.fromarray(np.clip(_ha,0,255).astype(np.uint8), "RGBA")
effects = []

# ---------- Dawnbrand: white shard arc, iso-tilted sweep reveal ----------
# cell 512x384 (4.0x3.0u), pivot Elyra centre-left, reach ~2.0u east
CELL, PIV = (512, 384), (140, 200)
scale = 330 / dawn_src.height
frames = []
for i in range(10):
    f = Image.new("RGBA", CELL, (0, 0, 0, 0))
    if i < 2:      # anticipation: shards gather, small + dim
        place(f, dawn_src, PIV, (0.28, 0.55), scale * (0.45 + 0.18 * i), 0.55 + 0.25 * i)
    elif i < 6:    # sweep reveal top -> bottom across iso plane
        t = (i - 1) / 4
        place(f, dawn_src, PIV, (0.28, 0.55), scale * (0.92 + 0.08 * t))
        f = apply_mask(f, wedge_mask(CELL, PIV, -115, -115 + 215 * t))
    elif i == 6:   # peak hold full
        place(f, dawn_src, PIV, (0.28, 0.55), scale)
    else:          # dissipate: drift east, grow slightly, stepped fade
        k = i - 6
        place(f, dawn_src, PIV, (0.28, 0.55), scale * (1 + 0.03 * k),
              [0.75, 0.5, 0.28][k - 1], dx=14 * k, dy=4 * k)
        f = quantize_alpha(f)
    frames.append(f)
effects.append(save_effect("vfx_dawnbrand_arc", frames, dict(
    owner="Elyra", role="skill", element="Radiance", fps=16, loop=False,
    pivot_uv=[round(PIV[0]/CELL[0],4), round(1-PIV[1]/CELL[1],4)],
    pivot_px_from_top_left=list(PIV), radius_units=2.0, peak_frame=6,
    facing="East (+X); rotate to facing",
    notes="White crystal shard arc (concept-extracted), gold-white edge only, dark plum shard outlines read on light floors. Iso-tilted wedge sweep reveal f2-5, peak f6, stepped dissipate. Reach 2.0u vs Elyra 1.5u tall.",
    reduced_flash_variant="cap alpha step 205, drop f6 hold")))

# ---------- Dualblade: two staggered shard ribbons ----------
CELL, PIV = (448, 384), (172, 192)
# split X into two diagonal bands
arr = np.asarray(dual_src).astype(np.float32)
yy, xx = np.mgrid[0:dual_src.height, 0:dual_src.width]
cx, cy = dual_src.width / 2, dual_src.height / 2
d1 = np.abs((yy - cy) - (xx - cx) * (dual_src.height / dual_src.width))  # \ band
d2 = np.abs((yy - cy) + (xx - cx) * (dual_src.height / dual_src.width))  # / band
band_a = arr.copy(); band_a[d1 > d2, 3] = 0   # \ slash
band_b = arr.copy(); band_b[d2 >= d1, 3] = 0  # / slash
band_a = Image.fromarray(band_a.astype(np.uint8), "RGBA")
band_b = Image.fromarray(band_b.astype(np.uint8), "RGBA")
scale = 348 / dual_src.width
frames = []
for i in range(8):
    f = Image.new("RGBA", CELL, (0, 0, 0, 0))
    # slash A: f0-3 grow/reveal, fade after; slash B staggered f2-6
    if i <= 5:
        t = min(1, (i + 1) / 3)
        place(f, band_a, PIV, (0.5, 0.5), scale * (0.7 + 0.3 * t), 1 if i < 4 else [0.45, 0.22][i-4])
    if i >= 2:
        t = min(1, (i - 1) / 3)
        a = 1 if i < 6 else [0.6, 0.3][i - 6]
        place(f, band_b, PIV, (0.5, 0.5), scale * (0.7 + 0.3 * t), a, dx=10)
    if i >= 6:
        f = quantize_alpha(f)
    frames.append(f)
effects.append(save_effect("vfx_dualblade_basic", frames, dict(
    owner="Elyra", role="basic", element="Radiance(weak)", fps=16, loop=False,
    pivot_uv=[round(PIV[0]/CELL[0],4), round(1-PIV[1]/CELL[1],4)],
    pivot_px_from_top_left=list(PIV), radius_units=1.45, peak_frame=4,
    facing="East (+X); rotate to facing",
    notes="Two distinct white shard ribbons, staggered (A f0-4, B f2-7), dark outlines survive light floors, no dither dissolve. Smaller/whiter than Dawnbrand.",
    reduced_flash_variant="cap alpha step 205")))

# ---------- Hit spark: radial shard burst, no cross ----------
CELL, PIV = (320, 320), (160, 160)
scale = 282 / hit_src.width
frames = []
for i, (s, a) in enumerate([(0.35, 1), (0.75, 1), (1.0, 1), (1.08, 0.8), (1.16, 0.5), (1.24, 0.26)]):
    f = Image.new("RGBA", CELL, (0, 0, 0, 0))
    place(f, hit_src, PIV, (0.5, 0.52), scale * s, a, dx=6 * i)  # bias +X impact normal
    if i >= 3:
        f = quantize_alpha(f)
    frames.append(f)
effects.append(save_effect("vfx_hit_spark", frames, dict(
    owner="Elyra", role="contact", element="Radiance", fps=18, loop=False,
    pivot_uv=[0.5, 0.5], pivot_px_from_top_left=list(PIV),
    radius_units=1.17, peak_frame=2,
    facing="contact point; rotate +X bias to strike direction",
    notes="Radial white/gold crystal splinter burst from clear contact centre, irregular shard lengths, NO cross silhouette, no ring. Peak diameter 2.34u at f2 (large, readable small).",
    reduced_flash_variant="start at f1 scale, cap alpha 205")))

# ---------- Sanctuary heal: motes rise (loop) + gold iso ring ----------
CELL, PIV = (384, 512), (192, 430)  # pivot = foot centre
# split heal_src: ring = bottom band, motes = above
split = int(heal_src.height * 0.60)
motes = heal_src.crop((0, 0, heal_src.width, split))
ring = heal_src.crop((0, split, heal_src.width, heal_src.height))
scale = 384 / heal_src.width
ring_h = round(ring.height * scale); mote_h = round(motes.height * scale)
motes_s = motes.resize((round(motes.width * scale), mote_h), Image.LANCZOS)
_ma = np.asarray(motes_s).astype(np.float32)
_edge = np.ones(mote_h, np.float32); _e=int(mote_h*0.16)
_edge[:_e]=np.linspace(0,1,_e); _edge[-_e:]=np.linspace(1,0,_e)
_ma[...,3] *= _edge[:,None]
motes_s = Image.fromarray(np.clip(_ma,0,255).astype(np.uint8), "RGBA")
ring_s = Image.new("RGBA", (360, 134), (0,0,0,0))
_rd = ImageDraw.Draw(ring_s)
for _inset, _col, _w in [(2,(43,26,38,255),15),(6,(196,138,44,255),10),(11,(255,214,120,255),4),(22,(150,102,36,220),4)]:
    _rd.ellipse([_inset, _inset*0.37, 360-_inset, 134-_inset*0.37], outline=_col, width=_w)
import random as _r; _rng=_r.Random(7)
for _ in range(90):  # gold sparkle studs on ring band
    _a=_rng.uniform(0,6.283); _x=180+172*math.cos(_a); _y=67+60*math.sin(_a)
    _rd.ellipse([_x-3,_y-3,_x+3,_y+3], fill=(255,232,160,255))
frames = []
for i in range(12):
    f = Image.new("RGBA", CELL, (0, 0, 0, 0))
    phase = i / 12
    # soft warm glow column (stepped alpha, not a block): narrow ellipse stack
    glow = Image.new("RGBA", CELL, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for k, (rw, al) in enumerate([(120, 14), (82, 20), (46, 28)]):
        gd.ellipse([PIV[0]-rw, 90+k*40, PIV[0]+rw, PIV[1]+26], fill=(255, 214, 130, al))
    f.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18)))
    # motes rising with wrap (loop-safe)
    off = int(phase * mote_h)
    mx = PIV[0] - motes_s.width // 2
    top = PIV[1] - mote_h + 118
    for dy in (-off, mote_h - off):
        # fade motes near top/bottom of travel via vertical alpha ramp copy
        m = motes_s.copy()
        f.alpha_composite(m, (mx, top + dy))
    # clip motes below ring line & above cell top softly: erase below pivot+34
    arrf = np.asarray(f).astype(np.float32)
    fade = np.ones(CELL[1], np.float32)
    fade[:70] = np.linspace(0, 1, 70)
    fade[PIV[1]+10:PIV[1]+44] = np.linspace(1, 0, 34)
    fade[PIV[1]+44:] = 0
    # but keep ring area: apply fade only before ring paste
    arrf[..., 3] *= fade[:, None]
    f = Image.fromarray(np.clip(arrf, 0, 255).astype(np.uint8), "RGBA")
    # procedural crystal motes (guaranteed read dark+light), rising + wrap
    md = ImageDraw.Draw(f, "RGBA")
    rng = __import__("random").Random(42)
    for k in range(30):
        bx = PIV[0] + rng.uniform(-125, 125)
        speed = rng.uniform(0.7, 1.3); sz = rng.uniform(5, 15)
        yy = PIV[1] + 6 - ((phase * speed + rng.random()) % 1.0) * 300
        sway = 10 * math.sin(phase * 6.283 + k)
        x = bx + sway * (PIV[1] - yy) / 300
        fade_a = int(255 * min(1, (PIV[1] + 6 - yy) / 40, (yy - (PIV[1] - 294)) / 60 + 0.4))
        if fade_a <= 10: continue
        md.polygon([(x, yy-sz), (x+sz*0.42, yy), (x, yy+sz), (x-sz*0.42, yy)],
                   fill=(252, 250, 244, fade_a), outline=(52, 34, 48, fade_a), width=2)
        md.ellipse([x-1.5, yy-1.5, x+1.5, yy+1.5], fill=(255, 205, 105, fade_a))
    # ring with gentle pulse (scale 1.0<->1.04, loop-safe sine)
    rs = 1 + 0.035 * math.sin(phase * 2 * math.pi)
    r = ring_s.resize((round(ring_s.width*rs), round(ring_s.height*rs)), Image.LANCZOS)
    f.alpha_composite(r, (PIV[0]-r.width//2, PIV[1]-r.height//2+8))
    frames.append(f)
effects.append(save_effect("vfx_sanctuary_heal", frames, dict(
    owner="world", role="status", element="sanctuary", fps=12, loop=True,
    pivot_uv=[round(PIV[0]/CELL[0],4), round(1-PIV[1]/CELL[1],4)],
    pivot_px_from_top_left=list(PIV), radius_units=1.41, peak_frame=6,
    facing="ground-centred, pivot = foot centre",
    notes="Rising white crystal motes/shards (dark-edged, read on light) in loose spiral column over gold iso ground ring; soft stepped glow, NO block pillar. Mote travel wraps = loop-safe; ring pulse sine loop-safe. Ring radius 1.41u.",
    reduced_flash_variant="halve glow alpha")))

# ---------- Boss sweep: EXACT red ground cone + purple corruption ----------
def corruption_mask(c):
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    return (b > 22) & (b >= r * 0.9) & (g < b)
corr_src = extract(boss_img, (0, 0, boss_img.width, boss_img.height),
                   mask_fn=corruption_mask, glow_gain=2.0, fill_max=14000, lift=(1.45, (20, 4, 34)),
                   glow_fn=lambda c: corruption_mask(c), fill_color=(34, 12, 54))
corr_src = corr_src.transpose(Image.FLIP_LEFT_RIGHT)  # apex/cone opens East
corr_src.save(os.path.join(CON, "extracted_corruption.png"))
print("corruption", corr_src.size)

CELL, PIV = (640, 448), (110, 224)
RADIUS_PX, HALF_DEG, ISO = 410, 55, 0.5   # 3.20u ground radius, 110deg cone
def cone_points(scale_r=1.0):
    pts = [PIV]
    for deg in range(-HALF_DEG, HALF_DEG + 1, 2):
        a = math.radians(deg)
        pts.append((PIV[0] + RADIUS_PX * scale_r * math.cos(a),
                    PIV[1] + RADIUS_PX * scale_r * ISO * math.sin(a)))
    return pts
def draw_cone(f, fill_alpha=110, edge=(255, 46, 32, 255), inner_t=None, hatch=True):
    d = ImageDraw.Draw(f, "RGBA")
    d.polygon(cone_points(), fill=(214, 24, 18, fill_alpha))
    if hatch:  # ticks inside, clipped by drawing only within cone radius/angle
        for deg in range(-50, 51, 10):
            for rr in (0.35, 0.55, 0.75, 0.92):
                a = math.radians(deg)
                x = PIV[0] + RADIUS_PX * rr * math.cos(a)
                y = PIV[1] + RADIUS_PX * rr * ISO * math.sin(a)
                d.line([x-7, y+3, x+7, y-3], fill=(255, 90, 60, 150), width=3)
    if inner_t is not None:  # shrinking inner cone = time left
        d.line(cone_points(inner_t) + [PIV], fill=(255, 170, 60, 230), width=4)
    d.line(cone_points() + [PIV], fill=edge, width=6)  # EXACT danger edge
    return f

corr_scale = 440 / corr_src.width
frames = []
for i in range(12):
    f = Image.new("RGBA", CELL, (0, 0, 0, 0))
    if i < 4:        # telegraph phase: cone only, inner cone grows to edge = lock
        draw_cone(f, fill_alpha=95 + 12 * i, inner_t=0.3 + 0.7 * (i / 3))
    elif i < 9:      # active: cone exact + corruption sweeps across it
        draw_cone(f, fill_alpha=130)
        t = (i - 3) / 5
        layer = Image.new("RGBA", CELL, (0, 0, 0, 0))
        place(layer, corr_src, PIV, (0.04, 0.62), corr_scale * (0.85 + 0.15 * t),
              1.0, dy=-18)
        layer = apply_mask(layer, wedge_mask(CELL, PIV, -80, -80 + 160 * min(1, t * 1.25), iso=ISO))
        f.alpha_composite(layer)
        d = ImageDraw.Draw(f, "RGBA")  # redraw exact edge ABOVE corruption
        d.line(cone_points() + [PIV], fill=(255, 46, 32, 255), width=6)
    else:            # dissipate: corruption fades/scatters, cone fades after damage ends
        k = i - 8
        draw_cone(f, fill_alpha=[90, 55, 25][k-1], edge=(255, 46, 32, [255, 200, 120][k-1]))
        layer = Image.new("RGBA", CELL, (0, 0, 0, 0))
        place(layer, corr_src, PIV, (0.04, 0.62), corr_scale * (1 + 0.04 * k),
              [0.75, 0.45, 0.22][k-1], dx=16 * k, dy=-18 - 8 * k)
        f.alpha_composite(quantize_alpha(layer))
    frames.append(f)
effects.append(save_effect("vfx_boss_sweep", frames, dict(
    owner="boss", role="skill", element="corruption", fps=14, loop=False,
    pivot_uv=[round(PIV[0]/CELL[0],4), round(1-PIV[1]/CELL[1],4)],
    pivot_px_from_top_left=list(PIV), radius_units=round(RADIUS_PX/PPU, 2),
    peak_frame=7, facing="East (+X), cone apex at boss pivot; rotate to facing",
    cone=dict(half_angle_deg=HALF_DEG, full_angle_deg=2*HALF_DEG,
              radius_px=RADIUS_PX, radius_units=round(RADIUS_PX/PPU,2), iso_squash=ISO,
              exact_edge="red polygon edge = exact danger area, identical geometry every frame, redrawn above corruption in active frames"),
    phases=dict(telegraph_frames=[0,1,2,3], active_frames=[4,5,6,7,8],
                dissipate_frames=[9,10,11],
                note="Stretch telegraph frames to windup (never <0.45s); damage only on active frames while cone edge is full-strength."),
    notes="Red ground cone telegraph (exact edge, hatch ticks, growing inner cone = time, lock at f3) + separate violet-black organic corruption sweep above it (concept-extracted, no crystal shapes). Purple never replaces the red danger read.",
    reduced_flash_variant="cap cone fill alpha 90, no edge pulse")))

# ---------- Telegraph circle: PASS, keep verbatim, re-declare at PPU128 ----------
old = os.path.join(ROOT, "..", "maker-e")
for fn in ["vfx_enemy_telegraph_circle_sheet.png", "vfx_enemy_telegraph_circle_preview.gif"]:
    shutil.copy(os.path.join(old, fn), os.path.join(ROOT, fn))
os.makedirs(os.path.join(ROOT, "frames", "vfx_enemy_telegraph_circle"), exist_ok=True)
for fn in os.listdir(os.path.join(old, "frames", "vfx_enemy_telegraph_circle")):
    shutil.copy(os.path.join(old, "frames", "vfx_enemy_telegraph_circle", fn),
                os.path.join(ROOT, "frames", "vfx_enemy_telegraph_circle", fn))
tele = dict(id="vfx_enemy_telegraph_circle", owner="enemy", role="telegraph",
    element="none", cell_px=[288, 176], frames=8, cols=6, rows=2, fps=10,
    duration_s=0.8, loop=False, pivot_uv=[0.5, 0.5], pivot_px_from_top_left=[144, 88],
    ppu=PPU, radius_units=1.02, peak_frame=7, facing="ground-centred",
    notes="QC PASS in maker-e, kept pixel-identical. Re-declared at HD PPU128: drawn iso ellipse semi-axis 130px = 1.02u ground radius (was 2.67u at PPU48). Scale uniformly in engine if a larger AoE is authored; drawn edge = exact hit radius at whatever scale. Shrinking inner ring = time, f7 lock. Stretch to windup, never <0.45s.",
    reduced_flash_variant="hold peak alpha step, drop lock flash")
with open(os.path.join(ROOT, "vfx_enemy_telegraph_circle.json"), "w") as fh:
    json.dump(tele, fh, indent=2)
effects.append(tele)

manifest = dict(set="Eclipsia Ch1 VFX v2 — maker-e-v2 (QC FAIL re-author)",
    label="FINAL CANDIDATE (awaiting QC verdict)", ppu=PPU,
    scale_standard="HD PPU128; Elyra 192px = 1.5u; radii in ground units",
    filtering="bilinear (HD painterly family), no compression",
    method="concept-first: generated concepts in concepts/, peak frames extracted/cleaned (silhouette-filled alpha), animated by wedge reveal/bands/burst/mote-wrap; boss cone redrawn exact",
    effects=effects)
with open(os.path.join(ROOT, "manifest.json"), "w") as fh:
    json.dump(manifest, fh, indent=2)
print("done", [e["id"] for e in effects])
