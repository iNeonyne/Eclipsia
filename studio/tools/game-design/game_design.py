#!/usr/bin/env python3
"""Validate an Eclipsia playable segment contract.

Design gate only: PASS means ready to wire, not playable/QC/locked.
"""
import json, sys
from pathlib import Path

def validate(seg):
    e = []
    for k in ("id","chapter","minutes","entry_flag","exit_flag","checkpoint","beats","flags","combat","quests","rewards","anti_generic","proof"):
        if k not in seg: e.append(f"missing {k}")
    if e: return e
    total = sum(b.get("minutes",0) for b in seg["beats"])
    if abs(total - seg["minutes"]) > 0.01: e.append(f"beat minutes {total} != segment {seg['minutes']}")
    for b in seg["beats"]:
        for k in ("id","verb","objective","flag_out"):
            if not b.get(k): e.append(f"beat {b.get('id')} missing {k}")
        if b.get("dialogue_boxes",0) > 12: e.append(f"beat {b.get('id')} dialogue >12 boxes")
    names = [f.get("name") for f in seg["flags"]]
    if len(names) != len(set(names)): e.append("duplicate flag producer")
    for f in seg["flags"]:
        for k in ("name","producer","consumer","save","values"):
            if not f.get(k): e.append(f"flag {f.get('name')} missing {k}")
        if f.get("choice") and not f.get("consume_by_value"):
            e.append(f"choice flag {f.get('name')} consumed by presence (fake choice)")
        if f.get("choice") and len(f.get("values",[])) < 2:
            e.append(f"choice flag {f.get('name')} needs >=2 values")
    for need in (seg["entry_flag"], seg["exit_flag"]):
        if need not in names: e.append(f"entry/exit flag {need} not in flags table")
    c = seg["combat"]
    if c.get("telegraph_color") != "RED": e.append("telegraph must be RED")
    if c.get("telegraph_sec",0) < 0.60: e.append("Ch1 telegraph <0.60s")
    if not c.get("shards_only_on_attack_active"): e.append("A-114 shards-only-on-active required")
    if not c.get("death_rule"): e.append("combat death/checkpoint rule missing")
    for q in seg["quests"]:
        for k in ("id","giver","objective","target","turn_in","payoff_flag","world_change"):
            if not q.get(k): e.append(f"quest {q.get('id')} missing {k} (no payoff/change = cut)")
    if seg["chapter"] == 1 and seg.get("chapter_rewards_total") != 2:
        e.append("Chapter 1 exactly 2 authored rewards")
    if len(seg["rewards"]) > 2: e.append("segment rewards >2")
    ag = seg["anti_generic"]
    for k in ("swap","remove_gimmick","blind_voice","cost","fake_choice"):
        if not ag.get(k): e.append(f"anti_generic missing {k}")
    if len(ag.get("mystery_hooks",[])) > 2: e.append("mystery load >2 hooks per segment")
    p = seg["proof"]
    if p.get("max_rounds",99) > 3: e.append("proof max_rounds >3")
    if not p.get("maker_ne_qc"): e.append("maker must != QC")
    if not p.get("temporal"): e.append("temporal proof required for motion/combat")
    cam = seg.get("camera",{})
    if cam and (cam.get("elevation_deg") != 35 or cam.get("yaw_deg") != 45):
        e.append("camera must be iso 35/45")
    return e

def main(argv):
    if len(argv) != 2:
        print("usage: game_design.py <segment.json>"); return 2
    seg = json.loads(Path(argv[1]).read_text())
    errs = validate(seg)
    if errs:
        print("FAIL"); [print("-", x) for x in errs]; return 1
    print(f"PASS {seg['id']} design contract (not playable/QC/locked)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
