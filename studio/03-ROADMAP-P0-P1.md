# 03 — Roadmap: P0 Re-baseline + P1 HD-2D Prototype (P2 gate summary)

> **Current direction (lock 2026-12-28):** **HD-2D (direction lock 2026-12-28):** detailed 2D cast 256x384, 8-dir guaranteed / 16-dir stretch, isometric 3D town, mobile-only Android, Blazium 0.9.149/GDScript, 12 white shards as separate 2D sprites. Pixel Snapper banned; Unfaker allowed. QC: independent code QC, **no independent art-QC gate**, user (Neonyne) look verdict. Local tools: Blazium + Blender + Git LFS only (machine-local: `~/workspace/tools/blazium`, `~/workspace/tools/blender`, `~/workspace/tools/git-lfs`). Repo layout: `art/ docs/ game/ story/ studio/ tools/ workflows/`.
> Where body text below says 3D Elyra / 3D character rig / pixel-texture characters / desktop, it is **superseded**: read as detailed 2D cast (256x384, 8-dir guaranteed/16 stretch) in isometric 3D town, 12 white shards as separate 2D sprites, mobile-only Android. Historical phase evidence is preserved, not a current claim.

> **Eclipsia lock:** story-driven dark-fantasy action RPG; **HD-2D**: isometric 3D town + detailed 2D cast 256x384; **mobile-only Android** (landscape,
> two-thumb touch); Blazium/Godot + GDScript; Blender for 3D town/props only.
> Director: Neonyne. Execution: parallel AI agents on disjoint scopes,
> independent QC for code/proof claims (makers never self-QC).
>
> **Mobile-only means mobile-only.** There is no second target platform, no
> keyboard/mouse/gamepad layout to design, and no non-phone build to prove.
> The editor on the VM is a build tool, never a target. Older playbooks and
> the roadmap draft that say "Android + desktop" are superseded on this
> point by playbook `29-mobile-only-android.md`; every such mention is
> corrected here, not carried forward.
>
> **No invented dates.** Relative phases and relative sizes only:
> **S** = one focused iteration chunk, **M** = several iterations / one
> track, **L** = multi-track, multi-iteration. Sizes are planning guesses
> until P2 measures real unit costs. Any date derived before that is fiction.
>
> **Authority:** this file is the studio's working roadmap for P0–P2. It does
> not overwrite canon/story truth (`gdd-canon.md`), the master directive, or
> the canonical roadmap (handoff doc 06). Where they conflict with the
> 3D-isometric / mobile-only direction, P0 records the reconciliation for
> Neonyne's decision instead of silently picking a side (see §2.1).
> Companion files: `04-GATES-AND-QC.md` (gates, proof ladder),
> `05-TICKET-SYSTEM.md` (tickets, digest). Playbooks:
> `09-game-design-studio-process.md`, `10-roadmap-studio-process.md`,
> `27-qa-playtest.md`, `29-mobile-only-android.md`;
> roles `01-coordinator-producer.md`, `02-design-roadmap.md`,
> `11-test-qc.md`, `12-performance-release.md`.

---

## 1. Honest baseline — where we actually are

- Combat identity: Elyra's flying crystal shards visibly assemble into
  **Dual Blades / Sword / Scythe**, each **3 skills + ultimate** (ultimate
  enhances the form and also damages Elyra); **dash, soft auto-aim**,
  enemy telegraph floor **0.45 s**, **≤6 enemies / ≤3 telegraphs** per
  encounter, input buffer **200 ms** (to be A/B-checked on device against
  shorter buffers per playbook 29 — a tuning question, not a silent change).
- Chapter 1: **Briarford** (plaza / shrine / orchard / ford), cast
  **Nia / Maren / Alba**, **boss**. Wider scope stays outline-only:
  5 regions, 12-chapter outline. Later chapters are not built before
  Chapter 1 is proven (Chapter 2 design/writing exploration only if it
  steals no Chapter 1 critical-path capacity).
- Reusable from the 2D era: existing **code / dialogue / audio / UI** and a
  finished 2D town demo as layout/dialogue-flow reference. Reuse value is
  **unproven per system** until the P0 audit runs each one in the current
  3D build. 2D art is not a 3D asset source.
- Town/props so far: well/stairs prototypes candidate; **Elyra is 2D cast, not a 3D model** (any 3D Elyra prototype is historical reference only).
  No proven HD-2D pipeline (2D sprite 256x384, 8/16-dir → import →
  import → light → optimise → capture/QC) is proven end-to-end.
- **Chapter 1 is not ready. Gate 1A is 0/2, not passed.** Device/FPS/touch,
  playtest, listening and visual-quality verdicts for the 3D direction:
  **NOT RUN** (see `04-GATES-AND-QC.md` §6 for what that honesty requires).

Plain reading: concept + story outline + reusable 2D-era systems + 3D
prototypes = **late Concept / early Pre-production for the 3D game**,
however much 2D work preceded it. The pivot reset the riskiest assumptions
(art pipeline, rig/animation, camera/readability, phone performance) to
unproven, so this roadmap re-proves them in risk order instead of jumping
to Chapter 1 production. A milestone here is an **inspectable state of the
game + evidence + a decision**, never "agents finished their tasks".

### Pillars (filter for every cut; Neonyne to confirm/edit at P0 exit)

1. **Shard-form combat** — flying shards visibly assemble into forms; fast,
   readable, telegraphed. Rules out: solid standalone weapons, slow
   menu-based weapon swapping, gear/crafting treadmills.
2. **Story-first dark fantasy** — authored chapters, text dialogue only,
   Briarford cast beats land emotionally. Rules out: procedural filler
   quests, lore that lives only in menus, voice acting.
3. **Readable 3D isometric world on a phone** — strong contrast, no
   blending, real volume/depth, landmark navigation, pixel-texture
   identity. Rules out: repetitive grid towns, empty space, tiny text,
   danger hidden under HUD/thumbs/VFX.
4. **Mobile-viable performance** — one Android build that holds up warm,
   in two hands, on a real phone. Rules out: designing around sustained
   headline FPS, mouse-hover/hover-dependent UI, uninterruptible sessions.

Anything serving no pillar is a Won't until a gate re-opens it.

### Phase map (relative order, no dates)

```text
P0 Re-baseline ──► P1 3D Prototype ──► P2 Vertical Slice ──► P3 Ch1 Production ──► P4 Ch1 Alpha ──► P5 Ch1 Beta ──► P6 Device Proof / RC ──► (Neonyne gate) ──► Ch2+ / Regions
   (audit+lock)     (greybox fun+tech)   (Briarford street     (build Briarford      (feature-       (content-      (named build on
                                          + combat, final       full, systems         complete)       complete,       real phones)
                                          quality)              complete)                             polish/balance)
```

This file details **P0 and P1**, summarises the **P2 gate**, and names
P3–P6 only so P0/P1 decisions know what they feed. Distant phases stay
coarse on purpose: detailed tasks under unresolved risk are fiction.

### Gate 1A mapping note (read before reporting any gate)

Gate 1A (existing, currently **0/2**) and the P-phases must not run as two
parallel definitions of "ready" — that drift is how false readiness claims
happen. **Proposed mapping, for coordinator approval and recording in the
canonical roadmap:** Gate 1A's two items map onto the **P1 exit gate**
(greybox loop proven: move/dash/fight/readable telegraphs/camera) and the
**P2 exit gate** (slice at near-final quality + measured unit costs)
respectively, item-by-item, with any Gate 1A criterion that has no P1/P2
counterpart listed explicitly rather than dropped. **Until that mapping is
approved and written down, report Gate 1A as-is (0/2) alongside P-phase
status and do not silently redefine either.** After approval, one
vocabulary: a gate passes only when every required criterion is PASS on an
identified/frozen tree; NOT RUN or BLOCKED on a required item = not passed.

---

## 2. P0 — Re-baseline & lock (Size: S)

**Question:** What exactly survived the 2D→3D, mobile-only pivot, and what
are we proving first?
**State at exit:** a written baseline everyone builds against; no new
content production yet. **Owner:** coordinator/producer (role 01) with
design/roadmap (role 02). **FAIL looks like:** "reuse" assumed without
running it; budgets absent; Chapter 1 scope described in adjectives;
conflicting docs left quietly in force.

### 2.1 Direction reconciliation (S)

- [ ] Record the locked direction (3D isometric, pixel textures,
  mobile-only Android, Blender + Blazium/Godot) against every governing
  doc that still says otherwise (master directive, canon, handoff docs,
  roadmap doc 06, older playbooks/roles). Each conflict gets one of:
  *superseded by Neonyne direction — doc update ticketed*, or *needs
  Neonyne decision — batched with options*. No silent side-picking, and no
  deleting 2D work on the basis of an unrecorded pivot.
- [ ] Confirm pillars (§1) and non-goals with Neonyne, batched into one
  ask with a "you decide" route. Identity/canon items are Neonyne gates
  (`04-GATES-AND-QC.md` §2); everything else here is internal.

### 2.2 Reuse audit (S–M, parallel per system, disjoint scopes)

For each 2D-era system — movement/combat code, dialogue/quest state,
audio, UI/HUD, save, sanctuary/respawn, streaming logic — one verdict with
evidence: **Keep as-is / Adapt / Rewrite / Drop**.

- [ ] Evidence means it **runs in the current Blazium 3D build** (import →
  parse → Autowork rung via `game/tools/run_blazium.sh` / `game/tools/proof_ladder.sh` + `game/.autoworkconfig.json` (any `verify.sh`/`validate_content.py`/`autotest.gd` mention is a proposal/historical, not a current entry point) named per `04-GATES-AND-QC.md` §4), not
  "it worked in 2D". 2D assumptions baked in (2D nodes/coords, sorting,
  sprite-space UI) are named per system.
- [ ] A Rewrite verdict on dialogue/quest state or save is a **P1 blocker**
  and is budgeted into P1, not discovered during P2.
- [ ] 2D town demo disposition recorded: reference only (layout/dialogue
  flow), explicitly not an asset source and not proof of 3D readiness.

### 2.3 Technical budgets — draft values, validated in P1/P2 (S)

Lock draft numbers now so P1 can falsify them; label every value
*proposal until measured on device* (playbook 29 labelling discipline):

- [ ] Camera: isometric angle/FOV/zoom range, Elyra screen position
  (biased above centre so telegraphs below her are not under thumbs),
  occlusion-handling approach to test in P1.
- [ ] Scale: character height vs door/street/plaza proportions; one scale
  reference every modeller uses (the "every banner different" failure in
  3D form is scale/style drift — prevent it with a kit + reference, §2.4).
- [ ] Model/texture budgets: triangle budget per character/prop/building
  module, pixel-texture resolution + filtering rule, texture compression
  route (ASTC pipeline to prove), draw-call ceiling, light budget
  (starting proposal: baked light + 1 shadow light), overdraw watch items.
- [ ] Performance tiers (proposal, playbook 29): **60 FPS is the design
  target** (Balanced preset, default); 90 = optional upper-mid/high mode;
  120 = opt-in Performance mode on strong devices at reduced
  resolution/effects — **never design around sustained 120**. Presets
  Battery 30 / Balanced 60 / Smooth 90 / Ultra 120 (gated), auto-detect
  first launch, player override, auto-step-down resolution/effects before
  FPS target. Frame-time ceilings, memory/PSS, battery and thermal limits
  are written as *draft gate values to validate*, with the reporting
  format fixed now: device + SoC/GPU + RAM + Android version + renderer +
  preset + render scale + route + duration + cold/warm + median/p95/p99 +
  battery + PSS. A bare FPS number is marketing, not proof.
- [ ] Device tiers (proposal): low tier (4 GB class, Compatibility
  renderer, reduced scale, 30 stable), **mid design target** (6–8 GB,
  Dimensity 8000 / Snapdragon 7 class; the POCO X6 Pro is upper-mid and
  the current test phone, **not** the minimum spec), high tier (flagship,
  90 sustained, 120 performance mode). Minimum spec is published only
  after validation. POCO-only proof proves only POCO-class (Mali ≠ Adreno
  drivers); the matrix needs at least one Adreno device and one low-tier
  device before any floor claim.
- [ ] Input scheme (touch only): landscape lock; floating left joystick;
  max 6 always-visible right-thumb combat buttons (Attack, Dash, Skill
  1–3, Ultimate) + smaller Form-swap; contextual Interact in a fixed slot;
  buttons never relocate (contextual dimming only); safe-area/cutout
  insets re-applied on every size/orientation change, both landscape
  rotations; Back = close topmost menu/pause, never instant exit;
  dialogue tap-through can never become an Attack. Sizes/reach floors
  from playbook 29 (≥48 dp targets, ≥8 dp gaps; larger mashed buttons).
- [ ] Session/lifecycle contract: calls, notifications, lock screen, low
  battery and process death must not lose progress; pause/focus-loss
  clears all touch state and zeroes the stick.

### 2.4 Art direction lock for 3D iso + pixel textures (S–M)

- [ ] Reference board from **≥3 benchmarked reference games** (techniques
  studied, identity never reproduced): take/leave written per game.
- [ ] Material/lighting language: how pixel textures sit on 3D forms,
  texel density rule, palette/contrast rules, neutral lighting look,
  day look for Briarford. Strong contrast, elements must not blend.
- [ ] Elyra identity as detailed 2D sprite (256x384): approved hood-off identity
  (short white bob, red eyes/gems, thin gold halo + gold ear units,
  tattered black cloak, purple scarf/lining only, black armour dress,
  mechanical gloves/boots), **12 white shards as separate 2D sprites / flying layer** that
  visibly assembles into forms — never a solid standalone weapon sprite/
  model. Identity/look verdicts are Neonyne's; art has **no independent
  QC gate** (maker checks + Neonyne look verdict; see
  `04-GATES-AND-QC.md` §5) — but code that loads/places/animates art is
  QC'd like any code.
- [ ] Briarford architecture language: culture-reflecting, modular kit
  intent (parts assembled in-game), spatial identity before assets —
  focal point, circulation, functional building relationships, organic
  streets/alleys, landmark navigation, terrain-integrated ground with
  real material transitions. Decorations never count as fixing ground;
  no prefabricated assets on a flat grid.

### 2.5 Counted Chapter 1 content list (S)

- [ ] Counted, not guessed: areas/streets, buildings/modules, props,
  NPCs, enemies, boss, animations per character, VFX per form, dialogue
  lines/sequences, audio cues, UI screens. Counts are the denominator for
  every future progress fraction; no denominator, no percentage.
- [ ] MoSCoW for Chapter 1 locked (§5), cut order pre-agreed (§6),
  risk register written (§7), P1 + P2 gate criteria written **before**
  building (this file + `04-GATES-AND-QC.md`).

### P0 exit gate (all must PASS; NOT RUN = not passed)

- [ ] Baseline doc approved by coordinator; direction conflicts listed
  with disposition or batched Neonyne ask (§2.1).
- [ ] Reuse audit table complete, every verdict evidence-backed (§2.2).
- [ ] Draft budgets + device tiers + touch scheme written (§2.3).
- [ ] Art direction reference + Elyra 3D identity brief + Briarford
  language written (§2.4); identity items routed to Neonyne, not assumed.
- [ ] Counted Chapter 1 list, MoSCoW, cut order, risk register exist (§2.5).
- [ ] P1 validation question + kill/pivot triggers written (§3) and Gate 1A
  mapping proposed (§1) — approved or explicitly still pending.

**Kill/pivot triggers at P0:** reuse audit shows the core systems are
mostly Rewrite *and* the counted Chapter 1 list cannot fit any plausible
capacity even after §6 cuts → shrink Chapter 1 scope by Neonyne decision
before P1 spends on the wrong target. A pillar Neonyne rejects → re-frame
before prototyping; do not prototype toward a rejected fantasy.

---

## 3. P1 — 3D Prototype / First Playable (Size: M)

**Question:** Is 3D-iso shard combat fun and readable **under two thumbs on
a phone**, and can Elyra move/fight in 3D at all?
**Validation question (falsifiable):** *Can a fresh tester, unguided, move
→ dash → fight → kill one enemy type in a greybox Briarford street, reading
every telegraph in time, without losing Elyra to camera occlusion or thumb
occlusion?*
**State at exit:** greybox Briarford street fragment; Elyra (2D sprite prototype) moves, dashes, soft-aims; **one form** (recommend
**Dual Blades** first — fastest read on shard assembly) with basic attack
+ 1 skill; 1 enemy type with ≥0.45 s telegraph; ≤6-enemy / ≤3-telegraph
caps enforced in data; camera follows without clipping through test
geometry; touch controls work as the only input.
**Prototype discipline:** greybox everything non-essential; stand-ins are
labelled, timeboxed, and deleted/replaced — never left in the game as
placeholder content. If movement/combat isn't satisfying with plain
geometry, final art will not save it. Decide throwaway-vs-keep per spike
*before* building; kept code is rewritten to production structure, not
promoted by inertia. Hard timebox per spike: exceeding it means scope was
wrong — stop and reassess, don't silently extend.

### 3.1 Tracks (parallel, disjoint scopes, one integrator)

**A. Systems/code (M)**
- 3D movement + collision (no clipping through test geometry; slopes/
  stairs/ford-edge cases named), dash (joystick direction if held, else
  facing/last move; works while left thumb never lifts; dodge-cancel
  window as tuning target).
- Soft auto-aim (tap = nearest valid target; drag-aim precision is a P2
  question unless P1 playtest demands it), basic attack + 1 Dual Blades
  skill, hit feedback (visible + audible/haptic, same-frame press
  acknowledgement), input buffer behaviour measured (200 ms current;
  A/B shorter for skills per playbook 29).
- Telegraph system: ≥0.45 s floor **in data**, consistent shape/colour/
  sound/pose language, ≤3 concurrent telegraphs, encounter cap ≤6
  enforced by spawner data, not by level-design hope.
- Camera: locked isometric follow, zoom range from P0, occlusion handling
  (fade/cutaway approach proven in greybox street, not promised), Elyra
  never hidden behind buildings/VFX/HUD/thumbs in capture.
- Touch input implementation: fingers tracked by index, multi-touch
  (move + dash + skill simultaneously registers; second right-thumb touch
  doesn't cancel the first; palm/edge touches ignored; slide off/on
  doesn't re-trigger; fire on press-down). Verify actual Blazium 0.9.149
  classes/nodes by introspection — do not assume upstream Godot docs.
  Mouse emulation in the editor is a debugging convenience, **never**
  touch proof.
- Dialogue/UI/audio hooks proven in the 3D scene or flagged Rewrite
  (per P0 audit): one dialogue beat opens/advances/exits by touch with no
  attack fall-through; HUD stub shows HP/form/cooldown; combat SFX hook
  fires. (Listening verdict itself is a Neonyne gate — NOT RUN until he
  listens; see `04-GATES-AND-QC.md` §6.)

**B. Character 2D sprite / animation pipeline (M) — the critical path**
- **First 2D cast set** for Elyra: 256x384 cell, 8-dir guaranteed (16 stretch), cloak/hair/shard handling recorded.
- Animation blockouts: idle / run / dash / basic attack / skill / hurt /
  death. Blockout quality is honest: timing and readability judged,
  polish explicitly not claimed.
- **2D sprite → Blazium import pipeline v1** (Blender only for 3D town/props), written as repeatable steps:
  scale, axis/orientation, naming, pixel-texture assignment + filtering,
  materials, manifest entry, budgets check. The test is a **second agent
  reproducing it from the written steps** — pipeline, not heroics.
- Shard assembly VFX blockout: shards visibly fly together into Dual
  Blades and disperse; freeze-frame shows countable separate shards, no
  solid weapon. (Shard count as canon is a Neonyne identity item if
  unsettled — test behaviour, don't cite an unapproved number as canon.)

**C. World / level greybox (S–M)**
- Greybox street + plaza edge with spatial identity, circulation and a
  focal point designed **before** placement: where the player enters,
  where combat happens, what landmark orients them, telegraph sightlines
  at gameplay zoom. Layout first; decoration is never a ground-fix.
- Test geometry deliberately includes the hard cases: building corners
  that can occlude, stairs, a narrow alley, elevation change — camera and
  collision are proven against these, not an empty plane.

**D. Enemy + encounter (S–M)**
- 1 enemy type: approach, telegraph, strike, recover, hurt, death;
  telegraph readable at phone size/zoom; player can state cause of death
  in one sentence after dying to it.
- Encounter stub: spawn ≤6, telegraph concurrency ≤3, clear → quiet
  state. Death → sanctuary/shrine respawn stub if P0 audit says the
  system is Keep/Adapt; otherwise the stub is a labelled spike.

**E. Build + device smoke (S)**
- Android export from the current tree with matching Blazium templates,
  artifact read back (package id, version, size/hash), installed and
  booted on a named physical phone; greybox loop playable there.
  This is a **smoke rung, not device proof**: full device proof is P6,
  sustained/thermal claims are NOT RUN until a soak runs. Editor FPS is
  never reported as phone FPS.
- Frame-time snapshot in-engine and on the smoke device, reported in the
  §2.3 format with cold/warm and duration named. A cold 2-minute number
  is not proof of sustained performance.

**F. Playtest + QC (S, continuous)**
- Fresh-tester round on the §3 question: hypothesis and pass signals
  written before, no helping/hinting during, behaviour over opinion,
  counts not percentages for small rounds ("3 of 5", not "60%").
  Agent playthrough ≠ fresh-player playtest ≠ Neonyne verdict; each is
  reported as its own rung.
- Independent QC (role 11) on code/proof claims: oracle from ticket +
  canon before reading maker tests, adversarial cases (form-switch
  mid-skill, death mid-quest-flag, dialogue re-entry, legacy save if
  flags touched), rendered capture inspection in the real Blazium
  renderer for every visual claim (internal; screenshots to Neonyne only
  when asked; never mock/concept substitutes).

### 3.2 Dependencies & critical path (P1)

```text
P0 budgets + reuse verdicts
  → Elyra rig + import pipeline (B) ──► animation blockouts ──► combat feel (A+D)
  → Camera/occlusion + telegraph language (A) ──► encounter readability (D) ──► playtest verdict (F)
  → Touch implementation (A) ──► device smoke (E) ──► (P2 slice input lock)
  → Greybox street (C) ──► camera/collision proof (A) 
```

| Dependency | Blocks | Notes |
|---|---|---|
| 2D sprite + import pipeline repeatable | Every character/enemy/boss; all combat polish | Biggest unknown today (no rig yet). Risk-first: P1, one character only. |
| Camera/occlusion solution | Level design, encounter readability, art scale | Prove in greybox before any final street art. |
| Touch scheme working multi-touch | Every playtest verdict; P2 input lock | Mouse emulation proves nothing about thumbs. |
| Dialogue/save reuse verdict | NPC beats, respawn loop, alpha playthrough | Rewrite decision is a P1 blocker if Keep fails. |
| Android export + named phone | Every performance/touch claim | Smoke early (P1), proof late (P6). Device verdict is a Neonyne gate. |
| Independent QC capacity | Every gate | Parallel makers without parallel QC = queue. Staff QC as a track. |

Float work (can slip or help the critical path): extra greybox props,
second enemy sketch, Sword/Scythe design data on paper, ambient audio
sketches. **Won't in P1:** final-quality art, full Briarford, boss, other
forms built (design data only), regions/chapters beyond Chapter 1,
store/publish preparation beyond a local smoke build.

### P1 exit gate (all must PASS; NOT RUN = not passed)

- [ ] Fresh tester (not the maker) completes move → dash → fight → kill
  unguided on touch controls; behaviour recorded, interventions = test
  invalidated and rerun.
- [ ] Telegraphs readable at gameplay camera distance on a phone screen;
  0.45 s floor and ≤6 / ≤3 caps respected **in data**, verified by QC.
- [ ] No camera clipping / character clipping through test geometry in
  real-renderer capture; Elyra and telegraphs never occluded in the
  recorded route.
- [ ] 2D sprite + import pipeline repeatable by a second agent from written
  steps alone; scale/texture/budget checks pass on the reproduced import.
- [ ] Shards visibly assemble into Dual Blades; no solid-weapon read in
  freeze-frame capture.
- [ ] Android build from the identified tree boots and plays the greybox
  on a named physical phone (smoke rung); frame-time snapshot reported
  in §2.3 format. Sustained/thermal/device verdicts: **NOT RUN**, named
  as such — smoke does not upgrade them.
- [ ] Keep / adjust / kill decision recorded per system (combat, camera,
  rig pipeline, touch) against the pre-written criteria; rework list
  ticketed with owners.

**Kill/pivot triggers at P1:** combat unreadable or unfun after the agreed
iteration budget, **or** rig/pipeline cannot be made repeatable, **or**
touch controls cannot carry move+dash+skill without mis-taps dominating →
stop, rework the approach (camera, form design, rig method, control
layout) before any final-quality art. Do not rescue a flat verb with
content, art, or more enemies. Sunk cost is not evidence.

---

## 4. P2 — Vertical Slice gate summary (Size: L)

Detailed P2 planning happens at P1 exit, from P1 evidence. The gate is
summarised now so P0/P1 know the bar they feed. A slice is a **decision
tool**: cut content, never quality; it proves fun survival, pipeline,
architecture, and **measured unit cost** at once.

**Slice shape (bounds locked at P0/P1 exit):** one continuous,
near-final-quality route — Briarford street → plaza edge → shrine
approach — a few minutes of polished play: exploration, one NPC dialogue
beat (Nia/Maren/Alba), sanctuary interaction, full combat encounter.
Elyra at final quality (model, rig, core animation set, Dual Blades
attacks/skills; Sword/Scythe form-swap + basic attack only if locked as
slice Must, otherwise explicitly deferred to P3), shards assembling,
ultimate demonstrated if its form is in slice scope (including the
self-damage rule), ≤2 enemy types, death → sanctuary respawn, final-quality
street kit + ground transitions + lighting, HUD/dialogue/pause UI, music
+ combat/UI audio at target quality, save/load + settings stubs, Android
build of the slice installed on a named phone.

**P2 exit gate (the big gate — summary):**

- [ ] Fresh players finish the slice unguided; combat readable/fun;
  dialogue beat lands; onboarding teaches through play, not text walls.
- [ ] Visual quality/consistency judged on real-renderer captures +
  playable build; art via maker checks + Neonyne look verdict (no art-QC
  gate), code/proof claims via independent QC.
- [ ] Performance: slice meets the draft frame budget on at least one
  real Android phone at the mid design tier, sustained warm session,
  reported in §2.3 format (full device matrix is P6; listening/device
  verdicts remain Neonyne gates, NOT RUN until he gives them).
- [ ] **Measured unit costs** recorded — one building module, one prop,
  one NPC, one enemy, one street segment, one animation — actual
  agent-time including rework/QC. Chapter 1 forecast rebuilt from them;
  if it doesn't fit, §6 cuts fire **now**, before P3.
- [ ] Post-mortem per system: Keep / Rework / Defer / Cut (player value ×
  technical risk × production cost). Deferred = explicitly out, not
  quietly still in scope.
- [ ] Decision recorded: proceed to Chapter 1 production / proceed with
  rework list / one more constrained slice iteration / pivot-shelve.
  Identity/look verdicts are Neonyne's; the evidence pack is the studio's.

**Kill trigger at P2:** quality bar missed **or** unit cost × Chapter 1
content exceeds capacity even after §6 cuts → shrink Chapter 1 (fewer
areas/enemies/variants at the same quality) or rework the pipeline.
Entering P3 production on hope is prohibited.

**After P2 (named only):** P3 Chapter 1 production (all of Briarford,
three forms, boss) → P4 Alpha (feature-complete, start-to-finish
playable, no new features without change control) → P5 Beta
(content-complete/locked, zero known blockers, balance + stability) →
P6 Device Proof / RC (named build, device matrix, lifecycle + soak,
store-readiness *preparation* only). Chapter 1 is "truly ready" only
after P5 + P6 + playthrough + device proof — never on internal checks.
Publish/send/spend at any point needs explicit Neonyne approval for that
exact action (`04-GATES-AND-QC.md` §2).

---

## 5. MoSCoW for Chapter 1 (lock at P0)

**Must** (Chapter 1 fails without): 3D iso movement/camera/dash/soft-aim
on touch; telegraph system (0.45 s floor, ≤6/≤3); Elyra 2D sprite animated (8-dir);
Dual Blades/Sword/Scythe with 3 skills + ultimate each *(by Alpha; slice
may carry a subset — §4)*; Briarford plaza/shrine/orchard/ford playable;
Nia/Maren/Alba beats; boss encounter; dialogue system; HUD/save/settings;
sanctuary respawn; Android build; independent QC + device proof.
**Should:** form-swap fluidity polish, enemy variety beyond minimum,
ambient NPC life, day-look lighting polish, journal/map aids, mis-tap
settings (button size, HUD opacity, left-handed mirror, haptics control).
**Could:** extra props/variants, optional Briarford side content, extra
music layers, cosmetic shard trails.
**Won't (this chapter):** regions 2–5 production, chapters 2–12
production, multiplayer, voice acting, conventional gear/loot, new forms
beyond the three, any non-Android target, publish/store launch without
Neonyne go.

Musts must fit roughly half–60% of capacity once P2 unit costs exist; if
they don't, §6 cuts fire — the Must list shrinks by recorded decision,
not by silent slippage. Promoting a Could to Must requires naming what
moves down to pay for it.

## 6. Cut order (pre-agreed while calm)

1. **Coulds** entirely (extra props/variants, side content, cosmetic trails).
2. **Shoulds** with workarounds (ambient life, journal/map → simpler versions).
3. **Content quantity at the same quality:** fewer orchard/ford sub-areas,
   fewer enemy variants (reuse rigs/anims), fewer dialogue NPCs, smaller
   Briarford footprint.
4. **Feature variants:** skill VFX flourishes (keep 3 skills + ultimate
   identity, simplify execution), boss phase count (keep the boss).
5. **Phase subsetting:** Sword/Scythe full skill sets P2→P3; ultimate
   polish to Beta.
6. **Only by Neonyne decision:** quality bar, a whole form, a whole
   Chapter 1 area, boss removal, platform/scope identity changes. These
   change what the game *is* — never a scheduling tweak.

**Never cut:** telegraph readability, independent QC, device proof,
save/resume integrity. Cutting proof to save time manufactures false
readiness.

## 7. Risk register (top risks; review top-3 at every gate)

| # | Risk (specific) | P×I | Trigger (observable) | Response |
|---|---|---|---|---|
| R1 | Blender→Blazium rig/animation pipeline cannot produce repeatable, good-looking Elyra animation; every character queues behind it | High×Large | P1 rig not repeatable by 2nd agent, or anims fail review twice | P1 spike first, one character only. Contingency: simplify rig/anim set, stylise motion, cut animation count before cutting forms. |
| R2 | Iso camera occludes combat / telegraphs unreadable at gameplay zoom on a phone, or thumbs cover the danger | Med×Large | Fresh testers miss telegraphs / lose Elyra in P1/P2 | Greybox readability test, contrast/telegraph language, occlusion fade, Elyra biased above centre. Contingency: camera angle/zoom change, arenas opened up, cap below 6 in tight spaces. |
| R3 | Slice unit cost × Chapter 1 content exceeds agent capacity (scope = features × polish × content) | High×Large | P2 measured costs forecast beyond capacity after Could/Should cuts | §6 cut order; shrink quantity at same quality; Neonyne scope decision at P2 gate. |
| R4 | 2D-era reuse is less than assumed (2D assumptions baked in) | Med×Med | P0 audit marks a core system Rewrite | Budget rewrite in P1; never build P2 on unproven reuse. |
| R5 | Phone performance/thermal fails at final art density (lights, shard VFX, draw calls, overdraw) | Med×Large | P2 slice misses frame budget warm on a real phone | Budgets at P0, smoke at P1, sustained check at P2, modular kit + material discipline; contingency: density/light/VFX/resolution scaling tiers. |
| R6 | Parallel agents drift in style/scale (the "every banner different" failure in 3D) | High×Med | Slice review finds drift across makers | Art bible + kit + scale reference + reference captures; maker checks per asset; WIP limits; one integrator. |
| R7 | Boss + 3 forms × (3 skills + ultimate) volume underestimated | Med×Large | P3 form/boss tickets repeatedly split/overrun | Dual Blades slice proof first; data-driven skills; boss built from proven enemy/telegraph parts. |
| R8 | Gate definitions drift (Gate 1A vs P-phases vs "Chapter 1 ready") → false readiness | Med×Med | Status uses undefined % or mixed gates | §1 mapping note; PASS/FAIL/NOT RUN/BLOCKED per criterion; ready only after P5+P6+playthrough+device proof. |
| R9 | Touch scheme fails under pressure (mis-taps, stick drift, multi-touch drops) | Med×Large | P1 fresh testers mis-tap ultimate/dash or lose movement | Playbook 29 layout/sizes, press-down firing, mis-tap instrumentation; contingency: layout A/B, button resize/reposition settings. |
| R10 | Story scope (12 chapters / 5 regions) pulls production before Chapter 1 is proven | Med×Large | Chapter 2 / region production starts pre-P2-pass | Won't list (§5); outline/design exploration only with spare capacity. |

## 8. Honest unknowns (what this roadmap does not know)

- **No measured velocity** for 3D modelling/rigging/animation/import/QC in
  this team + toolchain yet — all S/M/L sizes are guesses until P2 unit
  costs exist.
- **Reuse fraction** of 2D code/dialogue/audio/UI unknown until P0 audit.
- **Rig approach** (bone count, IK, cloak/hair/shard attachment, facial
  needs) undecided; Elyra/well/stairs prototypes are not 1:1 and unrigged.
- **Performance envelope**: tier budgets, device floor, thermal behaviour,
  installed size — draft at P0, proof at P2/P6. Inherited FPS aspirations
  from the 2D era must be re-validated for 3D, not carried as targets.
- **Camera final**: angle/zoom/occlusion solution unproven in 3D streets
  + combat. **Touch scheme** for dash/aim/form-swap/skills/ultimate
  unproven with fresh players; 200 ms buffer vs shorter is an open A/B.
- **Boss design, enemy roster count, Chapter 1 play length, dialogue
  volume** — counted at P0, not assumed here.
- **Gate 1A mapping** (§1) needs coordinator approval + recording;
  currently 0/2. **Distribution route** (store vs direct, monetisation)
  undecided and Neonyne-gated regardless; store preparation is P6 work,
  and store timelines are a reason to prepare early, never a reason to
  publish without go.
