#!/usr/bin/env python3
"""Add post-fix status columns to ledger82.csv (82 rows preserved).
Statuses are CANDIDATE/PARTIAL/MISSING only - no PASS claimed by maker.
Independent re-QC + user verdict owed. Final 0, Gate 0/18.
"""
import csv, os
ROOT = os.path.dirname(os.path.abspath(__file__))
# id -> (status_post_fix, evidence_post_fix)
POST = {}
def setr(ids, status, ev):
    for i in ids: POST[f"{i:02d}"] = (status, ev)
setr(range(1, 11), "CANDIDATE-postfix", "lane1-tiles candidates used in lane8 layout proof; re-QC owed")
setr(range(11, 17), "PARTIAL-postfix", "cliff/retaining/stairs/bridge_arch+rails visible in lane8 proof; engine collision owed")
setr([22, 23, 24, 25], "CANDIDATE-postfix", "lane2 image-gen houses (cottage/two-storey/inn/smithy A+B) distinct in lane8 layout; procedural-rule risk removed for proof set, re-QC owed")
setr(range(30, 39), "CANDIDATE-postfix", "lane3 props density pass in lane8 layout (47 props/trees)")
setr(range(40, 57), "PARTIAL-postfix", "lane4 people: 13 distinct townsfolk/cast in lane8 layout; full sets/verdict owed")
setr([72], "PARTIAL-postfix", "lane7 icons unchanged (QC78/76 pass set); Elyra/stun 32 weak noted")
setr([73], "PARTIAL-postfix", "lane7 HUD in proof_day/night; font spec added, engine/safe-area owed")
setr([74], "CANDIDATE-postfix", "lane7 NEW image-gen panel_inventory/settings/updater/pause + panels.json + FONT-SPEC.md (spec only, no font bundled)")
setr([75], "PARTIAL-postfix", "lane7 joystick knob re-paletted brass + smaller base/knob in proof; device touch NOT RUN")
setr([76], "CANDIDATE-postfix", "lane7 NEW pixel Cainos portraits x6, Elyra blue chest gem removed (0 saturated-blue chest px); painterly kept as variant")
setr([77], "PARTIAL-postfix", "lane7 grades unchanged; lane8 night grade+soft pools proof; Blazium LUT NOT RUN")
setr([78], "CANDIDATE-postfix", "lit windows registered in situ via lane2 *_night houses + lane7 07-lit-windows/registered_windows.json")
setr([79], "PARTIAL-postfix", "soft 2:1 iso pools (smooth falloff) lane7+lane8 night; <=8 real lights engine owed")
setr([80], "PARTIAL-postfix", "forge/hearth muted variants lane7 09-forge-hearth/*_muted.png; interior integration owed")
setr([81], "PARTIAL-postfix", "crystal muted variant lane7 10-crystal-glow/crystal_cluster_muted.png grounded in night proof")
setr([82], "PARTIAL-postfix", "shadow fade unchanged; pool-under-RED order proven lane7 proof_night (red centre RGB 186,59,46)")

rows = list(csv.DictReader(open(os.path.join(ROOT, "ledger82.csv"))))
assert len(rows) == 82, len(rows)
fields = [f for f in rows[0] if f not in ("status_post_fix", "evidence_post_fix")] + \
         ["status_post_fix", "evidence_post_fix"]
for r in rows:
    status, ev = POST.get(r["id"], (r["status"] + "-unchanged", "not touched by lane7/8 fix; re-QC owed"))
    r["status_post_fix"], r["evidence_post_fix"] = status, ev
with open(os.path.join(ROOT, "ledger82.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r["status_post_fix"] for r in rows))
