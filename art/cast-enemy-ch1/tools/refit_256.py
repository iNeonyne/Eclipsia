#!/usr/bin/env python3
"""Cycle2: refit cast/enemy/boss frames 320x384 -> 256x384, baseline y=368.

Per character one uniform transform for every frame (no popping):
  sx = min(1, 244 / union_alpha_width)   # >=6px side clearance, no clipping
  sy = 1 - (1-sx)*0.45                    # retain 55% of height loss so boss/
                                          # brute keep scale hierarchy vs Elyra
                                          # (~350px) and Nia (262px); mild
                                          # narrowing only, identity intact.
Anchor: x centre 160->128, ground y 368->368. Premultiplied-alpha Lanczos.
Atlases repacked shelf-style (no empty grid cells) + PNG optimize (lossless,
per Playbook 04 character-atlas rule). Telegraph timing untouched.
"""
import json, os, shutil
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/cast_ch1")
ELYRA = os.path.expanduser(
    "~/workspace/Eclipsia-Godot/assets/characters/elyra_lane3_256/elyra_se.png")
CW, CH, GROUND, MARGIN = 256, 384, 368, 6
LOOPS = {"idle": True, "talk": True, "walk": True,
         "attack": False, "hurt": False, "death": False}

man = json.load(open(f"{OUT}/manifest.json"))
assert man["cell"] == [320, 384], f"already refit? cell={man['cell']}"
before = sum(os.path.getsize(f"{PROJ}/{n}_atlas.png") for n in man["characters"])


def premul_resize(im, size):
    import numpy as np
    a = np.asarray(im).astype("float32")
    alpha = a[..., 3:4] / 255.0
    a[..., :3] *= alpha
    r = Image.fromarray(a.astype("uint8"), "RGBA").resize(size, Image.LANCZOS)
    b = np.asarray(r).astype("float32")
    al = b[..., 3:4] / 255.0
    np.divide(b[..., :3], np.maximum(al, 1e-6), out=b[..., :3])
    return Image.fromarray(b.clip(0, 255).astype("uint8"), "RGBA")


def frame_path(name, anim, i):
    return f"{OUT}/frames/{name}/{name}_{anim}_{i}.png"


report = {}
for name, c in man["characters"].items():
    paths = [frame_path(name, a, i) for a, d in c["animations"].items()
             for i in range(d["frames"])]
    union = None
    for p in paths:
        bb = Image.open(p).getchannel("A").getbbox()  # alpha>0: zero clipping
        union = bb if union is None else (min(union[0], bb[0]), min(union[1], bb[1]),
                                          max(union[2], bb[2]), max(union[3], bb[3]))
    uw = union[2] - union[0]
    sx = min(1.0, (CW // 2 - MARGIN) / max(160 - union[0], union[2] - 160))  # asymmetric extent, origin centred
    sy = 1.0 - (1.0 - sx) * 0.45
    new_frames = {}
    for a, d in c["animations"].items():
        for i in range(d["frames"]):
            im = Image.open(frame_path(name, a, i)).convert("RGBA")
            if sx == 1.0:
                scaled = im
            else:
                scaled = premul_resize(im, (round(320 * sx), round(384 * sy)))
            canvas = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
            canvas.alpha_composite(scaled, (round(128 - 160 * sx),
                                            round(GROUND - GROUND * sy)))
            canvas.save(frame_path(name, a, i), optimize=True)
            new_frames[(a, i)] = canvas
    # packed atlas: shelf, cols chosen for near-square POT-ish sheet
    total = len(paths)
    cols = 5 if total <= 10 else 6
    rows = (total + cols - 1) // cols
    atlas = Image.new("RGBA", (cols * CW, rows * CH), (0, 0, 0, 0))
    regions, idx = {}, 0
    for a, d in c["animations"].items():
        for i in range(d["frames"]):
            x, y = (idx % cols) * CW, (idx // cols) * CH
            atlas.alpha_composite(new_frames[(a, i)], (x, y))
            regions[(a, i)] = (x, y)
            idx += 1
    atlas.save(f"{OUT}/atlases/{name}_atlas.png", optimize=True, compress_level=9)
    # SpriteFrames tres, durations/speeds verbatim from manifest (timing unchanged)
    lines = [f'[gd_resource type="SpriteFrames" load_steps={total + 2} format=3]', "",
             f'[ext_resource type="Texture2D" path="res://assets/characters/cast_ch1/{name}_atlas.png" id="1_atlas"]', ""]
    ids, n = {}, 0
    for a, d in c["animations"].items():
        for i in range(d["frames"]):
            n += 1
            ids[(a, i)] = n
            x, y = regions[(a, i)]
            lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{n}"]',
                      'atlas = ExtResource("1_atlas")',
                      f'region = Rect2({x}, {y}, {CW}, {CH})', ""]
    lines.append("[resource]")
    anims = []
    for a, d in c["animations"].items():
        fr = ", ".join(
            '{"duration": %.3f, "texture": SubResource("AtlasTexture_%d")}'
            % (d["frame_durations"][i], ids[(a, i)]) for i in range(d["frames"]))
        anims.append('{"frames": [%s], "loop": %s, "name": &"%s", "speed": %.1f}'
                     % (fr, str(LOOPS[a]).lower(), a, d["speed_fps"]))
    lines.append("animations = [" + ", ".join(anims) + "]")
    open(f"{OUT}/atlases/{name}_spriteframes.tres", "w").write("\n".join(lines) + "\n")
    for ext in ("png",):
        shutil.copy(f"{OUT}/atlases/{name}_atlas.{ext}", f"{PROJ}/{name}_atlas.{ext}")
    shutil.copy(f"{OUT}/atlases/{name}_spriteframes.tres",
                f"{PROJ}/{name}_spriteframes.tres")
    c["refit_256"] = {"sx": round(sx, 4), "sy": round(sy, 4),
                      "union_w_before": uw, "atlas_px": [cols * CW, rows * CH]}
    c["body_px"] = [round(c["body_px"][0] * sx), round(c["body_px"][1] * sy)]
    report[name] = (sx, sy, uw, atlas.size,
                    os.path.getsize(f"{OUT}/atlases/{name}_atlas.png"))
    print(name, f"sx={sx:.3f} sy={sy:.3f} union_w={uw} atlas={atlas.size} "
          f"{report[name][4]/1e6:.2f}MB body={c['body_px']}")

man["cell"] = [CW, CH]
man["ground_y"] = GROUND
man["refit_note"] = ("cycle2: 256x384 all characters (Neonyne ruling); per-char "
                     "sx fit >=6px clearance, sy retains 55% height; packed "
                     "shelf atlases, lossless optimize; telegraph timing unchanged")
json.dump(man, open(f"{OUT}/manifest.json", "w"), indent=2)
shutil.copy(f"{OUT}/manifest.json", f"{PROJ}/manifest.json")
after = sum(os.path.getsize(f"{PROJ}/{n}_atlas.png") for n in man["characters"])
print(f"atlas total project: {before/1e6:.1f}MB -> {after/1e6:.1f}MB "
      f"({100*(1-after/before):.0f}% smaller)")

# ---- preview lineup with Elyra at true 256x384 scale ----
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
except Exception:
    font = small = ImageFont.load_default()
names = list(man["characters"])
W = (len(names) + 1) * CW + 24
img = Image.new("RGB", (W, 560), (24, 22, 34))
d = ImageDraw.Draw(img)
d.text((16, 10), "Eclipsia Ch1 cast+enemies refit 256x384, baseline y=368 — Elyra ref left, true scale",
       font=font, fill=(255, 240, 210))
elyra = Image.open(ELYRA).convert("RGBA")
cells = [("ELYRA ref", elyra)] + [
    (man["characters"][n]["label"],
     Image.open(frame_path(n, "idle", 0)).convert("RGBA")) for n in names]
for k, (label, fr) in enumerate(cells):
    x = 12 + k * CW
    d.rectangle([x, 48, x + CW - 1, 48 + CH - 1], outline=(90, 85, 120))
    img.paste(fr, (x, 48), fr)
    d.line([x, 48 + GROUND, x + CW, 48 + GROUND], fill=(255, 90, 90), width=1)
    d.text((x + 4, 48 + CH + 6), label[:24], font=small, fill=(235, 230, 255))
    sx = man["characters"][names[k - 1]]["refit_256"]["sx"] if k else 1.0
    d.text((x + 4, 48 + CH + 28), f"sx={sx:.2f}", font=small, fill=(170, 165, 200))
img.save(f"{OUT}/preview_cast_enemy_ch1.png", optimize=True)
print("preview", img.size)
