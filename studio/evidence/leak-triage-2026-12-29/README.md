# Orphan/leak triage — 2026-12-29

Maker lane (Lane A). Independent QC owed — makers never self-QC.
Gate 1A unchanged 0/18, Chapter 1 NOT READY. No push, no APK.

Baseline (A-102, `studio/evidence/a102-suite-freeze-2026-12-29/`):
suite PASS 732 / 45,856, Orphaned Objects **11,057**, exit leaks
148 ObjectDB / 11 CanvasItem RID / 4 resources / 26 dummy-texture /
18 shaped-text / 1 font RID.

Method: split the 109 test files then on disk into 8 alphabetical
chunks (`--aw-dir` on symlinked subsets, import first, isolated
save-slot prefix), then per-file runs for the heavy chunks.
Orphan counts are additive across files (chunk 3 per-file sum =
chunk total 3,833 exactly). Logs in `chunks/` and `files/`
(`*.log` is gitignored; logs exist on disk only). Tree was moving
(other lanes active; test count grew 109 -> 110 files), so chunk
sums are triage-grade, not a frozen-tree proof.

## Chunk orphans before -> after fix

| chunk | files (first..last) | tests | orphans before | after |
|---|---|---|---|---|
| c0 | audio01..cast8_03 | 95 | 1,163 | 20 |
| c1 | cast8_04..chunk_cache | 85 | 63 | 63 |
| c2 | chunk_cast..cycle7 | 119 | 1,481 | 85 |
| c3 | cycle8..gameplay_quest | 84 | 3,833 | ~283 (per-file) |
| c4 | gate1a_blockers..mc_placeholder | 89 | 3,126 (per-file; chunk run timed out 300 s) | ~103 (per-file) |
| c5 | model_streaming..residency_dup | 75 | 431 | 115 |
| c6 | residency_lru..systems_cycle20 | 115 | 848 | 111 |
| c7 | systems_hardening..writer | 80 | 240 | 32 |

Estimated suite orphan total after fix: **~800** (from 11,057),
not yet confirmed by a completed full-suite run (see NOT RUN).

## Root cause (dominant)

`Combat3DRemnantDummy.configure()` rebuilt presentation with
`queue_free()` + `remove_child()`: ~12 dressing/HP-bar nodes
detached per configure, queued deletion never flushing for
off-tree/headless roots. Every enemy spawn/configure in every
main/arena test paid it. Top files before fix:
gameplay_cycle4 1,716, main_integration 848,
integrator_wiring 781, gameplay_cycle6 562, gate1a_g5 550,
gameplay_quest 530, enemy01 484, gate1a_blockers 411.
After fix: 0 / 16 / 14 / 0 / 30 / 10 / 0 / 6 respectively.

## Fixes (scoped)

- `game/scripts/combat3d/remnant_dummy.gd` — `configure()` frees
  dressing/HP-bar immediately (`free()`; already detached
  immediately before, so in-game semantics unchanged).
- `game/scripts/combat3d/enemy_sprite_layer.gd` — `unbind()` same
  pattern, same fix.
- `game/scripts/elyra.gd` — `forms` (CombatKit, Node2D) was created
  in the member initializer but only parented in `_ready()`; freeing
  an off-tree Elyra leaked it (exit leaks: ch1_code_qa 2,
  combat_lead 4, exactly their Elyra counts). Now parented in
  `_init()`; CombatKit has no `_ready`, `_process` behaviour in
  tree unchanged.
- `game/tests/gdscript/test_gate1a_g5_g11_cycle11.gd` — stub
  `_body/_status/_title_label` were not children of the flow, so
  `flow.free()` leaked them + buttons/theme resources:
  **46 ObjectDB / 5 CanvasItem / 4 resources** (the full suite's
  4 resources and 5 of 11 CanvasItem). Stubs now freed; file
  orphans 146 -> 2, exit leaks gone.
- `game/tests/gdscript/test_persist_honesty_central_a103_a119.gd`
  (untracked, other lane's file) — `_free_main()` queue_free'd the
  whole main subtree: 1,521 orphans alone. Now `free()` -> 20.
- New regression test
  `game/tests/gdscript/test_leak_configure_orphans_20261229.gd`
  (2 tests): configure rebuilds and sprite-layer unbind orphan
  no nodes. PASS.

## Exit leaks remaining (owners triaged, not fixed)

- CanvasItem 6 = Node2D leaks now fixed via Elyra.forms (above);
  chunk reruns c1/c2 still showed them because those chunk logs
  predate the Elyra fix — per-file reruns of ch1_code_qa and
  combat_lead after the fix show no exit leaks.
- `test_model_streaming_backoff_a116` + `test_world_models`:
  2 RefCounted each — threaded region loads started, node freed
  before load completion; loader state leaks at exit. Test-only
  shape (in game the node lives); draining threaded loads on
  exit would stall teardown, not done.
- c5 audio: AudioStream playback/OggPacketSequence resources
  still in use at exit (music/ambience/SFX) — playback not
  stopped before exit in audio-touching tests.
- c7: 6 RefCounted (systems/ui files; per-file: world_models 2,
  rest not isolated).
- Full-suite 148 ObjectDB vs chunk/file sum ~61: remainder not
  reproduced in subsets; likely order/combination or code that
  changed during triage. NOT claimed fixed.

## Remaining orphan owners (after fix, per-file)

npc_routes_cycle6 96, cycle4_integrator 56, cast8_04_npc_walk 51,
npc_cycle9/10 45 each, ui_cycle16 27, persist_honesty 20,
residency_adopt 18, cycle7_integrator 17, main_integration 16.
Mostly test-hygiene queue_free roots; not game leaks.

## Proof / NOT RUN

- Targeted reruns PASS: new leak test 2/2; gameplay_cycle4 7,
  enemy01 10, gameplay_cycle6 5, gameplay_quest 5,
  gate1a_g5_g11 10, main_integration 8, integrator_wiring 8,
  gate1a_g5 8, gate1a_blockers 9, integrator_cycle2 4,
  gameplay_cycle5 6, persist_honesty 3, ch1_code_qa 10,
  combat_lead 9 — all 0 failing asserts.
- Chunk reruns c0/c1/c2/c5/c6/c7 PASS (0 failing).
- Full suite after fix: **NOT RUN to completion** — 600 s timeout
  under parallel-lane load at script ~212/220, 0 FAIL /
  0 SCRIPT ERROR up to timeout (`full_after.log`). Orphan total
  ~800 is an estimate from chunks, not a suite measurement.
- Independent QC: owed. Device/FPS/touch/listening/playtest/
  look verdict: NOT RUN. Gate 1A still 0/18.
