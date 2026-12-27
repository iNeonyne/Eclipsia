# Eclipsia — Technical Design (Blazium Engine + GDScript)

> **Master directive pointer (2026-12-27):** the canonical primary
> directive is `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript). Read it
> before Eclipsia work. Priorities (master §16): Foundation > Core
> gameplay > World construction > Chapter 1 > Polish. Validation is
> reported honestly as `PASS` / `FAIL` / `NOT RUN` / `BLOCKED`.
> Improvement system (master §10): `IMPROVEMENT_BACKLOG.md`,
> `IMPROVEMENT_LOG.md`, `RESEARCH_LIBRARY.md`, `TECHNICAL_DEBT.md`,
> `KNOWN_ISSUES.md` in `~/workspace/Eclipsia-Godot/docs/`.
> `~/workspace/ruinlight-design/gdd-canon.md` remains story/design
> truth and wins on story/design conflict (incl. canon §32
> shard-identity law over master §7 generalities).
>
> **Superseded where they conflict with the master directive**
> (labelled, not rewritten — lore/story content below is unchanged):
> Unity / stock-Godot as production engine or build route (history
> only; the `05_TECHNICAL_DESIGN_UNITY.md` filename is legacy);
> hourly/routine GitHub upload and any standing pre-approval to push
> (now: local source of truth, GitHub `iNeonyne/Eclipsia` milestone
> mirror only, explicit Neonyne approval for **every**
> push/PR/merge/release/APK upload/distribution, never force-push);
> screenshot cadence to Neonyne (now: internal capture/inspection in
> the real Blazium renderer is mandatory for visual work, screenshots
> sent to Neonyne **only when Neonyne asks**, never mock/PIL/concept
> substitutes); archive-instead-of-delete for non-needed material
> (now: delete non-needed, hash/reference-verified and reported;
> licence-provenance/canon-history records kept labelled historical;
> canon/unique source never deleted unless Neonyne names it);
> 256 PPU as a literal Unity setting (now: visual-density intent
> translated into Blazium texture resolution/sprite scale/camera
> zoom/pixel density); linear-with-branches structure (open world,
> canon §30). Standing gates unchanged: publish/send/spend,
> canon/identity, listening/device verdicts and resume-after-stop
> need Neonyne's explicit go; asset-final = independent QC, makers
> never self-QC; Chapter 1 fully made before later chapters.
> Master §4 lore-doc names are mapped to existing canon/handoff docs
> in the pointer table in the handoff `README.md` — do not create
> duplicate LORE/WORLD_HISTORY/etc. files.


> **Engine change (Neonyne, 2026-12-27; canon §34): production is
> Blazium Engine 0.9.149 + GDScript** (`~/workspace/Eclipsia-Godot`,
> legacy folder name), superseding the same-day Godot 4.8 decision
> (canon §33, history) and Unity + C# — Unity headless licence
> BLOCKED (batchmode exit 198, 0 entitlements) was the original
> blocker. Blazium is an MIT Godot fork on the Godot 4.8 line
> (latest stable 2026-12-26): no account, no royalty, `--headless`
> automation. `project.godot` opens unchanged; conversion to
> `project.blazium` is a toolchain step. Android export requires
> matching Blazium templates — **never Godot templates**. This file
> keeps its `05_TECHNICAL_DESIGN_UNITY.md` filename for link
> stability only; engine-specific instructions below are Blazium (§34); any
> remaining Unity/Godot-era wording is labelled **reference/history**
> and must not be cited as current technical truth. Gate 1A **0/2**,
> Chapter 1 **not ready**, proof re-earned in Blazium (not
> inherited), device proof **NOT RUN**.

**Status (2026-12-27):** Production engine is **Blazium Engine
0.9.149 + GDScript** (canon §34). Project:
`~/workspace/Eclipsia-Godot`; repo:
`iNeonyne/Eclipsia`. (Superseded 2026-12-26 wording: Unity + C#,
`~/workspace/ruinlight-demo`.) Camera is
**isometric dimetric for now**; the side camera is parked as a later authored
option outside demo/first-area scope — no side scenes, transitions, or
profile art in current work. Blazium integration/proof is owed and
**not yet POCO-proven** (Unity/Godot integration proof is history).
Publishing requires Neonyne's explicit go for that build. Building authorisation is live state — check Neonyne's latest
instruction and doc 06 STATE digest; this doc is design/acceptance
rules, not a build go-ahead, and resuming after a stop needs a fresh go.

> Unity/Godot note (canon §34): the Unity project,
> its C# code/scenes and Unity-only packages are now **reference /
> reusable-assets only**. They are not the production stack, must not
> gain new production work, and must not be cited as current
> technical truth. Design data, art and audio carry into Blazium; the
> engine decision itself is settled and is not reopened here.
> Godot-era project/proof is likewise history: re-earn in Blazium.

## Blazium engine contract (canon §34)

- **Pinned engine:** Blazium Engine **0.9.149** (MIT Godot fork, Godot
  4.8 line) + **GDScript only**; no C#/.NET, no addons, no experimental
  traits/structs/Luau, Blazium-only MCP/`remote_control`/ACP/Hub/store/
  analytics surface off — each needs a decision ticket. No account,
  licence or royalty; headless CLI + files is the proof route. Never
  enable `allow_eval`/Autowork E2E or bind an agent server to `0.0.0.0`.
- **Project detection:** `project.blazium` first, else `project.godot`
  containing `blazium/` ProjectSettings keys, else
  `.autoworkconfig.json`. Production project `~/workspace/Eclipsia-Godot`
  (legacy folder name; `project.godot` opens unchanged, conversion to
  `project.blazium` keeps a `.bak` and stock Godot then cannot find it).
  Read `config_version`/`config/features`, renderer (GL Compatibility),
  stretch/pixel settings, autoloads, input map, main scene and export
  presets before changing anything; preserve `.uid`/`.import` metadata,
  resource paths and signal connections; never hand-edit `.godot/` caches.
- **GDScript conventions:** static typing everywhere; `@export`/
  `@onready`; signals declared at top, `signal_name.connect(_method)`,
  `.emit()`, `await` not `yield()`; `CharacterBody2D` + `velocity` +
  `move_and_slide()` (no velocity argument); scene composition over deep
  inheritance; Resources (`.tres`) for data; Autoloads only for true
  singletons; nearest filtering, foot-Y sorting (`y_sort_enabled`/
  `z_index`), Control anchors + Theme, CanvasLayer HUD. After adding/
  renaming/deleting a `class_name`, run a headless import first.
- **Maps/sprites/audio native:** `TileMapLayer` + `TileSet` (isometric
  shape, terrains, physics/navigation/custom data, Y-sort) — Tiled is
  greybox/reference only, no importer plugins without a tool ticket.
  LibreSprite sheet PNG → `SpriteFrames`/`AnimatedSprite2D`,
  `AnimationPlayer` for timed/multi-track; music/ambience OGG Vorbis,
  short SFX WAV/QOA, buses/`AudioStreamInteractive` for adaptive audio.
  PNG source is re-encoded to `.ctex` on import (not shipped), so
  oxipng/pngquant do not shrink the APK; size levers are dimensions,
  atlas packing and import `compress/mode` (pixel art lossless+nearest).
- **Autowork tests:** `extends AutoworkTest`, `test_*.gd`, `test_*`
  methods, `.autoworkconfig.json` (`include_subdirectories` defaults
  false — set deliberately). Run `blazium --headless --path <project>
  --aw-dir=res://tests/gdscript`; read `user://autowork_results.json`;
  exit code = fail count; report pass/fail/pending + invoke path.
  `--aw-e2e*` is not the unit runner; `-s` wins over `--aw-*`; nested
  runs blocked; copy assertion names from the pinned build, never invent
  them; never ship Autowork in a release template.
- **Android export:** editor binary + **matching Blazium export
  templates for 0.9.149 only — never Godot/Redot templates**; record
  both versions per ticket, never migrate without a decision ticket.
  JDK 17 + Android SDK paths in editor settings; in-project Android
  build template via `--install-android-build-template` (reinstall
  after engine change, never hand-extract). Export
  `blazium --headless --path <project> --export-release "<preset>"
  <output.apk>` (preset name exact from `export_presets.cfg`;
  `--export-debug` test, `--export-pack` PCK-only), then read the
  output back (size, version code/name, `apksigner verify`). Package
  id `com.eclipsia.game`; debug signing never ships. Trap: 0.9.83–
  0.9.142 exports install then close on launch (fixed 0.9.149) — never
  ship from that range; update editor+templates, delete in-project
  `android/build`, re-export. Throwaway APK at milestone start and
  after any engine/preset/template/import change; freeze while
  exporting/testing and record the revision built from.
- **Proof ladder (never collapse rungs, no inherited pass):** STATIC
  (parse/`--check-only`, validators) → AUTOTEST (Autowork headless,
  results JSON) → IMPORTED (`--headless --import` exit 0, clean log) →
  RUNTIME (`--headless --quit-after N`, logs read) → BUILT (export
  exit 0 + read-back) → DEVICE (real phone, FPS/thermal); VISUAL
  captures alongside BUILT/DEVICE. Unity/stock-Godot results are
  history at every rung. NOT RUN ≠ PASS; headless ≠ Android.

## Canon authority and labels

`~/workspace/ruinlight-design/gdd-canon.md` remains source of truth on
conflict, followed by framework/roadmap. Label material **Confirmed**,
**Working-canon proposal** (§22, user-authorised 2026-12-25, revisable), or
**Unresolved** (§19). Assistant-proposed §20 material is not canon.
Technical systems must encode confirmed rules as validation, §22 content as
replaceable labelled data, and §19 gaps as neutral placeholders — never as
invented names, territories, politics, formulas, or lore answers in IDs/code.
Settled names are not gaps: the Exodus-ring capitals/settlements and the god
names (Q26) are data to use as-is; only what doc 07 lists as open (exact map
positions/route layouts, Exodus dates/leaders/route order, named wars, gods'
exact duties under Aevon and departure order/timing, any succession attempt)
stays neutral placeholder data.

## Target platform and input

- **Primary device:** POCO X6 Pro 5G (Android, 120 Hz panel). Judge feel,
  readability, and performance on this device — not in the Editor, not on an
  emulator, not cold.
- **Touch first:** virtual joystick (analog; walk/run bands, deadzone) plus
  on-screen buttons for basic attack, dash, three skills, ultimate, and
  interact. Touch targets ~64–84 dp, dash/basic largest, ultimate separated;
  left-handed mirror, size/opacity options.
- **Keyboard** is also supported for development/desktop play, through the
  same semantic actions as touch. Gameplay code consumes semantic actions
  only (`move`, `attack`, `skill_1..3`, `ultimate`, `dash`, `interact`,
  `pause`, …), never raw device state.
- **Safe area / punch-hole:** all HUD, dialogue, and touch controls respect
  the device safe area; nothing critical sits under the punch-hole camera or
  in gesture zones, and touch zones must never hide enemy telegraphs.
  Verify layout at the POCO's aspect ratio with the punch-hole present.

### Input binding audit

(Adapted in original wording from `gamedev-skills-review/repo` commit `2edd54a`
(Apache-2.0): `input-systems`.) Semantic actions only (above); the audit proves
the binding data:
- **Inventory:** list every action in the Blazium InputMap (`project.blazium`/`project.godot`); grep gameplay code
  for raw device reads — any outside debug tooling is a defect (unrebindable,
  single-device).
- **Bound on every route:** each gameplay action has touch + keyboard bindings;
  route-specific actions only via explicit allow-list. **No silent conflicts:**
  simultaneously-active actions never share a binding; menu-vs-gameplay sharing
  only if listed deliberate; exact matching (axis direction/modifiers) so
  opposite stick directions don't false-conflict.
- **Rebinding:** capture-next-input, conflict = reject or offer swap (never
  silent double-bind), reset-to-defaults, unbindable way back to pause/menu.
  Physical key positions (WASD stable on AZERTY/QWERTZ) with layout labels
  shown. Bindings persist as versioned settings, loaded before first play.
- **Analog:** radial deadzone (never per-axis — clips diagonals), rescaled past
  the edge; diagonals never faster; deadzone/curve/sensitivity are separate
  settings.
- **Buffer hygiene:** 200 ms buffer (locked) counts sim/game time (freezes in
  pause/hitstop), consume-on-fire (one press = one action), fixed priority dash
  > ultimate > skill > basic, cleared on death/pause/dialogue/scene change.
- **Prompts follow last-used device** (glyphs/tutorial swap without restart;
  mid-action switch never sticks/drops/double-fires). Audit is a repeatable
  failing check, not a one-off read.

## Frame model: 120 FPS render + 60 Hz combat simulation

- **Render target 120 FPS** (8.33 ms frame budget; aim 6–7 ms cold for
  thermal headroom). **Combat/world simulation ticks at a fixed 60 Hz**
  (dt 16.667 ms, normally every other rendered frame). Simulation alone
  decides hits, cooldowns, AI, gauges, and telegraph timers.
- **Interpolation:** presentation interpolates transforms, shard orbit, and
  VFX between the previous and current simulation states. Presentation never
  feeds back into combat outcomes.
- **Input buffering:** input is timestamped at touch/poll rate, buffered
  **200 ms (locked)**, and consumed on the next simulation tick, so buffering — not
  a faster tick — absorbs the ≤16.7 ms quantization. Buffer priority:
  dash > ultimate > skill > basic (combo-route skill first inside its
  window). A failed/unavailable action gives visible feedback, never silence.
- Same input script at 30/60/120 render FPS must produce the same damage and
  events; this is a testable requirement, not an aspiration.
- Menus/sanctuary/dialogue may cap at 60 FPS (static UI at 120 wastes heat);
  combat and exploration target 120.

## Camera follow (isometric dimetric)

(Adapted in original wording from `gamedev-skills-review/repo` commit `2edd54a` (Apache-2.0): `camera-systems`.) A follow rig, never parented to Elyra; no 3D orbit/first-person rig, side camera stays parked. Blazium `Camera2D` follow rig only (no Cinemachine/Confiner2D — Unity-era, history); bounds are the manual view clamp below:
- **Frame-rate-independent smoothing:** exponential `t = 1 - exp(-rate * dt)` (rate ≈5 floaty–12 snappy, POCO-tuned) or a critically damped equivalent (Unity `SmoothDamp` wording is history). Fixed per-frame `lerp(pos, target, 0.1)` is a bug — it smooths faster at 120 FPS than 30/60.
- **After movement, interpolated target:** update after movement following Elyra's interpolated presentation transform (60 Hz sim → 120 FPS render); raw sim transform or pre-movement update = one-frame lag/jitter. Integer scaling/nearest filtering/no shimmer at 256 PPU (new art) still apply.
- **Deadzone:** small box (≈32–64 px native starting point); focus moves only by overflow beyond the box per axis, ignoring joystick micro-corrections.
- **Eased look-ahead:** aim ≈40–120 px ahead of travel/aim, easing the offset itself over ≈0.2–0.4 s so direction flips never whip; never push telegraphs under touch zones.
- **Clamp the view, not the centre:** visible rectangle stays in authored bounds accounting for zoom/aspect (centre in `[min + halfView, max - halfView]`); centre instead on any axis where the area is smaller than the view.
- **Hard-cut respawn/fast travel/teleport:** snap camera and reset smoothing/look-ahead state — never slingshot across the map; only authored pans excepted.
- **Shake last:** additive offset after follow+deadzone+look-ahead+clamp, never written into the follow target. Magnitude/triggers/reduced-shake follow docs 03/07.
- **Verify:** same path at 30/60/120 render FPS → same trailing distance/screen position (within a few px); corners/edges at two rates; first frame after respawn/fast travel already framed.

## Dynamic quality and thermal ladder

If the frame budget is threatened, degrade presentation in this order —
fairness systems and the 60 Hz simulation never degrade:

1. Dynamic render scale in −0.05 steps (default dynamic ~0.75–0.85, floor
   ~0.65, ceiling 1.0). Render scale scales the game view; UI stays native.
2. Cosmetic VFX/particle caps and damage-number frequency.
3. Shadow resolution/distance, falling back to blob/contact shadows.
4. Post-processing/bloom (kept minimal regardless: cheap bloom/vignette
   only where a named effect proves need and budget survives).
5. VFX density tier and additive-glow count.
6. FPS cap by panel divisor (120Hz: 120→60→40; 90Hz: 90→45→30; 60Hz: 60→30; never 90 on a 120Hz panel) only as last-resort thermal protection or an
   explicit user battery setting; recover upward when cool. Log every
   ladder step change.

Never reduce: 60 Hz sim tick, input polling/timestamping/buffering,
interpolation, telegraph clarity/duration, enemy fairness windows, or
hit-feedback minimums. If 120 FPS cannot be sustained after a 15–20 minute
thermal soak in representative combat, that is a gate failure to fix
(resolution/VFX/overdraw), not a silent retarget.

Budgets to prove by profiling: combat tick ≤2.5 ms typical (≤3.5 ms p95);
main-thread render+UI ≤4 ms typical; draw calls ≤100 preferred / ≤120 hard
in combat; ≤6 normal live enemies (plus boss/adds caps); particles ≤300
normal / ≤500 absolute ultimate-boss peak; telegraph fill ≤25% of screen; ~0 B/frame
steady-state GC allocation in combat — allocation spikes are bugs. Overdraw
is the main GPU risk: opaque/alpha-clipped pixel sprites, small hard sparks,
capped glow area, no large soft transparent stacks.

## Pixel-art rendering and sorting

- **New world-space production art is pure 2D at 256 PPU** (standard 2×1 ground diamond 512×256 px; Art Bible §6). Existing 48/128 PPU assets (incl. the legacy hero ~48×72 px in a 96×128 px cell and HD props) are legacy migration inputs only — no new 48/128 production tiers, never blindly upscale; pivot = foot centre from metadata. All final source art is authored directly in 2D; no 3D renders or 3D-to-sprite pipeline. Import policy is centralised: **point
  (nearest-neighbour) filtering, no compression** on pixel sprites, integer
  scaling, no arbitrary bitmap rotation. Verify identity colours and
  render-scale shimmer on device per character.
- Binary alpha for sprites; contact shadows are separate elements. Atlases
  by co-use (hero, enemies per region, boss, world per region, UI, VFX,
  portraits), page ≤2048×2048, padding ≥4 px.
- Isometric sorting via Blazium canvas layers/`z_index`/Y-sort with explicit depth
  bands: background → ground → ground decals (contact shadows, telegraphs)
  → low props → Y-sorted actors/props (multi-part actor under one sortable
  root) → high props → VFX → world UI labels → screen UI. Telegraphs sit
  above the floor and are never hidden under player VFX. Foreground
  occluders fade; south walls stay low/cutaway. A debug sorting visualiser
  is mandatory tooling, and sorting is verified on device.
- Facing is quantized to 16 directions (22.5° steps, hysteresis against
  boundary flicker), separate from the continuous movement/aim vector.

## Architecture principles

- Separate presentation, gameplay rules, narrative content, and world data.
  Small components over one monolithic manager; no story text in combat
  code, no chapter logic in generic systems.
- Data-driven definitions (Blazium Resources `.tres` and/or validated
  JSON → typed GDScript) with stable string IDs for elements, skills (fixed element, crystal
  form, cooldown, hit profile, unlock), enemies (stats, level band,
  weaknesses/resistances, analysis threshold, spawns), rare variants,
  regions/settlements/dungeons, chapters/quests/dialogue, skill-tree nodes,
  and combo routes. Validation fails the build on missing references or
  canon violations (e.g. a skill whose element can change, a fourth skill
  slot, merged resources).
- GDScript signals/typed interfaces at module boundaries. Hot combat code is
  allocation-free in steady state: pool everything spawned in combat
  (shards, forms, sparks, telegraphs, damage numbers, pickups, enemies,
  audio one-shots, UI rows), prewarm at load/sanctuary/transition, cache
  node references, no scene instantiation or string formatting in the
  tick.
- Deterministic 2D/isometric hit shapes are preferred over physics queries;
  no per-enemy per-frame physics queries. AI is staggered by distance with
  off-screen sleep.
- Saves are versioned and resilient to added/missing fields; stable IDs and
  ranks only. The updater never deletes saves; migration is tested from the
  previous public version.
- Streaming (persistent scene + Blazium resource/scene-streamed
  chunks, region/chapter/dungeon packs; Unity-era wording:
  Addressables) is a core §30 design system, proven per Q-12 — not a
  loading afterthought.

## Canon data model

Stable string IDs; definitions never mutate at runtime; runtime/save state is
separate. Required definition families: elements, crystal forms, skills,
combo routes, ultimate, repair profile, three skill trees, major abilities,
memories, level curve, enemy types, rare variants, bosses, regions,
settlements, kingdoms, species, factions, gods, sanctuaries, dungeon rooms/
profiles, map fragments, chapters, quests, story flags, rewards, tutorials.
Balance/formulas are data; undecided curves are marked placeholder data.

Canon rules enforced by data/validation:

- Exactly 3 normal skills + 1 ultimate per form; each skill one immutable
  element. The Form button cycles unlocked forms (Dual Blades/Sword/Scythe;
  0.35 s shard-travel morph, 1.0 s switch cooldown, no i-frames, gdd
  §27/§32.2); no element swapping, fourth slot, conventional weapon/armor
  rewards, or gear stats.
- **Canon (§27/§32; element list §22):** 8 elements (Radiance, Verdance,
  Tide, Stone, Ember, Storm, Frost, Void); Dawnbrand Arc/Radiance Ch.1,
  Cinder Halo/Ember Ch.2, Umbral Lance/Void Ch.4, Eclipse Requiem form
  ultimates Ch.8;
  six major abilities. Corruption is confirmed not an element.
- Combo routes are authored skill sequences only, displayed in skill trees;
  optional-boss abilities integrate as combo finishers/major-ability
  variants, never another button.
- Enemy definitions carry weaknesses/resistances, defensive patterns,
  telegraphs, basic stats, regional level band, analysis profile, and exact
  location references (region/spawn areas/conditions). Bestiary reads the
  same definition; no defeat-count field anywhere.
- Rare variants reference a base enemy, subtle appearance change, stronger
  stats, XP/material uplift, ~5% eligible replacement, dungeon deeper-level
  eligibility/depth scaling, and Q200 rare unique-material drop. No marker,
  nameplate, outline, or sound-sting field may reach UI.
- Exactly five regions on one continent; no owning-species/exclusive-
  territory field. Species concentrations are Exodus settlement patterns
  (West humans, South beastfolk, East dwarves, North elves, Center mixed;
  dragons' Eastern mountain concentration the exception) recorded as
  presence/concentration only, with rooted minorities and mixed families in
  every region — validation rejects any exclusive-territory, homeland, or
  single-species-settlement encoding. Artificial beings are free people
  Elyra meets — not her siblings/predecessors and not an original Threnos
  race (Confirmed, 2026-12-26); no relation field may link them to Elyra.
- **Exodus ring topology as data (core Confirmed, Neonyne, 2026-12-26):**
  capitals Aldenmere (West, ruined, no king), Kharum Gathering (South,
  capital-equivalent seasonal gathering — a `permanent_capital` flag must
  be false/absent for it), Karadun Forge-City (East), Lirathen
  Archive-City (North), Threnos (Center, unclaimed; ending state
  memorial/garden, never restored empire or single-race claim), with the
  settled settlement names from docs 00/07. Four spoke roads from Threnos
  plus a ring road form the authored route graph in outline; broken/
  corrupted/tolled/guarded stretches are explicit authored state on graph
  edges. Exact positions and route layouts are open data, not hardcoded
  invented geography.
- **Gods scattered, church split — individual records, no blocs (Neonyne,
  2026-12-26; Q29–Q32):** each of the eight lesser gods is an individual
  record (domain, philosophy label Protector/Purist, region/species
  association, individual stance toward Elyra, former order under Aevon,
  scattered status). There is no faction command, bloc reputation, or
  bloc hostility/alliance field, and association never encodes ownership
  of a species/region. Church data keeps three separate things separate:
  pantheon doctrine (all gods), Exodus-road sanctuary-keeper origin, and
  the protect/hunt/use split over Elyra (Q30) — none of them may be
  modelled as the gods acting as one. Blame myths are lore records flagged
  believed-but-false; validation rejects any myth encoded as a species
  trait, stat, weakness, or bestiary fact.
- Chapters follow one fixed authored story-flag spine with no branching
  main-story graph; chapter count/structure is flexible (Neonyne,
  2026-12-26) — the 12-chapter/3-arc plan (gdd §23–§24) is the working outline, not a hard
  limit, and chapter numbers may shift. Main-quest/story-lock progression
  (gdd §30 soft gating, not region unlocks), skill/memory grants, boss/sanctuary/
  dungeon/map references must resolve and be reachable in order.

## Systems boundaries (current slice and full game)

- Boot/title → gameplay scene owning the current area and high-level state.
- Player: directional part-rig presentation driven by simulation state;
  health, hit reaction, dash, soft auto-aim (cone/lunge, no hard lock-on).
- Combat: swept melee arcs queried per tick, one hit per target per swing,
  startup/active/recovery, cancels (recovery → dash; skill cancels basic
  recovery; ultimate cancels skill recovery only), hitstop that freezes
  local clocks while the input buffer keeps filling.
- Skills: exactly 3 normal skills + 1 ultimate, each with a **permanently
  fixed element**; activation executes inside the current form, its shards
  visibly assembling/travelling per gdd-canon §32 — form switching is the
  player-pressed Form-button morph (0.35 s travel, 1.0 s switch cooldown,
  §27/§32.2), never an automatic per-skill transform; there is no element
  swapping. Cooldowns
  are individual timers.
- Resources, kept independent in data, UI, save, and balance: (1) individual
  skill cooldowns, (2) crystal repair energy, (3) ultimate gauge.
  Ultimate self-damage is modest, tunable, and never drops Elyra below
  1 HP.
- Enemies/analysis/bestiary: hit-to-reveal analysis (Suspected → Confirmed →
  Exact), bestiary accessible outside combat only, rare variants unmarked
  (no icon, nameplate change, outline, or sound sting).
- Sanctuary: healing, crystal repair, save, skill-tree respec, fast travel
  as unlocked; death returns Elyra to the last sanctuary.
- Narrative: chapter/quest/dialogue definitions independent of gameplay
  code; dialogue tooling holds text, while quest/encounter data and flags
  remain the authority unless deliberately migrated. Mystery pacing is a
  content-validation review: do not early-reveal creator, full purpose,
  battlefield history, full Divine War history, Supreme God's concealment,
  or the outside entity's true nature. Aevon (the Supreme God) did create
  Elyra to protect the world (Confirmed, 2026-12-26), but she learns this
  only in the finale, told by Aevon; hints are allowed, no earlier
  confirmation in dialogue, UI, IDs, or data visible to the player. The
  Exodus is revealed progressively by region (battlefield, songs, guild
  memory, archive, church records), never as an early history dump; gods'
  exact duties under Aevon, departure order/timing, and any succession
  attempt are open and must not be encoded as settled lore data.
- Progression: levels improve health/attack/energy/mobility; XP from combat,
  exploration, quests, dungeon completion. Offensive/Defensive/Mobility
  trees have linear + branching nodes, combo links, material costs, resets
  only at sanctuaries. Major memories permanently grant ~5–7 abilities;
  minor memories are lore. Ultimate upgrades are separate (duration,
  effectiveness, reduced self-damage).
- World: five regions in one connected open world (gdd §30 — diegetic
  soft gating, no sequential region unlock; main-quest chain in authored
  order); the Exodus spoke/ring
  road graph (above) plus natural routes/dangerous shortcuts; physical
  travel primary, discovered-sanctuary fast travel supplement. Regional
  visible-change state (cleansing, Ashkar's death cooling forges/hearths,
  thaw, ending memorial/garden at Threnos) is monotonic authored world
  state saved by stable ID, like sanctuary cleanse/map state. Illustrated map reconstructs from fragments,
  NPC/explorer sources, exploration and landmarks; unexplored areas show
  rough outlines only and map state never regresses on death/rest.
- Sanctuaries: heal, repair, save, skill management/reset, fast travel.
  Corrupted sanctuaries gate functions until cleansed; cleansing permanently
  restores them and story events may threaten them. Rest respawns regular
  enemies with anti-farm radius/timing; bosses never respawn. Death always
  returns to last sanctuary; dungeon progress is lost while story, crystal,
  bestiary, map, and progression progress are kept.
- Dungeons/optional bosses: procedural arrangement of handcrafted rooms only,
  seeded and graph-validated, difficulty/rewards/depth scaling, deepest boss/
  reward, rare variants deeper levels only. Optional bosses are hidden,
  warn environmentally, scale with level offset/mechanics/environment, and
  reward crystal abilities/materials — never progression-gating farm drops.
- Scaling: enemy levels always displayed and clamped to regional min/max;
  everything scales including main/optional bosses. Danger comes from level
  offset, mechanics, environment, and warnings.
- Corruption/ending state: full corruption is irreversible; early corruption
  may be slowed/stabilised, never reversed. Final state permanently disables
  crystal powers after corruption is absorbed/destroyed and the entity pushed
  back (not necessarily destroyed); no post-credits state and powers never
  return. Post-epilogue play behaviour remains unresolved (see 07).

## Enemy AI architecture

(Adapted in original wording from `gamedev-skills-review/repo` commit `2edd54a`
(Apache-2.0): `game-ai`.) Layers pass one small value onward — **perceive →
decide → path → steer → animate**; most "dumb AI" is a layer doing another's
job.
- **Perceive:** one sensor/agent writes blackboard facts (`target`,
  `last_known_pos`, `can_see`, `heard_at`) on a staggered 5–10 Hz timer;
  decisions never raycast. Cheap→expensive checks (squared distance → view cone
  → one line-of-sight query vs the footprints the player respects), staggered.
  No omniscience: lost sight = chase last-known, then search. First reaction
  delayed ≈0.2–0.5 s / awareness meter, keeping telegraphs fair.
- **Decide:** FSM (hierarchical for shared exits: stunned/dead/alerted). Machine
  owns transitions: first enter runs like every other; requests inside
  enter/exit/update queue and apply after update, never recurse. Separate
  enter/exit thresholds + ≈0.3–0.5 s minimum time in state kill boundary
  flicker.
- **Path:** coarsest graph over deterministic 2D footprints (**no NavMesh**, no
  3D navigation package); cached, repath on material target move or every
  ≈0.25–0.5 s under a per-frame search budget. Diagonals never cut wall corners;
  unreachable goals rejected cheaply (region labels/expansion cap), never
  map-flooding.
- **Steer:** priority-truncated (avoidance spends force budget first, then
  separation, then path-follow) — weighted sums cancel and freeze at walls.
  Waypoint radius ≥ one tick of travel; separation via spatial hash, not O(n²);
  steering alone moves the body.
- **Stuck/fairness tests (required):** Autowork/RUNTIME headless area run fails if any
  agent makes <0.5 units toward its waypoint in 2 s; recovery = repath, then
  state change after two failures, never stuck forever or visible teleport.
  Scripted transition log ≲2/s/agent; path cost matches Dijkstra (h=0) reference
  on sampled grids; debug view (path/state/cone) for the by-eye pass.

### Behaviour-tree decision gate (parked)

FSM is the default. A behaviour-tree/utility runtime is **parked — no package,
no runtime code** — until a recorded decision (doc 07) shows: several enemy
types need many prioritized interruptible behaviours reused across types, *and*
FSM transitions no longer fit one screen despite hierarchical exits. Graded
trade-offs are first tried as utility scoring inside an FSM state; GOAP rejected
unless a BT demonstrably cannot express it. Meeting the gate authorizes nothing
by itself — any new package/tool still needs Neonyne's approval.

## Data ownership

Every content/state category declares, in its spec or a registry table:
authoring source, runtime owner, persistence, stable ID, validation, and
migration behaviour. No category is "wherever it ended up".

| Category | Authoring source | Runtime owner | Persisted? | Stable ID / validation / migration |
|---|---|---|---|---|
| Elements, skills, ultimate, combo routes, repair profile | Data definitions (Blazium Resource `.tres` or validated JSON → typed GDScript) | Combat/skills system | Unlocks/cooldown state only, never the definition | `skill_*`/`element_*` IDs; fixed element + form enforced; unknown ID on load = safe fallback + log, never crash |
| Enemies, rare variants, bosses, encounters | Data definitions + encounter spec | Encounter/combat system | Defeat/analysis state by ID; no defeat-count field | `enemy_*`/`boss_*`; weaknesses, level band, spawn refs resolve; rare variant references a base enemy |
| Chapters, quests, dialogue, story flags | Narrative data / dialogue tooling; quest+flag data is authority | Narrative/quest system | Flag + quest state by ID | `chapter_*`/`quest_*`/`flag_*`; reachability in story order; chapter count flexible, IDs must not encode a hard total |
| Characters (cast ≈30: Elyra, Nia, Maren Holt, Selene, Father Corvin, Aevon, Seraphine, regional cast, gods) | Character spec + identity sheet | Narrative/world systems | Relationship/presence flags only | `char_*`; species/region fields record concentration, never exclusive ownership; gods carry individual stance, no bloc field |
| Regions, settlements, sanctuaries, dungeons, map | World data definitions | World/streaming system | Discovery/cleanse/map/visible-change state monotonic | `region_*`/`settlement_*`/`sanctuary_*`; five regions, Exodus ring capitals (Kharum not a permanent capital, Threnos unclaimed), spoke/ring road graph; refs to bosses/grants resolve |
| Progression (levels, trees, memories, crystals) | Data definitions (curves marked placeholder until approved) | Progression system | Yes, by node/memory ID | Prerequisites acyclic; sanctuary-only reset; major abilities permanent |
| Settings, accessibility, input bindings | Settings data | Settings/input system | Yes, separate from story save where practical | Versioned keys; unknown keys ignored, missing keys default |
| Localisation strings | String tables (no story text in combat code) | Localisation system | No (selected locale only) | Missing key = visible fallback in dev builds, validation error in release data |

**Mutable runtime state must not live in shared Resource (`.tres`) assets.** (Unity-era wording: ScriptableObject.)
Definitions are read-only at runtime; per-run/per-save values (health,
cooldowns, repair energy, ultimate gauge, quest state, analysis progress)
live in runtime/save objects owned by one system. Writing runtime values
back into a shared asset instance corrupts every user of that asset, leaks
across scenes/saves, and persists into the Editor asset — treat any such
write as a bug. If a cloned instance is ever used, its owner and lifetime
must be explicit and it must never be the shared asset.

Validation covers duplicate/missing IDs, missing references, out-of-range
values, missing localisation, broken content links, and canon violations
(fixed elements, 3 crystal forms each 3 skills + form ultimate per gdd-canon §27, separate cooldown/repair/
ultimate resources, no gear stats, no exclusive species territory,
no Protector/Purist bloc state, Kharum encoded as a permanent capital,
Threnos encoded as claimed/restored empire, a blame myth encoded as a
species trait/stat).

## Save and persistence

- One save system owns serialisation; each system contributes its own
  versioned slice by stable ID. Saves store IDs and ranks/values, never
  object references, scene names as identity, or secrets.
- **Atomic write + backup:** write to a temp file, flush, then replace the
  live save, keeping the previous good save as backup. An interrupted
  write must leave either the old or the new complete save — never a
  truncated hybrid. Autosave points (sanctuary, chapter/quest transitions)
  and death behaviour (return to last sanctuary; dungeon progress lost,
  story/crystal/bestiary/map/progression kept) follow the systems rules
  above; the updater never deletes saves.
- **Recovery:** missing file = fresh start; corrupt primary = restore
  backup and tell the player plainly; corrupt primary + backup = fresh
  start without crashing; unknown IDs are skipped/logged with safe
  defaults; old schema migrates forward (tested from the previous public
  version), newer-than-supported schema fails safe rather than guessing.
- No cloud-save promise unless an approved service exists. Platform
  storage limits and Android scoped-storage behaviour are verified on the
  POCO X6 Pro 5G, not assumed from the Editor.
- Required tests: fresh save, overwrite, interrupted write (kill mid-save),
- **Strengthening** (Adapted in original wording from
  `gamedev-skills-review/repo` commit `2edd54a` (Apache-2.0): `save-systems`):
  monotonic integer `version` from the first shipped save. Load = parse → refuse
  newer-than-supported with a clear message → migrate older via pure `vN → vN+1`
  functions kept forever → validate → apply; game code never reads old+new field
  names (renames/removals live in migrations). Keep one real save per shipped
  version as a corpus, loaded through the chain after every schema change.
  Validation: required keys/types, sane ranges (no NaN/Infinity), IDs resolve;
  unknown IDs preserved/set aside (doc 06), never crash/silent wipe. Store
  authoritative state only (IDs/flags/ranks/seeds), recompute derived data on
  load. Autosave: own slot, safe boundaries, throttled, never clobbering manual
  saves or mid-combat; rotating backup ring + payload checksum (corruption
  detection, not anti-tamper). Plain data only — never serialized engine
  objects/paths/executable content — locale-invariant serializer,
  Blazium `user://` (Unity `Application.persistentDataPath` wording is history), save failure told to the player.

- Required tests: fresh save, overwrite, interrupted write (kill mid-save),
  missing file, corrupt primary, corrupt primary+backup, unknown IDs,
  old-schema migration, save/load across scene and quest transitions, and
  death/respawn state. Round-trip equality is asserted, not eyeballed.

## Audio architecture (Blazium audio buses only, canon §34)

(Adapted in original wording from `gamedev-skills-review/repo` commit `2edd54a` (Apache-2.0): `audio-design`.) **No FMOD/Wwise** or other middleware (unapproved). Slice audio (4 loops + 24 SFX) is production; defaults/options are doc 07 item 9.
- **Bus graph:** `Master ← Music ← MusicDuck`, plus `SFX`, `Ambience`, `UI`, `Voice`. Every `AudioStreamPlayer` routes to a named bus — defaulting to Master bypasses sliders and is a defect found by inventory. Sliders control buses, never hand-set per-clip volumes.
- **Slider→dB:** square the 0..1 slider, `20 * log10(max(gain*gain, 0.0001))` to the bus volume (floor −80 dB), mute at 0. Raw slider-as-dB (0.5 → +0.5 dB; 0 → full) is the classic bug.
- **Ducking:** Voice (optionally major impacts) ducks music+ambience via a ducking effect/tween on `MusicDuck` — never the Music bus, which would overwrite the player's slider. Start ≈−12 dB, attack ≤10 ms, release 300–500 ms; lengthen release if it pumps.
- **Loudness proposal (approve in doc 07, not settled):** ≈−18 LUFS integrated (±2, handheld), true peak ≤ −1 dBTP, measured over a captured representative session, not editor peak meters. Master limiter is a safety net, not the mixer; −14 LUFS streaming targets don't apply.
- **SFX variation:** take pools, no immediate repeats, ≈±1 semitone pitch / ±2 dB volume jitter, pooled sources, capped polyphony. Rare variants still get **no** sound sting (Q197) — variation is never a marker.
- **Adaptive music:** vertical stem layers faded by smoothed 0..1 intensity with hysteresis thresholds; horizontal segment switches (explore/combat/boss/sanctuary) quantized to next bar/phrase on the audio clock (audio-clock scheduled starts; Unity `dspTime` wording is history), never frame-time beat maths; stingers over the bed for boss/unlock. Stems share BPM/length/sample-accurate loop seams, streamed, modest counts for POCO thermals. Demo scope = doc 07 item 9. Telegraph audio stays audible at defaults; visual counterparts remain (doc 03).

## Ink runtime contract

(Adapted in original wording from `gamedev-skills-review/repo` commit `2edd54a` (Apache-2.0): `dialogue-systems`; authoring checklist doc 02.) Ink is approved; quest/flag data stays authority unless deliberately migrated. Compile gate: `.ink` compiles clean (non-zero exit fails), every choice path walked once in test, dead ends/undeclared variables are authoring errors. Runner: `Continue()` while able → present choices → `ChooseChoiceIndex(i)` → `Continue()` again (branch prints nothing until then). Variables in one store outside UI, bridged to quest/flags, persisted via save system — no parallel story state. Sticky hubs / once-only beats / stable `#id:` line tags / exactly-once transition costs per doc 02. Flow rejoins the fixed spine (no branching main story); Yarn/custom dialogue languages not adopted alongside Ink.

## Scene, input, and lifecycle

- **Boot/transition ownership:** one boot path (boot/title → gameplay)
  and one transition owner serialise scene loads; no system loads scenes
  ad hoc. Additive vs single-scene use, persistent objects, and
  scene-local dependencies are declared per scene; persistent managers
  are created once — duplicate-manager detection is a test, not a hope,
  including after reloads and return-to-title.
- **Initialisation order** is explicit (dependencies declared, no hidden
  execution-order reliance, no global service locator). Shutdown/transition
  unregisters listeners and returns pooled objects; failure during a
  transition returns to a safe state (last sanctuary/title), never a
  half-loaded area.
- **Input lifecycle:** touch and keyboard feed the same semantic actions
  through the 200 ms buffer (locked) into the 60 Hz sim. Device switching
  (touch ↔ keyboard) mid-action must not stick, drop, or double-fire
  actions; held inputs clear on focus loss/pause. Pause freezes the sim
  and timers while keeping UI responsive; focus loss (call, notification,
  app switch) auto-pauses combat and must not advance telegraphs,
  cooldowns, or gauges. Death/respawn re-enters through the sanctuary
  path with input state reset.
- Required tests: duplicate managers, scene reload, missing scene/ref,
  focus loss in combat, device switching, pause/unpause (incl. during
  hitstop/ultimate), death/respawn, and transition failure recovery —
  each asserting sim state, not just that nothing crashed.

## Level collision and navigation contract

Locked presentation values for every level check: **2D isometric
dimetric, 256 PPU for new world-space art (legacy 48/128 assets tracked as migration inputs), foot-centre pivot, POCO X6 Pro 5G as the judging
device, 120 FPS render + 60 Hz simulation.** These are settled; level
work does not reopen them.

For each object class, the level/encounter spec states visual form,
collision form, walkable or not, height/elevation behaviour, trigger/
interaction behaviour, and navigation effect:

| Object class | Collision / navigation rule |
|---|---|
| Ground/terrain tiles, decals, contact shadows, telegraphs | Walkable visual layer; no blocking collision; telegraph drawn radius = true hit radius |
| Walls, columns, ruins, large props | Blocking footprint at the base (foot row), not the sprite's full height; visual overhang may overlap actors, footprint may not |
| Low props, remains, grass, rubble | Non-blocking unless specced as cover/obstacle; never silently block a route |
| Doors, gates, bridges, sanctuary thresholds | Explicit passable/blocked state; state change updates collision + navigation together |
| Corruption pools/hazards | Trigger/hazard volume matching the visible pool; entry/exit rules specced, not inferred from art |
| Actors (Elyra, NPCs, enemies, boss) | Foot-centre capsule/footprint for movement + separate hit/hurt shapes; multi-part rig under one sortable, collidable root |
| Arena bounds, transition triggers, interactables | Invisible bounds only where specced and playtested; triggers fire once per entry unless specced repeatable |

Colliders existing is not navigation validation. Player traversal and
enemy pathing/steering are validated separately; deterministic
2D/isometric shapes are preferred over per-frame physics queries, and
enemy movement must respect the same footprints the player does (no
clipping through columns to reach Elyra).

**Collision layer matrix as data** (Adapted in original wording from
`gamedev-skills-review/repo` commit `2edd54a` (Apache-2.0): `physics-tuning`).
Named table identical in code constants and Blazium physics layer/mask names (Unity Physics2D wording is history);
both scan directions checked (one-sided = defect unless listed deliberate):

| Layer | Scans |
|---|---|
| World (walls/columns/large props, static footprints) | — (scanned by actors) |
| Player (foot capsule) | World, Enemy bodies, Hazards, Triggers |
| Enemy/Boss | World, Player, Enemy (separation only) |
| PlayerHit/EnemyHit shapes | opposing hurt shapes only, never World |
| Hazard (corruption pools) | Player trigger, entry/exit specced |
| Pickup/Interactable | Player only |
| Telegraph/VFX/Shadow | nothing — visual only, outside physics matrix |

**Dash tunnelling:** per-tick travel at 60 Hz is `speed / 60`; dash/fast lunges
must satisfy `speed / 60 < thinnest blocking footprint`, or sweep shape/ray
along the tick, or substep — discrete overlap tunnels through thin walls/arena
bounds. Prefer deterministic swept 2D shapes over broad CCD (CCD only on small
fast bodies needing it). Test: max-speed dash into thinnest wall/corner/bound
from non-aligned offsets + diagonals — never ends far-side, never snags,
i-frames/hits unchanged at 30/60/120 render FPS. Teleports reset interpolation
history (no smear).

**Required traversal routes** (each area, on device or RUNTIME/Autowork with
recorded evidence): open ground; wall edge and corner (incl. sliding
along a wall without snagging); narrow passage at minimum specced width;
diagonal movement around an obstacle; doorway/bridge/threshold crossing
in both directions; encounter-arena boundary (entry, containment,
exit/retry); transition trigger to the next area and back; slope/step/
elevation only if that area uses it. Touch joystick diagonals and
dash-into-wall/corner cases are included, since touch is primary.

## Sorting and occlusion test cases

Sorting follows the depth bands above (background → ground → decals →
low props → Y-sorted actors/props by foot row → high props → VFX → world
labels → screen UI) with foot-centre pivots (256 PPU new art; legacy assets at their tracked source PPU until replaced). No arbitrary
per-object order patches without a documented rule; pivot changes require
re-checking every animation and scene instance (Unity-era: prefab). Verify, with captures
at gameplay scale on the POCO X6 Pro 5G:

- Elyra behind a tall column/wall, then in front of it, then crossing
  its footprint corner — order flips at the foot row, never mid-sprite.
- Multi-part actor (body, cape, halo, shards, core glow, contact shadow)
  crossing another actor and a prop: parts stay grouped under the root,
  shadow stays in the decal band, shards never sort behind the floor.
- Foreground occluder/canopy overlap: fades or stays low/cutaway so
  Elyra, enemies, and telegraphs remain readable; south walls never hide
  combat.
- Transparent VFX/telegraphs crossing actors and props: telegraph above
  floor and below/above actors per band rule, never hidden under player
  VFX or touch zones; boss telegraphs readable at arena scale.
- Two actors at near-identical foot rows (tie-break stable, no flicker
  while moving at 120 FPS render over the 60 Hz sim), and actors on
  different elevation/step if used.
- Pixel stability while the camera moves: integer scaling, point
  filtering, no shimmer/crawl on pixel sprites (256 PPU new art; legacy sprites at source PPU).

Static checks can only catch band/pivot misconfiguration; sorting and
occlusion acceptance needs the visual/runtime captures above.

## Validators and CI safety (guidance only)

- **Validator design:** tool/headless code (never shipped in the
  export), callable from CLI and from Autowork tests, returning **structured results** (severity, check ID,
  asset/scene path, object path, message) rather than log spam. Rules
  come from explicit markers/data, not name guessing. Validation is
  **non-mutating** — it never edits scenes, resources, or assets; fixes are
  separate, reviewed actions. A **strict mode** fails on errors for CI/
  release gates; warnings are reported as warnings. The validator itself
  has tests (seeded broken fixtures: missing script/reference, duplicate
  ID, invalid scene ref, broken manifest path, canon violation), and its
  report states what it actually checked — passing missing-reference
  checks never labels a scene "valid" for sorting, collision feel,
  pathing, readability, performance, or pacing, which need runtime tests,
  captures, profiling, or human review.
- **CI safety guidance only — nothing is enabled by this doc.** Do not
  add workflows or any CI runner, or adopt new tools without
  Neonyne's explicit approval (Unity GameCI wording is history). If CI
  is ever approved: pin every action/runner to an exact version (never
  a floating branch), protect all secrets (never printed in logs,
  never in the repo; Blazium needs no licence seat), cache keys must
  include Blazium version + target platform + template version, start
  with STATIC + AUTOTEST (Autowork) before IMPORTED/RUNTIME/BUILT
  jobs, keep logs/results/captures as artifacts,
  and report skipped tests as skipped — **skipped is never a pass**. A CI
  failure blocks acceptance until diagnosed.

## Resume audit checklist (stopped/partial work)

[History: building was stopped at that point and the last fix pass may have left partial untested edits; superseded — Framework V2 building is authorised under coordinator tickets (doc 06 STATE digest).] Re-entering existing work starts with an audit of the real project — this is a
checklist for re-entering existing work, **not** a mandatory restart, a
new Phase 0, or a reason to redo finished production assets. Record each
finding as observed (exact path/setting + evidence) or unknown (why, how
to verify, whether it blocks):

- Git status/branch/commit, uncommitted and partial edits, what the
  stopped pass touched; Blazium editor + template versions (pinned
  0.9.149), renderer, export presets vs the approved free set.
- Scenes/resources/data present vs docs; camera, sprite import
  settings (256 PPU new art; legacy 48/128 tracked), canvas layers/Y-sort, `TileMapLayer` cell setup, foot pivots.
- Player controller, movement plane, input actions, physics layers,
  collision/navigation setup; animation/sprite hierarchy, Y-sort/`z_index` grouping,
  VFX; lighting/post/shaders actually in use.
- Existing tests/autotest, validators, CI (if any), naming/folder
  conventions; save format/version if implemented.
- Canon sources located and current (`gdd-canon.md` + handoff docs);
  conflicts listed, not silently resolved.
- Blockers/decisions needed, smallest next verified step, and what
  evidence would prove it (proof-ladder rung: STATIC/AUTOTEST/IMPORTED/RUNTIME/BUILT/DEVICE).
  No project files are modified during the audit itself.

## Packages, assets, licences

- **Free assets and free packages only.** Every third-party item carries
  recorded licence/provenance (source, licence, version, modifications) in
  the project records (`THIRD_PARTY.md` or equivalent). **Asset Store
  restricted files stay out of the repo** and any public mirror — kept
  local/gitignored under the account licence.
- No addons by default (canon §34): Blazium built-ins first
  (`TileMapLayer`, `SpriteFrames`, `AnimationPlayer`, audio buses,
  InputMap). Any free addon/plugin is implementation help only after a
  tool-evaluation ticket: no package owns canon, story, combat
  timing/rules, save format, progression, or gates. Camera stays
  isometric; input feeds the 200 ms buffer and 60 Hz sim; pixel-perfect
  presentation preserves integer scaling at each asset's tracked PPU
  (256 new art). Unity-era approved packages (Cinemachine/Addressables/
  DOTween) are history — Blazium `Tween` is presentation-only and must
  never drive combat timing, hit resolution, cooldowns, telegraphs, or
  simulation state.
- Pin versions; audit telemetry/ads/IAP/permissions/network/native
  code before adoption; measure APK-size impact; upgrade one item at a
  time with proof-ladder/screenshot/POCO regression.

## Production assets and integration state

Asset status is honest-candidate, not done-final: **strictly-final = 10 HD props** (Art Bible §9),
Gate 1A not passed, Chapter 1 not done, not yet device-proven (import settings, sorting,
animation timing, readability, touch layout, FPS, thermals all still
require on-device evidence). Elyra C hood-off, cast/enemies/boss,
environment/city-world, UI, and audio are candidates pending independent
QC/playtest/device gates (asset final is QC-decided, not Neonyne verdict);
all VFX sets FAIL final grading. Game Icon B (crystal eclipse) is
integrated (Unity-era; Blazium launcher icons owed). Single status snapshot:
`04_ART_ASSET_BIBLE.md` §9 (live detail in PROGRESS/QC docs). No new
placeholders except authorised greybox/form tests (labelled,
inventoried); placeholders must not ship in 1A-Production. Only
strictly-final assets enter the Final Assets Space (slug
`ruinlight-final-assets`); placeholders/old sets/source files excluded.

## Working model

**Agents-only development:** agents do all development work — code, scenes,
art/assets, builds, tests, screenshots, docs, release preparation. Neonyne
directs, decides, playtests, and gives publish go/no-go; do not ask Neonyne
to perform manual editor, coding, asset, build, or debugging steps. Bring
decisions, playable builds/screenshots, evidence, and blockers that truly
need a choice, account approval, device playtest, or publish permission.
Work in parallel with subagents on disjoint files with one integrator;
review code up front to avoid repeated fix cycles. "Stop / don't build"
stops work at once; brainstorming is not a build go-ahead.

## Verification expectations

Evidence before "done", for every playable slice:

- Proof ladder at the claimed rung (STATIC→AUTOTEST/Autowork→IMPORTED→RUNTIME→BUILT→DEVICE, canon §34); no Unity/Godot proof inherited. Canon test matrix:
  cooldown independence/no shared pool; repair vs ultimate never cross-pay;
  ultimate gauge sources and post-state damage/repair, never below 1 HP;
  authored combo routes only; fixed-element weak/neutral/resisted results;
  XP sources, level application, tree prerequisites, sanctuary-only reset,
  permanent major abilities, separate ultimate upgrades; gradual analysis,
  permanent fully-analyzed highlight, bestiary closed in combat/open outside,
  exact entry contents/locations, no defeat counts; regional scaling clamps,
  all-boss scaling, rest respawn vs boss non-respawn, corrupted-sanctuary
  gating/permanent cleanse, discovered-only fast travel, locked-region
  exclusion, map-state monotonicity; dungeon seed determinism/completability
  sweep, depth scaling, death progress loss, rare eligibility/rate/depth/
  rewards and no UI marker; fixed chapter/flag graph reachability, grant
  timing, ending power-loss irreversibility, corruption stabilise-not-reverse;
  save round-trip/migration/corruption recovery. Build-time data validation
  fails on canon violations listed above.
- In-game screenshots/video at phone size showing the production assets,
  HUD, and touch layout inside the safe area.
- An installable APK build (Blazium Android export, ARM64, matching 0.9.149 templates, BUILT read-back) with version/build identity
  recorded; published vs local versions labelled honestly.
- POCO evidence for feel/performance claims: FPS (median/p95/worst), tick
  time, draw calls, allocations/GC, memory, render scale, quality-ladder
  steps, temperature/battery drain over a 15–20 minute thermal soak route
  (sanctuary → exploration → multi-enemy combat → combo/ultimate → boss →
  bestiary/tree UI → sanctuary), with device conditions recorded (cool
  start, battery, brightness, Game Turbo state).
- Known issues documented with the build. Publishing/release happens only
  on Neonyne's explicit go.

## Systems batch pointer (2026-12-26 selective merge)

Save integrity (atomic writes/backup, schema refuse-newer/migrate-
older, validate-before-apply, autosave separation), Ink dialogue
gates/line IDs/sticky hub choices, input rebinding/accessibility,
physics-step/interpolation ownership, procedural data-first + seed
corpus, audio loudness/adaptive music and AI promotion gate live in
the `eclipsia_game_dev` skill (`design-specs.md` Systems batch,
`performance-and-packages.md`); Unity 6000.3 notes there are history.
Distilled own wording from awesome-gamedev-agent-skills (Apache-2.0,
commit 2edd54a); credit/rejections in the skill's `THIRD_PARTY.md`.

## Rework applied (Neonyne approved 2026-12-26)

Proposal `~/workspace/ruinlight-design/rework-proposal/PROPOSAL.md` is now
applied direction. Keep game/canon/story/Elyra locked; re-sequence build:
R0 resume audit -> R1 Gate 1A-Greybox -> 1A-Production -> R2 thin streaming slice -> C1-C12 chapter
gates (not arc gates), region packs just-in-time, dialogue one arc ahead
(undrafted until Neonyne says), APK proof every gate, greybox/camera/
collision/sorting contracts before art, validators before APK. Framework:
3 layers (GDScript rules/presentation/validated data), persistent base +
Blazium resource/scene-streamed cells cut from authored greybox (Unity-era:
Addressables), dedicated camera rig,
foot-box collision + foot-Y sorting. Apps one-per-job (detail/versions/
licences/paths: `tools/APPS.md`): LibreSprite for directly authored 2D pixel art,
Blazium TileMapLayer maps (Tiled greybox/reference only, LDtk cut), Inkscape icons, LMMS music, Audacity clean,
ffmpeg capture, PIL validator/packer. Blender is optional spatial-reference-only
and never renders production sprites; Sculta is not in the active art pipeline.
oxipng lossless PNG shrink, Git LFS large binaries. Added 2026-12-26 and
wired into the workflow (Neonyne): inklecate Ink compile gate before Blazium
import (compiler readiness only — no dialogue drafting until Neonyne says; Unity-import wording superseded, canon §34),
gitleaks secret audit before every GitHub push, scrcpy POCO mirror/record
for playtest evidence (separate from FPS/thermal verdict runs), spright
QA/web/external atlas sheets only (Blazium import/atlas equivalents; Unity SpriteAtlas wording superseded, canon §34),
astcenc ASTC encode/QA for non-pixel textures only unless a ticket proves
otherwise on device, jsfxr deterministic SFX synth (record seed+params,
clean in Audacity/ffmpeg), uv/uvx agent Python scripts on demand.
Cut/park: scatter-as-design, invisible walls, Unity-era URP/DOTS/DI/
NavMesh and FMOD/Wwise middleware (ticket+go), multiplayer/live-ops, Play/press spend until channel chosen,
optional content cap 1/arc until C8. Building authorisation is as in
the STATE digest (Framework V2 building authorised under coordinator
tickets; the pre-V2 "building stopped" is superseded history);
publish/APK
explicit go each time. Outline decision: selective 1px dark-plum outline
wins (2px chunk grid rejected for outline; chunky clusters still allowed).
No-parry: Stoneheart/Frostveil are modifiers, not parry/perfect-dodge verbs.
