# Residency integrator wiring — cycle12 — 2026-12-28

Lane scope: code-only. No git add/commit/push, `workflows/`
untouched, no asset/`.import` flips (ASTC decision pending
user/device). Planner wired into loader requests + threaded
adapter **behind a default-off flag**; audit credits the
runtime bound conditionally; encounter ≤3 archetypes rule.
Engine test runs generated `.uid` sidecars for the new/planner
scripts; nothing staged by this lane.

## Verdict: residency still FAIL until ASTC + freeze

Audit rerun (log 01): **14/20 PASS, exit 1**. Original 4 FAILs
unchanged and unweakened: `worst_resident_le_hard` /
`_le_target` (static 914.23 vs 80/64), `shipped_page_le_2048`
(36 / 798.00 MiB), `duplicate_shipped_waste_le_2mib`
(48.54 MiB). New checks: +3 PASS (`runtime_planner_wired_
behind_flag`, `runtime_bound_astc4_le_target_arithmetic`
40.87 ≤64, `encounter_archetypes_le_3_authored`), +2 FAIL by
design (`runtime_bound_lossless_le_hard` S2 163.47 >80 —
streaming alone does not close it; `runtime_credit_active` —
flag default off + ASTC allowlist empty). **G6 stays FAIL**:
tree not frozen (HEAD `6dff073…`, porcelain 841 at lane start
and moving under parallel lanes), ASTC not adopted, device
NOT RUN. Mutations still FAIL as required (log 02); model
18/18 PASS (log 03, arithmetic not residency proof).

## What was wired

- `game/scripts/world/cast_residency_adapter.gd` (new):
  shared threaded adapter behind `CastResidency` planner.
  `enabled=false` default (`DEFAULT_ENABLED`, or ProjectSettings
  `eclipsia/cast_residency_enabled`); flag-off `request()` is a
  no-op and loaders take their exact legacy `load()` path.
  Flag-on: planner load/evict/deferred executed via
  `ResourceLoader.load_threaded_request` + `poll(limit)`;
  deferred groups are never threaded-requested and callers
  must fall back visibly, never legacy-load around the bound.
  `acquire_blocking()` = pinned/displayed group, refcounted
  (N enemies sharing a set = one planner group, counted once);
  refcounted groups are pinned into every request so eviction
  cannot free an on-screen page. Threaded failure releases the
  planner group + records `failures[gid]` (never fake resident).
  Per-state `cast:` groups with no registered split page yet
  record `no_registered_path` — accounting only, flagged.
- Enemy loader (`enemy_sprite_layer.gd`): `bind()` acquires
  `page:full8dir:<id>` (72 MiB sets) / `page:core8dir:<id>`
  (30) pinned when enabled, capsule-fallback on failure,
  `unbind()` releases; `prefetch_residency()` non-pinned
  threaded seam for spawn/aggro (main does not call it yet —
  `main_3d.gd` dirty under parallel lanes, not touched).
  Damage-overlay page has no planner cost yet: flag-on it is
  skipped + flagged `damage_overlay_skipped_unaccounted`
  rather than loaded unaccounted.
- NPC loader (`npc_sprite_layer.gd`): `_bind_one()` acquires
  `page:cast8dir:<id>` (named, 30) / `page:detailed_npc:<id>`
  (12) pinned; kit-fallback on failure; `_release_one()`
  (lazy unbind + `unbind_all`) releases.
- Elyra (`elyra_hd2d_controller.gd`): body `_page()` acquires
  `elyra:<action>` pinned (form attacks share `elyra:attack`);
  `preload_streamed_group()` flag-on (per-crystal mode) is a
  non-pinned planner request — deferred groups recorded, not
  requested; `advance()` polls adapter and builds anims from
  held pages; `release_streamed_group()` drops exact acquire
  counts. Baked-shard mode has no planner group: preload stays
  legacy, `residency_status=unaccounted_baked_shards` (hole
  stated; per-crystal default loads no baked pages).
- Encounter rule: `CastResidency.MAX_ENCOUNTER_ARCHETYPES=3`
  + pure `validate_encounter()` (dupes = one set, excess in
  priority order); adapter `request_encounter()` defers excess
  archetypes' groups (`encounter_archetype_cap`) unless pinned
  (already displayed: loads, flagged `encounter_violations`).
  Rationale: 4-archetype pinned worst 78 busts the 72 cast
  allocation (cycle11 hole); 3 bound at 51 + transient room.
  Audit parses authored spawns: region co-aggro pockets
  (aggro-circle overlap components) max distinct = 3
  (`[boss,bruiser,caster]` ruin pocket is the worst), chapter
  authored sets (10) max distinct = 3. Live spawn composition
  in `main_3d.gd` does not call `request_encounter()` yet —
  authored data already satisfies the rule; call site owed at
  flag-flip with the dirty-file integrator.
- Audit credit (`game/tools/residency_audit.py`): parses
  planner caps/adapter flag/loader wiring from source, prices
  S2 = 54+72+37.47 = 163.47 RGBA (FAIL hard lossless, PASS-T
  40.87 at ASTC4 arithmetic), credits nothing active until
  flag on + ASTC adopted. `ASTC_ALLOWLIST_PREFIXES=()` seam:
  mode=2 permitted only under allowlisted prefixes once the
  Q-10 gate flips them in; empty today so
  `pixel_lossless_mode0` is unchanged and no `.import` flip
  can sneak green. JSON gains `runtime_s2_*`,
  `runtime_credit_active=false`, encounter pocket max.

## Compilation break + fix (QC alert, this lane)

First version typed `planner: CastResidency` / self-typed
shared adapter. Neither `class_name` is in the global class
cache until an import registers it, so the adapter failed to
compile and cascaded through every loader that preloads it
(gate1a suite exit 1). Fix: preload consts are the type
contract — untyped planner/shared/adapter locals, load-by-path
self-construction, `Dictionary`-typed plan locals (inference
from untyped calls also fails). Do not re-add class_name type
annotations to these files until an import has registered
them and a suite run proves it.

## PASS / FAIL / NOT RUN

- Residency audit: **FAIL 14/20** (log 01), mutations PASS
  (log 02), model 18/18 PASS (log 03).
- Targeted Autowork, all exit 0, 0 SCRIPT ERROR (logs 04-*):
  cycle12 residency 9 tests / 49 asserts; cycle11 planner
  6/29; gate1a_code_blockers 9/826; gate1a_g5_cycle12 7/62;
  gate1a_g5_g11_cycle11 10/323; cast8_01 enemy 15/457;
  cast8_02 NPC 6/231; elyra_residency_cycle3 6/286.
- Full Autowork suite (log 05): 634 tests / 44,617 passing /
  12 failing asserts, exit 1, **0 SCRIPT ERROR** — compile
  cascade gone. The 12 fails are telegraph/combat-lane
  asserts (`test_combat_enemy_lane`, `test_gameplay_cycle4/5_
  lane`: circle-vs-ring, telegraph extents/floors), not
  residency/gate1a; tree is moving under parallel lanes, so
  full-suite green is NOT claimed by this lane.
- Flag-on shipped behaviour, per-state split pages, ASTC
  device A/B + look verdict, POCO VRAM/FPS/thermal/touch,
  loader-cache/VRAM return on free, APK, playthrough,
  listening, playtest: **NOT RUN**. No device claim made.
- **G6: FAIL** (residency hard/target FAIL + credit inactive
  + tree not frozen).

## Owed, in order

1. ASTC4 gate (device A/B + Neonyne look verdict) → allowlist
   prefixes + `.import` flips + adapter divisor 4 in one
   integrator change.
2. Per-state page split pipeline (dir-half, ≤2048) so `cast:`
   groups have real pages; damage-overlay + baked-shard
   planner costs.
3. Flag flip + `main_3d` call sites (`prefetch_residency`,
   `request_encounter`, adapter poll tick), frozen-tree audit
   rerun, independent QC (maker lane; QC alert above was
   compile cascade, fixed and rerun green targeted).

## Logs

`logs/00-git-status-before.txt`, `01-residency-audit.txt`,
`02-audit-mutations.txt`, `03-cast-residency-model.txt`,
`04-test_*.txt` (targeted suites), `05-full-autowork.txt`,
`06-git-status-after.txt`. Nothing staged/committed.
