# Suite cycle13 — full Autowork triage: 12 failing asserts (maker, QC owed)

HEAD 6dff073, heavily uncommitted tree. No git add/commit/push, no
workflows/ touched, no assets. Changes: 2 test files in game/ only
(fix.diff). Device/playtest/listening: NOT RUN.

## Verdict

**PASS after fix** (headless Autowork only).

- Run 1 (full-run-1.log, `game/tools/run_blazium.sh autotest`,
  5m31s, exit 1): **634 tests, 44,617 passing, 12 failing**,
  0 SCRIPT ERROR — exact reproduction of the brief.
- Run 2 (full-run-2.log, same command, 4m09s, exit 0):
  **634 tests, 44,640 passing, 0 failing**, 0 SCRIPT ERROR.
  (+23 = 12 fixed + 11 new Signature asserts; no assert removed
  or weakened.)

## Root cause — stale pins, not a game bug

All 12 failures were in 2 tests, both pinning pre-Signature
phase-3 boss params:

- `test_combat_enemy_lane.test_boss_phase_shapes_and_stagger_survives`
  (1): expected P3 shape `circle`, got `ring`.
- `test_gameplay_cycle5_lane.test_phase_swap_params_atomic` (11):
  expected circle/r3.0/0.6s/cd1.3/dmg28.6/token2/range4.2
  (x3 phases in the invariant loop), got
  ring/r3.8/1.05s/cd2.6/dmg30.0/token3/range5.0.

The Q-9 Signature (doc06; remnant_dummy SIGNATURE_* constants,
telegraph_decal ring annulus, telegraph_marker_3d signature
colours) intentionally arms a one-shot ring on phase-3 entry:
`attack_params()` returns Signature params while
`signature_pending`/`signature_active`, normal P3 slam underneath
after. Its own contract tests already pass
(`test_gate1a_g5_g11_cycle11` Q-9 sheet/arena/grid,
`test_enemy01_remnant_boss` updated in the same pattern). These
two older tests were simply never updated for it. Production code
was not changed.

## Fix (fix.diff, test-only, house pattern from test_enemy01)

- `game/tests/gdscript/test_combat_enemy_lane.gd`: after P3 +
  STAGGERED asserts, assert `signature_pending` and shape `ring`,
  clear pending/active, then the original circle/radius/telegraph
  asserts unchanged.
- `game/tests/gdscript/test_gameplay_cycle5_lane.gd`: after P3
  entry, assert the full Signature param set (signature=true,
  ring, 3.8, 1.05, 2.6, 30.0, token 3, range 5.0), clear
  pending/active, then all original P3 and per-phase invariant
  asserts (token 2 / range 4.2 / 0.45s floor) unchanged.

Targeted before full rerun: both files pass standalone
(6 tests/40 asserts and 6 tests/601 asserts, 0 failing,
0 SCRIPT ERROR; targeted-*.log).

## Tree-moving note

Tree was moving throughout: `git status --porcelain` 584 lines at
start (12:58Z) -> 589 pre-rerun (13:04Z) -> 589 at end (13:08Z),
pre-rerun and end status hashes identical
(319aed4f...). Status diff before/after: only this lane's 2 test
files plus 4 other lanes' new untracked studio paths
(DECISION-PACK-CYCLE13, decisions-cycle13/, elyra-halo-cycle13/,
qc-cycle12/). Caveat: content edits inside already-modified files
do not show in status; the Signature source files
(remnant_dummy/telegraph_decal/arena/telegraph_marker_3d, mtimes
12:43-12:44Z) and both edited test files (mtimes 09:43Z / 07:52Z
pre-fix) were not being concurrently edited. Test count stayed
634 across both runs, so no lane added tests mid-window. A later
full run on a further-moved tree may differ.

## Residual / owed

- Independent QC owed (maker != QC).
- Orphaned Objects 60,439 and exit leak warnings unchanged
  pre/post fix — pre-existing, not triaged here.
- Device/playtest/listening/Neonyne verdicts: NOT RUN.
