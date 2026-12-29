# Independent QC — chunk delta guard fix + Gate 1A route proof rerun (2026-12-29)

Non-art code QC only. No art edited, no push, no APK.
Gate counts unchanged: **Gate 1A 0/2 (0/11 G, 0/7 P), Chapter 1
NOT READY.** Human playthrough, device, listening, look: NOT RUN.
Tree: HEAD `1feeca80` + uncommitted lanes (moving tree; hashes in
`logs/00-hashes-before.txt` / `logs/08-hashes-after.txt`).
Import ran first before every test/proof run.

## Maker fix verified

Chunk activation delta guard (20 §10.4): `ChunkStreaming.update()`
no longer proposes activation with deltas pending (deferred
`deltas_not_applied`, incl. cache hits), `mark_deltas_applied()`
refuses pre-marks outside LOADED/DORMANT, coordinator claim/tick
paths show/enable only via guarded `activate_chunk()`, threaded
instances land hidden+disabled.

- Import: **PASS** exit 0 (`logs/01-import.log`).
- `test_chunk_activation_delta_guard_20261229` (maker, 6 tests):
  **PASS 6 / 52 asserts / 0 failing**, exit 0 (`logs/02-*.log`).
- Regressions: `test_systems_streaming_lane` **PASS 10/113**,
  `test_systems_cycle2` **PASS 8/90**, `test_ch1_playthrough`
  **PASS 3/41**, all exit 0, 0 SCRIPT ERROR.

## QC residual holes found + fixed (this lane)

Edited only `game/scripts/streaming_coordinator.gd` + appended
3 regression tests to the guard test file:

1. **Tick path never prompted for deltas**: `tick_chunks()`
   deferred silently — only the claim path emitted
   `chunk_deltas_requested`, so a proximity-loaded chunk could
   defer forever, and a stale visible instance kept simulating.
   Now each tick deferral emits `chunk_deltas_requested` and
   (auto mode) forces the instance hidden+disabled.
2. **Threaded completion left a pre-existing node simulating**:
   `poll_threaded()` only hid newly created instances; a stale
   node under the chunk id stayed visible+enabled in LOADED with
   deltas pending. Now forced off.
3. **`already_active` exemption**: claim/`activate_chunk()` showed
   the instance without checking deltas. Unreachable via public
   API today (activate guards; marks clear only on unload/cache),
   but the exemption is removed — guard wins if the invariant
   ever breaks (white-box regression test).

After fix (import first again, `logs/03/05-import*.log`):
guard suite **PASS 9 tests / 68 asserts / 0 failing**, exit 0
(`logs/06-*.log`); streaming_lane 10/113, cycle2 8/90,
ch1_playthrough 3/41 still PASS (`logs/04-*.log`).

Honest iteration note: first post-fix run had a parse error in
the new threaded test (`tree` undeclared) — Autowork still exited
0 with 0 tests run (`logs/04-test_chunk_*.log`). Exit code alone
is not proof; test/assert counts were checked on every run.

## Gate 1A route proof rerun

`bash game/tools/run_blazium.sh gate1a` (imports first, isolated
save-slot prefix): **PASS, 46/46 checks + final `GATE1A PASS`,
exit 0, 0 FAIL, 0 SCRIPT ERROR** (`logs/07-gate1a-route-proof.log`).
Boss in-route input-only: TTK 22.8 s, 42 hits, phases [1,2,3],
HP 100 → 34 (min/end 34, no top-up), max_walk_step_m=0.275,
max_step_m=0.537. Fresh-save claim/autosave/reload PASS;
Ford-first branch + cart-early refusal + cart-after-both PASS;
chapter 2 reached. Matches maker run 6 numbers exactly
(deterministic headless route).

## Still open / NOT RUN

- Auto-mode cache hit creates no instance (node freed on unload,
  cache hit only flips state to LOADED): activation then shows
  nothing. Fails closed (nothing simulates without deltas), but
  re-instantiation on cache hit is an integrator contract hole —
  flagged, not fixed here.
- `update()` proposes activation for resident `auto=false`
  chunks within active radius once deltas are applied (`wanted`
  not checked): models-layer vs interior semantics ambiguous —
  design call, flagged, not changed.
- Full Autowork suite NOT RUN (targeted only); frozen-tree rerun,
  human fresh-save playthrough, device/FPS/touch, listening,
  look verdict NOT RUN. No gate criterion passes by this lane.
