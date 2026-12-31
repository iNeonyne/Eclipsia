# CI — Blazium (owner-adopted 2026-12-30, workflow research item 5)

Shape copied from godot-ci / setup-godot (MIT). Those are vanilla-Godot
templates, **not drop-ins**: Eclipsia CI fetches pinned Blazium 0.9.149 +
templates and caches them. Never silently test upstream Godot — every
fetch step fails loudly if its pinned URL variable is unset.

Files:
- `studio/github-workflows/ci-blazium.yml` — workflow copy (4 jobs:
  headless import → gdUnit4 + zero-test guard; Xvfb golden
  informational; Android debug export artifact).
- `studio/tools/gdunit4_zero_test_guard.sh` — zero-test guard (below).

## Status: GitHub Actions NOT RUN — token workflow-scope blocker

The hourly-upload token lacks the `workflow` scope, so automation cannot
write `.github/workflows/`. `.github/workflows/studio-workflow.yml` is
local-only: **do not edit/commit it from automation.** The workflow copy
therefore lives in `studio/github-workflows/` until activation.

Activation is an **owner decision**, two options:
1. **Paste via GitHub web UI** (no token change): repo → Actions → New
   workflow → paste `ci-blazium.yml` contents as
   `.github/workflows/ci-blazium.yml`, commit in the browser. Then set
   repo variables (Settings → Secrets and variables → Actions →
   Variables): `BLAZIUM_EDITOR_URL`, `BLAZIUM_TEMPLATES_URL`.
2. **Grant a workflow-scoped token** to the upload path, then automation
   copies the file into `.github/workflows/` on the next hourly upload.

Public-repo Actions minutes are free; no spend either way. Until one
option is picked, CI runs locally only (below) and GitHub Actions stays
honestly NOT RUN.

## Blockers before first green GitHub run

1. **Distribution URLs UNVERIFIED.** Pattern checked 2026-12-30:
   downloads at blazium.app/download, CDN `cdn.blazium.app/{channel}/
   {version}/`, templates pack `Blazium_v{version}_export_templates.tpz`
   (~1.55 GB — cache is load-bearing). Exact 0.9.149 URLs were not
   confirmed, so they are repo variables, not guessed in YAML. Editor
   zip SHA-256 pin in the YAML is the locally used
   `BlaziumEditor_v0.9.149_linux.x86_64.zip`
   (`bbdf9493…f2374fb1`); UNVERIFIED that CDN packaging is byte-identical
   — if the checksum fails on first run, verify the source, then update
   the pin deliberately. A first-party `setup-blazium-engine` action
   reportedly exists (blazium-games org); pin/inputs UNVERIFIED —
   evaluate before replacing the fetch steps.
2. **gdUnit4 not merged into game3d yet.** `game3d/addons/gdUnit4/` +
   `game3d/tests/` come from selftest lane3 (gdUnit4 v6.2.3, MIT,
   pinned; 10/10 tests). Until merged, the test job fails at the guard
   setup check (exit 2) — correct behaviour, not a CI bug.
3. **Android preset not merged yet.** `game3d/export_presets.cfg` from
   selftest lane4 + `textures/vram_compression/import_etc2_astc=true`
   in `game3d/project.godot` (export fails without it). CI generates a
   throwaway debug keystore on the runner; never commit a real keystore.
   Editor-settings path on a fresh runner is UNVERIFIED (marked in YAML).
4. **Golden informational.** Old golden baselined at 480 before the 640
   owner pick; re-baseline at 640 and prove lavapipe stability before
   promoting the Xvfb job from `continue-on-error` to a hard gate.
   Golden diff is regression evidence, never an art-quality score
   (art = visual QC ≥85/style ≥85 + owner verdict).

## Zero-test guard

gdUnit4 (like GUT) exits **0 having run zero tests** when the test dir
is wrong/empty — green CI that tested nothing. Proven live this lane:
empty dir → gdUnit4 prints `No test cases found, abort test run!` and
`Exit code: 0`. `studio/tools/gdunit4_zero_test_guard.sh` wraps the run
and fails unless: an `Overall Summary` line exists, test cases > 0,
errors = failures = 0, gdUnit4 exit = 0 (100/101/103 all FAIL), and a
JUnit `results.xml` was produced. Exit 1 = guard FAIL, 2 = setup error.

## Local CI (run this now — it is the real gate until Actions activates)

```bash
cd ~/workspace/Eclipsia
GODOT_BIN=~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64
# 1. headless import (builds the class cache gdUnit4 needs)
"$GODOT_BIN" --headless --path game3d --import
# 2. tests via guard (after lane3 merge into game3d/)
PROJECT_DIR=game3d bash studio/tools/gdunit4_zero_test_guard.sh
# guard debugging: bash studio/tools/gdunit4_zero_test_guard.sh --parse-log <tests.log>
```

Full local lanes (boot/golden, bot, export, perf) already exist in the
selftest harness (`~/workspace/your_files/selftest/run_all.sh`, merge
map in its README); this doc does not duplicate them.

## Evidence (actually run 2026-12-30, Blazium 0.9.149)

| Check | Result |
|---|---|
| Guard vs selftest lane3 project (import first) | **PASS** — `Overall Summary: 10 test cases \| 0 errors \| 0 failures`, exit 0, results.xml present |
| Guard vs empty test dir | **FAIL as required** — gdUnit4 exit 0 / "No test cases found", guard exit 1 |
| Guard `--parse-log` synthetic `0 test cases` summary | **FAIL as required** — exit 1 |
| Guard `--parse-log` real 10-test log | PASS — exit 0 |
| Guard vs `game3d/` (gdUnit4 not merged) | Setup FAIL exit 2 with merge instruction — expected until lane3 lands |
| Guard without prior `--import` | FAIL (no summary; parse error in log) — import step is mandatory, hint added to message |
| `ci-blazium.yml` YAML parse (PyYAML) | PASS — 4 jobs (import/test/golden/android-debug) |
| GitHub Actions run | **NOT RUN** — workflow-scope token blocker (above) |
| Android export on runner | **NOT RUN** — preset merge + URL variables owed; local lane4 export PASS (34.4 MiB debug APK), device install NOT RUN |

Tests are for code logic; they never replace visual QC or the owner
look verdict. Candidate ≠ done; Chapter 1 NOT READY, Slice Proof NOT PASSED.
