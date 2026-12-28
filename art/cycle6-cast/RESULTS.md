# Cycle 6 cast — results (candidate, Q4/Q6)

## Validator rerun (this pack, maker-run; independent QC must re-run)
Command: `python3 validate_cycle6_cast.py --self-test` in this folder.
Output: `validator-results.txt` — **PASS** (11 states, 9 skills,
pool=12), exit 0; self-test **8/8 mutations caught** (pool 6, Dual 3+3,
ult echo spawn, closed gap, solid hilt, purple weapon layer, shard
resize, skill shard leak).

Validator proves only the spec's countable internal consistency:
per-state exact freeze counts + size-class conservation (4L/5M/3S in
every state), gap floors + 25%-shrink arithmetic, morph tick contiguity
0–21, palette budgets/classification, 9 skill rows summing to 12,
no-solid-furniture flags, 16-direction/grayscale/background flags,
spec.md ↔ allocations.json agreement, superseded 6-shard/opaque-smear
rules not standing.

## Freeze-frame counts (spec §3, validator-enforced)
| State | Weapon | Orbit | Enhancement | Total countable |
|---|---|---|---|---|
| Orbit idle / morph mid | 0 | 12 | 0 | 12 |
| Dual idle / attack | 8 (4+4) | 4 | 0 | 12 |
| Dual ultimate | 8 (4+4) | 0 | 4 (2+2 phantom/wing) | 12 |
| Sword idle / attack | 9 (7+2 guard) | 3 | 0 | 12 |
| Sword ultimate | 9 | 0 | 3 (1 extension + 2 wing) | 12 |
| Scythe idle / attack | 10 (6 crescent + 4 shaft) | 2 | 0 | 12 |
| Scythe ultimate | 10 | 0 | 2 (1 extension + 1 wing) | 12 |

## NOT RUN (no claim made)
Art authoring/pixel validation (no frames exist yet), cast side-by-side
on 4 backgrounds, phone/grayscale/0.7 s readability, in-engine sorting/
playtest, device perf/thermal, audio listening, live integration,
compile, screenshots (OFF). Open: declared H/camera scale, 12 vs
integrated orbit layer, ramp/edge thresholds, assemble/scatter +
cooldown/buffer combat QC, smear alpha cap (spec §11).

Status remains **candidate, not final**; form art placeholder-only;
Gate 1A = Dual Blades + Dawnbrand only.
