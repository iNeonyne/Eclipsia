# TRUTH-01 frozen-tree truth rerun — 2026-12-28

Bound commit: `ead539cfd91cd76429264f4cb30c8878a7e8c00c` (HEAD at start and end).
Engine: Blazium `0.9.149.release (4.8.dev.blazium).60a2daaec`
(`~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64`).
Window: 2026-12-28T08:48:56Z–09:08:21Z. No game code/assets edited by this
lane, no commit/push, no APK built or sent.

## Verdict: FAIL (truth ladder not clean; G6 stays FAIL)

| # | Check | Command (exact, see logs) | Exit | Verdict |
|---|---|---|---|---|
| 0 | Preflight | `git rev-parse HEAD`; `git status --short`; `Blazium… --headless --version` | 0 | PASS — HEAD ead539c, only pre-existing `M .github/workflows/studio-workflow.yml` |
| 1 | Residency/static (main tree, pre-import) | `python3 game/tools/residency_audit.py` | 1 | **FAIL** 7/13 — worst resident 1368.15 MiB vs 80 hard / 64 target; mipmaps, >2048 pages, duplicate waste 123.23 MiB |
| 2 | Import (cold, main tree) | `timeout 600 Blazium… --headless --path game --import` | 124 | **FAIL** — timed out at 600 s (~94% reimport, 0 error lines); note `run_blazium.sh import` allows only 300 s, `proof_ladder.sh` 600 s. Generated `game/.godot` (376 MiB, gitignored) + untracked `.import` files for assets lacking them at HEAD |
| 3 | Frozen snapshot verify | hash every tracked `game/` file vs HEAD blob | — | PASS — 5,537 tracked files, 537 LFS skipped, 0 mismatches (see method note) |
| 4 | Import resume (frozen snapshot) | `timeout 1200 Blazium… --headless --path ~/workspace/.truth-frozen/game --import` | 0 | PASS — cache from step 2 was effectively complete; resume finished in ~16 s |
| 5 | Autowork suite (frozen) | `timeout 900 Blazium… --headless --path ~/workspace/.truth-frozen/game --aw-dir=res://tests/gdscript` | 1 | **FAIL** — 408 tests run, 35,600 passing asserts, **1 failing assert**; 249 ObjectDB instances leaked at exit (+ RID leaks) |
| 6 | Chapter 1 headless playthrough / route walk (frozen) | `timeout 600 Blazium… --headless --path ~/workspace/.truth-frozen/game -s tools/playthrough_ch1_3d.gd` | 0 | PASS — 35/35 `PLAYTHROUGH … PASS` incl. no-teleport (max_step_m=0.397 < 0.5); dialogue/boss programmatic, HP topped (script's own caveats) |
| 7 | Draw-call probe (frozen, headless static) | `timeout 600 Blazium… --headless --path ~/workspace/.truth-frozen/game -s tools/perf_worst_view.gd` | 0 | PASS (static only) — worst total_est 80 (spawn 80, ford 77, plaza 69, alba_door 65, shrine 61), design tier ≤120; renderer draws NOT RUN (headless dummy) |
| 8 | Town probe (frozen, headless) | `timeout 600 Blazium… --headless --path ~/workspace/.truth-frozen/game -s tools/town_perf_probe.gd` | 0 | PASS — route sweep PASS (174 steps, 0 blocked), 0 visible placeholder meshes on main route, hd2d bound/present; renderer draws NOT RUN (headless) |
| 9 | Runtime smoke (frozen) | `timeout 600 Blazium… --headless --path ~/workspace/.truth-frozen/game --quit-after 180` | 0 | PASS |
| 10 | Residency (frozen, post-import `.import` set) | `python3 ~/workspace/.truth-frozen/game/tools/residency_audit.py` | 1 | **FAIL** 7/13 — worst resident 2063.85 MiB vs 80/64; 1,869 textures (vs 1,806 pre-import: importing HEAD assets that lacked `.import` makes huge atlases count as shipped, e.g. 4× 72 MiB cast atlases) |
| — | Device / FPS / touch / thermal | — | — | NOT RUN |
| — | APK BUILT / install / smoke | — | — | NOT RUN (explicitly out of scope) |
| — | Listening, fresh-player playtest, Neonyne verdicts | — | — | NOT RUN |
| — | FPS-equivalence 30/60/120 (G6) | — | — | NOT RUN |

## First/only failing test (Autowork)

`res://tests/gdscript/test_cycle5_integrator.gd :: test_plaza_draw_calls_within_budget`
— `[FAIL] assert_eq failed (Expected: 127, Got: 136)` (log 05, line 814;
context `BRIARFORD_MODELS placed=136 … merged=136->295`). This is the sole
`[FAIL]` in the suite. Suite-count drift resolved for this tree: frozen
HEAD = **408 tests / 35,601 asserts** (35,600 pass + 1 fail), superseding
the 296/11,124 (cycle6) and 291/11,054 (cycle7) figures. Exit leaks remain:
249 ObjectDB instances + GodotBody3D/Area3D/Shape3D/material/mesh RID leaks.

## Method note — tree moved mid-run, so checks 4–10 ran on a frozen snapshot

During the cold import (step 2), a parallel lane edited the main tree
(6 tracked scripts modified 08:55–08:58Z, new
`game/tests/gdscript/test_gate1a_code_blockers.gd` +
`game/docs/GATE1A-CODE-INVENTORY.md`; see log 02b). Those edits are **not**
this lane's and were left untouched. To bind evidence to ead539c, `game/`
was copied to `~/workspace/.truth-frozen/game`, the 6 modified scripts were
restored from HEAD blobs, the parallel lane's untracked files were removed
from the copy, and every tracked file was hash-verified against HEAD
(0 mismatches, LFS files skipped). A `git worktree` attempt was abandoned
(LFS smudge too slow; `/tmp` is a 512 MiB tmpfs). The snapshot was deleted
after the run. Residency step 1 ran on the main tree before the parallel
edits; step 10 is the frozen-tree equivalent.

## Cleanup / final tree state

- Removed `game/.godot` import cache (376 MiB, gitignored) and the frozen
  snapshot. Untracked `.import` files generated by step 2 were already gone
  at final status (removed by the parallel lane or its tooling — not by me).
- Final `git status --short` (log 11): pre-existing
  `M .github/workflows/studio-workflow.yml`; parallel lane's 6 modified
  scripts + 2 untracked files (+.uid); `?? studio/evidence/` (this bundle).
  Nothing else. HEAD unchanged: ead539c.

## Logs

`logs/00-preflight.txt` … `logs/11-final-git-status.txt` — each log's first
line is the exact command, last line `EXIT_CODE=<n>`. Log 02 is the full
cold-import output (9,697 lines, ANSI codes retained).
