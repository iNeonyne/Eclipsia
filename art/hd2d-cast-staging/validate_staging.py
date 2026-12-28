#!/usr/bin/env python3
"""Lane D validator: manifest counts, alpha, staging-data consistency. Read-only on pack."""
import json, pathlib, sys
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent
PACK = HERE.parent / "hd2d-cast"
man = json.loads((PACK / "manifest.json").read_text())
st = json.loads((HERE / "staging.json").read_text())
fails, notes = [], []
def chk(cond, msg):
    (notes if cond else fails).append(("PASS " if cond else "FAIL ") + msg)

chk(len(man["entries"]) == 25, f"manifest entries=25 (got {len(man['entries'])})")
chk(len(st["entries"]) == 25, "staging entries=25")
chk([e["id"] for e in st["entries"]] == [e["id"] for e in man["entries"]], "ids 1:1 manifest order")
kinds = {}
for e in st["entries"]: kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
chk(kinds == {"named_npc": 3, "npc": 2, "townsfolk": 3, "enemy": 6, "boss": 3,
              "townsfolk_variant": 8}, f"kind counts {kinds}")
chk(len(st["briarford_npcs"]) == 8, "briarford slots=8")
chk(len(st["variant_slots_proposal"]) == 8, "variant slots=8")
chk(len(st["enemy_slots_proposal"]) == 7, "enemy+boss slots=7 (6 enemies + boss)")
chk(len(st["boss_phases"]) == 3, "boss phases=3")
covered = ({s["id"] for s in st["briarford_npcs"]} | {s["id"] for s in st["variant_slots_proposal"]}
           | {s["id"] for s in st["enemy_slots_proposal"]} | set(st["boss_phases"]))
chk(covered == {e["id"] for e in st["entries"]}, f"all 25 ids slotted (missing { {e['id'] for e in st['entries']} - covered })")

alpha_bad, size_bad, missing = [], [], []
for e in st["entries"]:
    for rel in [e["texture"], e["emissive"]] + (list(e["layers"].values()) if e["layers"] else []):
        if not rel: continue
        p = PACK / rel
        if not p.exists(): missing.append(rel); continue
        im = Image.open(p)
        if im.size != (768, 1024): size_bad.append((rel, im.size))
        a = im.getchannel("A")
        lo, hi = a.getextrema()
        # binary alpha: histogram only at 0 and 255
        hist = a.histogram()
        if lo != 0 or hi != 255 or sum(hist[1:255]) != 0: alpha_bad.append(rel)
        if e["emissive"] == rel and hist[255] == 0: alpha_bad.append(rel + " (empty emissive)")
chk(not missing, f"all referenced files exist (missing {missing})")
chk(not size_bad, f"all cells 768x1024 (bad {size_bad})")
chk(not alpha_bad, f"binary alpha + non-empty emissive (bad {alpha_bad})")
chk(sum(1 for e in st["entries"] if e["emissive"]) == 9, "emissive entries=9 (6 enemy + 3 boss)")
chk(sum(1 for e in st["entries"] if e["layers"]) == 17, "layered entries=17 (variants whole-sprite)")
for e in st["entries"]:
    if abs(e["pixel_size"] * e["sprite_h_px"] - e["world_h_m"]) > 0.01:
        fails.append(f"FAIL pixel_size*px != world_h for {e['id']}")
    if abs(e["foot_lift_m"] - 448 * e["pixel_size"]) > 0.001:
        fails.append(f"FAIL foot_lift for {e['id']}")
    if e["authored_dirs"] != ["S"]:
        fails.append(f"FAIL authored_dirs not S-only for {e['id']}")
notes.append("PASS pixel_size/foot_lift/authored-S consistent for all 25")
gd = (HERE / "cast_staging_data.gd").read_text()
chk(all(e["id"] in gd for e in st["entries"]), "generated .gd contains all 25 ids")
print("\n".join(notes + fails))
print("RESULT:", "FAIL" if fails else "PASS", f"({len(notes)} pass, {len(fails)} fail)")
sys.exit(1 if fails else 0)
