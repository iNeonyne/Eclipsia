#!/usr/bin/env python3
"""Cycle5: enemy attack/hurt/death 8-dir merged into core (candidate).

Disjoint scope: ~/workspace/your_files/cast-enemy-ch1 +
Eclipsia-Godot/assets/characters/cast_ch1 only. Cast cast8dir and all
cycle2/cycle3 atlases untouched. The cycle4 enemy core8dir atlas/tres is
replaced (same filenames, one SpriteFrames per enemy) with the full core:

  enemy (all 8 incl. boss): <name>_core8dir_atlas.png/.tres
      idle_<dir>   4f @6fps  loop      (cycle3 idle8 masters, reused as-is)
      walk_<dir>   6f @9fps  loop      (cycle4 walk8 masters, reused as-is)
      attack_<dir> 7f @10fps no loop   (new, frames/<name>/attack8/)
      hurt_<dir>   2f @12fps no loop   (new, frames/<name>/hurt8/)
      death_<dir>  5f @7fps  no loop   (new, frames/<name>/death8/)
      dirs s/se/e/ne/n/nw/w/sw; 192 frames, 40 animations.
      Attack frame durations are the cycle2 baked durations verbatim in
      every direction, so the windup telegraph time (0.45-0.90s, floor
      0.45s) is identical facing any way. Hurt/death durations verbatim too.

Atlas 4096x4608 (16 cols x 12 rows) instead of cycle4's 8-col strip:
192 frames at 8 cols would be 2048x9216, over the 8192 max texture size
of older Android GPUs; 16 cols keeps both axes <=4608. Regions live in
the .tres, so the repack is invisible to the integrator. 256-colour
palette PNG; frames stay lossless masters.

Directional transform imported verbatim from build_cycle3.py (prefix
exec) so combat facing reads match idle/walk exactly; s = original front
frames pixel-identical; sw/w/nw exact mirrors of se/e/ne. Derived
candidate art, not hand-drawn back/profile views; mirrored dirs flip
held props (banner/shield) and the attack arc/telegraph marker baked
into the sprite. Boss core8dir is the phase-1 look; phase2/3 remains
front-facing in the cycle3 phases atlas (known gap).
"""
import json, math, os, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/cast_ch1")
W, H, GY = 256, 384, 368
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
man = json.load(open(f"{OUT}/manifest.json"))
ENEMIES = [n for n, c in man["characters"].items() if c["kind"] == "enemy"]
# anim -> (frames, speed, loop) ; durations come from the manifest verbatim
CORE = [("idle", 4, 6.0, True), ("walk", 6, 9.0, True),
        ("attack", 7, 10.0, False), ("hurt", 2, 12.0, False),
        ("death", 5, 7.0, False)]

# --- directional() + helpers verbatim from cycle3 (identical facing reads) ---
_src = open(f"{OUT}/tools/build_cycle3.py").read()
exec(_src.split("# ---------- helpers ----------")[1]
     .split("# ---------- boss phases ----------")[0])

# ---------- atlas / tres (same contract as cycle3/4, 16 cols) ----------
def pack(frames, cols=16):
    rows = math.ceil(len(frames) / cols)
    atlas = Image.new("RGBA", (cols * W, rows * H), (0, 0, 0, 0))
    regions = []
    for i, f in enumerate(frames):
        x, y = (i % cols) * W, (i // cols) * H
        atlas.alpha_composite(f, (x, y)); regions.append((x, y))
    return atlas, regions

def save_atlas(atlas, name):
    pal = atlas.quantize(colors=256, method=Image.FASTOCTREE)
    pal.save(f"{OUT}/atlases/{name}_atlas.png")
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

def existing_set(name, anim, n_frames, speed, loop, durs):
    """Cycle3 idle8 / cycle4 walk8 masters, reused byte-for-byte."""
    frames, anims = [], []
    for d in DIRS:
        idxs = []
        for i in range(n_frames):
            p = f"{OUT}/frames/{name}/{anim}8/{name}_{anim}_{d}_{i}.png"
            idxs.append(len(frames)); frames.append(Image.open(p).convert("RGBA"))
        anims.append((f"{anim}_{d}", idxs, loop, speed, list(durs)))
    return frames, anims

def directional_set(name, anim, n_frames, speed, loop, durs):
    """New 8-dir set for `anim` from the front-facing cycle2 frames."""
    os.makedirs(f"{OUT}/frames/{name}/{anim}8", exist_ok=True)
    per_dir = {d: [] for d in DIRS}
    for i in range(n_frames):
        src = Image.open(f"{OUT}/frames/{name}/{name}_{anim}_{i}.png").convert("RGBA")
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
        anims.append((f"{anim}_{d}", idxs, loop, speed, list(durs)))
    return frames, anims

meta = {}
for name in ENEMIES:
    spec = man["characters"][name]["animations"]
    frames, anims = [], []
    for anim, n, speed, loop in CORE:
        durs = spec[anim]["frame_durations"]
        assert len(durs) == n and spec[anim]["speed_fps"] == speed, (name, anim)
        if anim in ("idle", "walk"):
            f2, a2 = existing_set(name, anim, n, speed, loop, durs)
        else:
            f2, a2 = directional_set(name, anim, n, speed, loop, durs)
        base = len(frames)
        frames += f2
        anims += [(a, [i + base for i in idx], lp, sp, du)
                  for a, idx, lp, sp, du in a2]
    assert len(frames) == 192 and len(anims) == 40, (name, len(frames), len(anims))
    atlas, regions = pack(frames)
    save_atlas(atlas, f"{name}_core8dir")
    save_tres(f"{name}_core8dir", anims, regions)
    meta[name] = {"atlas_px": list(atlas.size), "frames": len(frames),
                  "animations": [a[0] for a in anims],
                  "windup_telegraph_s": man["characters"][name]["windup_telegraph_s"]}
    print(name, "core8dir idle+walk+attack+hurt+death", atlas.size, len(frames), "frames")

# ---------- manifest ----------
man["cycle5"] = {
    "directions": DIRS,
    "method": "directional transform verbatim from build_cycle3.py; "
              "se/e squash+lean+side-shade, ne/n back-graded, sw/w/nw mirrored, "
              "s = original front frames pixel-identical; cycle3 idle8 and "
              "cycle4 walk8 masters reused as-is inside the merged atlas",
    "enemy_combat_8dir_core": {
        "characters": meta,
        "atlas_per_character": "<name>_core8dir_atlas.png (4096x4608, 16 cols, "
                               "192 frames; replaces the cycle4 2048x3840/80-frame "
                               "core under the same filenames)",
        "animations": "idle_<dir> 4f @6fps loop + walk_<dir> 6f @9fps loop + "
                      "attack_<dir> 7f @10fps + hurt_<dir> 2f @12fps + "
                      "death_<dir> 5f @7fps (attack/hurt/death no loop), "
                      "40 animations per enemy",
        "frames_dirs": "frames/<name>/attack8/ + hurt8/ + death8/ "
                       "(896 new frames: 8 enemies x 14 x 8 dirs)",
        "timing": "attack/hurt/death frame durations are the cycle2 baked "
                  "durations verbatim in every direction; windup telegraph "
                  "0.45-0.90s per enemy (floor 0.45s) facing any way",
        "integration": "ONE SpriteFrames per enemy for every state: play "
                       "<state>_<facing>; no atlas swap or flip needed between "
                       "locomotion and combat. Ground telegraph shapes are "
                       "unchanged (telegraphs_atlas); rotate the ground shape "
                       "to facing in code -- the marker baked into the attack "
                       "sprite rotates with the directional read only "
                       "approximately. Boss core is phase-1 look; phase2/3 "
                       "stays front-facing in the cycle3 phases atlas."},
    "honest_limit": "candidate directional reads, not hand-drawn back/profile "
                    "views; attack arc + baked telegraph marker squash/mirror "
                    "with the body; mirrored dirs flip held props "
                    "(banner/shield); death back-read is back-grading over a "
                    "falling/dissolving pose; not yet seen in-engine or on "
                    "device: NOT RUN",
}
if "cycle4" in man:
    man["cycle4"]["enemy_walk_8dir_core"]["superseded_by"] = \
        "cycle5 enemy_combat_8dir_core (same core8dir filenames, 192 frames)"
for p in (f"{OUT}/manifest.json", f"{PROJ}/manifest.json"):
    json.dump(man, open(p, "w"), indent=2)

# ---------- preview ----------
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
BG = (18, 16, 28, 255)
# attack strike frame 4 for every enemy, then hurt/death strips for 3 reads
rows = [(n, "attack", 4, f"{man['characters'][n]['label']} — attack 8-dir "
         f"[strike f4, windup {man['characters'][n]['windup_telegraph_s']:.2f}s]")
        for n in ENEMIES]
rows += [(n, anim, fi, f"{man['characters'][n]['label']} — {anim} 8-dir [f{fi}]")
         for n in ("remnant_soldier", "battlefield_brute", "corrupted_remnant_boss")
         for anim, fi in (("hurt", 0), ("death", 3))]
cell_w, cell_h = 176, 264
PW = 8 * cell_w + 16
PH = 56 + len(rows) * (cell_h + 24) + 40
prev = Image.new("RGBA", (PW, PH), BG); dr = ImageDraw.Draw(prev)
dr.text((14, 12), "Eclipsia Ch1 cycle5 — enemy attack/hurt/death 8-dir merged into core "
        "(idle+walk+attack+hurt+death, candidate)", font=font, fill=(245, 232, 200, 255))
y = 52
for name, anim, fi, label in rows:
    dr.text((14, y), f"{label}  " + "  ".join(d.upper() for d in DIRS),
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
dr.text((14, y + 6), "Hurt/death also built for the other 5 enemies (not pictured). "
        "S = original front frames; back/profile reads are derived candidates.",
        font=small, fill=(200, 195, 230, 255))
prev.convert("RGB").save(f"{OUT}/preview_cycle5.png")
print("preview", prev.size)

# rotating-facing GIF: Soldier + Boss attack cycle, dir steps every 7 frames
gif = []
for step in range(56):
    d = DIRS[(step // 7) % 8]
    canvas = Image.new("RGBA", (560, 420), BG); gd = ImageDraw.Draw(canvas)
    for k, (name, lab) in enumerate((("remnant_soldier", "Soldier attack"),
                                     ("corrupted_remnant_boss", "Boss attack"))):
        im = Image.open(f"{OUT}/frames/{name}/attack8/{name}_attack_{d}_{step % 7}.png") \
            .convert("RGBA").resize((256, 384), Image.LANCZOS)
        canvas.alpha_composite(im, (16 + k * 272, 28))
        gd.text((16 + k * 272, 6), f"{lab} {d.upper()}", font=small,
                fill=(245, 232, 200, 255))
    gif.append(canvas.convert("RGB"))
gif[0].save(f"{OUT}/preview_cycle5.gif", save_all=True, append_images=gif[1:],
            duration=130, loop=0)
print("gif", len(gif), "frames")
