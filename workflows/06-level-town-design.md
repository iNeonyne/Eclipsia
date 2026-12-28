# 06 — Game Maps & Map Making: Level + Town Design & Production

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Purpose; 2. Principles; 3. Step-by-step workflow; 4. Checklists; 5. Metrics summary (sourced vs. locked vs. to-tune); 6. Pitfalls; 7. Eclipsia / Briarford application; 8. Map types — contracts (what kind of map is this?); 9. Topology catalogue (graph shapes); 10. Arena & encounter-space patterns. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project:** Eclipsia — 3D isometric story action RPG, **mobile-only
> Android** (no desktop), Blazium 0.9.149/GDScript, pixel-texture style,
> Chapter 1 (Briarford/West) first. Expanded 2026-12-27 from town/level
> principles into the full map-making Playbook (map types, topologies,
> production pipeline, validation).
> **Boundary (BOUNDARIES.md):** 06 owns **single-map design + production** —
> one map's internal graph, districts, circulation, beat staging, greybox→
> final pipeline and map-level validation. Neighbours keep their numbers:
> **21** continent/regions/spacing, **46** map-screen/navigation UX,
> **53** ground/roads/water production, **50** iso contract/arena readability,
> **60** controller/physics/collision law, **69** building-kit grid/modules,
> **43** interiors/occlusion, **47** NPC routines, **20** streaming/save,
> **61** enemy roster/composition. 06 summarises + links; it never re-derives.
> **Status of numbers:** **(L)** locked/canon, **(S)** sourced starting point
> (tune it), **(P/T)** proposal/to-tune, **verify** = prove in Blazium/device.
> All gates in this file are **NOT RUN** until a map ticket executes them;
> Chapter 1 is not ready, Gate 1A 0/2.

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns town layout/circulation; whether the town fits the detailed 2D cast (quiet ground, focal clusters, EF6 H-ratio doors/stalls, Briarford fix order) is judged by 04 EF2/EF6/EF9.


## 1. Purpose

Give any agent/designer a repeatable way to design a level or town that:

1. Reads instantly from a fixed isometric camera (where can I go, what can hurt
   me, what matters here).
2. Feels like a lived-in place with a reason to exist, not props on a flat grid.
3. Supports story beats, exploration/secrets, and fair combat arenas in the
   same space.
4. Can be greyboxed, playtested, and only then dressed with final art — so layout
   mistakes are caught while they are still cheap to move.

A level designer does not design a place; they design a *sequence of
experiences* and build a place that reliably produces it. A beautiful level that
produces the wrong experience has failed; an ugly greybox that produces the
right one has succeeded and merely is not dressed yet (GameDesign.gg, Sources).

## 2. Principles

### 2.1 Readability first (the 1–2 second test)

- Within a second or two of seeing a space, the player should be able to answer:
  **where can I go, what can hurt me, what is important here** (S).
- Players parse **silhouette and value contrast** long before detail. Establish a
  visual language early and never violate it: if a colour/shape means
  "interactable / dangerous / safe route", nothing decorative may borrow it (S).
- **Squint test:** blur/thumbnail the screenshot. Critical path, threat and
  objective must still separate. If they merge into noise, they relied on detail
  the player will not process at speed (S).
- **Affordance honesty:** if it looks enterable/climbable/crossable, it must be.
  Every false affordance costs a failed attempt plus trust; players burned a few
  times stop exploring, and an exploration level then reads as empty (S).

### 2.2 Guidance without arrows

Layer cues; one cue can be missed, three pointing the same way rarely are.
Scale guidance strength to the cost of a wrong turn (S):

| Cue | Use in Eclipsia |
|---|---|
| Light (brightest/warmest point attracts) | Shrine/sanctuary glow, lit doorway, lamp line along the main street |
| Motion | Banner cloth, water at the ford, orchard leaves, NPC patrol, drifting corruption motes at the east edge |
| Leading lines | Road edges, fences, banner poles, tree rows converging on the plaza/shrine |
| Framing | Gate/arch/alley mouth framing the shrine terrace or the ford |
| Landmark pull ("weenie") | One tall, unique silhouette visible over roofs (shrine, bell/banner tower) |
| Contrast/colour | Navy banners with a small red cross = Briarford civic identity; reserve saturated corruption colours for danger only |

### 2.3 Landmarks, districts, paths, edges, nodes

Kevin Lynch's urban vocabulary — **paths, edges, districts, nodes, landmarks** —
transfers to game space almost unchanged (S):

- Every large space needs **at least one landmark visible from most of it** (S).
- Landmarks must be **mutually distinguishable**; three identical towers are
  worse than one tower + one crane (here: shrine ≠ banner pole ≠ orchard tree
  line ≠ ford) (S).
- A landmark must be visible **from where the player needs to navigate back to
  it**, not only from first sight (S).
- Rank landmarks primary / secondary / tertiary (80 Level, Sources): primary =
  shrine terrace; secondary = plaza well/banner, ford; tertiary = a distinctive
  house, stall, gate.
- A believable game city starts from **coherent structure, history, geography,
  topography, urban functions and an overall plan** — think urban planner, not
  facade architect (80 Level, Sources). Urban functions (commerce, housing,
  transport, culture/ideology, food/water, health) are the single most important
  thing to get right (S).

### 2.4 Flow: the space must fit the verbs

- Never make the player fight geometry: doorways comfortably wider than the
  capsule, no unmarked knee-height collision, no invisible walls where geometry
  implies passage (S).
- Curve rather than corner where speed matters; sharp corners only to slow the
  player or hide a reveal (S). In isometric view this also avoids diagonal
  snagging on building corners — chamfer/round collision at street corners (T).
- **Design the return trip.** Any path walked twice must be short or interesting:
  loops, one-way drops, shortcuts opened from the far side (S).
- Match sightline length to engagement range; measure space in units of the
  mechanics, not realism (S). For Eclipsia: a combat pocket should let the
  player see all live telegraphs (max 3, L) without camera hunting.

### 2.5 Pacing and teaching

- Author an intensity **curve**, not a constant level: rising sawtooth —
  build, spike, release, repeat higher, climax, denouement. Release troughs are
  where players think, loot, explore and process story; cutting them makes a
  level exhausting (S).
- Teach with **introduce → develop → twist → conclude**: safe first contact,
  then stakes/precision, then combination with an older idea, then a confident
  test. First failure nearly impossible, second survivable (S).
- **Show it before you ask for it:** the player sees the arena/gap/door from
  safety roughly **3–8 seconds** before having to act on it (S).
- One new idea per level/area, repeated about three ways (safe → pressured →
  combined). If you cannot name the area's one new idea in a sentence, it does
  not have one yet (S).

### 2.6 Town = functions + routines + relationships, designed together

- Start from **why the town exists** (ford crossing, orchard produce, shrine
  pilgrimage, market on a road). Support jobs follow from the main livelihood:
  a ford town needs ferrymen/ford-wardens, cart repair, storage, food, lodging;
  an orchard town needs pickers, presses, barrels, a market (Quest Ledger, S).
- Choose a small set of **places the player can actually use** before drawing
  every building; one memorable shop beats four interchangeable ones, and a
  meeting place where residents naturally cross paths saves staging effort (S).
  Every location keeps an everyday function even if the player never visits (S).
- **Routines create believability:** NPCs who arrive, work, serve, socialise and
  close up — activity that would continue if the player walked straight through.
  Layer simultaneous activities (work + delivery + children + patrol) instead of
  one animation loop per street (GamersDen, S).
- **Environmental storytelling fills gaps:** wear on the actually-used route,
  shuttered shop, flowers on a doorstep, makeshift repairs, half-finished work.
  Subtlety is the point; do not caption it (S).
- Settlements that visibly change as the story progresses (rubble → bustling
  town, new paths/systems opening) are a core Alabaster Dawn promise, alongside
  a large explorable environment that develops over time (Radical Fish press
  kit, S). Plan Briarford states (before / threatened / after) as layout
  variants, not just dialogue swaps.

### 2.7 Isometric-specific principles

- **Fixed camera is a contract.** Alabaster Dawn keeps an isometric perspective
  with pixel art over a 3D structure (Gamesurf preview, S); Radical Fish
  describe a "2.5D art style combining pixelart with a subtle 3D perspective",
  exploration/jumping, and note "the 3D helps with the perspective" (press kit,
  S). Design every space from the gameplay camera, never from editor top-down.
- **Occlusion is a design bug, not an art bug.** Tall geometry on the
  camera-near (south) side hides the player, NPCs, telegraphs and interactables.
  Put tall masses north/west/east of play space, keep south edges low
  (fences, stalls, hedges), or fade/cut away occluders. Test by walking the
  south edge of every building.
- **Verticality must read in iso.** Height differences need a visible riser
  (steps, terrace wall, ramp) plus a shadow/contact cue; a flat colour change
  does not read as a level change. Layered platforms and hidden paths reward
  careful observation in CrossCode/Alabaster Dawn (Gamesurf, S) — but the
  *existence* of a route must be hinted (edge highlight, gap in fence, worn
  path), only its reward may be hidden.
- **Secrets reward observation, not wall-hugging.** Intricate level design that
  requires observing space to find hidden paths/platforms to treasures is the
  reference feel (S). Every secret needs a tell visible from a normal route.
- **Ground is a system, not a texture.** Macro (terraces, river, road network),
  medium (plaza paving, orchard rows, worn desire lines), micro (puddles,
  cracks, scattered leaves) — with irregular material transitions and clear
  object-ground contact. Adding decorations does not fix flat ground.

## 3. Step-by-step workflow

### Step 0 — Write the brief (before opening the editor)

One page per area, no geometry yet:

- [ ] One-sentence identity ("Briarford: a ford-and-orchard market town whose
      shrine terrace overlooks a plaza; corruption presses its east edge").
- [ ] The area's **one new idea** (mechanic, enemy, story revelation) (S).
- [ ] Player verbs available on entry vs. exit (dash? which shard forms?).
- [ ] Story beats that must happen here, and where (node list).
- [ ] Functions present (shop, rest/sanctuary, quest givers, lore, secret).
- [ ] Entry/exit points and what each connects to (graph, not map).
- [ ] Target duration and intensity curve sketch (sawtooth beats).

### Step 1 — Lock the metrics block

Build a grey **metrics room** before any level: every measurement the game cares
about, derived from the character controller, physically present to walk (S).
Never design a distance that is not in the block; when movement changes, change
the block, then re-walk every level (S).

Metrics to lock for Eclipsia (fill from the real controller; T until measured):

| Metric | Why it sizes geometry |
|---|---|
| Run speed (m/s), acceleration, turn rate | Street length, time between nodes, escape from telegraphs |
| Dash distance / duration / cooldown | Gap widths, arena size, cover spacing (cover one dash apart produces movement; further apart produces camping, S) |
| Player capsule radius/height | Door/street/alley minimum widths (door > capsule by a comfortable margin, S) |
| Camera: orthographic size, pitch/yaw, visible ground footprint | How much of a fight/town is readable at once; landmark height needed |
| Melee reach per shard form, skill radii | Arena diameter, safe-pocket size, enemy spacing |
| Enemy sight/aggro range, telegraph radii | Engagement distance, ingress placement |
| Interact radius, NPC talk radius | Stall/counter depth, plaza node spacing |
| Step height / ramp slope the controller climbs cleanly | Terrace/stair design |

Grid discipline (S): pick one base unit (e.g. 1 m with 0.5 m halves, T), snap
everything, wall thickness = one unit, floor heights = whole units, doorways =
a fixed set of widths only. Mark anything off-grid in a loud material so it is
visible in a flythrough.

**Camera note:** working lock from P0 Batch 1 is **pitch −35.264° / yaw 45° /
orthographic / size 12 m [superseded → ortho ~9 m]** (true isometric; −30° is 2:1 dimetric, 26.57° is
screen slope, never pitch — 50 §2). Phone A/B vs −30° is still owed, so design
occlusion/sightlines against the working rig and re-check if it flips. The old
2D TileMap branch is dead scope (3D lock) and was removed 2026-12-27.

### Step 2 — Beat sheet (8–15 lines)

Write the level as beats — what the player **does and feels**, not
"corridor, room, corridor" (S). Example shape: Arrive/orient → commit →
teach → complicate → question (locked thing seen) → release → spike → reward.
Attach each beat to a node on the graph from Step 0.

### Step 3 — Graph before geometry

Draw nodes (plaza, shrine terrace, orchard, ford, east edge…) and edges
(streets, alleys, stairs, bridge/ford crossing). Check:

- [ ] Critical path (start → goal) and golden path (expected route) are clear;
      optional/secret paths branch off them (Skillopedia, S).
- [ ] At least one loop so backtracking is a shortcut, not a retrace (S).
- [ ] Dead ends pay off (secret, lore, vista, resource) or are cut.
- [ ] Gating is diegetic where possible (blocked ford, corruption growth,
      festival crowd, guard post) and the *reason* is visible before the block.
- [ ] Combat pockets are nodes too, with ingress points and a safe pocket
      (see §5 and workflow 07).

### Step 4 — Greybox / blockout

- Build the whole area from untextured primitives at true scale, flat grey +
  one accent colour for interactables. No lighting/material pass. Aim: playable
  beat sheet fast — a small level within a day is the sourced heuristic (S).
- Godot CSG (`CSGBox3D` etc. with collision) is fine **only inside a separate
  prototype scene** (`proto_<map>_greybox.tscn`); Godot docs flag CSG as
  prototyping-only due to CPU cost (S). Production chunk scenes contain only
  final assets + markers + baked data, and a validator fails any production
  chunk containing CSG/greybox material/`proto` tags (§11) — that is how
  "no placeholders" and greybox coexist.
- Place: ground terraces, building masses (silhouette only), collision,
  stairs/ramps, landmark silhouettes, spawn/ingress markers, interact dummies,
  NPC routine waypoints.
- Play it **in-engine with physics and gameplay camera**, not editor flythrough
  (S). Walk every street both directions; stand at every node and check the
  1–2 second readability answers and landmark visibility.

### Step 5 — Town life pass (still grey)

- Assign each building a function + owner + routine anchors (home → work →
  social → home). Place routine paths on the graph; check crossings create
  natural meetings at the plaza/market (S).
- Layer activity: workers, deliveries, children, patrol, animals, ambient
  motion (banners, water, smoke). Stagger schedules so the town differs by
  time of day / story state (S).
- Environmental storytelling props list per node (wear, repairs, shuttered
  shop, offerings at shrine, crates/barrels showing the livelihood) — placed
  for meaning first, decoration second (S).
- Dialogue/quest placement: quest givers on routine paths, not statues;
  overheard lines at crossing points; lore objects off the golden path.

### Step 6 — Combat-space pass

For each fight pocket (detail in `07-combat-design.md`):

- [ ] Arena sized from dash + telegraph radii in the metrics block; exit lanes
      obstacle-free; no pillar/prop in a door lane (encounter design, S).
- [ ] Ingress points staged (not everything at once — simultaneous ingress
      erases the read, S); composition mixes archetypes, not one question
      repeated (S).
- [ ] A safe pocket / breathing space in longer fights; pressure rises, peaks,
      releases (S).
- [ ] Telegraph ground markers readable on this ground material, in this
      lighting, at gameplay camera distance (test worst case: night/rain/
      corruption tint).
- [ ] Enemies ≤ 6 alive, simultaneous telegraphs ≤ 3 (L) — the *space* must
      make that cap feel generous, not cramped.

### Step 7 — Playtest at grey, iterate

- Hand it to someone who has never seen it; observe silently, do not explain
  or hint. Record timestamps, not opinions (S):
  - where they stopped moving (hesitation = failed communication),
  - where they went unexpectedly (shortcut to close or path to signpost),
  - time per beat (a beat taking 10× its neighbour = difficulty cliff),
  - what they say the area is about afterwards vs. your one new idea.
- **Three testers** is enough at grey stage; structural failure shows on the
  first player (S). Self-playtest complete runs first (one sourced bar: ≥3
  self runs + 1 naive tester before art, S).
- Fix the blockout, not the player. Log decisions ("moved second encounter
  because sightline from terrace spoiled it") attached to the level doc (S).

### Step 8 — Art gate, then dress

Nothing gets textured/lit/dressed until (S):

- [ ] Every distance exists in the metrics block.
- [ ] Fully playable start→finish, no teleports/noclip.
- [ ] Three external testers completed it.
- [ ] Time-to-complete within **±30%** of target (S).
- [ ] One new idea stated in one sentence in the level doc.
- [ ] All geometry on-grid (no loud off-grid markers left).
- [ ] Known cuts/open questions written down.

Then dress in layers, re-checking readability after each: ground materials →
building architecture (culture-reflecting, varied silhouettes, clustered not
gridded) → props/storytelling → lighting/atmosphere → VFX/ambient motion.
After dressing, re-run the squint test and occlusion walk: art must not break
the greybox's readability.

### Step 9 — State variants and streaming/perf check

- Story-state variants (festival, corruption advance, post-boss damage/repair)
  as toggled node groups on the same layout; verify navigation/collision per
  state.
- Navigation mesh baked from final collision; NPC/enemy paths tested per state;
  no stacked/overlapping navmeshes on one map (Godot tilemap/nav guidance, S —
  principle applies to 3D nav baking too, T).
- Perf: draw calls/instancing for repeated props (fence, trees, banners),
  occlusion/culling sanity from the iso camera, mobile frame budget on the
  target device. A town that only runs in the editor is not done.

## 4. Checklists

### 4.1 Readability / navigation

- [ ] 1–2 s test passed at every node (go / hurt / important) (S)
- [ ] Squint/thumbnail test passed (S)
- [ ] Primary landmark visible from most of the area and from return routes (S)
- [ ] Landmarks mutually distinguishable; districts differ in silhouette,
      material and props (S)
- [ ] Visual language consistent: danger colour, interactable cue, safe-route
      cue never borrowed by decoration (S)
- [ ] No false affordances (fake doors/gaps/ledges) (S)
- [ ] Guidance layered (light + motion + lines) at costly wrong turns (S)
- [ ] Return trip is a loop/shortcut, not a retrace (S)

### 4.2 Town life

- [ ] Town's reason to exist stated; livelihood → support jobs → buildings (S)
- [ ] Each usable place has an everyday function + owner (S)
- [ ] NPC routines cross at nodes; activity layers overlap (S)
- [ ] Environmental storytelling per node, subtle, uncaptioned (S)
- [ ] Shops/rest/quests findable by landmark + signage, not only minimap
- [ ] Story-state variants planned (before/threatened/after) (S)

### 4.3 Isometric / technical

- [ ] Designed and tested from locked gameplay camera rig (pitch/yaw/size in
      metrics block)
- [ ] South-edge occlusion walk passed for every tall mass; fade/cutaway where
      needed
- [ ] Height changes have visible risers + contact cues
- [ ] Collision chamfered at street corners; no knee-height snags, no invisible
      walls (S)
- [ ] Navmesh baked + tested; routine/patrol paths unblocked in all states
- [ ] Greybox gate (§3 Step 8) passed before art (S)

## 5. Metrics summary (sourced vs. locked vs. to-tune)

| Metric | Value | Kind |
|---|---|---|
| Readability answer time | 1–2 s | S |
| Show-before-ask lead time | 3–8 s before acting | S |
| Beat sheet length | 8–15 beats | S |
| Greybox playtesters before art | 3 external (+ self runs) | S |
| Time-to-complete tolerance at art gate | ±30% of target | S |
| Comfortable vs. stretch vs. impossible gap (jump games) | 75% / 90% / 115%+ of max | S — adapt to dash gaps (T) |
| Iso camera example | pitch −30°, yaw 45°, ortho size 10; −35.264° = true iso; 26.57° is screen slope, not pitch (50 §2) | S example, lock own (T) |
| Max enemies alive / simultaneous telegraphs | 6 / 3 | **L** |
| Telegraph floor | 0.45 s | **L** (see workflow 07) |
| Street/alley/door widths, arena diameters, node spacing | from metrics block | T until controller measured |

## 6. Pitfalls

- **Art before layout.** Nine weeks on a cathedral that plays as an 11-second
  corridor (S). Greybox is the test of the design; dressing first makes every
  fix expensive.
- **Props on a flat grid.** Repetitive, random-looking layout; no spatial
  identity, focal point, circulation or terrain integration. Design districts,
  streets, plazas and transitions before placing assets.
- **Identical landmarks / identical banners.** If every banner, house and tree
  looks different *or* identical at random, orientation dies. One civic
  identity (navy + small red cross for Briarford), varied within the family.
- **Designer blindness.** You know where everything is; readability failures
  are invisible to the builder (S). Naive testers or it did not happen.
- **Cutting the troughs.** Removing release beats makes pacing exhausting and
  story beats land with no room to breathe (S).
- **South-side occlusion** hiding player/telegraphs behind roofs and trees.
- **Secrets with no tell** (wall-hugging) or **tells with no secret** (false
  affordance) — both burn trust (S).
- **Town as facade:** shops with no livelihood, NPCs as statues, buildings
  nobody would build there. Functions and routines first (S).
- **Combat pockets as leftover space** between buildings, sized by eye from
  the editor camera instead of dash/telegraph metrics.
- **Movement changed, levels not re-walked.** A small speed/dash tweak is a
  level audit (S).

## 7. Eclipsia / Briarford application

**Identity sentence (T, for the brief):** Briarford is a ford-and-orchard
market town: plaza and market at its heart, shrine terrace above it, orchard
rows feeding its livelihood, a river ford as its reason to exist, and
corruption pressing the east edge — safety and threat readable from one screen.

### 7.1 District/node plan

| Node | Role | Landmark / identity | Functions |
|---|---|---|---|
| Plaza | Central node, meeting place, quest crossings | Well + banner poles, navy banners, small red cross | Market stalls, notice board, NPC crossings, festival state |
| Shrine terrace | Primary landmark, story/sanctuary, vista over town | Shrine silhouette above roofs, warm light, steps as leading line | Rest/sanctuary, lore, key dialogue, Dawnbrand-resonance beat staging |
| Orchard | Livelihood district, calm trough, secret space | Ordered tree rows (contrast with organic streets), press/barrels | Pickers' routines, side quest, hidden path tell between rows |
| Ford | Edge/transition, reason the town exists, exit to wilds | Water motion + sound, ford-warden post, cart ruts | Travel gate, deliveries, first-combat staging on far bank |
| East edge | Threat edge, corruption gradient | Corruption colour/shape language *only* here, dead trees, motes | Warning beats, patrol post, later-state advance |
| Residential lanes | Housing, routines, storytelling | Varied house silhouettes, gardens, laundry, repairs | Homes for named NPCs, overheard lines, small secrets |

Circulation: plaza as hub; loop plaza → shrine steps → orchard lane → ford road
→ plaza, so no return is a retrace. Alleys as shortcuts opened/known over time.
Main street = widest, banner-lined, lamp-lit (guidance); residential lanes
narrower, quieter (district contrast). Corruption never in the plaza — the
plaza must read safe at a glance; corruption is an east-edge gradient
(clean → stained → overgrown) so the player learns the danger language by
walking toward it.

### 7.2 Beat sheet — canon spine first (corrected 2026-12-27)

Canon sequence (L) — the map must stage this order; ford/orchard are
**branches**, not the arrival route (an earlier draft of this section had
ford-arrival + Dawnbrand at the Briarford shrine; that was invention and is
superseded):

1. Wake in Awakening Battlefield/crater; first fight; meet Nia/Maren
   (returning from Millow herb run).
2. First sanctuary (battlefield): Dawnbrand wakes by sanctuary/relic/remnant
   resonance; Nia names Elyra. (Cinder Halo protecting Nia is Ch2, not here.)
3. Resonance gate/causeway → Remnant boss arena (corrupted battlefield
   remnant; phases 66/33; no fast travel in boss room).
4. Briarford: first meal (bread/herb soup) at Alba's table; region opens;
   Second Bowl side quest after meal + region open (carry food to two doors).
5. Branches (explorable, cannot fire main beats early): ford, orchard,
   Millow + herb road, Veywatch Post, Banner Road Shrine, graves secret,
   corruption-front secret, ruin pockets, Aldenmere approach (vista + diegetic
   lock; ruined, not a Ch1 hub).
6. Reserve now for later chapters: Nia's grave space at Briarford's edge,
   sanctuary pool, Ch3 Severance staging, epilogue tending — do not build
   over them in Ch1.

Open decision: which Briarford node is the respawn/fast-travel sanctuary
(battlefield first sanctuary, Briarford sanctuary pool/register, and Banner
Road Shrine are three different things; shrine ≠ sanctuary, 21 §9.2). §7.1's
district plan (plaza/shrine terrace/orchard/ford/east edge) is a **proposal
skeleton (P)**, not canon — ford-as-reason-for-town, market/festival, east
corruption gradient must be confirmed by writers before hardening.

### 7.3 Briarford checks

- [ ] From ford arrival, shrine visible; from shrine, plaza + orchard + east
      edge all identifiable (landmark + mental map).
- [ ] Navy/red-cross heraldry consistent on banners, gate, warden post;
      corruption palette absent from plaza/orchard.
- [ ] Orchard rows do not occlude player/telegraphs (canopy height/fade test).
- [ ] Ford crossing reads crossable (shallows, stones, ruts) and its gating
      state is visible before the player commits.
- [ ] East-edge gradient teaches danger language before any fight there.
- [ ] Festival/threatened/after variants toggle without breaking nav/routines.

## 8. Map types — contracts (what kind of map is this?)

Every map declares its type before design; each type has a contract. A map
that tries to be two types at once (town + dungeon + arena) usually fails all
three. Sizes are proposals (P) in screens/minutes at locked travel speed —
convert, never copy metres from first-person games.

| Type | Job | Topology (§9) | Contract |
|---|---|---|---|
| **Tutorial field** | Teach move/dash/fight safely | T1 chain, wide | First failure near-impossible; one verb per beat; exit vista shows goal |
| **Town / village** | Social hub, functions, rest, story | T3 hub + T2 braid | Zero mandatory combat; ≥3 usable functions first visit (P); 1 primary landmark; 2+ exits with different danger signalling; loop, no dead-end street walk-back |
| **Field / route** | Exploration, travel, encounters | T2/T5/T7 | Midpoint rest/waypoint node; enemy bands signal progress direction; 1 optional landmark detour; micro-beat every 1–2 screens (P) |
| **Ruin pocket / POI** | Short optional challenge/reward | T12 pocket / T4 mini | Self-contained; visible tell from route; reward = route/knowledge/lore/crystal, not gear (L) |
| **Dungeon / interior scene** | One idea, escalated, boss exam | T6 lock-chain or T4 hub-shortcut | One shard-form idea introduced→complicated→inverted→boss; mid shortcut to entrance/sanctuary; 12–20 min first clear, splittable ≤8 min (P, mobile sessions) |
| **Boss arena** | Final exam, readable telegraphs | Arena (§10) | 1.5–2 screens (P); centre feature vs circling; phases 66/33 (L); death-run from sanctuary ≤45 s (21); no fast travel inside |
| **Sanctuary node** | Rest/respawn/save/fast-travel/route node | Node on graph | Small; white crystal language reserved (L); anti-farm respawn radius; never conflated with town/shrine |
| **Secret space** | Observation reward | Branch off golden path | Tell visible from normal route, one consistent secret language game-wide; reward logged |
| **Vista / gate space** | Show future, lock honestly | Edge node | Visible-but-unreachable is a contract: log unlock chapter/form or cut it |
| **Capital (nested hub)** | District-scale hub, later chapters | T10 nested, depth ≤3 | District = sub-hub with own landmark/palette; resume-after-days must re-orient in seconds |

**Chapter 1 map inventory (canon-grounded):** Awakening Battlefield
(tutorial field) · first sanctuary · resonance gate/causeway · Remnant boss
arena · Briarford (town; plaza/shrine/orchard/ford playable) · 3 hero
interiors (43 proposal; other houses honest facades) · Millow + herb road ·
Veywatch Post (church spur) · Banner Road Shrine · graves + corruption-front
secrets · ruin pockets + Aldenmere approach (vista/gate) · West field/road
network · West sanctuary network (spacing owned by 21). P1 greybox is only a
street+plaza fragment; P2 slice is street→plaza→shrine approach — do not
build Ch1-full scope into P1/P2.

**What one map owes the continent (21 owns macro):** sit at final scale/place
so nothing moves when Ch2 opens; seamless edges to neighbours; danger-band
transition readable before it hurts; discovery/reveal volumes authored
truthfully for 46's map UX; respawn sanctuary placement consumed from 21
spacing; branches cannot grant story flags or fire main beats early (L).

## 9. Topology catalogue (graph shapes)

Declare topology code(s) + mission graph (nodes, edges, locks) before
geometry. "Open area with stuff" is not a topology. Shapes (S, dungeon-design
literature): chain = controlled/tense; hub-and-spoke = agency + mental
anchor; lock-chain+branches = guaranteed spine + exploration; open-with-a-gate
= strongest place, demands landmarks; loop = geography becomes knowledge.

| Code | Shape | Best use | Failure mode |
|---|---|---|---|
| T1 | Chain / arena chain A→B→C | Set-piece, first dungeon, boss approach | Linear/small if overused |
| T2 | Linear-branch braid | Field routes, town streets, chapter spine | Branches rejoining instantly = fake choice |
| T3 | Hub-and-spoke | Plaza, sanctuary hub, capital | Spokes as dead ends; hub as corridor |
| T4 | Hub-with-shortcuts | Dungeon, corrupted zone | Shortcut-per-minute devalues each (Death's Door critique, S) — 1 major shortcut per dungeon/subregion (P) |
| T5 | Loop, far-side gate/drop | Field subregion, death-run shortening | Loop returning nowhere useful |
| T6 | Lock-chain + side branches | Main dungeon per chapter | Meaningless key-fetch tedium |
| T7 | Open-with-a-gate | Small field, ruined district | Confusion without landmarks |
| T8 | Interconnected web | Continent macro-graph only (21) | Mental-map overload at micro scale |
| T9 | Ring + spokes | Continent/region macro (21) | Empty ring travel |
| T10 | Nested hubs (depth ≤3) | Capital→district→dungeon | Lost on mobile resume |
| T11 | Gated shortcut (seen early, opens late) | Shard-form routes | Broken visible-but-unreachable promise |
| T12 | Arena pocket off path | Field encounters, elite | Reads as corridor widening |

Briarford/West stack (P): **T3 town hub + T2 braid streets + T5 loop**
(orchard lane→ford→plaza) **+ T12 arena pockets** outside + **T1/T6 first
dungeon**. Never T8 inside one town. Audit cosmetic branching with the graph,
not the geometry: a chain wearing branches is still a chain (S).

**Gating priority (P):** diegetic soft gates first (corruption density, enemy
band, broken bridge, flooded ford, church checkpoint — reason visible before
the block), ability gates second (shard form opens a *class* of edges
everywhere, logged Hollow-Knight-style), object keys last and rare. Hard
invisible gating contradicts the open-world lock (L).

**Mental-map test (P):** after one visit a tester sketches plaza node →
shrine landmark → ford edge → market district → 2 exits from memory. Buildings
without routes = failed map. Iso note: yaw is locked, so districts need a
silhouette + palette + ground-material triple; compass words won't save you.
At 12 m ortho [superseded → ortho ~9 m] there is no horizon weenie — use **screen-edge pull**: at every
decision node the next goal's cue enters frame within ~1 screen of travel;
chain partial reveals, never two primaries competing in one screen.

**Exploration economy (no gear, L):** reward ladder = shortcut/route
knowledge → sanctuary access → shard insight/lore → crystal material → NPC
vignette → vista. Route and knowledge are first-class rewards. Keep ~1–2
information gaps visible at once (S); vary rewards; reward curiosity, never
punish its absence. Rest is a *place with a verb* (talk/heal/choose/look)
within ~30–60 s after a peak (P); a 10–25 min session = 2–3 sawteeth.

## 10. Arena & encounter-space patterns

Arena = one tactical proposition, 1–2 meaningful choices, not a neutral box;
geometry is the argument (S). Standard arena ≈1–1.5 screens so all telegraphs
(≤3 simultaneous, ≥0.45 s, L) read without camera hunting (P; 50 owns
readability, 07/18 combat/boss rules, 61 composition).

- **Shapes:** circle+centre obstacle (boss/duel, anti-circling) · lane/
  chokepoint widened mid-fight (ambush) · ring (crowd spacing) · open with
  4–6 asymmetric cover clusters (S heuristics, tune in greybox).
- **Form affinity (P):** Dual Blades = close/centre obstacle; Sword =
  lanes/chokepoint; Scythe = ring/crowd. Same box + different enemies =
  failed arena design.
- **Ingress:** staged, 2–4 directions rotated vs corner-camping; never spawn
  behind player or in sanctuary radius/sight/on player (anti-farm, L);
  staging buffer + spawn telegraph (S starting values, tune).
- **Cover spacing** ~one dash apart produces movement; further produces
  camping (S) — size from metrics gym (§11), not by eye.
- Every arena: safe pocket, exit lanes obstacle-free, telegraph contrast
  tested on worst-case ground/lighting (night/corruption tint).

## 11. Map-making production pipeline (brief → shipped)

Order is fixed; detail last (S: blockout validates scale/layout before art;
premature art makes layout changes expensive). Each transition is a named
gate with exit evidence — art cannot start on enthusiasm. Maker never self-QCs code/proof claims; art look = user's verdict (no independent art-QC gate); captures are real-Blazium-renderer, internal, to the user on ask.

**Map contract artefacts (per map/chunk):** `brief.md` (purpose, beats,
entry/exit, quest deps, budget) · graph data (nodes/edges/locks, 56 format
rules) · 2D plan (bubble diagram → scaled plan with height bands) ·
`proto_<map>_greybox.tscn` (disposable) · production chunk scenes + chunk
GLBs + baked navmeshes + MultiMesh partitions · machine validation report
(PASS/FAIL/NOT RUN + build hash) · playtest log · fixed-pose screenshot set.

| Gate | Stage | Exit evidence |
|---|---|---|
| MAP-1 Brief | Purpose, beats, graph v1, topology code, budget, ≥3 reference games | Brief+graph reviewed; unknowns listed |
| MAP-2 Metrics | Metrics gym updated/frozen for this map | Gym walked with real controller; table+gym same change |
| MAP-3 Layout | Bubble → scaled 2D plan, height bands, chunk/streaming boundaries | Plan ≡ graph; seams avoid arenas/POIs |
| MAP-4 Greybox | CSG/primitives in proto scene, real camera/physics | Naive-tester session(s); findings acted on; **layout lock declared** |
| MAP-5 Art equivalence | Final assets replace greybox; ground GLB (53); dressing silhouette→functional→storytelling→micro | Footprint/pivot within tolerance; no unvalidated collision/nav change; proto deleted; no-placeholder validator PASS |
| MAP-6 Systems bake | Collision final, nav per chunk, scatter partitioned, state variants wired | §12 validation suite PASS (or explicit NOT RUN) |
| MAP-7 Lighting+perf | Lights final, HLOD far-ring, occlusion A/B | Device (POCO-class): frame/draw/memory/streaming hitch in 41/52 budgets; screenshots captured |
| MAP-8 Playtest+ship | Naive playtest on production build, telemetry reviewed | No must-fix cluster open; honest PASS/FAIL/NOT RUN digest |

Re-entry: layout change after MAP-4 re-opens MAP-4 evidence for that area;
geometry change after MAP-6 re-runs §12; dressing/lighting after MAP-7
re-captures screenshots. Automated validation makes re-entry cheap — that is
the point.

**Metrics gym (living documentation):** one playable scene with labelled
candidate dimensions — door/gate/alley widths, stair rises, slope limits,
arena radii, dash/telegraph-escape distances, capsule, shard reach per form,
NPC path widths, interact radius, camera visible footprint. Player metrics
are *measured* from the controller (60); building metrics are *decided
standards* (69 grid: slice-prep proposal 2 m planning grid, door ≥1.2 m,
storey 3 m — P, P0-LVL-01 to lock). Metrics change ⇒ gym + table + re-walk
affected maps, same change.

**Authoring split (who owns what):**
- **Blender owns:** ground chunk mesh + hero architecture fused to ground
  (terraces, shrine steps, ford — 53), simplified collision proxy (ramps not
  steps), optional nav/occluder proxies. Import suffixes
  `-col/-colonly/-navmesh/-occ/-occonly/-noimp` do real work, case-sensitive (S).
- **Blazium chunk scene owns:** instanced final buildings/props (69 kit, 41
  pipeline), gameplay markers with stable IDs (spawns, POIs, triggers,
  sanctuary/NPC anchors, cutscene marks 55, interactables 42 — 56 schemas),
  `NavigationRegion3D` + baked mesh, MultiMesh scatter partitions, lights,
  state-variant subscenes, audio emitters.
- Never edit an imported GLB scene directly; wrapper/inherited scene so
  reimport doesn't eat work (S). Chunk GLB re-export ⇒ asset validation (41)
  → nav rebake → map validation (§12) → screenshot regression. No silent swaps.
- Whole-town-one-GLB fails streaming/iteration/merge; per-prop-only fails
  ground coherence. Chunk footprint from **camera footprint + safety ring**,
  not copied first-person cell sizes (P).

**Tool verdicts:** instanced scenes = primary · hand-modelled chunk GLB =
ground/hero · GridMap = narrow grid-snapped modules only, never Ch1 ground
(MeshLibrary items carry no logic; cell-size change misaligns — S) · CSG =
proto scene only · MultiMesh = scatter/repeats **partitioned by chunk ×
material × size class** (no per-instance culling, one LOD per MultiMesh — S;
ProtonScatter editor-only bake target, 56) · nav bake per chunk offline,
regions connect only via similar shared edge, matching `cell_size` (S) ·
occlusion culling = A/B on device, default OFF for open iso until proven
(CPU rasterisation; MultiMesh/CSG not baked as occluders — S, verify) ·
visibility ranges = far-ring chunk proxies, `Disabled` hysteresis not fade
on mobile (P) · automatic mesh LOD default ON (41 owns per-class) ·
LightmapGI candidate indirect-only, bake at MAP-7 not during layout (verify
Mobile renderer/Android/UV2).

**Streaming (20 owns system):** hand-rolled threaded loading
(`load_threaded_request` → status → get; get blocks if unfinished — S);
load/unload rings with hysteresis; direction-biased prefetch; chunk ready
only when visual+collision+nav all live, never visual before collision;
instantiate hitch measured on device (verify). State variants (story ×
time-of-day 72 × corruption 73 × cleansing) as toggled subscenes/data layers,
validated per state, not just default.

**Per-map budgets (consume, don't re-derive):** draw calls ≤120 design / ≤150 target / >300 ship-block (BOUNDARIES single source), ≤250k tris (BOUNDARIES); worst-view test
points declared in brief; instancing list per chunk; sanctuary near cell
centre, boundaries on cell edges + geography (21).

## 12. Automated map validation + playtest evidence

Map-level validation is distinct from asset validation (41). Run headless;
exit non-zero on FAIL; report check counts with a floor so an empty suite
can't pass. **Critical implementation detail (S):** Godot `map_get_path`
returns a path to the *closest possible position* on disconnected meshes —
assert **endpoint within tolerance of target**, never merely non-empty path;
assert `map_get_closest_point` delta small for every spawn/POI. Nav knows
walking, not dashing — pair nav queries with movement-ability probes or
dash-gated goals false-flag.

- **Static:** scenes load; no CSG/greybox/proto in production; marker IDs
  unique/stable/resolvable in graph; no orphan POI/spawn; variant subscenes
  present; per-chunk + worst-view budgets.
- **Nav connectivity:** every graph edge walkable (endpoint tolerance +
  detour-ratio sanity); enemy spawn→arena, NPC home↔work, sanctuary→objective
  per quest state; cross-chunk seam paths; **negative tests** — gated areas
  NOT reachable before requirement met.
- **Physics probes:** ground/slope/headroom at spawns/POIs; dash probes where
  intended; scripted capsule walker along critical path (no stuck/fall);
  sampled navmesh coverage bot (later tier).
- **Streaming:** max-speed boundary traversal — no visual-before-collision,
  no missing nav, hitch in budget, unload frees memory, no reload thrash.
- **Visual regression:** fixed camera poses per district/arena, real
  renderer; machine flags change, human judges quality.
- **Cannot decide:** fun, fairness feel, readability quality, story clarity —
  MAP-4/MAP-8 human playtest owns these.

**Playtest instruments (P):** naive tester (never maker) for wayfinding;
silent observation, interview after; local JSONL telemetry (no service):
session/build/device, chunk enter, objective state, sanctuary reached, death
(pos+cause), stuck-detected, position ~2 Hz, quit point. Analyse funnel +
top-down heatmap vs golden path; clustered deaths/stuck = design bug,
scattered = difficulty (S heuristic). 3 independent testers stuck same spot
= must-fix (P starting threshold). Agent playthrough ≠ fresh player ≠
Neonyne verdict — three separate rungs, never conflated.

## 13. Reference verdicts (adopt / adapt / reject)

- **Hades:** adopt region = one spatial rule + one enemy problem, chamber
  size escalates, small discovery in authored rooms; adapt arena-chain for
  dungeon/corrupted segments with reward preview; reject roguelike
  recombination as world structure.
- **CrossCode/Alabaster Dawn:** adopt town→field→dungeon rhythm, midpoint
  field waypoint, height-layer exploration, settlement state change; adapt
  thinned critical-path puzzles (mobile); reject labyrinth-length dungeons,
  ambiguous height without shadow/edge language.
- **Death's Door:** adopt hub-with-shortcuts default, connective field;
  reject shortcut-per-minute density.
- **Hyper Light Drifter:** adopt consistent secret tell, completion-threshold
  optional content, vista composition; reject wordless navigation, invisible-
  platform secrets in iso.
- **Bastion:** adopt authored stage composition, weapon-teaching level;
  adapt world-assembles → corruption recedes/sanctuary resonance restores
  ground; reject stage-select linearity.
- **Diablo I/II:** adopt fixed town vs dangerous outside, themed level groups,
  waypoint discovery as mini-goal; reject procedural mazes, loot-density
  rewards, door-bottleneck combat.
- **Hollow Knight:** adopt ability-gate graph, district colour identity,
  preview transitions; reject purchasable-map friction, punishing respawn
  scarcity on mobile.
- **Genshin (systems only):** adopt two-tier nodes (minor shrines frequent /
  sanctuaries rare: heal+respawn+reveal+turn-in), effort-matched reward
  tiers; reject icon-density checklist map, waypoint spacing, exploration %.
- **Zelda:** adopt graph-first dungeons, one-form dungeon thesis, attraction
  chaining, triangle masses at iso scale (hide/reveal, over/around); reject
  BotW scale/climb/glide freedom, small-key fetch chains.

**Open decisions:** Briarford sanctuary node identity; ford/orchard/market
invention confirmation (writers); camera pitch phone A/B (−35.264° working);
metrics lock (P0-LVL-01: speed 4.5 vs 5.0 m/s, street/plaza dimensions);
occlusion/LightmapGI device A/B; dungeon length/session split; secret count
per map. **Gates MAP-1…MAP-8: NOT RUN.**
## 14. Sources

- Planning of Video Game Cities (80 Level, Konstantinos Dimopoulos interview):
  https://80.lv/articles/planning-of-video-game-cities
- Level Design Principles: The Complete Guide (GameDesign.gg):
  https://gamedesign.gg/articles/level-design-principles/?utm_source=share&utm_medium=social&utm_campaign=article-share&utm_content=level-design-principles
- Greybox First: A Level Blockout Workflow That Saves Months of Rework
  (GameDesignerX):
  https://gamedesignerx.com/blog/greybox-first-a-level-blockout-workflow-that-saves-months-of-rework
- Level design skill summary — blockout workflow, metrics, gating (Skillopedia):
  https://www.skillopedia.ai/skills/level-design-gamedev-skills
- Alabaster Dawn press kit (Radical Fish Games):
  https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Alabaster Dawn preview (Gamesurf):
  https://www.gamesurf.it/en/previews/game/alabaster-dawn-a-preview-of-crosscode-s-successor
- What Makes a Virtual City Feel Lived-In (GamersDen):
  https://gamersden.tv/blog/2026/06/02/what-makes-a-virtual-city-feel-lived-in/
- How to Create a Fantasy Town That Feels Alive (The Quest Ledger):
  https://thequestledger.com/articles/how-to-create-a-fantasy-town-that-feels-alive.html
- Encounter Design (Hayao Design Codex):
  https://hayao.dev/docs/codex/system-encounter-design
- Camera3D class reference (Godot Engine documentation):
  https://docs.godotengine.org/en/4.0/classes/class_camera3d.html
- Godot orthographic follow camera skill summary (Skills Library):
  https://sokolinski.com/skille/en/s/godot-orthographic-follow-camera-b8e4b6
- Godot Isometric Tilemap: TileMapLayer Setup in Godot 4 (2D branch only):
  https://www.spritegenai.com/blog/godot-isometric-tilemap/
- Isometric Tileset Godot 4: Setup, Heights and Y Sort (2D branch only):
  https://gridwright.dev/blog/isometric-tileset-godot-4/
- Dungeon/topology design, mission graphs (GameDesign.gg):
  https://gamedesign.gg/articles/dungeon-design/
- Pacing in level design (GameDesign.gg):
  https://gamedesign.gg/articles/pacing-in-level-design/
- Open world design principles (GameDesign.gg):
  https://gamedesign.gg/articles/open-world-design-principles/
- Lynch/weenies in game worlds (Zach Simms):
  https://www.zachsimms.com/writing/worldbuilding/game-worlds/
- BotW triangle rule lessons (Game Developer):
  https://www.gamedeveloper.com/design/5-design-lessons-learned-from-i-the-legend-of-zelda-breath-of-the-wild-i-
- Hades level design (Kotaku):
  https://kotaku.com/hades-level-design-is-less-random-than-it-seems-1845254545
- Hollow Knight ability-gated world map:
  https://teemo.dev/game-design/hollow-knight/systems/ability-gated-world-map/
- CSG tools, prototyping-only (Godot docs):
  https://docs.godotengine.org/en/stable/tutorials/3d/csg_tools.html
- Using GridMaps (Godot docs):
  https://docs.godotengine.org/en/latest/tutorials/3d/using_gridmaps.html
- Navigation meshes (Godot docs):
  https://docs.godotengine.org/en/4.2/tutorials/navigation/navigation_using_navigationmeshes.html
- Using MultiMesh (Godot docs):
  https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html
- Occlusion culling (Godot docs):
  https://docs.godotengine.org/en/4.3/tutorials/3d/occlusion_culling.html
- Visibility ranges (Godot docs):
  https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
- Background loading (Godot docs):
  https://docs.godotengine.org/en/4.4/tutorials/io/background_loading.html
- Import node-type customization / suffixes (Godot docs):
  https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html
- Automated reachability testing, Go-Explore (arXiv):
  https://arXiv.org/abs/2209.00570

## 15. City/town morphology + level integration (2026-12-28)

Ownership: 06 town morphology + single-map level integration; 21 macro
size/spacing (§20), 53 terrain production (§18), 47 NPC behaviour,
69 building kit, 43 occlusion. Numbers = Eclipsia proposals, gates NOT RUN.

### 15.1 Morphology before placement (why placement felt weird)
Order is law: **site reason → streets → blocks → plots → frontages →
buildings → props**. Placing finished houses on grass, then roads around
them, reads random/grid however good the models are.
- Site first: water/crossing/road junction, dry/defensible ground,
  market/shrine, productive hinterland. Every settlement answers
  "why here, who feeds it, where does waste/water go?"
- One street system: primary gate→market→shrine; secondary distribute;
  lanes serve plots; alleys only as real shortcuts/service. Hierarchy
  reads in width + surface + enclosure + frontage activity + height,
  not width alone. No blind main street, no purposeless dead end.
- Blocks then plots: buildings on street edge of narrow burgage-like
  plots (residence/work front, yard/garden/stable behind). Interior of
  block = yards, never a second hidden row of fronts.
- Frontage contract: shared build-to line, doors/windows/work facing
  street, ≥75% active frontage primary/plaza, ≥60% secondary, no blank
  primary wall >4 m, opening every 3–5 m. Backs/side walls never face
  a main street.
- Plaza = outdoor room: enclosed 3–4 sides, entries near corners,
  centre traversable, stalls/well/seating at edges or defined islands;
  height:width ≈1:2–1:3.5. Empty circle = FAIL.
- Skyline: tallest ordinary near market/primary, falling to fringe;
  one civic/sacred accent; vary ridge/storeys inside one material/pitch
  family. Foreground (camera-side) buildings one storey lower where
  possible; occlusion fade only what actually blocks Elyra (43 owns).
- Growth layers: tight irregular old core, straighter exit-road plots,
  infill/subdivision near centre, larger farm plots at fringe. Same-age
  districts = artificial.
- Services by threshold + nuisance: daily central (well/bakery/market),
  inn/stable near gate, mill on water, smithy accessible but
  fire-separated, tannery/slaughter/dyeing downstream/downwind edge,
  shrine elevated/quiet but visible. Every village having every service
  = FAIL.

Briarford-scale proposal: primary 7–9 m building-to-building (4.5–5.5 m
clear), secondary 5–6.5 m, lane 3–4 m, alley 2–2.6 m; block 30–50×20–32 m,
perimeter <160 m; shop plots 5–8×12–20 m, house 7–11×14–24 m, civic/inn
= 2–3 plots with subdivisions visible; building front 45–70% of plot
depth; plaza 18–28 m, eaves 6–10 m; heights fringe 3.5–6 m, centre
6–9.5 m, inn 9–12 m, shrine/tower 14–18 m; clear path ≥2.2 m, collision
inset ≥0.35 m from visual walls/props (clipping is a defect, never
"normal" to ship).

### 15.2 Level integration: beats, sightlines, loops, pacing
- Zone beat sheet: arrive → orient → choose → fight/explore → reward →
  NPC/quest change → exit sightline. New enemy/skill: solo-safe → pair
  → mixed roles → twist; ≤3 melee + 2 ranged simultaneous attackers on
  touch until device proof. Never spike combat + navigation together.
- Quest legs: accept→first objective ≤60 s, leg ≤3 min, return by
  shortcut/state change not identical backtrack; early concurrency
  1 main + ≤2 side. Hub return must change NPC/dialogue/stock/route/state.
- Sightlines: beacon (region) / landmark (zone) / affordance (immediate).
  At each junction correct continuation + one optional temptation
  distinguishable within one screen without marker. Enemies visible
  ≥2 s before first possible damage; no off-screen first hit, no
  foreground-roof ambush. Frame exit/reward before fight ends; test
  marker-off first.
- Loops: micro 1–3 min, sanctuary excursion 5–10 min, region shortcut
  saves ≥50% or ≥2 min, opens from far side. Forced backtrack >60 s
  needs new encounter/state/route or cut. Dead end = reward/lore/boss/
  vista only. Optional branch 30–90 s, reward/danger visible at mouth,
  rejoins forward.
- Pacing: encounter 45–90 s, elite 2–4 min, valley 20–45 s after peak;
  decision/POI/reward/reveal every 20–40 s traversal, no >90 s empty,
  no >3 combat beats without choice; peak every 4–6 min; stopping point
  every 10–15 min; death→control ≤10 s, death→retry ≤60 s.
- Navigation tiers: main easy (≤1 wrong turn/leg, ≤1.5× optimal time),
  side moderate (≤2 wrong turns), secret hard (≤40% unaided, clue fair
  in retrospect). Test forward AND reverse.

### 15.3 Gates CT1–CT4 (NOT RUN)
CT1 morphology plan labels hierarchy/blocks/plots/frontages/yards/growth
before assets; frontage % + blank-wall measured. CT2 section/occlusion:
walk every primary/secondary route in-engine, Elyra/doors/NPCs/exits
readable, zero clipping. CT3 heatmaps (position/death/dwell/path/funnel/
quit, 2 m grid, 8–12 fresh testers): ≥90% next objective marker-off,
path ≤1.4× intended, fork dwell ≤8 s median, ≥25% deaths in one cell =
investigate, funnel drop >20% = blocker, POI <20% visited = signal/cut.
CT4 skyline/logic: centre→edge gradient + one accent from all approaches;
each service catchment/supply/waste/water/access recorded.

Sources: https://80.lv/articles/planning-of-video-game-cities ·
https://docs.bestia-game.net/docs/server/world/town-layout/ ·
https://www.arch2o.com/urban-design-streets-blocks-public-realm/ ·
https://pmc.ncbi.nlm.nih.gov/articles/PMC6427127/ ·
https://gamedesignerx.com/blog/signposting-without-waypoints-guiding-players-with-landmarks-light-and-sightlines ·
https://soulsdle.eu/guides/dark-souls-1-level-design/ ·
https://gamedesignerx.com/blog/ten-events-worth-logging-instrument-your-prototype-before-the-next-playtest
