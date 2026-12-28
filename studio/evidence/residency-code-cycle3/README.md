# RESIDENCY code (per-action-group Elyra loading) — cycle3 — 2026-12-28

Maker lane implementing residency-cycle3 README §5(a) items 1–2.
Bound: HEAD `123a049` + cycle-2 uncommitted WIP (not touched).
No git add/commit/push, no `workflows/`, no asset/`.import`/
export change (D13 pending). **Maker only — independent QC owed.**

## What changed (disjoint, controller was clean at HEAD)

- `game/scripts/hd2d/elyra_hd2d_controller.gd` (+226/−6):
  SpriteFrames are now code-built from the existing per-action
  pages; the two `.tres` are no longer loaded by the controller
  (files untouched, still the spec mirrored by `ACTION_SPEC`:
  frames/fps/loop per action, 8-dir rows s/se/e/ne/n/nw/w/sw,
  `<action>_<dir8>` naming, feet pivot and shard layer unchanged).
  - Resident at `build()`: idle/walk/run/dash/hurt/talk/kneel.
  - Streamed: attack_dual/sword/scythe, ultimate, death —
    sync-loaded on demand by `play_action()`/`attack_pulse()`
    (via `_set_action` → `ensure_action_loaded`), or threaded via
    `preload_streamed_group()` (polled in `advance()`; a beat
    landing mid-preload waits only for its own pages).
  - `release_streamed_group()` frees the streamed anims/page
    refs; refused while a streamed action is on screen or a
    preload is in flight. **Integrator hook owed:** main_3d
    (cycle-2 WIP, not touched) does not yet call
    preload-on-combat-entry / release-on-exit, so in-game the
    streamed group currently stays resident once first used —
    boot saving is live, combat-exit saving is not yet wired.
  - Page aliasing (§5a2): attack body ×3 and idle=talk shards
    are byte-identical (md5-verified); one texture serves each
    group. The test re-hashes the files, so an art replacement
    breaking identity fails loudly instead of aliasing wrong art.
  - `resident_page_count()` / `resident_mib_estimate()` expose
    held-page accounting for tests/QC.
- `game/tests/gdscript/test_elyra_residency_cycle3.gd` (new):
  alias byte-identity, resident set at build, on-demand load +
  release + reload, all 12×8 anims resolve on both layers with
  spec-exact frame count/fps/loop, threaded preload completes,
  crystal_count=12, feet-pivot offset unchanged.

## Measured delta (held refs; decoded RGBA w·h·4, mips excluded)

| State | Pages | MiB base | vs before |
|---|---:|---:|---:|
| Before (both `.tres` at boot) | 24 | 282.00 | — |
| At build now (resident+alias) | 13 | 138.00 | **−144.00** |
| All actions loaded (alias only) | 21 | 246.00 | −36.00 |
| After `release_streamed_group()` | 13 | 138.00 | −144.00 |

Mip-inclusive figures are **estimates** (~+33% on these pages):
boot ~376 → ~184 MiB est. (−192 est). Whether dropping refs
returns loader-cache/VRAM memory, combat-entry hitch, and any
device number: **NOT RUN**. G6 unchanged FAIL (this lane moves
Elyra boot residency only; NPC lazy-bind §5a3 not done).

## Tests

`game/tools/run_blazium.sh autowork` (log `logs/01-autowork.txt`):
530 tests, 38,349 passing asserts, **38 failing asserts, exit 1**.
All 4 new residency tests PASS; hd2d envfit/character tests PASS.
The 38 failures are in `test_save01_slots` (19),
`test_dialogue_walk_ch1` (17), `test_save_corpus` (2) —
save/dialogue areas under cycle-2 WIP, untouched by this lane;
baseline-vs-WIP attribution not re-proven here (no stash of WIP).
Overall suite: **FAIL** (pre-existing/WIP), this lane's tests:
**PASS**. Device/playtest/listening/APK: **NOT RUN**.
