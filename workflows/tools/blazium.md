# Tool Playbook — Blazium Engine 0.9.149 (tool-operation reference)

> **Installed locally (2026-12-28), machine-local** (outside this repo; paths below are this machine's, not repo paths). Direction: HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, mobile-only Android, Blazium 0.9.149.

> **Scope:** how agents *operate* Blazium headlessly on this VM — import,
> run, test (Autowork), capture, export Android, and avoid its traps.
> **Not** game/engine design: that lives in
> [`../01-godot-3d-isometric.md`](../01-godot-3d-isometric.md) (iso camera,
> scale/grid, asset pipeline) and
> [`../28-engine-blazium-godot-deep.md`](../28-engine-blazium-godot-deep.md)
> (renderer choice, streaming, physics, performance budgets). Read those
> for *what to build*; read this for *which exact command, in which order,
> and how to prove it worked*. Canon / master directive win on conflict.
>
> **Project lock (2026-12-27):** Eclipsia = 3D isometric, pixel-style
> textures on 3D meshes, **mobile-only Android** target, Blazium/GDScript,
> agents headless on a no-GPU VM, POCO X6 Pro = current test device.
> Older playbooks saying desktop are superseded on target:
> desktop runs here are a *test harness only*, never a shipping target,
> and never device proof.
>
> **Labels:** `[local]` = verified on this VM (command run / file read,
> 2026-12-27). `[docs]` = official Blazium/Godot-line documentation.
> `[verify]` = must smoke-test in the pinned binary before relying on it.
> Never quote a `[verify]` or budget number to Neonyne as proven.

## 1. Version / path / licence

| Item | Value |
|---|---|
| Engine | Blazium **0.9.149** (Godot 4.8 line) — pinned, do not float |
| Version string `[local]` | `0.9.149.release (4.8.dev.blazium).60a2daaec` |
| Binary `[local]` | `~/workspace/tools/blazium/blazium` → `BlaziumEditor_v0.9.149_linux.x86_64` (symlink, same dir) |
| Export templates `[local]` | `~/workspace/tools/blazium/export_templates/0.9.149.release/` (`android_debug.apk`, `android_release.apk`, `version.txt` = `0.9.149.release`) |
| Project `[local]` | `game (historical name Eclipsia-Godot; machine-local, not a current repo path)/` (legacy dir name; contains `project.godot`, `export_presets.cfg`, `scenes/ scripts/ assets/ tests/`) |
| Android preset `[local]` | name `Android`, platform Android, package `com.eclipsia.game`, arm64-v8a only, `gradle_build/use_gradle_build=false`, version code 1 / name `0.1.0` |
| Renderer `[local]` | `gl_compatibility` (desktop + mobile keys in `project.godot`) — changing it is a coordinator decision per playbook 28 §3, not an agent whim |
| JDK / SDK | Temurin JDK **17** at `android-toolchain/jdk/bin/java` (machine-local, wiped/NOT INSTALLED 2026-12-28); SDK likewise not installed — Android export needs an approved toolchain ticket |
| Licence | MIT (Blazium and Godot upstream). No account, no seat fee, no royalty, no licence gate — that is precisely why headless agent operation is viable |
| Local record | `tools/APPS.md` (machine-local record, wiped/not in repo) § "Engine: Blazium 0.9.149" + § "Blazium pipeline 2026-12-27" |

Pinning rule: editor, export templates and (if ever used) the in-project
Android build template are **one matched set**. Upgrading any one without
the others is how silent breakage happens (see §8, trap 1). An upgrade is
a ticket with re-earned import/test/export/device proof, never a drive-by.

## 2. What it's for in Eclipsia

- The game runtime and editor: scenes, GDScript gameplay, iso camera rig,
  combat, UI, audio buses, save/streaming — design in playbooks 01/28.
- The **asset import boundary**: GLB meshes + pixel textures from Blender
  ([`blender.md`](blender.md)) are imported, given materials/collision/
  LOD/visibility ranges, and composed into town/area scenes.
- The **agent proof machine**: headless import, script check, Autowork
  tests, deterministic captures, Android export. If it cannot be proven
  headless or on device, it is not done — internal "looks fine" is not
  evidence (master directive truth ladder).
- Pixel-texture look enforcement at import: nearest filtering, mipmaps
  policy, texture compression choice per asset class (see §6.4).

## 3. When NOT to use it

- **Not a modeller / UV / rig tool.** Meshes are authored in Blender
  ([`blender.md`](blender.md), [`blender-addons.md`](blender-addons.md));
  blockouts may come from Sculta ([`sculta.md`](sculta.md)). Building
  production geometry out of CSG/`ArrayMesh` code in-engine is a smell:
  un-UV-able, un-reviewable, slow to iterate. Exception: genuinely
  procedural geometry (shard forms, VFX meshes) owned by a ticket.
- **Not a texture painter.** Pixel textures are authored/baked outside;
  Material Maker ([`material-maker.md`](material-maker.md)) is a
  candidate source, Blender baking/Krita the others (playbook 04).
- **Not proof of mobile performance.** Headless/desktop FPS, editor
  profiler numbers and VM captures say nothing about POCO thermals,
  touch, or Vulkan/GL driver behaviour. Device verdict = NOT RUN until
  run on device (owner gate for the verdict itself).
- **Not its extra modules by default.** JustAMCP / remote_control / ACP /
  Hub / Blazium Games store / crash analytics / Steam / Discord /
  experimental traits-structs-Luau stay **off** (APPS.md). MCP/network
  editor services need security review + explicit Neonyne go (master
  directive). Autowork is the one adopted extra.
- **Not C#.** GDScript only; C# Android support is experimental upstream
  and adds a .NET toolchain agents do not need (playbook 28).
- **Not stock Godot as a substitute.** Godot editor/templates were
  deleted 2026-12-27; a Godot binary opening this project (or Godot
  templates in a Blazium export) is a defect, not a workaround.

## 4. Mental model agents must hold

1. **Editor binary ≠ export template.** The editor imports, runs, tests
   and *drives* exports; templates are the prebuilt runtime shells the
   exported game is packed into. `--export-release` with a mismatched or
   missing template fails or, worse, ships a broken APK.
2. **Import is a build step with cache.** Source assets (`.glb`, `.png`)
   plus `.import` sidecars compile into `.godot/imported/*.ctex` etc.
   The APK contains the compiled form, not your source PNG — so source
   file size tricks (oxipng/pngquant) do not shrink the game; import
   settings do (APPS.md audit).
3. **`.godot/` is cache, never hand-edited, never committed as truth.**
   Deleting it forces a clean re-import — the standard first move when
   imports look stale. `project.blazium` is preferred by Blazium, it also
   opens `project.godot` (converting renames it, `.bak` kept, after which
   stock Godot cannot find the project). This project currently uses
   `project.godot` `[local]` — do not rename casually; it is a recorded
   decision if changed.
4. **Unknown CLI flags are silently ignored** `[docs]`. A typo'd flag
   does not error; the run "succeeds" doing nothing you asked. Always
   verify the *effect* (file exists, timestamp fresh, exit code, log
   lines), never just exit 0.
5. **Headless = dummy display + dummy audio.** Logic, import, tests and
   export work; anything needing real rendering (screenshots, shader
   compile on GPU, movie writer quality) needs a display driver —
   on this VM that means Xvfb + software GL/Vulkan, with caveats (§6.5).
6. **Godot 4.x knowledge mostly transfers, Blazium docs lag the pin.**
   Tutorials/APIs from the Godot 4.8 line generally apply; Blazium-only
   surface (Autowork flags etc.) is verified against `--help` of the
   pinned binary `[local]`, which outranks any web page.

## 5. Standard agent workflow (one change, end to end)

```text
1. Inspect    git status; read ticket + playbooks 01/28 section; check
              project.godot renderer + export_presets.cfg unchanged
              unless the ticket says so.
2. Import     headless --import after any asset/scene/script addition.
3. Check      --check-only on touched scripts (parse errors are cheap).
4. Test       Autowork suite (or the one test file) headless; read JSON.
5. Run        headless run of the affected scene for N frames, grep log
              for ERROR / WARNING / orphan leaks.
6. Capture    only if visual: real-renderer capture under Xvfb (§6.5),
              inspect it yourself; send to Neonyne only if asked.
7. Export     Android debug APK headless (§6.6) when the ticket needs a
              build; verify APK exists, size sane, package id correct.
8. Device     install/run on POCO only via the approved route; device,
              FPS, touch verdicts stay NOT RUN until actually run.
9. Report     PASS / FAIL / BLOCKED / NOT RUN per gate, with the exact
              commands and where the evidence files are.
```

Never reorder 2→4: tests against un-imported resources fail with
confusing "resource not found" errors that look like code bugs.

## 6. Headless / agent commands (exact)

All commands assume:

```bash
BLAZIUM=~/workspace/tools/blazium/blazium
PROJ=game (historical name Eclipsia-Godot; machine-local, not a current repo path)
```

### 6.1 Version and help (always first on a fresh VM/session)

```bash
$BLAZIUM --version
# expect: 0.9.149.release (4.8.dev.blazium).60a2daaec   [local]
$BLAZIUM --help | grep -E 'aw-|export|import|check-only'
```

If the version string differs from the pin, stop and report — do not
"just use" another build. Templates must read `0.9.149.release` in
`~/workspace/tools/blazium/export_templates/0.9.149.release/version.txt`.

### 6.2 Import (after adding/changing any asset, scene or script)

```bash
timeout 600 $BLAZIUM --headless --path $PROJ --import
echo "exit=$?"
```

- `--import` starts the editor, imports everything pending, quits `[docs]`.
- First import of a large asset set is slow; use a generous timeout and
  do not kill it halfway (half-written `.godot/imported` = stale-cache
  bugs). Re-running is idempotent.
- Clean re-import when imports are suspect:
  `rm -rf $PROJ/.godot/imported` then `--import` again. (Cache only;
  never delete `.import` sidecars — they carry the settings.)
- Check the log for `ERROR: Failed loading resource` / import errors;
  exit 0 with error lines is a FAIL, not a pass.

### 6.3 Script parse check and one-off tool scripts

```bash
# parse-check one script (must inherit SceneTree/MainLoop to *run*;
# --check-only only parses) [docs]
$BLAZIUM --headless --path $PROJ --check-only --script res://scripts/foo.gd

# run a SceneTree tool script (bake, validate, generate), args after --
$BLAZIUM --headless --path $PROJ -s res://tools/bake_ground.gd -- --flag value
```

Tool-script rules: print a machine-readable summary line, `quit(0)` /
`quit(1)` explicitly, never write outside the ticket's scope, and be
idempotent (agents re-run them). A script that hangs headless usually
awaits a frame/physics tick that never comes in the way it expects —
add `--quit-after <frames>` as a belt-and-braces guard in CI-style runs.

### 6.4 Import settings for pixel textures (set once, verify per asset)

Pixel-style textures on 3D meshes live or die at import. Defaults to
enforce in `.import` files (via editor or scripted fix-up, then commit
the `.import`):

- Filter: **nearest** (no linear blur) for albedo pixel textures.
- Mipmaps: **on** for world textures viewed at iso distance/angle
  (shimmering otherwise), generated with alpha-aware settings where
  alpha cutout is used; off only for UI/atlas-exact textures `[verify
  per asset class in playbook 04/24]`.
- Compression: lossless for hero/character textures; VRAM compression
  (ETC2/ASTC on Android) only where a ticket proves no visible damage
  to the pixel look — block compression smears hard pixel edges.
- Normal/ORM/data maps: linear (non-sRGB) import, never nearest-filtered
  into banding without checking; normal maps OpenGL Y+ convention.
- GLB scenes: check imported scale (1 unit = 1 m), node names, material
  overrides kept in a wrapper scene rather than edited inside the
  imported scene (re-import overwrites in-place edits).

### 6.5 Run + capture (real renderer, Xvfb)

Headless cannot produce visual proof. For captures use a virtual display:

```bash
# run main scene 300 frames, log to file
timeout 120 xvfb-run -a $BLAZIUM --path $PROJ --quit-after 300 \
  --resolution 1280x720 --log-file /tmp/eclipsia_run.log
grep -E 'ERROR|WARNING' /tmp/eclipsia_run.log | head -n 50

# deterministic frame sequence (movie writer; fixed-fps forced) [docs]
timeout 300 xvfb-run -a $BLAZIUM --path $PROJ \
  --write-movie /tmp/capture/frame.png --fixed-fps 30 --quit-after 90
```

Rules: captures are for agent inspection/QC; send to Neonyne only when
asked; never substitute mock/PIL/concept images for renderer output
(master directive). Software rendering under Xvfb proves layout,
occlusion, materials and animation state — it does **not** prove mobile
GPU performance, driver-specific shader behaviour, or final colour on
the POCO panel. Label it as such in reports.

### 6.6 Autowork tests

Autowork is Blazium's built-in test framework (tests extend
`AutoworkTest`, GDScript; inspired by GUT, no external addon) `[docs]`.
Flags verified in pinned `--help` `[local]`:

```bash
# whole suite (APPS.md route; results also in user://autowork_results.json)
timeout 600 $BLAZIUM --headless --path $PROJ \
  --aw-dir=res://tests/gdscript --aw-include-subdirs \
  --aw-json=/tmp/autowork_results.json --aw-junit=/tmp/autowork_junit.xml
echo "exit=$?"   # non-zero on failures [docs]

# one file / one test / pattern — fast loop while fixing
$BLAZIUM --headless --path $PROJ --aw-file=res://tests/gdscript/test_combat.gd
$BLAZIUM --headless --path $PROJ --aw-dir=res://tests/gdscript --aw-test=test_dash_cooldown
$BLAZIUM --headless --path $PROJ --aw-dir=res://tests/gdscript --aw-select='*save*'
```

Other pinned flags: `--aw-prefix` (default `test_`), `--aw-suffix`
(default `.gd`), `--aw-inner-class`, `--aw-pre-run` / `--aw-post-run`
scripts, `--aw-hide-orphans`. **Do not use `--aw-e2e*`** (embedded E2E
server) without a ticket + security review — it opens a local server;
same class as MCP/remote-control (off by default).

Test-writing rules for agents:

- One behaviour per test, named `test_<system>_<behaviour>`; arrange/
  act/assert; no dependence on test order, wall-clock sleeps, or the
  editor GUI.
- Scene tests instantiate the real scene, step physics frames
  deterministically, assert state — not screenshots (pixel-diff tests
  are flaky under software rendering; visual QC is capture + human/
  agent inspection, §6.5).
- A test that only passes because resources were not imported is a
  false green: CI order is always import → test (§5).
- Orphan-node warnings are leaks; fix them, don't `--aw-hide-orphans`
  them away except in a recorded, ticketed exception.

### 6.7 Android export (debug APK; release/AAB is owner-gated)

Prereqs: matched templates (§1), JDK 17 + SDK paths set in editor
settings, preset `Android` present `[local]`. Headless export requires
`--headless` on GPU-less machines `[docs]`; preset name must match
`export_presets.cfg` exactly.

```bash
mkdir -p builds  # repo-relative output dir
timeout 900 $BLAZIUM --headless --path $PROJ \
  --export-debug "Android" builds/eclipsia-debug.apk
echo "exit=$?"; ls -lh builds/eclipsia-debug.apk
```

- `--export-release "Android" <path>.apk` for release APK; AAB for Play
  needs the Gradle build route (`--install-android-build-template`
  first, in-project `android/build`, reinstall after any engine change)
  and a non-debug keystore — **publish/signing is an explicit Neonyne
  gate**, never an agent default. Current preset has Gradle build off
  `[local]`: fine for debug APK proof, not a Play route.
- Verify the artefact, not the exit code alone: file exists, size
  changed sanely vs last build, and (when tooling allows) package id
  reads `com.eclipsia.game`, arm64-v8a only.
- Never ship/send an APK without explicit approval (master directive
  ruling 2) — building locally for proof and distributing are different
  acts.
- Keystores live in `~/workspace/tools/blazium/keystores/`; never print,
  commit or copy keystore passwords anywhere. Debug keystore only for
  debug builds.

### 6.8 Useful diagnostics

```bash
$BLAZIUM --headless --path $PROJ --quit-after 60 --verbose \
  --log-file /tmp/eclipsia_verbose.log     # startup/resource tracing
$BLAZIUM --headless --path $PROJ --recovery-mode --quit  # editor crash loop escape
```

`--recovery-mode` disables tool scripts/plugins/GDExtensions — use it to
bisect "editor won't open", then fix the offending addon; do not develop
in recovery mode.

## 7. Step workflow: adding a Blender asset to the game

1. Receive GLB + textures per [`blender.md`](blender.md) QC (scale,
   origin, naming, poly/texture budget from playbook 01/08).
2. Place under `assets/` by area/type; headless `--import` (§6.2).
3. Verify `.import` settings (§6.4); fix and re-import if wrong.
4. Create/extend a wrapper `.tscn`: collision, materials override,
   LOD/visibility range, occlusion behaviour (playbook 43), script hook.
5. Instance into the area scene; run headless N frames; grep log.
6. Capture under Xvfb from gameplay iso angle; inspect silhouette,
   pixel-texture readability, roof/wall occlusion of Elyra.
7. Autowork: add/extend a test if the asset has behaviour (interactable,
   door, destructible); pure decoration needs import+run+capture only.
8. Export debug APK if the ticket's gate requires build proof.
9. Report with PASS/FAIL/NOT RUN per step; device verdict NOT RUN
   unless actually installed and played on the POCO.

## 8. Gotchas / failure modes

1. **Android launch-crash trap (the big one).** Blazium 0.9.83–0.9.142
   Android exports install then close on launch (wrong start class);
   fixed in 0.9.149. Fix requires editor **and** templates updated,
   any in-project `android/build` deleted, then re-export (APPS.md,
   playbook 01). Symptom "APK closes instantly" → check template version
   before debugging gameplay. Never ship an APK from the bad range.
2. **Template/editor mismatch.** Godot or Redot templates do not match a
   Blazium editor. Export errors mentioning template version, or an APK
   that behaves like another engine version, mean the matched set (§1)
   was broken.
3. **Silent flag typos.** Unknown CLI args are ignored `[docs]` — a
   misspelled `--aw-dir` runs the game instead of tests and exits 0.
   Assert on artefacts (JSON results file, APK timestamp), not vibes.
4. **Stale import cache.** Changed texture, old look in game → delete
   `.godot/imported`, re-import. Changed `.import` settings without
   re-import = no effect.
5. **Editing inside imported GLB scenes.** Re-import overwrites it.
   Always wrapper scene + overrides (§6.4).
6. **Headless ≠ rendered.** Shader compile errors, lighting and
   occlusion bugs can pass headless and fail on a real driver. Visual
   tickets need §6.5 capture; mobile-driver tickets need device.
7. **Software-render capture ≠ mobile proof.** Xvfb/llvmpipe frame
   times and colours do not transfer to POCO. Never report FPS from VM.
8. **Renderer switch is not free.** `gl_compatibility` ↔ Mobile
   (Vulkan) changes lighting/VFX behaviour and is a re-light after
   Chapter 1 lock (playbook 28). Ticket + benchmark gate or don't.
9. **`project.godot` ↔ `project.blazium` rename.** Converting renames
   the file (`.bak` kept); stock Godot then can't open the project, and
   scripts/CI referencing the old name break. Recorded decision only.
10. **Gradle/AAB surprise.** Turning on Gradle build creates
    `android/build` in-project; it must be reinstalled after engine
    changes and deleted when escaping trap 1. Don't enable it casually.
11. **Orphan/leak noise in tests.** Autowork reports orphaned nodes;
    hiding them (`--aw-hide-orphans`) without fixing leaks memory on a
    phone over a long session.
12. **Physics tick vs frame rate.** 120 FPS display mode must not change
    gameplay speed: physics ticks fixed, interpolation on (playbook 28
    §10–11). Agents "fixing" feel by changing tick rate break saves/
    replays/tests together.
13. **Save/user data paths.** `user://` differs desktop vs Android;
    tests must not depend on pre-existing user data, and migrations are
    tested from fixture saves (playbook 20).
14. **Addon/plugin creep.** Every editor plugin is code running in the
    editor with project access. No new addon without licence check +
    ticket; PixelLight 2D etc. are recorded exceptions in APPS.md, and
    2D-era addons must be re-justified for the 3D direction.

## 9. QC checklist (per ticket; mark PASS / FAIL / NOT RUN honestly)

- [ ] `--version` matches pin `0.9.149.release …60a2daaec`; templates
      `version.txt` matches. PASS/FAIL
- [ ] Headless `--import` exit 0 **and** no import ERROR lines. PASS/FAIL
- [ ] Touched scripts `--check-only` clean. PASS/FAIL/NOT RUN (none)
- [ ] Autowork suite (or scoped file) run; JSON read; failures = 0 or
      listed with ticket links. PASS/FAIL
- [ ] Affected scene runs headless N frames, log free of new
      ERROR/WARNING/orphans. PASS/FAIL
- [ ] Visual change: Xvfb real-renderer capture inspected at gameplay
      iso angle; pixel textures nearest/readable; occlusion checked.
      PASS/FAIL/NOT RUN (non-visual)
- [ ] Android debug export (if gated): APK exists, fresh, package
      `com.eclipsia.game`, arm64-v8a, size recorded. PASS/FAIL/NOT RUN
- [ ] Device install/play/FPS/touch on POCO. PASS/FAIL/**NOT RUN**
      (default; verdict itself is an owner gate)
- [ ] No new modules/addons/MCP/network services enabled; no renderer,
      preset or package-id change outside ticket scope. PASS/FAIL
- [ ] Nothing published/sent/pushed; APK stayed local. PASS/FAIL

## 10. Verdict

**KEEP — core engine, pinned.** Blazium 0.9.149 + GDScript + Autowork,
extras off, is the production route; headless operation is proven on
this VM (`--version`, `--help` flags, templates present `[local]`).
Risks are fork churn and docs lag, controlled by pinning, matched
templates, artefact-asserting commands, and re-earned device proof per
milestone. Demote trigger: a Blazium-specific breakage with no fix path
that stock Godot 4.8-line does not have — that is a coordinator/Neonyne
decision with playbook 11/28 evidence, not an agent swap.

## 11. Sources

- Local: `tools/APPS.md` (machine-local record, wiped/not in repo) (Blazium pin, Android trap,
  Autowork route, JDK/SDK, modules off); pinned binary `--version` /
  `--help` output, 2026-12-27; `Eclipsia-Godot/project.godot`,
  `export_presets.cfg`.
- Blazium command line tutorial —
  https://docs.blazium.app/tutorials/editor/command_line_tutorial.html
- Blazium exporting for Android —
  https://docs.blazium.app/tutorials/export/exporting_for_android.html
- Autowork testing framework announcement —
  https://blazium.app/news/autowork-testing-framework
- Blazium features (Autowork, CLI, modules) — https://blazium.app/features/
- Blazium engine repository (MIT, Godot 4.8 line = 0.9.x) —
  https://github.com/blazium-games/blazium
- Design companions: [`../01-godot-3d-isometric.md`](../01-godot-3d-isometric.md),
  [`../28-engine-blazium-godot-deep.md`](../28-engine-blazium-godot-deep.md),
  [`../08-mobile-performance-godot.md`](../08-mobile-performance-godot.md),
  [`../29-mobile-only-android.md`](../29-mobile-only-android.md),
  [`../40-coding-gdscript-architecture-testing-optimization.md`](../40-coding-gdscript-architecture-testing-optimization.md)
