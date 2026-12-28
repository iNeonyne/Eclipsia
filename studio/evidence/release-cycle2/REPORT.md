# TEST/QC + PERFORMANCE/RELEASE — cycle2 — 2026-12-28

HEAD `123a049b5da347d3e5d631b107a19e801161069d`. No commit, no asset
push, no `.github/workflows/` or `.import` staging, APK not sent/published.
Scope written: `game/tools/proof_ladder.sh` (1 line) + this evidence dir.

## Frozen-tree caveat (important)

Tree was NOT frozen: parallel lanes had uncommitted edits throughout
(status 65 → 177 → 307 → 316 entries during this lane; 23 files changed
under `game/scripts`+`game/scenes`, +1031/-85, plus workflows/docs and
63 untracked generated `.import`). A `git archive HEAD` frozen copy was
attempted and abandoned: partial-clone promisor fetch from origin made
it hang >10 min with 0 bytes extracted (killed; no frozen copy kept).
Mitigation: `git diff -- game/scripts game/scenes game/tests game/tools
| sha256sum` = `9d6ce924…c34` identical before and after Autowork, so
results bind to HEAD + that exact lane WIP, not pure HEAD. Pure-HEAD
rerun still owed once lanes freeze.

## Autowork full suite — FAIL

`timeout 600 ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64
--headless --path game --aw-dir=res://tests/gdscript` (warm cache,
79.7 s, exit 1). Log `logs/06-autowork.log`.

- Tests Run: 516; Passing Asserts: 37,811; Failing Asserts: 15.
- 0 parse errors, 0 SCRIPT ERROR. Leaked-instance/RID warnings at exit
  (249 ObjectDB instances) — pre-existing pattern.
- Fails: `test_main_integration.gd` ×4 asserts;
  `test_integrator_wiring_20261228.gd` ×11 (Dawnbrand Arc after
  resonance, dual_blades vs sword, ult in Ch.8, 1.0 vs 0.5, counts 0).
- Both files passed targeted at integrator time (8 tests/100 asserts;
  8 tests/77 asserts, `studio/evidence/integrator-2026-12-28/`), so
  this is either lane-WIP breakage or full-suite order dependence.
  Targeted isolation NOT RUN validly: `--aw-dir=<file>.gd` runs 0 tests
  (logs `06b-*`, exit 0, 0/0 — do not cite as PASS).

## Residency audit rerun — FAIL 8/15 (was 7/15)

`python3 game/tools/residency_audit.py` exit 1, log `logs/05-residency.log`.
1,869 textures, 913 shipped, all_shipped 2,084.41 MiB RGBA,
worst_resident 2,063.85 MiB vs 80 hard / 64 target (unchanged).
FAILs: mipmapped 2D ×49; model unmipmapped ×3; oversize >2048 ×72
(was 52 — the 63 generated `.import` now count); preview/capture
shipped ×6 = 95.23 MiB; duplicate waste 123.60 MiB RGBA / 10.41 MiB
bytes (94 groups); resident hard+target. PASS now includes
`no_missing_import_images` (0) because the generated `.import` files
exist untracked in the live tree — at pure HEAD they are missing.

## Export-preset exclude proposal — prepared, NOT applied/staged

`export-preset-exclude-proposal.diff.txt`: append `*preview*`,
`*engine_capture*`, `*assets/characters/elyra_hd2d_volume/*`,
`*assets/characters/elyra_lane3_256/*` (~260 MiB RGBA shipped, zero
runtime references verified at HEAD). Still leaves ~1,804 MiB resident;
real fix is one shipping Elyra set + Q-12 streaming, owner-gated.

## APK local build attempt — FAIL (config), not sent

Toolchain present: Temurin JDK 17.0.21.1 (`~/workspace/tools/jdk-17`),
Android SDK platform android-34 + build-tools 34.0.0 + adb 1.0.41
(`~/workspace/tools/android-sdk`), Blazium export templates
0.9.149.release (debug+release), editor settings point at both.
`--export-debug Android studio/evidence/release-cycle2/Eclipsia-cycle2-debug.apk`
exit 1 in 8.1 s, log `logs/07-apk-export.log`:
`Unable to find Android SDK package 'build-tools/36.1.0'` — engine
requires build-tools 36.1.0, only 34.0.0 installed; no
`android-sdk/licenses/` dir; adb daemon `cannot connect to daemon at
tcp:5037: Connection refused` (known Java/TCP block). No APK produced.
Next: install `build-tools;36.1.0` (+ likely `platforms;android-36`,
accept licenses) via the tool lane, then rerun this exact command.
Device install/FPS/thermal: NOT RUN.

## Lint / secrets (changed areas at HEAD)

- gdlint 4.8.0 on 55 `.gd` files changed in HEAD: exit 1,
  168 problems in 24 files (`logs/01-gdlint-changed.log`):
  class-definitions-order 93, max-line-length 34, max-returns 19,
  max-public-methods 7, unused-argument 4, rest ≤3 each.
  Worst: main_3d.gd 30, shard_forms.gd 21, perf_budget.gd 21.
  Style debt, not parse errors; no gdlint config in repo to gate on.
- shellcheck 0.12.0 on changed `game/tools/{proof_ladder,run_blazium}.sh`:
  1 info (SC2012) + stale former android-toolchain aapt2
  path in proof_ladder.sh. Fixed in scope (find under
  `~/workspace/tools/android-sdk/build-tools`, sort -V): shellcheck
  exit 0 after (`logs/02*`), `bash -n` PASS.
- actionlint 1.7.12 on `.github/workflows/*.yml` (read-only): exit 0,
  no findings (`logs/03-actionlint.log`).
- gitleaks 8.30.1 `--redact`: HEAD commit (`HEAD~1..HEAD`, 1 commit,
  9.98 MB) no leaks; working-tree diff (`--pre-commit`, 949.85 KB)
  no leaks. Logs `logs/04*`.

## Verdicts

Autowork FAIL (15 asserts, WIP-contaminated) · Residency FAIL 8/15 ·
APK FAIL config (build-tools 36.1.0 missing), NOT sent · gdlint FAIL
168 style · shellcheck PASS after fix · actionlint PASS ·
gitleaks PASS · Device/FPS/listening NOT RUN.
