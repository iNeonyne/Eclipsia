# Elyra cycle21 integrator dry-run

Candidate: `studio/evidence/elyra-cycle21`

## Checks
- [PASS] attack: 8 dirs present — dirs=['s', 'se', 'e', 'ne', 'n', 'nw', 'w', 'sw']
- [PASS] attack: uniform contiguous frames/dir — frames/dir={'s': 6, 'se': 6, 'e': 6, 'ne': 6, 'n': 6, 'nw': 6, 'w': 6, 'sw': 6}
- [PASS] attack: cell dims 256x384 — bad=[]
- [PASS] attack: master 512x768 present per frame — missing/bad=[] (masters never ship resident)
- [PASS] attack: feet bbox bottom within 368+/-4 (121 band) — bottoms=[368]
- [PASS] attack: no duplicate frames within a dir — dupes=[]
- [PASS] attack: 5 layers per frame (body/scarf/halo/core/weapon) — frames_with_layer_gaps=0
- [PASS] attack: layer recomposite == composite (master, exact) — mismatch=[]
- [PASS] attack: core layer empty on front/side dirs — core_front_px=0
- [PASS] attack: dir-half page <= 2048px both dims — half=1536x1536 whole=1536x3072 (whole page is export-excluded; halves ship)
- [PASS] hurt: 8 dirs present — dirs=['s', 'se', 'e', 'ne', 'n', 'nw', 'w', 'sw']
- [PASS] hurt: uniform contiguous frames/dir — frames/dir={'s': 4, 'se': 4, 'e': 4, 'ne': 4, 'n': 4, 'nw': 4, 'w': 4, 'sw': 4}
- [PASS] hurt: cell dims 256x384 — bad=[]
- [PASS] hurt: master 512x768 present per frame — missing/bad=[] (masters never ship resident)
- [PASS] hurt: feet bbox bottom within 368+/-4 (121 band) — bottoms=[368]
- [PASS] hurt: no duplicate frames within a dir — dupes=[]
- [PASS] hurt: 5 layers per frame (body/scarf/halo/core/weapon) — frames_with_layer_gaps=0
- [PASS] hurt: layer recomposite == composite (master, exact) — mismatch=[]
- [PASS] hurt: weapon layer empty outside attack (D26) — weapon_px=0
- [PASS] hurt: core layer empty on front/side dirs — core_front_px=0
- [PASS] hurt: dir-half page <= 2048px both dims — half=1024x1536 whole=1024x3072 (whole page is export-excluded; halves ship)
- [PASS] idle: 8 dirs present — dirs=['s', 'se', 'e', 'ne', 'n', 'nw', 'w', 'sw']
- [PASS] idle: uniform contiguous frames/dir — frames/dir={'s': 4, 'se': 4, 'e': 4, 'ne': 4, 'n': 4, 'nw': 4, 'w': 4, 'sw': 4}
- [PASS] idle: cell dims 256x384 — bad=[]
- [PASS] idle: master 512x768 present per frame — missing/bad=[] (masters never ship resident)
- [PASS] idle: feet bbox bottom within 368+/-4 (121 band) — bottoms=[368]
- [PASS] idle: no duplicate frames within a dir — dupes=[]
- [PASS] idle: 5 layers per frame (body/scarf/halo/core/weapon) — frames_with_layer_gaps=0
- [PASS] idle: layer recomposite == composite (master, exact) — mismatch=[]
- [PASS] idle: weapon layer empty outside attack (D26) — weapon_px=0
- [PASS] idle: core layer empty on front/side dirs — core_front_px=0
- [PASS] idle: dir-half page <= 2048px both dims — half=1024x1536 whole=1024x3072 (whole page is export-excluded; halves ship)
- [PASS] walk: 8 dirs present — dirs=['s', 'se', 'e', 'ne', 'n', 'nw', 'w', 'sw']
- [PASS] walk: uniform contiguous frames/dir — frames/dir={'s': 8, 'se': 8, 'e': 8, 'ne': 8, 'n': 8, 'nw': 8, 'w': 8, 'sw': 8}
- [PASS] walk: cell dims 256x384 — bad=[]
- [PASS] walk: master 512x768 present per frame — missing/bad=[] (masters never ship resident)
- [PASS] walk: feet bbox bottom within 368+/-4 (121 band) — bottoms=[367, 368]
- [PASS] walk: no duplicate frames within a dir — dupes=[]
- [PASS] walk: 5 layers per frame (body/scarf/halo/core/weapon) — frames_with_layer_gaps=0
- [PASS] walk: layer recomposite == composite (master, exact) — mismatch=[]
- [PASS] walk: weapon layer empty outside attack (D26) — weapon_px=0
- [PASS] walk: core layer empty on front/side dirs — core_front_px=0
- [PASS] walk: dir-half page <= 2048px both dims — half=2048x1536 whole=2048x3072 (whole page is export-excluded; halves ship)

## Deltas vs current wiring

| action | frames | fps kept | dur s now→cand | planner MiB now→cand | class | shard-meta frames |
|---|---|---|---|---|---|---|
| attack_dual | 4→6 | 14.0 | 0.286→0.429 | 12.0→18.0 | streamed | 4 |
| hurt | 3→4 | 10.0 | 0.3→0.4 | 9.0→12.0 | resident | 3 |
| idle | 4→4 | 6.0 | 0.667→0.667 | 12.0→12.0 | resident | 4 |
| walk | 4→8 | 8.0 | 0.5→1.0 | 12.0→24.0 | resident | 4 |

Resident body RGBA: 75.0 → 90.0 MiB; streamed delta +6.0 MiB; loco+ult 66.0 vs cap 54.0 (decision owed).

## Verdicts
- dry_run_checks: **NOT RUN (candidate not frozen; see candidate_frozen_window)**
- validator_tier_elyra: **NOT RUN by this lane (criteria in CRITERIA.md; cycle20 proxy logs exist in elyra-cycle20/validator-*.txt)**
- artist_look_identity: **NOT RUN (Neonyne verdict owed; no independent art-QC gate per AGENTS.md)**
- integrated_engine: **NOT RUN (no game/ edits in prep lane)**
- device_playtest_listening: **NOT RUN**
- independent_code_qc: **NOT RUN (owed; maker != QC)**
- stage_pack_pixel_verify: **FAIL**

Staged 18 files; pixel-verify errors: ['walk s/f4 half0', 'walk s/f5 half0', 'walk se/f3 half0', 'walk se/f4 half0', 'walk e/f3 half0', 'walk e/f4 half0', 'walk ne/f1 half0']
