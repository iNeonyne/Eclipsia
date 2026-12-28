# 26 — Procedural Generation (PCG): Authored World, Generated Dressing

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


Researched 2026-12-27 for Eclipsia: open connected continent, 3D isometric
action RPG (task direction 2026-12-27; note master directive text still says
pure 2D — flag, do not silently resolve), Blazium 0.9.149/GDScript,
Android mobile-only (no desktop), hand-authored ordered main quest, 5 regions, Briarford
first, no conventional gear. Canon/master + workflows 06/19/20/21 win on
conflict. Labels: **L** = locked/canon/task direction, **S** = sourced
general practice, **P** = Eclipsia proposal/budget — validate in greybox,
headless tests and on device; never quote P as proven.

Cross-refs: 06 level/town, 07 combat, 08 mobile performance, 17 enemy AI,
19 economy/progression, 20 save/streaming, 21 world/open world.

---

## 1. Verdict in one page

**Eclipsia PCG is a production tool, not a per-player world generator (P,
strong recommendation).**

- One fixed continent, same geography for every player (L: authored main
  quest, named towns/regions, sanctuary chain, story beats at named places).
  A different map per save would break quest staging, landmark navigation,
  guides/playtest comparability and canon geography for near-zero gain in a
  story RPG (S: hybrid pattern — authored spine, procedural flesh).
- Generate **offline in the editor/headless bake**, inspect, hand-polish,
  then ship baked cell data. Runtime generation is allowed only where
  variation is the point and failure is harmless: ambient scatter respawn
  detail, encounter composition inside an authored anchor, loot rolls,
  weather/ambient life (P).
- PCG fills coverage; authors own meaning. "Generate the forest, hand-place
  the cabin" (S). Every system gets an explicit authored/generated boundary
  before code is written (S).
- Deterministic always: same inputs → byte-identical placement data, on
  every machine, regardless of visit/load order (S). Determinism buys
  reproducible bugs, golden tests, tiny saves (seed + deltas) and streaming
  unload/reload with no state loss.
- No generator ships without a validator. Generation without constraints
  is noise; validation/repair is half the system, not a polish step (S).

### 1.1 Authored vs generated boundary (the contract)

| Layer | Authored (human) | Generated (PCG) | Forbidden |
|---|---|---|---|
| Continent shape, coast, region borders | Paper map, macro heightmap, 5 region identities (L) | Detail noise, erosion, micro-relief inside authored masks | Random continent/region layout per save |
| Main quest, chapters, bosses, cutscene staging | 100% authored (L) | Nothing | Procedural main-quest objectives/order |
| Capitals, Briarford, named villages, sanctuaries | Layout, districts, streets, landmark, NPC/service placement (06) | Dressing scatter, prop variants, crowd/ambient routines inside authored zones | WFC/random town layout for named towns |
| Roads/paths between named places | Route intent, endpoints, bridges/fords, gating | Least-cost path smoothing, roadbed carve, roadside dressing | Roads that reroute story geography |
| Terrain surface | Height bands, cliffs, terraces, arena/town pads | Splat/material masks from slope/height/moisture/curvature, detail noise | Noise terrain that moves a pad/arena/quest site |
| Vegetation, rocks, ground clutter | Ecotope rules, density painting, keep-clear zones, hero trees | Deterministic scatter (Poisson/jittered grid), variant/rotation/scale/tint | Scatter in plazas, arenas, door swings, quest staging |
| Ruins, camps, shrines, POIs (unnamed/optional) | Template atoms (hand-built), tier, reward class | Which template, where (solver), rotation, dressing, guard composition | Fully random POI geometry; POI on main-quest critical path without author review |
| Encounters (field) | Anchor points, danger band, allowed roster, budget cap | Composition within budget, spawn offsets, respawn variation | Unbounded director spawns; >6 enemies / >3 telegraphs (L, canon §32 via master) |
| Boss/elite/story fights | 100% authored | Adds only if authored table says so | Scaled/randomised boss moveset or level (19) |
| Loot | Reward classes, caps, one-time vs repeatable (19) | Weighted rolls inside class, consumable/coin amounts in band | Gear drops (L: no conventional gear), farmable essence faucet |
| Side/repeatable activities | Template, writing, reward, cooldown | Target selection from authored pool, location from authored anchors | Procedural dialogue/quest text for named NPCs |
| Names, lore, dialogue | Authored | Ambient bark selection (shuffle bag) only | Generated canon/lore presented as authored truth |
| Weather, ambient life, particles | Region profiles | Seeded scheduling/variation | Weather that blocks quest readability/telegraphs |

Rule of thumb (S+P): if the player will **remember it, navigate by it, or
the story depends on it** → authored. If the player should feel **coverage,
density and natural variation** → generated. If in doubt, author the atom,
generate the arrangement.

---

## 2. PCG method taxonomy — what to use where

PCG families (S: Shaker/Togelius/Nelson; Hendrikx survey): constructive
(one pass, fast, no guarantees), generate-and-test / search-based (make
candidates, score, keep/repair), constraint-based (declare valid, solver
finds it), grammar-based (rewrite rules), learning-based (PCGML — **not for
Eclipsia**: no training corpus, no licence/quality control, offline only
even in research; skip).

| Method | How it works | Eclipsia use | Do NOT use for | Cost/risk |
|---|---|---|---|---|
| Noise fields (Perlin/simplex/value/cellular, fBm, ridged, domain warp) | Smooth coherent randomness; layered octaves | Terrain detail, moisture/temperature/corruption masks, density variation, splat blending | Town layout, quest logic | Cheap; raw noise looks like noise — needs masks/erosion (S) |
| Heightmap + erosion (hydraulic/thermal) | Droplets carve valleys; talus softens cliffs | Offline terrain polish inside authored macro shape | Runtime; near pads/roads (mask out) | Offline minutes OK; runtime no |
| Density maps + ecotopes (Horizon pattern) | Rules read height/slope/moisture/road/paint maps → density per asset; ecotope bundles a biome's kit (S) | **Core scatter system** for all 5 regions | Gameplay-critical placement | Needs painted masks + rule tuning; very art-directable |
| Poisson-disk / blue noise (Bridson) | Min-distance points, even but irregular (S) | Trees, rocks, POI spacing, spawn points | Dense grass (too even = park look, S) | O(k·n); chunk-border handling needed |
| Jittered grid + hash threshold | One candidate per cell, jitter, keep if hash < density (S, Horizon dithering) | Grass, clutter, cheap chunk scatter; trivially deterministic per cell | Hero props needing exact spacing | Cheapest; slight grid ghost if jitter too small |
| Parent–child clustering | Cluster centres (Poisson), children scattered around with falloff | Forest groves, rock fields, mushroom/herb patches, ruin rubble | Uniform coverage | Fixes "park" evenness of pure Poisson (S) |
| Weighted tables + shuffle bag + pity | Weighted pick; bag = each option once per round; pity raises chance after misses (S) | Loot, encounter composition, barks, ambient events | One-time story rewards (author them) | Tiny code; must save bag/pity state if it must persist |
| Budget/knapsack composition | Price enemies, spend budget ≤ cap (S) | Field encounter composition at authored anchors | Boss/story fights | Needs honest enemy costs (07/17) |
| Director (intensity pacing) | Track stress, build-up → peak → fade → relax (S, L4D pattern) | **Lite version only**: respawn timing/ambient pressure between authored beats | Replacing authored encounter placement in story areas | Full director fights authored pacing; keep leashed |
| Least-cost path (A* on cost field) | Cost = slope/water/cover; smooth spline; carve bed (S) | Road/path refinement between authored endpoints, trails to POIs | Deciding where towns/regions are | Carve must respect pads/bridges; validate grade |
| Graph grammar / template assembly (Spelunky/Diablo pattern) | Hand-authored rooms/atoms, generated layout + guaranteed path (S) | Optional ruin/cave interiors, camp variants | Open-world geography, named towns | Needs enough atoms or repetition shows fast (S) |
| Wave Function Collapse (WFC) | Constraint propagation over tile adjacency; lowest-entropy first (S) | **Narrow**: field parcels/fences, ruin wall dressing, interior floor/wall detail, texture variation — offline, with repair pass | Town layout, roads network, anything needing global structure (WFC is local; roads don't connect, S) | Contradictions, homogeneity/overfit; needs backtrack/restart + connectivity validation (S, Caves of Qud lesson) |
| Cellular automata | Neighbour rules iterated | Cave/ruin interior roughening, corruption edge lobing (offline mask) | Terrain macro, towns | Easy to make mush; always follow with cleanup/connectivity |
| L-systems / shape grammars | Rewrite rules grow branching structures | Offline asset variants: trees, dead trees, crystal/corruption growths, banner/stall variants | Runtime world layout | Asset-pipeline tool (Blender/headless), not gameplay |
| Voronoi/Delaunay | Partition space by nearest seed | Region sub-zones, territory/encounter zones, field parcels | Visible borders (must be masked/perturbed) | Straight edges read artificial unless warped |
| Search-based / evolutionary | Generate many, score with fitness, iterate | Offline tuning aid: scatter parameter search vs density/readability metrics | Runtime; "fun" as fitness (trap, S) | Only as good as the metric; keep human in loop |
| Mixed-initiative tools | Designer + generator take turns; live meters/preview (S) | **Editor tooling goal**: paint mask → scatter preview → lock/hand-edit → rebake | — | Best quality/cost ratio for a small studio |

**Selection rule (P):** prefer the dumbest method that passes validation.
Noise + masks + Poisson/jitter + weighted tables cover ~90% of Eclipsia.
WFC, grammars and search are specialist tools with named tickets, never
defaults.

---

## 3. Seed architecture (determinism contract)

### 3.1 Principles (S)

1. **Seed is a contract, not a number.** Output = f(seed, generator
   version, parameter set, authored masks). Change any input, output may
   change — so version all four and record them (S).
2. **No global randomness in generation.** Never `randf()`/`randi()`/
   `randomize()` inside a generator. One seeded `RandomNumberGenerator`
   per generator/stream, passed in explicitly (S, Godot docs: per-instance
   seed/state).
3. **Streams, not sequences.** Each system gets its own stream derived by
   hashing `(world_seed, system_salt, chunk/anchor_id)` so changing tree
   scatter never reshuffles loot, ore or encounters (S: salt separation).
   Order-independent, position-addressable randomness: a chunk's content
   must not depend on which chunks were generated before it.
4. **Draw before you reject.** Each candidate draws all its random numbers
   whether or not it survives rules, so adding a rule doesn't reshuffle
   every later candidate (S, chunked scatter pattern).
5. **Canonical owner for cross-border features.** A feature belongs to
   exactly one chunk (by origin/anchor); neighbours never re-emit it.
   Overhang is fine; duplication/missing is the bug (S).
6. **Quantise before deciding.** Placement-critical comparisons (in/out,
   tile assignment) on quantised/fixed inputs; float drift across
   CPU/compiler can flip borderline cases and move a coastline (S).
   Keep world coords compact (±2 km proposal in 20) — helps here too.
7. **Golden tests.** Hash of generated placement data for fixed seeds/
   chunks stored in repo; CI/headless test fails if hash changes without
   an intentional `generator_version` bump (S).

### 3.2 Eclipsia seed scheme (P)

```text
world_seed        : int, FIXED for shipped continent (e.g. chosen once,
                    recorded in world manifest; not per-save)
generator_version : int per system (terrain/scatter/encounter/loot...)
param_hash        : hash of the .tres/JSON parameter resource used
stream_seed       = hash(world_seed, system_salt, chunk_x, chunk_z,
                         generator_version)   # integer mix, documented
anchor_seed       = hash(world_seed, system_salt, stable_anchor_id)
runtime_seed      = hash(save_id, system_salt, anchor_id, respawn_count)
                    # only for runtime variation (loot/encounters);
                    # save_id makes saves differ, anchor keeps it stable
                    # across reloads of the same encounter instance
```

- Salts are named constants in one registry (`PCG_SALT_SCATTER_TREES`, …),
  never magic numbers inline; adding a system = adding a salt, never
  reusing one.
- Stable IDs everywhere (20): chunk `Vector2i`, anchor/POI/chest IDs are
  authored strings (`west_briarford_well_01`), never array indices that
  shift when content is inserted.
- Save file stores: `world_seed`, `generator_version` per system,
  `save_id`, plus **deltas only** (opened chest, dead elite, collected
  cluster) — never generated placement lists (20). If a patch bumps a
  generator version, old saves keep old version for already-visited
  content or migrate explicitly; never silently reshape explored world (S).
- Debug overlay (dev builds): world seed, chunk coords, stream seed,
  generator versions, density/rule visualisation toggles. A bug report
  without seed+chunk+version is incomplete (P).

### 3.3 Bake vs runtime decision (P)

| Content | Bake offline (ship data) | Runtime deterministic regen | Runtime varied |
|---|---|---|---|
| Terrain height/splat, roads, pads | ✅ primary | — | — |
| Trees/rocks/clutter scatter | ✅ per cell (MultiMesh transforms) | Fallback if bake size hurts: regen from stream seed on cell load, must match golden hash | — |
| POI/ruin/camp placement | ✅ solver offline, author-reviewed | — | — |
| Encounter anchors/roster/budget | ✅ authored data | Composition from anchor seed (same every visit until cleared) | Respawn composition varies by respawn_count |
| Loot in chests (one-time) | ✅ authored class, roll at bake or first open from anchor seed | ✅ anchor-seeded roll | — |
| Enemy drops, gathering nodes | — | Node placement baked | Roll per kill/harvest, pity/bag state in save |
| Ambient life/weather | Profiles authored | — | ✅ seeded schedule |

Bake size check (P): transforms are small (position+rotation+scale+variant
≈ tens of bytes/instance); even 100k instances is a few MB. Prefer bake;
regen only if measured package/streaming cost says otherwise. Either way
the **data** is identical — bake is just cached generation.


---

## 4. Terrain generation

Pipeline (S: multi-stage, each stage refines previous; designer shapes
blend with noise so terrain serves gameplay):

```text
L0 authored macro heightmap (paper map → sculpted/imported heightfield:
   coast, region plateaus, mountain spine, river valleys, town terraces)
L1 detail noise: fBm simplex (rolling), ridged (peaks), domain warp
   (organic coast/valley edges) — amplitude masked by L0 slope/region
L2 erosion offline: hydraulic (valleys, fans) then thermal (talus),
   masked OUT of pads/roads/arenas/town terraces
L3 hydrology: flow accumulation → rivers/streams/lakes; authored river
   courses win; generated tributaries only
L4 gameplay carve: town/arena/sanctuary pads flattened, roadbeds graded,
   stairs/ramps at authored crossings, cliff edges sharpened/readable
L5 surface masks: splat weights from height+slope+moisture+curvature+
   flow+region+corruption+road distance; biome blend with ecotone width
L6 validation: slope/traversability classes, pad flatness, road grade,
   water level, nav connectivity (see §10)
```

Rules:
- **Macro is authored, detail is generated.** Noise alone gives anonymous
  hills and moves gameplay-critical ground (S). Amplitude of L1 → 0 inside
  authored pads and near quest staging (mask with falloff, not hard edge).
- Heightmap limits: one height per XZ — no caves/overhangs from terrain
  (S). Caves/ruin interiors are authored/template scenes linked from cells
  (20), terrain only provides the entrance dressing.
- Slope classes drive everything (S pattern, thresholds P — lock from
  Elyra controller metrics, 06): buildable / walkable / steep-slow /
  cliff-impassable. Derive once, store as mask; scatter, roads, encounters
  and nav all read the same classification. Validate traversal **before**
  placing anything.
- Biome ≠ district (21): biome from elevation+moisture+temperature
  (Whittaker-style lookup, S) blended over ecotones with noise-perturbed
  borders — never a hard threshold line (S). District/culture layer is
  authored per region/town and multiplies over biome.
- Corruption is a mask with canon law: lobed pools, ash buffer, density
  rising toward source; **never in Briarford plaza** (L). Cellular/noise
  lobing offline; authored sources and safe zones.
- Rivers: authored main courses (they gate regions, carry bridges/fords);
  generated detail = banks, tributary streams, wetness mask feeding
  vegetation density (willows/reeds near water, S ecotope logic).
- Iso readability: terrain must read at gameplay zoom — terraces, cliff
  faces and height steps legible, no micro-noise that shimmers or hides
  telegraphs. Combat ground stays flatter/clearer than travel ground (07).
  Screenshot in real renderer at gameplay camera (master ruling 1).

Godot/Blazium notes (S): `FastNoiseLite` (simplex smooth default;
perlin/cellular/value; fractal octaves/lacunarity/gain; domain warp;
`get_noise_2d` ≈ −1..1) for masks/detail; terrain mesh via `ArrayMesh`/
`SurfaceTool` per cell with shared material; collision via
`HeightMapShape3D` or trimesh per cell — measure on device, prefer the
cheaper that matches visual height exactly where Elyra walks. Verify API
names against Blazium 0.9.149 docs/build, not only upstream Godot.

---

## 5. Regions & ecotopes (5 regions)

Each region = authored identity sheet (21) + one or more **ecotopes**:
rule bundles saying which assets belong, at what density, under which
height/slope/moisture/corruption conditions, with what tint/scale range
(S: Horizon ecotopes + density maps). Artists/designers paint density and
keep-clear masks; rules do coverage; moving a road updates vegetation
around it automatically because road mask feeds the rules (S).

Proposal ecotope starter set (P — writers/level lead confirm culture
details; species concentrated, never exclusive, dragons East excepted, L):

| Region | Identity anchor (L) | Ecotope sketch (P) | Scatter signature | Danger/corruption |
|---|---|---|---|---|
| West (humans/battlefield) | Aldenmere, Briarford, Millow, Veywatch | Orchard/hedgerow, wheat stubble, battlefield scar (sparse, ash, broken props) | Orchard trees in rows-gone-wild, fences, carts, banner poles; Briarford dressing only | Low; corruption absent near Briarford, first traces at scar |
| South (beastfolk) | Capital + villages TBD (owner: 21 macro/world + 59 lore; unblock: region naming decision) | Wetland/reed, warm forest, riverine | Dense undergrowth, boardwalk props, hanging charms | Mid; water hazards |
| East (dwarves/dragons) | Capital + villages TBD (owner: 21 macro/world + 59 lore; unblock: region naming decision) | Highland rock, pine, mine spoil, dragon-scorch | Boulders, pines, ore/crystal outcrops, terraced stone | High; scorch + corruption pockets |
| North (elves) | Capital + villages TBD (owner: 21 macro/world + 59 lore; unblock: region naming decision) | Cold forest, snowline, still lakes | Tall conifers, pale stone, sparse elegant props | Mid-high; weather readability |
| Center (mixed/artificial, ruined Threnos) | Ruined divine capital | Marble ruin, crystal growth, ash/corruption gradient | Broken columns, white crystal (Elyra/sanctuary law — careful), rubble fields | Highest; corruption source gradient |

- Transition corridors between regions are authored routes with blended
  ecotope weights (soil, rock silhouette, species frequency, road quality
  change over distance, 21) — generator interpolates, author chooses where.
- Per-region kit lists are finite and budgeted (03/04): variants per asset
  class counted in §11 anti-repetition audit. A region that is a recolour
  of another fails QC (21).
- Density follows route/danger/elevation (21): dense near water/towns,
  sparse on scars/ridges; empty stretches get geography/weather/sound,
  not decoration spam.

---

## 6. Towns (Briarford first) — PCG on a leash

Named towns are authored (06: districts, curved main street, loops,
landmark, entrance reveal, NPC routes/services). PCG roles only:

1. **Dressing scatter** inside authored zones: barrels, crates, firewood,
   market clutter, garden plants, stones — density-painted, keep-clear
   masks for streets/doors/plaza/quest staging/NPC routes. Variant,
   rotation, tint from stream seed; hand-lock any instance that matters.
2. **Building variants**: modular kit (03) assembled by authored plot
   assignment; generator may propose roof/wall/trim/awning combinations
   from culture-legal sets, author approves per building. Consistency law:
   same culture kit, no random heraldry/colours (canon: navy banner, small
   red cross in West; white crystal = Elyra/sanctuary only).
3. **Ambient life**: crowd/NPC routine variation, animals, smoke, laundry,
   birds — seeded schedules inside authored routes/zones; never block
   doors, counters or quest NPCs.
4. **Unnamed hamlets/farmsteads** (optional, later chapters): template
   plots + solver placement along roads near water/flat ground (settlement
   scoring: water, flat, shelter, road, defence — S), author-reviewed
   before bake. Named villages (Millow, Veywatch) stay authored.

Explicitly not: WFC town layout, random street graphs, procedural NPC
identities/quests in named towns. WFC's local rules don't produce a town
centre, connected street network or entrance reveal (S) — those are the
design.

---

## 7. Scatter system (vegetation, rocks, props, clutter)

### 7.1 Placement rules (every candidate, in order)

```text
candidate point (Poisson / jittered grid / cluster child)
  → density test: hash01 < density(x,z)   [density from ecotope rules]
  → slope/height/moisture/corruption bands for this asset class
  → keep-clear masks: roads+shoulder, pads, plaza, arena, doors,
    quest staging, sanctuary radius, NPC routes, water (unless aquatic)
  → footprint test: oriented footprint vs occupied buffer; trunk/canopy
    spacing vs already-accepted neighbours (spatial grid)
  → sightline/telegraph test in combat zones: no tall occluder inside
    arena radius / telegraph readability cone (07)
  → accept: variant, yaw, scale (gaussian, clamped), tint, lean
    (slope-aligned rocks; trees mostly upright with small lean)
```

Priority order prevents conflicts (S): reserve roads/pads/buildings first,
then hero props/POIs, then trees, then undergrowth, then clutter. Later
layers read the occupied buffer stamped by earlier layers.

### 7.2 Distributions by asset class (P)

| Class | Distribution | Spacing/variation |
|---|---|---|
| Hero trees, landmark rocks | Authored positions | Hand-checked silhouette/sightline |
| Forest trees | Cluster centres (Poisson) + children falloff; species by moisture/height | Min trunk distance per species; scale/tint variation; canopy gaps |
| Undergrowth, ferns, flowers | Jittered grid + density hash; denser in shade/near water | Small scale jitter; tint patches (low-freq noise) not per-instance rainbow |
| Grass | Jittered grid, MultiMesh, short visibility range | Density by moisture/road distance; trampled near paths (mask) |
| Rocks/boulders | Poisson, slope/height biased; talus clusters at cliff bases | Slope-aligned, buried fraction varies; size by slope |
| Ruin rubble, battlefield debris | Cluster around authored source, falloff | Story props authored; generic rubble generated |
| Town clutter | Zone-painted density, plot-relative anchors | Culture kit only; no clutter in keep-clear |
| Gatherables (herbs/ore) | Poisson with min spacing + respawn anchors | Visible but not farmable loops (19); stable IDs |
| Crystal/corruption growths | Along corruption mask gradient, cluster | Canon colour law; never decorative white crystal |

Pure Poisson alone looks like a park — too even (S). Natural read comes
from clustering + density variation + species/size mix + gaps. Tune with
screenshots at gameplay zoom, not top-down debug views alone.

### 7.3 Rendering/collision (S+P, with 08/20)

- One `MultiMeshInstance3D` per **cell × asset kind × LOD band**. A single
  world-wide MultiMesh defeats culling and per-instance LOD (S: Godot
  draws all instances at one LOD, culls node as whole). Cell ≈ LOD0
  distance scale; visibility ranges (`GeometryInstance3D`) with margins,
  fade disabled by default (transparent fade costs, S).
- Instance colour/custom data for tint + wind phase; shared materials;
  shadows only near ring (20).
- Collision: no physics body per tree. Trunk/rock blocking via spatial
  grid lookup or merged static shapes per cell for large blockers only;
  small clutter non-colliding (S pattern). Navmesh must agree with
  blockers — bake nav after scatter, validate (§10).
- Contact grounding: sink fraction per class, contact shadow/AO blob or
  terrain darkening mask under canopy/rocks; floating/sunk props fail QC.
- Budgets per cell (instances, triangles, draw calls) in cell manifest
  (20); generator reports counts and fails bake over budget — density is
  tuned to budget, not wished.

---

## 8. POIs, ruins, camps, optional interiors

- **Atoms authored, arrangement generated** (S hybrid): hand-build template
  POIs (shrine, camp, ruin fragment, battlefield vignette, hidden cache,
  elite lair) with declared footprint, entrance direction, tier, reward
  class, guard budget, story tags, exclusion tags.
- **Placement solver offline** (generate-and-test): candidates scored by
  route distance (visible-but-off-road), spacing to other POIs/towns
  (Poisson min distance by tier), terrain fit (slope/water), region/danger
  band, attractor chain (21: next goal visible), not on critical path
  unless authored. Reject/repair until constraints pass; author reviews
  final map before bake. Every placed POI gets stable ID + delta state.
- Density in minutes, not km² (21): micro-beat / minor POI / major POI
  cadence along routes; solver enforces min/max spacing along route graph,
  not just Euclidean distance.
- Optional interiors (ruin/cave): template rooms assembled with guaranteed
  entrance→reward path (Spelunky/Diablo pattern, S); WFC/cellular only for
  wall/floor dressing inside authored topology; connectivity + reward
  reachability validated; boss/story interiors fully authored.
- Environmental storytelling vignettes are authored atoms with generated
  dressing variation — random props do not tell a story (S).

---

## 9. Encounters & loot (no gear)

### 9.1 Encounters

- **Anchors authored**: position, trigger radius, danger band (19 regional
  scaling), allowed roster, budget cap, respawn rule, story flags.
  Composition generated inside budget: price each enemy (threat cost from
  07/17: HP, telegraphs, mobility, special), spend ≤ cap, composition
  rules (max elites, required role mix, no duplicate special beyond cap,
  telegraph concurrency ≤3, total alive ≤6 — L).
- Scale composition before stats (19): higher band adds variant/role, not
  just HP. Bosses/elites/story: authored fixed (19).
- Spawn placement: authored spawn points or ring offsets validated on
  navmesh, outside camera pop-in where possible, never inside geometry/
  scatter blockers, ingress readable (07). No spawning in towns/sanctuary
  radius; corruption/danger signalling diegetic (21).
- **Director-lite (P)**: only between authored beats in open field —
  intensity from damage taken/time since combat/enemies alive; states
  build-up/peak/fade/relax with relax floor guaranteed (S L4D pattern);
  may delay/advance **respawn/ambient** encounters, never inject into
  authored fights, towns, or quest staging. If it fights pacing in
  playtest, cut it — authored anchors alone are sufficient.
- Respawn: resting at sanctuary respawns normal field encounters (19),
  composition re-rolled from `runtime_seed` with anti-repeat (no identical
  composition twice in a row at same anchor, P); elites/bosses/quest
  targets do not respawn. Diminished rewards after first clear (19).

### 9.2 Loot without gear (L + 19)

Reward classes only: crystal essence (capped/one-time mostly), coin,
consumables, lore/map items, cosmetics, sanctuary restoration materials.
No weapons/armour/stat gear drops — forms/crystals are progression (L).

| Source | Roll type | Anti-frustration / anti-farm |
|---|---|---|
| Chest / hidden cache (one-time) | Authored class; amount in band from anchor seed | Stable across reload; delta = opened; never reroll by save-scumming (seed fixed per save+anchor) |
| Elite/boss first kill | Authored essence amount (19 shares) | One-time; respawn rite diminished catch-up only |
| Field enemy drop | Weighted table (consumable/coin/material) | Shuffle bag per region for material variety; pity for rare material; diminished after sub-area clear |
| Gatherable node | Authored yield class, small variation | Respawn timer/rite; spacing prevents farm loop; flavour, never required (19) |
| Repeatable activity | Authored reward, capped per chapter budget | Cooldown + chapter source/sink gate (19 §5.3) |

- Weighted tables: relative weights, cumulative/binary search if large;
  simulate 10k rolls in test and assert frequencies within tolerance (S).
- Shuffle bag where even spread feels fair (materials, barks, ambient
  events); pity where drought feels unfair (rare material) — pity state
  saved, reset on success (S). True randomness streaks; design the
  streaks out where players would call it a bug (S).
- Economy gate stays 19's: story-only balance never negative vs intended
  build step; typical surplus ≤ one form tier. Generator parameters that
  change income (density of nodes/chests/drops) are economy changes —
  re-run chapter budget sheet before bake.

### 9.3 Quests/activities

Main + named side quests authored (13). Repeatable activities from
authored templates (escort variant, corrupted nest, lost traveller,
sanctuary rite) with target/location drawn from authored pools, cooldowns
per class, no repeat of same template+location consecutively (shuffle
bag). Generated text limited to slot-filled template lines reviewed by
writers; no procedural canon.


---

## 10. Validation (the other half of PCG)

Generate → validate → repair/reject → bake. Validators run headless in
Autowork/CI on every bake; a failed validator blocks the bake, it does not
warn-and-continue (P). Data first, nodes last: generate into arrays/
resources, validate, then instantiate (S).

### 10.1 Validator catalogue

| # | Validator | Pass condition (P thresholds to lock) |
|---|---|---|
| V1 Determinism | Same inputs twice, and chunks in shuffled order → identical placement hash; golden hash matches or version bumped |
| V2 Seam | 2×2 chunk block generated in 4 orders = single-pass reference union; no duplicated/missing cross-border features (S) |
| V3 Connectivity | Nav/A* path exists: sanctuary↔town↔quest sites↔region exits; every POI entrance reachable; no authored site enclosed by scatter/cliffs |
| V4 Traversal | Slope classes: critical routes within walkable grade; road grade ≤ cap; pads flat within tolerance; stairs/ramps at authored crossings only |
| V5 Placement legality | Zero instances in keep-clear masks; footprint overlaps = 0 for blockers; min spacing respected; nothing in water unless aquatic; nothing floating/sunk beyond class tolerance |
| V6 Combat readability | Arena/anchor zones: occluder count/height within cap; telegraph floor visible; spawn points on nav, not in geometry; alive ≤6, telegraphs ≤3 by composition table |
| V7 Density/budget | Per-cell instances/tris/draw calls ≤ manifest budget; per-region POI/encounter/node counts within design band; beat cadence along routes within 21 targets |
| V8 Economy | Simulated income (chests/nodes/drops/activities) vs 19 chapter budget: story/typical/completionist within gates |
| V9 Repetition | Template/variant reuse audit (§11): no template within min route distance of itself; variant share per region within band; identical encounter composition not repeated consecutively |
| V10 Canon/law | Corruption mask ∩ Briarford plaza = ∅; white crystal only Elyra/sanctuary contexts; heraldry/culture kit legality per region; named-place geography unchanged (diff vs authored map) |
| V11 Streaming | Cell load/unload/reload → identical content; no pop-in inside near ring at dash speed; activation within frame budget (20); memory returns after unload |
| V12 Save/delta | Open chest/kill elite/collect node → save → stream out/in → delta persists, no duplicate reward; old generator version save loads or migrates explicitly |
| V13 Visual | Real-renderer screenshots at gameplay zoom: fixed viewpoints per region/town/arena; human/agent review vs readability, transitions, contact grounding (master ruling 1; screenshots to Neonyne only on ask) |
| V14 Device | Worst-view FPS/thermal/memory on POCO + lower tier (08); PASS/FAIL/NOT RUN honest, never inferred from desktop |

### 10.2 Expressive range, adapted (S)

Classic expressive-range analysis (Smith & Whitehead): generate thousands
of seeds, plot 2–3 player-noticeable metrics as heat map, read clusters/
empty corners/bias (S). Eclipsia has one shipped seed, so adapt (P):

- Sample across **cells/anchors/parameter perturbations**, not player
  worlds: e.g. scatter density vs occluder height per cell; encounter
  budget spend vs elite share per anchor; POI spacing vs route cadence.
- Metrics must describe design, not implementation (S): "seconds between
  beats", "share of route with landmark visible", "combat-zone occluders",
  not "noise octaves".
- Compare before/after parameter changes on same seed set, same axes (S).
  Pressing generate a few times is not a sample (S).
- Keep harness + metric definitions + seed list in repo next to generator.

### 10.3 Repair strategies (in order of preference, P)

1. Reject candidate, draw next (scatter, POI candidates) — cheapest.
2. Local repair: nudge/snap/rotate within authored tolerance (road
   smoothing, prop grounding).
3. Re-roll stream with attempt counter in seed (interior assembly) —
   bounded attempts, then fall back to authored default template.
4. Fail bake with report (connectivity, canon, budget) — human fixes
   masks/parameters; never auto-repair authored geography silently.

---

## 11. Anti-repetition (players spot patterns fast, S)

Repetition is the main PCG failure mode for Eclipsia: same tree, same
ruin, same camp, same composition. Defences stack — no single trick:

1. **Variant axes per asset class** (P targets): ≥3–5 silhouettes for
   common trees/rocks/props per region, plus scale (gaussian, clamped),
   yaw, lean, tint patches, material wear, cluster context. Silhouette
   variety beats tint variety at iso zoom.
2. **Context variation**: same asset in different ecotope/cluster/density/
   lighting reads different; place by ecology, not uniform sprinkle.
3. **Spacing rhythm**: clusters + gaps + density gradients; avoid both
   uniform Poisson park and white-noise clumps (S).
4. **No-repeat windows**: template/POI/encounter-composition/bark cannot
   repeat within min route distance/time; shuffle bags for pools (S).
5. **Authored hero beats** break generated coverage: landmark tree,
   battlefield vignette, shrine approach — memory anchors (21).
6. **Region kits genuinely differ**: architecture, species, rock
   silhouette, palette, props (21); audit cross-region asset reuse —
   shared assets must be justified (e.g. generic stone) and tinted/
   contextualised.
7. **Repetition audit metrics** (V9): per region, share of instances by
   variant (flag any variant >40% of class, P), nearest same-template POI
   distance, encounter composition entropy, screenshot grid review of
   random cells — numbers plus eyes (S expressive range lesson).
8. **Budget honesty**: if variant count is too low, reduce density/area
   or author more variants — do not hide repetition with more scatter.
   Too few atoms is the known hybrid failure (S).

---

## 12. Streaming integration (with 20)

- Cells 64 m proposal, load 3×3 / keep 5×5 rings, hysteresis, predictive
  queue, threaded `ResourceLoader`, frame-budgeted activation (20) —
  PCG adds: baked scatter/POI data ships **inside cell manifest**;
  runtime regen (if used) runs on `WorkerThreadPool` building data only,
  main thread instantiates via deferred calls (S: threads build data,
  main thread touches nodes).
- Deterministic scatter means unload loses nothing; persistent state is
  deltas in save, never in chunk nodes (20/21).
- Far proxies/HLOD per cell + region landmark proxies always resident
  (20); generated clutter ends at short visibility range — cheapest
  perf win (S).
- Fast travel/death/interior transitions reuse 20 claim→load→verify→move
  pipeline; verify spawn not inside generated blocker (V3/V5 data).
- Chunk size is a streaming parameter, not a world-design parameter:
  features are functions of global coords/stable IDs, so resizing cells
  must not change the world (S seam principle) — test V2 after any resize.

---

## 13. Implementation shape (Blazium/GDScript, P)

```text
data/pcg/
  world_manifest.tres        # world_seed, versions, region/cell list
  ecotopes/<region>.tres     # asset classes, density rules, bands, tints
  tables/loot_*.tres         # weighted tables, pity/bag config
  tables/encounters_*.tres   # roster costs, composition rules
  anchors/                   # authored anchors (in cell scenes or data)
tools/pcg/ (editor/headless, @tool where useful)
  pcg_hash.gd                # integer stream-seed mixing, salt registry
  pcg_scatter.gd             # candidate gen + rules + occupied buffer
  pcg_terrain_masks.gd       # slope/moisture/splat/corruption masks
  pcg_poi_solver.gd          # generate-and-test placement
  pcg_validate.gd            # V1–V12 headless validators + report
  pcg_bake.gd                # bake cells -> manifest + MultiMesh data
runtime/
  encounter_director_lite.gd # respawn/ambient pacing only
  loot_roller.gd             # weighted/bag/pity, save state
```

- Parameters in Resources (`.tres`) designers can diff/review; no magic
  numbers in generator code. Parameter change = param_hash change = bake
  diff review.
- Editor mixed-initiative loop: paint density/keep-clear → preview scatter
  (debug draw) → lock/hand-move hero instances → validate → bake. Locked
  instances stored as authored overrides that survive rebake (override
  list per cell, applied after generation, V5 still checks them).
- Headless bake + validators runnable via Autowork/CLI (master ruling 6:
  no MCP/network editor services without security review + explicit go).
- Free tools only (L): FastNoiseLite, own GDScript; Blender headless for
  L-system/asset variants if needed (12). No paid PCG plugins; any
  third-party algorithm code licence-checked and rewritten/attributed
  per studio rules.
- Verify every Godot API used exists in Blazium 0.9.149 build (headless
  smoke test), especially `FastNoiseLite`, `MultiMesh`, `WorkerThreadPool`,
  `NavigationServer3D` baking, `HeightMapShape3D`.

---

## 14. Workflow & gates

### Phases (P — planner tickets, makers never self-QC code/proof)

| Phase | Deliverable | Gate |
|---|---|---|
| P0 Contract | This doc adopted; authored/generated boundary + salt registry + stable ID scheme signed off by level/combat/economy leads | G0: boundary table reviewed; no system without owner |
| P1 Scatter prototype | Briarford + 8 neighbour cells: ecotope West, density/keep-clear painting, Poisson+cluster scatter, MultiMesh per cell, V1/V2/V5/V7 validators | G1: determinism+seam PASS headless; screenshots gameplay zoom reviewed; cell budget measured |
| P2 Terrain masks | Macro heightmap West, detail noise, splat/corruption masks, road carve to Millow/Veywatch, V3/V4 | G2: route walk timed, no-marker navigation, pad/grade PASS |
| P3 POI + encounters | Template atoms (≥6 types), solver placement West, anchors+budget composition, V6/V9 | G3: cadence + readability PASS; composition sim vs caps |
| P4 Loot/economy | Tables, bag/pity, chest/node deltas, V8/V12 | G4: 10k-roll sim + chapter budget sheet PASS (19) |
| P5 Streaming proof | Bake→stream→unload→reload identical, fast travel pair, device worst view, V11/V14 | G5: device PASS/NOT RUN honest (08/20) |
| P6 Region rollout | One ecotope+kit per remaining region, transition corridors, repetition audit V9 | G6 per region: identity nameable in playtest (21), no recolour region |
| P7 Director-lite (optional) | Respawn pacing only, A/B in playtest | G7: keep only if pacing measurably better; else cut |

Chapter 1 first (L): P1–P5 on West/Briarford before other regions'
production. PCG must not become a reason to build later chapters early.

### QC checklist (per bake / per region)

- [ ] Boundary respected: nothing generated that table §1.1 forbids
- [ ] Seeds/streams/salts/version/param_hash recorded; golden hash updated intentionally or unchanged
- [ ] V1 determinism + V2 seam PASS (shuffled chunk order)
- [ ] V3 connectivity: sanctuary/town/quest/POI routes pathfind
- [ ] V4 slope/grade/pad PASS; combat ground readable
- [ ] V5 keep-clear/footprint/spacing/grounding zero violations
- [ ] V6 encounter caps (≤6 alive, ≤3 telegraphs), spawn legality
- [ ] V7 density/cadence/cell budgets within manifest
- [ ] V8 economy sim within 19 chapter gates
- [ ] V9 repetition audit: variant shares, template spacing, composition repeats
- [ ] V10 canon law: corruption, crystal, heraldry, named geography diff
- [ ] V11 streaming identical reload, no near-ring pop-in at dash
- [ ] V12 save deltas persist, no duplicate rewards, old-version load
- [ ] V13 real-renderer screenshots reviewed (internal; to Neonyne only on ask)
- [ ] V14 device worst-view PASS/FAIL/NOT RUN stated honestly
- [ ] Overrides/locked instances survive rebake and still validate
- [ ] Report in master format: Done / Proof PASS-FAIL-NOT RUN / Visual / Review / Blocked / Next

### Anti-patterns (reject in review)

Per-save random continent • global `randf()` in generator • one RNG
sequence shared by all systems • WFC town/roads • noise terrain moving
authored pads • scatter in plaza/arena/doors • uniform Poisson park •
white-noise clumps • decoration spam as ground fix (21) • unbounded
director • gear drops / farmable essence • procedural main quest or canon
text • validator warnings ignored • rebake silently reshaping explored
world • density raised to hide low variant count • runtime erosion/WFC
on mobile • MultiMesh world-wide single node • physics body per tree.

---

## 15. Open proposals / decisions needed

For studio leads (decide, record, update this doc + roadmap doc 06):
1. Fixed world seed + baked continent (recommended) vs any per-save
   geography variation — **identity/canon-adjacent, needs Neonyne go if
   per-save variation ever proposed**.
2. Bake-all scatter vs runtime regen per cell — decide by measured bake
   size/streaming cost at P1/P5, not preference.
3. Director-lite keep/cut after P7 playtest; default is authored anchors.
4. WFC scope: dressing-only (recommended) vs none; named ticket either way.
5. Variant-count targets per asset class/region vs art budget (11 §8) —
   trade density/area if variants can't be funded.
6. Respawn composition variation + diminished rewards tuning with 19.
7. Cell size final (64 m proposal in 20) after camera/speed metrics lock.

No publish/send/spend, canon/identity, device/listening verdict or
resume-after-stop is authorised by this research doc (master gates).

---

## Sources

Internal: workflows 06, 07, 08, 17, 19, 20, 21; master directive
`game/docs/MASTER_AGENT_INSTRUCTIONS.md` (canon §32/§35
rulings as summarised there); MEMORY/AGENTS direction 2026-12-27.

External (accessed 2026-12-27):
- Hybrid authored/procedural open-world RPG: https://www.itechguides.com/how-to-build-an-open-world-rpg-with-procedural-systems-and-handcrafted-quests/
- Procedural vs handcrafted worlds, hybrid spine/flesh: https://datafield.dev/video-game-design/part-04/chapter-19/index.html
- Handcrafted-PCG hybrid (author units, generate layout): https://saschb2b.github.io/game-mechanics/concepts/handcrafted-pcg-hybrid
- Procgen vs handcrafted strategy, "generate the forest, hand-place the cabin": https://sinfullstudios.com/procedural-generation-vs-handcrafted-levels/
- PCG taxonomy (constructive/search/constraint/grammar), Togelius/Shaker: https://github.com/enkhbold470/creative-agent/blob/HEAD/creative-ai-research/03-domains/game-design-and-pcg.md
- PCG methods survey summary (Hendrikx, Shaker/Togelius/Nelson, Red Blob): https://github.com/vezril/claude-toolkit/blob/HEAD/skills/procedural-generation/SKILL.md
- Godot RNG/FastNoiseLite official docs: https://docs.godotengine.org/en/stable/tutorials/math/random_number_generation.html
- Godot procedural patterns (seed everything, data first, validate/retry, threads): https://www.skillsdirectory.com/skills/el4cteo-godot-procedural
- Chunked seeded forest scatter, MultiMesh per chunk, draw-before-reject: https://gamecrew.ai/techniques/godot/chunked-forest-scatter-lod
- Poisson disk / blue noise, Bridson: https://moonjump.com/game-dev-mechanics-poisson-disk-sampling-how-it-works/
- Poisson park problem, clustering/succession: https://game.bobthief.com/en/procedural-forest
- PCG overview, salt streams, position-addressable randomness: https://andrewaltimit.github.io/Documentation/docs/gamedev/procedural-generation.html
- WFC mechanism, local-rules limits, Caves of Qud/Bad North/Townscaper: https://gamedev-canon.alekseiprikhodko.com/m11-wfc.html
- WFC simple-tiled vs overlapping, contradictions: https://ignarts.dev/blog/wave-function-collapse
- Terrain pipeline, fBm, erosion, Whittaker biomes, ecotones: https://abratabia.com/procedural-generation/procedural-terrain.php
- Horizon procedural placement, ecotopes, density maps, hash determinism: https://breakender.com/post/procedural-scatter-placing-millions-of-plants
- Roads: A* cost field, spline, carve, bridges (Galin et al. summary): https://hypercho.com/dictionary/games/road-generation
- Settlement siting scores, slope traversability, footprint buffers: https://skills.cat/skills/abyssalvoid-bit/world-sim/gamedev-world-from-data
- Encounter director, intensity phases, threat budget: https://hayao.dev/docs/codex/system-spawn-directors
- L4D director phases detail: https://kingsfoil-artifacts.netlify.app/rts-enemy-ai-study
- Weighted tables, shuffle bag, pity timers, streaks: https://calculator-toolbox.com/apps/learn/game-math/weighted-random/
- Weighted picks without duplicates (loot offers): https://codingquests.io/blog/random-rewards-without-duplicates
- Expressive range method (Smith & Whitehead), metrics/heat maps: https://skills.cat/skills/depuschm/procedural-generation-guidelines/expressive-range
- PCG families, expressive range lessons (GDC summary): https://nick-vas.github.io/hyperdot/docs/gdc/expressive-range.html
- Seed as contract, float drift, chunk seams, golden hash, versioned generator: https://sia8p.ewlucm.com/article/u134538g.html
- Deterministic chunk generation, canonical owner, seam tests: https://agentarea.ai/skills/n1ckyb-skills-skills-procedural-world/
- Godot MultiMesh chunking, visibility ranges/HLOD, LOD catch: https://folimesh.com/blog/godot-forest-performance
- Godot visibility ranges official docs: https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
