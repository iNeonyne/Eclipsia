#!/usr/bin/env python3
"""Cycle19 cast integration prep (maker lane).

Places cycle18 candidates at their game asset paths:
- Millow/Ford cast8dir atlas+tres -> game/assets/characters/cast_ch1/
  plus idle/talk split dirhalf pages -> .../split/ (shipping path;
  whole cast8dir pages are export-excluded, cycle18 residency).
- Enemy fix (pool_acolyte, standard_remnant, battlefield_brute,
  corrupted_remnant_boss attack/hurt/death 8-dir frames):
  split dirhalf pages per state, and core8dir atlas+tres rebuilt
  full 5-state (idle/walk cells sliced from the existing core
  atlas, attack/hurt/death from the fixed frames; 16-col pack,
  256-colour FASTOCTREE palette, manifest speeds/durations).
- .import sidecars for new PNGs (params copied from an existing
  cast import; uid derived deterministically, uniqueness checked
  by caller). Existing core atlas .import files are kept (same
  res:// path; Godot reimports on content change).
Deterministic. No git/push. Candidate art; look = Neonyne.
"""
import hashlib, json, os, re, shutil
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
GAME = os.path.join(ROOT, "game")
CAST = os.path.join(GAME, "assets/characters/cast_ch1")
SPLIT = os.path.join(GAME, "assets/characters/split")
MF = os.path.join(ROOT, "studio/evidence/cast-millow-ford-cycle18/candidate")
EF = os.path.join(ROOT, "studio/evidence/cast-fix-cycle18/candidate")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
W, H = 256, 384
NPC = {"millow_repairer": 325, "ford_trader": 313}
ENEMY = ["pool_acolyte", "standard_remnant",
         "battlefield_brute", "corrupted_remnant_boss"]
# state -> (frames/dir, speed, loop); durations from manifest
ENEMY_STATES = {"attack": (7, 10.0, False), "hurt": (2, 12.0, False),
                "death": (5, 7.0, False)}
NPC_STATES = {"idle": (4, 6.0, True), "talk": (6, 8.0, True)}
manifest = json.load(open(os.path.join(CAST, "manifest.json")))
placed = []

def uid_for(res_path):
    # Godot uid:// charset (base36-ish, lowercase+digits here);
    # deterministic from path, 13 chars like existing imports.
    h = int(hashlib.sha256(res_path.encode()).hexdigest(), 16)
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    out = ""
    for _ in range(13):
        out += chars[h % 36]; h //= 36
    return "uid://" + out

IMPORT_TMPL = None
def write_import(png_path):
    global IMPORT_TMPL
    if os.path.exists(png_path + ".import"):
        return
    if IMPORT_TMPL is None:
        IMPORT_TMPL = open(os.path.join(
            CAST, "alba_cast8dir_atlas.png.import")).read()
    res = "res://" + os.path.relpath(png_path, GAME)
    digest = hashlib.md5(res.encode()).hexdigest()
    dest = f"res://.godot/imported/{os.path.basename(png_path)}-{digest}.ctex"
    txt = IMPORT_TMPL
    txt = re.sub(r'uid="[^"]+"', f'uid="{uid_for(res)}"', txt)
    txt = re.sub(r'path="[^"]+"', f'path="{dest}"', txt, count=1)
    txt = re.sub(r'source_file="[^"]+"', f'source_file="{res}"', txt)
    txt = re.sub(r'dest_files=\["[^"]+"\]', f'dest_files=["{dest}"]', txt)
    open(png_path + ".import", "w").write(txt)
    placed.append(png_path + ".import")

def write_tres(path, exts, regions, anims):
    """exts: [(id, res_path)]; regions: [(ext_id, x, y)];
    anims: [(name, [region_idx0], loop, speed, [durations])]"""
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
    placed.append(path)

def split_pages(set_id, state, frame_path, n, speed, loop, durs):
    """dirhalf0 = s,se,e,ne rows; dirhalf1 = n,nw,w,sw (page_split rule)."""
    regions, anims = [], []
    for half in range(2):
        page = Image.new("RGBA", (n * W, 4 * H), (0, 0, 0, 0))
        for row, d in enumerate(DIRS[half * 4:(half + 1) * 4]):
            for f in range(n):
                im = Image.open(frame_path(d, f)).convert("RGBA")
                assert im.size == (W, H), (set_id, state, d, f, im.size)
                page.paste(im, (f * W, row * H))  # paste, not composite:
                # semi fringe must stay pixel-identical
                regions.append((f"{half + 1}_half{half}", f * W, row * H))
        out = os.path.join(SPLIT, f"{set_id}_{state}_dirhalf{half}.png")
        page.save(out); placed.append(out); write_import(out)
    for di, d in enumerate(DIRS):
        anims.append((f"{state}_{d}",
                      list(range(di * n, (di + 1) * n)), loop, speed, durs))
    exts = [(f"{h + 1}_half{h}",
             f"res://assets/characters/split/{set_id}_{state}_dirhalf{h}.png")
            for h in range(2)]
    write_tres(os.path.join(
        SPLIT, f"{set_id}_{state}_dirhalf_spriteframes.tres"),
        exts, regions, anims)

# --- Millow / Ford -------------------------------------------------
for set_id in NPC:
    for suffix in ("cast8dir_atlas.png", "cast8dir_spriteframes.tres"):
        src = os.path.join(MF, "atlases", f"{set_id}_{suffix}")
        dst = os.path.join(CAST, f"{set_id}_{suffix}")
        shutil.copyfile(src, dst); placed.append(dst)
    write_import(os.path.join(CAST, f"{set_id}_cast8dir_atlas.png"))
    for state, (n, speed, loop) in NPC_STATES.items():
        split_pages(set_id, state,
                    lambda d, f, s=set_id, st=state: os.path.join(
                        MF, "frames", s, st + "8",
                        f"{s}_{st}_{d}_{f}.png"),
                    n, speed, loop, [1.0] * n)

# --- Enemy fix -----------------------------------------------------
for set_id in ENEMY:
    man = manifest["characters"][set_id]["animations"]
    for state, (n, speed, loop) in ENEMY_STATES.items():
        durs = [float(x) for x in man[state]["frame_durations"]]
        assert len(durs) == n and float(man[state]["speed_fps"]) == speed
        split_pages(set_id, state,
                    lambda d, f, s=set_id, st=state: os.path.join(
                        EF, "frames", s, st + "8",
                        f"{s}_{st}_{d}_{f}.png"),
                    n, speed, loop, durs)
    # core8dir full rebuild: idle/walk from existing atlas cells
    old_atlas = Image.open(os.path.join(
        CAST, f"{set_id}_core8dir_atlas.png")).convert("RGBA")
    old_tres = open(os.path.join(
        CAST, f"{set_id}_core8dir_spriteframes.tres")).read()
    old_regions = [(int(x), int(y)) for x, y in re.findall(
        r'region = Rect2\((\d+), (\d+), 256, 384\)', old_tres)]
    # Idempotent rerun: full atlas already has 192 regions,
    # first 80 are idle/walk in the same sequential order.
    assert len(old_regions) in (80, 192), (set_id, len(old_regions))
    cells = [old_atlas.crop((x, y, x + W, y + H))
             for x, y in old_regions[:80]]
    anims, idx = [], 0
    for state, n, speed, loop in (("idle", 4, 6.0, True),
                                  ("walk", 6, 9.0, True)):
        for d in DIRS:
            anims.append((f"{state}_{d}", list(range(idx, idx + n)),
                          loop, speed, [1.0] * n)); idx += n
    for state, (n, speed, loop) in ENEMY_STATES.items():
        durs = [float(x) for x in man[state]["frame_durations"]]
        for d in DIRS:
            for f in range(n):
                cells.append(Image.open(os.path.join(
                    EF, "frames", set_id, state + "8",
                    f"{set_id}_{state}_{d}_{f}.png")).convert("RGBA"))
            anims.append((f"{state}_{d}", list(range(idx, idx + n)),
                          loop, speed, durs)); idx += n
    assert len(cells) == 192 and len(anims) == 40
    atlas = Image.new("RGBA", (16 * W, 12 * H), (0, 0, 0, 0))
    regions = []
    for i, cell in enumerate(cells):
        x, y = (i % 16) * W, (i // 16) * H
        atlas.paste(cell, (x, y)); regions.append(("1_atlas", x, y))
    out_png = os.path.join(CAST, f"{set_id}_core8dir_atlas.png")
    atlas.quantize(colors=256, method=Image.FASTOCTREE).save(out_png)
    placed.append(out_png)
    write_tres(os.path.join(CAST, f"{set_id}_core8dir_spriteframes.tres"),
               [("1_atlas",
                 f"res://assets/characters/cast_ch1/{set_id}_core8dir_atlas.png")],
               regions, anims)

# --- manifest: cycle19 record (characters + integration note) -----
for set_id, fig in NPC.items():
    manifest["characters"][set_id] = {
        "label": "Millow Repairer" if set_id == "millow_repairer"
                 else "Travelling Trader (Ford)",
        "kind": "cast", "figure_px": fig,
        "animations": {
            "idle": {"frames": 4, "speed_fps": 6.0,
                     "frame_durations": [1, 1, 1, 1]},
            "talk": {"frames": 6, "speed_fps": 8.0,
                     "frame_durations": [1, 1, 1, 1, 1, 1]}},
        "cycle19": "cast8dir candidate integrated prep "
                   "(cast-millow-ford-cycle18); look NOT RUN"}
manifest["cycle19"] = {
    "cast_integrate_prep": {
        "npc_cast8dir": list(NPC),
        "enemy_full_core8dir": ENEMY,
        "enemy_states_added": list(ENEMY_STATES),
        "split_pages": "idle/talk (npc), attack/hurt/death (enemy) "
                       "dirhalf pages in assets/characters/split/",
        "source": ["studio/evidence/cast-millow-ford-cycle18",
                   "studio/evidence/cast-fix-cycle18"],
        "look_device_playtest": "NOT RUN"}}
json.dump(manifest, open(os.path.join(CAST, "manifest.json"), "w"),
          indent=2)
placed.append(os.path.join(CAST, "manifest.json"))

print(f"placed {len(placed)} files")
for p in sorted(placed):
    print(os.path.relpath(p, ROOT), os.path.getsize(p))
