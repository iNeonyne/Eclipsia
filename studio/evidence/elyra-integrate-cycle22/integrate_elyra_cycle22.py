#!/usr/bin/env python3
"""Elyra cycle22 A+B integration pipeline: audit -> stage -> apply.

Prep lane (2026-12-28). NO game/ edits happen unless --apply is given
AND every gate passes: machine audit (this script) PASS, plus a
criteria file recording artist PASS + independent QC PASS + validator
PASS + explicit asset go, bound to the exact candidate tree hash.

Candidate contract (cycle22 A+B, same shape as cycle21 A+B):
  A dir: idle/walk/hurt/death, 8 dirs, 512x768 master + 256x384 cell,
         layers/ per frame.
  B dir: attack (runtime attack_dual) 8 dirs + portraits/.
  MC layer order (workflows/121 s5, cycle21-b): body, core, scarf,
  halo, weapon, effects. All six layer files required per frame
  (empty where the state has none, e.g. weapon outside attack).
  ONE shared normal 128-colour palette across A and B: identical
  colour sets, every opaque pixel on-palette, zero semi-alpha.

Modes:
  audit (default)  checks + report.json/.md in --out. Exit 2 on FAIL.
  --stage DIR      pack recomposited cells into DIR/<game-relative>
                   paths + manifest. Refuses (exit 3) if audit FAILs.
  --apply          copy staged pack into --game-root. Refuses
                   (exit 3) unless criteria file gates all PASS and
                   hashes match. --apply-code additionally performs
                   exact-pattern ACTION_SPEC/planner/shard edits
                   (preflighted, backed up, all-or-nothing).
  --self-test      synthetic A+B + fake game tree in a temp dir;
                   proves audit/stage/apply/refusal paths end to end
                   without touching the real game/ tree.

Runtime facts (ACTION_SPEC, residency classes, planner MiB, cap) are
parsed from the game tree read-only, never restated from memory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from PIL import Image

try:
    import numpy as _np
except ImportError:  # pragma: no cover
    _np = None

DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
HALF0 = ["s", "se", "e", "ne"]          # dir-half page rows, half 0
HALF1 = ["n", "nw", "w", "sw"]          # dir-half page rows, half 1
MC_ORDER = ["body", "core", "scarf", "halo", "weapon", "effects"]
CELL = (256, 384)
MASTER = (512, 768)
# candidate state -> (lane, runtime action, expected frames/dir)
STATES = {
    "idle": ("a", "idle", 4),
    "walk": ("a", "walk", 8),
    "hurt": ("a", "hurt", 4),
    "death": ("a", "death", 4),
    "attack": ("b", "attack_dual", 6),
}
# Known downsample remaps (cycle21 REMAP.md option B); generic fallback
# is floor(i*n/m). Explicit --remap state=i,j,k overrides either.
DOWNSAMPLE_KNOWN = {"walk": [0, 2, 4, 6], "hurt": [0, 2, 3],
                    "attack": [0, 2, 4, 5]}
REPO = Path(__file__).resolve().parents[3]
EVIDENCE = Path(__file__).resolve().parent


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tree_hash(paths: list[Path], root: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(str(p.relative_to(root)).encode())
        h.update(bytes.fromhex(sha256_file(p)))
    return h.hexdigest()


# ---------------------------------------------------------------- runtime
def parse_runtime(game: Path) -> dict:
    """Read ACTION_SPEC / residency classes / planner numbers from game/."""
    out: dict = {"ok": False}
    ctrl = game / "scripts/hd2d/elyra_hd2d_controller.gd"
    resid = game / "scripts/world/cast_residency.gd"
    shard = game / "scripts/hd2d/shard_metadata.gd"
    try:
        ct = ctrl.read_text()
        spec = {}
        block = re.search(r"const ACTION_SPEC := \{(.*?)\n\}", ct, re.S).group(1)
        for name, frames, fps, loop in re.findall(
                r'"(\w+)": \[(\d+), ([\d.]+), (true|false)\]', block):
            spec[name] = {"frames": int(frames), "fps": float(fps),
                          "loop": loop == "true"}
        resident = re.findall(r'"(\w+)"', re.search(
            r"const RESIDENT_ACTIONS[^=]*= \[(.*?)\]", ct, re.S).group(1))
        streamed = re.findall(r'"(\w+)"', re.search(
            r"const STREAMED_ACTIONS[^=]*= \[(.*?)\]", ct, re.S).group(1))
        rt = resid.read_text()
        cap = float(re.search(r"ELYRA_CAP_RGBA_MIB := ([\d.]+)", rt).group(1))
        planner = {k: float(v) for k, v in re.findall(
            r'"(\w+)": ([\d.]+)', re.search(
                r"const ELYRA_ACTION_RGBA_MIB := \{(.*?)\n\}", rt, re.S).group(1))}
        st = shard.read_text()
        shard_frames = {k: int(v) for k, v in re.findall(
            r'"(\w+)": (\d+)', re.search(
                r"const FRAMES_PER_ACTION := \{(.*?)\n\}", st, re.S).group(1))}
        out = {"ok": True, "action_spec": spec, "resident": resident,
               "streamed": streamed, "cap_mib": cap, "planner_mib": planner,
               "shard_frames": shard_frames,
               "shard_entries": sum(shard_frames.values()) * 8}
    except Exception as exc:  # parse failure is a FAIL, never a guess
        out["error"] = f"{type(exc).__name__}: {exc}"
    return out


# ---------------------------------------------------------------- candidate
def frame_paths(lane_dir: Path, state: str, d: str, idx: int) -> dict:
    stem = f"elyra_{state}_{d}_f{idx}"
    base = lane_dir / state / d
    return {
        "cell": base / f"{stem}_256x384.png",
        "master": base / f"{stem}_512x768.png",
        "layers_cell": {l: base / "layers" / f"{stem}_{l}_256x384.png"
                        for l in MC_ORDER},
        "layers_master": {l: base / "layers" / f"{stem}_{l}_512x768.png"
                          for l in MC_ORDER},
    }


def discover_frames(lane_dir: Path, state: str) -> dict[str, list[int]]:
    found: dict[str, list[int]] = {}
    for d in DIRS8:
        idxs = []
        for p in sorted((lane_dir / state / d).glob(
                f"elyra_{state}_{d}_f*_256x384.png")):
            m = re.search(r"_f(\d+)_256x384\.png$", p.name)
            if m:
                idxs.append(int(m.group(1)))
        found[d] = sorted(idxs)
    return found


def load_palette(lane_dir: Path) -> tuple[Path | None, set[tuple] | None, str]:
    files = sorted(lane_dir.glob("palette*.json"))
    if len(files) != 1:
        return None, None, f"{len(files)} palette files in {lane_dir.name}"
    data = json.loads(files[0].read_text())
    colours = data.get("colours") or []
    rgb = set()
    for c in colours:
        c = c.lstrip("#")
        rgb.add(tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)))
    note = f"{files[0].name}: count={data.get('count')} listed={len(colours)} unique={len(rgb)}"
    return files[0], rgb, note


def pixel_stats(img: Image.Image, palette: set[tuple] | None) -> tuple[int, int]:
    """(off-palette opaque px, semi-alpha px)."""
    if _np is not None:
        arr = _np.asarray(img).reshape(-1, 4)
        alpha = arr[:, 3]
        semi = int(_np.count_nonzero((alpha != 0) & (alpha != 255)))
        if palette is None:
            return 0, semi
        opaque = arr[alpha == 255][:, :3]
        if len(opaque) == 0:
            return 0, semi
        keys = (opaque[:, 0].astype(_np.int32) << 16) | \
            (opaque[:, 1].astype(_np.int32) << 8) | opaque[:, 2]
        pal = _np.array([(r << 16) | (g << 8) | b for r, g, b in palette],
                        dtype=_np.int32)
        return int(_np.count_nonzero(~_np.isin(keys, pal))), semi
    off = semi = 0
    for count, px in img.getcolors(maxcolors=1 << 22) or []:
        r, g, b, a = px
        if a == 0:
            continue
        if a != 255:
            semi += count
        elif palette is not None and (r, g, b) not in palette:
            off += count
    return off, semi


def recomposite(layer_paths: dict[str, Path], size) -> Image.Image:
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    for layer in MC_ORDER:
        out.alpha_composite(Image.open(layer_paths[layer]).convert("RGBA"))
    return out


class Audit:
    def __init__(self):
        self.checks: list[dict] = []

    def add(self, cid: str, status: str, detail: str):
        self.checks.append({"id": cid, "status": status, "detail": detail})

    @property
    def fails(self):
        return [c for c in self.checks if c["status"] == "FAIL"]


def run_audit(args) -> tuple[Audit, dict]:
    audit = Audit()
    lane_dirs = {"a": Path(args.a), "b": Path(args.b)}
    game = Path(args.game_root)
    runtime = parse_runtime(game)
    audit.add("runtime-parse", "PASS" if runtime["ok"] else "FAIL",
              "ACTION_SPEC/planner/shard parsed from game tree"
              if runtime["ok"] else runtime.get("error", "?"))

    expect = dict((s, v[2]) for s, v in STATES.items())
    for kv in args.expect or []:
        k, v = kv.split("=")
        expect[k] = int(v)

    # --- palettes: one shared set across A+B -------------------------------
    pal_files, palettes = {}, {}
    for lane, d in lane_dirs.items():
        f, rgb, note = load_palette(d)
        pal_files[lane], palettes[lane] = f, rgb
        ok = rgb is not None and len(rgb) == 128
        audit.add(f"palette-{lane}", "PASS" if ok else "FAIL", note)
    shared = None
    if palettes["a"] and palettes["b"]:
        inter = palettes["a"] & palettes["b"]
        same = palettes["a"] == palettes["b"]
        audit.add("palette-shared", "PASS" if same else "FAIL",
                  f"A/B colour sets identical={same}; intersection "
                  f"{len(inter)}/128, A-only {len(palettes['a']-palettes['b'])}, "
                  f"B-only {len(palettes['b']-palettes['a'])}")
        shared = palettes["a"] if same else None
    # pixel checks run against each lane's own palette, and (if the sets
    # differ) also count how far each lane is from the other lane's set.
    other = {"a": palettes["b"], "b": palettes["a"]}

    # Frozen-tree guard: hash every candidate file before pixel checks;
    # re-hash after and FAIL if the tree moved during the audit.
    frozen_files: list[Path] = []
    for lane, d in lane_dirs.items():
        frozen_files += sorted(d.glob("palette*.json"))
        for state, (sl, _a, _e) in STATES.items():
            if sl == lane:
                frozen_files += sorted((d / state).rglob("*.png"))
    frozen_files += sorted((lane_dirs["b"] / "portraits").rglob("*.png"))
    cand_root0 = Path(args.a).parent
    hash_before = tree_hash(frozen_files, cand_root0) if frozen_files else ""

    # --- per-state structure, recomposite, palette pixels ------------------
    states_info: dict = {}
    candidate_files: list[Path] = [f for f in pal_files.values() if f]
    for state, (lane, action, _exp) in STATES.items():
        lane_dir = lane_dirs[lane]
        found = discover_frames(lane_dir, state)
        counts = {d: len(v) for d, v in found.items()}
        uniform = len(set(counts.values())) == 1
        n = counts[DIRS8[0]] if uniform else -1
        contiguous = all(v == list(range(len(v))) for v in found.values())
        ok = uniform and contiguous and n == expect[state] and n > 0
        audit.add(f"frames-{state}", "PASS" if ok else "FAIL",
                  f"{state} ({lane.upper()} -> {action}): per-dir {counts}, "
                  f"expected {expect[state]}, contiguous={contiguous}")
        info = {"lane": lane, "action": action, "frames": n,
                "recomposite_cell_exact": 0, "recomposite_master_exact": 0,
                "frames_checked": 0, "missing_layers": [], "off_palette_px": 0,
                "off_other_palette_px": 0, "semi_px": 0,
                "feet_bottom_cell": [], "weapon_nonempty_frames": 0,
                "size_errors": []}
        if n > 0:
            for d in DIRS8:
                for idx in range(n):
                    fp = frame_paths(lane_dir, state, d, idx)
                    candidate_files += [fp["cell"], fp["master"]]
                    candidate_files += list(fp["layers_cell"].values())
                    candidate_files += list(fp["layers_master"].values())
                    missing = [l for l in MC_ORDER
                               if not fp["layers_cell"][l].exists()
                               or not fp["layers_master"][l].exists()]
                    if missing:
                        info["missing_layers"].append(
                            f"{d}/f{idx}:{','.join(missing)}")
                        # still palette/feet-check composite + present
                        # layers below; only recomposite is skipped
                    cell = Image.open(fp["cell"]).convert("RGBA")
                    master = Image.open(fp["master"]).convert("RGBA")
                    if cell.size != CELL or master.size != MASTER:
                        info["size_errors"].append(
                            f"{d}/f{idx} cell={cell.size} master={master.size}")
                        continue
                    info["frames_checked"] += 1
                    if not missing:
                        if recomposite(fp["layers_cell"], CELL).tobytes() == cell.tobytes():
                            info["recomposite_cell_exact"] += 1
                        if recomposite(fp["layers_master"], MASTER).tobytes() == master.tobytes():
                            info["recomposite_master_exact"] += 1
                    present = [l for l in MC_ORDER
                               if fp["layers_cell"][l].exists()]
                    for img in [cell] + [Image.open(fp["layers_cell"][l]).convert("RGBA")
                                         for l in present]:
                        off, semi = pixel_stats(img, palettes[lane])
                        info["off_palette_px"] += off
                        info["semi_px"] += semi
                        if shared is None and other[lane]:
                            info["off_other_palette_px"] += pixel_stats(
                                img, other[lane])[0]
                    bbox = cell.getchannel("A").getbbox()
                    info["feet_bottom_cell"].append(bbox[3] if bbox else -1)
                    if fp["layers_cell"]["weapon"].exists():
                        weapon = Image.open(fp["layers_cell"]["weapon"]).convert("RGBA")
                        if weapon.getchannel("A").getbbox() is not None:
                            info["weapon_nonempty_frames"] += 1
        total = info["frames_checked"]
        audit.add(f"layers-{state}",
                  "PASS" if not info["missing_layers"] and total > 0 else "FAIL",
                  f"MC order {'/'.join(MC_ORDER)}; missing layer files: "
                  f"{len(info['missing_layers'])} frame(s)"
                  + (f" e.g. {info['missing_layers'][:3]}" if info["missing_layers"] else ""))
        audit.add(f"recomposite-{state}",
                  "PASS" if total > 0 and info["recomposite_cell_exact"] == total
                  and info["recomposite_master_exact"] == total else "FAIL",
                  f"cell exact {info['recomposite_cell_exact']}/{total}, "
                  f"master exact {info['recomposite_master_exact']}/{total} "
                  f"in MC order")
        audit.add(f"palette-pixels-{state}",
                  "PASS" if info["off_palette_px"] == 0 and info["semi_px"] == 0
                  and total > 0 else "FAIL",
                  f"off-own-palette px={info['off_palette_px']}, "
                  f"semi-alpha px={info['semi_px']}"
                  + (f", off-other-lane-palette px={info['off_other_palette_px']}"
                     if shared is None else ""))
        feet = sorted(set(info["feet_bottom_cell"]))
        audit.add(f"feet-{state}",
                  "PASS" if feet and all(364 <= f <= 372 for f in feet) else "FAIL",
                  f"cell alpha bbox bottom values {feet} (pivot band 368±4)")
        if state != "attack":
            audit.add(f"weapon-empty-{state}",
                      "PASS" if info["weapon_nonempty_frames"] == 0 else "WARN",
                      f"weapon layer non-empty on "
                      f"{info['weapon_nonempty_frames']}/{total} frames "
                      f"(Idle-B ready exception needs artist/QC ruling, "
                      f"not integrator's)")
        states_info[state] = info

    # --- portraits (B): audit only, no runtime slot for 8 expressions ------
    portraits = {"found": 0, "recomposite_exact": 0, "off_palette_px": 0,
                 "runtime256": 0}
    pdir = lane_dirs["b"] / "portraits"
    for comp in sorted((pdir / "composite").glob("*_512x720.png")):
        stem = comp.name.replace("_512x720.png", "")
        base = pdir / "base" / f"{stem}_base_512x720.png"
        halo = pdir / "halo-layer" / f"{stem}_halo_512x720.png"
        rt = pdir / "runtime256" / f"{stem}_256x360.png"
        portraits["found"] += 1
        candidate_files += [comp, base, halo, rt]
        if base.exists() and halo.exists():
            img = Image.new("RGBA", (512, 720), (0, 0, 0, 0))
            img.alpha_composite(Image.open(base).convert("RGBA"))
            img.alpha_composite(Image.open(halo).convert("RGBA"))
            if img.tobytes() == Image.open(comp).convert("RGBA").tobytes():
                portraits["recomposite_exact"] += 1
            portraits["off_palette_px"] += pixel_stats(
                Image.open(comp).convert("RGBA"), palettes["b"])[0]
        if rt.exists() and Image.open(rt).size == (256, 360):
            portraits["runtime256"] += 1
    audit.add("portraits",
              "PASS" if portraits["found"] == 8
              and portraits["recomposite_exact"] == 8
              and portraits["off_palette_px"] == 0 else "FAIL",
              f"{portraits}; NOTE portraits are audit-only in this pack: "
              f"runtime has one 256x256 portrait_elyra.png slot, no "
              f"8-expression 256x360 slot -- adoption is a separate decision")

    # --- frozen tree ---------------------------------------------------------
    existing = [p for p in candidate_files if p.exists()]
    cand_root = Path(args.a).parent
    cand_hash = tree_hash(existing, cand_root)
    hash_after = tree_hash(frozen_files, cand_root0) if frozen_files else ""
    audit.add("candidate-frozen",
              "PASS" if hash_before == hash_after and hash_before else "FAIL",
              f"{len(existing)} candidate files hashed sha256 tree "
              f"{cand_hash[:16]}...; tree unchanged during audit="
              f"{hash_before == hash_after} (re-hash at stage/apply "
              f"must match)")

    # --- remap frame counts to runtime --------------------------------------
    remap = build_remap(args, states_info, runtime)
    audit.add("remap-chosen", "PASS" if remap["mode"] else "FAIL",
              remap["summary"])
    residency = build_residency(states_info, runtime, remap)
    audit.add("residency-pages",
              "PASS" if residency["max_page_dim"] <= 2048 else "FAIL",
              f"widest dir-half page dim {residency['max_page_dim']} "
              f"(limit 2048); resident body {residency['resident_old_mib']:.0f}"
              f"->{residency['resident_new_mib']:.0f} MiB, all-loaded "
              f"{residency['all_old_mib']:.0f}->{residency['all_new_mib']:.0f} MiB, "
              f"loco+ult {residency['loco_ult_new_mib']:.0f} vs cap "
              f"{residency['cap_mib']:.0f} MiB (cap/S2 decision owed if over)")

    report = {
        "candidate": {"a": str(lane_dirs["a"]), "b": str(lane_dirs["b"]),
                      "sha256_tree": cand_hash, "files_hashed": len(existing)},
        "runtime": runtime, "states": states_info, "portraits": portraits,
        "remap": remap, "residency": residency,
        "checks": audit.checks,
        "verdict": "PASS" if not audit.fails else "FAIL",
        "gates_not_run": ["artist look/identity", "independent QC",
                          "validator --tier elyra (maker logs do not transfer)",
                          "in-engine capture", "device/playtest/listening"],
    }
    return audit, report


def build_remap(args, states_info: dict, runtime: dict) -> dict:
    mode = args.remap_mode  # None | adopt | downsample
    explicit = {}
    for kv in args.remap or []:
        k, v = kv.split("=")
        explicit[k] = [int(x) for x in v.split(",")]
    fps_override = {}
    for kv in args.fps or []:
        k, v = kv.split("=")
        fps_override[k] = float(v)
    rows = {}
    spec = runtime.get("action_spec", {})
    for state, info in states_info.items():
        action, n = info["action"], info["frames"]
        rt = spec.get(action, {})
        m = rt.get("frames", -1)
        if mode == "adopt":
            idx, new_n = list(range(max(n, 0))), n
        elif mode == "downsample":
            idx = explicit.get(state) or DOWNSAMPLE_KNOWN.get(state) or \
                [int(i * n / m) for i in range(m)] if n > 0 and m > 0 else []
            new_n = len(idx)
        else:
            idx, new_n = [], n
        fps = fps_override.get(state, rt.get("fps", 0))
        rows[state] = {
            "action": action, "candidate_frames": n, "runtime_frames": m,
            "staged_frames": new_n, "frame_indices": idx,
            "runtime_fps": rt.get("fps"), "staged_fps": fps,
            "duration_old_s": round(m / rt["fps"], 3) if rt.get("fps") else None,
            "duration_new_s": round(new_n / fps, 3) if fps else None,
            "duration_preserving_fps": round(new_n * rt["fps"] / m, 2)
            if rt.get("fps") and m > 0 else None,
        }
    summary = (f"mode={mode}; " + "; ".join(
        f"{s} {r['candidate_frames']}->{r['staged_frames']} "
        f"(runtime {r['runtime_frames']} @{r['runtime_fps']}fps, "
        f"dur {r['duration_old_s']}->{r['duration_new_s']}s, "
        f"duration-preserving {r['duration_preserving_fps']}fps)"
        for s, r in rows.items())) if mode else (
        "no remap mode chosen: candidate counts != runtime counts for "
        + ", ".join(f"{s} {r['candidate_frames']} vs runtime "
                    f"{r['runtime_frames']}" for s, r in rows.items()
                    if r["candidate_frames"] != r["runtime_frames"])
        + "; integrator must record --remap-mode adopt|downsample "
          "(+ fps decisions) before stage/apply")
    return {"mode": mode, "rows": rows, "summary": summary}


def build_residency(states_info: dict, runtime: dict, remap: dict) -> dict:
    spec = runtime.get("action_spec", {})
    resident = set(runtime.get("resident", []))
    mib_per_frame_index = 8 * CELL[0] * CELL[1] * 4 / (1024 * 1024)  # 3.0
    per_action = {}
    for action, s in spec.items():
        per_action[action] = {"old_frames": s["frames"],
                              "new_frames": s["frames"],
                              "class": "resident" if action in resident
                              else "streamed"}
    for state, row in remap["rows"].items():
        per_action[row["action"]]["new_frames"] = row["staged_frames"]
    # sword/scythe alias dual pages: frame count follows attack_dual,
    # residency charged once (planner "attack" entry).
    for alias in ("attack_sword", "attack_scythe"):
        if alias in per_action:
            per_action[alias]["new_frames"] = \
                per_action["attack_dual"]["new_frames"]
    for a, v in per_action.items():
        v["old_mib"] = v["old_frames"] * mib_per_frame_index
        v["new_mib"] = v["new_frames"] * mib_per_frame_index
    charged = [a for a in per_action if a not in ("attack_sword", "attack_scythe")]
    res_old = sum(per_action[a]["old_mib"] for a in charged
                  if per_action[a]["class"] == "resident")
    res_new = sum(per_action[a]["new_mib"] for a in charged
                  if per_action[a]["class"] == "resident")
    all_old = sum(per_action[a]["old_mib"] for a in charged)
    all_new = sum(per_action[a]["new_mib"] for a in charged)
    loco_ult = sum(per_action[a]["new_mib"]
                   for a in ("idle", "walk", "run", "ultimate"))
    max_dim = max(max(v["new_frames"] * CELL[0], 4 * CELL[1])
                  for v in per_action.values())
    shard_old = runtime.get("shard_entries", 0)
    shard_delta = sum((per_action[a]["new_frames"] - per_action[a]["old_frames"])
                      for a in per_action) * 8
    planner = runtime.get("planner_mib", {})
    planner_new = {}
    for key, val in planner.items():
        action = "attack_dual" if key == "attack" else key
        planner_new[key] = per_action[action]["new_mib"] \
            if action in per_action else val
    return {
        "per_action": per_action, "resident_old_mib": res_old,
        "resident_new_mib": res_new, "all_old_mib": all_old,
        "all_new_mib": all_new, "loco_ult_new_mib": loco_ult,
        "cap_mib": runtime.get("cap_mib", 0), "max_page_dim": max_dim,
        "shard_entries_old": shard_old,
        "shard_entries_new": shard_old + shard_delta,
        "planner_old_mib": planner, "planner_new_mib": planner_new,
        "portraits_if_loaded_mib": round(8 * 256 * 360 * 4 / 1048576, 3),
        "note": "RGBA MiB, cell pages only; masters/layers never ship; "
                "baked-shard fallback pages unchanged and excluded; "
                "12 GB target, ~512 MiB guide is WARN debt not hard cap (D27)",
    }


# ---------------------------------------------------------------- stage
def tres_text(action: str, frames: int, fps: float, loop: bool) -> str:
    """Dir-half SpriteFrames .tres, same shape as current split pages."""
    subs, anims, n = [], {}, 0
    for half, dirs in ((0, HALF0), (1, HALF1)):
        for row, d in enumerate(dirs):
            refs = []
            for col in range(frames):
                n += 1
                subs.append(
                    f'[sub_resource type="AtlasTexture" id="AtlasTexture_{n}"]\n'
                    f'atlas = ExtResource("{half + 1}_half{half}")\n'
                    f'region = Rect2({col * CELL[0]}, {row * CELL[1]}, '
                    f'{CELL[0]}, {CELL[1]})\n')
                refs.append(f'{{"duration": 1.0, "texture": '
                            f'SubResource("AtlasTexture_{n}")}}')
            anims[d] = refs
    anim_txt = ", ".join(
        '{"frames": [%s], "loop": %s, "name": &"%s_%s", "speed": %s}'
        % (", ".join(anims[d]), "true" if loop else "false",
           action, d, fps) for d in DIRS8)
    return (f'[gd_resource type="SpriteFrames" load_steps={n + 3} format=3]\n\n'
            f'[ext_resource type="Texture2D" path="res://assets/characters/'
            f'split/elyra_{action}_body_dirhalf0.png" id="1_half0"]\n'
            f'[ext_resource type="Texture2D" path="res://assets/characters/'
            f'split/elyra_{action}_body_dirhalf1.png" id="2_half1"]\n\n'
            + "\n".join(subs)
            + f'\n[resource]\nanimations = [{anim_txt}]\n')


def stage_pack(args, report: dict, stage_dir: Path) -> dict:
    lane_dirs = {"a": Path(args.a), "b": Path(args.b)}
    spec = report["runtime"]["action_spec"]
    files = []
    for state, row in report["remap"]["rows"].items():
        lane, action = STATES[state][0], row["action"]
        idxs = row["frame_indices"]
        cells = {}
        for d in DIRS8:
            for out_col, src_idx in enumerate(idxs):
                fp = frame_paths(lane_dirs[lane], state, d, src_idx)
                # Pack the MC-order recomposite, not the shipped composite
                # file; audit already proved they are pixel-identical.
                cells[(d, out_col)] = recomposite(fp["layers_cell"], CELL)
        for half, dirs in ((0, HALF0), (1, HALF1)):
            page = Image.new("RGBA", (len(idxs) * CELL[0], 4 * CELL[1]),
                             (0, 0, 0, 0))
            for r, d in enumerate(dirs):
                for c in range(len(idxs)):
                    page.paste(cells[(d, c)], (c * CELL[0], r * CELL[1]))
            rel = f"assets/characters/split/elyra_{action}_body_dirhalf{half}.png"
            dest = stage_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            page.save(dest)
            files.append(rel)
            # pixel-verify staged page against recomposites
            back = Image.open(dest).convert("RGBA")
            for r, d in enumerate(dirs):
                for c in range(len(idxs)):
                    crop = back.crop((c * CELL[0], r * CELL[1],
                                      (c + 1) * CELL[0], (r + 1) * CELL[1]))
                    assert crop.tobytes() == cells[(d, c)].tobytes(), rel
        whole = Image.new("RGBA", (len(idxs) * CELL[0], 8 * CELL[1]),
                          (0, 0, 0, 0))
        for r, d in enumerate(DIRS8):
            for c in range(len(idxs)):
                whole.paste(cells[(d, c)], (c * CELL[0], r * CELL[1]))
        rel = f"assets/characters/elyra_ch1/atlas/elyra_{action}_body.png"
        dest = stage_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        whole.save(dest)
        files.append(rel)
        rel = f"assets/characters/split/elyra_{action}_body_dirhalf_spriteframes.tres"
        dest = stage_dir / rel
        dest.write_text(tres_text(action, len(idxs), row["staged_fps"],
                                  spec[action]["loop"]))
        files.append(rel)
    # sword/scythe alias .tres re-pointed at new dual halves, speeds kept
    atk = report["remap"]["rows"]["attack"]
    for alias in ("attack_sword", "attack_scythe"):
        rel = f"assets/characters/split/elyra_{alias}_body_dirhalf_spriteframes.tres"
        dest = stage_dir / rel
        txt = tres_text(alias, len(atk["frame_indices"]),
                        spec[alias]["fps"], spec[alias]["loop"])
        txt = txt.replace(f"elyra_{alias}_body_dirhalf",
                          "elyra_attack_dual_body_dirhalf")
        dest.write_text(txt)
        files.append(rel)
    manifest = {
        "candidate_sha256_tree": report["candidate"]["sha256_tree"],
        "remap_mode": report["remap"]["mode"],
        "remap_rows": report["remap"]["rows"],
        "files": {rel: sha256_file(stage_dir / rel) for rel in sorted(files)},
        "pixel_verify": "PASS (every staged dir-half cell == MC-order "
                        "recomposite)",
        "not_staged": ["portraits (no runtime slot; separate decision)",
                       "masters/layers (authoring evidence, never resident)",
                       ".import files (engine re-import regenerates; "
                       "never hand-forge uid/ctex)"],
    }
    (stage_dir / "stage-manifest.json").write_text(
        json.dumps(manifest, indent=1))
    return manifest


# ---------------------------------------------------------------- apply
CODE_EDITS = [
    # (relative path, description, builder(report) -> [(old, new), ...])
    ("scripts/hd2d/elyra_hd2d_controller.gd", "ACTION_SPEC frames/fps"),
    ("scripts/world/cast_residency.gd", "ELYRA_ACTION_RGBA_MIB"),
    ("scripts/hd2d/shard_metadata.gd", "FRAMES_PER_ACTION"),
]


def code_edit_pairs(report: dict) -> dict[str, list[tuple[str, str]]]:
    spec = report["runtime"]["action_spec"]
    rows = report["remap"]["rows"]
    pairs: dict[str, list[tuple[str, str]]] = {p: [] for p, _ in CODE_EDITS}
    for row in rows.values():
        a = row["action"]
        old = spec[a]
        if row["staged_frames"] != old["frames"] or \
                row["staged_fps"] != old["fps"]:
            pairs[CODE_EDITS[0][0]].append((
                f'"{a}": [{old["frames"]}, {old["fps"]}, '
                f'{"true" if old["loop"] else "false"}]',
                f'"{a}": [{row["staged_frames"]}, {row["staged_fps"]}, '
                f'{"true" if old["loop"] else "false"}]'))
            pairs[CODE_EDITS[2][0]].append((
                f'"{a}": {old["frames"]}', f'"{a}": {row["staged_frames"]}'))
    for alias in ("attack_sword", "attack_scythe"):
        old, new = spec[alias]["frames"], rows["attack"]["staged_frames"]
        if new != old:
            pairs[CODE_EDITS[2][0]].append(
                (f'"{alias}": {old}', f'"{alias}": {new}'))
    planner_old = report["residency"]["planner_old_mib"]
    planner_new = report["residency"]["planner_new_mib"]
    for key in planner_old:
        if planner_new[key] != planner_old[key]:
            pairs[CODE_EDITS[1][0]].append(
                (f'"{key}": {planner_old[key]}', f'"{key}": {planner_new[key]}'))
    return pairs


def apply_pack(args, report: dict, stage_dir: Path) -> int:
    refusals = []
    if report["verdict"] != "PASS":
        refusals.append(f"machine audit verdict {report['verdict']} "
                        f"({len([c for c in report['checks'] if c['status']=='FAIL'])} FAIL)")
    manifest_path = stage_dir / "stage-manifest.json"
    manifest = None
    if not manifest_path.exists():
        refusals.append(f"no staged pack at {stage_dir} "
                        f"(run --stage after audit PASS)")
    else:
        manifest = json.loads(manifest_path.read_text())
        if manifest["candidate_sha256_tree"] != report["candidate"]["sha256_tree"]:
            refusals.append("staged pack candidate hash != current candidate "
                            "hash (stale stage; re-audit + re-stage)")
        for rel, digest in manifest["files"].items():
            p = stage_dir / rel
            if not p.exists() or sha256_file(p) != digest:
                refusals.append(f"staged file missing/changed: {rel}")
    criteria = None
    if not args.criteria_file:
        refusals.append("no --criteria-file (artist/QC/validator PASS + "
                        "asset go not recorded)")
    else:
        criteria = json.loads(Path(args.criteria_file).read_text())
        for gate in ("artist", "qc", "validator"):
            if criteria.get(gate) != "PASS":
                refusals.append(f"criteria gate {gate}="
                                f"{criteria.get(gate)!r} (need PASS)")
        if criteria.get("asset_go") is not True:
            refusals.append("criteria asset_go is not true")
        if criteria.get("candidate_sha256_tree") != \
                report["candidate"]["sha256_tree"]:
            refusals.append("criteria candidate hash != current candidate "
                            "hash (PASS was for different pixels)")
    if not args.confirm_apply:
        refusals.append("--confirm-apply not given")
    pairs = code_edit_pairs(report) if args.apply_code else {}
    game = Path(args.game_root)
    if args.apply_code and not refusals:
        for rel, edits in pairs.items():
            text = (game / rel).read_text()
            for old, _new in edits:
                if text.count(old) != 1:
                    refusals.append(f"code edit preflight: {rel} pattern "
                                    f"{old!r} found {text.count(old)}x "
                                    f"(need exactly 1); refusing all")
    if refusals:
        print("APPLY REFUSED:")
        for r in refusals:
            print(f"  - {r}")
        print("No game files were written.")
        return 3
    backup = Path(args.out) / "apply-backup"
    backup.mkdir(parents=True, exist_ok=True)
    log = []
    for rel in manifest["files"]:
        dest = game / rel
        assert game.resolve() in dest.resolve().parents, rel
        if dest.exists():
            b = backup / rel
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, b)
            log.append(f"backup {rel} sha256={sha256_file(dest)[:16]}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(stage_dir / rel, dest)
        log.append(f"applied {rel}")
    for rel, edits in pairs.items():
        p = game / rel
        b = backup / rel
        b.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, b)
        text = p.read_text()
        for old, new in edits:
            text = text.replace(old, new)
            log.append(f"code {rel}: {old} -> {new}")
        p.write_text(text)
    (Path(args.out) / "apply-log.txt").write_text("\n".join(log) + "\n")
    print(f"APPLIED {len(manifest['files'])} files to {game}; "
          f"backup+log in {args.out}. Still owed: engine re-import, "
          f"shard_forms poses, manifest/spec mirrors, test re-pins, "
          f"in-engine capture, independent QC of applied tree.")
    return 0


# ---------------------------------------------------------------- report
def write_report(args, report: dict):
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(report, indent=1))
    lines = [
        f"# Elyra integrate audit — verdict {report['verdict']}",
        "",
        f"Candidate A `{report['candidate']['a']}`  ",
        f"Candidate B `{report['candidate']['b']}`  ",
        f"Candidate tree sha256 `{report['candidate']['sha256_tree']}` "
        f"({report['candidate']['files_hashed']} files)",
        "",
        "## Checks",
        "",
        "| id | status | detail |",
        "|---|---|---|",
    ]
    for c in report["checks"]:
        lines.append(f"| {c['id']} | {c['status']} | {c['detail']} |")
    r = report["residency"]
    lines += [
        "", "## Remap (candidate -> staged vs runtime)", "",
        report["remap"]["summary"],
        "", "## Residency impact (RGBA MiB, cell pages)", "",
        "| action | class | frames old->new | MiB old->new |",
        "|---|---|---|---|",
    ]
    for a, v in r["per_action"].items():
        lines.append(f"| {a} | {v['class']} | {v['old_frames']}->"
                     f"{v['new_frames']} | {v['old_mib']:.0f}->"
                     f"{v['new_mib']:.0f} |")
    lines += [
        "",
        f"Resident body {r['resident_old_mib']:.0f} -> "
        f"{r['resident_new_mib']:.0f} MiB; all-loaded "
        f"{r['all_old_mib']:.0f} -> {r['all_new_mib']:.0f} MiB; "
        f"loco+ult {r['loco_ult_new_mib']:.0f} vs cap {r['cap_mib']:.0f} "
        f"MiB; widest dir-half dim {r['max_page_dim']}; shard pose "
        f"entries {r['shard_entries_old']} -> {r['shard_entries_new']} "
        f"(poses for new frames must be re-authored or explicitly "
        f"clamped); planner {r['planner_old_mib']} -> "
        f"{r['planner_new_mib']}; portraits if loaded "
        f"{r['portraits_if_loaded_mib']} MiB (not staged).",
        "",
        "## NOT RUN (never upgraded by this audit)",
        "",
        *[f"- {g}" for g in report["gates_not_run"]],
        "",
    ]
    (out / "report.md").write_text("\n".join(lines))


# ---------------------------------------------------------------- self-test
def self_test() -> int:
    """Synthetic PASS candidate + fake game tree; proves stage/apply and
    refusal paths. Writes only to a temp dir."""
    tmp = Path(tempfile.mkdtemp(prefix="elyra-cycle22-selftest-"))
    palette = {"count": 128,
               "colours": ["#%02x%02x%02x" % (i, i, i) for i in range(128)]}
    colour = (10, 10, 10, 255)
    for lane, states in (("a", ["idle", "walk", "hurt", "death"]),
                         ("b", ["attack"])):
        root = tmp / f"cycle22-{lane}"
        root.mkdir(parents=True)
        (root / "palette_cycle22.json").write_text(json.dumps(palette))
        for state in states:
            n = STATES[state][2]
            for d in DIRS8:
                for idx in range(n):
                    fp = frame_paths(root, state, d, idx)
                    fp["cell"].parent.mkdir(parents=True, exist_ok=True)
                    (fp["cell"].parent / "layers").mkdir(exist_ok=True)
                    for size, layers, comp in (
                            (CELL, fp["layers_cell"], fp["cell"]),
                            (MASTER, fp["layers_master"], fp["master"])):
                        img = Image.new("RGBA", size, (0, 0, 0, 0))
                        for layer in MC_ORDER:
                            limg = Image.new("RGBA", size, (0, 0, 0, 0))
                            if layer == "body":
                                for y in range(size[1] - 16, size[1] - 8):
                                    for x in range(8, 24):
                                        limg.putpixel((x, y), colour)
                            # feet bottom: cell 368, master 736
                            limg.save(layers[layer], compress_level=1)
                            img.alpha_composite(limg)
                        img.save(comp, compress_level=1)
    # feet band: body block bottom is cell 376 -> shift: rebuild check
    # (synthetic block y 368..375 gives bbox bottom 376, outside 368±4;
    #  adjust by painting rows 360..367 instead)
    # -- simpler: patch all body layers + composites
    for lane, states in (("a", ["idle", "walk", "hurt", "death"]),
                         ("b", ["attack"])):
        root = tmp / f"cycle22-{lane}"
        for state in states:
            for d in DIRS8:
                for idx in range(STATES[state][2]):
                    fp = frame_paths(root, state, d, idx)
                    for size, layers, comp, bottom in (
                            (CELL, fp["layers_cell"], fp["cell"], 368),
                            (MASTER, fp["layers_master"], fp["master"], 736)):
                        body = Image.new("RGBA", size, (0, 0, 0, 0))
                        for y in range(bottom - 8, bottom):
                            for x in range(8, 24):
                                body.putpixel((x, y), colour)
                        body.save(layers["body"], compress_level=1)
                        img = Image.new("RGBA", size, (0, 0, 0, 0))
                        img.alpha_composite(body)
                        img.save(comp, compress_level=1)
    pdir = tmp / "cycle22-b" / "portraits"
    for i in range(1, 9):
        stem = f"elyra_expr{i:02d}_test"
        for sub in ("base", "halo-layer", "composite", "runtime256"):
            (pdir / sub).mkdir(parents=True, exist_ok=True)
        img = Image.new("RGBA", (512, 720), colour)
        img.save(pdir / "base" / f"{stem}_base_512x720.png")
        Image.new("RGBA", (512, 720), (0, 0, 0, 0)).save(
            pdir / "halo-layer" / f"{stem}_halo_512x720.png")
        img.save(pdir / "composite" / f"{stem}_512x720.png")
        Image.new("RGBA", (256, 360), colour).save(
            pdir / "runtime256" / f"{stem}_256x360.png")
    # fake game tree: copy the three parsed files verbatim
    game = tmp / "game"
    for rel in ("scripts/hd2d/elyra_hd2d_controller.gd",
                "scripts/world/cast_residency.gd",
                "scripts/hd2d/shard_metadata.gd"):
        dest = game / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO / "game" / rel, dest)

    class Args:  # minimal namespace
        pass
    args = Args()
    args.a, args.b = str(tmp / "cycle22-a"), str(tmp / "cycle22-b")
    args.game_root, args.out = str(game), str(tmp / "out")
    args.expect, args.remap, args.fps = [], [], []
    args.remap_mode = "adopt"
    args.criteria_file, args.confirm_apply, args.apply_code = None, False, True
    audit, report = run_audit(args)
    write_report(args, report)
    assert report["verdict"] == "PASS", report["checks"]
    manifest = stage_pack(args, report, tmp / "staged")
    assert len(manifest["files"]) == 5 * 4 + 2, manifest["files"]
    # refusal: no criteria file
    rc = apply_pack(args, report, tmp / "staged")
    assert rc == 3, rc
    # refusal: criteria PASS but wrong candidate hash
    crit = {"artist": "PASS", "qc": "PASS", "validator": "PASS",
            "asset_go": True, "candidate_sha256_tree": "0" * 64}
    (tmp / "criteria.json").write_text(json.dumps(crit))
    args.criteria_file, args.confirm_apply = str(tmp / "criteria.json"), True
    assert apply_pack(args, report, tmp / "staged") == 3
    # success: correct hash, fake game tree only
    crit["candidate_sha256_tree"] = report["candidate"]["sha256_tree"]
    (tmp / "criteria.json").write_text(json.dumps(crit))
    assert apply_pack(args, report, tmp / "staged") == 0
    ctrl = (game / "scripts/hd2d/elyra_hd2d_controller.gd").read_text()
    assert '"walk": [8, 8.0, true]' in ctrl, "ACTION_SPEC walk not edited"
    assert (game / "assets/characters/split/"
            "elyra_walk_body_dirhalf0.png").exists()
    print(f"SELF-TEST PASS (synthetic tree {tmp}; real game/ untouched)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--a", default=str(EVIDENCE.parent / "elyra-cycle22-a"))
    ap.add_argument("--b", default=str(EVIDENCE.parent / "elyra-cycle22-b"))
    ap.add_argument("--game-root", default=str(REPO / "game"))
    ap.add_argument("--out", default=str(EVIDENCE / "audit-cycle22"))
    ap.add_argument("--expect", action="append",
                    help="state=frames override, e.g. walk=8")
    ap.add_argument("--remap-mode", choices=["adopt", "downsample"])
    ap.add_argument("--remap", action="append",
                    help="state=i,j,k explicit frame indices (downsample)")
    ap.add_argument("--fps", action="append", help="state=fps override")
    ap.add_argument("--stage", metavar="DIR",
                    help="pack staged set into DIR (refuses on audit FAIL)")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--apply-code", action="store_true",
                    help="with --apply: exact-pattern code/data edits")
    ap.add_argument("--criteria-file")
    ap.add_argument("--confirm-apply", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    audit, report = run_audit(args)
    write_report(args, report)
    for c in report["checks"]:
        print(f"{c['status']:4} {c['id']}: {c['detail']}")
    print(f"VERDICT {report['verdict']} "
          f"({len(audit.fails)} FAIL) report in {args.out}")
    if args.stage:
        if report["verdict"] != "PASS":
            print(f"STAGE REFUSED: audit FAIL; nothing packed into "
                  f"{args.stage}")
            return 3
        manifest = stage_pack(args, report, Path(args.stage))
        print(f"STAGED {len(manifest['files'])} files into {args.stage} "
              f"(pixel-verify PASS)")
    if args.apply:
        stage_dir = Path(args.stage) if args.stage else EVIDENCE / "staged"
        return apply_pack(args, report, stage_dir)
    return 0 if report["verdict"] == "PASS" else 2


if __name__ == "__main__":
    sys.exit(main())
