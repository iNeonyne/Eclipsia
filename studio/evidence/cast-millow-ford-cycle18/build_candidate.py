#!/usr/bin/env python3
"""Cycle18 Millow/Ford candidate 8-dir idle/talk (cast-gaps-cycle16 spec).

Evidence only: no git, no integration, no game/art writes. Identity art is
the existing authored masters (cast-elyra-style cut, normalized 256x384 in
art/char-scale-256x384) -- no new identity invented. Front idle/talk frames
are procedural breath/nod row-warps anchored at the feet (same family method
as Alba's cycle2 frames: whole-body bob/sway, bbox top moves, feet fixed).
8-dir reads use cycle3 directional() verbatim (se/e squash+lean+side-shade,
ne/n back-graded, sw/w/nw mirrored, s = front frame pixel-identical).
Deliverable shape per cast-gaps spec: 256x384, ground_y 368, idle_<dir> 4f
@6fps + talk_<dir> 6f @8fps x 8 dirs = 80 frames, atlas 2048x3840 +
<id>_cast8dir_spriteframes.tres (integration path in tres, not landed).
"""
import hashlib, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter  # ImageFilter used by exec'd cycle3 helpers

ROOT = os.path.expanduser("~/workspace/Eclipsia")
EV = f"{ROOT}/studio/evidence/cast-millow-ford-cycle18"
W, H, GY = 256, 384, 368
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
CHARS = {
    "millow_repairer": {"label": "Millow Repairer", "height_m": 1.70,
                        "master": "art/char-scale-256x384/normalized/millow_repairer.png"},
    "ford_trader": {"label": "Travelling Trader (Ford)", "height_m": 1.74,
                    "master": "art/char-scale-256x384/normalized/ford_trader.png"},
}
# (dy, dx) per frame, applied with height falloff (feet anchored, head moves most)
IDLE = [(0, 0), (-2, 0), (-4, 0), (-2, 0)]                       # breath
TALK = [(-1, 1), (-3, 2), (-1, 3), (2, 1), (-2, -2), (0, -1)]     # nod + sway

_src = open(f"{ROOT}/art/cast-enemy-ch1/tools/build_cycle3.py").read()
exec(_src.split("# ---------- helpers ----------")[1]
     .split("# ---------- boss phases ----------")[0])

def warp(im, dy, dx, top):
    """Nearest-neighbour row warp; displacement scales 0 at ground_y to full
    at/above the head. Frame (0,0) returns the master pixel-identical."""
    if dy == 0 and dx == 0:
        return im.copy()
    a = np.asarray(im)
    ys = np.arange(H)
    fall = np.clip((GY - ys) / max(1, GY - top), 0, 1) ** 1.3
    src_y = np.clip(np.round(ys - dy * fall).astype(int), 0, H - 1)
    out = np.zeros_like(a)
    xs = np.arange(W)
    for y in range(H):
        sx = np.clip(np.round(xs - dx * fall[y]).astype(int), 0, W - 1)
        out[y] = a[src_y[y], sx]
    return Image.fromarray(out, "RGBA")

def contact_shadow(im):
    """Flat soft ellipse under feet (family: Alba shadow reaches cell bottom)."""
    bb = im.getbbox()
    cx, half = (bb[0] + bb[2]) // 2, int((bb[2] - bb[0]) * 0.34)
    yy, xx = np.mgrid[0:H, 0:W]
    ell = ((xx - cx) / half) ** 2 + ((yy - (GY + 1)) / 8.0) ** 2 <= 1.0
    dither = ((xx + yy) % 2 == 0)  # opaque dither: no added semi-transparent share
    a = np.asarray(im).copy()
    m = ell & dither & (a[..., 3] < 128)
    a[m] = (24, 20, 28, 255)
    return Image.fromarray(a, "RGBA")

meta = {}
for name, cfg in CHARS.items():
    master = Image.open(f"{ROOT}/{cfg['master']}").convert("RGBA")
    assert master.size == (W, H)
    top = master.getbbox()[1]
    frames_all, anims = [], []
    for anim, keys, speed in (("idle", IDLE, 6.0), ("talk", TALK, 8.0)):
        per_dir = {d: [] for d in DIRS}
        for i, (dy, dx) in enumerate(keys):
            front = contact_shadow(warp(master, dy, dx, top))
            reads = {d: directional(front, d) for d in ("s", "se", "e", "ne", "n")}
            for west, east in (("sw", "se"), ("w", "e"), ("nw", "ne")):
                reads[west] = reads[east].transpose(Image.FLIP_LEFT_RIGHT)
            for d in DIRS:
                outd = f"{EV}/candidate/frames/{name}/{anim}8"
                os.makedirs(outd, exist_ok=True)
                reads[d].save(f"{outd}/{name}_{anim}_{d}_{i}.png")
                per_dir[d].append(reads[d])
        for d in DIRS:
            idxs = list(range(len(frames_all), len(frames_all) + len(keys)))
            frames_all += per_dir[d]
            anims.append((f"{anim}_{d}", idxs, True, speed, [1] * len(keys)))
    assert len(frames_all) == 80 and len(anims) == 16
    cols = 8
    atlas = Image.new("RGBA", (cols * W, math.ceil(len(frames_all) / cols) * H), (0, 0, 0, 0))
    regions = []
    for i, f in enumerate(frames_all):
        x, y = (i % cols) * W, (i // cols) * H
        atlas.alpha_composite(f, (x, y)); regions.append((x, y))
    os.makedirs(f"{EV}/candidate/atlases", exist_ok=True)
    atlas.quantize(colors=256, method=Image.FASTOCTREE).save(
        f"{EV}/candidate/atlases/{name}_cast8dir_atlas.png")
    lines = [f'[gd_resource type="SpriteFrames" load_steps={len(regions)+2} format=3]', '',
             f'[ext_resource type="Texture2D" path="res://assets/characters/cast_ch1/{name}_cast8dir_atlas.png" id="1_atlas"]', '']
    for i, (x, y) in enumerate(regions, 1):
        lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{i}"]',
                  'atlas = ExtResource("1_atlas")', f'region = Rect2({x}, {y}, {W}, {H})', '']
    parts = []
    for aname, idxs, loop, speed, durs in anims:
        fr = ", ".join('{"duration": %.3f, "texture": SubResource("AtlasTexture_%d")}' % (dd, i + 1)
                       for i, dd in zip(idxs, durs))
        parts.append('{"frames": [%s], "loop": %s, "name": &"%s", "speed": %.1f}'
                     % (fr, "true" if loop else "false", aname, speed))
    lines += ['[resource]', 'animations = [' + ", ".join(parts) + ']', '']
    open(f"{EV}/candidate/atlases/{name}_cast8dir_spriteframes.tres", "w").write("\n".join(lines))
    # measurements: figure height excludes shadow (alpha>180 body bbox, frame idle_s_0 body)
    body = np.asarray(master)[..., 3] == 255
    ys, xs = np.where(body)
    bboxes = {}
    for anim, keys in (("idle", IDLE), ("talk", TALK)):
        for d in DIRS:
            for i in range(len(keys)):
                im = Image.open(f"{EV}/candidate/frames/{name}/{anim}8/{name}_{anim}_{d}_{i}.png")
                bboxes[f"{anim}_{d}_{i}"] = list(im.getbbox())
    meta[name] = {
        "label": cfg["label"], "height_m_spec": cfg["height_m"],
        "master": cfg["master"],
        "master_sha256": hashlib.sha256(open(f"{ROOT}/{cfg['master']}", "rb").read()).hexdigest(),
        "figure_px_measured": int(GY - ys.min()), "body_bbox": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
        "frames": 80, "anims": 16, "atlas_px": list(atlas.size),
        "min_left_pad": min(b[0] for b in bboxes.values()),
        "min_right_pad": min(W - b[2] for b in bboxes.values()),
        "min_top_pad": min(b[1] for b in bboxes.values()),
        "max_bbox_bottom": max(b[3] for b in bboxes.values()),
        "s_frame0_body_identical_to_master": bool(np.array_equal(
            np.asarray(Image.open(f"{EV}/candidate/frames/{name}/idle8/{name}_idle_s_0.png"))[..., :3][body],
            np.asarray(master)[..., :3][body])),
    }
    print(name, meta[name])

# contact sheet: idle f2 + talk f1 x 8 dirs x 2 chars, dark + label rows
sheet = Image.new("RGBA", (8 * 160, 2 * (2 * 240 + 28) + 34), (24, 24, 32, 255))
dr = ImageDraw.Draw(sheet)
dr.text((8, 8), "Cycle18 candidate - Millow repairer + Ford trader, 8-dir idle/talk (derived reads, look = Neonyne)", fill=(255, 255, 255, 255))
y = 34
for name in CHARS:
    dr.text((8, y + 4), f"{name}  figure_px={meta[name]['figure_px_measured']}  ground_y=368", fill=(255, 220, 150, 255)); y += 28
    for anim, fi in (("idle", 2), ("talk", 1)):
        for j, d in enumerate(DIRS):
            im = Image.open(f"{EV}/candidate/frames/{name}/{anim}8/{name}_{anim}_{d}_{fi}.png").resize((160, 240))
            sheet.alpha_composite(im, (j * 160, y))
            dr.text((j * 160 + 5, y + 4), f"{anim}_{d}", fill=(255, 220, 150, 255))
        y += 240
sheet.convert("RGB").save(f"{EV}/candidate/contact_sheet.png")

# GIFs: talk_s loop + rotating facing (talk f1, dir step)
for name in CHARS:
    def gif(frames, path, dur):
        bg = [Image.new("RGBA", (W, H), (38, 36, 48, 255)) for _ in frames]
        for b, f in zip(bg, frames):
            b.alpha_composite(f)
        bg[0].convert("RGB").save(path, save_all=True, append_images=[b.convert("RGB") for b in bg[1:]],
                                  duration=dur, loop=0)
    gif([Image.open(f"{EV}/candidate/frames/{name}/talk8/{name}_talk_s_{i}.png") for i in range(6)],
        f"{EV}/candidate/{name}_talk_s.gif", 125)
    gif([Image.open(f"{EV}/candidate/frames/{name}/talk8/{name}_talk_{d}_1.png") for d in DIRS],
        f"{EV}/candidate/{name}_talk_8dir.gif", 450)

json.dump(meta, open(f"{EV}/audit.json", "w"), indent=1)
print("wrote audit.json + candidate/")
