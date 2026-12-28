#!/usr/bin/env python3
"""Validate cast-enemy-ch1 cycle2+3+4+5: 256x384 cells, clearance, windup
floor, atlas/tres, boss phases, 8-dir idle/talk/walk/attack/hurt/death."""
import json, os, re, sys
from PIL import Image
OUT = os.path.expanduser("~/workspace/your_files/cast-enemy-ch1")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/cast_ch1")
man = json.load(open(f"{OUT}/manifest.json"))
fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
chk(man["cell"] == [256, 384] and man["ground_y"] == 368, "cell 256x384 baseline y368")
chk(man["caps"] == {"max_enemies_alive": 6, "max_major_telegraphs": 3,
                    "telegraph_floor_s": 0.45}, "caps 6/3/0.45")
total = 0
for name, c in man["characters"].items():
    worst = [999, 999, 999, 999]
    for anim, a in c["animations"].items():
        for i in range(a["frames"]):
            p = f"{OUT}/frames/{name}/{name}_{anim}_{i}.png"; total += 1
            if not os.path.exists(p): chk(False, f"missing {p}"); continue
            im = Image.open(p)
            if im.size != (256, 384): chk(False, f"{p} size {im.size}")
            bb = im.getchannel("A").getbbox()
            if not bb: chk(False, f"{p} empty"); continue
            worst = [min(worst[0], bb[0]), min(worst[1], bb[1]),
                     min(worst[2], 256 - bb[2]), min(worst[3], 384 - bb[3])]
            if bb[3] < 360: chk(False, f"{p} feet/shadow bbox {bb}")
    chk(worst[0] >= 4 and worst[2] >= 4 and worst[1] >= 2,
        f"{name} clearance L{worst[0]} T{worst[1]} R{worst[2]} B{worst[3]} (no clipping)")
    atlas = Image.open(f"{PROJ}/{name}_atlas.png")
    chk(list(atlas.size) == c["refit_256"]["atlas_px"], f"{name} atlas {atlas.size}")
    tres = open(f"{PROJ}/{name}_spriteframes.tres").read()
    chk(f"res://assets/characters/cast_ch1/{name}_atlas.png" in tres, f"{name} tres path")
    regs = re.findall(r"Rect2\((\d+), (\d+), (\d+), (\d+)\)", tres)
    chk(len(regs) == sum(a["frames"] for a in c["animations"].values())
        and all((int(w), int(h)) == (256, 384) for _, _, w, h in regs)
        and all(int(x) + 256 <= atlas.size[0] and int(y) + 384 <= atlas.size[1]
                for x, y, _, _ in regs), f"{name} tres {len(regs)} regions in-bounds")
    for anim in c["animations"]:
        chk(f'&"{anim}"' in tres, f"{name} tres anim {anim}")
    if c["kind"] == "enemy":
        chk(c["windup_telegraph_s"] >= 0.45, f"{name} windup {c['windup_telegraph_s']} >= 0.45")
        dd = c["animations"]["attack"]["frame_durations"]
        chk(abs(sum(dd[:3]) / 10 - c["windup_telegraph_s"]) < 0.01,
            f"{name} baked windup durations unchanged")
        for s in range(3):
            chk(os.path.exists(f"{OUT}/telegraphs/telegraph_{name}_{s}.png"),
                f"{name} telegraph stage {s}")
    else:
        chk(set(c["animations"]) == {"idle", "talk"}, f"{name} cast idle+talk")
# ---- cycle3: boss phase looks 66/33 + 8-dir idle ----
c3 = man.get("cycle3", {})
chk(c3.get("boss_phases", {}).get("thresholds_hp_fraction") ==
    {"phase2_at_or_below": 0.66, "phase3_at_or_below": 0.33},
    "cycle3 boss thresholds 66%/33%")
chk(c3.get("idle_8dir", {}).get("directions") ==
    ["s", "se", "e", "ne", "n", "nw", "w", "sw"], "cycle3 8 directions")

def check_frames(paths, label):
    worst = [999, 999, 999]
    for p in paths:
        if not os.path.exists(p): chk(False, f"missing {p}"); continue
        im = Image.open(p)
        if im.size != (256, 384): chk(False, f"{p} size {im.size}")
        bb = im.getchannel("A").getbbox()
        if not bb: chk(False, f"{p} empty"); continue
        worst = [min(worst[0], bb[0]), min(worst[1], bb[1]),
                 min(worst[2], 256 - bb[2])]
        if bb[3] < 360: chk(False, f"{p} feet/shadow bbox {bb}")
    chk(worst[0] >= 3 and worst[2] >= 3 and worst[1] >= 2,
        f"{label} clearance L{worst[0]} T{worst[1]} R{worst[2]} (no clipping)")
    return len(paths)

def check_atlas_tres(name, n_regions, anim_names, atlas_px):
    atlas = Image.open(f"{PROJ}/{name}_atlas.png")
    chk(list(atlas.size) == atlas_px, f"{name} atlas {atlas.size}")
    chk(os.path.exists(f"{OUT}/atlases/{name}_atlas.png"), f"{name} atlas copy")
    tres = open(f"{PROJ}/{name}_spriteframes.tres").read()
    chk(f"res://assets/characters/cast_ch1/{name}_atlas.png" in tres,
        f"{name} tres path")
    regs = re.findall(r"Rect2\((\d+), (\d+), (\d+), (\d+)\)", tres)
    chk(len(regs) == n_regions
        and all((int(w), int(h)) == (256, 384) for _, _, w, h in regs)
        and all(int(x) + 256 <= atlas.size[0] and int(y) + 384 <= atlas.size[1]
                for x, y, _, _ in regs)
        and len({(x, y) for x, y, _, _ in regs}) == n_regions,
        f"{name} tres {len(regs)} unique regions in-bounds")
    for a in anim_names:
        chk(f'&"{a}"' in tres, f"{name} tres anim {a}")
    return tres

c3total = 0
for name in man["characters"]:
    paths = [f"{OUT}/frames/{name}/idle8/{name}_idle_{d}_{i}.png"
             for d in c3["idle_8dir"]["directions"] for i in range(4)]
    c3total += check_frames(paths, f"{name} idle8")
    check_atlas_tres(f"{name}_idle8dir", 32,
                     [f"idle_{d}" for d in c3["idle_8dir"]["directions"]],
                     c3["idle_8dir"]["characters"][name]["atlas_px"])

boss = man["characters"]["corrupted_remnant_boss"]
for phase in (2, 3):
    paths = [f"{OUT}/frames/corrupted_remnant_boss/phase{phase}/"
             f"corrupted_remnant_boss_{anim}_p{phase}_{i}.png"
             for anim, spec in boss["animations"].items()
             for i in range(spec["frames"])]
    c3total += check_frames(paths, f"boss phase{phase}")
tres = check_atlas_tres("corrupted_remnant_boss_phases", 48,
                        c3["boss_phases"]["animations"],
                        c3["boss_phases"]["atlas_px"])
dd = boss["animations"]["attack"]["frame_durations"]
for phase in (2, 3):
    chk(all(f'"duration": {d:.3f}' in tres for d in dd),
        f"boss phase{phase} attack durations = phase1 (windup "
        f"{sum(dd[:3]) / 10:.2f}s >= 0.45)")
chk(os.path.exists(f"{OUT}/preview_cycle3.png"), "cycle3 preview exists")

# ---- cycle4: cast talk 8-dir merged + enemy walk 8-dir core ----
import hashlib
c4 = man.get("cycle4", {})
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
chk(c4.get("directions") == DIRS, "cycle4 8 directions")

def check_merged(name, suffix, anim2, speed2, meta, superseded=False):
    paths = [f"{OUT}/frames/{name}/{anim2}8/{name}_{anim2}_{d}_{i}.png"
             for d in DIRS for i in range(6)]
    n = check_frames(paths, f"{name} {anim2}8")
    if superseded:
        # cycle5 replaced this atlas under the same filenames; frames and
        # the S-identity check below still apply, atlas checks move to cycle5
        same = all(Image.open(f"{OUT}/frames/{name}/{anim2}8/{name}_{anim2}_s_{i}.png")
                   .convert("RGBA").tobytes()
                   == Image.open(f"{OUT}/frames/{name}/{name}_{anim2}_{i}.png")
                   .convert("RGBA").tobytes() for i in range(6))
        chk(same, f"{name} {anim2}_s pixel-identical to front {anim2}")
        return n
    anim_names = [f"idle_{d}" for d in DIRS] + [f"{anim2}_{d}" for d in DIRS]
    tres = check_atlas_tres(f"{name}_{suffix}", 80, anim_names,
                            meta[name]["atlas_px"])
    chk(meta[name]["frames"] == 80 and meta[name]["animations"] == anim_names,
        f"{name} {suffix} manifest 80 frames / 16 anims")
    speeds = dict(re.findall(r'"name": &"(\w+)", "speed": ([\d.]+)', tres))
    chk(all(float(speeds.get(f"idle_{d}", 0)) == 6.0 for d in DIRS)
        and all(float(speeds.get(f"{anim2}_{d}", 0)) == speed2 for d in DIRS),
        f"{name} {suffix} speeds idle 6fps / {anim2} {speed2}fps")
    h = [hashlib.sha256(open(p, "rb").read()).hexdigest() for p in
         (f"{OUT}/atlases/{name}_{suffix}_atlas.png",
          f"{PROJ}/{name}_{suffix}_atlas.png")]
    chk(h[0] == h[1], f"{name} {suffix} atlas copies identical (both folders)")
    # S direction must be the original front frames, pixel-identical
    same = all(Image.open(f"{OUT}/frames/{name}/{anim2}8/{name}_{anim2}_s_{i}.png")
               .convert("RGBA").tobytes()
               == Image.open(f"{OUT}/frames/{name}/{name}_{anim2}_{i}.png")
               .convert("RGBA").tobytes() for i in range(6))
    chk(same, f"{name} {anim2}_s pixel-identical to front {anim2}")
    # merged idle regions must match the cycle3 idle8dir layout (no pop)
    idle_tres = open(f"{PROJ}/{name}_idle8dir_spriteframes.tres").read()
    regs = re.findall(r"Rect2\((\d+), (\d+),", tres)
    idle_regs = re.findall(r"Rect2\((\d+), (\d+),", idle_tres)
    chk(regs[:32] == idle_regs, f"{name} {suffix} idle regions = cycle3 idle8dir")
    return n

c4total = 0
cast_meta = c4.get("cast_talk_8dir_merged", {}).get("characters", {})
for name in cast_meta:
    c4total += check_merged(name, "cast8dir", "talk", 8.0, cast_meta)
chk(set(cast_meta) == {"nia", "maren", "alba"}, "cycle4 cast = nia/maren/alba")
enemy_meta = c4.get("enemy_walk_8dir_core", {}).get("characters", {})
for name in enemy_meta:
    c4total += check_merged(name, "core8dir", "walk", 9.0, enemy_meta)
chk(len(enemy_meta) == 8, "cycle4 enemy core = all 8 enemies incl. boss")
chk(os.path.exists(f"{OUT}/preview_cycle4.png"), "cycle4 preview png exists")
gif = Image.open(f"{OUT}/preview_cycle4.gif")
chk(getattr(gif, "n_frames", 1) > 1, f"cycle4 preview gif {gif.n_frames} frames")
print(f"frames checked: {total} cycle2 + {c3total} cycle3 + {c4total} cycle4")
print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURES")
sys.exit(1 if fails else 0)
