#!/usr/bin/env python3
"""Cycle11 cast residency model (Q-10/Q-11/Q-12), read-only.

Verifies the per-state group costs hardcoded in
scripts/world/cast_residency.gd against the real .tres/PNG
geometry, then prices residency scenarios under each Q-10
compression option. RGBA MiB = decoded w*h*4; NOT device VRAM.
Compression divisors: lossless 1, ASTC 4x4 / ETC2 RGBA8 4
(128-bit block per 4x4 px = 1 B/px), ASTC 6x6 9
(128/36 B/px), ASTC 8x8 16 (rejected for pixel/alpha, shown
only to bound the argument). Exit 0 iff model self-checks
pass; residency verdicts are printed data, not the exit code.
"""
import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import residency_audit as ra  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CELL_MIB = 256 * 384 * 4 / 1048576  # 0.375
# D27 (Neonyne cycle16): NO hard RAM cap. ~512 MiB resident
# sprites GUIDE (supersedes D23 256 max-safe), full game
# ~1.5-2 GB guide; target 12 GB RAM class first, do not use
# it all, leave headroom. Over-guide = optimize/stream,
# not a FAIL gate solely on budget (914.23 is over guide).
GUIDE = 512.0
MAX_SAFE = GUIDE  # compat alias; 'max-safe' retired by D27
TARGET = HARD = MAX_SAFE  # target retired; names kept for compat
DIVISORS = [("lossless", 1.0), ("ASTC4x4/ETC2-RGBA", 4.0),
            ("ASTC6x6", 9.0), ("ASTC8x8(rejected)", 16.0)]
# Planner caps (cast_residency.gd); kept in sync by check below.
ELYRA_CAP, CAST_CAP, OVERHEAD = 54.0, 72.0, 37.47

checks = []


def check(name, ok, detail=""):
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")


def tres_states(path):
    """state -> frame-cell count, from <state>_<dir> anim names
    and AtlasTexture region count (must agree)."""
    text = path.read_text()
    names = re.findall(r'"name": &"([^"]+)"', text)
    regions = re.findall(r"region = Rect2\(", text)
    # Each animation dict is {"frames": [...], "name": &"..."},
    # so texture refs BEFORE a name belong to that animation.
    per_state = collections.Counter()
    prev_end = 0
    for m in re.finditer(r'"name": &"([^"]+)"', text):
        state = m.group(1).rsplit("_", 1)[0]
        per_state[state] += text[prev_end:m.start()].count(
            '"texture": SubResource')
        prev_end = m.end()
    return per_state, len(names), len(regions)


def main():
    cast_dir = ROOT / "assets/characters/cast_ch1"
    wired = {}  # set_id -> (page_mib, {state: mib})
    for tres in sorted(cast_dir.glob("*_spriteframes.tres")):
        stem = tres.name[:-len("_spriteframes.tres")]
        if not (stem.endswith("_cast8dir")
                or stem.endswith("_core8dir")):
            continue
        set_id = stem.rsplit("_", 1)[0]
        text = tres.read_text()
        png = re.search(r'path="res://([^"]+)"', text).group(1)
        with Image.open(ROOT / png) as img:
            w, h = img.size
        per_state, n_anim, n_regions = tres_states(tres)
        state_mib = {s: n * CELL_MIB for s, n in per_state.items()}
        wired[set_id] = (w * h * 4 / 1048576, state_mib, (w, h))
        check(f"tres_cells_match_page:{set_id}",
              abs(sum(state_mib.values())
                  - w * h * 4 / 1048576) < 0.01
              and sum(per_state.values()) == n_regions,
              f"page={w}x{h} {w*h*4/1048576:.1f}MiB "
              f"anims={n_anim} states="
              f"{dict(sorted(state_mib.items()))}")
    check("wired_cast_sets", len(wired) == 11,
          f"{len(wired)} sets (3 named + 8 enemy)")
    cast_total = sum(v[0] for v in wired.values())
    phases = 2048 * 2304 * 4 / 1048576
    check("cast_always_516", abs(cast_total + phases - 516.0) < 0.01,
          f"wired={cast_total:.2f} + boss_phases={phases:.2f} "
          f"= {cast_total + phases:.2f} MiB")

    # Elyra body pages: per-action already; resident/streamed
    # split mirrors elyra_hd2d_controller.gd constants.
    elyra = {}
    for png in sorted((ROOT / "assets/characters/elyra_ch1/atlas")
                      .glob("elyra_*_body.png")):
        action = png.name[len("elyra_"):-len("_body.png")]
        with Image.open(png) as img:
            elyra[action] = img.size[0] * img.size[1] * 4 / 1048576
    resident = ["idle", "walk", "run", "dash", "hurt", "talk",
                "kneel"]
    streamed = ["attack_dual", "ultimate", "death"]  # sword/
    # scythe alias attack_dual's page, counted once.
    check("elyra_body_141", abs(sum(elyra.values()) - 141.0) < 0.01,
          f"12 actions {sum(elyra.values()):.2f} MiB")
    elyra_res = sum(elyra[a] for a in resident)
    elyra_str = sum(elyra[a] for a in streamed)
    check("elyra_resident_streamed",
          abs(elyra_res - 75.0) < 0.01 and abs(elyra_str - 42.0) < 0.01,
          f"resident={elyra_res:.2f} streamed_distinct="
          f"{elyra_str:.2f} (per-crystal shards, baked 141.01 "
          f"not loaded by default)")

    # Planner constants must match this file / the .gd source.
    gd = (ROOT / "scripts/world/cast_residency.gd").read_text()
    for const, val in [("ELYRA_CAP_RGBA_MIB", ELYRA_CAP),
                       ("CAST_CACHE_CAP_RGBA_MIB", CAST_CAP),
                       ("OVERHEAD_RESERVE_RGBA_MIB", OVERHEAD)]:
        m = re.search(rf"const {const} := ([\d.]+)", gd)
        check(f"planner_const:{const}",
              m is not None and abs(float(m.group(1)) - val) < 0.001,
              f"gd={m.group(1) if m else 'missing'} model={val}")

    # Audit rerun numbers (same collect() the audit uses).
    rows = ra.collect()
    shipped = [r for r in rows if r["shipped"]]
    print(f"\nshipped={len(shipped)} tex "
          f"{sum(r['rgba_mib'] for r in shipped):.2f} MiB RGBA; "
          f"oversize>2048 pages="
          f"{sum(1 for r in shipped if max(r['w'], r['h']) > 2048 and not r['path'].startswith('assets/models/'))}")

    # --- Scenarios (RGBA-equivalent MiB, overhead included) ---
    # S1 runtime-credited current code: Elyra resident 75 (+42
    # streamed in combat), whole .tres pages for whoever is
    # bound. Town: 3 named (90) + 6 detailed lazy all-in-town
    # (72). Combat: 4 archetype sets co-present (72+72+30+30).
    s1_town = elyra_res + 90.0 + 72.0 + OVERHEAD
    s1_combat = elyra_res + elyra_str + 204.0 + OVERHEAD
    s1_boss = elyra_res + elyra_str + 30.0 + OVERHEAD
    # S2 per-state bounded design: planner caps, worst case.
    s2 = ELYRA_CAP + CAST_CAP + OVERHEAD
    scenarios = [
        ("S0 audit static always (cycle10-16)", 914.23),
        ("S1 current code, town bound", s1_town),
        ("S1 current code, combat 4 archetypes", s1_combat),
        ("S1 current code, boss only", s1_boss),
        ("S2 per-state caps 54+72+37.47", s2),
    ]
    print("\nscenario | " + " | ".join(n for n, _ in DIVISORS)
          + "  (MiB vs D27 guide ~512, not a hard gate; was D23 256)")
    for name, rgba in scenarios:
        cells = []
        for _, div in DIVISORS:
            v = rgba / div
            verdict = "PASS" if v <= MAX_SAFE else "OVER-GUIDE"
            cells.append(f"{v:7.2f} {verdict}")
        print(f"{name:42s} RGBA={rgba:7.2f} | "
              + " | ".join(cells))

    # Mixed Q-10 adoption (recommended shape): ASTC4 on cast/
    # Elyra + model/registry/region textures only; UI/world/
    # other overhead stays lossless. Overhead split from the
    # cycle10 breakdown: UI 18.40 + world 2.50 + other 0.06
    # lossless; models/other 9.88 + Briarford 4.19 + worst
    # region 2.44 compressed.
    mixed = (ELYRA_CAP + CAST_CAP) / 4.0 + 20.96 + 16.51 / 4.0
    cast_only = (ELYRA_CAP + CAST_CAP) / 4.0 + OVERHEAD
    print(f"\nS2 mixed ASTC4 (cast+models only, UI lossless): "
          f"{mixed:.2f} MiB "
          f"{'PASS' if mixed <= MAX_SAFE else 'OVER-GUIDE'} vs guide 512")
    print(f"S2 cast-only ASTC4 (all overhead lossless): "
          f"{cast_only:.2f} MiB "
          f"{'PASS' if cast_only <= MAX_SAFE else 'OVER-GUIDE'} vs guide 512")
    # D23 master/cell guard (unchanged by D27): masters authored
    # 512x768 in a 256x384 runtime cell. If 512 masters were
    # resident instead of downsampled/packed 256 cells,
    # Elyra+cast caps quadruple: 541.47 is over the 512 guide.
    s2_master_resident = (ELYRA_CAP + CAST_CAP) * 4.0 + OVERHEAD
    print(f"S2 if 512x768 masters resident (not 256 cells): "
          f"{s2_master_resident:.2f} MiB "
          f"{'PASS' if s2_master_resident <= MAX_SAFE else 'OVER-GUIDE'} "
          f"vs guide 512 (masters must not ship resident)")

    # Per-state page dims vs the 2048 rule. Dir-half layout as
    # built by tools/page_split.py (cycle14): frames/dir cols x
    # 4 dir rows per half -- zero padding, so the two halves
    # sum to exactly the planner state cost. (An 8-col stream
    # pack would pad odd-frame states, e.g. attack halves
    # 2048x1536 = 24 MiB vs the 21 MiB planner cost.)
    print("\nper-state tight pack (8 dirs x frames/dir cells):")
    for state, frames in [("idle", 4), ("walk", 6), ("attack", 7),
                          ("hurt", 2), ("death", 5), ("talk", 6)]:
        w, h = 8 * 256, frames * 384
        half_w, half_h = frames * 256, 4 * 384
        print(f"  {state:7s} {w}x{h} "
              f"{'<=2048' if max(w, h) <= 2048 else '>2048'}; "
              f"dir-half split {half_w}x{half_h} "
              f"{'<=2048' if max(half_w, half_h) <= 2048 else '>2048'}"
              f"  ({8 * frames * CELL_MIB:.1f} MiB)")

    print(json.dumps({
        "wired_cast_mib": round(cast_total + phases, 2),
        "elyra_resident_mib": elyra_res,
        "elyra_streamed_mib": elyra_str,
        "s1_town": round(s1_town, 2),
        "s1_combat": round(s1_combat, 2),
        "s1_boss": round(s1_boss, 2),
        "s2_rgba": s2,
        "s2_astc4": round(s2 / 4, 2),
        "max_safe_mib": MAX_SAFE, "guide_mib": GUIDE,
        "s2_lossless_verdict": "PASS" if s2 <= MAX_SAFE else "OVER-GUIDE",
        "s1_town_verdict": "PASS" if s1_town <= MAX_SAFE else "OVER-GUIDE",
        "s1_combat_verdict": "PASS" if s1_combat <= MAX_SAFE else "OVER-GUIDE",
        "s2_master_resident_mib": round(s2_master_resident, 2),
        "model_checks": f"{sum(checks)}/{len(checks)} PASS",
    }))
    print(f"{sum(checks)}/{len(checks)} model checks PASS")
    return 0 if all(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
