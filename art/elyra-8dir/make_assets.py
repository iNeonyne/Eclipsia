#!/usr/bin/env python3
"""Elyra 8-dir sheet -> transparent atlas + per-direction sprites + rig layers.
Chroma-key magenta, slice 4x2, normalize to 256x384 cells, feet baseline.
Rig layers: y-band clips with overlap (halo/head/scarf_cloak/torso/legs)
+ white-shard colour extraction. Candidate cutout, joints need painted-under
fix before large rotations (Playbook 05 16D)."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC = os.path.join(os.path.dirname(__file__),
    "media-generation-create-an-8-direction-hd-2d-ga-0-6f48fcae-02bb-4dba-a385-b09030f3e589.webp")
OUT = os.path.dirname(__file__)
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
CELL_W, CELL_H = 256, 384
BASELINE = 368  # feet y in cell

im = Image.open(SRC).convert("RGB")
W, H = im.size
arr = np.asarray(im).astype(np.int16)
# magenta key: high R,B low G
r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
key = (r > 150) & (b > 150) & (g < 110) & ((r - g) > 90)
alpha = np.where(key, 0, 255).astype(np.uint8)
# despill: magenta fringe pixels near key -> pull R,B toward G
fringe = (~key) & (r > 120) & (b > 120) & ((r - g) > 60) & ((b - g) > 60)
arr2 = arr.copy()
arr2[fringe, 0] = g[fringe] + 40
arr2[fringe, 2] = g[fringe] + 40
rgba = np.dstack([arr2.clip(0, 255).astype(np.uint8), alpha])
sheet = Image.fromarray(rgba, "RGBA")

os.makedirs(f"{OUT}/directions", exist_ok=True)
os.makedirs(f"{OUT}/rig_layers", exist_ok=True)

cells = {}
for i, d in enumerate(DIRS):
    cx, cy = (i % 4) * (W // 4), (i // 4) * (H // 2)
    cell = sheet.crop((cx, cy, cx + W // 4, cy + H // 2))
    bbox = cell.getchannel("A").getbbox()
    fig = cell.crop(bbox)
    # scale to fit cell, height target 350
    scale = min((CELL_W - 8) / fig.width, 350 / fig.height)
    fig = fig.resize((round(fig.width * scale), round(fig.height * scale)), Image.LANCZOS)
    canvas = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    canvas.alpha_composite(fig, ((CELL_W - fig.width) // 2, BASELINE - fig.height))
    cells[d] = canvas
    canvas.save(f"{OUT}/directions/elyra_{d}.png")

# atlas 4x2
atlas = Image.new("RGBA", (CELL_W * 4, CELL_H * 2), (0, 0, 0, 0))
for i, d in enumerate(DIRS):
    atlas.alpha_composite(cells[d], ((i % 4) * CELL_W, (i // 4) * CELL_H))
atlas.save(f"{OUT}/elyra_8dir_atlas_256x384.png")

# preview on dark+light with labels
prev = Image.new("RGB", (CELL_W * 4, CELL_H * 2 + 40), (24, 22, 34))
for i, d in enumerate(DIRS):
    x, y = (i % 4) * CELL_W, (i // 4) * CELL_H
    if i >= 4:
        prev.paste((232, 230, 238), (x, y, x + CELL_W, y + CELL_H))
    prev.paste(cells[d], (x, y), cells[d])
dr = ImageDraw.Draw(prev)
for i, d in enumerate(DIRS):
    dr.text(((i % 4) * CELL_W + 10, (i // 4) * CELL_H + 8), d.upper(),
            fill=(255, 220, 120) if i < 4 else (60, 40, 90))
prev.save(f"{OUT}/elyra_8dir_preview.png")

# rig layers per direction: overlapping y bands + shard extraction
BANDS = {  # name: (y0_frac, y1_frac, pivot_frac) of figure height from top
    "halo": (0.00, 0.10, 0.08),
    "head": (0.03, 0.24, 0.22),
    "scarf_cloak": (0.16, 0.78, 0.20),
    "torso": (0.20, 0.58, 0.24),
    "legs": (0.52, 1.00, 0.55),
}
rig = {"character": "elyra", "cell": [CELL_W, CELL_H], "baseline_y": BASELINE,
       "pivot_feet": [CELL_W // 2, BASELINE], "directions": {}}
for d in DIRS:
    img = cells[d]
    a = np.asarray(img)
    ys, xs = np.where(a[..., 3] > 10)
    top, bot = ys.min(), ys.max()
    fh = bot - top
    layers = {}
    # shards: near-white low-saturation bright pixels outside head band centre
    rgb = a[..., :3].astype(np.int16)
    mx, mn = rgb.max(2), rgb.min(2)
    shard_mask = (a[..., 3] > 10) & (mn > 185) & ((mx - mn) < 45)
    shard_mask[:top + int(fh * 0.16), 90:166] = False  # keep white hair
    body = a.copy(); body[shard_mask, 3] = 0
    shards = np.zeros_like(a); shards[shard_mask] = a[shard_mask]
    Image.fromarray(shards).save(f"{OUT}/rig_layers/elyra_{d}_shards.png")
    layers["shards"] = {"file": f"rig_layers/elyra_{d}_shards.png",
                        "pivot": [CELL_W // 2, int(top + fh // 2)], "z": 40, "bone": "shards_orbit"}
    body_img = Image.fromarray(body)
    z = {"scarf_cloak": 0, "legs": 10, "torso": 20, "head": 30, "halo": 35}
    for name, (f0, f1, pf) in BANDS.items():
        y0, y1 = top + int(fh * f0), top + int(fh * f1)
        layer = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
        layer.alpha_composite(body_img.crop((0, y0, CELL_W, y1)), (0, y0))
        layer.save(f"{OUT}/rig_layers/elyra_{d}_{name}.png")
        layers[name] = {"file": f"rig_layers/elyra_{d}_{name}.png",
                        "pivot": [CELL_W // 2, int(top + fh * pf)], "z": z[name],
                        "bone": name}
    rig["directions"][d] = {"sprite": f"directions/elyra_{d}.png",
                            "figure_top": int(top), "figure_bottom": int(bot),
                            "layers": layers}
rig["bones"] = [
    {"name": "root", "parent": None, "pivot": [CELL_W // 2, BASELINE]},
    {"name": "legs", "parent": "root"}, {"name": "torso", "parent": "legs"},
    {"name": "scarf_cloak", "parent": "torso"}, {"name": "head", "parent": "torso"},
    {"name": "halo", "parent": "head"}, {"name": "shards_orbit", "parent": "root"},
]
rig["notes"] = ("Candidate cutout layers, y-band clips with overlap. "
                "Painted-under joints + arm split owed before large rotations. "
                "Skeleton2D: one Polygon2D/Sprite2D per layer, bone pivots as given, "
                "z order scarf_cloak<legs<torso<head<halo<shards.")
json.dump(rig, open(f"{OUT}/elyra_rig.json", "w"), indent=1)

# Godot SpriteFrames resource (atlas regions)
tres = ['[gd_resource type="SpriteFrames" load_steps=9 format=3]', '',
        '[ext_resource type="Texture2D" path="res://assets/characters/elyra/elyra_8dir_atlas_256x384.png" id="1"]', '']
for i, d in enumerate(DIRS):
    tres += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{d}"]',
             'atlas = ExtResource("1")',
             f'region = Rect2({(i % 4) * CELL_W}, {(i // 4) * CELL_H}, {CELL_W}, {CELL_H})', '']
anims = ", ".join(
    '{"frames": [{"duration": 1.0, "texture": SubResource("AtlasTexture_%s")}], '
    '"loop": true, "name": &"idle_%s", "speed": 5.0}' % (d, d) for d in DIRS)
tres += ['[resource]', f'animations = [{anims}]']
open(f"{OUT}/elyra_spriteframes.tres", "w").write("\n".join(tres) + "\n")
print("done", atlas.size, "dirs", DIRS)
