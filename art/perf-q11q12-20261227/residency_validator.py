#!/usr/bin/env python3
"""Validator-enforceable Q-11 residency check. Input: manifest JSON
{"classes_mib": {class: mib,...}, "cell_unique_mib": [per resident cell],
 "hysteresis_cell_unique_mib": [...], "render_targets_mib": n,
 "transient_mib": n, "resident_cells": n, "active_cells": n}
Exit 0 = within hard caps, 1 = hard breach, 2 = bad input.
Missing fields = NOT RUN for that check (never PASS)."""
import json, sys
BUDGET = {  # class: (target, hard) MiB — mirrors residency-budget.json
 "hero_body_shards_forms": (10, 12), "enemies_region_encounter": (10, 12),
 "boss_and_boss_vfx": (6, 8), "world_shared_region": (6, 8),
 "cell_unique_pool_aggregate": (8, 12), "combat_vfx_telegraphs": (6, 8),
 "ui_hud_portraits": (10, 12), "landmark_proxies": (2, 4),
 "misc_fonts_icons": (2, 4)}

def main(path):
    try: m = json.load(open(path))
    except Exception as e: print(f"BAD INPUT: {e}"); return 2
    fails, warns, notrun = [], [], []
    classes = m.get("classes_mib")
    if classes is None: notrun.append("classes_mib absent")
    else:
        for cls, (tgt, hard) in BUDGET.items():
            v = classes.get(cls)
            if v is None: notrun.append(f"{cls} absent"); continue
            if v > hard: fails.append(f"{cls} {v} > hard {hard} MiB")
            elif v > tgt: warns.append(f"{cls} {v} > target {tgt} MiB")
        total = sum(classes.get(c, 0) for c in BUDGET)
        if total > 80: fails.append(f"resident textures {total:.1f} > hard 80 MiB")
        elif total > 64: warns.append(f"resident textures {total:.1f} > target 64 MiB")
    cu = m.get("cell_unique_mib")
    if cu is None: notrun.append("cell_unique_mib absent")
    else:
        if cu and max(cu) > 8: fails.append(f"single cell unique {max(cu)} > hard 8 MiB")
        if sum(cu) > 12: fails.append(f"cell-unique aggregate {sum(cu):.1f} > hard 12 MiB")
        elif sum(cu) > 8: warns.append(f"cell-unique aggregate {sum(cu):.1f} > target 8 MiB")
    hy = m.get("hysteresis_cell_unique_mib")
    if hy is None: notrun.append("hysteresis_cell_unique_mib absent")
    elif any(v > 0 for v in hy): fails.append("hysteresis cell holds unique texture (cap 0)")
    for key, tgt, hard in [("render_targets_mib", 24, 32), ("transient_mib", 8, 16)]:
        v = m.get(key)
        if v is None: notrun.append(f"{key} absent")
        elif v > hard: fails.append(f"{key} {v} > hard {hard}")
        elif v > tgt: warns.append(f"{key} {v} > target {tgt}")
    if classes is not None and m.get("render_targets_mib") is not None and m.get("transient_mib") is not None:
        tot = sum(classes.get(c, 0) for c in BUDGET) + m["render_targets_mib"] + m["transient_mib"]
        if tot > 128: fails.append(f"textures+RT+transient {tot:.1f} > hard 128 MiB")
        elif tot > 96: warns.append(f"textures+RT+transient {tot:.1f} > target 96 MiB")
    for key, hard in [("resident_cells", 13), ("active_cells", 9)]:
        v = m.get(key)
        if v is None: notrun.append(f"{key} absent")
        elif v > hard: fails.append(f"{key} {v} > hard {hard}")
    for label, items in [("FAIL", fails), ("WARN", warns), ("NOT RUN", notrun)]:
        for i in items: print(f"{label}: {i}")
    verdict = "FAIL" if fails else ("PASS-WITH-WARNINGS" if warns else
              ("INCOMPLETE (NOT RUN checks present)" if notrun else "PASS"))
    print(f"VERDICT: {verdict}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) > 1 else 2)
