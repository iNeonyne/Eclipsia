# 57 — CI / Headless Build & Test Automation (local-first)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 57 — CI / Headless Build & Test Automation (local-first). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

**Gate ownership:** owner = 57 playbook maker; checker = independent agent for code/technical proof (maker ≠ checker), user look verdict for art (no art-QC gate); every gate measurable (count/threshold/capture/device rung) with evidence path, else **NOT RUN** with unblock condition. Budgets = BOUNDARIES.md pointer.
Researched/written 2026-12-27. Eclipsia: **HD-2D iso, mobile-only
Android**, Blazium **0.9.149** + GDScript, agents-only development,
Neonyne directs from mobile and does not code. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer; variants are defects.

**Labels:** `[Canon]` locked direction (contract §1 precedence) · `[Sourced]`
official/vendor/primary source cited in §17 · `[Local]` verified
read-only on this VM 2026-12-27 (file read / listing, nothing built) ·
`[Proposal]` Eclipsia recommendation or starting budget, **not measured**
· `[Verify]` must be confirmed in pinned Blazium 0.9.149 / on device
before being claimed. Every performance/time number below is
`[Proposal]` and **NOT RUN** until the pipeline in §5 exists and has
been timed on this VM.

**Boundaries — who owns what.** This playbook owns the *end-to-end
automation pipeline*: the real entry points (§2), stage order,
stage budgets/timeouts/caching, exit codes, the machine+human report
format, when each stage runs (ticket / integration / milestone),
pre-commit hook scope, flaky-test and golden-file policy *as pipeline
mechanics*, artifact retention/cleanup, the device-stage interface, and
failure-triage ownership. It does **not** re-own:

| Subject | Owner | This file may only |
|---|---|---|
| Coding/GDScript architecture, testing craft, test pyramid layers, verify.sh proposal (does not exist) | **40** (§5–§6) | implement/extend its §6.2 spec; link, never restate its craft rules |
| QA/playtest method, proof ladder, severity, playtest protocol | **27** | consume its rungs/verdict words; never redefine PASS |
| Asset validation layers, per-asset budgets, import contract | **41** | call its validators as one stage; never copy its tables |
| Version control / backup / milestone mirror mechanics | **37** | state pipeline consequences (local-first, no routine push) |
| Google Play release, AAB, tracks | **35** | gate the release stage off; never describe Play steps |
| Security/secrets policy | **38** | apply it to keystores/logs/artifacts |
| Studio/playbook integrity (counts 138 topics/16 roles/28 tool files, enumeration to 140, navy/blue allowed PB-D4) | `tools/studio/validate_studio.py` + `workflows/find_playbook.py` | run as a docs stage; report FAIL as-is, never waive |
| Renderer lock / device protocol | **52** | record renderer in every report; never flip it (PB-D6) |
| Device performance proof / profiling gate | **08** (+29 tiers) | define the adb interface; verdict stays 08/Neonyne |
| Per-tool commands/gotchas | `workflows/tools/blazium.md`, `workflows/tools/android-toolchain.md`, `workflows/tools/scrcpy-adb.md` (scrcpy NOT INSTALLED, adb installed), `workflows/tools/gitleaks.md` | records in workflows/tools/ — NOT installed proof; BOUNDARIES Tool Status wins |

Supersedes: nothing. It is the delta 40 §6.2 asked for — 40 proposed a verify.sh; it was never built — real scripts in §2 are the pipeline. If 40 and 57 disagree on *pipeline mechanics*
(stage order, exit codes, report shape), 57 wins and 40 gets a
≤5-line summary + link at next edit (BOUNDARIES tie-break rules 1–2: owner wins). If they
disagree on *what a good test is*, 40 wins. Excluded, never re-propose:
localization, marketing, monetization (accessibility is IN SCOPE, PB-D11) (BOUNDARIES tie-break rule 6).

---

## 1. Decision question

> **How do agents prove, with one local command and a report Neonyne
> can read on a phone, that a change to a 3D-isometric Android game
> parses, imports, passes its tests, loads its scenes, validates its
> assets, and exports a debug APK — without routine GitHub Actions,
> without MCP/network editor services, without spending, and without
> ever confusing headless green with rendering or device proof?**

Sub-questions this file must answer: what runs per ticket vs per
integration vs per milestone; how long each stage may take before it
is itself a defect; what exit code / verdict each failure class gets;
how flakes and goldens are handled so agents cannot game green; where
artifacts live and when they are deleted; how secrets/keystores stay
out; and who triages which red stage.

## 2. Verdict in one page

- **Real entry points (only these exist):**
  `game/tools/run_blazium.sh [import|autowork|autotest|playthrough|run|all]`,
  `game/tools/proof_ladder.sh [--with-apk <out.apk>] [--json <out.json>]`
  (STATIC→IMPORTED→AUTOTEST→RUNTIME→BUILT→DEVICE; DEVICE always
  NOT RUN there), `game/tools/asset_validator.py [--self-test|--dedupe|--hash-check …]`,
  `game/.autoworkconfig.json` → `game/tests/gdscript/test_*.gd`.
  **`verify.sh` / `validate_content.py` / `scripts/autotest.gd`
  do NOT exist** — below they are proposals only, never described
  as existing/runnable. Do not invent a wrapper name in tickets;
  cite the real command run.
- **Validator/finder tests:** `python3 game/tools/asset_validator.py --self-test`
  (validator self-test) + `--hash-check <file>` pre-creation
  duplicate finder + `--dedupe` report; finder/validator FAIL =
  stage FAIL. Autowork tests via `run_blazium.sh autotest`
  (assert test count >0 from output — exit 0 with zero tests = FAIL).
- **Local-first:** no routine GitHub Actions; push/PR/release/APK
  distribution need explicit user approval; never force-push.
  actionlint/shellcheck/pre-commit/gitleaks are installed
  (`~/workspace/tools/bin/`, gitleaks) — use them, don't propose
  lefthook as if installed.
- **Headless ≠ rendering ≠ device.** Report highest rung reached
  + NOT RUN rungs by name. Renderer locked gl_compatibility;
  pipeline records it, never flips. Debug signing only in
  automation; release/AAB = user-gated (35).
- **Independent QC:** maker runs pipeline; independent checker
  reruns proof claims. Hooks are convenience, never the gate.

## 3. Snapshot — verified read-only 2026-12-28 at HEAD 6dff073 `[Local, historical]` (superseded as a current-state claim by later commits; re-verify before quoting; dirty worktree will differ)

Inspected, not modified; nothing built, no APK produced, no push. Counts below are at HEAD, not the working tree.

| Fact | Evidence |
|---|---|
| `game/tools/proof_ladder.sh` **exists** (tracked at HEAD 6dff073) | `game/tools/` also holds `asset_validator.py`, `capture_ui.gd`, `residency_audit.py`, `resource_streamer.gd`, `run_blazium.sh`, `sprite_validator.py`, allowlist. There is **no** `tools/proof_ladder.sh` at repo root — root `tools/` holds only `APPS.md` + `studio/` |
| `game/tools/proof_ladder.sh` rungs | STATIC→IMPORTED→AUTOTEST→RUNTIME→BUILT→DEVICE; optional `--with-apk` / `--json`; DEVICE always NOT RUN there. Cite this exact path in tickets — never `tools/proof_ladder.sh` (does not exist) |
| `game/tools/run_blazium.sh` exists | subcommands `import|autowork|autotest|playthrough|run|all` (verify in script before quoting timeouts/flags) |
| Autowork config present | `.autoworkconfig.json` = `{"include_subdirectories":true,"test_directories":["res://tests/gdscript"]}`; 64 `test_*.gd` files under `game/tests/gdscript/` at HEAD (earlier 19 was stale; recount before quoting) |
| Playthrough harness present | HISTORICAL claim — re-verify: current run_blazium.sh playthrough = `-s tools/playthrough_ch1_3d.gd`; autotest = `--aw-dir=res://tests/gdscript` |
| No `lefthook.yml`, no `gdlintrc`/`.gdlintrc` in project | absent from project root listing — lint/format/hook config is unadopted, not merely unwired |
| Preset `Android` | `com.eclipsia.game`, arm64-v8a only, `gradle_build/use_gradle_build=false`, version code 1 / name `0.1.0` |
| Renderer LOCKED `gl_compatibility` | `project.godot` both keys (52) — pipeline records, never flips
| Main scene | `res://scenes/main.tscn`; features `4.8, GL Compatibility` |
| `.godot/` cache exists | `imported/`, uid/class caches present — warm-cache timings will flatter; clean-room mode must delete/ignore it (§6) |
| Repo root is the Eclipsia checkout root; `game/` is a subdir | `git -C game status` **works** (git finds the parent repo; verified 2026-12-28) — the old 'not a git repository' claim was false. Wire pre-commit (installed, `~/workspace/tools/bin/pre-commit`) at the checkout root; lefthook is NOT INSTALLED |
| Tools installed | BOUNDARIES Tool Status (single source — not restated here); per-tool commands in `workflows/tools/` |
| Export templates pinned | `~/workspace/tools/blazium/export_templates/0.9.149.release/` (machine-local) |
| `asset_validator.py` current (verified 2026-12-28) | HD-2D-aware: cast PNG lossless/no-mips, town model textures dimension-only (mips allowed), GLB magic/mesh checks, duplicate finder (`--dedupe`/`--hash-check`); `--self-test` mutation check PASS when run by fixer D (rerun for proof) |

Prior proof on record (40): old 2D slice Autowork **215 tests / 6,110
asserts** PASS + **52** playthrough checks. `[Proposal]` Those numbers
are a *historical ceiling*, not the new floor: the 3D pivot + reuse
audit (keep/adapt/delete test sets) decides which tests survive, and
the count floor is set from the first green 3D run (§8). Quoting
215/6110 as current 3D proof would be exactly the stale-green failure
this playbook exists to prevent.

## 4. Reference approaches — take / adapt / reject

Per 44: ≥3 reference approaches, primary sources, one failure case.
Full URLs verbatim in §17.

### 4.1 Godot/Blazium headless CLI as the CI substrate — TAKE

`[Sourced]` `--headless` = headless display + Dummy audio, required on
GPU-less CI machines; `--export-debug`/`--export-pack` imply
`--import`, **`--export-release` does not**; preset name must match
`export_presets.cfg` exactly; output directory must pre-exist;
unknown arguments have no effect whatsoever. Export templates must
match the exact engine version. Android signing: debug keystore
(auto-generated since Godot 4.3 once JDK path known) for device
testing; non-debug keystore + AAB (Gradle build) for Play; keystore
path/user/password overridable via `GODOT_ANDROID_KEYSTORE_*`
environment variables, which override preset values at export time.
Blazium specifics `[Local]` (tools/blazium.md): Autowork flags
`--aw-dir/--aw-file/--aw-test/--aw-select/--aw-json/--aw-junit`
verified in pinned `--help`; `--aw-e2e*` opens a local server and is
**off** (same class as MCP/remote-control, `[Canon]` security review
+ explicit go). Android launch-crash trap in 0.9.83–0.9.142, fixed in
0.9.149 — editor **and** templates must be the matched pinned set.

Take: the whole command surface in §5. Adapt: wrap every invocation
in `timeout`, `< /dev/null`, log capture, artefact assertion — raw
engine commands are not a pipeline. Reject: `--export-release` in
automation, one-click deploy as a "stage" (GUI, unscriptable,
unreportable), `--aw-e2e*`, any MCP/network editor service.

### 4.2 GUT / GdUnit4 headless practice — ADAPT (lessons), REJECT (frameworks)

`[Sourced]` Independently tested on Godot 4.7.2 (GUT 9.7.1,
GdUnit4 6.2.3): both runners exit non-zero on test failure, and
**both can exit 0 when no test ran at all** — wrong directory, missing
import/class-cache, unwritable JUnit path. GdUnit4 refuses headless
without `--ignoreHeadlessMode` (exit 103) because input events are not
transported headless; simulated Control clicks fail headless and pass
under Xvfb. GdUnit4 exit 101 = warnings/orphans even when tests pass.
Import must precede the first test run or class_names are missing.

Adapt: (a) zero-test guard + count floors for Autowork (§8) — assume
Autowork has the same trap until a deliberate zero-test run proves
otherwise `[Verify]`; (b) input-simulation tests belong in the Xvfb
visual stage or on device, never asserted headless; (c) orphan/leak
warnings are FAIL, not noise (tools/blazium.md §6.6). Reject: adding
GUT or GdUnit4 as a second framework — 40's verdict stands (Autowork
native, zero deps, already proven on this project; a second runner
doubles the zero-test surface). Revisit only if Autowork (API marked
Experimental, 40) breaks on a pinned upgrade with no fix path.

### 4.3 Hosted CI (GitHub Actions + Godot setup actions / fastlane) — REJECT as routine, ADAPT as milestone mirror

`[Sourced]` The standard Godot CI shape: pin engine version, cache
templates/imports, `--headless --import`, run tests with
`timeout-minutes` backstop, export with keystore secrets injected via
environment. Fastlane-plugin-godot shows the mature form: debug APK
for sideload vs release AAB via Gradle + upload keystore, secrets in
gitignored env files.

Reject as the routine gate: `[Canon]` local-first, milestone mirror
only, explicit approval per push — a pipeline that needs a push to
run cannot gate tickets, and putting a release keystore in hosted
secrets contradicts the debug-only automation rule. Adapt: the
*shape* — pinned versions, explicit timeouts, env-injected paths,
artefact assertions — implemented locally in `game/tools/proof_ladder.sh`/`game/tools/run_blazium.sh`. If Neonyne
ever approves a milestone push with Actions enabled, the workflow
file is ≤20 lines calling `game/tools/proof_ladder.sh` and uploading
its report; any logic that lives only in YAML is a defect (40 §6.2).

### 4.4 Staged-file hooks — pre-commit INSTALLED; lefthook NOT INSTALLED

`[Sourced]` Lefthook (historical proposal only): single binary, declarative YAML jobs,
`{staged_files}` filtering by glob, `parallel: true`, `stage_fixed`
re-staging. **Lefthook is NOT INSTALLED locally — do not run `lefthook install`
or any lefthook command.** The installed hook route is **pre-commit**
(`~/workspace/tools/bin/pre-commit`, in `~/workspace/tools/bin/` with
gdlint/gdformat/shellcheck/gitleaks); adopting lefthook would need an
install ticket + re-verification first.

Take: pre-commit = staged-only, parallel, check-only (no
`stage_fixed` auto-rewrites in P0 — agents must see diffs, §7).
Reject: pre-push running the full suite (push is rare/gated here;
a slow hook trains `--no-verify`), hooks as evidence in reports
(a hook that ran is not a gate that passed — report `game/tools/proof_ladder.sh`
output only).

### 4.5 Failure case — the green run that proved nothing

Composite of §4.2's tested traps + this project's own traps
(tools/blazium.md §8): an agent renames a test directory, runs
Autowork with a typo'd `--aw-dir` (silently ignored → game boots
headless, exits 0), reports "tests PASS". Same week, a debug APK
exports cleanly from mismatched templates and closes instantly on the
phone (the 0.9.83–0.9.142 trap class). Both artefacts "succeeded";
neither proved anything. **Pipeline consequence:** every stage
asserts a positive, fresh artefact with counts/identity (JUnit test
count ≥ floor; APK package = `com.eclipsia.game`, arm64-v8a,
sha256 + size recorded, template version = pin) — §5/§6. A stage
that cannot produce its artefact is FAIL, never PASS-by-exit-0.


---

## 5. Pipeline stages (real scripts §2; extensions `[Proposal]`)

Entry point: `game/tools/proof_ladder.sh` (verify.sh proposal does not exist). Bash,
`set -uo pipefail` (**not** `-e` globally: the script must collect
stage verdicts and always print the report; `-e` inside stage
functions only). Resolves tool paths absolutely (`BLAZIUM` =
`~/workspace/tools/blazium/blazium`, `~/workspace/tools/bin/` — installed:
gdlint/gdformat/shellcheck/gitleaks/pre-commit; lefthook NOT INSTALLED), records
every tool version in the report header, stdin `< /dev/null`
everywhere, `timeout` on every external command.

### 5.1 Stages

Order is dependency order: cheap/static first, import before anything
that loads resources, export last. Stage IDs are stable — reports,
tickets and triage refer to them.

| # | Stage | Command shape | Positive artefact asserted | Timeout / budget `[Proposal]` |
|---|---|---|---|---|
| 0 | `env` | blazium `--version`; template `version.txt`; gdtoolkit/shellcheck/gitleaks versions from `~/workspace/tools/bin/` (**ruff/SVGO/glTF-Validator NOT INSTALLED** — never invoke them; BOUNDARIES Tool Status); renderer + preset audit (package, arch, gradle off, version code); repo-root + dirty-tree report | version string = `0.9.149.release …60a2daaec`; template = `0.9.149.release`; package `com.eclipsia.game` | 30 s |
| 1 | `static` | `~/workspace/tools/bin/gdlint` + `gdformat --check` (check-first, §7); `shellcheck game/tools/*.sh`; Python syntax via system `python3 -m py_compile` (**ruff NOT INSTALLED, SVGO NOT INSTALLED** — no ruff/SVGO commands anywhere in the pipeline); banned-pattern greps + reference audit (40 §6.2 list) | linters exit 0 **and** file counts > 0 reported | 120 s; target < 30 s warm |
| 2 | `secrets` | `gitleaks` on working tree / staged diff (38 owns policy; full-history scan is milestone-only, §9) | exit 0, findings = 0 | 120 s |
| 3 | `import` | `blazium --headless --path . --import` + log grep | exit 0 **and** no unexpected `ERROR:`/`Failed loading resource`; imported-file count reported | 600 s cold / 180 s warm |
| 4 | `parse` | `--check-only --script` for **every** `.gd` in `scripts/`+`tests/` (40: import sees only loaded scripts; check-only sees named files — neither substitutes) | files checked = files found (> 0); no `Parse Error`/`SCRIPT ERROR:` | 300 s |
| 5 | `assets` | 41's validators as called: `~/workspace/tools/bin/gltf-transform validate` on new/changed GLBs (**Khronos glTF-Validator is NOT INSTALLED** — never invoke it; glTF-Transform validate is the installed route), `~/workspace/tools/bin/gltfpack -noq -kn -km` dry-check only (never rewrites in verify), `asset_validator.py` (§3), manifest/budget audit (D27: no hard RAM cap — ~512 MiB sprite / ~1.5–2 GB game are guides, BOUNDARIES pointer; residency-audit FAIL/G6 NOT PASS is reported as-is, never waived or rounded up; identity validators pin D24–D26/PB-D2 — idle 0 crystals, Dual daggers combat-only, Sword/Scythe paused — a 12-shard-count validator is a stale-oracle defect) | assets checked ≥ manifest floor; GLB validate errors = 0; guide breaches reported as WARN/FAIL per BOUNDARIES, not a hard cap | 300 s |
| 6 | `unit` | Autowork headless `--aw-dir=res://tests/gdscript --aw-include-subdirs --aw-json=… --aw-junit=…` | JUnit+JSON exist, fresh (mtime ≥ stage start), tests ≥ floor, asserts ≥ floor, failures = 0, orphans = 0 | 600 s |
| 7 | `playthrough` | `run_blazium.sh playthrough` route | checks ≥ floor (52-check heritage, re-floored after reuse audit), exit 0, no `SCRIPT ERROR:` | 600 s |
| 8 | `smoke` | main scene `--headless --quit-after 300`; then `--export-pack "Android"` + `--main-pack … --quit-after 300` (catches preset-excluded files, illegal `res://` writes — 40 §6.1) | both exit 0, logs clean vs allowlist, `.pck` exists + size recorded | 300 s |
| 9 | `visual` | Xvfb real-renderer capture suite (§5.3) — **milestone/visual mode only** | capture PNGs exist, non-blank (file size + pixel-variance floor), diff vs goldens within tolerance or explicitly reported | 600 s |
| 10 | `apk` | `--export-debug "Android" build/…apk` — **milestone mode only** (§5.4) | APK exists/fresh, `aapt2 dump badging` package+version match preset, arm64-v8a only, size + sha256 recorded, debug-signed | 900 s |
| 11 | `device` | adb install + launch smoke — **gated, never default** (§11) | §11 interface | 600 s + human gate |

Notes that are rules, not commentary:

- **Log discipline (all engine stages):** tee to
  `build/verify/<run-id>/<stage>.log`; grep
  `SCRIPT ERROR:|Parse Error|ERROR:|WARNING:` minus a reviewed
  allowlist file (`tools/verify_log_allowlist.txt` [Proposal — does not exist yet], one pattern +
  justification + ticket per line). Unexpected line = stage FAIL
  even on exit 0. Allowlist growth without review note = FAIL
  (mirrors 40's `@warning_ignore` rule).
- **Freshness:** artefacts are written to a per-run directory
  (`build/verify/<UTC-timestamp>-<short-hash>/`); a stage reading a
  previous run's JUnit/APK is the §4.5 failure. `latest` symlink for
  humans, never read by the script.
- **Determinism inputs recorded:** engine version, renderer, preset
  hash, test floors, git state (checkout root, §3),
  stage durations. Same inputs → same verdict, or it is a flake (§8).
- **No stage mutates source.** `gdformat` runs `--check` only;
  gltfpack never rewrites in verify (ruff/SVGO not installed, never run); goldens
  never auto-update (§8). Fixing is a separate, visible agent action.
  The one sanctioned mutation: `.godot/` import cache and `build/`.

### 5.2 Modes and cadence — when each stage runs

| Mode | Stages | When | Budget `[Proposal]` |
|---|---|---|---|
| `--fast` | 0, 1 (touched files), 4 (touched), 6 filtered (`--aw-select`/`--aw-file`) | maker inner loop, per ticket, repeatedly | ≤ 3 min |
| default | 0–8 | **per ticket before "done" claim; per integration** (lead merges specialist scopes); independent QC re-runs default, never trusts maker's log | ≤ 15 min warm |
| `--visual` | default + 9 | any visual ticket (scene/material/UI/lighting); internal inspection mandatory, Neonyne only on ask `[Canon]` | ≤ 20 min |
| `--milestone` | default + 9 + 10 + clean-room (§6) + full-history gitleaks | milestone/chapter gate, before any Neonyne approval ask (push/APK/release); weekly clean-room even without milestone (40) | ≤ 45 min |
| `--device` | 10 + 11 | only with Neonyne go for that run (§11) | gated |
| `--update-goldens` | 9 (and golden diffs in 6/7) in write mode | explicit ticket only, prints every diff (§8) | — |

Per-ticket discipline: a ticket whose scope is docs-only still runs
`--fast` stage 0–1 equivalents for touched files or states NOT RUN
with reason — silence is not a verdict. Integration runs are the
lead's, on the merged tree, not the sum of maker claims. Milestone
mode is the only mode whose report may be attached to a Neonyne
approval ask, and it still shows device = NOT RUN unless §11 ran.

### 5.3 Screenshot capture regression interface (stage 9)

Owned here as *interface*; what looks right is 24/30/52 + independent
QC. Contract:

- Capture rigs are named, versioned scenes/scripts (extend
  `tools/capture_ui.gd` pattern): fixed camera, fixed seed, fixed
  resolution, `--fixed-fps 30`, `--write-movie` frame sequence or
  single-frame grab under `xvfb-run -a` (tools/blazium.md §6.5).
  Headless capture attempts must error explicitly, never blank-PASS
  (40).
- Each rig declares: scene, camera transform, warmup frames, capture
  frame, golden PNG path (`tests/goldens/visual/<rig>.png`), diff
  tolerance (per-pixel delta + % pixels allowed, `[Proposal]` start
  strict, loosen only with recorded reason — software rendering
  varies; tolerance is for renderer noise, not for hiding change).
- Diff output: side-by-side + diff-highlight PNGs in the run dir;
  verdict PASS (within tolerance) / FAIL (beyond) / NOT RUN (rig
  missing). FAIL is a *review trigger*, not auto-reject: intentional
  visual change → `--update-goldens` ticket with before/after
  inspected by independent QC.
- Captures prove layout/occlusion/material/animation state under
  software GL. They do **not** prove mobile GPU behaviour or POCO
  colour; the renderer is locked `gl_compatibility` (PB-D6, in
  `game/project.godot`), so no Vulkan/Mobile-renderer output is
  claimed. Report line says so verbatim (§6.2).

### 5.4 Android debug APK stage (stage 10)

- `--export-debug "Android"` only. The script contains no
  `--export-release` string outside a comment explaining the gate;
  a grep for it is part of pipeline QC (§14). Debug keystore only
  (§10). Gradle build stays off; AAB is 35's gated route.
- Preconditions asserted in stage 0/10: templates = pin, JDK 17 +
  SDK paths resolvable, output dir exists (engine requires it
  `[Sourced]`), preset audit clean (package/arch/permissions vs
  allowlist — permission additions are a review flag, 38).
- Postconditions: APK fresh, size within `[Proposal]` ±20% of last
  milestone size or delta explained in report, sha256 recorded,
  `aapt2 dump badging` package/version/arch verified, signing cert
  is the debug cert (`apksigner verify --print-certs` `[Verify]`
  tooling path on this VM).
- Building ≠ distributing `[Canon]`: APK stays in `build/` on the
  VM. Sending/publishing/uploading needs explicit Neonyne approval
  every time; the report states "APK local only, not sent".

## 6. Budgets, timeouts, caching, clean-room

- **Stage budgets are defects when breached, not trivia.** If
  default mode exceeds 15 min warm twice in a row, that is a P1
  pipeline ticket (profile stage durations from report JSON; usual
  suspects: import cache churn, parse stage serialising hundreds of
  `--check-only` invocations, asset validation re-scanning unchanged
  GLBs). Agents route around slow gates; a slow gate is a broken
  gate. `[Proposal]` numbers until first timed runs replace them.
- **Timeouts:** every external command wrapped (`timeout <n>`,
  `--kill-after=30s`); timeout = FAIL with last 50 log lines in
  report. No stage may prompt (stdin closed; `DEBIAN_FRONTEND`-style
  non-interactive env where relevant).
- **Caching — what may be cached:** `.godot/imported` (engine's own;
  invalidated by source/`.import` change), asset-validation results
  keyed by file sha256 (unchanged GLB → cached verdict, cache file
  in `build/`, never committed), lint results are cheap — no cache.
  **What may never be cached:** test verdicts, smoke, export. A
  cached PASS is a stale PASS.
- **Cache poisoning guard:** milestone mode includes **clean-room**:
  copy/clone tracked files to a temp dir with **no `.godot/`**, run
  stages 0–8 (+10) there. This is the state a fresh checkout (or
  GitHub mirror) would see; warm-cache-only green is how missing
  `.import` sidecars and uncommitted files ship. Clean-room FAIL
  with warm PASS = missing-file defect, triaged to the ticket that
  added the file (§12).
- **Parallelism:** static sub-checks (stage 1) may parallelise;
  engine stages never run concurrently against the same project dir
  (`.godot/` cache + `user://` collisions). Multiple agents verify
  in separate worktrees/copies or serialise — coordinator's call
  (39 owns parallel-agent method).

### 6.1 Exit codes

One exit code for the script, per-stage verdicts in the report.
Agents branch on the code; humans read the report.

| Code | Meaning | Agent action |
|---|---|---|
| 0 | All run stages PASS (NOT RUN stages listed, allowed only where mode permits) | may claim exactly the rungs reached |
| 1 | Stage FAIL (test/lint/import/asset/smoke/visual/apk) | fix or ticket; do not claim done |
| 2 | Usage/env error (bad flag, tool missing, version ≠ pin) | BLOCKED — fix environment, rerun; never report as test FAIL |
| 3 | Timeout in any stage | FAIL-class; report names stage + log tail |
| 4 | Count-floor / zero-test / stale-artefact guard tripped (§4.5) | FAIL-class; treat as pipeline-or-deletion defect, §12 |
| 5 | Gate refusal (release signing attempted, device without go, golden update without flag) | stop; needs Neonyne/coordinator decision |

`[Proposal]` — implement exactly this table; ad-hoc codes from
sub-tools are mapped into it, never leaked raw (except in logs).

### 6.2 Report format — agents and Neonyne read the same truth

Two artefacts per run, same content: `report.json` (machine) and
`report.md` (human, phone-readable, ≤ 60 lines before detail links).
Console prints `report.md`. Shape:

```text
ECLIPSIA VERIFY — mode=default run=2026-12-27T…Z engine=Blazium 0.9.149.release (4.8.dev.blazium).60a2daaec
renderer=gl_compatibility preset=Android package=com.eclipsia.game tree=<clean|dirty:n files|not-a-repo>
stage        verdict  time   evidence
env          PASS     4s     pin+templates match
static       PASS     18s    gdlint 0 issues / 142 files; gdformat --check clean; shellcheck clean
secrets      PASS     6s     gitleaks 0 findings (working tree)
import       PASS     74s    0 unexpected ERROR lines; 1,204 imported
parse        PASS     41s    161/161 .gd checked
assets       PASS     22s    38 GLB gltf-transform validate 0 errors; manifest 38/38
unit         PASS     96s    Autowork 187 tests / 4,102 asserts (floor 180/3,900), 0 fail, 0 orphans
playthrough  PASS     58s    52/52 checks
smoke        PASS     33s    main 300f clean; pack smoke clean; pck 41.2 MB
visual       NOT RUN  —      mode=default (run --visual)
apk          NOT RUN  —      mode=default (run --milestone)
device       NOT RUN  —      POCO install/FPS/touch need Neonyne go
PROOF REACHED: P5-pack (40/27 ladder) · NOT PROVEN: rendering, device, feel
VERDICT: PASS (exit 0) · logs: build/verify/<run-id>/ · APK: none built, nothing sent
```

Rules: NOT RUN lines are never omitted; counts always accompany
PASS; FAIL lines name the first failing item + log path + tail;
the "NOT PROVEN" line is mandatory and literal. Digest to Neonyne
uses the approved update format (Gate/Chapter bars, Done, Proof
PASS/FAIL/NOT RUN, Visual, Review, Blocked, Next) — this report is
the *evidence* under Proof, not a replacement digest.

## 7. Pre-commit hooks — scope discipline (lefthook NOT INSTALLED)

`[Proposal]` Hook config at the **actual repo root** (`[Verify]`
§3 — resolve before installing; a hook in a non-repo directory is
decoration). **pre-commit is INSTALLED** (`~/workspace/tools/bin/pre-commit`);
**lefthook is NOT INSTALLED — the `lefthook.yml` sketch below is a
HISTORICAL / NOT RUNNABLE proposal only** (job paths corrected to the real
installed `~/workspace/tools/bin/` tools; do not run lefthook). Jobs, parallel, staged-files only, check-only:

```yaml
pre-commit:
  parallel: true
  jobs:
    - name: gdlint
      glob: "*.gd"
      run: ~/workspace/tools/bin/gdlint {staged_files}
    - name: gdformat-check
      glob: "*.gd"
      run: ~/workspace/tools/bin/gdformat --check {staged_files}
    # ruff job removed: ruff is NOT INSTALLED locally (no runnable path)
    - name: shellcheck
      glob: "*.sh"
      run: ~/workspace/tools/bin/shellcheck {staged_files}
    - name: gitleaks-staged
      run: ~/workspace/tools/bin/gitleaks git --staged --no-banner
```

Discipline: total hook budget **< 10 s** on a typical commit; no
engine invocation, no tests, no import in hooks (that is `game/tools/proof_ladder.sh`
— hooks that take minutes get bypassed, then protect nothing). No
`stage_fixed` auto-rewrite in P0: gdformat fixes are applied by
the agent as a visible diff, because a hook silently rewriting files
mid-commit destroys the maker's mental diff and QC's. Check-first
adoption (task lock): first `gdlintrc` + gdformat adoption is its own
ticket with a whole-tree format commit separated from logic changes
(40 §2), or every future diff is format noise. `--no-verify` use
must be declared in the ticket report with reason; undeclared bypass
found in QC = process FAIL. Hooks never appear as PASS evidence.


## 8. Flaky tests, count floors, golden files

**Count floors** `[Proposal]`: `tools/verify_floors.json` — Autowork
tests/asserts, playthrough checks, assets checked, parse files.
Floors set from first green 3D run after the reuse audit; move **up
only**, in the same change that adds tests/assets; lowering a floor
requires a ticket naming what was deleted and why (reuse-audit
delete decisions are legitimate — silent shrinkage is not). Below
floor = exit 4 even if everything present passes (§4.5).

**Flaky policy** — a test that passes and fails on identical inputs
is a defect in the test or the code, never "rerun until green":

1. First flake: rerun that single test/file once, record both logs.
   Pass-on-rerun still files a flake ticket with both artefacts.
2. Quarantine: flaky test is marked, excluded from the gate **only**
   via `tools/verify_quarantine.json` [Proposal — does not exist yet] entry {test, ticket, date,
   owner, expiry ≤ 14 days}; report prints `quarantined: n` every
   run. Expired quarantine = stage FAIL until fixed or re-approved
   by lead. Floor counts exclude quarantined tests explicitly —
   quarantine must not silently lower the floor.
3. Root-cause classes to check first (40 craft): wall-clock sleeps
   instead of frame stepping, unseeded RNG, test-order dependence,
   shared `user://` state, physics-frame assumptions, async without
   bounded await. Headless input-simulation tests are misplaced by
   construction (§4.2) — move to visual/device, don't quarantine.
4. No retry loops in `game/tools/proof_ladder.sh`/`game/tools/run_blazium.sh`. Ever. A retry in the gate converts
   signal into noise at exactly the moment it matters.

**Golden files** (visual PNGs §5.3; save/dialogue/quest data goldens
per 40): committed, reviewed, never auto-updated. Default/milestone
verify only diffs. `--update-goldens` prints every changed file with
diff summary and requires the ticket to state why each changed;
independent QC inspects before/after (visual) or diff (data).
Golden update in the same change as the feature it goldens is
allowed only with QC inspecting both — maker updating own goldens
unreviewed is self-QC `[Canon]`. Binary goldens stay small and few
(rigs, not every scene); if golden count/size balloons, that is a
design smell to ticket, not a storage problem to absorb (§9).

## 9. Artifacts, retention, cleanup

| Artifact | Location | Retention `[Proposal]` |
|---|---|---|
| Run reports + logs + JUnit/JSON + diffs | `game/build/verify/<run-id>/` | last 20 runs or 14 days, whichever larger; milestone runs kept until next milestone |
| Debug APKs | `build/verify/<run-id>/eclipsia-debug.apk` (+ sha256 file) | last 3 milestone APKs; ticket APKs deleted with run dir |
| Visual captures (non-golden) | run dir `visual/` | with run dir; goldens live in `tests/goldens/`, committed |
| `.godot/` import cache | project | engine-managed; clean-room copies deleted after run; never committed as truth (tools/blazium.md) |
| Temp files | run dir only — **never bare `/tmp`** for evidence (proof_ladder's `/tmp/eclipsia-ladder-*.log` is the anti-pattern being retired: unfindable, unretained, collision-prone across agents) | — |

Cleanup is a stage-0 housekeeping step in milestone mode (prune per
table, print what was deleted — deletion reported, per master
directive; hash/reference-verify before deleting anything outside
`build/`). `build/` is gitignored `[Verify]` at repo root; nothing
in `build/` is ever committed, sent, or treated as source. Disk
guard: if `build/` exceeds `[Proposal]` 5 GB, milestone run FAILs
stage 0 with a cleanup ticket — silent disk exhaustion mid-export
presents as engine flakiness.

## 10. Secrets and keystore handling

38 owns policy; pipeline mechanics:

- **Debug only.** Automation uses the debug keystore (editor-settings
  default, auto-generated class `[Sourced]`). pipeline scripts must not
  read `GODOT_ANDROID_KEYSTORE_RELEASE_*`, must not accept a release
  flag, and stage 10 asserts the signing cert is debug (§5.4).
  Release keystore creation/use = Neonyne-gated ticket under 35/38,
  never a pipeline mode. Note `[Sourced]`: env vars override preset
  keystore values at export — so stage 0 **scrubs/prints presence**
  (never values) of `GODOT_ANDROID_KEYSTORE_*` and
  `GODOT_SCRIPT_ENCRYPTION_KEY` in its environment; unexpected
  presence = exit 5 gate refusal. This closes the "someone exported
  a var in the shell" accident path.
- Keystore files live outside the repo (`~/workspace/tools/blazium/
  keystores/` (machine-local) per tools/blazium.md), never committed, never copied
  into `build/`, passwords never printed/logged/echoed — log
  redaction grep for `keystore.*pass|password` in stage logs as
  belt-and-braces, FAIL if matched with a value.
- gitleaks: working-tree/staged in default (stage 2), full-history
  at milestone and before any approved push (37/38). A finding is
  FAIL + stop: rotate first, history-scrub decision is coordinator/
  Neonyne, never an agent force-push `[Canon]`.
- Reports/logs/APKs contain no secrets by construction; before any
  report leaves the VM (Neonyne ask, milestone mirror), stage 2's
  scan covers the report dir too.

## 11. Device stage interface (gated)

Interface only — 08 owns performance proof, Neonyne owns the verdict.

```text
game/tools/proof_ladder.sh --with-apk <out.apk>  # BUILT rung; DEVICE always NOT RUN, needs explicit user go
  0  adb devices            → exactly one authorised device, serial recorded
  1  adb install -r <apk>   → success; package/version read back via dumpsys
  2  adb shell am start -n com.eclipsia.game/<activity>  [Verify activity name]
  3  wait N s; adb shell pidof → process alive; logcat snapshot grepped
     for FATAL EXCEPTION / SCRIPT ERROR (allowlist rules apply)
  4  optional: `adb exec-out screencap` for internal inspection (**scrcpy NOT INSTALLED** — never invoke it; adb is installed)
  5  report: install/launch PASS|FAIL; FPS/thermal/touch/feel = NOT RUN
     unless an 08-owned profiling ticket ran them
```

Rules: device proof targets the 12 GB RAM class first with headroom
left (D27, no hard RAM cap — BOUNDARIES pointer); a lower-tier run
is breadth evidence, never a hard-cap gate. Device stage never runs
in default/milestone mode; the go is
per-run (standing permission does not exist `[Canon]`); uninstall/
data-clear (`adb uninstall`, `pm clear`) only if ticket states it —
save-data destruction on Neonyne's phone is not a default. Launch
smoke PASS proves install+launch only; the report's NOT PROVEN line
still lists FPS/touch/feel until 08 proof exists. Emulator results,
if ever used, are labelled emulator and never substituted for POCO
proof.

## 12. Failure triage ownership

First red stage owns the ticket; downstream NOT RUNs are not
separate failures. Maker fixes own-scope failures; independent QC
verifies the fix by re-running, never by reading the maker's log.

| Red stage | Likely owner | First move |
|---|---|---|
| 0 env | pipeline/integrator | version/template/tool path; BLOCKED not FAIL; fix environment, rerun |
| 1 static | maker of touched files | fix lint/format; config disputes → 40 owner ticket, not local suppression |
| 2 secrets | coordinator + 38 | stop, rotate, Neonyne informed; no push until cleared |
| 3 import | asset maker (41) or scene maker | log line names resource; check `.import` sidecar, wrapper scene, stale cache (clean re-import once, then defect) |
| 4 parse | script maker | named file/line; check-only is ground truth |
| 5 assets | asset maker / 41 | validator output per asset; budget disputes → 41 table, never local waiver |
| 6 unit | system maker + test author (reviewer checks test quality, 40 anti-gaming) | reproduce single file `--aw-file`; flake → §8 |
| 7 playthrough | integration lead | route step named in log; bisect by ticket since last green integration |
| 8 smoke/pack | integrator | preset filters, `res://` writes, autoload order |
| 9 visual | visual maker + independent QC | inspect diff PNGs; intentional → golden ticket (§8) |
| 10 apk | integrator/release (35 boundary) | template match, preset audit, SDK/JDK paths — before debugging gameplay (§4.5 trap) |
| 11 device | 08 + Neonyne gate | logcat first; template-trap check before code changes |
| exit 4 floors | whoever deleted/renamed | restore or floor-change ticket (§8) |
| clean-room only | file-adding ticket | missing/uncommitted file; warm PASS was cache luck |

Escalation: same stage red across 3 integration runs = lead stops
new tickets into that system until green (broken-window rule);
pipeline itself red (stage 0/2/4-exit) = P0, studio does not claim
any done-ness on a broken gate.

## 13. Implementation ticket order — studio P0 / P1 `[Proposal]`

P0 = gate exists and is trustworthy; P1 = gate is fast/complete.
Each ticket: maker ≠ QC, QC re-runs the relevant mode.

**P0**
1. Repo root resolved (§3); verify `.gitignore` (`build/`, `.godot/`) at checkout root; record in 37.
2. Reuse audit of test sets + `asset_validator.py` (keep/adapt/delete;
   fix 2D-era import rules to 41's 3D contract or retire it).
   Output: surviving test list, first floors draft.
3. `game/tools/proof_ladder.sh` (exists) stage/report completion: stages 0,3,4,6,8 + report (§6.1/6.2),
   extending the existing `game/tools/proof_ladder.sh`/`game/tools/run_blazium.sh` in place (no root `tools/` copies exist; one gate, no second wrapper).
4. Zero-test/floor guard proof: deliberate wrong `--aw-dir` and
   empty-suite runs must exit 4 `[Verify Autowork trap §4.2]`.
5. `gdlintrc` + gdformat check-first adoption ticket (whole-tree
   format commit separate from logic) → stage 1 live.
6. Stage 2 secrets + stage 5 assets wiring (41 validators).
7. pre-commit config + install proof (installed: `~/workspace/tools/bin/pre-commit`; lefthook NOT INSTALLED — staged commit actually triggers;
   < 10 s measured).

**P1**
8. Stage 7 playthrough floor + stage 9 visual rigs (Briarford plaza,
   combat, HUD minimum) + goldens.
9. `--milestone` mode: stage 10 APK audit + clean-room + full-history
   gitleaks + retention prune (§9).
10. `--device` interface (§11) — code only; first run still needs
    Neonyne go.
11. Timing pass: replace `[Proposal]` budgets with measured medians;
    parallelise stage 1 / shard parse stage if budgets breach.
12. Renderer-lock audit: pipeline asserts `gl_compatibility` in every
    report (PB-D6; no flip ticket exists). A renderer change would need
    a new user lock, then re-baseline goldens + floors in that ticket.

Explicitly **not** tickets: GitHub Actions workflow (only at approved
milestone push, §4.3), GUT/GdUnit4 adoption (§4.2), release/AAB
automation (35, gated), MCP/editor-service integration `[Canon]`.

## 14. QC gates for the pipeline itself
**Gates (2026-12-28): NOT RUN;** owner = 57 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

The gate is code; it gets QC like code (maker ≠ QC):

- [ ] Sabotage suite passes: deliberately break one thing per stage
      (lint error, parse error, failing assert, deleted test,
      missing `.import`, bad GLB, wrong preset package, planted fake
      secret in a temp file) → each stage FAILs with correct exit
      code; restore → green. A stage never seen red is assumed broken.
- [ ] Zero-test run exits 4; typo'd flag run exits non-zero (§4.5).
- [ ] `grep -n export-release game/tools/proof_ladder.sh game/tools/run_blazium.sh` → comment only;
      release env vars scrubbed/checked (§10).
- [ ] Report from a FAIL run and a PASS run both inspected by QC;
      NOT RUN + NOT PROVEN lines present; counts present.
- [ ] Clean-room run green from tracked files only.
- [ ] Hook timing measured < 10 s; `--no-verify` declaration rule in
      ticket template.
- [ ] Floors file reviewed: floors = first-green counts, quarantine
      empty or ticketed with expiry.
- [ ] ShellCheck clean on `game/tools/proof_ladder.sh`/`game/tools/run_blazium.sh`; script has no
      `/tmp` evidence paths, no PATH assumptions, no prompts.

## 15. Checklists

**Maker, per ticket:** `--fast` during work → default (or `--visual`
if visual) before done-claim → paste report summary + run-id in
ticket → declare any `--no-verify`, quarantine, golden change,
floor change. Claim only rungs reached.

**Independent QC:** re-run same mode on same tree → compare verdicts
+ counts → inspect FAIL/diff artefacts personally → confirm NOT RUN
list is honest (visual/device not silently skipped) → PASS/FAIL the
ticket, never the maker's log.

**Integration lead:** default mode on merged tree → red stage triaged
per §12 before new tickets merge → floors/quarantine reviewed →
digest carries proof line with counts.

**Milestone:** `--milestone` green incl. clean-room → report attached
to Neonyne approval ask → device NOT RUN stated unless §11 ran with
go → nothing pushed/sent before approval `[Canon]`.

## 16. Anti-patterns (instant review flags)

- "Tests pass" with no counts, no engine version, no run-id.
- Exit 0 quoted as proof; artefact not asserted (§4.5).
- Rerun-until-green; retry loops; quarantine without ticket/expiry.
- Goldens/floors updated in the same unreviewed change that broke them.
- Hook PASS cited as gate PASS; undeclared `--no-verify`.
- Warm-cache green claimed as clean-room; `.godot/` committed.
- Headless green described as rendering/device/FPS proof.
- `--export-release`, release env vars, or AAB anywhere in automation.
- Evidence in `/tmp`; APK sent/published without per-time approval.
- Second test framework, second verify script, YAML-only CI logic.
- Slow gate tolerated: budgets breached twice with no P1 ticket.
- `asset_validator.py` 2D rules gating 3D assets unchanged (§3).

## 17. Open decisions

1. ~~Actual git repo root~~ RESOLVED 2026-12-28 (§3): checkout root is the repo root, `git -C game status` works. Hook wiring (pre-commit installed; lefthook NOT INSTALLED) proceeds at checkout root. Owner: integrator + 37.
2. `[Verify]` Autowork zero-test exit behaviour + exact JUnit/JSON
   schema on 0.9.149 (floors parse it). P0.4 sabotage run decides.
3. `[Proposal]` Floors initial values — set at first green 3D run
   post reuse-audit; 215/6110/52 are heritage, not floors (§3).
4. `[Proposal]` Visual diff tolerance defaults — set from first rig
   captures under Xvfb; too loose hides change, too strict flakes.
5. `[Verify]` `apksigner`/`aapt2` paths + debug-cert assertion
   (§5.4); Android activity name for §11 launch.
6. `[Proposal]` Whether stage 5 runs full asset validation per
   ticket or changed-assets-only (sha256 cache §6) — decide from
   measured stage-5 duration at P1.11.
7. `[Canon-gated]` Any future hosted CI / Actions at milestone —
   Neonyne decision at that milestone, not pre-built (§4.3).
8. `[Proposal]` Report retention numbers (§9) vs VM disk — confirm
   after first milestone run sizes are known.

## 18. Sources (verbatim URLs)

Primary / official:

- Godot command line tutorial (headless, export flags, unknown args
  ignored, templates must match) —
  https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html
- Blazium command line tutorial —
  https://docs.blazium.app/tutorials/editor/command_line_tutorial.html
- Blazium exporting for Android —
  https://docs.blazium.app/tutorials/export/exporting_for_android.html
- Autowork class docs — https://docs.blazium.app/classes/class_autowork.html
- Autowork announcement — https://blazium.app/news/autowork-testing-framework
- Android Developers: export Godot projects to Android (APK vs AAB,
  keystore fields) —
  https://developer.android.com/games/engines/godot/godot-export
- Godot Android export source doc (keystore env vars
  `GODOT_ANDROID_KEYSTORE_*`, debug vs release) —
  https://github.com/vnen/godot-docs/blob/HEAD/tutorials/export/exporting_for_android.rst

Tested comparisons (secondary, methods + versions stated in §4.2):

- GUT/GdUnit4 headless CLI, exit codes, zero-test traps —
  https://www.openredsoftware.com/blog/run-godot-unit-tests-command-line/
- Automated playtesting / input headless vs Xvfb —
  https://ziva.sh/blogs/godot-automated-playtesting
- Fastlane Godot Android shape (debug APK vs release AAB, env secrets) —
  https://github.com/mad-science-software/fastlane-plugin-godot/blob/HEAD/examples/android-play/README.md

Local (read-only, 2026-12-27): `game/tools/proof_ladder.sh`,
`run_blazium.sh`, `asset_validator.py`, `.autoworkconfig.json`,
`export_presets.cfg`, `project.godot`; `workflows/BOUNDARIES.md`,
`40-…md` §5–§6, `27-qa-playtest.md`, `41-…md` §8,
`workflows/tools/blazium.md`; repo-root `tools/APPS.md` (tool versions/paths — **not** `workflows/tools/APPS.md`, which does not exist).

**NOT RUN:** §5–§11 items beyond real scripts (§2) — verify.sh does not exist;
hook config (pre-commit installed, lefthook NOT INSTALLED), floors, visual rigs, milestone/device modes do not
exist yet; no stage was executed for this playbook, no APK built, no
device touched, nothing pushed. Budgets/timeouts/tolerances are
`[Proposal]` until P0/P1 tickets measure them.
