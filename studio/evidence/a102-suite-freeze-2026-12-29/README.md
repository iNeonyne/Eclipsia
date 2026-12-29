# A-102 suite freeze — 2026-12-29

Maker run (Lane A). Independent QC owed (M2 / other lane) — makers never self-QC.
Gate 1A unchanged 0/18, Chapter 1 NOT READY. No push, no APK.

## Freeze definition used
Tree is dirty/moving overall (HEAD `1feeca8079351a354d2c731978db8a51cd4d2977`,
~1,703 porcelain entries, other lanes active), so a git-SHA freeze was
impossible without committing other lanes' work. Freeze = SHA-256 manifest
of 288 code files (`game/**/*.gd|tscn|sh|py` + `project.godot`, excl.
`.godot/`) taken before the run and verified byte-identical after it.
That is a frozen-window proof for code, not a frozen-tree/Q-1 claim.

- `manifest-before.json` — first manifest; superseded after a parallel
  residency lane landed `cast_residency.gd` + `test_residency_lru_bound_20261229.gd`.
- `manifest-freeze.json` sha256 `a058a5f883df7241d3c89f3c77e752d9ffd47f2c98c512acd342896b1879c516`
- `manifest-freeze2.json` sha256 `1fb05e464d8148e34d626e864cf7068e96256e30f9600302c54a4f16fb67e74a`

## Runs
1. `autotest.log` — FAIL exit 1: 732 tests / 45,855 passing / **1 failing**
   assert, SCRIPT ERROR 0, Orphaned Objects 11,057.
   Fail: `test_cast_planner_invalid_ids_defer_not_crash`
   (`test_chunk_cast_residency_guards_20261229.gd:131`) expected 3
   `unknown_group` deferrals, got 1. Cause: parallel residency change
   dedupes wanted ids; invalid entries have no group id (`_gid == ""`)
   and collapse to one deferral — they cannot be deferred by name.
   Fix (this lane, test only): expectation 3 → 1 with rationale comment.
   Targeted reruns PASS: guards 8 tests/43 asserts, LRU-bound 4/13.
2. `autotest2.log` — **PASS exit 0: 732 tests / 45,856 passing asserts /
   0 failing**, SCRIPT ERROR 0, `[FAIL]` 0, `.ctex` mentions 0,
   Orphaned Objects 11,057. Manifest unchanged during run.

Import ran first inside `run_blazium.sh autotest` both times
(import-before-autotest enforced). Route proof was run by a parallel
lane in the same window (`GATE1A PASS` in its log); not duplicated here.

## Leak triage (open)
Orphaned Objects 11,057 in both runs (identical — deterministic, not
run-to-run growth) vs M2's earlier 359 baseline on a targeted run.
Exit leaks: 148 ObjectDB instances, 11 CanvasItem RIDs, dummy
texture/text/font RIDs. Full-suite orphan count is not yet triaged to
owners; A-102 leak leg stays open. Do not claim leak PASS.

## Still NOT RUN / owed
- Independent QC rerun of this freeze (M2 checklist §0–§13).
- Q-1 truth ladder on a truly frozen (committed) tree.
- Device/FPS/touch, listening, fresh-player playtest, look verdict.
- Orphan/leak owner triage.
