# RESIDENCY integrator hook (main_3d) — cycle3 — 2026-12-28

Maker lane wiring the owed hook from residency-code-cycle3:
`elyra_hd2d_controller` `preload_streamed_group()` /
`release_streamed_group()` now called by `game/scripts/main_3d.gd`
(cycle-2 dirty; edited surgically, +56/−1 vs pre-edit snapshot,
additive only). No git add/commit/push, no `workflows/`, no asset
change. **Maker only — independent QC owed.**

## Hooks (game/scripts/main_3d.gd)

- `:248-254` latch state: `_hd2d_streamed_latched` (preload
  issued this combat), `_hd2d_release_pending` (release refused,
  retry owed).
- `:371` `_preload_hd2d_streamed()` — double-call guard via latch
  (controller also skips loaded/pending pages); re-entry cancels
  a pending release. Threaded; a beat mid-preload still
  sync-loads its own pages via `play_action`, entry never waits.
- `:386` `_release_hd2d_streamed()` — controller refuses while a
  streamed action is on screen or a preload is in flight; a
  refusal stays pending instead of being forced or lost.
  Null/fallback controller: no-op, pending cleared.
- `:400` `_tick_hd2d_residency()`, called `:2716` in
  `_physics_process` right after `_tick_audio_state` (which
  refreshes the combat hold it reads). Combat entry = any-aggro
  edge from the same `_aggro_state()` as combat music → preload.
  Combat exit = aggro gone **and** `COMBAT_HOLD_S` (4 s) expired
  → release, so a leash flap does not release/re-preload churn.
  Pending refused releases retry every tick (delayed by the
  anim, never mid-action).
- Immediate release call sites: `:1904` sanctuary rest success
  (`try_world_interact`), `:1634` death→sanctuary respawn success
  (refusal/no-save wake-in-place paths intentionally do not
  release — combat may continue), `:2088` fast travel success
  (the region-change teleport; main has no region-change signal,
  and `chunk_plan` streaming plans were not used — they would
  thrash), `:996` save-and-title (session boundary).

Arena note: `scripts/combat3d/arena.gd` does not use the HD-2D
controller (main_3d is its only consumer), so there is no arena
hook to wire; arena entry in-game is the aggro edge above.

Known bounds: a release refused at save-and-title stays pending
while physics early-returns at title; it retries after the next
start unless combat re-entry cancels it. A pending release can
land right after an out-of-combat attack anim ends, making the
next swing sync-reload once; bounded, not per-swing.

## Tests

Extended `game/tests/gdscript/test_elyra_residency_cycle3.gd`
(4 → 6 tests): fake-controller seam (no-aggro no-op, latch
double-call guard, hold-gated exit, refused-release retry,
re-entry cancelling retry, immediate sanctuary-path release,
null-controller safety) and real-controller drive (aggro tick
threaded-preloads 13→21 pages, hold-expired exit tick releases
back to 13, ultimate freed).

`game/tools/run_blazium.sh autowork` (log `logs/01-autowork.txt`):
**532 tests, 38,404 passing asserts, 0 failing, exit 0 — PASS**
(includes all 6 residency tests; the 38 save/dialogue failures
from the residency-code-cycle3 run are gone in current WIP, not
claimed by this lane). Device/playtest/listening/APK, VRAM
return, and combat-entry hitch: **NOT RUN**. G6 unchanged.
