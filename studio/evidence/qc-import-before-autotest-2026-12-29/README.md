# Independent QC — import-before-autotest runner + studio docs sync

2026-12-29, non-art QC lane (maker lane:
`evidence/import-before-autotest-2026-12-29/`). No art edited,
no push, no APK. Tree: HEAD `1feeca80`, moving tree.
**Verdict: PASS** (runner enforcement + docs sync as scoped).
Gate 1A still **0/2 (0/11 G1A-G, 0/7 G1A-P)**, Chapter 1
NOT READY, strictly-final art 0, G6 NOT PASS. This QC passes
no gate.

## Runner enforcement — PASS

- `python3 -m unittest game.tools.tests.test_runner_import_order -v`
  — **7/7 PASS** (rerun independently).
- Adversarial stub-binary checks (QC, temp layout, real tree
  untouched) — **all PASS**: default no-arg (= `all`) imports
  exactly once then autotest→playthrough→run; `import` alone
  imports only; bad arg / `--skip-import` exit 2 with no
  import/autotest call; `SKIP_IMPORT` / `ECLIPSIA_SKIP_IMPORT` /
  `NO_IMPORT` env tricks have no effect (still import first);
  `run 42` passes `--quit-after 42` after import; failing stub
  import blocks `autowork`/`playthrough`/`run`/`all` (nonzero
  exit, no downstream call — `autotest` blocking is in the 7/7);
  preset `ECLIPSIA_SAVE_SLOT_PREFIX` reaches the autotest call.
- `proof_ladder.sh --with-apk … --json …` with failing import:
  exit 1, only the import call made, AUTOTEST/RUNTIME/BUILT
  printed NOT RUN (blocked), JSON records all three NOT_RUN,
  DEVICE NOT_RUN. Bad arg exit 2 / missing `--with-apk` value
  nonzero, nothing run.
- Timeouts + save-slot prefix unchanged vs HEAD: import 1200 s,
  autowork 300 s, autotest 600 s, playthrough/run 300 s,
  ladder IMPORTED 1200 s / others 600 s, `--quit-after 180`,
  `awtest_$$_$RANDOM` default prefix.
- `bash -n` clean both scripts; ShellCheck
  (`~/workspace/tools/bin/shellcheck`, not on PATH) exit 0.

## Studio docs sync — PASS

`studio/CURRENT.md`, `studio/STATUS.md`,
`studio/03-ROADMAP-P0-P1.md`, `game/README.md` and the maker
evidence agree: enforcement scope, stub 7/7, real-tree
import/full suite NOT RUN, full suite OOM exit 137, lazybind
PASS 4/83, atlas-alpha FAIL, validator 135/16/28 + 149 routes,
Gate 1A 0/2, NOT READY, strictly-final art 0. No stale
AUTOTEST-before-IMPORTED rung order remains in those files or
`workflows/57-ci-headless-build-test-automation.md` (which
already lists STATIC→IMPORTED→AUTOTEST→RUNTIME→BUILT→DEVICE).
This QC flips the "QC owed" tags for this item only.

## validate_studio — PASS

`python3 tools/studio/validate_studio.py` exit 0:
135 topics, 16 roles, 28 tool files; finder routes 149,
missing targets 0; tickets 4 Ready / 22 legacy prep;
"PASS: Eclipsia studio workflow integrity".

## NOT RUN / residual (non-blocking)

- Real-tree import + full Autowork suite: **NOT RUN** (moving
  tree, `.import` churn, prior OOM exit 137). Next quiet-tree
  run must go through the enforcing runner; that is the
  real-tree proof. Device/FPS/listening/playtest/look NOT RUN.
- Historical `studio/ch1-2h/lane-c/run_harness.sh` imports
  before autowork but is not fail-closed (and points at the
  old `Eclipsia-Godot` tree) — out of maker scope, noted only.
- Direct `--aw-*` examples remain in test-file headers /
  `tools/APPS.md`; `game/README.md` now warns they must import
  first. Enforcement covers the two runners, not raw CLI use.
