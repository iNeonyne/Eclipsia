# Elyra integrate audit — verdict FAIL

Candidate A `../elyra-cycle21-a`  
Candidate B `../elyra-cycle21-b`  
Candidate tree sha256 `e293c359bb8d9074950a7cb3f3d66570170997b703cc0ab8dc484f2989e1e5fa` (2306 files)

## Checks

| id | status | detail |
|---|---|---|
| runtime-parse | PASS | ACTION_SPEC/planner/shard parsed from game tree |
| palette-a | PASS | palette_cycle21.json: count=128 listed=128 unique=128 |
| palette-b | PASS | palette_cycle21.json: count=128 listed=128 unique=128 |
| palette-shared | FAIL | A/B colour sets identical=False; intersection 12/128, A-only 116, B-only 116 |
| frames-idle | PASS | idle (A -> idle): per-dir {'s': 4, 'se': 4, 'e': 4, 'ne': 4, 'n': 4, 'nw': 4, 'w': 4, 'sw': 4}, expected 4, contiguous=True |
| layers-idle | FAIL | MC order body/core/scarf/halo/weapon/effects; missing layer files: 32 frame(s) e.g. ['s/f0:weapon,effects', 's/f1:weapon,effects', 's/f2:weapon,effects'] |
| recomposite-idle | FAIL | cell exact 0/32, master exact 0/32 in MC order |
| palette-pixels-idle | PASS | off-own-palette px=0, semi-alpha px=0, off-other-lane-palette px=980228 |
| feet-idle | PASS | cell alpha bbox bottom values [368] (pivot band 368±4) |
| weapon-empty-idle | PASS | weapon layer non-empty on 0/32 frames (Idle-B ready exception needs artist/QC ruling, not integrator's) |
| frames-walk | PASS | walk (A -> walk): per-dir {'s': 8, 'se': 8, 'e': 8, 'ne': 8, 'n': 8, 'nw': 8, 'w': 8, 'sw': 8}, expected 8, contiguous=True |
| layers-walk | FAIL | MC order body/core/scarf/halo/weapon/effects; missing layer files: 64 frame(s) e.g. ['s/f0:weapon,effects', 's/f1:weapon,effects', 's/f2:weapon,effects'] |
| recomposite-walk | FAIL | cell exact 0/64, master exact 0/64 in MC order |
| palette-pixels-walk | PASS | off-own-palette px=0, semi-alpha px=0, off-other-lane-palette px=1969302 |
| feet-walk | PASS | cell alpha bbox bottom values [368] (pivot band 368±4) |
| weapon-empty-walk | PASS | weapon layer non-empty on 0/64 frames (Idle-B ready exception needs artist/QC ruling, not integrator's) |
| frames-hurt | PASS | hurt (A -> hurt): per-dir {'s': 4, 'se': 4, 'e': 4, 'ne': 4, 'n': 4, 'nw': 4, 'w': 4, 'sw': 4}, expected 4, contiguous=True |
| layers-hurt | FAIL | MC order body/core/scarf/halo/weapon/effects; missing layer files: 32 frame(s) e.g. ['s/f0:weapon,effects', 's/f1:weapon,effects', 's/f2:weapon,effects'] |
| recomposite-hurt | FAIL | cell exact 0/32, master exact 0/32 in MC order |
| palette-pixels-hurt | PASS | off-own-palette px=0, semi-alpha px=0, off-other-lane-palette px=919902 |
| feet-hurt | PASS | cell alpha bbox bottom values [368] (pivot band 368±4) |
| weapon-empty-hurt | PASS | weapon layer non-empty on 0/32 frames (Idle-B ready exception needs artist/QC ruling, not integrator's) |
| frames-death | PASS | death (A -> death): per-dir {'s': 4, 'se': 4, 'e': 4, 'ne': 4, 'n': 4, 'nw': 4, 'w': 4, 'sw': 4}, expected 4, contiguous=True |
| layers-death | FAIL | MC order body/core/scarf/halo/weapon/effects; missing layer files: 32 frame(s) e.g. ['s/f0:weapon,effects', 's/f1:weapon,effects', 's/f2:weapon,effects'] |
| recomposite-death | FAIL | cell exact 0/32, master exact 0/32 in MC order |
| palette-pixels-death | PASS | off-own-palette px=0, semi-alpha px=0, off-other-lane-palette px=711571 |
| feet-death | PASS | cell alpha bbox bottom values [368] (pivot band 368±4) |
| weapon-empty-death | PASS | weapon layer non-empty on 0/32 frames (Idle-B ready exception needs artist/QC ruling, not integrator's) |
| frames-attack | PASS | attack (B -> attack_dual): per-dir {'s': 6, 'se': 6, 'e': 6, 'ne': 6, 'n': 6, 'nw': 6, 'w': 6, 'sw': 6}, expected 6, contiguous=True |
| layers-attack | PASS | MC order body/core/scarf/halo/weapon/effects; missing layer files: 0 frame(s) |
| recomposite-attack | FAIL | cell exact 0/48, master exact 48/48 in MC order |
| palette-pixels-attack | PASS | off-own-palette px=0, semi-alpha px=0, off-other-lane-palette px=1401962 |
| feet-attack | PASS | cell alpha bbox bottom values [368] (pivot band 368±4) |
| portraits | PASS | {'found': 8, 'recomposite_exact': 8, 'off_palette_px': 0, 'runtime256': 8}; NOTE portraits are audit-only in this pack: runtime has one 256x256 portrait_elyra.png slot, no 8-expression 256x360 slot -- adoption is a separate decision |
| candidate-frozen | PASS | 2306 candidate files hashed sha256 tree e293c359bb8d9074...; tree unchanged during audit=True (re-hash at stage/apply must match) |
| remap-chosen | FAIL | no remap mode chosen: candidate counts != runtime counts for walk 8 vs runtime 4, hurt 4 vs runtime 3, attack 6 vs runtime 4; integrator must record --remap-mode adopt|downsample (+ fps decisions) before stage/apply |
| residency-pages | PASS | widest dir-half page dim 2048 (limit 2048); resident body 75->90 MiB, all-loaded 117->138 MiB, loco+ult 66 vs cap 54 MiB (cap/S2 decision owed if over) |

## Remap (candidate -> staged vs runtime)

no remap mode chosen: candidate counts != runtime counts for walk 8 vs runtime 4, hurt 4 vs runtime 3, attack 6 vs runtime 4; integrator must record --remap-mode adopt|downsample (+ fps decisions) before stage/apply

## Residency impact (RGBA MiB, cell pages)

| action | class | frames old->new | MiB old->new |
|---|---|---|---|
| idle | resident | 4->4 | 12->12 |
| walk | resident | 4->8 | 12->24 |
| run | resident | 4->4 | 12->12 |
| dash | resident | 3->3 | 9->9 |
| hurt | resident | 3->4 | 9->12 |
| talk | resident | 4->4 | 12->12 |
| attack_dual | streamed | 4->6 | 12->18 |
| attack_sword | streamed | 4->6 | 12->18 |
| attack_scythe | streamed | 4->6 | 12->18 |
| ultimate | streamed | 6->6 | 18->18 |
| kneel | resident | 3->3 | 9->9 |
| death | streamed | 4->4 | 12->12 |

Resident body 75 -> 90 MiB; all-loaded 117 -> 138 MiB; loco+ult 66 vs cap 54 MiB; widest dir-half dim 2048; shard pose entries 376 -> 464 (poses for new frames must be re-authored or explicitly clamped); planner {'idle': 12.0, 'walk': 12.0, 'run': 12.0, 'dash': 9.0, 'hurt': 9.0, 'talk': 12.0, 'kneel': 9.0, 'attack': 12.0, 'ultimate': 18.0, 'death': 12.0} -> {'idle': 12.0, 'walk': 24.0, 'run': 12.0, 'dash': 9.0, 'hurt': 12.0, 'talk': 12.0, 'kneel': 9.0, 'attack': 18.0, 'ultimate': 18.0, 'death': 12.0}; portraits if loaded 2.812 MiB (not staged).

## NOT RUN (never upgraded by this audit)

- artist look/identity
- independent QC
- validator --tier elyra (maker logs do not transfer)
- in-engine capture
- device/playtest/listening
