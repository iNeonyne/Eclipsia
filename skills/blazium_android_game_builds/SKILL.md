# Blazium Android Game Builds

Eclipsia production engine: **Blazium Engine + GDScript**
(Neonyne decision 2026-12-27, superseding the same-day Godot 4.8
canon §33 choice; canon/docs renumbering owned by the port ticket).
Blazium is an MIT Godot fork — current line built on Godot 4.8 —
so scenes/GDScript/TileMapLayer carry over, but it is **not** stock
Godot: never cite Godot/Unity proof as Blazium gate evidence, and
never use Godot export templates with a Blazium editor (they do
not match). No engine account/licence gate; headless
import/test/run/export on the VM is the proof route. Project path
stays as the port ticket leaves it (was `~/workspace/Eclipsia-Godot`).

**Pin before proving anything:** record the exact installed Blazium
editor version + matching Blazium export templates in the ticket.
Upstream skills baseline Blazium 0.8.x while the current engine
line is 0.9.x — a skill/doc baseline is not the installed pin.
Known Android trap: exports from Blazium 0.9.83–0.9.142 install
then close on launch (wrong start class); fixed in 0.9.149 —
update editor **and** templates, delete any in-project
`android/build`, re-export. Never ship an APK from the bad range.
**Gate 0 and Gate 2 proof is re-earned in Blazium** — Unity/Godot
import, autotest, export or device evidence never carries over;
rerun the truth ladder on the pinned 0.9.149 editor+templates.

## Master directive (builds/tooling)
Canonical: `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
(Neonyne, 2026-12-27) + header rulings govern process/tooling.
- Loop Inspect→Research→Design→Prototype→Implement→Test→Capture→
  Review→Improve; Foundation (engine/tooling/tests/rendering)
  outranks Core/World/Ch1/Polish work in this skill's queue.
- Tooling scout findings become owned tasks, not reports alone;
  independent reviewer may reject a build/proof claim.
- Session start: inspect tree, pin, roadmap/backlog, prior proof;
  end: record commands/results, NOT RUN/BLOCKED, next task.
- Done: export read back + ladder rung named; visual claims need
  real-renderer capture (internal; to Neonyne only on ask).
- Report: Completed/Why/Research/Files/Validation/Visual/Review/
  Remaining/Next. GitHub push/PR/release/APK upload each need
  explicit Neonyne approval — no pre-agreed archive exception.

## Contract

- **Purpose:** Blazium Android export, Autowork testing, performance proof, device testing, release engineering.
- **Activation:** Blazium/project.blazium/Autowork/APK/AAB/export_presets/headless/keystore/signing/updater/demo ready. Routing: `../SKILL_ROUTING.md`.
- **Required inputs:** frozen scope, pinned Blazium editor+templates, export preset.
- **Procedure:** read project first, truth-ladder verification, early throwaway export, freeze, device test, truthful report.
- **Constraints:** no publish/APK send without explicit go; secrets never in repo/logs; free assets only unless Neonyne approves.
- **Expected outputs:** verified export state, FPS/thermal evidence, exact NOT RUN list.
- **References (load selectively):** `../eclipsia_game_dev/performance-and-packages.md`, `THIRD_PARTY.md`.

## Fast route

Index: `~/workspace/custom-skills/INDEX.md`. Export/keystore/APK →
this file. Tickets/gates → `game_making_workflow`. Eclipsia budgets
→ `../eclipsia_game_dev/performance-and-packages.md`. Map/camera →
`level_design`. Canon/art/combat → `eclipsia_game_dev`.

## Read the project before changing anything

- Detect Blazium before Godot: `project.blazium` first, else
  `project.godot` containing `blazium/` ProjectSettings keys, else
  `.autoworkconfig.json`. Blazium also opens `project.godot`
  unchanged; converting renames it and keeps a `.bak` (stock Godot
  then cannot find the project). Then read `config_version`/
  `config/features`, renderer (Eclipsia: GL Compatibility),
  stretch/pixel settings, autoloads, input map, main scene,
  export presets. Extend what exists; never a parallel system.
- Version gate: editor, templates, APIs and presets must match
  the pinned Blazium version exactly; open a project only in the
  Blazium line built on the same/newer Godot base, never older.
  Never migrate engine version without a decision ticket.
  Beta/dev/nightly builds are never the default.
- Never invent an API. If it is not in the official docs for the
  pinned version, mark UNVERIFIED and check before use.
- Preserve `.uid`/`.import` metadata, resource paths and signal
  connections when editing scenes by hand; never hand-edit
  `.godot/` import caches (Blazium reuses that cache name).
- Blazium-only surface stays off without security review + explicit Neonyne go (evaluation only; a ticket alone does not adopt it):
  JustAMCP editor/game MCP, `remote_control`, ACP, Hub,
  Blazium Games/store, crash analytics, Steam/Discord modules.
  Headless CLI + files is our route; no MCP/npx/plugin installs.
  Never enable `allow_eval`, Autowork E2E, or bind any agent
  server to `0.0.0.0`; editor tokens are secrets, never in
  chat/repo/shared config. Do not invent `blazium/*` settings
  keys — confirm against the pinned build's ProjectSettings.

## GDScript conventions (Blazium 4.8-base, no Godot 3 contamination)

- Static typing everywhere: variables, parameters, returns.
- `@export` for inspector properties, `@onready` for node refs,
  signals declared at top, `signal_name.connect(_method)`,
  `signal_name.emit()`, `await` not `yield()`.
- `CharacterBody2D` + `velocity` property + `move_and_slide()`
  with no velocity argument.
- Scene composition over deep inheritance; describe the node tree
  before writing the script that expects it.
- Resources (`.tres`) for data definitions; Autoloads only for true
  singletons (save, audio, event bus, scene flow).
- 2D pixel: nearest filtering, integer-friendly scaling, foot-Y
  sorting (`y_sort_enabled` / `z_index` discipline), 256 PPU art
  authored at source scale — never upscale legacy sprites blindly.
- UI: Control anchors + Theme resources, signal-driven updates (no
  `_process` polling), CanvasLayer for HUD above world.
- After adding/renaming/deleting a `class_name`, run a headless
  import (editor scan) before other scripts reference that name.
- Blazium experimental GDScript traits/structs and Luau: **not**
  in production code without a decision ticket — experimental
  surface, breaks Godot portability, no Eclipsia need shown.
  GDScript-first stands; C# only by ticket.

## Verification truth ladder (never collapse levels)

| Level | Means | Proves |
|---|---|---|
| STATIC | script parse / `--check-only`, validators | parses, conventions intact |
| AUTOTEST | Autowork headless run, results JSON read | logic under test |
| IMPORTED | `blazium --headless --import` exit 0, clean log | assets + scenes load |
| RUNTIME | `blazium --headless --quit-after N`, logs read | boots and ticks |
| BUILT | `--export-release`/`--export-pack` exit 0 + output read back | bundle integrity |
| VISUAL | running window / captured frames reviewed | looks right |
| DEVICE | installed on real phone, FPS/thermal measured | Android reality |
| UNVERIFIED / NOT RUN | state it | nothing |

A green import is not a working game; desktop/headless is not
Android; NOT RUN is never PASS. Verify a claim on one surface
with a falsifiable threshold, same command before/after; a
runner that did not start is INCONCLUSIVE, never VERIFIED;
screenshots/recaps are not test evidence.

## Autowork (Blazium-native tests)

- Tests `extends AutoworkTest`, files `test_*.gd`, methods
  `test_*`; discovery/config via `.autoworkconfig.json`
  (`include_subdirectories` defaults false — set it deliberately).
- Headless GDScript run: `blazium --headless --path <project>
  --aw-dir=res://tests/gdscript`. Read
  `user://autowork_results.json`; headless exit code = fail
  count. Report pass/fail/pending counts + invoke path.
- Traps: `--aw-e2e*` is not the unit runner; `-s <script>` wins
  over `--aw-*` when both are present; nested runs are blocked;
  Autowork classes are experimental — copy assertion names from
  the pinned build's reference, never invent `assert_*` names;
  never ship Autowork in a release template.

## Headless export procedure

- Editor binary (not an export template) + **Blazium** export
  templates matching the exact Blazium version/channel installed
  first; Godot/Redot templates do not match a Blazium editor.
  Template route is the official Blazium download/CLI templates
  path for the pinned version — verify flags against the
  installed CLI `--help`, never invent a subcommand.
- Android needs JDK 17 + Android SDK paths configured in editor
  settings, and the Android build template installed in-project
  (`--install-android-build-template`) before Gradle/AAB exports;
  reinstall it after any engine version change. Never hand-extract
  the template zip.
- Export: `blazium --headless --path <project> --export-release
  "<preset>" <output.apk>` — preset name must match
  `export_presets.cfg` exactly. `--export-debug` for test builds,
  `--export-pack` for PCK-only.
- Package id `com.eclipsia.game` (confirmed). Debug keystore for
  test APKs only; release keystore created at RC/milestone need,
  passwords via Secure Vault + encrypted backup, never in repo,
  debug signing never ships.
- Read the output back: file exists, size, version code/name,
  signing verified (`apksigner verify` where available) before
  calling a build done.

## Prove packaging early, then freeze

- Export a throwaway Android APK at milestone start and after any
  engine/preset/template/import-setting change. Do not discover
  export breakage after integration.
- Same user/environment/caches as the release export; a warm-cache
  success proves nothing about a clean route.
- Freeze the project while exporting/capturing/autotest­ing; record
  the commit/dirty state built from; anything changed mid-build =
  stale package, rebuild.
- After a stopped fix pass, audit partial edits before resuming.

## Updater two-version proof

- Test update from previous shipped version through the in-game
  path the user taps; measure actual downloaded bytes; full-package
  download where a pack update was promised is a failure.
- Verify pack hash before applying; interrupted download retries
  cleanly; code vs content changes labelled honestly.

## Truthful reporting and presentation

- Label every image/build: concept/mock/contact sheet/in-game,
  placeholder/production, local/published + version. Internal QC
  captures are real Blazium captures at the exact revision; progress
  screenshots to Neonyne off unless asked.
- Status from one source, timestamped; stale warning when updates
  stop; estimates labelled with basis.
- Release gate owned by `game_making_workflow`: lead version +
  scope changes + where user gets it; state device vs headless,
  untested/known-broken, parked omissions. Never "verified" on
  export alone.
- Redacted `gitleaks` before milestone mirror push (local-first;
  explicit Neonyne approval for every push/PR/merge/release/APK
  upload — no pre-agreed archive exception). `scrcpy` recording separate from FPS/thermal
  verdict runs.

## Reference

- `../eclipsia_game_dev/performance-and-packages.md`: Eclipsia budgets, residency, thermal. Open before build tickets.
- `../eclipsia_game_dev/device-evidence-and-property-testing-merge.md`: device evidence routing. Open before claiming device proof.
- `../game_making_workflow/SKILL.md`: tickets, roles, release gate. Open when a build needs its method.
- `THIRD_PARTY.md`: Blazium/Godot skill candidates vetted 2026-12-27.
