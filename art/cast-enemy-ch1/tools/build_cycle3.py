#!/usr/bin/env python3
"""Cycle3: boss phase looks (66%/33%) + 8-direction idle for all Ch1 cast/enemies.

Disjoint scope: ~/workspace/your_files/cast-enemy-ch1 + Eclipsia-Godot cast_ch1.
Existing atlases/frames untouched; new separate atlases:
  <name>_idle8dir_atlas.png/.tres   (anims idle_s/se/e/ne/n/nw/w/sw, 4f @6fps)
  corrupted_remnant_boss_phases_atlas.png/.tres (all anims _p2/_p3, timings kept)
Derived candidate art from cycle2 bases (mesh-warp family): directional reads via
squash/lean/back-grading, phase reads via corruption glow/cracks/shards/aura.
Not hand-drawn back views; hand-frame pass still wanted before final.
"""
import json, math, os, random, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/cast_ch1")
W, H, GY = 256, 384, 368
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
man = json.load(open(f"{OUT}/manifest.json"))
CHARS = list(man["characters"].keys())
BOSS = "corrupted_remnant_boss"

# ---------- helpers ----------
def arr(im): return np.asarray(im).astype(np.float32)
def img(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")

def grade(im, sat=1.0, bright=1.0, tint=(1, 1, 1)):
    a = arr(im); rgb = a[..., :3]
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2])[..., None]
    rgb = (lum + (rgb - lum) * sat) * bright * np.array(tint, np.float32)
    a[..., :3] = rgb; return img(a)

def squash_lean(im, sx, lean=0.0):
    nw = max(8, round(W * sx))
    small = im.resize((nw, H), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(small, ((W - nw) // 2, 0))
    if lean:
        canvas = canvas.transform((W, H), Image.AFFINE,
                                  (1, lean / GY, -lean, 0, 1, 0), Image.BICUBIC)
    return canvas

def body_mask(a): return a[..., 3] > 180

def backify(im, strength):
    """Flatten toward a luminance-textured dark back: face/front detail fades,
    silhouette + shading stay. strength 0..1."""
    a = arr(im); m = body_mask(a)
    if not m.any(): return im
    rgb = a[..., :3]
    lum = 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]
    med = np.median(rgb[m], axis=0) * 0.82            # character's own back tone
    mean_lum = max(1.0, lum[m].mean())
    back = med[None, None, :] * np.clip(lum / mean_lum, 0.45, 1.7)[..., None]
    k = (0.62 * strength)
    rgb[m] = rgb[m] * (1 - k) + back[m] * k
    # head: blend toward sampled hair/helmet tone so no face reads from behind
    ys0 = np.where(m.any(axis=1))[0]; top0 = ys0.min()
    hair_zone = m.copy(); hair_zone[top0 + int(0.09 * (GY - top0)):] = False
    hair = np.median(rgb[hair_zone], axis=0) if hair_zone.any() else med
    head = m.copy(); head[top0 + int(0.30 * (GY - top0)):] = False
    # near-flat hair mass (no luminance texture: eyes/mouth must not survive)
    grad = np.linspace(1.08, 0.82, H, dtype=np.float32)[:, None, None]
    hair_tex = np.broadcast_to(hair[None, None, :] * 0.88 * grad, (H, W, 3))
    k2 = 0.92 * strength
    rgb[head] = rgb[head] * (1 - k2) + hair_tex[head] * k2
    a[..., :3] = rgb
    out = grade(img(a), sat=1 - 0.45 * strength, bright=1 - 0.16 * strength,
                tint=(0.94, 0.95, 1.06))
    # centre back seam
    a = arr(out); m = body_mask(a)
    ys, xs = np.where(m)
    cx = int(np.median(xs)); top, bot = ys.min(), min(ys.max(), GY)
    for y in range(top + 18, bot - 6):
        for dx in (-1, 0, 1):
            x = cx + dx
            if 0 <= x < W and m[y, x]:
                a[y, x, :3] *= 0.72 if dx == 0 else 0.88
    return img(a)

def rim(im, side, color=(255, 226, 190), amt=0.55):
    """Warm rim on silhouette edge (side: 'l','r','both')."""
    a = arr(im); m = body_mask(a)
    edge = np.zeros_like(m)
    if side in ("l", "both"): edge[:, 1:] |= m[:, 1:] & ~m[:, :-1]
    if side in ("r", "both"): edge[:, :-1] |= m[:, :-1] & ~m[:, 1:]
    edge = np.asarray(Image.fromarray((edge * 255).astype(np.uint8))
                      .filter(ImageFilter.MaxFilter(3))) > 0
    edge &= m
    a[edge, :3] = a[edge, :3] * (1 - amt) + np.array(color, np.float32) * amt
    return img(a)

def side_shade(im, dark_side="l", amt=0.30):
    a = arr(im); m = body_mask(a)
    xs = np.arange(W, dtype=np.float32)[None, :]
    ys, xx = np.where(m)
    if len(xx) == 0: return im
    lo, hi = xx.min(), xx.max()
    t = np.clip((xs - lo) / max(1, hi - lo), 0, 1)
    f = 1 - amt * (1 - t) if dark_side == "l" else 1 - amt * t
    a[..., :3] *= np.where(m, f, 1.0)[..., None]
    return img(a)

def directional(im, d):
    if d == "s": return im.copy()
    if d in ("sw", "w", "nw"):
        return directional(im, {"sw": "se", "w": "e", "nw": "ne"}[d]) \
            .transpose(Image.FLIP_LEFT_RIGHT)
    if d == "se":
        return rim(side_shade(squash_lean(im, 0.88, 6), "l", 0.18), "r", amt=0.35)
    if d == "e":
        return rim(side_shade(squash_lean(im, 0.60, 10), "l", 0.34), "r", amt=0.5)
    if d == "ne":
        return rim(side_shade(backify(squash_lean(im, 0.80, 6), 0.88), "l", 0.2),
                   "r", amt=0.45)
    if d == "n":
        return rim(backify(squash_lean(im, 0.94, 0), 1.0), "both", amt=0.4)
    raise ValueError(d)

# ---------- boss phases ----------
def corruption_glow(im, boost, hue_shift):
    a = arr(im); rgb = a[..., :3]; m = body_mask(a)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    corr = m & (b > 70) & (b > r * 1.05) & (r > g * 0.75)
    glow_src = np.zeros((H, W, 4), np.float32)
    glow_src[corr, 0] = 190 + 65 * hue_shift
    glow_src[corr, 1] = 40
    glow_src[corr, 2] = 255
    glow_src[corr, 3] = 255
    glow = img(glow_src).filter(ImageFilter.GaussianBlur(5))
    rgb[corr] = np.clip(rgb[corr] * boost + np.array([60 * hue_shift, 0, 40]), 0, 255)
    a[..., :3] = rgb
    out = img(a)
    out.alpha_composite(glow)  # halo over body edges
    # re-apply body so glow reads as bloom, not wash
    body = img(a); body.putalpha(Image.fromarray(
        np.where(m, 255, 0).astype(np.uint8)))
    out.alpha_composite(body)
    return out

def aura(im, color, alpha, blur):
    m = (arr(im)[..., 3] > 180).astype(np.uint8) * 255
    sil = Image.fromarray(m).filter(ImageFilter.MaxFilter(15)) \
        .filter(ImageFilter.GaussianBlur(blur))
    layer = Image.new("RGBA", (W, H), color + (0,))
    layer.putalpha(sil.point(lambda v: int(v * alpha / 255)))
    # keep >=4px cell clearance
    la = arr(layer); la[:4] = 0; la[-4:] = 0; la[:, :4] = 0; la[:, -4:] = 0
    base = img(la); base.alpha_composite(im); return base

def shards(im, n, size, seed, bob):
    rng = random.Random(seed)
    bb = im.getchannel("A").getbbox()
    cx, top = (bb[0] + bb[2]) / 2, bb[1]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(layer)
    for i in range(n):
        ang = math.radians(-160 + i * (320 / max(1, n - 1)) + rng.uniform(-12, 12))
        rad = rng.uniform(52, 86)
        x = min(244, max(12, cx + math.cos(ang) * rad))
        y = max(14, top + 58 + math.sin(ang) * rad * 0.72 + math.sin(bob + i) * 3)
        s = size * rng.uniform(0.7, 1.3); tilt = rng.uniform(-0.5, 0.5)
        pts = [(x, y - s), (x + s * 0.42 + tilt * s, y), (x, y + s * 0.8),
               (x - s * 0.42 + tilt * s, y)]
        dr.polygon(pts, fill=(168, 64, 255, 235), outline=(255, 190, 255, 255))
        dr.line([(x, y - s), (x, y + s * 0.8)], fill=(255, 225, 255, 220), width=1)
    glow = layer.filter(ImageFilter.GaussianBlur(4))
    im.alpha_composite(glow); im.alpha_composite(layer); return im

def cracks(im, n, width, seed, bright):
    a = arr(im); m = body_mask(a)
    if m.sum() < 200:  # death dissolve frames: body mostly faded
        m = a[..., 3] > 40
    if m.sum() < 50:
        return im
    ys, xs = np.where(m)
    cx, cy = int(np.median(xs)), int(ys.min() + (GY - ys.min()) * 0.36)
    rng = random.Random(seed)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(layer)
    for _ in range(n):
        ang = rng.uniform(0, 2 * math.pi); x, y = float(cx), float(cy)
        pts = [(x, y)]
        for _seg in range(rng.randint(3, 6)):
            ang += rng.uniform(-0.55, 0.55); step = rng.uniform(14, 30)
            x += math.cos(ang) * step; y += math.sin(ang) * step * 1.15
            pts.append((x, y))
        dr.line(pts, fill=(255, 70, 220, 255), width=width, joint="curve")
    la = arr(layer); la[~m] = 0                      # cracks only on body
    layer = img(la)
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(3)))
    im.alpha_composite(layer)
    # chest core
    core = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(core)
    r = 9 + 7 * bright
    cd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 90, 230, 255))
    cd.ellipse([cx - r / 2.4, cy - r / 2.4, cx + r / 2.4, cy + r / 2.4],
               fill=(255, 235, 255, 255))
    ca = arr(core); ca[~m] = 0
    im.alpha_composite(img(ca).filter(ImageFilter.GaussianBlur(2)))
    return im

def embers(im, n, seed):
    rng = random.Random(seed)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(layer)
    for _ in range(n):
        x, y = rng.uniform(14, 242), rng.uniform(30, GY - 8)
        r = rng.uniform(1.2, 2.8)
        dr.ellipse([x - r, y - r, x + r, y + r], fill=(255, 120, 200, 230))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.2)))
    return im

def boss_phase(im, phase, anim, idx):
    if phase == 2:
        out = grade(im, sat=1.28, bright=0.90, tint=(1.02, 0.94, 1.10))
        out = corruption_glow(out, 1.65, 0.3)
        out = aura(out, (128, 40, 220), 95, 9)
        out = cracks(out, 7, 2, f"crack-{anim}", 0.4)
        out = shards(out, 5, 13, "shards-p2", idx * 0.9)
    else:
        out = grade(im, sat=1.45, bright=0.80, tint=(1.10, 0.88, 1.12))
        out = corruption_glow(out, 2.1, 0.85)
        out = aura(out, (190, 30, 160), 145, 11)
        out = cracks(out, 12, 3, f"crack-{anim}", 1.0)
        out = shards(out, 9, 18, "shards-p3", idx * 0.9)
        out = embers(out, 26, f"ember-{anim}-{idx}")
    # enforce clearance border
    a = arr(out); a[:3] = 0; a[:, :3] = 0; a[:, -3:] = 0
    return img(a)

# ---------- atlas / tres ----------
def pack(frames, cols):
    rows = math.ceil(len(frames) / cols)
    atlas = Image.new("RGBA", (cols * W, rows * H), (0, 0, 0, 0))
    regions = []
    for i, f in enumerate(frames):
        x, y = (i % cols) * W, (i // cols) * H
        atlas.alpha_composite(f, (x, y)); regions.append((x, y))
    return atlas, regions

def save_atlas(atlas, name):
    pal = atlas.quantize(colors=256, method=Image.FASTOCTREE)
    pal.save(f"{OUT}/atlases/{name}_atlas.png", optimize=True)
    shutil.copyfile(f"{OUT}/atlases/{name}_atlas.png", f"{PROJ}/{name}_atlas.png")

def save_tres(name, anims, regions):
    """anims: list of (anim_name, [region_idx], loop, speed, [durations])"""
    lines = [f'[gd_resource type="SpriteFrames" load_steps={len(regions) + 2} format=3]',
             '',
             f'[ext_resource type="Texture2D" path="res://assets/characters/cast_ch1/{name}_atlas.png" id="1_atlas"]',
             '']
    for i, (x, y) in enumerate(regions, 1):
        lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{i}"]',
                  'atlas = ExtResource("1_atlas")',
                  f'region = Rect2({x}, {y}, {W}, {H})', '']
    parts = []
    for aname, idxs, loop, speed, durs in anims:
        fr = ", ".join('{"duration": %.3f, "texture": SubResource("AtlasTexture_%d")}'
                       % (d, i + 1) for i, d in zip(idxs, durs))
        parts.append('{"frames": [%s], "loop": %s, "name": &"%s", "speed": %.1f}'
                     % (fr, "true" if loop else "false", aname, speed))
    lines += ['[resource]', 'animations = [' + ", ".join(parts) + ']', '']
    for d in (f"{OUT}/atlases", PROJ):
        open(f"{d}/{name}_spriteframes.tres", "w").write("\n".join(lines))

# ---------- build 8dir idle (all cast+enemies) ----------
idle8_meta = {}
import sys
SKIP_IDLE8 = "--boss-only" in sys.argv
for name in CHARS:
    if SKIP_IDLE8:
        idle8_meta[name] = {"atlas_px": [2048, 1536], "frames": 32}
        continue
    frames, anims = [], []
    os.makedirs(f"{OUT}/frames/{name}/idle8", exist_ok=True)
    for d in DIRS:
        idxs = []
        for i in range(4):
            src = Image.open(f"{OUT}/frames/{name}/{name}_idle_{i}.png").convert("RGBA")
            out = directional(src, d)
            out.save(f"{OUT}/frames/{name}/idle8/{name}_idle_{d}_{i}.png")
            idxs.append(len(frames)); frames.append(out)
        anims.append((f"idle_{d}", idxs, True, 6.0, [1, 1, 1, 1]))
    atlas, regions = pack(frames, 8)
    save_atlas(atlas, f"{name}_idle8dir")
    save_tres(f"{name}_idle8dir", anims, regions)
    idle8_meta[name] = {"atlas_px": list(atlas.size), "frames": len(frames)}
    print(name, "idle8", atlas.size)

# ---------- build boss phases (all anims, timings preserved) ----------
boss_anims = man["characters"][BOSS]["animations"]
frames, anims = [], []
for phase in (2, 3):
    os.makedirs(f"{OUT}/frames/{BOSS}/phase{phase}", exist_ok=True)
    for anim, spec in boss_anims.items():
        idxs = []
        for i in range(spec["frames"]):
            src = Image.open(f"{OUT}/frames/{BOSS}/{BOSS}_{anim}_{i}.png").convert("RGBA")
            out = boss_phase(src, phase, anim, i)
            out.save(f"{OUT}/frames/{BOSS}/phase{phase}/{BOSS}_{anim}_p{phase}_{i}.png")
            idxs.append(len(frames)); frames.append(out)
        anims.append((f"{anim}_p{phase}", idxs, anim in ("idle", "walk"),
                      spec["speed_fps"], spec["frame_durations"]))
atlas, regions = pack(frames, 8)
save_atlas(atlas, f"{BOSS}_phases")
save_tres(f"{BOSS}_phases", anims, regions)
print("boss phases", atlas.size, len(frames), "frames")

# ---------- manifest ----------
man["cycle3"] = {
    "boss_phases": {
        "character": BOSS,
        "thresholds_hp_fraction": {"phase2_at_or_below": 0.66,
                                   "phase3_at_or_below": 0.33},
        "looks": {
            "phase1": "existing base set (idle/walk/attack/hurt/death)",
            "phase2_66": "violet corruption veins brighten, 7 chest cracks, "
                         "5 floating crystal shards, violet aura",
            "phase3_33": "darker/red-violet, 12 brighter cracks + chest core, "
                         "9 larger shards, stronger aura, embers"},
        "animations": [a[0] for a in anims],
        "atlas": f"{BOSS}_phases_atlas.png", "atlas_px": list(atlas.size),
        "frames": len(frames),
        "timings": "identical to phase1 incl. 0.75s attack windup (>=0.45 floor)",
        "integration": "swap SpriteFrames to *_phases resource at threshold, "
                       "play same-named *_p2/*_p3 anim; phase change itself is combat code"},
    "idle_8dir": {
        "directions": DIRS, "frames_per_direction": 4, "speed_fps": 6.0,
        "characters": idle8_meta,
        "atlas_per_character": "<name>_idle8dir_atlas.png (2048x1536)",
        "method": "derived from cycle2 front idle: se/e squash+lean+side-shade, "
                  "ne/n back-graded (front detail faded, centre seam, rim), "
                  "sw/w/nw mirrored; s = existing idle",
        "honest_limit": "candidate directional reads, not hand-drawn back/profile "
                        "views; mirrored dirs flip held props (staff/banner/shield)"},
}
for p in (f"{OUT}/manifest.json", f"{PROJ}/manifest.json"):
    json.dump(man, open(p, "w"), indent=2)

# ---------- preview ----------
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
BG = (18, 16, 28, 255)
rows8 = ["nia", "maren", "alba", "remnant_soldier", BOSS]
cell_w, cell_h = 176, 264
PW = 8 * cell_w + 16
PH = 56 + 400 + 34 + len(rows8) * (cell_h + 24) + 12
prev = Image.new("RGBA", (PW, PH), BG); dr = ImageDraw.Draw(prev)
dr.text((14, 12), "Eclipsia Ch1 cycle3 — boss phase looks 66%/33% + 8-direction idle (candidate)",
        font=font, fill=(245, 232, 200, 255))
labels = [("PHASE 1  >66% HP", f"{OUT}/frames/{BOSS}/{BOSS}_idle_0.png"),
          ("PHASE 2  <=66% HP", f"{OUT}/frames/{BOSS}/phase2/{BOSS}_idle_p2_0.png"),
          ("PHASE 3  <=33% HP", f"{OUT}/frames/{BOSS}/phase3/{BOSS}_idle_p3_0.png"),
          ("P1 attack strike", f"{OUT}/frames/{BOSS}/{BOSS}_attack_3.png"),
          ("P2 attack strike", f"{OUT}/frames/{BOSS}/phase2/{BOSS}_attack_p2_3.png"),
          ("P3 attack strike", f"{OUT}/frames/{BOSS}/phase3/{BOSS}_attack_p3_3.png")]
bw = PW // 6
for i, (lab, p) in enumerate(labels):
    im = Image.open(p).convert("RGBA").resize((bw - 12, int((bw - 12) * 1.5)), Image.LANCZOS)
    x = i * bw + 6
    dr.rectangle([x, 52, x + bw - 12, 52 + 372], outline=(90, 84, 130, 255))
    prev.alpha_composite(im, (x, 52 + 372 - im.height))
    dr.text((x + 4, 428), lab, font=small, fill=(220, 210, 255, 255))
y = 462
for name in rows8:
    dr.text((14, y), f"{man['characters'][name]['label']} — idle 8-dir: " +
            "  ".join(d.upper() for d in DIRS), font=small, fill=(245, 232, 200, 255))
    y += 24
    for j, d in enumerate(DIRS):
        im = Image.open(f"{OUT}/frames/{name}/idle8/{name}_idle_{d}_0.png") \
            .convert("RGBA").resize((cell_w - 8, cell_h - 12), Image.LANCZOS)
        x = 8 + j * cell_w
        dr.rectangle([x, y, x + cell_w - 8, y + cell_h - 12], outline=(70, 64, 105, 255))
        prev.alpha_composite(im, (x, y))
        dr.text((x + 6, y + 4), d.upper(), font=small, fill=(200, 195, 230, 255))
    y += cell_h
prev.convert("RGB").save(f"{OUT}/preview_cycle3.png")
print("preview", prev.size)
