#!/usr/bin/env python3
"""Cycle-6 disjoint stretch: independent validation of cycle-5 combat
odd-sector (16-dir intermediate) atlases + SpriteFrames + preview.

Read-only on the project (elyra_hd2d_16dir/combat_cycle5 + elyra_ch1
sources). Writes only into this folder. Elyra art is REJECTED and a
remake runs in parallel (elyra-remake-v4, untouched here): this pack
validates the PIPELINE (geometry/tres/pose contract) so remake rows can
drop in 1:1; it does not approve, integrate, or finalise any art.
Candidate only. Playbooks: 05-rig-animation, 25-animation-combat-feel,
41-asset-pipeline-import-validation, 114-content-lint-data-validation.
"""
import hashlib, json, math, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.expanduser("~/workspace/Eclipsia-Godot")
C5 = os.path.join(ROOT, "assets/characters/elyra_hd2d_16dir/combat_cycle5")
CH1 = os.path.join(ROOT, "assets/characters/elyra_ch1")
CELL = (256, 384)
FEET_Y = 368
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
ODD = [("sse", 1, "s"), ("ese", 3, "se"), ("ene", 5, "e"), ("nne", 7, "ne"),
       ("nnw", 9, "n"), ("wnw", 11, "nw"), ("wsw", 13, "w"), ("ssw", 15, "sw")]
ACTIONS = {"attack_dual": (4, 14.0), "attack_sword": (4, 11.0),
           "attack_scythe": (4, 9.0), "ultimate": (6, 10.0), "hurt": (3, 10.0)}
BODY_FILE = {a: ("elyra_attack_dual_body_odd.png" if a.startswith("attack_")
                 else f"elyra_{a}_body_odd.png") for a in ACTIONS}

fails, warns, notes = [], [], []
def check(ok, msg):
    (notes if ok else fails).append(("PASS " if ok else "FAIL ") + msg)
    return ok
def warn(msg): warns.append("WARN " + msg)

def cell_arr(im, col, row):
    return np.array(im.crop((col*CELL[0], row*CELL[1],
                             (col+1)*CELL[0], (row+1)*CELL[1])))

def stats(arr):
    a = arr[:, :, 3]
    ys, xs = np.where(a >= 128)
    if len(xs) == 0:
        return dict(opaque=0)
    return dict(opaque=int(len(xs)), bbox=[int(xs.min()), int(ys.min()),
                int(xs.max()), int(ys.max())],
                cx=float(xs.mean()), cy=float(ys.mean()),
                feet_max_y=int(ys.max()),
                edge_px=int((a[0, :] >= 128).sum() + (a[-1, :] >= 128).sum()
                            + (a[:, 0] >= 128).sum() + (a[:, -1] >= 128).sum()))

def components(arr, min_px=40):
    """Alpha>=128 connected components (4-conn BFS on downsampled mask
    is lossy; do exact via iterative label propagation with numpy)."""
    mask = arr[:, :, 3] >= 128
    lab = np.zeros(mask.shape, np.int32)
    cur = 0
    # scanline union-find, exact
    parent = [0]
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for y in range(mask.shape[0]):
        row = mask[y]
        for x in np.where(row)[0]:
            left = lab[y, x-1] if x else 0
            up = lab[y-1, x] if y else 0
            if left and up and left != up:
                parent[find(left)] = find(up); lab[y, x] = find(up)
            elif left or up:
                lab[y, x] = left or up
            else:
                cur += 1; parent.append(cur); lab[y, x] = cur
    sizes = {}
    for v in lab[mask]:
        r = find(int(v)); sizes[r] = sizes.get(r, 0) + 1
    big = sorted((s for s in sizes.values() if s >= min_px), reverse=True)
    return len(big), big

# ---- 1. manifest ----
man = json.load(open(os.path.join(C5, "manifest_cycle5.json")))
check(man["cell"] == list(CELL) and man["feet_pivot"] == [128.0, 368.0],
      f"manifest cell/feet {man['cell']} {man['feet_pivot']}")
check(man["odd_dirs"] == [n for n, _, _ in ODD], "manifest odd order")
for a, (fr, fps) in ACTIONS.items():
    m = man["actions"].get(a, {})
    check(m.get("frames") == fr and m.get("fps") == fps and m.get("loop") is False,
          f"manifest {a} {m}")

# ---- 2. atlases + cells ----
report = {"actions": {}}
atlases = {}
for action, (frames, fps) in ACTIONS.items():
    for layer in ("body", "shards"):
        fn = BODY_FILE[action] if layer == "body" else f"elyra_{action}_shards_odd.png"
        path = os.path.join(C5, fn)
        if fn in atlases:  # sword/scythe body alias dual atlas
            src_action = next(a for a in ACTIONS if BODY_FILE[a] == fn
                              and "body" in report["actions"].get(a, {}))
            report["actions"].setdefault(action, {})[layer] = dict(
                report["actions"][src_action][layer], alias_of=src_action)
            notes.append(f"PASS {action} body aliases {src_action} atlas {fn}")
            continue
        ok = check(os.path.isfile(path) and os.path.getsize(path) > 0,
                   f"exists {fn}")
        if not ok:
            continue
        im = Image.open(path).convert("RGBA")
        atlases[fn] = im
        check(im.size == (CELL[0]*frames, CELL[1]*8),
              f"{fn} size {im.size} == {(CELL[0]*frames, CELL[1]*8)}")
        arr = np.array(im)
        magenta = int(((arr[:, :, 0] > 200) & (arr[:, :, 1] < 80)
                       & (arr[:, :, 2] > 200) & (arr[:, :, 3] >= 128)).sum())
        check(magenta == 0, f"{fn} magenta px = {magenta}")
        noise = int(((arr[:, :, 3] < 8) & (arr[:, :, :3].max(axis=2) > 0)).sum())
        check(noise == 0, f"{fn} transparent-RGB noise px = {noise}")
        cells, empty, edge_cells = [], 0, []
        for row, (name, sector, src) in enumerate(ODD):
            for fr in range(frames):
                s = stats(cell_arr(im, fr, row))
                s.update(dir=name, frame=fr)
                cells.append(s)
                if s["opaque"] < 500:
                    empty += 1
                if s.get("edge_px", 0) > 0:
                    edge_cells.append(f"{name}f{fr}:{s['edge_px']}")
        check(empty == 0, f"{fn} near-empty cells = {empty}/{len(cells)}")
        if edge_cells:
            warn(f"{fn} alpha touches cell edge (clip risk): {edge_cells[:12]}")
        else:
            notes.append(f"PASS {fn} no cell-edge alpha")
        report["actions"].setdefault(action, {})[layer] = {
            "file": fn, "size": list(im.size), "cells": cells,
            "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]}

# alias truth: sword/scythe body files must NOT exist as duplicates
for a in ("attack_sword", "attack_scythe"):
    check(not os.path.exists(os.path.join(C5, f"elyra_{a}_body_odd.png")),
          f"no duplicate {a} body atlas (alias dual)")

# feet baseline: body max-y per cell should sit at/near 368, never below cell
feet = [c["feet_max_y"] for a in report["actions"].values()
        for c in a["body"]["cells"]]
if max(feet) > FEET_Y + 4:
    warn(f"body feet/cloak max_y={max(feet)} exceeds pivot {FEET_Y} "
         "(source-inherited check below; remake must plant feet at 368)")
notes.append(f"INFO body feet_max_y min={min(feet)} max={max(feet)} "
             f"mean={sum(feet)/len(feet):.1f} over {len(feet)} cells")

# duplicate rows: no two odd rows byte-identical within an atlas
for fn, im in atlases.items():
    frames = im.size[0] // CELL[0]
    hashes = [hashlib.sha256(np.array(im.crop(
        (0, r*CELL[1], im.size[0], (r+1)*CELL[1]))).tobytes()).hexdigest()
        for r in range(8)]
    check(len(set(hashes)) == 8, f"{fn} 8 unique odd rows")

# frame motion: consecutive frames differ (no frozen clip)
frozen = []
for action, (frames, _) in ACTIONS.items():
    for layer in ("body", "shards"):
        fn = BODY_FILE[action] if layer == "body" else f"elyra_{action}_shards_odd.png"
        im = atlases[fn]
        for row, (name, _, _) in enumerate(ODD):
            prev = None
            for fr in range(frames):
                a = cell_arr(im, fr, row)[:, :, 3] >= 128
                if prev is not None and int((a ^ prev).sum()) < 200:
                    frozen.append(f"{action}/{layer}/{name} f{fr-1}->{fr}")
                prev = a
check(not frozen, f"frozen frame steps = {frozen[:8]}")

# ---- 3. odd vs source even: centroid shifts toward intermediate facing ----
def facing(sector):
    a = math.radians(sector * 22.5)
    return np.array([math.sin(a), math.cos(a)])  # x right, y down, 0=s
shift_rows = []
for action, (frames, _) in ACTIONS.items():
    for layer, sub in (("body", "atlas"), ("shards", "shards")):
        src = Image.open(os.path.join(
            CH1, sub, f"elyra_{action}_{layer}.png")).convert("RGBA")
        odd_im = atlases[BODY_FILE[action] if layer == "body"
                         else f"elyra_{action}_shards_odd.png"]
        for row, (name, sector, src_name) in enumerate(ODD):
            d = facing(sector) - facing(sector - 1)
            deltas = []
            for fr in range(frames):
                so = stats(cell_arr(odd_im, fr, row))
                ss = stats(cell_arr(src, fr, DIRS8.index(src_name)))
                deltas.append([so["cx"] - ss["cx"], so["cy"] - ss["cy"]])
            m = np.mean(deltas, axis=0)
            shift_rows.append((action, layer, name, float(m[0]), float(m[1]),
                               float(np.dot(m, d))))
bad = [r for r in shift_rows if r[5] <= 0]
check(not bad, f"centroid shift toward odd facing: {len(shift_rows)-len(bad)}"
               f"/{len(shift_rows)} rows positive; bad={bad[:6]}")
# shard layer must lead body (bigger shift magnitude, same action/dir)
lead_bad = []
for action in ACTIONS:
    for name, _, _ in ODD:
        b = next(r for r in shift_rows if r[:3] == (action, "body", name))
        s = next(r for r in shift_rows if r[:3] == (action, "shards", name))
        if math.hypot(s[3], s[4]) <= math.hypot(b[3], b[4]):
            lead_bad.append(f"{action}/{name}")
lead_attacks = [b for b in lead_bad if not b.startswith("hurt/")]
check(not lead_attacks,
      f"shard centroid leads body (attacks+ultimate): bad={lead_attacks}")
if any(b.startswith("hurt/") for b in lead_bad):
    warn(f"hurt shard centroid does not lead body in "
         f"{[b for b in lead_bad if b.startswith('hurt/')]} "
         "(scatter/recoil, not a swing arc; cycle5 'leads further' "
         "claim does not hold for hurt by centroid)")
report["centroid_shifts"] = [list(r) for r in shift_rows]

# shard island count on active frames (report-only: baked blades merge)
islands = {}
for action, (frames, _) in ACTIONS.items():
    im = atlases[f"elyra_{action}_shards_odd.png"]
    fr = min(2, frames - 1)
    islands[action] = {name: components(cell_arr(im, fr, row))[0]
                       for row, (name, _, _) in enumerate(ODD)}
report["shard_islands_active_frame"] = islands
notes.append(f"INFO shard islands (active frame, >=40px): {islands} "
             "(<12 = merged baked blades, inherited; remake must keep "
             "12 countable separate shards)")

# ---- 3b. inherited (source even) vs introduced (odd transform) ----
inherit = {}
for action, (frames, _) in ACTIONS.items():
    for layer, sub in (("body", "atlas"), ("shards", "shards")):
        src = Image.open(os.path.join(
            CH1, sub, f"elyra_{action}_{layer}.png")).convert("RGBA")
        sfeet, sedge = [], 0
        for row in range(8):
            for fr in range(frames):
                st = stats(cell_arr(src, fr, row))
                sfeet.append(st["feet_max_y"]); sedge += st["edge_px"]
        ocells = report["actions"][action][layer]["cells"]
        ofeet = max(c["feet_max_y"] for c in ocells)
        oedge = sum(c["edge_px"] for c in ocells)
        inherit[f"{action}/{layer}"] = dict(
            source_feet_max=max(sfeet), odd_feet_max=ofeet,
            source_edge_px=sedge, odd_edge_px=oedge)
        check(ofeet <= max(sfeet) + 4,
              f"{action}/{layer} odd feet_max {ofeet} <= source "
              f"{max(sfeet)}+4 (transform does not sink feet)")
        if oedge > sedge:
            warn(f"{action}/{layer} cell-edge alpha odd={oedge}px vs "
                 f"source={sedge}px (transform pushes art into cell "
                 "edge; remake needs margin)")
        else:
            notes.append(f"PASS {action}/{layer} edge alpha odd={oedge} "
                         f"<= source={sedge} (inherited only)")
report["inherited_vs_introduced"] = inherit

# ---- 4. SpriteFrames tres ----
def parse_tres(path):
    txt = open(path).read()
    ext = dict(re.findall(r'\[ext_resource[^]]*path="([^"]+)" id="([^"]+)"\]', txt)[::-1]
               and [(i, p) for p, i in
                    re.findall(r'\[ext_resource[^]]*path="([^"]+)" id="([^"]+)"\]', txt)])
    subs = {}
    for m in re.finditer(r'\[sub_resource type="AtlasTexture" id="([^"]+)"\]\s*'
                         r'atlas = ExtResource\("([^"]+)"\)\s*'
                         r'region = Rect2\(([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+)\)', txt):
        subs[m.group(1)] = (m.group(2), [float(m.group(i)) for i in range(3, 7)])
    anims = {}
    for m in re.finditer(r'\{"frames": \[(.*?)\],\s*"loop": (\w+),\s*'
                         r'"name": &"([^"]+)",\s*"speed": ([\d.]+)\}', txt, re.S):
        frames = re.findall(r'SubResource\("([^"]+)"\)', m.group(1))
        anims[m.group(3)] = dict(frames=frames, loop=m.group(2) == "true",
                                 speed=float(m.group(4)))
    return ext, subs, anims

for layer in ("body", "shards"):
    path = os.path.join(C5, f"elyra_combat_odd_{layer}_spriteframes.tres")
    ext, subs, anims = parse_tres(path)
    check(len(anims) == 40, f"{layer} tres anims = {len(anims)} (want 40)")
    for eid, p in ext.items():
        rel = p.replace("res://", "")
        check(os.path.isfile(os.path.join(ROOT, rel)),
              f"{layer} tres ext exists {p}")
    want = {f"{a}_{n}" for a in ACTIONS for n, _, _ in ODD}
    check(set(anims) == want,
          f"{layer} tres anim names exact; missing={sorted(want-set(anims))} "
          f"extra={sorted(set(anims)-want)}")
    bad = []
    for name, an in anims.items():
        action = name.rsplit("_", 1)[0]
        odd = name.rsplit("_", 1)[1]
        frames, fps = ACTIONS[action]
        if len(an["frames"]) != frames or an["speed"] != fps or an["loop"]:
            bad.append(f"{name} n={len(an['frames'])} fps={an['speed']} loop={an['loop']}")
        row = [n for n, _, _ in ODD].index(odd)
        for fr, sid in enumerate(an["frames"]):
            if sid not in subs:
                bad.append(f"{name} missing sub {sid}"); continue
            eid, region = subs[sid]
            want_region = [fr*CELL[0], row*CELL[1], CELL[0], CELL[1]]
            if region != want_region:
                bad.append(f"{name} f{fr} region {region} != {want_region}")
            want_file = (BODY_FILE[action] if layer == "body"
                         else f"elyra_{action}_shards_odd.png")
            if not ext.get(eid, "").endswith("/" + want_file):
                bad.append(f"{name} f{fr} atlas {ext.get(eid)} != {want_file}")
    check(not bad, f"{layer} tres frame/region/atlas mapping; bad={bad[:8]}")
    report[f"tres_{layer}"] = {"anims": len(anims), "ext": ext}

# ---- 5. preview: all 5 actions x 8 odd dirs, active frame, dark+light ----
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

CW, CH, LAB = 192, 288, 26
sheet = Image.new("RGB", (CW*8, (CH+LAB)*5*2 + 44), (24, 24, 32))
d = ImageDraw.Draw(sheet)
d.text((10, 8), "Elyra combat ODD sectors (cycle5 art, REJECTED - pipeline "
       "preview only)  active frame, body+shards, feet y=368",
       fill=(255, 220, 130), font=font(20))
for half, bg in enumerate([(28, 28, 40), (225, 222, 214)]):
    for ai, (action, (frames, fps)) in enumerate(ACTIONS.items()):
        y0 = 44 + (half*5 + ai) * (CH + LAB)
        d.rectangle([0, y0, sheet.size[0], y0+CH+LAB], fill=bg)
        fr = min(2, frames - 1)
        body = atlases[BODY_FILE[action]]
        shards = atlases[f"elyra_{action}_shards_odd.png"]
        for row, (name, sector, _) in enumerate(ODD):
            comp = Image.new("RGBA", CELL, (0, 0, 0, 0))
            comp.alpha_composite(body.crop((fr*CELL[0], row*CELL[1],
                                            (fr+1)*CELL[0], (row+1)*CELL[1])))
            comp.alpha_composite(shards.crop((fr*CELL[0], row*CELL[1],
                                              (fr+1)*CELL[0], (row+1)*CELL[1])))
            comp = comp.resize((CW, CH), Image.LANCZOS)
            sheet.paste(comp, (row*CW, y0), comp)
            fy = y0 + int(FEET_Y * CH / CELL[1])
            d.line([row*CW, fy, row*CW+CW, fy], fill=(255, 80, 80), width=1)
            tc = (240, 240, 240) if half == 0 else (30, 30, 30)
            d.text((row*CW+6, y0+CH+4), f"{action} {name} f{fr}",
                   fill=tc, font=font(15))
sheet.save(os.path.join(HERE, "preview_cycle6_combat_odd.png"))
sheet.convert("RGB").save(os.path.join(HERE, "preview_cycle6_combat_odd.jpg"),
                          quality=88)

# gif: sse + ese, all actions sequential (dual/sword/scythe/ult/hurt)
gif_frames = []
for action, (frames, fps) in ACTIONS.items():
    body, shards = atlases[BODY_FILE[action]], atlases[f"elyra_{action}_shards_odd.png"]
    for fr in range(frames):
        canvas = Image.new("RGB", (CW*2, CH+LAB), (28, 28, 40))
        dd = ImageDraw.Draw(canvas)
        for i, row in enumerate((0, 1)):  # sse, ese
            comp = Image.new("RGBA", CELL, (0, 0, 0, 0))
            comp.alpha_composite(body.crop((fr*CELL[0], row*CELL[1],
                                            (fr+1)*CELL[0], (row+1)*CELL[1])))
            comp.alpha_composite(shards.crop((fr*CELL[0], row*CELL[1],
                                              (fr+1)*CELL[0], (row+1)*CELL[1])))
            comp = comp.resize((CW, CH), Image.LANCZOS)
            canvas.paste(comp, (i*CW, 0), comp)
        dd.text((6, CH+4), f"{action} sse|ese f{fr}", fill=(240, 240, 240),
                font=font(15))
        gif_frames.append(canvas)
gif_frames[0].save(os.path.join(HERE, "preview_cycle6_combat_odd.gif"),
                   save_all=True, append_images=gif_frames[1:],
                   duration=140, loop=0)
notes.append(f"PASS preview sheet {sheet.size} + gif {len(gif_frames)} frames")

report.update(fails=fails, warns=warns, notes=notes)
json.dump(report, open(os.path.join(HERE, "validation_cycle6.json"), "w"),
          indent=1)
print("\n".join(notes + warns + fails))
print(f"\nRESULT: {'FAIL' if fails else 'PASS'} "
      f"({len(notes)} pass/info, {len(warns)} warn, {len(fails)} fail)")
sys.exit(1 if fails else 0)
