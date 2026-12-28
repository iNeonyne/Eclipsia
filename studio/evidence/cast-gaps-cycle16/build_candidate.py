#!/usr/bin/env python3
"""Cycle16 cast gaps: audit + candidate 8-dir attack/hurt/death fill.
Evidence-only. No integration, no game/art tree writes.
Directional transform extracted verbatim from art/cast-enemy-ch1/tools/
build_cycle3.py helpers (same as cycle5 builder) so facing reads match
existing idle8/walk8. s = front frame pixel-identical; w-side mirrors.
"""
import json, math, os, re, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.expanduser("~/workspace/Eclipsia")
EV = f"{ROOT}/studio/evidence/cast-gaps-cycle16"
W, H, GY = 256, 384, 368
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
ENEMIES = ["remnant_soldier", "husk_runner", "grave_mite", "banner_warden",
           "pool_acolyte", "standard_remnant", "battlefield_brute",
           "corrupted_remnant_boss"]
CORE = [("idle", 4, 6.0, True), ("walk", 6, 9.0, True),
        ("attack", 7, 10.0, False), ("hurt", 2, 12.0, False),
        ("death", 5, 7.0, False)]

# verbatim helpers from build_cycle3.py (arr..directional)
_src = open(f"{ROOT}/art/cast-enemy-ch1/tools/build_cycle3.py").read()
exec(_src.split("# ---------- helpers ----------")[1]
     .split("# ---------- boss phases ----------")[0])

man = json.load(open(f"{ROOT}/game/assets/characters/cast_ch1/manifest.json"))

def tres_anims(path):
    t = open(path).read()
    return sorted(set(re.findall(r'"name": &"([^"]+)"', t)))

audit = {"enemies": {}, "npc_no_sprite": {}}
for name in ENEMIES:
    core = tres_anims(f"{ROOT}/game/assets/characters/cast_ch1/{name}_core8dir_spriteframes.tres")
    front = tres_anims(f"{ROOT}/game/assets/characters/cast_ch1/{name}_spriteframes.tres")
    states8 = {s: [d for d in DIRS if f"{s}_{d}" in core] for s, *_ in CORE}
    frame_dirs = {}
    for s, n, *_ in CORE:
        d = f"{ROOT}/art/cast-enemy-ch1/frames/{name}/{s}8"
        frame_dirs[s] = len(os.listdir(d)) if os.path.isdir(d) else 0
    audit["enemies"][name] = {
        "core8dir_anims": len(core), "front_anims": front,
        "states_8dir": {s: len(v) for s, v in states8.items()},
        "missing_8dir_states": [s for s, v in states8.items() if len(v) < 8],
        "frame_dir_counts": frame_dirs,
        "expected_frame_dir_counts": {s: n * 8 for s, n, *_ in CORE},
        "windup_telegraph_s": man["characters"][name]["windup_telegraph_s"],
        "body_px": man["characters"][name]["body_px"]}

# NPC kit fallback: parse SPECS paths from npc_sprite_layer.gd
layer = open(f"{ROOT}/game/scripts/world/npc_sprite_layer.gd").read()
for nid in ["alba", "nia", "maren", "millow_repairer", "ford_trader",
            "villager_woman", "villager_man", "villager_child"]:
    m = re.search(rf'"{nid}": \{{"path": "([^"]*)"', layer)
    audit["npc_no_sprite"][nid] = {"spriteframes_path": m.group(1) if m else None,
                                   "kit_fallback": bool(m and m.group(1) == "")}

missing = [n for n, a in audit["enemies"].items() if a["missing_8dir_states"]]
print("missing-8dir enemy sets:", missing)
assert missing == ["pool_acolyte", "standard_remnant", "battlefield_brute",
                   "corrupted_remnant_boss"], missing

# --- candidate fill for the 4 missing sets (evidence only) ---
cand = {}
for name in missing:
    frames_all, anims = [], []  # full merged core: existing idle/walk + new
    for anim, n, speed, loop in CORE:
        durs = man["characters"][name]["animations"][anim]["frame_durations"]
        assert len(durs) == n
        for d in DIRS:
            idxs = []
            for i in range(n):
                if anim in ("idle", "walk"):
                    p = f"{ROOT}/art/cast-enemy-ch1/frames/{name}/{anim}8/{name}_{anim}_{d}_{i}.png"
                    im = Image.open(p).convert("RGBA")
                else:
                    src = Image.open(f"{ROOT}/art/cast-enemy-ch1/frames/{name}/{name}_{anim}_{i}.png").convert("RGBA")
                    im = directional(src, d)
                    outd = f"{EV}/candidate/frames/{name}/{anim}8"
                    os.makedirs(outd, exist_ok=True)
                    im.save(f"{outd}/{name}_{anim}_{d}_{i}.png")
                assert im.size == (W, H), (name, anim, d, i, im.size)
                idxs.append(len(frames_all)); frames_all.append(im)
            anims.append((f"{anim}_{d}", idxs, loop, speed, list(durs)))
    assert len(frames_all) == 192 and len(anims) == 40
    # s-dir pixel-identity check vs front masters
    s_ident = all(
        hashlib.sha256(open(f"{EV}/candidate/frames/{name}/{a}8/{name}_{a}_s_{i}.png", "rb").read()).hexdigest()
        == hashlib.sha256(open(f"{ROOT}/art/cast-enemy-ch1/frames/{name}/{name}_{a}_{i}.png", "rb").read()).hexdigest()
        or np.array_equal(np.asarray(Image.open(f"{EV}/candidate/frames/{name}/{a}8/{name}_{a}_s_{i}.png")),
                          np.asarray(Image.open(f"{ROOT}/art/cast-enemy-ch1/frames/{name}/{name}_{a}_{i}.png")))
        for a, n in (("attack", 7), ("hurt", 2), ("death", 5)) for i in range(n))
    cols = 16; rows = math.ceil(len(frames_all) / cols)
    atlas = Image.new("RGBA", (cols * W, rows * H), (0, 0, 0, 0))
    regions = []
    for i, f in enumerate(frames_all):
        x, y = (i % cols) * W, (i // cols) * H
        atlas.alpha_composite(f, (x, y)); regions.append((x, y))
    os.makedirs(f"{EV}/candidate/atlases", exist_ok=True)
    atlas.quantize(colors=256, method=Image.FASTOCTREE).save(
        f"{EV}/candidate/atlases/{name}_core8dir_atlas.png")
    # tres with INTEGRATION path (integrator copies atlas+tres together)
    lines = [f'[gd_resource type="SpriteFrames" load_steps={len(regions)+2} format=3]', '',
             f'[ext_resource type="Texture2D" path="res://assets/characters/cast_ch1/{name}_core8dir_atlas.png" id="1_atlas"]', '']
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
    open(f"{EV}/candidate/atlases/{name}_core8dir_spriteframes.tres", "w").write("\n".join(lines))
    cand[name] = {"new_frames": 112, "merged_frames": 192, "anims": 40,
                  "atlas_px": list(atlas.size), "s_dir_pixel_identical": bool(s_ident),
                  "windup_telegraph_s": audit["enemies"][name]["windup_telegraph_s"]}
    print(name, cand[name])

# contact sheet: attack frame 3 (strike) + hurt0 + death2, all dirs, 4 sets
sheet = Image.new("RGBA", (8 * 128, 4 * 3 * 192 + 80), (24, 24, 32, 255))
dr = ImageDraw.Draw(sheet)
y = 0
for name in missing:
    dr.text((6, y + 2), name, fill=(255, 255, 255, 255)); y += 20
    for anim, fi in (("attack", 3), ("hurt", 0), ("death", 2)):
        for j, d in enumerate(DIRS):
            im = Image.open(f"{EV}/candidate/frames/{name}/{anim}8/{name}_{anim}_{d}_{fi}.png").resize((128, 192))
            sheet.alpha_composite(im, (j * 128, y))
            dr.text((j * 128 + 4, y + 2), f"{anim}_{d}", fill=(255, 220, 150, 255))
        y += 192
sheet.convert("RGB").save(f"{EV}/candidate/contact_sheet.png")

audit["candidate"] = cand
json.dump(audit, open(f"{EV}/audit.json", "w"), indent=1)
print("wrote audit.json + candidate/")
