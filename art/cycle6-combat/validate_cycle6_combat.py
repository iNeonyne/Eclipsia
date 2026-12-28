#!/usr/bin/env python3
"""Validator TEMPLATE for combat cycle packs. Copy per cycle, replace manifest.json.
Checks hash pins + spec arithmetic only. A PASS here is never 'final':
the NOT RUN block is printed unconditionally."""
import hashlib, json, sys
from pathlib import Path

pack = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
live = Path.home() / "workspace/Eclipsia"
m = json.loads((pack / "manifest.json").read_text())
fails = []
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

for rel, want in m["live_base"].items():
    check(f"live pin {rel}", (live / rel).exists() and sha(live / rel) == want)
for s in m["stack"]:
    check(f"step{s['step']} patch pin", sha(pack / s["patch"]) == s["patch_sha256"])
sp = m["shard_pool"]
check("pool sizes sum", sum(sp["sizes"].values()) == sp["total"])
for form, a in sp["forms"].items():
    check(f"{form} weapon+orbit=pool", a["weapon"] + a["orbit"] == sp["total"])
for form, parts in sp["ultimate"].items():
    check(f"{form} ult sums to pool, no echoes", sum(parts) == sp["total"] and sp["echo_shards"] == 0)
check("sheet mismatch flagged (reauthor)", sp["sheet_shards_per_cell_measured"] != sp["total"] and sp["sheet_reauthor_required"])
sm = m["smear"]
check("smear rule complete", all(sm[k] for k in
      ("segmented_per_shard", "under_shards", "under_telegraph_edges", "outer_boundary_equals_hit_arc")))
print("NOT RUN (never PASS): " + "; ".join(m["not_run"]))
print(f"RESULT: {'FAIL ' + str(fails) if fails else 'PASS (prep only, FAIL-final stands)'}")
sys.exit(1 if fails else 0)
