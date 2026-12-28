# Independent QC — cycle12 residency adapter + G5 S-10/S-12/flask — 2026-12-28

QC wrote no code (hashes before/after identical, logs 00/11).
No git add/commit/push, `workflows/` untouched. HEAD
`6dff073a…`, tree dirty/moving under parallel lanes (porcelain
586 at QC start, log 00) — **not frozen**. Blazium 0.9.149.
Maker claims checked: `residency-cycle12/README.md`,
`gate1a-cycle12/README.md`.

## Verdict: QC PASS on cycle12 claims as stated

Residency/G6 still **FAIL**, G5 still **NOT PASS** overall —
both exactly as makers stated; QC confirms, does not upgrade.

## Reruns (independent, prefix-isolated slots, all exit 0, 0 SCRIPT ERROR)

| Suite | Result | Log |
|---|---|---|
| test_cast_residency_cycle12 | PASS 9 tests / 49 asserts | 01 |
| test_gate1a_g5_cycle12 | PASS 7 / 62 | 02 |
| test_save02_main_death (flask) | PASS 3 / 40 | 03 |
| test_cast_residency_cycle11 | PASS 6 / 29 | 04 |
| test_cast8_01_enemy_sprite (flag-off) | PASS 15 / 457 | 05 |
| test_cast8_02_named_npc (flag-off) | PASS 6 / 231 | 06 |
| test_elyra_residency_cycle3 (flag-off) | PASS 6 / 286 | 07 |
| test_gate1a_code_blockers (main compile) | PASS 9 / 826 | 08 |
| residency_audit.py | **FAIL 14/20, exit 1** (expected) | 09 |

Counts match maker logs exactly. Full suite NOT RUN by QC
(maker full run had 12 telegraph/combat-lane failing asserts,
not residency/gate1a; frozen rerun still owed).

## Residency adapter wiring + compile fix — PASS (flag-off)

- Compile fix verified statically (log 10): no
  `CastResidency`/`CastResidencyAdapter`-typed locals in adapter
  or the three loaders (only the warning comment); preload
  consts + untyped planner/shared/adapter + load-by-path
  self-construction as claimed. All 8 suites compile/run with
  0 SCRIPT ERROR, incl. main-scene gate suites — cascade gone.
- Flag-off legacy unchanged: `DEFAULT_ENABLED=false`, no
  `eclipsia/cast_residency_enabled` in `project.godot` (log 10).
  Enemy/NPC flag-off branches are the exact legacy `load(path)`
  (+ enemy damage-overlay legacy merge preserved); Elyra
  `_page()` legacy `load()`, `preload_streamed_group()` legacy
  threaded request. Flag-off loader suites (05–07) green at
  maker counts. Only new flag-off surface: `residency_status`
  fields and adapter script preload/compile.
- Flag-on mechanics (adapter-level tests, log 01): threaded
  prefetch/poll/evict, refcounted acquire counted once,
  displayed group never evicted, failed load releases planner
  group + records failure (no fake resident), encounter ≤3
  defers excess unless pinned (then flagged violation),
  lossless S2 bound still fails hard. Loader acquire/release
  pairing inspected: enemy bind/unbind/validate-fail, NPC
  _bind_one/_release_one/unbind_all, Elyra _page acquire +
  release_streamed_group exact counts; damage-overlay and
  baked-shard holes flagged in status, not hidden.
- Audit reproduced byte-identical verdicts (log 09): 14/20,
  `runtime_planner_wired_behind_flag` PASS,
  `runtime_bound_lossless_le_hard` FAIL (163.47 > 80),
  ASTC4 arithmetic PASS-T (40.87 ≤ 64, not adopted),
  `runtime_credit_active` FAIL (flag off + allowlist empty),
  encounter authored max 3 PASS. **G6: FAIL** (hard/target
  FAIL + credit inactive + tree not frozen + device NOT RUN).

QC observations (non-blocking, flag-flip integrator):
1. `request_encounter()` flag-off still appends
   `encounter_archetype_cap` deferrals/violations and
   overwrites `last_plan` — no planner/threaded state touched
   and no live caller yet, but it is not a pure no-op like
   `request()`. Tighten before flag flip.
2. Elyra prefetched-but-never-displayed held groups are not
   planner-released by `release_streamed_group()` (only
   acquire counts are); they stay counted/evictable, so the
   bound holds, but residency lingers until eviction.
3. `main_3d` call sites (`prefetch_residency`,
   `request_encounter`, adapter poll tick) still owed, as
   maker stated; flag-on shipped behaviour NOT RUN.

## G5 S-10 / S-12 / flask

- **S-10 separation: PASS headless** (log 02). Code inspected:
  disjoint autosave path per slot, `_persist(confirm)` manual
  vs autosave routing, newer-valid merge (tie = autosave),
  corrupt-manual recovery `recovered=true`, autosave-only slot
  never `empty`, new-game claim + slot delete clear autosave
  (main_3d call sites verified). Manual file byte-identical
  across autosave is a real assert, not a tautology. Throttle
  / safe-boundary / mid-combat gating / backup ring still NOT
  implemented — maker disclosure accurate.
- **S-12: NOT PASS, honestly reported** (log 02). Repair =
  full restore leg that exists (HP max, ult debt 0, flask cap),
  `integrity_modelled=false`; skill_reset free, milestones
  verbatim, `allocations_reset=0`/`allocation_system="none_yet"`;
  shrine/undiscovered/unknown refusals recorded, heal nothing;
  stub UI routes free services end-to-end. No allocatable
  skill state, no 3D crystal-integrity pool, stub UI
  unreachable from live interact — all confirmed in code.
  Coverage gap (minor): `in_combat` refusal guard untested.
- **Flask assert: PASS** (log 03). Real pre-states: 1 charge
  (cap > 1 asserted) → death-ok refills to cap live **and**
  persisted (`world_deltas.systems.flask_charges`); refused
  respawn stays at 1; no-save empty flask refills. QC gap
  closed as claimed.

## PASS / FAIL / NOT RUN

- PASS: adapter wiring + compile fix (flag-off), flag-off
  legacy behaviour, S-10 separation leg, flask asserts,
  S-12 honesty (services plumbed, limits stated).
- FAIL: residency audit 14/20, G6, G5 overall, S-12 overall.
- NOT RUN: full suite (QC), flag-on shipped behaviour, ASTC
  device A/B + look verdict, POCO VRAM/FPS/thermal/touch,
  loader-cache/VRAM return, APK, playthrough, listening,
  playtest. Gate 1A still 0/2; Chapter 1 NOT READY.

## Logs

`logs/00-env.txt`, `00-hashes-before.txt`, `01–08-qc-*.log`
(targeted reruns), `09-qc-residency-audit.txt`,
`10-qc-static-flag-off.txt`, `11-hashes-after.txt`,
`12-env-after.txt`. Nothing staged/committed.
