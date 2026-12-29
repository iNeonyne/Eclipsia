# Import-before-autotest enforcement — maker lane 2026-12-29

Non-art lane. No art/sprites edited, no push, no APK.
Tree: HEAD `1feeca80`, moving tree (parallel art lanes; art
cycles after cycle 20 are not synced by this lane).
Gate 1A still **0/2 (0/11 G1A-G, 0/7 G1A-P)**, Chapter 1
NOT READY, strictly-final art 0. Maker lane — independent
code QC owed (makers never self-QC).

## Why

Cycle-19 cast integration shipped split pages that were never
imported: 13 pages had no `.godot/imported/*.ctex`, which
surfaced as the cycle-20 `test_npc_lazybind_cycle4` FAIL and,
in a pre-import full-suite run, 672 tests / 33,016 failing
asserts (missing-`.ctex` cascade, not code failures). See
`evidence/lazybind-atlas-code-2026-12-29/`. The runners made
import optional: `run_blazium.sh autowork|autotest|playthrough|run`
never imported, and `proof_ladder.sh` ran AUTOTEST even when
IMPORTED failed (its header also listed the rungs in the wrong
order, AUTOTEST before IMPORTED).

## Change

- `game/tools/run_blazium.sh`: `autowork`, `autotest`,
  `playthrough` and `run` now run headless `--import` first
  (1200 s cold-import budget unchanged) and fail closed under
  `set -e` if it fails. No skip flag. `all` imports exactly
  once, then autowork → playthrough → run. Timeouts and the
  per-run save-slot prefix are unchanged.
- `game/tools/proof_ladder.sh`: rung order corrected to
  STATIC → IMPORTED → AUTOTEST → RUNTIME → BUILT → DEVICE.
  If IMPORTED fails, AUTOTEST/RUNTIME/BUILT are **NOT RUN
  (blocked)** instead of running against an unimported tree;
  overall exit stays 1. DEVICE still always NOT RUN.
- `game/README.md`: run/test section now states the rule and
  points at the runners; direct `--aw-*` invocations must
  import first themselves.
- `game/tools/tests/test_runner_import_order.py` (new): stub-
  binary ordering tests (below).

Out of scope / unchanged: `studio/ch1-2h/lane-c/run_harness.sh`
already imports before autowork; historical evidence scripts
under `art/` are records, not runners; `workflows/` sync owed
(Playbook lane, not edited here).

## Proof (maker, stub binary — real import/autotest NOT RUN)

`python3 -m unittest game.tools.tests.test_runner_import_order -v`
— **7/7 PASS**: autotest/autowork/playthrough/run each log
`--import` before the test/run call; `all` imports exactly
once; a failing stub import blocks autotest (nonzero exit, no
`--aw-dir` call) and blocks proof-ladder AUTOTEST/RUNTIME as
NOT RUN. `bash -n` clean on both scripts. ShellCheck NOT RUN
(not on PATH in this shell).

Real-tree import + full Autowork suite: **NOT RUN by this
lane** — import mutates `.import` sidecars on a moving tree
shared with art lanes, and the last full-suite attempt was
OOM-killed (exit 137, `evidence/qc-nonart-2026-12-29/`).
Next quiet-tree/frozen run must go through the enforcing
runner; its result is the real-tree proof.

## Non-art results synced into CURRENT/STATUS/roadmap

From `evidence/lazybind-atlas-code-2026-12-29/` (maker) and
`evidence/qc-nonart-2026-12-29/` (independent QC):

- Lazybind: **PASS** targeted + QC PASS (4/83; far
  60.000 MiB/10 pages → plaza 127.500/184; 0 missing `.ctex`
  for 120 split PNGs; 14 `.import` uid-only diffs).
  `test_cast8_01_enemy_sprite` PASS 15/464.
- `page_split.py` quantized-alpha guard: **PASS** (16/16
  python tests; real tree refuses exit 1 naming 24 quantized
  sources, writes nothing). Shipped atlas alpha: **FAIL**
  until alpha-exact art rebuild — unchanged, art lane owed.
- Systems hardening: **PASS** (`test_systems_hardening_20261229`
  8 tests; QC combined targeted 27 tests / 578 asserts / 0
  failing). QC notes (non-blocking): unguarded `neighbours`
  cast in `chunk_streaming.register`; `main_3d`
  `state`/`world_deltas` still rely on upstream save sanitiser.
- Playbook validator: **PASS** (`validate_studio.py` exit 0,
  135 topics / 16 roles / 28 tool files / 149 routes;
  `test_find_playbook.py` 53 OK).
- Full Autowork suite: **NOT RUN** (OOM-killed exit 137 at
  `test_integrator_cycle2`, 0 FAIL lines before kill).
  Device/FPS/listening/playtest/look: **NOT RUN**.
- **Gate 1A 0/2, G6 NOT PASS** (Q-1 frozen/FPS/device owed).
  This lane passes no gate.

## Independent QC handoff

1. Rerun the 7 stub tests; try to make any runner path reach
   `--aw-dir`/`--quit-after`/playthrough without a prior
   successful `--import` (incl. `all`, bad args, env tricks).
2. Confirm timeouts/save-slot prefix unchanged vs HEAD diff.
3. On a quiet tree, run `game/tools/run_blazium.sh autotest`
   and record import + suite counts (watch memory: prior
   full-suite OOM exit 137).
4. Confirm no PNG/art file changed in this lane's diff:
   `game/tools/run_blazium.sh`, `game/tools/proof_ladder.sh`,
   `game/tools/tests/test_runner_import_order.py`,
   `game/README.md`, `studio/CURRENT.md`, `studio/STATUS.md`,
   `studio/03-ROADMAP-P0-P1.md`, this evidence folder.
