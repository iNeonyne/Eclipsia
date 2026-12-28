#!/usr/bin/env python3
"""Fix asymmetric clearance: sx from max extent about centre x=160 (origin kept
centred), restore originals by slicing backup atlases, rebuild atlas/tres."""
import json, os, shutil
from PIL import Image
LOOPS = {"idle": True, "talk": True, "walk": True,
         "attack": False, "hurt": False, "death": False}

def premul_resize(im, size):
    import numpy as np
    a = np.asarray(im).astype("float32")
    a[..., :3] *= a[..., 3:4] / 255.0
    r = Image.fromarray(a.astype("uint8"), "RGBA").resize(size, Image.LANCZOS)
    b = np.asarray(r).astype("float32")
    np.divide(b[..., :3], np.maximum(b[..., 3:4] / 255.0, 1e-6), out=b[..., :3])
    return Image.fromarray(b.clip(0, 255).astype("uint8"), "RGBA")

OUT = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/cast_ch1")
BK = "/tmp/cast_backup"
CW, CH, GROUND, MARGIN = 256, 384, 368, 6
FIX = ["maren", "remnant_soldier", "husk_runner", "grave_mite",
       "banner_warden", "pool_acolyte", "standard_remnant"]
man = json.load(open(f"{OUT}/manifest.json"))
old = json.load(open(f"{BK}/manifest.json"))

for name in FIX:
    c, oc = man["characters"][name], old["characters"][name]
    atlas_old = Image.open(f"{BK}/atlases/{name}_atlas.png").convert("RGBA")
    orig = {}
    for row, (a, d) in enumerate(oc["animations"].items()):
        for i in range(d["frames"]):
            orig[(a, i)] = atlas_old.crop((i * 320, row * 384, (i + 1) * 320, (row + 1) * 384))
    union = None
    for im in orig.values():
        bb = im.getchannel("A").getbbox()
        union = bb if union is None else (min(union[0], bb[0]), min(union[1], bb[1]),
                                          max(union[2], bb[2]), max(union[3], bb[3]))
    extent = max(160 - union[0], union[2] - 160)
    sx = min(1.0, (CW // 2 - MARGIN) / extent)
    sy = 1.0 - (1.0 - sx) * 0.45
    new = {}
    for (a, i), im in orig.items():
        scaled = premul_resize(im, (round(320 * sx), round(384 * sy)))
        canvas = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
        canvas.alpha_composite(scaled, (round(128 - 160 * sx), round(GROUND - GROUND * sy)))
        canvas.save(f"{OUT}/frames/{name}/{name}_{a}_{i}.png", optimize=True)
        new[(a, i)] = canvas
    total = len(new); cols = 5 if total <= 10 else 6
    rows = (total + cols - 1) // cols
    atlas = Image.new("RGBA", (cols * CW, rows * CH), (0, 0, 0, 0))
    regions, idx = {}, 0
    for a, d in c["animations"].items():
        for i in range(d["frames"]):
            x, y = (idx % cols) * CW, (idx // cols) * CH
            atlas.alpha_composite(new[(a, i)], (x, y)); regions[(a, i)] = (x, y); idx += 1
    atlas.save(f"{OUT}/atlases/{name}_atlas.png", optimize=True, compress_level=9)
    lines = [f'[gd_resource type="SpriteFrames" load_steps={total + 2} format=3]', "",
             f'[ext_resource type="Texture2D" path="res://assets/characters/cast_ch1/{name}_atlas.png" id="1_atlas"]', ""]
    ids, n = {}, 0
    for a, d in c["animations"].items():
        for i in range(d["frames"]):
            n += 1; ids[(a, i)] = n; x, y = regions[(a, i)]
            lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{n}"]',
                      'atlas = ExtResource("1_atlas")', f'region = Rect2({x}, {y}, {CW}, {CH})', ""]
    lines.append("[resource]")
    anims = []
    for a, d in c["animations"].items():
        fr = ", ".join('{"duration": %.3f, "texture": SubResource("AtlasTexture_%d")}'
                       % (d["frame_durations"][i], ids[(a, i)]) for i in range(d["frames"]))
        anims.append('{"frames": [%s], "loop": %s, "name": &"%s", "speed": %.1f}'
                     % (fr, str(LOOPS[a]).lower(), a, d["speed_fps"]))
    lines.append("animations = [" + ", ".join(anims) + "]")
    open(f"{OUT}/atlases/{name}_spriteframes.tres", "w").write("\n".join(lines) + "\n")
    shutil.copy(f"{OUT}/atlases/{name}_atlas.png", f"{PROJ}/{name}_atlas.png")
    shutil.copy(f"{OUT}/atlases/{name}_spriteframes.tres", f"{PROJ}/{name}_spriteframes.tres")
    c["refit_256"] = {"sx": round(sx, 4), "sy": round(sy, 4),
                      "union_before": list(union), "atlas_px": [cols * CW, rows * CH]}
    c["body_px"] = [round(oc["body_px"][0] * sx), round(oc["body_px"][1] * sy)]
    print(name, f"union={union} extent={extent} sx={sx:.3f} sy={sy:.3f} body={c['body_px']}")
json.dump(man, open(f"{OUT}/manifest.json", "w"), indent=2)
shutil.copy(f"{OUT}/manifest.json", f"{PROJ}/manifest.json")
print("done")
