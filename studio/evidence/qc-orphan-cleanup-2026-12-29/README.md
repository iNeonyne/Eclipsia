# Independent QC — orphan cleanup fix (targeted files, import first) 2026-12-29

Maker != QC. QC wrote no code (evidence folder only). No art edited,
no push, no APK. Moving tree, HEAD `1feeca80` + uncommitted lanes;
other-lane changes are mixed into the same test files (boss-phase
asserts, s12 persist test, placeholder-MC test) and are NOT verdicted
here — only the orphan-cleanup lines.

## What the fix is (static audit)

- 29 tracked test files carry the cleanup comment; diff removes
  146 `queue_free()` calls and adds 147 `.free()` calls
  (incl. `test_chapter3_greybox` `scene.free()`, previously never
  freed, and `test_main_integration` `_free_main()`).
- Test-only: no production file under `game/scripts`, `game/scenes`
  or `game/tools` contains the cleanup change.
- Remaining `queue_free` mention in each cleaned file is the comment
  text itself. Other test files still use `queue_free()`
  (49 files mention it), so suite-wide orphans are NOT eliminated
  by this fix.

## Method

Import first: `bash game/tools/run_blazium.sh import` exit 0
(`logs/01-import.log`), then targeted Autowork via symlinked
`/tmp/qc-orphan/aw` dir, isolated `ECLIPSIA_SAVE_SLOT_PREFIX`.

## Targeted results (each file alone, all exit 0, 0 SCRIPT ERROR)

| file | tests/asserts | orphans before* | orphans now |
|---|---|---|---|
| test_main_integration | 8/103 PASS | 24,134 | 848 |
| test_gate1a_g5_cycle12 | 8/73 PASS | 2,454 | 550 |
| test_save02_main_death | 3/40 PASS | 1,806 | 318 |
| test_ui_cycle16_20261228 | 6/77 PASS | 1,526 | 235 |
| test_combat3d | 17/186 PASS | 1,264 | 490 |
| test_cast8_01_enemy_sprite | 15/464 PASS | 359 | 175 |
| test_cast8_05_per_crystal_shards | 8/1,216 PASS | 115 | 0 |
| test_chapter3_greybox | 3/43 PASS | 116 | 0 |

*Before = last recorded per-file counts in prior evidence logs
(ui-cycle16 / residency-adopt-cycle18 / quest-2026-12-28);
test counts/asserts have since grown in some files, so this is a
directional comparison, not a frozen A/B.

## Verdict

- **PASS as a targeted cleanup:** every targeted file passes alone,
  orphan counts drop ~75–97% per file (2 files to zero), no
  double-free / use-after-free / SCRIPT ERROR from immediate
  `free()` of off-tree (and a few in-tree test) roots.
- **FAIL / NOT DONE if the claim is orphan elimination:** 6 of 8
  targeted files still report residual orphans (175–848). Those are
  nodes created and never freed at all (not `queue_free`), incl.
  ~106/main-instance in test_main_integration — a further cleanup
  pass (test helpers + detached production subtrees) is owed.
  1 ObjectDB instance still leaked at exit in combined run.
- **Combined 8-file run:** 68 tests / 2,212 passing / **3 failing**
  (all `assert_true` in new `test_s12_persist_failure_never_claims_autosaved`,
  which passes alone 8/73) / 2,607 orphans, exit 1
  (`logs/02-targeted.log`). Cross-file/order or parallel-lane
  interference; not attributable to the orphan lines on current
  evidence, but a combined/full-suite green is NOT proven here.
  Rerun identical (68/2,212/3/2,607, exit 1,
  `logs/04-targeted-rerun.log`) — deterministic, not a flake.
  Pairwise gate1a_g5 + each of cast8_01/cast8_05/combat3d/
  save02/ui_cycle16 all PASS (`logs/pair-*.log`), so it is
  cumulative shared-state/order dependence in the s12 test
  isolation, owed by that lane before a full-suite claim.

## NOT RUN

Full Autowork suite, frozen-tree rerun, device/FPS/touch,
listening, playtest, look verdict. Passes no gate; Gate 1A
unchanged. No art/push/APK.
