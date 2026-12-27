# Coding skills selective merge (2026-12-26)

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

Own wording, gaps only. Existing rules win: `../blazium_android_game_builds/SKILL.md`
(.meta/GUID, FormerlySerializedAs, statics/domain reload, Awaitable
cancellation, Resource = config not runtime state),
`game_making_workflow` (immutable review freeze, UNVERIFIABLE,
mutation check, iteration budget), SKILL.md architecture checklist.
**No DI container, no router/install, no game building from this merge.**
Explicit constructor/field wiring and events/interfaces already in
SKILL.md are enough; a container needs its own tool-evaluation ticket.

## 1. Architecture review (clean-architecture + code-architecture)

Review the code that exists before judging it: find where this project
actually keeps pure rules, scene glue and data; do not impose a folder
template on a consistent codebase. A second competing style is a defect
even if the new style is "cleaner".

Layer test for every new/changed system — name the layer in the ticket:
- **Rules (pure GDScript, no scene tree):** combat math, cooldowns, scaling, quest/save
  logic. No `UnityEngine` types it does not need, no `Update`, no
  scene lookups; testable in Autowork without booting a scene, and
  values match design docs (drift between doc number and code number
  is a finding, not a tuning choice).
- **Presentation (nodes/scenes):** reads rules state, drives sprites/
  UI/audio/camera. It never mutates health, cooldowns or save data
  directly; it sends intents and renders results.
- **Data/infrastructure:** Resource (.tres)/JSON definitions, save
  files, PCK packs, InputMap actions. Definitions immutable at
  runtime; runtime state in plain GDScript objects keyed by stable IDs.

Findings checklist (severity + file/symbol, per workflow review form):
dependency direction (rules → presentation is a blocker), one
responsibility per component (input+health+VFX+camera in one method =
split), duplicated utility instead of extending the existing one,
public surface wider than needed (default private/internal/readonly/
sealed), pattern used without a named problem (State/Observer/Pool/
Command are tools, KISS wins; Service Locator and singletons need
justification because they hide dependencies and survive scene loads),
allocations/leaks on hot paths (closures, LINQ, string building,
event subscriptions never removed — see perf file), error handling
that swallows failures silently instead of surfacing them in QA logs.

Pattern restraint: pick the smallest structure that passes acceptance;
write "no pattern needed" explicitly when true. Assembly definitions
only when a boundary must be enforced (rules assembly with no engine
references is the one worth having); asmdef churn that breaks
references for purity is rejected.

## 2. Debugging discipline (uw-debugging, adapted)

Never jump to a fix. Four phases, recorded in the ticket/report:
1. **Evidence:** exact repro steps, build/revision, log excerpt,
   screenshot/video, save state. "Sometimes clips" is not evidence.
2. **Isolate:** smallest scene/route/input that still fails; bisect
   by disabling systems, not by editing five things at once. One
   uncertainty per test.
3. **Hypothesis:** one named cause + the observation that would
   prove it wrong, before changing code. Targeted, topic-tagged,
   conditional debug logging at decision points only (compiled out
   of release); no raw log spam left behind, no logs in per-frame
   hot paths.
4. **Fix + verify:** smallest change, rerun the repro, then the
   neighbouring routes/systems the fix could break. Every confirmed
   bug leaves a regression test or scripted scenario that fails
   before the fix and passes after (mutation-check it per workflow).

Spatial bugs (clipping, sorting, telegraphs, camera) get debug
visualisation — foot box, collision shapes, sort keys, camera bounds
drawn in a QA build — not guesswork from screenshots. A fix without
a repro that now passes is UNVERIFIABLE, never done.

## 3. Refactoring hazards (Blazium/GDScript-specific)

Blazium references live outside code: scenes (`.tscn`) point at scripts
and resources by path/UID, exported properties are stored by name in
scene files, and signal connections may be stored in the scene.
Headless parse/import clean proves almost nothing about wiring.

Before any refactor: map first, edit second — responsibilities,
`@export` fields, signal connections (code + scene-stored), scene/
resource usages, save-format fields. Characterization first: Autowork
tests or a scripted route capturing current behaviour, including
behaviour that looks wrong (flag it, do not silently "fix" it inside a
refactor).

Rules:
- Behaviour-preserving steps only; never mix refactor + behaviour
  change in one revision. Each step passes headless parse/import +
  Autowork alone; small checkpoint commits so a bad step reverts in
  one move.
- Renamed `@export` field → update every scene/resource storing it
  (grep `.tscn`/`.tres`) **and** verify values survived on real
  scenes, not just defaults. Snapshot key exported values before,
  compare after.
- Renamed/moved script → keep its `.uid` with it, run headless import
  (editor scan) before other scripts reference its `class_name`, then
  grep scenes for stale paths/UIDs.
- Renamed signal/method → grep scene-stored connections and string
  callers first; a connection wired by name breaks silently.
- Moving types between folders/autoloads → check every referencing
  scene, preload path and serialized type name in resources.
- Name the smell and the technique (long method → extract, feature
  envy → move, shotgun surgery → consolidate) in the ticket; vague
  "cleanup" tickets are rejected. Gardener role ranks, implementer
  executes, reviewer verifies behaviour unchanged.

## 4. Task-size architecture (scope-appropriate, adapted)

Size the architecture to the task in front of you, not to the
imagined finished game. Name the tier in the ticket; the tier sets a
complexity ceiling, and exceeding it needs evidence, not taste:

- **Spike/greybox:** throwaway, one file/scene, no layers, no tests
  beyond "did we learn the thing". Deleted or rewritten after.
- **Slice feature** (one chapter beat, one enemy, one screen):
  existing layers only, direct wiring, happy-path + one failure test.
  No new interface unless a second implementation already exists.
- **System** (combat, streaming, save): pure-rules core + presentation
  + data per §1, fixtures, stable IDs. This is Eclipsia's ceiling.
- **Platform** (engine migration, renderer change, DI container, new
  pipeline): never a side-effect of a feature ticket; own
  tool-evaluation ticket + Neonyne go.

Promotion rule: complexity is added when the simpler thing is
measured insufficient (profile, bug class, second real consumer),
and the ticket names that evidence. "We will need it in chapter 9"
buys a cheap seam (an ID, an interface at the boundary), not the
machinery. Smell check: infrastructure lines growing faster than
gameplay lines, a feature touching >3 modules, or a component
nobody can delete without breaking unrelated things — all mean the
tier was overshot; simplify before adding. Every new boundary
states its reason (different change rate, testability, streaming
unit); a boundary with no reason is removed.

## 5. GDScript anti-pattern checklist (run after every code edit)

Grep-able pass over changed files; each hit is fixed or carries a
one-line justification comment. Severity: blocker in hot paths, major
elsewhere.

- Scene-tree searches at runtime: `get_node` with long paths,
  `find_child`/`get_tree().get_nodes_in_group` in tick code outside
  one-time setup — wire `@onready`/exported references instead.
- String dispatch: `call("name")`, string-based `connect` where a
  typed signal exists, group-name checks as type checks — direct
  calls, signals, typed references.
- Hot-path lookups: `get_parent()` chains, autoload property walks,
  `get_viewport()` inside `_process`/`_physics_process` — cache in
  `_ready` or `@onready`.
- Per-frame allocation: new Arrays/Dictionaries/strings, lambdas
  capturing per tick, `str()` formatting in tick code (perf file owns
  the full list; this is the edit-time grep).
- Lifecycle leaks: signal connection without matching disconnect
  where lifetimes differ, `await` on a freed node with no validity
  check, timers/tweens started with no stop path on exit-tree.
- Order dependence: reading another node's state in `_ready` before
  it initialised; shared mutable data touched in `_init`/`_ready`
  without a named owner. Missing null-check where code assumes a
  sibling node exists.
- Untyped hot code: missing static types on tick-path variables,
  parameters and returns (project convention: typed everywhere).
- Mutating through a read-only view: caching a Resource meant as
  read-only then writing through it — the layer test (§1) in
  miniature.

## 6. The `_process` tax (per-frame callback budget)

Every node with `_process`/`_physics_process` enabled costs a callback
each frame/tick, even when the body is empty or early-returns. At
Eclipsia scale (≤6 live enemies, ≤3 telegraphs) this is noise; it
becomes real with hundreds of props, pickups, particles-as-nodes or
streamed scenery scripts. Rules:

- Delete empty/template `_process`/`_ready` on sight; an early-return
  poll (`if not rare_condition: return`) is an event waiting to
  happen — subscribe to a signal only while the condition can be
  true, or `set_process(false)` until needed.
- Count active per-frame callbacks in QA scenes; if script time shows
  in a device profile (Blazium profiler / Performance monitors),
  consolidate the numerous-and-dumb ones behind one manager tick
  (plain GDScript `tick(dt)` list, register/unregister on
  enter/exit tree) — only with profile evidence, never pre-emptively
  for a handful.
- Stagger non-critical work: AI perception, distant props and ambient
  checks tick in groups across frames or by distance, not all on the
  same frame; combat sim stays fixed 60 Hz, render interpolation
  never re-runs gameplay in `_process`.
- Off-screen/asleep means processing disabled or unregistered, not
  "`_process` that checks visibility every frame".

## Rejected

DI containers/frameworks, router/install/orchestration, studio/agent
rosters, GameDebug wrapper as mandatory generated code (topic-tagged
conditional logging idea only), MCP/editor-control requirements,
pattern catalogues as mandates, big-bang rewrites, refactor-as-
redesign, other engines. Coding merge 2 also rejects: DOTS/ECS or
renderer migration as a performance fix, hexagonal/CQRS/microservice
tiers for a single-player game, mandatory update-manager or
threading adoption without device profile evidence, upstream
scripts/installers.

## Paradigm per system, editor tooling, hot-path residuals (yuki001/final-gap/top-shortlist fold 2026-12-26)

- Name paradigm in one line before a new system ticket: data-driven
  tables for balance/content (enemies/skills/quests, validator-
  checked), plain domain objects for rules with invariants (combat
  state, save, economy transactions), prototype/component composition
  for presentation variety (props/VFX/ambience). Seam explicit
  data → domain → presentation; presentation never owns rules. Reject
  cargo-cult: DDD ceremony for a table, tables for stateful
  invariants, inheritance trees for visual variants.
- Editor tooling: `@tool` scripts and editor plugins stay out of the
  export; runtime code never depends on editor-only classes
  (`Engine.is_editor_hint()` guards one-offs). Any scene/resource-
  mutating tool goes through the editor undo system
  (`EditorUndoRedoManager`) and marks the scene dirty deliberately —
  no undo = bug. Headless CLI + files is the default route; editor
  MCP/remote surfaces stay off unless a ticket adopts them.
- Editor convenience checks are not the gate. Real validation
  (stable IDs unique, references resolved, canon/budget) is one
  shared validator with headless entry point failing the export on
  errors. Import settings idempotent + versioned (rule change bumps
  version, forces reimport). Shared tool state in committed
  resources/project settings, never editor-only preferences;
  headless path always (click-only = unusable).
- Hot-path GDScript: typed code, cached node refs, no string lookups,
  no per-tick lambdas/allocations in tick path.
