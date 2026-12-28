# 40 — Coding: GDScript, Godot Architecture, Testing, Code Optimization

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
> **Script-status truth:** `verify.sh` / `validate_content.py` / `autotest.gd` below are **proposals / not yet built** as named files — real entry points are `game/tools/run_blazium.sh` (incl. its `autotest` subcommand), `game/tools/proof_ladder.sh`, and `game/.autoworkconfig.json`.
>
> **Summary card (long file, >800 lines):** covers — 0. Current state (checked 2026-12-27, read-only) — HISTORICAL snapshot, re-verify before use; 1. Executive coding rules; 2. GDScript craft; 3. Language boundaries; 4. Godot architecture; 5. Testing strategy; 6. Headless checks and local-first CI; 7. Code optimization (CPU/script only; art/asset budgets in 04/08/22); 8. Checklists; 9. Open verifications before freeze. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


Eclipsia Studio Playbook. Researched 2026-12-27 in four parallel tracks
(GDScript craft / architecture / testing+local CI / code optimization).

**Scope:** Eclipsia — 3D isometric story action RPG, **mobile-only Android**,
Blazium 0.9.149 (Godot 4.8-line fork) + GDScript, pixel-texture 3D, agents
write all code (Neonyne does not code and must never be asked for manual
editor/dev steps). Canon/master directive win on conflict. Related:
[01 Godot 3D iso](01-godot-3d-isometric.md),
[08 mobile performance](08-mobile-performance-godot.md),
[20 save/streaming](20-save-streaming.md),
[27 QA/playtest](27-qa-playtest.md),
[28 engine deep](28-engine-blazium-godot-deep.md),
[29 mobile-only](29-mobile-only-android.md).

**Labels:** `[Sourced]` = stated by cited source. `[Proposal]` = Eclipsia
rule/budget derived from sources — adopt, then validate on device/in build.
`[Verify]` = confirm against the installed Blazium 0.9.149 binary before
treating as law; most public docs are upstream Godot 4.2–4.6 and Blazium is
a fork (typed dictionaries, warning names, Autowork CLI flags, MultiMesh /
AnimationMixer / NavigationAgent3D APIs).

## 0. Current state (checked 2026-12-27, read-only) — HISTORICAL snapshot, re-verify before use

- Project `game/`: 87 `.gd` files;
  `scenes/{world,combat,ui,vfx}`, `scripts/{world,combat,ui,audio,demo}`,
  `data/{dialogue,quests}`, `tests/gdscript/test_*.gd`,
  `scripts/autotest.gd` + playthrough harness.
- Prior proof on record: Autowork 215 tests / 6,110 asserts PASS,
  playthrough 52 checks. Treat as historical until re-run at a freeze.
- **No `gdscript/warnings/*` settings in `project.godot`, no
  `gdlintrc`/`.gdlintrc`** — strict typing and lint are currently
  unenforced by configuration, whatever the code style happens to be.
- Current gameplay code is still the **2D slice** (e.g. `Vector2` movement
  in autotest). The 3D-iso direction (Neonyne, 2026-12-27) supersedes it:
  this playbook is written for the 3D target; 2D code is migration input,
  not a pattern to copy. Renderer is still `gl_compatibility` (flip ticket [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
  flagged in 24/28/29), physics 60 TPS.
- GitHub `iNeonyne/Eclipsia` is milestone mirror only; every push needs
  explicit Neonyne approval. Therefore **local verify is the real CI** (§6).

## 1. Executive coding rules

1. **Typed GDScript only.** C# banned (Android export experimental, GC,
   marshalling, .NET build complexity). GDExtension is the only escape
   hatch, profiler-proven kernels only (§3).
2. **Composition root, not god-objects.** One persistent `Main` owns
   `WorldRoot` (streamed cells), Elyra, `CameraRig`, HUD/UI, scene-local
   directors. Autoloads are few cross-scene services (§4.2). Everything
   else is instanced, wired by its owner, freeable.
3. **Signals up/out, calls down.** Children emit; owners call child methods
   and wire siblings. No sibling-to-sibling references, no
   `get_parent().get_parent()`, no `../../HUD`.
4. **Dependency direction one-way:**
   `data definitions (.tres/JSON) → components → actors → directors → Main`.
   Presentation (`ui/`, `vfx/`, `audio/`) listens to gameplay; gameplay
   never references presentation. Cycles are architecture bugs.
5. **Canon caps are systems, not conventions.** Telegraph ≥0.45 s,
   ≤6 enemies / ≤3 telegraphs, 200 ms input buffer, shard assembly
   (3 skills + ultimate per form), sanctuary save/fast travel, no gear —
   each has exactly one enforcing owner and one automated test (§4.9).
6. **Rules in tree-free classes, Nodes as adapters.** Damage, progression,
   quest/dialogue logic, save serialization live in `RefCounted`/`Resource`
   with injected RNG/clock/config, so they are unit-testable headless.
   Maths buried in `_physics_process` is untestable by construction and is
   rejected in review, not compensated with more playthrough tests.
7. **Autowork + custom harness; no second framework.** Autowork (native,
   already proven) for unit/scene tests; `scripts/autotest.gd` playthrough
   for the assembled game. Do not add GUT/GdUnit4 (§5.1).
8. **Exit code is never proof.** Runners can exit 0 with zero tests run.
   Every gate asserts counts (tests ≥ floor, asserts > 0, checks ≥ floor)
   and greps logs for `SCRIPT ERROR:` / `Parse Error` / `ERROR:`.
9. **Measure before optimizing.** No profile, no optimization merge.
   Classify the bottleneck first (script / physics / nav+anim /
   render-CPU / GPU / spike), fix that, re-measure same scene/device (§7).
10. **Globals are the scarce resource.** New autoload, group, physics
    layer, bus signal, or `class_name` = architecture change needing
    explicit justification in the ticket. Makers never self-QC code.

---

## 2. GDScript craft

### 2.1 Static typing — benefits, limits, enforcement

- `[Sourced]` GDScript is gradually typed; typed code lets the compiler
  catch errors without running, improves autocomplete, self-documents
  signatures, and uses optimized opcodes when types are known at compile
  time. Docs recommend one style consistently.
  https://docs.godotengine.org/en/4.4/tutorials/scripting/gdscript/static_typing.html
- `[Sourced]` Independent benchmarks report meaningful hot-path gains from
  skipping Variant dispatch (exact numbers are workload/machine-specific;
  the official typed-instructions report is 2020/debug/synthetic — direction
  trustworthy, percentages not quotable as Eclipsia gains).
- `[Sourced]` Agent failure mode: LLMs default to dynamic GDScript even in
  typed files, silently forfeiting checks and opcode optimization. For an
  all-agent studio this is the strongest argument for **machine
  enforcement** (warnings-as-errors, §2.7), not a style-guide plea.
- Limits `[Sourced]`: `:=` cannot infer from Variant (dictionary lookups,
  JSON, `max/min/clamp/abs`); typed-container methods like `Array.front()`
  still return Variant; no warning for unsafe Variant→typed assignment
  (runtime failure); `as` casts fail silently to `null`; typing errors do
  **not** block export — enforcement must live in the headless gate.
- `[Proposal]` **100% typed first-party code:** every `var`, parameter,
  return (incl. `-> void`), signal parameter, loop variable over typed
  containers. Explicit `: Type` on members/exports/public API; `:=` only
  for locals whose RHS type is obvious and non-Variant. Cast once at the
  boundary (`@onready var _agent: NavigationAgent3D = $NavigationAgent3D`),
  then stay typed; repeated `as`/`is` in a loop means the data structure
  is wrong — store typed references in typed arrays at spawn.

### 2.2 Style and naming

- `[Sourced]` Official guide: files `snake_case.gd` (named-class file =
  class name in snake_case), classes/node names `PascalCase`,
  functions/variables/signals `snake_case`, constants/enum members
  `CONSTANT_CASE`, enum names `PascalCase` singular, private/virtual `_`
  prefix, signals past tense (`door_opened`), tabs, LF, UTF-8 no BOM,
  trailing commas in multiline collections. Code order: `@tool`,
  `class_name`, `extends`, docstring, signals, enums, constants, exports,
  public vars, private vars, `@onready`, `_init`, `_ready`, virtuals,
  public methods, private methods.
  https://docs.godotengine.org/en/4.4/tutorials/scripting/gdscript/gdscript_styleguide.html
- `[Proposal]` Additions: handlers `_on_<source>_<signal>`; booleans as
  predicates (`is_dead`, `has_target`); **units in tuning names**
  (`speed_mps`, `cooldown_s`, `radius_m`) — agents misread bare numbers;
  `##` doc comment on every public class/function/signal stating the
  *contract*; lines <100 chars; `and/or/not` over `&&/||/!`.
- `[Proposal]` `class_name` sparingly — genuinely global types only (data
  Resources, shared components). Every `class_name` is global-namespace
  pollution and a potential cyclic-dependency edge. Leaf scene/actor
  scripts get none. File name must match when used. Autoload scripts get
  **no** `class_name` (name collision/hiding).

### 2.3 Signals vs Callables vs direct calls

- `[Sourced]` Godot 4: signals are first-class `Signal` values, method
  references are `Callable`s. Object syntax only
  (`button.pressed.connect(_on_pressed)`, `died.emit()`), never Godot 3
  string forms — parser catches misspellings. Handler arity mismatch is
  *not* a parse error (logs at emit, skips handler). Duplicate connection
  errors and keeps one — guard with `is_connected()` where code may run
  twice. `CONNECT_ONE_SHOT` auto-disconnects; `CONNECT_DEFERRED` runs at
  idle and is the safe choice when a physics callback would mutate physics
  state. Connections die automatically when the target is freed. A lambda
  must be stored to ever disconnect it.
- `[Proposal]` Decision rule: signal when the emitter shouldn't know who
  cares (health → HUD/audio/damage numbers); direct call when you own the
  dependency (player → its weapon). Callable for exactly-one-callback
  injection (comparators, tween callbacks, strategy hooks); signal for
  zero-to-many unknown listeners.
- `[Proposal]` Typed signal parameters always; emit *after* state mutation
  so listeners see consistent state; past-tense names for facts,
  `*_requested` for intent. In physics callbacks default to deferred when
  freeing/reparenting/changing physics state.

### 2.4 `await` / coroutines

- `[Sourced]` A function with `await` is a coroutine; callers must `await`
  it for its result. `await signal` returns null/value/Array by arity and
  never times out. If the awaiting object (or the emitter) is freed
  mid-wait, the coroutine is dropped **silently** — nothing after the
  `await` ever runs, including cleanup. No built-in cancellation.
  Awaiting an already-fired signal waits forever (check precondition
  first; no `Signal.any()` in released Godot).
- `[Proposal]` Review every `await` as: "what if this resumes 10 s later,
  never, or after scene change/death?" Re-validate after await:
  `is_instance_valid()`, `is_inside_tree()`, state check.
- `[Proposal]` Interruptible combat (dash, shard skills, stunnable enemy
  wind-ups) = explicit state machines with tick timers in
  `_physics_process`, **not** await chains. Await is for linear,
  non-interruptible sequences: dialogue beats, cutscenes, loading, UI
  transitions. Guard re-entrancy with a generation counter
  (`_seq_id += 1; var my_id := _seq_id; await …; if my_id != _seq_id: return`).
- `[Proposal]` Delays via `get_tree().create_timer()` (SceneTreeTimer),
  not a child `Timer` freed with its owner — but see §7.3: per-hit/per-
  projectile `create_timer()` allocation is banned in hot paths; combat
  timing is tick accumulators. Never put sole cleanup/quest/save logic
  after an await on a freeable object.

### 2.5 Resource vs RefCounted vs Node vs Object

| Type | Use for | Eclipsia mapping `[Proposal]` |
|---|---|---|
| `Resource` | Shared, saveable, Inspector-authorable data (`.tres`) | Shard form/skill/ultimate, enemy/attack/encounter/sanctuary/region definitions. **Read-only at runtime** |
| `RefCounted` | Transient runtime logic/data, auto-freed | Damage packets, hit results, save DTOs, state helpers, queries. Default for "class not in tree" |
| `Node` | Scene-tree entity: transform, `_process`, input | Elyra, enemies, shards in flight, cameras, UI. Node count is a mobile budget |
| `Object` | Manual `.free()` | **Banned** in first-party code without written justification |

- `[Sourced]` Resources are **shared by default**: every `load()` of a path
  returns the same in-memory object. Mutating a shared `.tres` mutates it
  for everyone (the "all enemies lost HP" bug) unless `duplicate(true)` /
  `resource_local_to_scene`. Per-instance mutable state (HP, cooldowns)
  lives on the Node or a duplicated Resource, never the template. Never
  store Node references in Resources (not serialisable; store ID/NodePath).
- `[Sourced]` RefCounted/Resources have no GC: reference cycles leak.
  Break back-references with `weakref()`.

### 2.6 `@export` / `@onready` / `@tool`

- `[Sourced]` `@export` = Inspector-editable, saved to disk, type from the
  hint. `@onready` assigns just before `_ready()` (null in
  `_init`/`_enter_tree`). `@tool` runs in editor, must precede `extends`.
  Never combine `@onready` + `@export` (onready overwrites export).
- `[Proposal]` Every `@export` typed and constrained
  (`@export_range`, `@export_enum`, `@export_group`); untyped export =
  review failure. Defaults sane with zero Inspector edits (agents also
  build scenes in code). Cross-scene wiring via `@export var target: T`
  (survives renames); `@onready` cached refs (`%UniqueName`/`$Path`) only
  for owned children; **nothing fetched per-frame**. Null-check exports in
  `_ready()` with `push_error` naming scene/node — missing export is a
  content bug, loud in autotest.
- `[Proposal]` Export setters run during scene load, before `_ready()` and
  possibly before other exports are set: tolerate null/half-initialised
  state, never touch `@onready` vars.
- `[Proposal]` `@tool` is high-risk in an agent studio (executes on scene
  open/import, can mutate/save scenes, runs during headless import).
  Allow only for editor visualisation/validation behind
  `Engine.is_editor_hint()` guards; never file writes or scene mutation
  without explicit ticket approval. Prefer `_get_configuration_warnings()`.

### 2.7 Enums, collections, error handling, warnings, lint

- Enums `[Proposal]`: every finite state/mode (shard form, enemy state,
  damage type, quest stage); typed vars + `@export var form: Form`;
  exhaustive `match` with a default arm that `push_error`s (GDScript has
  no exhaustiveness check — the default arm catches added members).
  Persisted enums: explicit values (`SWORD = 1`) or `StringName` keys —
  reordering members must not silently corrupt saves.
- Collections `[Sourced/Proposal]`: `Array[T]` whenever element type is
  known; `Dictionary[K, V]` (4.4+) for genuinely keyed/heterogeneous data
  only — a fixed-shape dictionary passed between systems becomes a
  RefCounted/Resource class. Arrays/dictionaries are reference types
  (assignment shares; `duplicate(true)` deep-copies). Safe read via
  `dict.get(key, default)` at trust boundaries. `map()` returns untyped
  Array — re-type via declared target + `assign()`. Never mutate while
  iterating. Document ownership: read-only vs mutating parameters.
  `Packed*Array` for bulk numerics (shard positions, cell data).
- Errors `[Sourced]`: no exceptions. `Error` codes, null/false returns,
  `push_error`/`push_warning` (don't stop the game), `assert` (**debug
  only** — skipped in release; never side effects inside assert). A
  runtime error in release aborts the current function and the game
  carries on: half-executed functions are a real state.
- `[Proposal]` Three tiers: invariant/programmer error → `assert` + runtime
  guard where release behaviour matters; expected failure (save/load,
  missing content) → return `Error`/typed result or null + `push_error`
  with context, caller must check; player-facing recoverable →
  `push_warning` + designed fallback. **No silent defaults** — a failed
  load quietly substituting empty data hides content bugs from autotest.
  Validate save/JSON/loaded Resources at boundaries (version first).
- Warnings `[Sourced]`: typing warnings off by default; each
  `debug/gdscript/warnings/<name>` is 0 ignore / 1 warn / 2 error; **no
  global treat-warnings-as-errors for GDScript in Godot 4** (shader-only)
  — raise individually. `directory_rules` exempts `res://addons`.
  `@warning_ignore("name")` suppresses one line.
  https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/warning_system.html
- `[Proposal]` Baseline for `project.godot` `[debug]` `[Verify]` names on
  Blazium; expect a one-time fix-up pass over the 87 files as its **own
  ticket**, not mixed with feature work:

  ```ini
  gdscript/warnings/untyped_declaration=2
  gdscript/warnings/unsafe_property_access=2
  gdscript/warnings/unsafe_method_access=2
  gdscript/warnings/unsafe_call_argument=2
  gdscript/warnings/unsafe_void_return=2
  gdscript/warnings/inference_on_variant=2
  gdscript/warnings/unsafe_cast=1
  gdscript/warnings/return_value_discarded=1
  gdscript/warnings/unused_signal=1
  gdscript/warnings/unused_variable=1
  gdscript/warnings/unused_parameter=1
  gdscript/warnings/narrowing_conversion=1
  gdscript/warnings/integer_division=1
  ```

  `inferred_declaration` stays 0 (allow obvious `:=`). `@warning_ignore`
  needs a same-line justification and is counted in review; never lower a
  warning level to make a ticket pass.
- gdtoolkit `[Sourced]`: `gdparse`/`gdlint`/`gdformat`/`gdradon`, engine-free
  Python toolkit, `gdlintrc` config, pre-commit + Action available;
  `gdformat` is uncompromising Black-style (`--check` for CI).
  https://github.com/Scony/godot-gdscript-toolkit
- `[Proposal]` Adopt pinned-version `gdformat` + `gdlint`; first adoption =
  reviewed formatting-only change, separate commit. Gate order:
  `gdformat --check` → `gdlint` → headless compile-all → tests.
  gdtoolkit is a parser, not the engine: it cannot catch type errors,
  cyclic refs, or Blazium syntax, and may lag new annotations. If it
  rejects syntax the Blazium binary accepts, **the binary wins**; record
  the exception. Formatter adoption is all-or-nothing — half-formatted
  repos create diff noise agents "fix" forever.

### 2.8 Pitfalls catalogue (agent-written code)

- **Cyclic references** `[Sourced]`: `preload()` is compile-time; A→B→A
  (incl. via scenes instancing each other / attaching each other's
  scripts, and `class_name` type edges) can fail with "Could not fully
  preload… cyclic reference." Script-only cycles are partly tolerated;
  scene/resource cycles are not. `[Proposal]` Keep the graph acyclic by
  layer (§1.4); a cyclic error is an architecture signal, not something to
  `load()`-hack around silently.
- **Freed instances** `[Sourced]`: freeing doesn't clear variables —
  `<Freed Object>` access errors and aborts the function. `queue_free()`
  defers to frame end (`is_instance_valid()` still true same-frame; check
  `is_queued_for_deletion()`). Assigning a freed instance to a typed var
  errors immediately. `[Proposal]` References to nodes you don't own
  (target, attacker, interactable, homing-shard victim) are perishable:
  validate before use, clear on `tree_exiting`/`died`, instance IDs +
  lookup or weakrefs for long-lived registries.
- **Lambda captures** `[Sourced]`: locals captured **by value at creation**;
  assigning a captured local changes only the lambda's copy (outer var
  never changes). Reference types share the instance. Capturing a Node
  doesn't keep it alive — freed capture errors *before* the lambda body
  runs, so an inner `is_instance_valid()` can't save it. `[Proposal]`
  Lambdas only short/local (`sort_custom`, `filter`, one-liners); state,
  length >~3 lines, or disconnect needs → named method. Never capture a
  perishable node into a longer-lived connection (bus, another enemy's
  `died`).
- Integer division `7 / 2 == 3` even into a float; narrowing conversions
  truncate — warnings on (§2.7). Shared-Resource mutation (§2.5). Setter
  recursion / load-time setters (§2.6). `_init` has no tree/children;
  `_ready` runs once, children first — wrong-callback placement is a top
  agent error. Per-frame allocations (§7.2).

---

## 3. Language boundaries

- `[Sourced]` Official position: GDScript/C#/GDExtension are the gameplay
  languages and can mix; most script code calls fast C++ engine functions,
  so language often has no significant performance impact. C# needs the
  .NET editor, has a GC (stutter risk), marshalling costs with many engine
  calls, no web export in Godot 4, and **Android/iOS experimental since
  4.2**. GDExtension (C++) is fastest, no engine recompile, higher dev cost.
  https://docs.godotengine.org/en/latest/getting_started/step_by_step/scripting_languages.html
- `[Proposal]` **Prior decision stands: typed GDScript only; C# banned**
  (mobile-only Android + experimental export is exactly the wrong risk;
  GC stutter vs high-FPS target; .NET build complexity for agents).
- `[Proposal]` GDExtension only when **all** hold: (1) profiler evidence on
  POCO X6 Pro / representative device that a specific GDScript hot loop
  (streaming cell processing, large pathfinding, shard sim at scale) is
  the bottleneck *after* algorithmic fixes, typed code, packed arrays,
  and pushing work into engine servers; (2) narrow, stable, well-tested
  kernel behind a GDScript API, not gameplay logic; (3) Android
  build/signing/ABI pipeline cost explicitly accepted in the ticket.
  "GDScript feels slow" without a profile is never sufficient. `[Verify]`
  GDExtension API compatibility against the Blazium fork before committing.
- `[Sourced]` The cheapest optimization is usually calling one C++ engine
  function instead of looping in GDScript (§7).

---

## 4. Godot architecture

### 4.1 Scene composition vs inheritance

- `[Sourced]` Instancing = composition; inherited scenes store overrides
  against a base and propagate structure changes. Editable Children stores
  fragile inner overrides; prefer exported variables. Practitioner
  consensus: composition (small component scenes), inheritance sparingly,
  one level, true variants only; deep script `extends` chains are a smell.
  https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html
- `[Proposal]` Elyra, every enemy/NPC, sanctuary, door/chest,
  projectile/shard-form, telegraph, UI screen = own `.tscn` composed of
  component child nodes. Inheritance allowed **once**, only for enemy
  family variants with identical layout, and imported-model wrapper scenes
  (survive reimport). **Data variant beats scene variant:** stats/timings
  differ → one scene + different `EnemyDefinition.tres`; new scene only
  when structure/behaviour differs. Editable Children banned in shipped
  world/combat scenes (one-off dressing with ticket note excepted).
- `[Proposal]` **Scene-runs-alone test:** every actor/component scene
  instantiates headless with no parent assumptions; missing injected
  dependencies fail loudly (`_get_configuration_warnings()` / assert in
  `_ready`), never silent null-crash later. Critical for agent code.
- `[Sourced]` Scenes should have no dependencies if possible; otherwise
  the parent/owner injects context (signal connection, method call,
  `Callable`, node reference, `NodePath`).

### 4.2 Autoloads — allowlist, hard cap

- `[Sourced]` Autoloads load before the main scene, persist across scene
  changes, global by name, load order = settings order; freeing one at
  runtime crashes. Official guidance warns against global state: many uses
  are better as tree+signals, `class_name` types, shared Resources, or
  `static func/var`. Autoloads fit wide-scope systems managing their own
  information (quest/dialogue-style).
  https://docs.godotengine.org/en/stable/tutorials/best_practices/autoloads_versus_regular_nodes.html
- `[Proposal]` **Allowlist, hard cap 6 — a 7th requires deleting/merging
  one:**

  | Autoload | Owns | Must never own |
  |---|---|---|
  | `Events` | Typed global signals only, no state | Gameplay state/logic |
  | `Settings` | ConfigFile: audio, touch layout, quality | Progress/save data |
  | `AudioService` | Music/SFX pools, buses, crossfade | Gameplay decisions (callers pass event IDs) |
  | `SaveService` | File IO, versioning, migration, atomic write | Gameplay rules / what to save |
  | `Session` | Runtime progression: quest flags, forms/skills, sanctuaries, crystal progression | Node references, per-encounter state |
  | `SceneFlow` | Boot, loading screen, fast-travel/death transitions, threaded load requests | World content, streaming cells |

- **Not autoloads:** `WorldStreamer`, `EncounterDirector`, `CombatDirector`,
  `DialogueRunner`, `QuestDirector` — scene-local under `Main`/`WorldRoot`,
  injected with `Session`/`Events`; resettable, testable, absent in
  menu/test scenes.
- Pitfalls `[Sourced/Proposal]`: accessing another autoload in `_init()`
  (order), circular autoload deps, `class_name` = autoload name collision,
  scene-local state stored globally, `current_scene` assumptions in
  autoload `_ready()`, missing `PROCESS_MODE_ALWAYS` for pause-surviving
  services. Every autoload implements `reset_for_new_game()` /
  `reset_for_load()` — autoloads are never recreated, so stale state is
  the default bug.

### 4.3 Signal tiers

- `[Sourced]` A signal bus (autoload, signals only) decouples emitters from
  listeners, but routing everything through it becomes spaghetti;
  high-frequency per-unit state must not be bus traffic.
- `[Proposal]` **Three tiers, mandatory:**
  1. **Local component signals** (default): `HealthComponent.died`,
     `HurtboxComponent.hurt(...)`. Owner wires. Per-hit/per-actor traffic.
  2. **Director signals:** `EncounterDirector.enemy_defeated(enemy_id)`,
     `telegraph_started(attack_id)`. Scene-local; HUD/world subscribe via
     injection from `Main`.
  3. **`Events` bus, low-frequency cross-boundary only:**
     `sanctuary_rested(id)`, `quest_flag_changed(id, value)`,
     `form_unlocked(form_id)`, `player_died`,
     `fast_travel_requested(id)`, `dialogue_started/finished(id)`.
     Target <25 signals; each needs a named producer + ≥2 consumers or it
     doesn't belong. One bus maximum; every bus signal documents its emitter.
- Payloads: IDs (`StringName`), primitives, value data — **not live node
  references across tiers** (use-after-free + hidden coupling), except
  Tier 1 where the owner controls lifetime. No bubbling chains >2 hops.
  Deferred connections when mutating tree/physics in callbacks.

### 4.4 State machines vs AnimationTree

- `[Sourced]` AnimationTree's state machine is animation blending, not
  game logic; code FSM owns behaviour and drives AnimationTree. Enum+match
  suits 3–6 simple states; node-per-state suits states with own
  timers/data or reuse. Boolean-flag soup (`is_jumping` + `is_attacking`
  checked everywhere) breaks when two are true.
- `[Proposal]` Elyra: **parallel small FSMs**, not one mega-FSM —
  `LocomotionFSM` (idle/move/dash/hurt/dead), `ActionFSM`
  (free/attacking/skill/ultimate/staggered), `ShardFormController`
  (form + assembly phase). Enum FSM first; node-states only when a state
  needs own data/timers.
- Enemies: shared FSM `Idle/Patrol/Chase/Telegraph/Strike/Recover/Stagger/
  Dead`; durations from `AttackDefinition.tres`, **never animation
  length**; telegraph ≥0.45 s enforced by definition validation + clamp.
- AnimationTree/Player = presentation only. It may emit visual markers for
  VFX/audio sync; hitbox activation, damage, i-frames, transitions are
  timed by gameplay code on physics ticks. Retiming animation must not
  change combat timing.
- One `transition_to()` gate per FSM (guards re-entry, `exit()`/`enter()`,
  debug transition log). No scattered `state = X`. Bosses: phase FSM on
  top of enemy FSM (phase swaps attack table), not a bespoke controller.

### 4.5 Data-driven design — one format per data kind

- `[Sourced]` Custom Resources: `.tres` text (VCS-friendly; `.res` binary
  on export), Inspector editing, sub-Resources, signals/setters. `.tres`
  stores its script path — moving scripts breaks resources. JSON suits
  external/tree-shaped data; CSV spreadsheet bulk; SQLite only thousands
  of queryable records.
  https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- `[Proposal]` Split (no parallel systems):

  | Data | Format |
  |---|---|
  | Enemy/attack/form/skill/ultimate/encounter/sanctuary/region-cell definitions | Typed `Resource` + `.tres` in `data/definitions/` |
  | Dialogue/quest graphs | JSON in `data/dialogue/`, `data/quests/`, stable string IDs, schema-validated in tests |
  | Localization | CSV translation tables; prose never hardcoded in GDScript |
  | Bulk balance (>~50 same-shape rows) | CSV source → generated `.tres`, generated files checked in |
  | Save progress | Versioned JSON (§4.8); settings ConfigFile |
  | Runtime per-instance state | Node/`RefCounted`, never definition Resources |

  No gear in canon → **no item/equipment definition system at all**.
- Definition immutability: `.tres` never mutated at runtime; runtime copies
  needed values. Test: load definition twice, assert identity + no
  mutation after simulated fight. Every definition has `id: StringName`,
  uniqueness validated headless; cross-references by ID via registry, not
  cyclic `.tres` webs. `validate() -> Array[String]` on definition
  classes (telegraph ≥0.45, form = 3 skills + ultimate, caps sane), run
  over all shipped data in tests.

### 4.6 Dependency direction, preload, class_name

- `[Sourced]` Hard dependencies: script preloads, `class_name` use, scene
  scripts, scene instancing. Hard-dependency cycles cannot finish loading;
  one `preload`→runtime `load()` breaks a cycle. `preload` is a strong
  reference keeping chains in memory.
- `[Proposal]` `preload` only downward (§1.4), only small always-needed
  scenes/resources. World content via threaded load + manifest (§4.8).
  `class_name` reserved for components/definitions/shared types; actor
  scripts none. No mutual type hints between two `class_name` scripts —
  one side uses base type/ID/signal. Directors preload actor scenes;
  actors never preload spawner/director/HUD; projectiles/shards never
  preload enemy scenes (emit hit facts).
- Headless audit greps: `get_parent().get_parent`, `../../`, `/root/`
  outside autoloads, `ui/`↔`combat/` preloads, plus scene-alone smoke.

### 4.7 Groups, physics layers, components

- `[Sourced]` Groups are tags for discovery/broadcast (`SceneTree` lists
  members, `call_group`). Layer = what I am; mask = what I scan; 32
  layers, name them in Project Settings.
- `[Proposal]` Groups: discovery/broadcast only, never identity or save
  format. Allowlist `player`, `enemies_active`, `npcs_active`,
  `interactables`, `sanctuaries`, `persist_delta`, `pausable`; registered
  in the actor's own `_ready()`; names as `StringName` constants in one
  static `groups.gd`. Cache query results in directors; never
  `get_nodes_in_group()` per enemy per frame. Groups = who exists;
  signals = what happened; layers = what can touch what.
- `[Proposal]` 3D layer map: **owned by [60](60-character-controller-physics-collision.md)**
  (16-layer law extending this file's original 12: adds `door_platform`,
  `separation_sensor`, `water_ford`, `nav_obstacle`; full mask matrix +
  headless validator there — do not keep a second table here). Named in
  settings, constants in `physics_layers.gd`, no magic numbers. Hitbox detects
  hurtbox **one way only**; damage applied once by hurtbox owner;
  friend/foe in layers/masks, not `if team ==` in callbacks. Telegraphs =
  visual + timed shape query at strike moment, not persistent damaging
  Areas. Never scale collision shapes via node scale.
- `[Sourced]` Component pattern: small single-purpose nodes; entity root
  is a thin orchestrator wiring signals in `_ready`; components never
  assume parent type, never `get_parent()`, never emit on the bus.
- `[Proposal]` Contracts: `HealthComponent` (`health_changed`, `died`,
  death-once guard; i-frames owned by actor FSM — pick one owner),
  `HurtboxComponent extends Area3D` (`hurt(hit)`, doesn't know Health),
  `HitboxComponent extends Area3D` (active only in strike window, carries
  `HitData` from `AttackDefinition`, one hit per target per activation —
  prevents multi-tick shard double-hits). Shards are visual + hitbox
  carriers assembled by `ShardFormController` (anchor poses per phase:
  orbit/assemble/strike/return); shards have no AI/health/state.
  Ultimate self-damage routes through Elyra's own `HealthComponent` with
  `source_id = &"ultimate_self"` so death/sanctuary flow is uniform.
  Components configured by `@export`; don't componentize trivia used by
  one actor type.

### 4.8 Streaming and save boundaries (summary; detail in 20)

- `[Sourced]` `load()` blocks; `ResourceLoader.load_threaded_request()` +
  `load_threaded_get_status()` poll + `load_threaded_get()` (blocks if
  unfinished). Loading screen owned by a persistent node/autoload.
  https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html
- `[Proposal]` Compact continent, iso camera: region scenes of cell scenes
  (~40–60 m, profile-tuned `[Proposal]`); explicit `RegionManifest.tres`
  (cell ID → path, bounds, markers, neighbours) — no runtime folder
  scanning (export-unsafe). `WorldStreamer` (scene-local) per-cell states
  `UNLOADED→LOADING→READY→ACTIVE→UNLOADING`, load ring = view + 1 cell,
  unload radius larger (hysteresis), ≤1 cell instantiate/frame budgeted,
  queue by distance/heading. Persistent: Elyra, camera, HUD, directors,
  `Session`. Cells hold static geometry/props/spawn *definitions*;
  directors spawn actors, so the 6-enemy cap and encounter state survive
  cell unload/reload. On unload extract `persist_delta` by stable
  authored ID; apply after instantiate on load. Never save node paths.
  Fast travel/death: `SceneFlow` fade → force-load destination ring →
  teleport → `reset_physics_interpolation()` → fade in. Sanctuary =
  manifest spawn/checkpoint ID, not a scene. Duplicate threaded requests
  are streamer bugs, not retry fodder.
- Save `[Sourced/Proposal]`: `user://` writable, `res://` read-only
  exported. `SaveService` does only slots/atomic write (temp→rename)/
  checksum/version/migration/backup — no semantics. `Session` owns
  progression, `to_save_dict()/apply_save_dict(d)`; each subsystem owns
  its slice schema + migration. **Sanctuary is the save boundary:**
  rest = checkpoint + heal + fast-travel unlock; death → last sanctuary;
  unsaved deltas discarded by design (state it so agents don't add
  autosave-anywhere). Settings save immediately, separately. No packed
  runtime trees, no Resource saves for progress. Unknown IDs
  ignored+logged, missing keys defaulted, corrupt primary → backup slot,
  never black-screen crash. Tests: round-trip, migration fixtures,
  corrupt fixture, checkpoint/restore.

### 4.9 UI decoupling, folders, ECS verdict, determinism, canon map

- UI `[Proposal]`: scenes expose `show_*()/set_*()` view methods, emit
  intent signals (`fast_travel_chosen(id)`); never import combat/world
  scripts or read Elyra/enemy nodes. `Main`/`HUDPresenter` subscribes to
  Tier 2/3 signals **plus an initial state snapshot** (signals only reach
  already-connected listeners). Touch controls produce the same intents
  as any input device into `InputBuffer`; gameplay consumes intents,
  never widgets. CanvasLayers HUD 10 / menus 20 / dialogue 25 /
  fade-loading 30 / modal 40; pause via `SceneTree.paused` +
  `process_mode` per layer.
- Folders `[Sourced/Proposal]`: keep the existing top-level split
  (migration churn not worth it); mirror feature names across
  `scenes/`+`scripts/`+`data/` so one name finds everything; new
  self-contained features may co-locate scene+script+data. Add
  `autoload/`, `core/` (`physics_layers.gd`, `groups.gd`, `ids.gd`,
  `rng_streams.gd`, `input_buffer.gd`), `components/` (`.gd`+`.tscn`
  together), `scripts/directors/`, `data/definitions/`,
  `data/localization/`. Lowercase `snake_case` files (PCK is
  case-sensitive), root node `PascalCase` matching file, IDs `StringName`.
  `scripts/demo/` quarantined: shipped code never references demo; demo
  deleted before milestone builds, not archived in-project.
- ECS `[Sourced/Proposal]`: Godot deliberately isn't ECS (nodes =
  data+logic, composition above component level). **No ECS framework/
  addon for Eclipsia:** ≤6 active enemies + authored story is orders of
  magnitude below ECS payoff; it would fight editor/instancing/
  AnimationTree/agent testability. Node composition + data-oriented
  pockets only where counts are high (MultiMesh dressing, GPU particles,
  shard transforms in plain arrays). A future swarm feature is one
  isolated data-oriented subsystem behind a director, not a re-architecture.
- Determinism `[Sourced/Proposal]`: fixed physics tick (60 TPS) +
  interpolation; gameplay logic/input/AI in `_physics_process`; don't set
  interpolated transforms outside the tick; `reset_physics_interpolation()`
  on teleport. **Deterministic-enough single-player, not lockstep:** all
  gameplay timing on physics ticks (FSMs, telegraphs, hit windows,
  cooldowns, buffer expiry, AI); `_process` presentation only. Don't chase
  120 Hz physics on mobile — interpolation covers high-refresh displays.
  Seeded RNG streams per system (`combat_rng`, `loot_rng`, `ambient_rng`)
  in `Session`, seeded from save; never global `randf()` in gameplay.
  Hit resolution from authored shapes/timings, `CharacterBody3D` + Areas +
  queries; no gameplay-critical `RigidBody3D` stacks. Physics results may
  vary by device — never promise cross-device bit determinism; design so
  small variance can't change outcomes.

  | Canon rule | Owner | Test |
  |---|---|---|
  | Telegraph ≥0.45 s | `AttackDefinition.validate()` + FSM clamp | Data validation, all attacks |
  | ≤6 enemies / ≤3 telegraphs | `EncounterDirector` + telegraph token pool (3) | Simulated encounter asserts caps |
  | 200 ms input buffer | `core/input_buffer.gd` timestamped intents | Unit: valid ≤200 ms, expired after |
  | Shard forms, 3 skills + ultimate | `ShardFormController` + `FormDefinition.validate()` | Data validation + switch smoke |
  | Sanctuary save/fast travel/death | `SceneFlow` + `SaveService` + `Session` | Checkpoint/restore integration |
  | No gear | No equipment types/folders/UI | Audit grep |

---

## 5. Testing strategy

### 5.1 Framework verdict: Autowork + harness, nothing else

- `[Sourced]` Godot ships no built-in unit runner; community options are
  GUT (GDScript-first, xUnit asserts, `GutTest`, `test_*.gd`, doubles,
  `gut_cmdln.gd` CLI) and GdUnit4 (fluent asserts, GDScript+C#, scene
  runner with input simulation, refuses headless without
  `--ignoreHeadlessMode` because simulated input needs a display/Xvfb).
  Rule of thumb: GUT for pure GDScript, GdUnit4 for C#/heavy scene-input.
- `[Sourced]` **Both can exit 0 when zero tests ran** (missing import/
  class_name cache, wrong dir) — hence count floors (§6).
- `[Sourced]` Autowork (Blazium-native, GUT-inspired, zero deps):
  `AutoworkTest`, discovery via `.autoworkconfig.json`, 30+ assertions,
  `watch_signals` + `assert_signal_emitted`, `stub().to_return()` /
  `spy()` / `assert_called`, parameterized `use_parameters([...])`,
  engine/input simulation, frame/time manipulation, orphan detection,
  headless CLI with exit code, JUnit (`--aw-junit=<path>`) + JSON results
  (default `user://autowork_results.json`). API marked **Experimental**.
  https://docs.blazium.app/classes/class_autowork.html
- `[Proposal]` **Keep Autowork (L1–L2) + custom harness (L3). Do not add
  GUT/GdUnit4** — already proven at 215 tests here; a second framework
  means two discovery conventions, two mocking APIs, version-pinning
  against a 4.8 fork, for no capability Eclipsia lacks. Adopt one only for
  a named blocking gap proven in a spike, for that gap only, with a
  removal plan. Pin engine version + `.autoworkconfig.json` + exact
  invocation in the repo; re-verify on every Blazium bump (Experimental).
  `[Verify]` full Autowork CLI flag spelling on 0.9.149 from `--help` +
  the repo's proven invocation; never invent flags from GUT habits
  (`-gdir` etc. are GUT-only). Unknown CLI args are silently ignored by
  Godot — flags fail *open*, so prove each flag took effect (JUnit file
  exists with count > 0).

### 5.2 Test pyramid

`[Sourced]` structure: pure-logic tests (ms) → scene tests (seconds) →
human playtest (minutes); most tests at the bottom. Assert outcomes, not
exact pixels/frame-perfect timing.

| Layer | Share `[Proposal]` | What | Runner |
|---|---|---|---|
| L0 Static | gate | Parse, lint, warnings, import, scene/resource load + reference audits | `--check-only`, gdlint, import (§6) |
| L1 Unit | ~60–70% | `RefCounted`/`Resource` rules, no tree/physics, seeded RNG injected: shard/skill maths, ultimate self-damage floor, progression, quest FSM, dialogue graph validation, save round-trip, loot fixed-seed, iso grid maths, regional scaling | Autowork headless |
| L2 Scene/integration | ~20–30% | One scene/system in tree: signals, timers, areas, few physics frames; sanctuary respawn; aggro→attack→death chain; dialogue advance; streaming load/unload/free; touch→action mapping (logic level) | Autowork headless; real-input cases Xvfb |
| L3 Playthrough/smoke | ~5–10%, broad | Real main scene scripted route: boot→menu→new game→Briarford→combat→sanctuary save→reload→dialogue→clean quit (existing 52-check harness) | `scripts/autotest.gd` headless + Xvfb |
| L4 Visual/device/human | manual-gated | Screenshot regression, Android device FPS/touch/feel, Neonyne verdicts | Xvfb captures; device NOT RUN until proven |

- Don't test `[Sourced/Proposal]`: engine behaviour, exact pixels in unit
  tests, private fields (test public API/signals/returns), rendering
  internals, addon internals.
- Every ticket names its tests by layer; a feature with only L3 coverage
  and rule maths in `_physics_process` is sent back for the §1.6 split.

### 5.3 Determinism in tests

- `[Sourced]` Full program determinism is not available in general (global
  RNG clock-seeded, physics order-sensitivity, `--fixed-fps` delta
  effects). Tests live in the deterministic subset and assert **verdict
  stability**, not identical state. Physics: identical hashes same
  machine/build, different with insertion order; no cross-machine promise.
  `seed(N)` pins the global generator (incl. particles/TileSet picks);
  no `--seed` CLI flag exists — bootstrap hook/autoload is the seam.
  `RandomNumberGenerator` (PCG32) has saveable `state`.
- Signals: watch **before** the emitting action; await with a bound
  (`wait_for_signal(sig, max_seconds)`), never unbounded await in a test.
  One L2 signal test per cross-system contract; L1 asserts returns/state,
  so a signal rename breaks one test, not fifty.
- Physics `[Proposal]`: outcomes within tolerance after a bounded frame
  count (grounded, HP 0, freed, within radius), never exact `Vector3`
  equality. Step by frames (`await get_tree().physics_frame` counted, or
  simulate-frames), not wall-clock. Tiny dedicated test scenes (flat
  floor + one actor), never production levels. Fixed explicit spawn
  order; never iterate dictionaries to spawn bodies (sort keys).
  `Engine.time_scale` scales timers/deltas but not physics tick rate;
  set `time_scale = 1.0` in setup, restore after.
- Timers `[Proposal]`: tick-counted cooldowns (integer ticks, injected
  clock) for anything test-critical (cooldowns, i-frames, telegraphs) —
  L1-testable in microseconds. Where `Timer`/`SceneTreeTimer` remain,
  assert after `ceil(duration × TPS) + margin` frames. Never real-second
  `create_timer` waits in L1/L2. Animation timing: test the *data* at L1,
  signal-within-window at L2.
- Seeds `[Proposal]`: ban global RNG in gameplay logic
  (`randi/randf/*_range/pick_random/shuffle`) via grep gate; cosmetic
  VFX/audio only, prefer fixed-seed particles. Systems take a
  `RandomNumberGenerator` parameter (production: save/world seed; tests:
  fixed seed). L3 bootstrap pins global `seed(...)`. Save stores RNG
  `state` where continuation must match; golden test proves
  save→load→next-10-rolls identical.

### 5.4 Golden / snapshot tests

- `[Sourced]` pattern: serialize to Dictionary → canonical JSON vs golden;
  intentional change = regenerate + commit; never hand-edit golden bytes.
- Applications `[Proposal]`: **save golden** (fixed seed + scripted actions
  → canonical JSON: sorted keys, floats fixed precision, no timestamps/
  UIDs/absolute paths) + round-trip property + one migration fixture per
  shipped save version kept forever; **dialogue golden** (scripted +
  seeded-random walks recording line/speaker/choices/variables — catches
  broken links, missing loc keys, unreachable lines without rendering);
  **quest/world golden** at L3 checkpoints.
- Rules: goldens are reviewed diffs. Regeneration is an explicit command
  (`verify --update-goldens`) printing a diff summary; a test run never
  rewrites its own golden. Golden change commit message names why (canon
  / schema / balance).

### 5.5 Naming, fixtures, flakes, coverage

- `[Sourced]` `test_<thing>.gd`, `test_<behaviour>()`, arrange-act-assert,
  free what you create (orphans can fail runs), fresh setup, no shared
  state, parameterized data, `_`-prefixed helpers undiscovered.
- `[Proposal]` Layout: `tests/gdscript/{unit,scene,fixtures,goldens,
  quarantine}/`; method name = scenario + expectation
  (`test_ultimate_self_damage_never_kills_below_one_hp`). Fixtures are
  **factories** (`make_*()` fresh objects, seeded RNG param), never shared
  mutable instances; autoload state reset in `after_each`, resets listed.
  Canon numbers/IDs loaded from production data, never copy-pasted
  constants; intentional number pins named as balance pins. New orphans =
  failures (Autowork detects leaks).
- Flakes `[Sourced]`: causes are shared state, unseeded RNG, frame timing,
  physics, wall-clock. Quarantine, don't auto-retry — retry hides
  regressions. `[Proposal]` policy: zero-retry default (re-run to green
  without change = recorded flake incident, not a pass); flake = bug with
  owner + expiry ≤7 days in `quarantine/` with header (date, symptom,
  suspected cause, expiry), still run non-blocking; quarantine >3 or any
  expired blocks milestone; reproduce first (single test 20×, once under
  load) — deterministic failure is never quarantined; fix-or-delete at
  expiry (deletion lowers count floor visibly, same commit, with reason);
  quarantine count+age in every digest.
- Coverage `[Sourced]`: no usable coverage for Blazium+Autowork (GdUnit4
  Coverage needs a patched Godot matching minor exactly — won't match a
  Blazium fork; don't try). `[Proposal]` Substitute: risk-based checklist
  mapping (every system has named L1/L2 tests or explicit NOT RUN note),
  **mutation spot-checks** per milestone (break a rule, confirm a test
  goes red — catches decorative/agent-gamed tests), assert-density trend
  (6,110/215 ≈ 28 currently). Never a coverage-% gate: fabricated precision.

### 5.6 Screenshot / visual regression

- `[Sourced]` Deterministic capture needs controlled camera/resolution/
  seed/animation-time; compare with per-pixel tolerance + change-ratio
  threshold; emit diff images; Xvfb for GPU-less Linux; baselines captured
  in the same environment that compares them. "After 3 seconds" captures
  are not reproducible; Movie Maker (`--fixed-fps 30 --write-movie …
  --quit-after 61`, compare frame 60) gave 0.00% diff on identical runs.
  Under `--headless` a screenshot step must error explicitly, never blank.
- `[Proposal]` Small suite (10–25 rigs): named camera anchors (Briarford
  plaza, sanctuary, combat arena, each UI screen at phone aspects), fixed
  resolution/seed/time-of-day/weather, posed/paused animation, fixed-seed
  or off particles. Capture via `--fixed-fps` + `--write-movie` frame-N,
  else Xvfb with frame-counted settle. Start tolerance: channel delta >10
  = changed pixel, fail >1–2% changed (UI stricter). Baselines in repo
  from VM/Xvfb stack only — device screenshots are never baselines.
  Baseline update = explicit command + reviewed diff; an agent must look
  at the diff. Internal only; sent to Neonyne only on ask (master
  directive). Catches "scene broke/material missing/UI overlapped", not
  art quality (independent QC + Neonyne identity verdicts).

---

## 6. Headless checks and local-first CI

### 6.1 Command facts

- `[Sourced]` `--headless` = headless display + Dummy audio. Unknown args
  silently ignored. `--export-debug/-pack/-patch` imply `--import`;
  **`--export-release` does not**. Preset name must match
  `export_presets.cfg`. `-s` scripts inherit `SceneTree`/`MainLoop`.
  User args after `--` via `OS.get_cmdline_user_args()`. Import first on
  fresh checkout (`.godot/` cache, UIDs/class_names). Export needs
  templates matching exact engine version + pre-existing output folder.
  Grep output for `ERROR:`/`SCRIPT ERROR:` — some failures exit 0.
  https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html
- `[Sourced]` Two-check trap: import pass resolves autoloads/class_names
  but only sees loaded scripts; `--check-only` sees exactly named files.
  Neither substitutes for the other; `load()` can return a non-null
  placeholder for a failed script — the log line is the signal.

```bash
blazium --version                                    # record in every report
blazium --headless --path . --import                 # fresh checkout / asset+class_name changes
blazium --headless --path . --check-only --script res://scripts/<file>.gd
blazium --headless --path . --quit-after 300         # main-scene smoke
gdlint scripts/ tests/ && gdformat --check scripts/ tests/
mkdir -p build/android
blazium --headless --path . --export-pack "Android" build/android/eclipsia.pck
blazium --headless --main-pack build/android/eclipsia.pck --quit-after 300
blazium --headless --path . --export-release "Android" build/android/eclipsia.apk  # import first!
xvfb-run -a blazium --path . --resolution 1280x720 --fixed-fps 30 \
  --write-movie build/visual/<rig>/f.png --quit-after 61
```

`[Verify]` flag parity on Blazium 0.9.149. Pack-smoke catches files the
preset filters excluded and illegal `res://` writes. Android gates:
preset audit (package `com.eclipsia.game`, arch, SDK, permissions vs
allowlist), APK size budget + delta; export success ≠ device proof.

### 6.2 `tools/verify.sh` — the gate `[Proposal]`

One entry point, identical locally and (only at approved milestone push)
in GitHub Actions; YAML contains no logic. Hooks are convenience, never
the gate (`--no-verify` exists). No `act`/Docker requirement — the VM is
the build machine while GitHub is mirror-only.

```
tools/verify.sh            # set -euo pipefail; each stage timed, PASS/FAIL + counts
  0 env        blazium --version, gdtoolkit versions, git status report
  1 static     gdlint, gdformat --check (if adopted), banned-pattern greps, audits
  2 import     --headless --import                      (+ log grep)
  3 parse      --check-only EVERY .gd in scripts/+tests/ (+ log grep)
  4 unit/scene Autowork headless, JUnit+JSON            (count floors)
  5 playthrough scripts/autotest.gd headless            (checks ≥ floor)
  6 goldens    save/dialogue/quest diff                (no auto-update)
  7 smoke+pack --quit-after 300; --export-pack; --main-pack smoke
  8 milestone  --export-release Android APK + size/preset audit
tools/verify.sh --fast            # static + parse + filtered Autowork (agent inner loop)
tools/verify.sh --visual          # Xvfb screenshot suite
tools/verify.sh --update-goldens  # explicit only, prints diffs
```

- **Count floors:** last-known-good counts (Autowork tests/asserts,
  playthrough checks) checked in; fewer than floor = FAIL even if all
  pass. Floors move up only, in the commit that adds tests.
- **Log discipline:** stages tee to `build/logs/<stage>.log`; grep
  `SCRIPT ERROR:|Parse Error|ERROR:|WARNING:` minus a reviewed allowlist;
  unexpected lines fail. Positive proof each flag worked (JUnit exists,
  count > 0).
- **Timeouts everywhere** (`timeout <n>`, stdin `< /dev/null`): a hung test
  is a FAIL with log tail, not a stuck studio.
- **Static audits** agents break: every `res://` path in
  `.tscn/.tres/.gd` exists; signal connections valid; localization keys
  exist; no placeholder-named assets in production dirs; banned patterns
  (global RNG in logic, debug `print(` in production, TODO without ticket).
  `@warning_ignore` count tracked; growth without review note fails.
- **Clean-room:** weekly/milestone verify from fresh worktree/clone with
  no `.godot/` cache — the state GitHub would see.
- **Digest:** engine version, stage PASS/FAIL/NOT RUN, counts, goldens
  changed?, APK size, log paths. NOT RUN is first-class, never omitted.

### 6.3 Proof ladder (report the highest rung reached)

| Rung | Proof |
|---|---|
| P0 | Parses + lints + warnings clean |
| P1 | Imports; all scenes/resources load; reference audit |
| P2 | Unit rules correct (Autowork L1, counts ≥ floor) |
| P3 | Systems wire in-tree (L2 signals/timers/physics outcomes) |
| P4 | Assembled game plays scripted route (L3 + goldens) |
| P5 | Packed/exported content runs (pack smoke; APK + preset/size audit) |
| P6 | Looks right in real renderer (Xvfb captures + visual regression) |
| P7 | Runs on target device (launch/touch/FPS/save) — **Neonyne device gate** |
| P8 | Feels right / chapter ready — human playtest + independent QC |

Anti-gaming: maker never sole test author without reviewer checking test
quality; tests must fail when the feature is stubbed (spot-check); count
floors prevent silent deletion; goldens/baselines never auto-update in
default verify; "tests pass" claims include counts + engine version + log
path. Headless import is not rendering proof; desktop/Xvfb is not device
proof.

---

## 7. Code optimization (CPU/script only; art/asset budgets in 04/08/22)

### 7.1 First principles and frame budget

- `[Sourced]` Measure first, optimize the bottleneck, re-measure, repeat.
  "Always use profiling and timing to guide your efforts"; optimizations
  backfire; relative performance varies by hardware, especially mobile —
  measure on more than one device. If CPU is 9 ms and GPU 50 ms, cutting
  CPU to 1 ms changes nothing: classify every slow scene script-bound /
  physics-bound / nav+animation-bound / render-CPU-bound / GPU-bound /
  spike-bound before touching code.
  https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html
- `[Sourced]` Premature optimization ≠ performant design: early
  algorithm/data-structure choices matter more than later micro-polish;
  modern CPUs are memory-bandwidth/cache limited — local, linear data
  access wins. Every node costs: `_process`/`_physics_process` propagate
  through the tree; fewer, fatter nodes often beat many small ones;
  `remove_child()` detach can beat hide/pause; Server APIs bypass the
  SceneTree. Built-in engine functions run at C++ speed regardless of
  scripting language.
  https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html
- `[Proposal]` 60 FPS frame = 16.67 ms. Starting CPU sub-budgets, worst
  combat view, **p95 not average**, validate on POCO X6 Pro *and* a weaker
  mid-range phone: main-thread CPU ≤11 ms; `_physics_process` script
  ≤3.0 ms; `_process` script ≤2.0 ms; physics sim ≤3.0 ms; nav+animation
  ≤1.5 ms; render submission consistent with ≤120 draw calls (29);
  ≥2 ms unallocated headroom (driver/OS/thermal). Exceeding a sub-budget
  needs a ticket with profiler evidence, not a vibe. 120 FPS is a gated
  Performance mode (29), never the design target that code is tuned to.

### 7.2 GDScript hot-path rules

- **Typing** (§2.1): typed opcodes; cast once at boundaries; no Variant
  leaking into loops.
- **Zero-allocation hot loops** `[Proposal]`: banned per-tick unless
  profiler-justified — `Array`/`Dictionary` literals, string
  concat/format/`str()`, `get_children()`, `get_nodes_in_group()` (fresh
  array per call), `duplicate()`, `slice()`, `filter()`/`map()` lambdas,
  `Callable.bind()` churn, `create_timer()`, `load()`, `instantiate()`,
  `queue_free()` churn, `print()`. `[Sourced]` allocation is a named
  source of OS-level spikes outside the profiler's view — churn shows as
  intermittent hitches, not steady low FPS. Reuse scratch storage:
  preallocated typed arrays cleared/refilled, reused query-parameter
  objects, shared results arrays. Hoist loop invariants (player position,
  camera forward, delta products, squared ranges, inverses).
- **Hidden allocations** `[Proposal]`: array literals as call arguments,
  dictionary literals returned from helpers, `intersect_ray()` Dictionary
  per query, `intersect_shape()` array-of-dictionaries — budget queries
  partly for result allocation. `for i in n` over `range()` in tight loops.
- **Strings/IDs** `[Sourced]`: `StringName` compare is interned-identity,
  much faster than `String` content compare. `[Proposal]` Hot identifiers
  are enums/ints (state, damage type, faction, ability) or `StringName`;
  `String` only for UI/save/debug, built on change. HUD updates on value
  change via signal, never `label.text = str(hp)` per frame.
- **Collections** `[Sourced]`: packed arrays iterate/modify faster and use
  less memory than typed arrays; typed beat untyped. `[Proposal]` Hot
  numeric fields (cooldowns, HP, speeds, shard states) in
  `PackedFloat32Array`/`PackedInt32Array`/`PackedVector3Array` or typed
  arrays; flat 1D over nested; `for x in arr` over index access;
  push/pop/swap-remove at the back. Dictionary for sparse id→entity
  lookup with int/StringName keys; never iterate to search per tick;
  cache repeated reads in locals; structure-of-arrays for per-tick fields.
- **Algorithm before micro** `[Proposal]`: "every enemy checks every
  enemy" O(n²) banned beyond tiny counts — spatial hash grid, Area3D
  overlap sets, distance-tier lists from a manager.
  `distance_squared_to()` vs squared thresholds; no per-entity
  `sqrt`/`normalized()`/trig that can be computed once and shared.
- **Calls/lookups** `[Sourced/Proposal]`: cache `get_node()`/`$`; no `$`,
  `%UniqueName`, `get_node/get_parent/get_tree/get_world_3d` inside
  `_process`/`_physics_process`/loops (`%` is still a lookup); cache
  autoload refs per system. Typed calls are faster, not free: one manager
  ticking a typed array beats N nodes × `_physics_process` + signal hops;
  don't split a per-entity tick into six tiny virtual calls across six
  component nodes — but don't inline cold code into monsters either.
  Setters/getters with logic, `get()/set()/call()/call_group()` with
  string names = dynamic dispatch, banned in hot loops (`call_group` also
  silently skips missing methods, hiding typos).

### 7.3 Signals, groups, scheduling, logic LOD

- `[Sourced]` Godot is designed for signal handling over polling; Area3D
  docs: "consider using signals instead" of polling overlaps.
  `[Proposal]` Rare/state-change events (died, entered, HP changed, quest
  updated) = signals connected once. Continuous per-tick state (position,
  cooldown) = direct field read by owning manager — a signal 60×/s to many
  listeners is polling with dispatch cost. Never connect/disconnect per
  frame; never per-entity-per-tick signals to the bus. Deferred-call
  storms just move the spike; count them in review.
- Groups `[Proposal]`: registration/discovery at spawn/save/rare
  broadcast only. Managers keep registries (`Array[Enemy]`,
  register/unregister on tree enter/exit). `get_first_node_in_group(
  "player")` per enemy per tick = review failure; cache the player ref.
- Idle vs physics `[Sourced]`: `_physics_process` fixed tick,
  `_process` per rendered frame; with interpolation, gameplay logic in
  physics, interpolated transforms written only there,
  `reset_physics_interpolation()` on teleport/spawn. `[Proposal]` Split:
  movement/combat/AI/hit/cooldowns → physics (60 TPS); camera read-only
  smoothing/UI/VFX/shard visual orbit → `_process`, never writing a
  physics body transform there. Nothing in both callbacks.
- Logic LOD `[Sourced/Proposal]`: `VisibleOnScreenEnabler3D` toggles
  subtree `process_mode` by screen visibility (heuristic, ignores
  occlusion). Tiers by distance+relevance with hysteresis: **Full**
  (near/on-screen) every tick; **Reduced** (near off-screen) AI/perception
  10–20 Hz staggered, animation half-rate; **Dormant** (far) process +
  physics off, AnimationTree manual/paused, Area monitoring off, nav
  avoidance off, wake by enabler/area/manager low-frequency check.
  Whole-subtree off = `PROCESS_MODE_DISABLED`; detach streamed-out chunks
  rather than hiding. Visibility ≠ relevance: off-screen enemy mid-combat
  stays Full; visible idle townsfolk can be Reduced. Dormant means
  processing **disabled**, not early-returning every tick.
- Staggering `[Proposal]`: `(tick + index) % 6 == 0` → 10 Hz at 60 TPS.
  Perception/repath/target-scan/LOS staggered by default; only movement
  integration + hit resolution every tick for active combatants.
- Timers vs accumulators `[Proposal]`: `Timer` node fine for a handful of
  readable events; hundreds of cooldowns = manager with packed
  remaining-times or next-fire tick stamps vs global tick counter, updated
  inside an already-running `_physics_process`. `create_timer()` allocates
  per use — banned per projectile/hit. Combat timing = physics-tick
  accumulators (deterministic with buffer), not idle timers.

### 7.4 Physics queries, Area3D, navigation, AnimationTree (code costs)

- Queries `[Sourced]`: direct space state only safe in
  `_physics_process`; `RayCast3D` returns every physics frame,
  `force_raycast_update()` for immediate; `max_results` limits
  `intersect_shape` cost. `[Proposal]` Budget per tick (validate):
  ≤8 raycasts + ≤4 shape queries in normal combat, hard review above.
  Narrowest mask, `collide_with_areas=false` unless areas are the target,
  reused exclude-RID array + parameter object (mutate origin/direction
  only), smallest `max_results` (often 1–4, not default 32). LOS staggered
  5–10 Hz, early-out by squared distance + facing dot before casting.
  Prefer Area3D overlap sets over repeated shape queries; one
  manager-owned query loop over a `RayCast3D` per enemy (enabled raycast
  nodes cost per tick whether read or not — disable unused).
  Layer/mask breadth is a review item: "collides with everything" banned.
- Area3D `[Sourced]`: `monitoring`/`monitorable` both default true;
  overlap lists update once per physics step — use signals.
  `[Proposal]` Detector (hitbox/aggro): `monitorable=false`. Target
  (hurtbox): `monitoring=false`. Both off when pooled/dormant (shape
  disabled deferred, outside physics callbacks). Maintain typed sets from
  `body_entered/exited`; never poll `get_overlapping_bodies()` per tick.
  No town-sized always-on areas. Shard hits: one area per active
  form/attack enabled only in active frames, not one per shard always on.
- Navigation `[Sourced]`: lower `neighbor_distance` (default 50) and
  `max_neighbors` (default 10) cut avoidance cost; avoidance off by
  default; NavigationServer syncs at physics-frame end, threadpool
  avoidance; `Performance.TIME_NAVIGATION_PROCESS` monitor exists.
  `[Proposal]` Iso view is small: `neighbor_distance` 6–10 m,
  `max_neighbors` 4–6 starting values. Avoidance only combat-active;
  townsfolk/dormant off. Repath on target-cell change or staggered 2–5 Hz,
  never unconditionally per tick; `get_next_path_position()` once per
  tick per active agent. Flow-field/shared-path only if profiler demands.
- AnimationTree `[Sourced]`: `AnimationMixer.callback_mode_process` =
  PHYSICS / IDLE (default) / MANUAL (`advance(delta)`).
  `[Proposal]` Elyra + combat enemies PHYSICS; distant NPCs MANUAL
  half/quarter-rate accumulated delta or paused dormant. Cache playback
  object once; no `"parameters/…"` string building or string `set()` per
  tick; blend parameters set only on change beyond epsilon. Blend-tree
  node count is a budget item; near-always-zero one-shot/additive layers
  disabled, not blended at zero. Method-call tracks are code: no
  allocations inside them.

### 7.5 Pooling, MultiMesh, threading, loading

- Pooling `[Proposal]` (threshold lore is one team's rule of thumb — set
  the list by measurement): pool shard projectiles/trails, hit VFX,
  damage numbers, enemy projectiles, audio one-shots, wave enemies.
  Don't pool doors/bosses/pickups/UI. Contract: prewarm at loading
  (spread frames if prewarm spikes), fixed capacity + logged overflow,
  explicit `reset()/spawn(...)` (never rely on `_ready`, runs once); on
  return: `process_mode` disabled, invisible, shape disabled deferred,
  Area monitoring/monitorable off, timers/tweens killed, per-use signals
  disconnected. Pooled-but-processing is the classic fake pool — audit
  with object monitors. Stale-state reset bugs are the real cost.
- MultiMesh `[Sourced]`: thousands of instances, one draw call; **no
  per-instance frustum culling** (split into spatial chunks);
  `visible_instance_count`; `RenderingServer.multimesh_set_buffer()` sets
  a whole buffer in one call. `[Proposal]` Format set before
  `instance_count`; allocate max once, vary visible count; static scatter
  written once at chunk load; dynamic instances update changed indices or
  rebuild packed buffer once per tick; per-instance data in parallel
  packed arrays, not dictionaries; shader `INSTANCE_CUSTOM` animation
  (wind/pulse) over CPU transform writes. Needs collision/signals/script
  → not a MultiMesh candidate.
- Threading `[Sourced]`: `WorkerThreadPool` workers allocated at startup;
  every task waited on or resources leak; non-expensive tasks can lose.
  Scene tree is not thread-safe. `[Proposal]` Thread pure-data work only
  (scatter generation, save serialization, path precompute, procedural
  placement) with packed in/out; never nodes/physics/rendering from
  workers; apply results on main thread in budgeted slices. Job <~0.5 ms
  single-threaded → threading loses; measure both ways.
- Loading `[Sourced/Proposal]`: `load()` blocks; threaded request + poll
  status; `load_threaded_get` blocks if unfinished; `use_sub_threads`
  faster but may slow main thread. Request early (heading prediction),
  poll in one manager, never get without LOADED, cap concurrency, budget
  main-thread instantiation separately — threaded loading removes
  IO/decode stalls, not `instantiate/add_child/_ready` cost. Spread chunk
  activation; prewarm pools/shaders at load screens, not first combat.

### 7.6 Profiling workflow (enforceable)

1. **Fixed test scenes:** (a) Briarford plaza worst view, (b) combat arena
   max design enemies + all shard forms + VFX, (c) streaming traversal
   route. Fixed seed/camera path/recorded input; enemy count stated in
   every report. No profile = no optimization claim.
2. `[Sourced]` **Tools:** Debugger Profiler (per-function self/inclusive,
   call counts; itself expensive, off by default), Visual Profiler
   (render CPU/GPU only — excludes scripting/physics), Monitors (FPS,
   process/physics/navigation time, draw calls, memory, objects). Some
   monitors read 0 in release or lag ~1 s — know which numbers are real
   in which build.
3. **Device truth:** desktop/editor finds hotspots, never ship claims.
   Exported build on POCO X6 Pro; weaker mid-range check before milestone
   sign-off. Uncapped to see headroom, then capped 60 for ≥10-min thermal
   soak; sustained p95 after heat soak is the number that matters.
   (30-min soak acceptance per 29.)
4. `[Sourced]` Custom monitors via
   `Performance.add_custom_monitor("game/enemies", callable)` (~1×/s
   editor poll). `[Proposal]` Register: active enemies, pooled in use,
   raycasts/tick, shape queries/tick, repaths/tick, deferred calls/tick,
   script ms by system. Ungraphed = silently regressing.
5. **Reading:** sort by self-time, then call count (cheap ×10,000 =
   expensive). Split idle/physics/navigation/render before optimizing.
   Binary-search by disabling systems when attribution is muddy.
6. **Before/after:** same scene/seed/device/build/thermal state; report
   p50/p95/p99/worst frame + specific system ms. "FPS went up" is not
   evidence. Keep only if p95 improves or spikes drop without
   correctness/readability loss; revert neutral complexity.
7. **Micro-benchmarks** `[Sourced]`: `Time.get_ticks_usec()`, 1,000+ runs,
   beware cache warmth. Headless (`--headless --script`, SceneTree script)
   for pure logic only (damage calc, spatial hash, AI decision, save
   serialization): warmup, median of ≥7 runs, checksum printed so work
   can't be optimized away, Blazium version + machine logged, >10% median
   regression flagged. Headless says nothing about GPU/draw submission/
   frame pacing — never present as device performance.

### 7.7 Premature-optimization traps (banned without profiler evidence)

- C#/GDExtension rewrite, ECS, Server-API-everywhere before a profile
  shows script/SceneTree dominating.
- Pooling everything; threading small jobs; caching everything (stale
  refs); string micro-tricks in cold code (menus, quest setup).
- Optimizing average FPS while ignoring p99 spikes; optimizing the
  editor build.
- Feel-breaking half-rates: physics TPS below 60, staggered hit
  detection, delayed input. Savings come from doing less per tick, not
  fewer ticks.
- Copying blog budget numbers (draw calls, pool thresholds, typing
  percentages) as facts — starting hypotheses for device tests only.

---

## 8. Checklists

### 8.1 New code / ticket review

- [ ] Owner scene, signal tier, data definitions, dependency direction named
- [ ] Fully typed; warnings clean; `@warning_ignore` justified + counted
- [ ] Rules in tree-free classes; Node is adapter; RNG/clock injected
- [ ] Signals up/calls down; no sibling refs, no `get_parent` chains, no `/root/`
- [ ] No new global (autoload/group/layer/bus signal/`class_name`) without justification
- [ ] Definitions read-only; runtime state separate; `validate()` updated
- [ ] Canon enforcement owner + test present (§4.9 map)
- [ ] Tests by layer added; count floors raised in same commit; goldens reviewed
- [ ] `verify.sh` (or `--fast` + full before done) PASS with counts + log path
- [ ] Independent reviewer (maker never self-QC); proof rung stated, NOT RUN named

### 8.2 Hot-loop review

- [ ] All vars/params/returns/loop vars typed; no Variant in the loop
- [ ] Zero `$`/`get_node`/group/tree queries; references cached + typed
- [ ] Zero allocations (arrays/dicts/strings/lambdas/timers/query results over budget)
- [ ] Loop invariants hoisted; squared-distance compares; shared trig
- [ ] Typed/packed arrays, linear iteration, swap-remove at back
- [ ] Call count sane; no string `call/get/set`; no six virtual hops/entity
- [ ] Signals for state changes only; continuous state read directly
- [ ] Work staggered/tiered; dormant = processing disabled
- [ ] Queries budgeted, masks narrow, params reused, physics-tick only
- [ ] Areas monitoring/monitorable minimal; overlap sets signal-maintained
- [ ] Nav avoidance/repath + AnimationTree rate match tier
- [ ] Spawns pooled or justified; returns fully disabled + reset
- [ ] Profile attached: self-time, calls, p95 frame, device + build named

### 8.3 Anti-patterns (instant review flags)

God-object `Global.gd` autoload · bus-for-everything · UI reading enemy
nodes · animation-timed damage · shared `.tres` mutation · await-chain
combat states · lambda capturing perishable node · `get_nodes_in_group`
per frame · town-sized always-on Area · `create_timer` per hit ·
unbounded await in tests · retry-to-green · golden auto-update ·
exit-code-only proof · optimization without profile · desktop FPS quoted
as device proof.

## 9. Open verifications before freeze

1. Blazium 0.9.149 parity: typed dictionaries, warning names/defaults
   (canary script per warning), `@export_tool_button`, `--check-only` /
   `--import` / `--export-pack` / `--main-pack` / `--fixed-fps` /
   `--write-movie`, AnimationMixer/NavigationAgent3D/Area3D/MultiMesh APIs.
2. Autowork CLI: exact run-all/config/filter flags, exit codes for
   fail vs zero-tests vs pending (assume exit-0-on-zero until disproven).
3. Fix-up cost of §2.7 warnings across the current 87 files; pin gdtoolkit
   version and test against Blazium syntax actually used (traits/structs
   may break its parser — engine wins).
4. Input simulation under Xvfb via Autowork/harness: which touch/action
   paths drive headless, which stay device-only (P7).
5. Physics determinism spot-check on VM: same L2 physics test 20×,
   insertion-order sensitivity in streaming spawn code.
6. All numeric budgets (frame sub-budgets, query counts, cell size, nav
   values, screenshot tolerance) validated on POCO + weaker device.

## 10. Sources

Godot official: static typing, style guide, warning system, scene
organization, autoloads vs regular nodes, singletons, resources, groups,
physics introduction/interpolation, background loading, project
organization, scripting languages, command line tutorial, general + CPU
optimization, profiler/debugger panel, Performance + custom monitors,
AnimationMixer, NavigationAgent3D/NavigationServer, Area3D,
PhysicsDirectSpaceState3D, WorkerThreadPool/multiple threads, MultiMesh,
Engine (time_scale/ticks) — docs.godotengine.org (URLs inline above).
Blazium: Autowork class docs + announcement (docs.blazium.app,
blazium.app). gdtoolkit: github.com/Scony/godot-gdscript-toolkit.
Practitioner/secondary (labelled in research): Allen Pestaluky strict
typing, GDQuest GDScript optimization (3.2-era, principles only), GUT
command-line docs, GUT/GdUnit4 headless comparison + zero-test trap
(openredsoftware), determinism research (clarob/hyperdot), screenshot
regression + Movie Maker determinism (bugnet/linuxgpu), flaky-test
quarantine policy, golden/snapshot patterns. Exact percentages/thresholds
from secondary sources are hypotheses, not Eclipsia facts.
