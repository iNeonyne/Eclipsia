# QC cycle8 — CAST8-05 per-crystal shards + CAST8-08 facing cleanup — 2026-12-28

Independent QC (maker ≠ QC; this lane made none of it). Repo
read-only except this evidence file; no git add/commit/push, no
code/asset edits. Inputs: `cast8-05-cycle8/README.md` (+
`autowork.log`), `cast8-08-cycle8/README.md`, qc-cycle5 G1–G4.
Look / capture / device / playtest / listening: **NOT RUN** —
no visual PASS claimed for either lane.

## Verdicts

- **CAST8-05 per-crystal shard layer: PASS (headless logic +
  residency accounting).** Look verdict still owed (uniform
  variant, unclipped reach, derived depth split are visual
  changes; baked flag reverts).
- **CAST8-08 facing cleanup (G1–G4 + hysteresis): PASS
  (headless logic).** Original CAST8-08 remainder (Elyra
  facing16 6°, legacy 2D/pose-helper dead paths) was out of
  this lane's narrowed scope and stays open, as maker stated.

## CAST8-05 checks

- **12-count invariant — verified independently.** Python
  recount of `elyra_shard_forms.json`: 376 entries, every entry
  exactly 12 shards, 4,512 total, `i` = 0..11 with no dupes in
  every entry, v1 fields only (`i,x,y,rot_deg,scale`) on all
  4,512 (v2 absent, as claimed), 34 centres out-of-cell.
  QC re-run of `test_cast8_05_per_crystal_shards`: 8 tests,
  1,216 passing asserts, 0 failing, exit 0 — covers 12 visible
  over 12 actions × 8 dirs and all 376 entries.
- **Pose/depth bands — verified by code read + tests.** Manual
  screen-right/up/normal basis (normal = right×up points toward
  camera, dot ≈ 1.0 with toward-camera axis, so front depth is
  genuinely toward camera); position/rotation/pixel_size match
  metadata in test. Independent depth recompute: idle_n all 12
  behind (0 front / 12 back, −0.013…−0.06 m); idle_s splits
  9 front / 3 back; attack_dual/sword/scythe/ultimate +0.05 m
  front in all dirs; authored `depth_band` overrides derivation
  (incl. over form-front); clamp ±0.06 m; `sorting_offset`
  mirrors depth. Depth is honestly labelled derived, not
  authored, in code and README.
- **Fallback honesty — verified.** Layer refuses opaque texture
  (`fallback:texture_no_alpha`), empty metadata and 11-shard
  entry (`fallback:metadata_invalid:…`), creating no nodes;
  missing pose keeps previous 12 and sets `pose_missing:<key>`.
  Controller decides mode before loading resident pages, so
  per-crystal never loads a baked shard page; build failure →
  `baked_fallback` with cause in `shard_status`, flag-off →
  `baked`; live toggle both ways tested. Minor coverage gap
  (non-blocking): controller-level `baked_fallback` is
  code-read, not directly test-exercised (only layer-level
  failures + flag path are).
- **Residency arithmetic 138 → 75.01 — verified independently
  from page dimensions** (audit model w·h·4, mips excluded).
  Resident body pages: idle/walk/run/talk 12 + dash/hurt/kneel
  9 = 75.00 MiB; crystal tex 44×88 = 0.0148 MiB → **75.01 MiB,
  8 pages**. Baked resident adds distinct shard pages
  12+12+12+9+9+9 = 63 (talk shards alias idle) → **138.00 MiB,
  13 pages**. Boot saving −62.99 MiB. All-loaded baked 246.00
  MiB / 21 pages also reconciles (body 117 + shards 129).
  P3 honesty nuance: the "−141 MiB lever" is the full baked
  shard *file set* including the aliased talk page; held-ref
  saving all-loaded is ≈129 MiB (talk already shared). Maker's
  table itself is exact; only the lever shorthand overstates
  held memory by the 12 MiB alias. Device VRAM NOT RUN.
- Maker full-suite claim spot-checked in `autowork.log`:
  589 tests, 43,925 passing asserts, Failing: None (log tail
  leak warnings are exit-time, present in QC re-runs too).
  Full suite not re-run by QC.

## CAST8-08 checks

- **Hysteresis 5° — verified.** `SECTOR_HYSTERESIS_DEG = 5.0`
  in `npc_sprite_layer.gd`, equal to `EnemySpriteLayer`'s 5.0
  (contract 121 §2 boundary+5°); test pins hold at 22.5+4 both
  sides, switch at 22.5+6 (old 7.5 band would have held),
  centres and deadzone unchanged.
- **G1 empty-anim — fixed, verified.** `_has_frames` (exists
  AND count > 0) routed through `walk_anim_for`,
  `anim_flip_for`, `walk_coverage`, `anim_for` talk/idle, and
  `_validate_frames` partial-talk detection. Empty `walk_w`
  reads mirrored (not authored) with flip; empty `talk_w`
  neither selected nor whole-set-rejecting.
- **G2 preset talk/walk at bind — fixed, verified.**
  `set_talking` stores known SPECS id pre-bind/lazy-unbound
  (unknown/`""` clear), survives lazy `_release_one`, cleared
  by `unbind_all`; `set_movement` pre-bind stores velocity,
  moving gate and sector; `_bind_one` faces preset sector /
  route-pose velocity before returning (no home-sector frame);
  preset-stopped still faces home (unchanged bind default).
- **G3 villager seam — fixed, verified.** villager_woman/man/
  child rows are `sector8` with path `""` and kit fallback
  intact; millow_repairer/ford_trader remain flip (flagged,
  out of scope). Landing a set now needs row values only.
- **G4 stale headers — fixed, verified by read.** Wired-state
  header, enabled sector8/lazy/368/routes state, exact
  villager claim, `ART_FACES_RIGHT` mirror-only flip comment;
  no "STAGED SNIPPET" / disabled-row / never-flip wording left.

## QC re-runs (headless, targeted, per-run save prefix)

All exit 0, 0 failing asserts:

| Suite | Tests | Passing asserts |
|---|---:|---:|
| test_cast8_05_per_crystal_shards | 8 | 1,216 |
| test_cast8_08_facing_cleanup | 6 | 64 |
| test_cast8_04_npc_walk | 5 | 282 |
| test_cast8_02_named_npc | 6 | 231 |
| test_npc_lazybind_cycle4 | 4 | 73 |
| test_npc_routes_cycle6 | 6 | 1,065 |
| test_cast8_01_enemy_sprite | 15 | 457 |
| test_elyra_residency_cycle3 | 6 | 286 |
| test_cast8_03_damage_variant | 9 | 150 |

Neighbour counts match maker claims where stated. New files
(`per_crystal_shard_layer.gd`, both new tests) have no `.uid`
sidecars yet; they run without them (import may generate).

## NOT RUN / open

- Look/capture (n-dir countable 12, uniform variant, depth
  split, sector-switch timing, mirror-flip), device VRAM,
  playtest, listening, sprite validator, full suite (QC ran
  targeted only).
- v2 metadata (`depth_band`/`variant`/…) still unauthored;
  derived depth + dir-invariant poses are rules, not art.
- CAST8-08 original remainder: Elyra facing16 6° vs contract
  stretch +3°, legacy 2D paths, pose helpers — untouched,
  still open.
- P3: −141 MiB lever shorthand vs ≈129 MiB held-ref (above);
  controller-level `baked_fallback` untested directly.
