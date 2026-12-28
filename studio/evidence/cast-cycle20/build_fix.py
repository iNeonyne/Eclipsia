#!/usr/bin/env python3
"""Cycle20 cast lane: Millow/Ford validator fix (art), enemy death
contract audit, NPC/enemy gap audit. Evidence only: no git, no
workflows/, no game/ or art/ writes (validator talk-contract fix is
in tools/studio/, separate). Candidate art; look = Neonyne;
independent QC owed (maker never self-QCs).

Millow/Ford input: cast-millow-ford-cycle18 candidate frames
(80/id: idle4 + talk6 x 8 dirs), integrated cycle19 but validator
FAIL 80/80 semi-transparent >5% (inherited master fringe 10.2/7.3%)
+ talk batch extra dirs + feet WARN (shadow to y378).
Fix, same family as cast-fix-cycle18 enemy clean():
- hard alpha: alpha >=129 -> 255, else 0 (RGB zeroed where
  transparent so filtering cannot bleed fringe colour);
- trim y>=368 (master feet end exactly at bbox bottom 368; below
  that is baked shadow/fringe only, measured all 160 frames).
  Shadow above the feet line is kept (grounding).
Body position/scale/pose unchanged. Rebuilds cast8dir atlas+tres
(2048x3840, 16 anims, same layout/order as cycle18) and split
dirhalf pages (same layout/paths as cycle19 integrator) under
candidate/{frames,atlases,split}/ for drop-in integration.

Audit (audit.json): enemy death contract for all 8 sets (core8dir +
split death anims/frames/loop/speed/durations vs manifest, death
cell semi/bbox metrics sliced from core atlas), NPC SPECS gaps
(path "" kit fallback, walk coverage by tres anims), enemy gaps
(boss phases front-only, damage overlay absent, boss cell tier).
"""
import hashlib, json, math, os, re
import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
EV = os.path.join(ROOT, "studio/evidence/cast-cycle20")
SRC = os.path.join(ROOT, "studio/evidence/cast-millow-ford-cycle18/candidate")
CAST = os.path.join(ROOT, "game/assets/characters/cast_ch1")
SPLIT = os.path.join(ROOT, "game/assets/characters/split")
W, H, GY = 256, 384, 368
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
NPC_STATES = {"idle": (4, 6.0), "talk": (6, 8.0)}
ENEMIES = ["remnant_soldier", "husk_runner", "grave_mite",
           "banner_warden", "pool_acolyte", "standard_remnant",
           "battlefield_brute", "corrupted_remnant_boss"]
SHADOW = (24, 20, 28)

def clean(im):
    a = np.asarray(im.convert("RGBA")).copy()
    keep = a[..., 3] >= 129
    keep[GY:, :] = False  # below feet line: shadow/fringe only
    a[..., 3] = np.where(keep, 255, 0)
    a[~keep] = 0
    return Image.fromarray(a, "RGBA")

def write_tres(path, exts, regions, anims):
    lines = [f'[gd_resource type="SpriteFrames" '
             f'load_steps={len(regions) + len(exts) + 1} format=3]', '']
    for eid, res in exts:
        lines.append(f'[ext_resource type="Texture2D" path="{res}" id="{eid}"]')
    lines.append('')
    for i, (eid, x, y) in enumerate(regions, 1):
        lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{i}"]',
                  f'atlas = ExtResource("{eid}")',
                  f'region = Rect2({x}, {y}, {W}, {H})', '']
    parts = []
    for name, idxs, loop, speed, durs in anims:
        frames = ", ".join(
            f'{{"duration": {d:.3f}, "texture": '
            f'SubResource("AtlasTexture_{i + 1}")}}'
            for i, d in zip(idxs, durs))
        parts.append(f'{{"frames": [{frames}], '
                     f'"loop": {str(loop).lower()}, '
                     f'"name": &"{name}", "speed": {speed:.1f}}}')
    lines += ['[resource]', 'animations = [' + ", ".join(parts) + ']']
    open(path, "w").write("\n".join(lines) + "\n")

def metrics(im):
    a = np.asarray(im.convert("RGBA")); al = a[..., 3]
    semi = int(((al > 0) & (al <= 254)).sum()); nz = int((al > 0).sum())
    return {"semi_frac": round(semi / max(1, nz), 4),
            "opaque_frac": round(int((al > 128).sum()) / (W * H), 4),
            "bbox": list(im.getbbox())}

audit = {"millow_ford": {}, "enemy_death": {}, "npc_gaps": {},
         "enemy_gaps": {}}

for set_id in ("millow_repairer", "ford_trader"):
    frames_all, anims, per_file = [], [], {}
    for state, (n, speed) in NPC_STATES.items():
        per_dir = {}
        for d in DIRS:
            per_dir[d] = []
            for i in range(n):
                src = os.path.join(SRC, "frames", set_id, state + "8",
                                   f"{set_id}_{state}_{d}_{i}.png")
                before = Image.open(src).convert("RGBA")
                fixed = clean(before)
                outd = os.path.join(EV, "candidate/frames", set_id, state + "8")
                os.makedirs(outd, exist_ok=True)
                fixed.save(os.path.join(outd, os.path.basename(src)))
                per_dir[d].append(fixed)
                per_file[f"{state}_{d}_{i}"] = {
                    "before": metrics(before), "after": metrics(fixed)}
        for d in DIRS:
            idxs = list(range(len(frames_all), len(frames_all) + n))
            frames_all += per_dir[d]
            anims.append((f"{state}_{d}", idxs, True, speed, [1.0] * n))
        # split dirhalf pages (cycle19 layout)
        regions, sanims = [], []
        os.makedirs(os.path.join(EV, "candidate/split"), exist_ok=True)
        for half in range(2):
            page = Image.new("RGBA", (n * W, 4 * H), (0, 0, 0, 0))
            for row, d in enumerate(DIRS[half * 4:(half + 1) * 4]):
                for f in range(n):
                    page.paste(per_dir[d][f], (f * W, row * H))
                    regions.append((f"{half + 1}_half{half}", f * W, row * H))
            page.save(os.path.join(
                EV, "candidate/split", f"{set_id}_{state}_dirhalf{half}.png"))
        for di, d in enumerate(DIRS):
            sanims.append((f"{state}_{d}", list(range(di * n, (di + 1) * n)),
                           True, speed, [1.0] * n))
        write_tres(os.path.join(
            EV, "candidate/split", f"{set_id}_{state}_dirhalf_spriteframes.tres"),
            [(f"{h + 1}_half{h}",
              f"res://assets/characters/split/{set_id}_{state}_dirhalf{h}.png")
             for h in range(2)], regions, sanims)
    assert len(frames_all) == 80 and len(anims) == 16
    cols = 8
    atlas = Image.new("RGBA", (cols * W, math.ceil(80 / cols) * H), (0, 0, 0, 0))
    regions = []
    for i, f in enumerate(frames_all):
        x, y = (i % cols) * W, (i // cols) * H
        atlas.paste(f, (x, y)); regions.append(("1_atlas", x, y))
    os.makedirs(os.path.join(EV, "candidate/atlases"), exist_ok=True)
    # NOT palette-quantized: FASTOCTREE quantize rewrites opaque
    # alpha 255->254 and seeds stray low alpha (measured cycle20
    # on shipped enemy atlases); RGBA paste keeps frames exact.
    atlas.save(os.path.join(
        EV, "candidate/atlases", f"{set_id}_cast8dir_atlas.png"),
        optimize=True)
    write_tres(os.path.join(
        EV, "candidate/atlases", f"{set_id}_cast8dir_spriteframes.tres"),
        [("1_atlas",
          f"res://assets/characters/cast_ch1/{set_id}_cast8dir_atlas.png")],
        regions, anims)
    semi_b = [v["before"]["semi_frac"] for v in per_file.values()]
    semi_a = [v["after"]["semi_frac"] for v in per_file.values()]
    audit["millow_ford"][set_id] = {
        "frames": len(per_file),
        "semi_frac_before": [min(semi_b), max(semi_b)],
        "semi_frac_after": [min(semi_a), max(semi_a)],
        "bbox_bottom_after": sorted({v["after"]["bbox"][3]
                                     for v in per_file.values()}),
        "opaque_frac_after": [min(v["after"]["opaque_frac"]
                                  for v in per_file.values()),
                              max(v["after"]["opaque_frac"]
                                  for v in per_file.values())],
        "atlas_px": list(atlas.size), "anims": len(anims)}

# --- enemy death contract -------------------------------------------
manifest = json.load(open(os.path.join(CAST, "manifest.json")))
def parse_tres(path):
    t = open(path).read()
    regions = [(int(x), int(y)) for x, y in re.findall(
        r'region = Rect2\((\d+), (\d+), 256, 384\)', t)]
    anims = {}
    for frames, loop, name, speed in re.findall(
            r'\{"frames": \[(.*?)\], "loop": (\w+), "name": &"([^"]+)", '
            r'"speed": ([\d.]+)\}', t):
        idx = [int(i) - 1 for i in re.findall(
            r'SubResource\("AtlasTexture_(\d+)"\)', frames)]
        durs = [float(d) for d in re.findall(r'"duration": ([\d.]+)', frames)]
        anims[name] = {"loop": loop == "true", "speed": float(speed),
                       "regions": idx, "durations": durs}
    return regions, anims

for set_id in ENEMIES:
    regions, anims = parse_tres(os.path.join(
        CAST, f"{set_id}_core8dir_spriteframes.tres"))
    atlas = Image.open(os.path.join(
        CAST, f"{set_id}_core8dir_atlas.png")).convert("RGBA")
    man = manifest["characters"][set_id]["animations"]["death"]
    death = {}
    for d in DIRS:
        a = anims.get(f"death_{d}")
        cells = [metrics(atlas.crop((regions[i][0], regions[i][1],
                                      regions[i][0] + W, regions[i][1] + H)))
                 for i in a["regions"]] if a else []
        death[d] = {"frames": len(a["regions"]) if a else 0,
                    "loop": a["loop"] if a else None,
                    "speed": a["speed"] if a else None,
                    "durations": a["durations"] if a else [],
                    "semi_frac_max": max((c["semi_frac"] for c in cells),
                                         default=None),
                    "opaque_frac_min": min((c["opaque_frac"] for c in cells),
                                           default=None),
                    "bbox_bottom": sorted({c["bbox"][3] for c in cells})}
    _, split_anims = parse_tres(os.path.join(
        SPLIT, f"{set_id}_death_dirhalf_spriteframes.tres"))
    audit["enemy_death"][set_id] = {
        "core_anims": len(anims),
        "states_x_dirs": {s: sum(1 for a in anims
                                 if a.startswith(s + "_"))
                          for s in ("idle", "walk", "attack", "hurt", "death")},
        "death": death,
        "manifest_death": {"frames": man["frames"],
                           "speed_fps": man["speed_fps"],
                           "durations": man["frame_durations"]},
        "split_death_anims": sorted(split_anims),
        "atlas_state_semi_max": {
            s: max((metrics(atlas.crop((regions[i][0], regions[i][1],
                                         regions[i][0] + W,
                                         regions[i][1] + H)))["semi_frac"]
                    for name, a in anims.items()
                    if name.startswith(s + "_") for i in a["regions"]),
                   default=None)
            for s in ("idle", "walk", "attack", "hurt", "death")},
        "contract_ok": (
            len(anims) == 40 and
            all(death[d]["frames"] == man["frames"] and
                death[d]["loop"] is False and
                death[d]["speed"] == man["speed_fps"] and
                death[d]["durations"] ==
                [float(x) for x in man["frame_durations"]]
                for d in DIRS) and
            sorted(split_anims) == sorted(f"death_{d}" for d in DIRS))}

# --- NPC / enemy gaps -------------------------------------------------
npc_src = open(os.path.join(
    ROOT, "game/scripts/world/npc_sprite_layer.gd")).read()
specs = re.findall(r'"(\w+)": \{"path": "([^"]*)"', npc_src)
# detailed rows span lines; catch those too
specs += re.findall(r'"(\w+)": \{\s*\n\s*"path": "([^"]*)"', npc_src)
seen = {}
for i, p in specs:
    seen.setdefault(i, p)
for npc_id, path in sorted(seen.items()):
    entry = {"path": path, "kit_fallback": path == ""}
    if path:
        tres = os.path.join(ROOT, "game", path.replace("res://", ""))
        entry["tres_exists"] = os.path.exists(tres)
        if entry["tres_exists"]:
            _, anims = parse_tres(tres)
            if not anims:  # detailed sets: multiline anim dicts
                names = re.findall(r'"name": &"([^"]+)"', open(tres).read())
                anims = {n: {} for n in names}
            entry["anims"] = sorted(anims)
            entry["walk_dirs"] = sorted(a[5:] for a in anims
                                        if a.startswith("walk_"))
            entry["talk_dirs"] = sorted(a[5:] for a in anims
                                        if a.startswith("talk_"))
    audit["npc_gaps"][npc_id] = entry

_, phase_anims = parse_tres(os.path.join(
    CAST, "corrupted_remnant_boss_phases_spriteframes.tres"))
audit["enemy_gaps"] = {
    "boss_phases_anims": sorted(phase_anims),
    "boss_phases_directional": any(
        re.search(r"_(s|se|e|ne|n|nw|w|sw)(_|$)", a) for a in phase_anims),
    "damage_overlay_files": sorted(
        f for f in os.listdir(CAST) if "damage" in f),
    "manifest_kinds": {k: v["kind"] for k, v in
                       manifest["characters"].items()},
}
json.dump(audit, open(os.path.join(EV, "audit.json"), "w"), indent=1)
for k, v in audit["millow_ford"].items():
    print(k, v)
for k, v in audit["enemy_death"].items():
    print(k, "contract_ok", v["contract_ok"], v["states_x_dirs"],
          "death semi_max", max(v["death"][d]["semi_frac_max"] for d in DIRS),
          "opaque_min", min(v["death"][d]["opaque_frac_min"] for d in DIRS),
          "bbox_bottom", sorted({b for d in DIRS
                                 for b in v["death"][d]["bbox_bottom"]}))
print("npc kit_fallback", [k for k, v in audit["npc_gaps"].items()
                           if v["kit_fallback"]])
print("npc walk", {k: v.get("walk_dirs") for k, v in audit["npc_gaps"].items()})
print("enemy_gaps", audit["enemy_gaps"]["boss_phases_anims"],
      audit["enemy_gaps"]["damage_overlay_files"])
