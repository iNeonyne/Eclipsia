#!/usr/bin/env python3
"""Elyra cycle21 integration prep: audit + dry-run + staging packer.

READ-MOSTLY BY DESIGN (cycle21 prep lane):
  * default / --dry-run : parse game/ wiring + a candidate tree, write
    only dry-run-report.{json,md} + REPLACE-LIST.md in THIS folder.
  * --stage DIR         : pack candidate cell composites into DIR using
    game-relative paths (whole atlas page + dir-half split pages +
    SpriteFrames .tres per action) and pixel-verify every staged cell
    against its source frame. DIR must be inside this evidence folder.
  * --apply             : REFUSED unless ALL of: candidate dir is a real
    cycle21 tree (not the cycle20 proxy), --look-verdict-pass and
    --asset-go are passed (Neonyne look/identity verdict + explicit
    asset-adoption go), and --criteria-file points at a JSON with
    {"validator":"PASS","artist":"PASS","integrated":"PASS"}.
    Even then it only copies the staged file set into game/ and prints
    the code edits still owed -- it never edits .gd/.cfg/.json itself,
    because ACTION_SPEC / planner / shard-metadata changes need
    independent code QC (makers never self-QC).

Candidate layout expected (cycle20 layout, cycle21 assumed same):
  <candidate>/<state>/<dir>/elyra_<state>_<dir>_f<N>_256x384.png
  <candidate>/<state>/<dir>/elyra_<state>_<dir>_f<N>_512x768.png  (master)
  <candidate>/<state>/<dir>/layers/elyra_<state>_<dir>_f<N>_<layer>_256x384.png
  layers: body, scarf, halo, core, weapon
States map to controller actions: attack -> attack_dual; every other
state name is its own action (idle/walk/hurt/run/dash/talk/kneel/death/
ultimate/attack_sword/attack_scythe if a future candidate adds them).

Runtime model being integrated INTO (audited, not assumed):
  main_3d.gd hooks ElyraHd2dController; body = ONE AnimatedSprite3D
  billboard whose SpriteFrames are code-built by merging per-action
  dir-half split .tres (assets/characters/split/) acquired as
  elyra:<action> residency groups; whole atlas pages + baked shard
  pages + both elyra_ch1 .tres are export-excluded; shards ship as 12
  per-crystal Sprite3D nodes posed from elyra_shard_forms.json.
  Composite-first is therefore the only zero-new-layer route: candidate
  layers stay authoring evidence, the composite cell is what ships.
"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import sys

from PIL import Image, ImageChops

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]                      # studio/evidence/<lane> -> repo
GAME = REPO / "game"
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]   # page row order
HALVES = [DIRS8[:4], DIRS8[4:]]                       # dir-half split
LAYERS = ["body", "scarf", "core", "halo", "weapon"]  # builder composite order
CELL = (256, 384)
MASTER = (512, 768)
FEET_Y = 368
STATE_TO_ACTION = {"attack": "attack_dual"}
BACK_DIRS = {"n", "ne", "nw"}
MAX_PAGE = 2048


def sha256(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def mib(w, h):
    return w * h * 4 / 1048576.0


# ---------------------------------------------------------------- wiring
def parse_controller():
    src = (GAME / "scripts/hd2d/elyra_hd2d_controller.gd").read_text()
    spec = {}
    block = re.search(r"const ACTION_SPEC := \{(.*?)\n\}", src, re.S).group(1)
    for name, frames, fps, loop in re.findall(
            r'"(\w+)": \[(\d+), ([\d.]+), (true|false)\]', block):
        spec[name] = {"frames": int(frames), "fps": float(fps),
                      "loop": loop == "true"}
    def str_list(const):
        m = re.search(rf"const {const}[^=]*= \[(.*?)\]", src, re.S)
        return re.findall(r'"(\w+)"', m.group(1))
    alias = dict(re.findall(r'"(\w+:\w+)": "(\w+)"',
                            re.search(r"const PAGE_ALIAS := \{(.*?)\}",
                                      src, re.S).group(1)))
    return {"action_spec": spec,
            "resident": str_list("RESIDENT_ACTIONS"),
            "streamed": str_list("STREAMED_ACTIONS"),
            "page_alias": alias,
            "dirs8_in_src": '"s", "se", "e", "ne", "n", "nw", "w", "sw"' in src}


def parse_planner():
    src = (GAME / "scripts/world/cast_residency.gd").read_text()
    table = re.search(r"const ELYRA_ACTION_RGBA_MIB := \{(.*?)\}",
                      src, re.S).group(1)
    costs = {k: float(v) for k, v in re.findall(r'"(\w+)": ([\d.]+)', table)}
    cap = float(re.search(r"const ELYRA_CAP_RGBA_MIB := ([\d.]+)", src).group(1))
    return {"elyra_action_mib": costs, "elyra_cap_mib": cap}


def parse_shard_metadata():
    src = (GAME / "scripts/hd2d/shard_metadata.gd").read_text()
    m = re.search(r"FRAMES_PER_ACTION[^=]*= \{(.*?)\}", src, re.S)
    frames = {k: int(v) for k, v in re.findall(r'"(\w+)": (\d+)', m.group(1))} \
        if m else {}
    data = json.loads((GAME / "assets/characters/elyra_ch1"
                       / "elyra_shard_forms.json").read_text())
    return {"frames_per_action": frames, "entries": len(data),
            "shards_per_entry": sorted({len(v) for v in data.values()})}


def export_excludes():
    cfg = (GAME / "export_presets.cfg").read_text()
    m = re.search(r'exclude_filter="([^"]*)"', cfg)
    return [p.strip() for p in m.group(1).split(",")] if m else []


def png_size(p):
    with Image.open(p) as im:
        return im.size


def current_pages(actions):
    """Existing whole + split pages for the given actions (dims, hashes)."""
    out = {}
    for a in actions:
        whole = GAME / f"assets/characters/elyra_ch1/atlas/elyra_{a}_body.png"
        halves = [GAME / f"assets/characters/split/elyra_{a}_body_dirhalf{i}.png"
                  for i in (0, 1)]
        tres = GAME / (f"assets/characters/split/"
                       f"elyra_{a}_body_dirhalf_spriteframes.tres")
        out[a] = {
            "whole": {"path": str(whole.relative_to(REPO)),
                      "exists": whole.exists(),
                      "size": png_size(whole) if whole.exists() else None},
            "halves": [{"path": str(h.relative_to(REPO)),
                        "exists": h.exists(),
                        "size": png_size(h) if h.exists() else None,
                        "sha256": sha256(h) if h.exists() else None}
                       for h in halves],
            "split_tres": {"path": str(tres.relative_to(REPO)),
                           "exists": tres.exists()},
        }
    return out


# -------------------------------------------------------------- candidate
def discover_candidate(root):
    """state -> dir -> {frames:[idx], cell:{idx:path}, master:{}, layers:{}}"""
    found = {}
    if not root.is_dir():
        return found
    for state_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        state = state_dir.name
        per_dir = {}
        for d in DIRS8:
            dd = state_dir / d
            if not dd.is_dir():
                continue
            cell, master, layers = {}, {}, {}
            for f in sorted(dd.glob("*.png")):
                m = re.match(rf"elyra_{state}_{d}_f(\d+)_(256x384|512x768)\.png$",
                             f.name)
                if m:
                    (cell if m.group(2) == "256x384" else master)[int(m.group(1))] = f
            ldir = dd / "layers"
            if ldir.is_dir():
                for f in sorted(ldir.glob("*_256x384.png")):
                    m = re.match(rf"elyra_{state}_{d}_f(\d+)_(\w+)_256x384\.png$",
                                 f.name)
                    if m:
                        layers.setdefault(int(m.group(1)), {})[m.group(2)] = f
            if cell:
                per_dir[d] = {"cell": cell, "master": master, "layers": layers}
        if per_dir:
            found[state] = per_dir
    return found


def alpha_bbox_bottom_and_px(path):
    with Image.open(path) as im:
        a = im.convert("RGBA").getchannel("A")
        bbox = a.getbbox()
        hist = a.histogram()
        px = sum(hist[1:])
    return (bbox[3] if bbox else None), px


def check_candidate(found):
    """Returns (checks, per-action summary). Checks are dry-run facts,
    NOT the validator/artist verdicts (see CRITERIA.md)."""
    checks, summary = [], {}

    def add(name, ok, detail, warn=False):
        checks.append({"check": name,
                       "verdict": "PASS" if ok else ("WARN" if warn else "FAIL"),
                       "detail": detail})

    for state, per_dir in sorted(found.items()):
        action = STATE_TO_ACTION.get(state, state)
        dirs_present = sorted(per_dir, key=DIRS8.index)
        add(f"{state}: 8 dirs present", dirs_present == DIRS8,
            f"dirs={dirs_present}")
        frame_counts = {d: len(per_dir[d]["cell"]) for d in per_dir}
        uniform = len(set(frame_counts.values())) == 1
        n = frame_counts.get("s", 0)
        contiguous = all(sorted(per_dir[d]["cell"]) == list(range(n))
                         for d in per_dir)
        add(f"{state}: uniform contiguous frames/dir", uniform and contiguous,
            f"frames/dir={frame_counts}")
        bad_dims, bad_master, feet, dupes = [], [], set(), []
        weapon_px, core_front_px, layer_gaps, recomposite_bad = 0, 0, 0, []
        seen_hash = {}
        for d in DIRS8:
            if d not in per_dir:
                continue
            for i in range(n):
                cell_p = per_dir[d]["cell"].get(i)
                if cell_p is None:
                    continue
                if png_size(cell_p) != CELL:
                    bad_dims.append(str(cell_p))
                master_p = per_dir[d]["master"].get(i)
                if master_p is None or png_size(master_p) != MASTER:
                    bad_master.append(f"{d}/f{i}")
                bottom, _ = alpha_bbox_bottom_and_px(cell_p)
                feet.add(bottom)
                h = sha256(cell_p)
                if h in seen_hash and seen_hash[h][0] == d:
                    dupes.append(f"{d}: f{i} == f{seen_hash[h][1]}")
                seen_hash.setdefault(h, (d, i))
                layers = per_dir[d]["layers"].get(i, {})
                if sorted(layers) != sorted(LAYERS):
                    layer_gaps += 1
                    continue
                _, wpx = alpha_bbox_bottom_and_px(layers["weapon"])
                if state != "attack":
                    weapon_px += wpx
                if d not in BACK_DIRS:
                    _, cpx = alpha_bbox_bottom_and_px(layers["core"])
                    core_front_px += cpx
                # Layers reconstruct the composite at MASTER exactly
                # (builder assertion); cell layers/composite are
                # downscaled separately, so cell recomposite is a
                # bounded-diff check, not exactness.
                master_p = per_dir[d]["master"].get(i)
                mlayers = {l: layers[l].with_name(
                    layers[l].name.replace("256x384", "512x768"))
                    for l in LAYERS}
                if master_p is not None and all(
                        q.exists() for q in mlayers.values()):
                    comp = Image.new("RGBA", MASTER, (0, 0, 0, 0))
                    for layer in LAYERS:
                        with Image.open(mlayers[layer]) as lim:
                            comp.alpha_composite(lim.convert("RGBA"))
                    with Image.open(master_p) as mim:
                        if ImageChops.difference(
                                comp, mim.convert("RGBA")).getbbox():
                            recomposite_bad.append(f"{d}/f{i}")
        add(f"{state}: cell dims 256x384", not bad_dims, f"bad={bad_dims[:4]}")
        add(f"{state}: master 512x768 present per frame", not bad_master,
            f"missing/bad={bad_master[:4]} (masters never ship resident)")
        add(f"{state}: feet bbox bottom within {FEET_Y}+/-4 (121 band)",
            bool(feet) and all(abs(x - FEET_Y) <= 4
                               for x in feet if x is not None),
            f"bottoms={sorted(x for x in feet if x is not None)}")
        add(f"{state}: no duplicate frames within a dir", not dupes,
            f"dupes={dupes}", warn=True)
        add(f"{state}: 5 layers per frame (body/scarf/halo/core/weapon)",
            layer_gaps == 0, f"frames_with_layer_gaps={layer_gaps}")
        add(f"{state}: layer recomposite == composite (master, exact)",
            not recomposite_bad, f"mismatch={recomposite_bad[:4]}")
        if state != "attack":
            add(f"{state}: weapon layer empty outside attack (D26)",
                weapon_px == 0, f"weapon_px={weapon_px}")
        add(f"{state}: core layer empty on front/side dirs",
            core_front_px == 0, f"core_front_px={core_front_px}")
        whole_w, whole_h = n * CELL[0], 8 * CELL[1]
        half_w, half_h = n * CELL[0], 4 * CELL[1]
        add(f"{state}: dir-half page <= {MAX_PAGE}px both dims",
            half_w <= MAX_PAGE and half_h <= MAX_PAGE,
            f"half={half_w}x{half_h} whole={whole_w}x{whole_h} "
            f"(whole page is export-excluded; halves ship)")
        summary[action] = {
            "state": state, "frames_per_dir": n, "dirs": len(per_dir),
            "cells": n * len(per_dir),
            "whole_page_px": [whole_w, whole_h],
            "half_page_px": [half_w, half_h],
            "group_rgba_mib": round(mib(half_w, half_h) * 2, 3),
        }
    return checks, summary


# ---------------------------------------------------------------- packing
def tres_text(action, frames, fps, loop, page_prefix):
    """Split SpriteFrames .tres in the exact existing format."""
    lines = [f'[gd_resource type="SpriteFrames" load_steps={2 + frames * 8 + 1} format=3]',
             ""]
    for hi in (0, 1):
        lines.append(f'[ext_resource type="Texture2D" path="{page_prefix}'
                     f'elyra_{action}_body_dirhalf{hi}.png" id="{hi + 1}_half{hi}"]')
    lines.append("")
    idx = 0
    anim_refs = {}
    for hi, dirs in enumerate(HALVES):
        for d in dirs:
            refs = []
            for col in range(frames):
                idx += 1
                lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{idx}"]',
                          f'atlas = ExtResource("{hi + 1}_half{hi}")',
                          f'region = Rect2({col * CELL[0]}, '
                          f'{HALVES[hi].index(d) * CELL[1]}, {CELL[0]}, {CELL[1]})',
                          ""]
                refs.append(idx)
            anim_refs[d] = refs
    anims = []
    for d in DIRS8:
        fr = ", ".join('{"duration": 1.000, "texture": SubResource('
                       f'"AtlasTexture_{r}")}}' for r in anim_refs[d])
        anims.append('{"frames": [%s], "loop": %s, "name": &"%s_%s", '
                     '"speed": %s}' % (fr, "true" if loop else "false",
                                       action, d, fps))
    lines.append("[resource]")
    lines.append("animations = [%s]" % ", ".join(anims))
    return "\n".join(lines) + "\n"


def pack(found, summary, spec, stage_root):
    """Pack composites into stage_root/<game-relative path>; verify cells."""
    staged, errors = [], []
    for action, s in sorted(summary.items()):
        state, n = s["state"], s["frames_per_dir"]
        if sorted(found[state], key=DIRS8.index) != DIRS8 or any(
                len(found[state][d]["cell"]) != n for d in DIRS8):
            errors.append(f"{action}: incomplete candidate "
                          f"(dirs={sorted(found[state])}), not staged")
            continue
        whole = Image.new("RGBA", (n * CELL[0], 8 * CELL[1]), (0, 0, 0, 0))
        halves = [Image.new("RGBA", (n * CELL[0], 4 * CELL[1]), (0, 0, 0, 0))
                  for _ in (0, 1)]
        for row, d in enumerate(DIRS8):
            for col in range(n):
                src = found[state][d]["cell"][col]
                with Image.open(src) as im:
                    cell = im.convert("RGBA")
                whole.paste(cell, (col * CELL[0], row * CELL[1]))
                hi = 0 if d in HALVES[0] else 1
                halves[hi].paste(cell, (col * CELL[0],
                                        HALVES[hi].index(d) * CELL[1]))
        targets = [
            (whole, f"assets/characters/elyra_ch1/atlas/elyra_{action}_body.png"),
            (halves[0], f"assets/characters/split/elyra_{action}_body_dirhalf0.png"),
            (halves[1], f"assets/characters/split/elyra_{action}_body_dirhalf1.png"),
        ]
        for img, rel in targets:
            dest = stage_root / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            img.save(dest)
            staged.append(rel)
        # pixel-verify: every staged half cell == its source frame
        for hi, dirs in enumerate(HALVES):
            with Image.open(stage_root / targets[1 + hi][1]) as page:
                page = page.convert("RGBA")
                for r, d in enumerate(dirs):
                    for col in range(n):
                        got = page.crop((col * CELL[0], r * CELL[1],
                                         (col + 1) * CELL[0],
                                         (r + 1) * CELL[1])).tobytes()
                        with Image.open(found[state][d]["cell"][col]) as im:
                            want = im.convert("RGBA").tobytes()
                        if got != want:
                            errors.append(f"{action} {d}/f{col} half{hi}")
        fps = spec.get(action, {}).get("fps", 6.0)
        loop = spec.get(action, {}).get("loop", True)
        tres_rel = (f"assets/characters/split/"
                    f"elyra_{action}_body_dirhalf_spriteframes.tres")
        (stage_root / tres_rel).write_text(tres_text(
            action, n, fps, loop, "res://assets/characters/split/"))
        staged.append(tres_rel)
    # form attacks alias the dual halves (existing PAGE_ALIAS contract):
    # their .tres must be regenerated at the new frame count, speeds kept.
    if "attack_dual" in summary:
        n = summary["attack_dual"]["frames_per_dir"]
        for form in ("attack_sword", "attack_scythe"):
            rel = (f"assets/characters/split/"
                   f"elyra_{form}_body_dirhalf_spriteframes.tres")
            text = tres_text(form, n, spec[form]["fps"], spec[form]["loop"],
                             "res://assets/characters/split/")
            text = text.replace(f"elyra_{form}_body_dirhalf",
                                "elyra_attack_dual_body_dirhalf")
            dest = stage_root / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
            staged.append(rel)
    return sorted(staged), errors


# ------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate", type=pathlib.Path, default=None,
                    help="candidate tree (default: elyra-cycle21 if present, "
                         "else elyra-cycle20 as labelled PROXY)")
    ap.add_argument("--stage", type=pathlib.Path, default=None,
                    help="pack into this dir (must be inside this lane folder)")
    ap.add_argument("--apply", action="store_true",
                    help="copy staged set into game/ (gated, see header)")
    ap.add_argument("--look-verdict-pass", action="store_true")
    ap.add_argument("--asset-go", action="store_true")
    ap.add_argument("--criteria-file", type=pathlib.Path, default=None)
    args = ap.parse_args()

    candidate = args.candidate
    proxy = False
    if candidate is None:
        c21 = HERE.parent / "elyra-cycle21"
        if c21.is_dir():
            candidate = c21
        else:
            candidate = HERE.parent / "elyra-cycle20"
            proxy = True
    candidate = candidate.resolve()
    if "cycle20" in candidate.name:
        proxy = True

    ctrl = parse_controller()
    planner = parse_planner()
    shards = parse_shard_metadata()
    excludes = export_excludes()
    found = discover_candidate(candidate)
    # Frozen-window: candidate lanes iterate in parallel; hash every
    # candidate PNG before checks and again before writing the report.
    # Any change means verdicts describe a moving tree -> NOT RUN.
    def tree_hashes():
        return {str(q.relative_to(candidate)): sha256(q)
                for q in sorted(candidate.rglob("*.png"))}
    hashes_before = tree_hashes()
    checks, summary = check_candidate(found)
    spec = ctrl["action_spec"]

    # --- deltas vs current wiring -------------------------------------
    deltas = {}
    for action, s in sorted(summary.items()):
        cur = spec.get(action, {})
        planner_key = "attack" if action.startswith("attack_") else action
        deltas[action] = {
            "frames_now": cur.get("frames"), "frames_candidate": s["frames_per_dir"],
            "fps_now_kept": cur.get("fps"), "loop_now_kept": cur.get("loop"),
            "duration_s_now": (round(cur["frames"] / cur["fps"], 3)
                               if cur else None),
            "duration_s_candidate_at_same_fps":
                round(s["frames_per_dir"] / cur["fps"], 3) if cur else None,
            "planner_mib_now": planner["elyra_action_mib"].get(planner_key),
            "planner_mib_candidate": s["group_rgba_mib"],
            "residency_class": ("resident" if action in ctrl["resident"]
                                else "streamed" if action in ctrl["streamed"]
                                else "unknown"),
            "shard_metadata_frames_now":
                shards["frames_per_action"].get(action),
            "fps_duration_preserving":
                round(s["frames_per_dir"] / (cur["frames"] / cur["fps"]), 1)
                if cur else None,
        }
    resident_now = sum(planner["elyra_action_mib"][
        "attack" if a.startswith("attack_") else a]
        for a in ctrl["resident"] if a in spec)
    resident_new = resident_now + sum(
        d["planner_mib_candidate"] - d["planner_mib_now"]
        for a, d in deltas.items() if d["residency_class"] == "resident")
    streamed_new_delta = sum(
        d["planner_mib_candidate"] - d["planner_mib_now"]
        for a, d in deltas.items() if d["residency_class"] == "streamed")
    loco_new = sum((deltas[a]["planner_mib_candidate"] if a in deltas
                    else planner["elyra_action_mib"][a])
                   for a in ("idle", "walk", "run"))
    ult = planner["elyra_action_mib"].get("ultimate", 0)

    untouched = [a for a in spec if a not in summary]
    replace, regenerate, keep = [], [], []
    for action in sorted(summary):
        replace += [
            f"game/assets/characters/split/elyra_{action}_body_dirhalf0.png",
            f"game/assets/characters/split/elyra_{action}_body_dirhalf1.png",
            f"game/assets/characters/split/elyra_{action}_body_dirhalf_spriteframes.tres",
            f"game/assets/characters/elyra_ch1/atlas/elyra_{action}_body.png"
            "  (whole page: export-excluded, kept for flag-off rollback + "
            "damage-variant page route)",
        ]
        regenerate += [
            f"game/assets/characters/split/elyra_{action}_body_dirhalf0.png.import"
            "  (engine re-import; do not hand-forge uid/ctex)",
            f"game/assets/characters/split/elyra_{action}_body_dirhalf1.png.import",
            f"game/assets/characters/elyra_ch1/atlas/elyra_{action}_body.png.import",
        ]
    if "attack_dual" in summary:
        for form in ("attack_sword", "attack_scythe"):
            replace.append(
                f"game/assets/characters/split/elyra_{form}_body_dirhalf_"
                "spriteframes.tres  (alias .tres only; no own PNGs, "
                "re-pointed at new dual halves, speed kept)")
    for a in untouched:
        keep.append(f"{a}: no candidate state -> current split pages/.tres "
                    "stay (mixed look until that set exists)")
    # QC remap contract (REMAP.md): three frame-count authorities
    # disagree and death directionality conflicts outright.
    workflow121 = {"idle": 4, "walk": 6, "hurt": 2, "attack_dual": "5 light/6 heavy",
                   "death": "4, s only + fade"}
    downsample_to_runtime = {"walk": [0, 2, 4, 6], "hurt": [0, 2, 3],
                             "attack_dual": [0, 2, 4, 5], "idle": [0, 1, 2, 3]}
    remap = {
        "frame_counts": {a: {"runtime": spec[a]["frames"],
                             "candidate": summary[a]["frames_per_dir"]
                             if a in summary else None,
                             "workflow121_proposal": workflow121.get(a)}
                         for a in ("idle", "walk", "hurt", "attack_dual", "death")},
        "options": {
            "A_adopt_candidate_counts": "recommended; ACTION_SPEC/planner/"
                "shard-metadata/test changes in code_edits_owed_at_apply; "
                "fps per action is an artist+integrator decision "
                "(duration-preserving fps in deltas)",
            "B_downsample_to_runtime": downsample_to_runtime,
            "C_remap_to_workflow121": {"walk": [0, 1, 3, 4, 6, 7],
                                       "hurt": [0, 3],
                                       "attack_light": [0, 1, 2, 4, 5]},
        },
        "death_conflict": {
            "workflow121": "death/down 4 frames, s only + fade (121 S3 "
                           "subset exception; 120 S6.2)",
            "runtime": "death [4, 6fps] x 8 dirs, streamed, holds last "
                       "frame, no fade; split pages 12 MiB; shard "
                       "metadata 32 death entries; sprite_validator "
                       "cycle19: death is NOT an exception",
            "candidate": "no death state; current 8dir art stays",
            "integrator_remap_required": "choose keep-8dir (waiver/"
                "workflow-sync owed) OR s-only+fade code remap "
                "(force dir s + fade + planner 12->1.5 MiB + shard "
                "32->4 + validator exception) OR authored 8dir; "
                "never drop s-only death in unremapped",
            "verdict": "CONFLICT UNRESOLVED - decision owed, excluded "
                       "from replace list",
        },
        "detail_file": "REMAP.md",
    }
    code_edits_owed = [
        "REMAP decision recorded before apply (REMAP.md): frame-count "
        "option A/B/C + per-action fps + death option 1/2/3; packer "
        "currently packs option A (all candidate frames), B/C need a "
        "--remap frame-list argument (owed code, independent QC)",
        "game/scripts/hd2d/elyra_hd2d_controller.gd ACTION_SPEC frame "
        "counts for: " + ", ".join(
            f"{a} {d['frames_now']}->{d['frames_candidate']}"
            for a, d in deltas.items()
            if d["frames_now"] != d["frames_candidate"]) +
        " (fps/loop kept unless artist+integrator decide otherwise; "
        "duration deltas in report)",
        "game/scripts/world/cast_residency.gd ELYRA_ACTION_RGBA_MIB: " +
        ", ".join(f"{a} {d['planner_mib_now']}->{d['planner_mib_candidate']}"
                  for a, d in deltas.items()
                  if d["planner_mib_now"] != d["planner_mib_candidate"]) +
        f"; ELYRA_CAP_RGBA_MIB {planner['elyra_cap_mib']} vs loco+ult "
        f"{loco_new}+{ult}={loco_new + ult} (cap/S2 decision owed)",
        "game/scripts/hd2d/shard_metadata.gd FRAMES_PER_ACTION + "
        "game/assets/characters/elyra_ch1/elyra_shard_forms.json: pose "
        "entries for changed frame counts (walk/attack/hurt) -- re-author "
        "or explicitly clamp; per-crystal layer clamps idx to spec, so "
        "un-updated metadata silently reuses early poses",
        "game/assets/characters/elyra_ch1/manifest.json anim frame counts "
        "+ elyra_body_spriteframes.tres (export-excluded spec mirror; "
        "update or retire, do not leave stale)",
        "tests pinning old counts/MiB: test_elyra_residency_cycle3 "
        "(138/246 MiB), test_cast8_05_per_crystal_shards (75.0148 MiB, "
        "376 entries), test_hd2d_character_cycle2 (376), "
        "test_residency_adopt_cycle18 (alias speeds)",
        "DECISION (not code): D24 idle crystals=0 vs runtime 12 "
        "per-crystal nodes in idle; weapon daggers baked in attack "
        "composite vs 12-crystal assembly poses (double weapon?); "
        "halo baked H0 in composite vs future H0-H4 overlay "
        "(double-draw). Integrator must not silently decide these.",
    ]

    report = {
        "lane": "elyra-integrate-cycle21",
        "candidate": str(candidate.relative_to(REPO))
        if candidate.is_relative_to(REPO) else str(candidate),
        "candidate_is_proxy_cycle20": proxy,
        "candidate_states": sorted(found),
        "candidate_complete_8dir_all_states": bool(found) and all(
            sorted(v, key=DIRS8.index) == DIRS8 for v in found.values()),
        "wiring_audit": {
            "entry": "game/scripts/main_3d.gd _hook_elyra_hd2d -> "
                     "scripts/hd2d/elyra_hd2d_controller.gd (dynamic load)",
            "body_layer": "one AnimatedSprite3D billboard, code-built "
                          "SpriteFrames merged from split dir-half .tres",
            "shard_layer": "12 per-crystal Sprite3D (default) posed from "
                           "elyra_shard_forms.json; baked shard sheet is "
                           "flag-off/dev fallback, export-excluded",
            "legacy_2d": "scripts/elyra.gd pixellab .tres path is NOT the "
                         "main-scene visual; its PNGs are export-excluded",
            "dirs8_row_order": DIRS8, "dirs8_matches_controller":
                ctrl["dirs8_in_src"],
            "resident_actions": ctrl["resident"],
            "streamed_actions": ctrl["streamed"],
            "page_alias": ctrl["page_alias"],
            "export_excluded_elyra": [e for e in excludes if "elyra" in e],
            "shard_metadata": shards,
        },
        "checks": checks,
        "candidate_summary": summary,
        "deltas": deltas,
        "remap_qc": remap,
        "residency_mib": {
            "resident_body_now": resident_now,
            "resident_body_candidate": resident_new,
            "streamed_delta": streamed_new_delta,
            "loco_idle_walk_run_candidate": loco_new,
            "elyra_cap_now": planner["elyra_cap_mib"],
            "loco_plus_ultimate_candidate": loco_new + ult,
            "note": "RGBA8 decoded, mips excluded (import mipmaps/generate="
                    "false today); planner guide is D27 ~512 MiB, cap is "
                    "design accounting, not a hard gate",
        },
        "current_pages": current_pages(sorted(summary)),
        "replace_files": replace,
        "regenerate_files": regenerate,
        "keep_untouched": keep,
        "code_edits_owed_at_apply": code_edits_owed,
        "verdicts": {
            "dry_run_checks": ("FAIL" if any(c["verdict"] == "FAIL"
                                             for c in checks) else "PASS"),
            "validator_tier_elyra": "NOT RUN by this lane (criteria in "
                                    "CRITERIA.md; cycle20 proxy logs exist "
                                    "in elyra-cycle20/validator-*.txt)",
            "artist_look_identity": "NOT RUN (Neonyne verdict owed; no "
                                    "independent art-QC gate per AGENTS.md)",
            "integrated_engine": "NOT RUN (no game/ edits in prep lane)",
            "device_playtest_listening": "NOT RUN",
            "independent_code_qc": "NOT RUN (owed; maker != QC)",
        },
    }

    staged, stage_errors = [], []
    if args.stage:
        stage_root = args.stage.resolve()
        if not stage_root.is_relative_to(HERE):
            print("REFUSED: --stage must be inside this evidence lane folder",
                  file=sys.stderr)
            return 2
        staged, stage_errors = pack(found, summary, spec, stage_root)
        report["staged_files"] = staged
        report["stage_pixel_verify_errors"] = stage_errors
        report["verdicts"]["stage_pack_pixel_verify"] = \
            "PASS" if not stage_errors else "FAIL"

    if args.apply:
        reasons = []
        if proxy:
            reasons.append("candidate is the cycle20 PROXY, not cycle21")
        if not args.look_verdict_pass:
            reasons.append("--look-verdict-pass not given (Neonyne verdict)")
        if not args.asset_go:
            reasons.append("--asset-go not given (asset adoption go)")
        crit = {}
        if args.criteria_file and args.criteria_file.is_file():
            crit = json.loads(args.criteria_file.read_text())
        if crit != {"validator": "PASS", "artist": "PASS",
                    "integrated": "PASS"}:
            reasons.append("criteria file must be exactly validator/artist/"
                           "integrated all PASS")
        if not staged:
            reasons.append("--stage DIR required in the same run")
        if reasons:
            print("APPLY REFUSED:\n- " + "\n- ".join(reasons), file=sys.stderr)
            return 3
        for rel in staged:
            dest = GAME / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(args.stage.resolve() / rel, dest)
        print("Copied staged set into game/. Code edits still owed:")
        for e in code_edits_owed:
            print("- " + e)
        return 0

    hashes_after = tree_hashes()
    changed = sorted(k for k in set(hashes_before) | set(hashes_after)
                     if hashes_before.get(k) != hashes_after.get(k))
    report["candidate_frozen_window"] = {
        "png_files": len(hashes_before), "changed_during_run": changed[:20],
        "changed_count": len(changed),
        "verdict": "PASS" if not changed else
                   "FAIL: candidate changed during run, re-run on settled tree"}
    if changed:
        report["verdicts"]["dry_run_checks"] = \
            "NOT RUN (candidate not frozen; see candidate_frozen_window)"
    (HERE / "dry-run-report.json").write_text(
        json.dumps(report, indent=1, default=str) + "\n")
    md = [f"# Elyra cycle21 integrator dry-run",
          f"",
          f"Candidate: `{report['candidate']}`"
          + ("  **PROXY (cycle20) — cycle21 tree not on disk yet; "
             "this proves the pipeline, not cycle21 art.**" if proxy else ""),
          f"", f"## Checks"]
    for c in checks:
        md.append(f"- [{c['verdict']}] {c['check']} — {c['detail']}")
    md += ["", "## Deltas vs current wiring", "",
           "| action | frames | fps kept | dur s now→cand | planner MiB "
           "now→cand | class | shard-meta frames |",
           "|---|---|---|---|---|---|---|"]
    for a, d in deltas.items():
        md.append(f"| {a} | {d['frames_now']}→{d['frames_candidate']} | "
                  f"{d['fps_now_kept']} | {d['duration_s_now']}→"
                  f"{d['duration_s_candidate_at_same_fps']} | "
                  f"{d['planner_mib_now']}→{d['planner_mib_candidate']} | "
                  f"{d['residency_class']} | {d['shard_metadata_frames_now']} |")
    r = report["residency_mib"]
    md += ["", f"Resident body RGBA: {r['resident_body_now']} → "
           f"{r['resident_body_candidate']} MiB; streamed delta "
           f"{r['streamed_delta']:+} MiB; loco+ult "
           f"{r['loco_plus_ultimate_candidate']} vs cap {r['elyra_cap_now']} "
           f"(decision owed).", "", "## Verdicts"]
    for k, v in report["verdicts"].items():
        md.append(f"- {k}: **{v}**")
    if staged:
        md += ["", f"Staged {len(staged)} files; pixel-verify errors: "
               f"{stage_errors}"]
    (HERE / "dry-run-report.md").write_text("\n".join(md) + "\n")

    rl = ["# Exact file list when cycle21 candidate passes all criteria",
          "", "Generated by integrate_elyra_cycle21.py from the candidate "
          "tree actually scanned"
          + (" (PROXY cycle20 layout — regenerate against cycle21)."
             if proxy else "."), "",
          "## Replace (staged set, copy into game/)"]
    rl += [f"- `{p}`" for p in replace]
    rl += ["", "## Regenerate via engine re-import (never hand-forge)"]
    rl += [f"- `{p}`" for p in regenerate]
    rl += ["", "## Keep untouched (no candidate state)"]
    rl += [f"- {p}" for p in keep]
    rl += ["", "## Code/data edits owed at apply (independent QC)"]
    rl += [f"- {p}" for p in code_edits_owed]
    rl += ["", "## Explicitly NOT replaced",
           "- Masters 512x768 and layer PNGs: authoring evidence only, "
           "never shipped resident (4x / 5x residency).",
           "- `elyra_ch1/shards/*`, `elyra_shards_spriteframes.tres`: "
           "baked-shard fallback, export-excluded; retire/keep decision "
           "separate.",
           "- `assets/characters/elyra/*` pixellab set + `scripts/elyra.gd`: "
           "legacy 2D path, not main-scene visual.",
           "- Portraits (`assets/ui/portraits/portrait_elyra.png`): "
           "separate lane."]
    (HERE / "REPLACE-LIST.md").write_text("\n".join(rl) + "\n")

    print(f"candidate={report['candidate']} proxy={proxy} "
          f"states={sorted(found)} checks="
          f"{sum(c['verdict']=='PASS' for c in checks)} PASS / "
          f"{sum(c['verdict']=='WARN' for c in checks)} WARN / "
          f"{sum(c['verdict']=='FAIL' for c in checks)} FAIL")
    if staged:
        print(f"staged={len(staged)} files pixel_errors={stage_errors}")
    print("wrote dry-run-report.json/.md + REPLACE-LIST.md in lane folder")
    return 1 if any(c["verdict"] == "FAIL" for c in checks) or stage_errors else 0


if __name__ == "__main__":
    sys.exit(main())
