#!/usr/bin/env python3
"""Cycle4: talk 8-dir cast merge + enemy walk 8-dir core (candidate).

Disjoint scope: ~/workspace/your_files/cast-enemy-ch1 +
Eclipsia-Godot/assets/characters/cast_ch1 only. Existing cycle2/cycle3
atlases and frames untouched; new merged atlases so the integrator swaps
ONE SpriteFrames per character and facing never pops between states:

  cast  (nia/maren/alba):  <name>_cast8dir_atlas.png/.tres
      idle_s/se/e/ne/n/nw/w/sw  4f @6fps  (cycle3 idle8 frames, reused as-is)
      talk_s/se/e/ne/n/nw/w/sw  6f @8fps  (new, frames/<name>/talk8/)
  enemy (all 8 incl. boss): <name>_core8dir_atlas.png/.tres
      idle_<dir> 4f @6fps (cycle3, reused) + walk_<dir> 6f @9fps
      (new, frames/<name>/walk8/)  -- the core locomotion set.

Both merged atlases: 80 frames, 2048x3840 (8 cols; idle rows then
talk/walk rows), 256-colour palette PNG, frames stay lossless masters.
Directional transform is imported verbatim from build_cycle3.py (prefix
exec) so talk/walk facing reads match cycle3 idle exactly. S = original
front frames, pixel-identical. Derived candidate art, not hand-drawn
back/profile views; mirrored dirs flip held props (staff/banner/shield).
Boss walk8 is phase-1 look; phase2/3 walk stays front-facing in the
cycle3 phases atlas (known gap, noted in README/manifest).
"""
import json, math, os, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/cast_ch1")
W, H, GY = 256, 384, 368
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
man = json.load(open(f"{OUT}/manifest.json"))
CAST = [n for n, c in man["characters"].items() if c["kind"] == "cast"]
ENEMIES = [n for n, c in man["characters"].items() if c["kind"] == "enemy"]

# --- directional() + helpers verbatim from cycle3 (identical facing reads) ---
_src = open(f"{OUT}/tools/build_cycle3.py").read()
exec(_src.split("# ---------- helpers ----------")[1]
     .split("# ---------- boss phases ----------")[0])

# ---------- atlas / tres (same contract as cycle3) ----------
def pack(frames, cols=8):
    rows = math.ceil(len(frames) / cols)
    atlas = Image.new("RGBA", (cols * W, rows * H), (0, 0, 0, 0))
    regions = []
    for i, f in enumerate(frames):
        x, y = (i % cols) * W, (i // cols) * H
        atlas.alpha_composite(f, (x, y)); regions.append((x, y))
    return atlas, regions

def save_atlas(atlas, name):
    pal = atlas.quantize(colors=256, method=Image.FASTOCTREE)
    pal.save(f"{OUT}/atlases/{name}_atlas.png")  # no optimize: same pixels, faster
    shutil.copyfile(f"{OUT}/atlases/{name}_atlas.png", f"{PROJ}/{name}_atlas.png")

def save_tres(name, anims, regions):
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

def idle8_frames(name):
    """Cycle3 idle8 masters, reused byte-for-byte (no re-derivation)."""
    frames, anims = [], []
    for d in DIRS:
        idxs = []
        for i in range(4):
            p = f"{OUT}/frames/{name}/idle8/{name}_idle_{d}_{i}.png"
            idxs.append(len(frames)); frames.append(Image.open(p).convert("RGBA"))
        anims.append((f"idle_{d}", idxs, True, 6.0, [1, 1, 1, 1]))
    return frames, anims

def directional_set(name, anim, n_frames, speed):
    """New 8-dir set for `anim` from the front-facing cycle2 frames."""
    os.makedirs(f"{OUT}/frames/{name}/{anim}8", exist_ok=True)
    per_dir = {d: [] for d in DIRS}
    for i in range(n_frames):
        src = Image.open(f"{OUT}/frames/{name}/{name}_{anim}_{i}.png").convert("RGBA")
        # compute the 5 unique reads once; sw/w/nw are exact mirrors of
        # se/e/ne in cycle3 directional() -- pixel-identical, half the work
        reads = {d: directional(src, d) for d in ("s", "se", "e", "ne", "n")}
        for west, east in (("sw", "se"), ("w", "e"), ("nw", "ne")):
            reads[west] = reads[east].transpose(Image.FLIP_LEFT_RIGHT)
        for d in DIRS:
            reads[d].save(f"{OUT}/frames/{name}/{anim}8/{name}_{anim}_{d}_{i}.png")
            per_dir[d].append(reads[d])
    frames, anims = [], []
    for d in DIRS:
        idxs = list(range(len(frames), len(frames) + n_frames))
        frames += per_dir[d]
        anims.append((f"{anim}_{d}", idxs, True, speed, [1] * n_frames))
    return frames, anims

meta = {"cast_talk_8dir_merged": {}, "enemy_walk_8dir_core": {}}

for name in CAST:
    frames, anims = idle8_frames(name)
    tf, ta = directional_set(name, "talk", 6, 8.0)
    base = len(frames)
    frames += tf
    anims += [(a, [i + base for i in idx], loop, sp, du) for a, idx, loop, sp, du in ta]
    atlas, regions = pack(frames)
    save_atlas(atlas, f"{name}_cast8dir"); save_tres(f"{name}_cast8dir", anims, regions)
    meta["cast_talk_8dir_merged"][name] = {"atlas_px": list(atlas.size),
                                           "frames": len(frames),
                                           "animations": [a[0] for a in anims]}
    print(name, "cast8dir idle+talk", atlas.size, len(frames), "frames")

for name in ENEMIES:
    frames, anims = idle8_frames(name)
    wf, wa = directional_set(name, "walk", 6, 9.0)
    base = len(frames)
    frames += wf
    anims += [(a, [i + base for i in idx], loop, sp, du) for a, idx, loop, sp, du in wa]
    atlas, regions = pack(frames)
    save_atlas(atlas, f"{name}_core8dir"); save_tres(f"{name}_core8dir", anims, regions)
    meta["enemy_walk_8dir_core"][name] = {"atlas_px": list(atlas.size),
                                          "frames": len(frames),
                                          "animations": [a[0] for a in anims]}
    print(name, "core8dir idle+walk", atlas.size, len(frames), "frames")

# ---------- manifest ----------
man["cycle4"] = {
    "directions": DIRS,
    "method": "directional transform verbatim from build_cycle3.py; "
              "se/e squash+lean+side-shade, ne/n back-graded, sw/w/nw mirrored, "
              "s = original front frames pixel-identical; cycle3 idle8 frames "
              "reused as-is inside the merged atlases",
    "cast_talk_8dir_merged": {
        "characters": meta["cast_talk_8dir_merged"],
        "atlas_per_character": "<name>_cast8dir_atlas.png (2048x3840, 80 frames)",
        "animations": "idle_<dir> 4f @6fps + talk_<dir> 6f @8fps, loop",
        "frames_dir": "frames/<name>/talk8/",
        "integration": "one SpriteFrames swap per cast member; play idle_<facing> "
                       "or talk_<facing>; dialogue normally faces the player "
                       "(s/se/sw), back talk exists for staging/overheard lines"},
    "enemy_walk_8dir_core": {
        "characters": meta["enemy_walk_8dir_core"],
        "atlas_per_character": "<name>_core8dir_atlas.png (2048x3840, 80 frames)",
        "animations": "idle_<dir> 4f @6fps + walk_<dir> 6f @9fps, loop",
        "frames_dir": "frames/<name>/walk8/",
        "integration": "core locomotion set: idle_<facing>/walk_<facing> from one "
                       "resource; attack/hurt/death remain front-facing in the "
                       "cycle2 atlas (flip for left), boss phase2/3 walk remains "
                       "front-facing in the cycle3 phases atlas"},
    "honest_limit": "candidate directional reads, not hand-drawn back/profile "
                    "views; walk has no true leg stepping (cycle2 warp family); "
                    "mirrored dirs flip held props (staff/banner/shield); "
                    "not yet seen in-engine or on device: NOT RUN",
}
for p in (f"{OUT}/manifest.json", f"{PROJ}/manifest.json"):
    json.dump(man, open(p, "w"), indent=2)

# ---------- preview ----------
def peak_frame(name, anim, n):
    """Frame index most different from frame 0 (gesture/stride extreme)."""
    a0 = np.asarray(Image.open(f"{OUT}/frames/{name}/{name}_{anim}_0.png")
                    .convert("RGBA")).astype(np.int16)
    diffs = [np.abs(np.asarray(Image.open(
        f"{OUT}/frames/{name}/{name}_{anim}_{i}.png").convert("RGBA"))
        .astype(np.int16) - a0).mean() for i in range(n)]
    return int(np.argmax(diffs))

font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
BG = (18, 16, 28, 255)
rows = [(n, "talk", f"{man['characters'][n]['label']} — talk 8-dir (merged cast8dir: idle+talk)")
        for n in CAST]
rows += [(n, "walk", f"{man['characters'][n]['label']} — walk 8-dir (merged core8dir: idle+walk)")
         for n in ("remnant_soldier", "husk_runner", "grave_mite",
                   "pool_acolyte", "corrupted_remnant_boss")]
cell_w, cell_h = 176, 264
PW = 8 * cell_w + 16
PH = 56 + len(rows) * (cell_h + 24) + 40
prev = Image.new("RGBA", (PW, PH), BG); dr = ImageDraw.Draw(prev)
dr.text((14, 12), "Eclipsia Ch1 cycle4 — cast talk 8-dir merged + enemy walk 8-dir core (candidate)",
        font=font, fill=(245, 232, 200, 255))
y = 52
for name, anim, label in rows:
    fi = peak_frame(name, anim, 6)
    dr.text((14, y), f"{label}  [frame {fi}]  " + "  ".join(d.upper() for d in DIRS),
            font=small, fill=(245, 232, 200, 255))
    y += 24
    for j, d in enumerate(DIRS):
        im = Image.open(f"{OUT}/frames/{name}/{anim}8/{name}_{anim}_{d}_{fi}.png") \
            .convert("RGBA").resize((cell_w - 8, cell_h - 12), Image.LANCZOS)
        x = 8 + j * cell_w
        dr.rectangle([x, y, x + cell_w - 8, y + cell_h - 12], outline=(70, 64, 105, 255))
        prev.alpha_composite(im, (x, y))
        dr.text((x + 6, y + 4), d.upper(), font=small, fill=(200, 195, 230, 255))
    y += cell_h
dr.text((14, y + 6), "Also built (not pictured): walk 8-dir for Banner Warden, Standard Remnant, "
        "Battlefield Brute. S = original front frames; back/profile reads are derived candidates.",
        font=small, fill=(200, 195, 230, 255))
prev.convert("RGB").save(f"{OUT}/preview_cycle4.png")
print("preview", prev.size)

# rotating-facing GIF: Maren talk + Remnant Soldier walk, dir steps every 3 frames
gif = []
for step in range(24):
    d = DIRS[(step // 3) % 8]
    canvas = Image.new("RGBA", (560, 420), BG); gd = ImageDraw.Draw(canvas)
    for k, (name, anim, lab) in enumerate((("maren", "talk", "Maren talk"),
                                           ("remnant_soldier", "walk", "Soldier walk"))):
        im = Image.open(f"{OUT}/frames/{name}/{anim}8/{name}_{anim}_{d}_{step % 6}.png") \
            .convert("RGBA").resize((256, 384), Image.LANCZOS)
        canvas.alpha_composite(im, (16 + k * 272, 28))
        gd.text((16 + k * 272, 6), f"{lab} {d.upper()}", font=small,
                fill=(245, 232, 200, 255))
    gif.append(canvas.convert("RGB"))
gif[0].save(f"{OUT}/preview_cycle4.gif", save_all=True, append_images=gif[1:],
            duration=140, loop=0)
print("gif", len(gif), "frames")
