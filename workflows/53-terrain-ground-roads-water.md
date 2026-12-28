# 53 — Terrain, Ground, Roads & Water Production (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. Scope, inputs, canon constraints; 2. Reference games — take / adapt / reject; 3. Terrain technology options — decision with alternatives rejected; 4. Ground design system — macro / medium / micro; 5. Elevation, cliffs, terraces, stairs-as-terrain; 6. Roads and paths — organic, terrain-integrated; 7. Ground materials and transitions (pixel-texture compatible); 8. Object–ground contact; 9. Water — rivers, ford, ponds (Ch1 scope). Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Boundary header**
> **Owns:** terrain/ground/roads/water *production* — elevation, cliffs, terraces and stairs-as-terrain; organic road/path construction; ground
> material transitions at macro/medium/micro scale; object–ground contact; rivers/fords/ponds as built surfaces **and water physics (§9.5–9.10: depth/current/wading forces, buoyancy, splash interaction, simulation tiers)**; collision + navigation behaviour *on*
> slopes, stairs, banks and roadbeds; the mobile rendering/physics cost of the ground itself; chunk seams where ground meets streaming.
> **Does not own (summarise + link only):** town layout/districts/ circulation graph → `06-level-town-design.md`; macro world, regions, routes, gating
> → `21-world-design-open-world.md`; procedural generation/scatter rules → `26-procedural-generation.md`; vegetation construction/density →
> `45-vegetation-nature-foliage-performance.md`; environmental storytelling/dressing meaning → `32-environment-storytelling.md`; isometric design
> contract, pitch vocabulary, arena readability → `50-isometric-game-design.md`; camera rig + engine recipe → `01-godot-3d-isometric.md`; asset
> pipeline, import validation, per-asset budgets, GLB rule → `41-asset-pipeline-import-validation.md`; renderer choice and frame cost →
> `52-rendering-godot-mobile.md`; interiors/roof occlusion → `43-interiors-roof-occlusion-transitions.md`; save/streaming implementation →
> `20-save-streaming.md`; shared nav/AI substrate → `17-enemy-ai.md`; pixel-texture craft/texel execution → `04-pixel-textures-3d.md`; shader/lighting
> look → `24-shader-lighting-3d-iso.md`; which traversal verbs exist (wade yes, swim no Ch1) → `85-traversal-movement-verbs.md`; controller mechanics → `60-character-controller-physics-collision.md`; research method → `44-how-to-research-game-dev.md`.
> **Supersedes:** nothing. This file fills the production gap between 06's "ground is a system, not a texture" directive and 41/52's budgets. Where it
> restates a budget, the owner file wins (`BOUNDARIES.md` precedence). Coordinator: add the ownership row + router entry; this file deliberately did
> not edit them.
> **Status:** research + production proposal, 2026-12-27. No terrain has been built or measured under this playbook. Every gate in §14 is **NOT RUN**
> unless a later dated entry says otherwise.

**Number labelling (per 44):** every number below is tagged `[Sourced]` (external primary/credible source, §17), `[Canon]`
(Neonyne/canon/master-directive lock), `[Proposal]` (Eclipsia starting value to test), or `[Verify]` (must be measured in Blazium 0.9.149 / on device
before it is believed). Untagged numbers in prose are counts of list items, not design values.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns ground production; ground density, quiet play-lane detail and mid-value band follow 04 EF1/EF2/EF3 (128 px/m proposal) — the old 64 px/m candidate is superseded for town surfaces.


## 0. Verdict in one page

**Decision question (44, decision-first):** *How do we build ground for a compact open-world isometric ARPG on Android-only Blazium 0.9.149 + GDScript
[Canon] so Briarford never again reads "flat and mish-mash", roads feel walked-into-the-land rather than decals on a plane, height is legible at both
candidate camera pitches (−30° dimetric vs −35.264° true iso, UNDECIDED [Canon]), and the ground stays inside ≤120 design / ≤150 target draw calls (BOUNDARIES single source) /
>300 block and ≤250k visible tris [Canon, provisional via BOUNDARIES] at a 60 FPS design target [Canon]?*

**Recommended Ch1 route [Proposal]: hand-modelled terrain meshes, authored in Blender as chunked diorama ground, one shared ground shader,
vertex-colour + slope/height splat blending, separate simplified collision mesh, pre-baked chunk navmesh. No heightmap terrain system, no Terrain3D
GDExtension, no GridMap ground in Ch1.**

Why, in one paragraph: Briarford-scale ground is a *stage*, not a continent. The failures we must fix — flatness, mish-mash material noise, props
floating on a plane, unreadable height — are authoring failures, and hand-modelled chunks give exact control over terrace risers, road camber, bank
profiles, plaza paving breaks and cliff silhouettes at the exact places the camera looks. A heightfield system buys sculpting speed over kilometres we
do not have in Ch1, and pays for it with a native GDExtension dependency whose Android support is still described as experimental by its own ecosystem
[Sourced, §17.1], a second material/texture-array regime that fights pixel textures, and heightfield topology that cannot make an overhang, a
retaining wall with a clean lip, a bridge underside, or a shrine terrace edge without mesh patches anyway. GridMap buys editor placement speed and
pays with grid-read ground — the exact look Neonyne rejected.

The five production rules that follow from the verdict:

1. **Ground is geometry first, material second, decoration last.** Silhouette, terrace, bank and roadbed must read in untextured grey at gameplay
   camera before any texture pass. Decorations never fix ground [Canon, past failure].
2. **Three scales, always, in that order** [Canon directive from 06]: macro (terraces, river course, road network, height bands), medium (plaza paving
   fields, orchard rows, worn desire lines, bank shelves), micro (ruts, cracks, puddle stains, edge wear, scattered leaves/stones as texture + sparse
   instanced detail). A chunk missing a scale is unfinished, not minimalist.
3. **One ground material family.** Every walkable surface in a chunk shares one shader with a small, fixed layer set (§7); variation comes from vertex
   colour, slope/height rules and authored masks, not from a new material per prop or per street. This is how the ground stays inside the draw-call
   budget [Canon] and how transitions stay coherent instead of mish-mash.
4. **Walkable truth is authored, not inferred.** Visual mesh, collision mesh and navmesh are three deliberate artefacts with a defined relationship
   (§10), never "generate collision from the pretty mesh and hope". Stairs are visible steps over an invisible ramp collider [Proposal, aligned with
   50].
5. **Water in Ch1 is a ford, not a system.** One river, one shallow crossing, one cheap scrolling-normal + foam-edge surface, no swimming, no
   depth-texture dependency, no refraction (§9). Anything more is scope theft from Chapter 1.

**What would change this verdict:** (a) the compact continent grows to a size where hand-modelling every chunk is the schedule bottleneck *and* a
Terrain3D build is proven loading, rendering and colliding in Blazium 0.9.149 on an arm64 Android device at budget [Verify]; (b) a measured
chunk-authoring trial shows hand-modelled ground cannot hit the quality bar in the time available. Neither is true today; both are testable, and §14
defines the tests. Until then, adding a native terrain dependency to a forked engine on mobile-only Android is risk without a Ch1 payoff.

---

## 1. Scope, inputs, canon constraints

### 1.1 Scope

In scope: how terrain/ground/roads/water are *built, blended, collided, navigated, chunked and QC'd* for Chapter 1 (Briarford + its immediate
West-region approaches) and, by extension, the repeatable recipe later regions inherit. Out of scope: where the town's districts go (06), where
regions/routes/gates go (21), what scatters on the ground (26/45), what the ground *means* storytelling-wise (32), how the camera rig works (01),
renderer presets (52), streaming implementation (20). This file defines the *interface* to each of those, not their internals.

Excluded entirely, never re-propose [Canon]: localization, accessibility, marketing, monetization. Deleted tools are never routes [Canon]: Tiled,
LibreSprite, pixfix, Pixelorama and the rest of the BOUNDARIES deletion list do not appear in any workflow here.

### 1.2 Canon locks that touch ground

- 3D isometric, mobile-only Android, no desktop; Blazium 0.9.149 + GDScript; Blender models; pixel-style textures; quality-first models [Canon].
  Ground must therefore be modelled, not sprite-tiled, and must survive a phone screen at arm's length.
- Camera pitch UNDECIDED: −30° dimetric vs −35.264° true iso [Canon]. Every ground-readability rule in this file must pass at *both* pitches until the
  phone A/B (50/01) decides. −26.57° is a screen slope, never a pitch [Canon].
- Combat on ground: telegraph ≥0.45 s [Canon], ≤6 enemies / ≤3 simultaneous telegraphs [Canon], boss phases at 66/33 [Canon], input buffer 200 ms
  [Canon]. Ground implication: telegraph decals/markers must stay legible on every walkable material, on slopes and at terrace edges; arena ground is
  a gameplay surface, not a painting (§11.4).
- Shards assemble into Dual Blades/Sword/Scythe, ultimate damages Elyra with a 1 HP floor, no conventional gear [Canon]. Ground implication: none
  direct, except that dash/landing/knockback resolve at feet on the ground plane (50, feet-truth) — slopes and lips must never eat a dash or launch
  Elyra off a terrace unintentionally (§10.4).
- Colour law on ground: white crystal = Elyra/sanctuary only; purple = corruption + Elyra's scarf; corruption never in Briarford plaza; navy banners
  [Canon]. Ground implication: no white-crystal ground dressing outside sanctuary, no purple ground tint/stain inside the plaza, corruption ground
  gradient lives at the east edge only (06 §7.1), and road/plaza palettes must not drift purple-grey by accident.
- Fast travel sanctuary→sanctuary [Canon]. Ground implication: roads are for walking, reading and fighting on, not for skipping; they must be
  interesting at walking speed and must not need vehicle-grade width or signage.
- Budgets provisional [Canon via BOUNDARIES]: 60 FPS design target, draw calls ≤120 design / ≤150 target / >300 ship-block (BOUNDARIES single source), ≤250k visible tris
  pre-shadow, texel density 128 px/m town (64 px/m candidate superseded), GLB optimisation only `gltfpack -noq -kn -km`, no
  Draco/meshopt/quantization/KTX2. Owners: 52/29 (frame), 41 (per-asset), 04 (texel). This file spends *within* those numbers; it does not restate
  their tables.
- Chapter 1 first, open-world compact continent, ordered main quest, diegetic gating [Canon]. Ground implication: Ch1 ground is the recipe proof;
  gating is done with terrain (ford, terrace, palisade, corruption edge, broken bridge) before it is done with invisible walls (§5.5).

### 1.3 The failure we are designing against

Neonyne's verdict on earlier ground: **"flat and mish-mash"** [Canon, recorded direction], with the standing rule that adding decorations does not fix
ground, and that ground is built at macro/medium/micro scales with reusable elevation, natural irregular material transitions, distinct material
families, terrain-integrated roads and object–ground contact [Canon]. Translated into production defects, that verdict means at least four separate
failures were visible at once:

1. **No macro relief** — one plane, so the iso camera had no riser, bank or terrace to read depth from; everything sat at one height and the scene
   collapsed into a board.
2. **Material noise without families** — many small texture changes with no hierarchy, so the eye read confetti instead of plaza/street/orchard/ford.
3. **Roads as surface paint** — straight, grid-aligned, same width, no camber, ruts, edge wear or reason to bend; they read as decals, not as routes
   worn by feet and carts.
4. **Floating props** — objects placed *on* the plane with no contact shadow, skirt, stain or sink, so nothing belonged to the ground it stood on.

Every section below names which of these four it kills. A ground chunk that does not demonstrably kill all four in a grey + material capture at
gameplay camera is not done (§14).

---

## 2. Reference games — take / adapt / reject

Method per 44: ≥3 reference games, systems and readability only — no copied assets, layouts or palettes. Six are used because ground sits at the
intersection of iso readability (Death's Door, Tunic), stage-set ground (Hades, Bastion), pixel height language (CrossCode/Alabaster Dawn) and
open-world terrain guidance (Genshin, systems only).

### 2.1 Death's Door (Acid Nerve) — handcrafted iso diorama ground

- **Take:** ground as authored diorama — terraces, low walls, hedges, cobbled paths and stairs composed per area so layout feels natural despite
  serpentine routing; shortcuts loop back over known ground; simple individual objects combine into a rich whole [Sourced, §17.5]. This is the
  strongest evidence that hand-modelled chunk ground, not a terrain system, is the right scale of tool for Briarford.
- **Adapt:** its floating-island/platform edges become our terrace retaining walls, bank shelves and palisade lines — edges that explain themselves.
  Its no-map navigation confidence becomes our ground-led wayfinding: road surface, edge trim and landmark sightlines carry orientation (with 46
  owning map UX).
- **Reject:** narrow diagonal walkways that are hard to manoeuvre on [Sourced, §17.5] — a known iso failure we must not import; our minimum clear
  widths come from 50/06 metrics, tested at both pitches. Also reject fall-into-pit/water as a routine ground hazard in town; Ch1 water is a ford you
  walk through (§9).

### 2.2 Tunic (Isometricorp) — chunky solid terrain, height as hierarchy

- **Take:** low-polygon solid geometry + lighting/AO doing the work texture noise does elsewhere; fixed oblique iso camera tuned for depth;
  warm-dominant/cool-shadow palette discipline keeping foreground legible [Sourced, §17.6]. Ground reads because forms are chunky and value-separated,
  not because surfaces are busy.
- **Adapt:** height as access hierarchy — a place visible from below but not yet reachable is a destination [Sourced, §17.6]; our shrine terrace and
  east-edge rise use exactly this, with the route hinted (06: existence hinted, reward hidden).
- **Reject:** deliberate occlusion-as-puzzle as a *default* ground language. Tunic hides paths behind walls/stairs by design [Sourced, §17.6];
  Eclipsia combat + touch movement cannot afford hidden ground truth in fight spaces. Occlusion secrets are a spice (06/50), never the staple. Also
  reject its geometry-hole failure mode (sliding through floor geometry [Sourced, §17.6]) — our collision mesh is authored and audited separately
  (§10).

### 2.3 Hades (Supergiant) — stage-set biomes, reserved colour

- **Take:** each biome a strict visual identity of geometry, colour temperature and surface material; fixed camera letting every scene be art-directed
  like a stage set [Sourced, §17.7]. For ground: each district/region gets a *material family* (§7.2), not a texture swap.
- **Adapt:** colour ownership → our canon colour law on ground (white crystal, purple corruption, navy civic identity [Canon]) enforced in the ground
  palette, so a player reads safety/threat from the floor before reading props.
- **Reject:** painterly 2D layered backgrounds as production method (we are 3D modelled [Canon]) and saturation-without-neutral-rest ground; combat
  telegraphs need quiet ground to shout over (§11.4). Hades can flood the floor with colour because its telegraph language evolved with it; ours is
  canon-locked and must win on every material.

### 2.4 Bastion (Supergiant) — organic shapes against the iso grid

- **Take:** Jen Zee's explicit constraint — overcome the "distractingly angular" iso grid with organic shapes and angles that do not conform directly
  to the grid [Sourced, §17.8]. This is the single most relevant sentence in the reference set for killing "flat and mish-mash": roads bend, plaza
  edges breathe, banks curve, paving fields break at organic seams.
- **Adapt:** hand-authored placement of every ground piece (Bastion's world was manually determined, not procedurally assembled [Sourced, §17.8]) →
  our Blender-authored chunks with generated detail only inside authored masks (26 contract).
- **Reject:** ground assembling itself underfoot as a mechanic (wrong fiction, wrong streaming model) and single-plane levels [Sourced, §17.8];
  Eclipsia needs real height bands (50).

### 2.5 CrossCode / Alabaster Dawn (Radical Fish) — pixel height language

- **Take:** elevation that is intuitively readable in pixel art, making puzzles/routes legible; multi-layered terrain with real verticality;
  readability maintained amid dense effects [Sourced, §17.9]. Proof that pixel-style surfaces and clear height language coexist — our pixel textures
  on 3D ground must meet the same bar.
- **Adapt:** consistent riser/edge treatment per height band so the player learns "this edge = climbable, that edge = wall" once and trusts it
  everywhere (50 elevation language; §5.3 here).
- **Reject:** 2.5D sprite-layer production and platforming-grade height puzzles as Ch1 staples; Elyra has dash, not a jump kit [Canon combat], so
  height is about reading, gating and staging, not precision platforming.

### 2.6 Genshin Impact (HoYoverse) — terrain guidance, systems only

- **Take (systems only):** environment-led guidance — a striking POI plus environmental cues pulling the player along a route instead of checklist
  text [Sourced, §17.10]; region identity carried by terrain/architecture changing gradually along the road (the Stone Gate transition, where
  landscape and building style shift as you cross [Sourced, §17.10]); roads that bend through elevated paths and platforms with alternative approaches
  rather than straight corridors [Sourced, §17.10].
- **Adapt:** at iso diorama scale — shrine silhouette over roofs, ford posts, banner-lined main street (06), ground material gradually changing
  plaza→lane→orchard→ford so the feet learn the district before the eyes name it.
- **Reject:** scale, climbing/gliding/swimming traversal, and any assumption of a free camera. Genshin terrain readability is solved for a character
  camera; ours is solved for a fixed iso camera on a phone. Copying its terrain *density* without its camera would recreate mish-mash.

### 2.7 What no reference gives us

No reference proves Blazium 0.9.149 Android performance, our texel-density candidate, or telegraph legibility on our materials. Those are [Verify] on
device (§14). References set the *language*; only captures and profiling set the *numbers*.

---

## 3. Terrain technology options — decision with alternatives rejected

### 3.1 Option A — Hand-modelled chunk meshes (RECOMMENDED [Proposal])

Blender-authored ground per chunk (§11): terraces, banks, roadbeds and plaza fields modelled as real geometry with authored UVs and vertex colour;
exported as GLB under the `gltfpack -noq -kn -km` rule [Canon]; instanced as `MeshInstance3D` chunks in Blazium; one shared ground shader (§7);
simplified authored collision mesh; pre-baked navmesh per chunk (§10).

- **Strengths:** exact silhouette/riser/bank control; overhangs, retaining lips, bridge undersides, causeway edges all native; pixel textures via
  authored UV density (04); draw calls = chunks × material families, trivially budgeted; no native dependency; identical behaviour in editor, headless
  capture and Android export; seams are authored, therefore testable.
- **Costs:** authoring time per chunk; chunk-seam discipline required (§11.3); large empty wilderness is wasteful to hand-model (mitigated: compact
  continent [Canon], backdrop ground is cheap low-detail mesh, §5.6); terrain edits are Blender round-trips, not in-editor sculpting.
- **Fit:** Briarford and every named place in Ch1. This is the Death's Door/Tunic scale of world [Sourced, §17.5–16.6].

### 3.2 Option B — Heightmap + Terrain3D GDExtension (REJECTED for Ch1)

Terrain3D is a C++ GDExtension clipmap heightfield terrain for Godot 4: GPU-driven, up to 32 textures [Sourced], terrains from 64 m to 65.5 km
[Sourced], sculpting/holes/texture painting, foliage instancing [Sourced, §17.1]. It is a competent system for large outdoor worlds. It is the wrong
Ch1 bet for Eclipsia:

1. **Platform risk on our exact stack.** Its ecosystem describes Android/iOS support as experimental even in recent versions, with mobile-specific
   caveats (region limits, texture format requirements) [Sourced, §17.1]. We are not on stock Godot; we are on Blazium 0.9.149, a Godot 4.8-line fork
   [Canon]. A native GDExtension must load, render and collide in *that* fork, in an arm64 Android export, at budget — none of which is proven
   [Verify]. Betting Chapter 1's ground on an unproven native dependency inverts our risk order (foundation first [Canon]).
2. **Heightfield topology.** One height per XZ position [Sourced, §17.1]: no overhangs, no clean retaining-wall lip, no bridge deck over a walkable
   under-route, no shrine terrace edge with a modelled face — each needs mesh patches, at which point we run two ground systems and two material
   regimes.
3. **Texture-array regime vs pixel textures.** Terrain3D texture sets are channel-packed albedo+height / normal+roughness pairs at uniform size/format
   [Sourced, §17.1], designed for tiling photographic PBR. Our ground is pixel-style textures at a 64 px/m [superseded → 128 px/m town] candidate density [Canon] with authored
   breaks; forcing it through a splat texture-array pipeline fights the art direction and the texel test (04).
4. **Scale mismatch.** Clipmap LOD over kilometres solves a problem a compact continent viewed from a fixed iso camera does not have. Our visible
   ground footprint is one screen; LOD is chunk visibility + backdrop simplification (§11), not clipmaps.
5. **Collision/navmesh special-casing.** Terrain collision follows a target area and navmesh baking needs its own route rather than the stock button
   [Sourced, §17.1] — more bespoke pipeline to validate on a fork, for ground we can author directly.

**Revisit trigger [Proposal]:** a later region genuinely needs kilometre-scale sculpted wilderness *and* a spike proves Terrain3D in Blazium 0.9.149
arm64 Android at budget with our textures (§14, gate G9). Even then it would be wilderness-only; named places stay hand-modelled. Do not install it
"to try" inside the Ch1 project tree; spikes happen in a throwaway project (44).

### 3.3 Option C — GridMap ground (REJECTED as ground; narrow uses only)

Godot's GridMap places MeshLibrary items on a 3D grid. As *ground* it fails on look and on scale: grid-aligned repetition is the angular iso feel
Bastion deliberately avoided [Sourced, §17.8] and the grid-read ground Neonyne rejected [Canon]; large GridMaps also strain navmesh baking (a
56,000-tile GridMap bake failure and cell-size performance trap are reported in the Godot forum [Sourced, §17.3]) and chunking/culling must be
hand-built around it. **Allowed narrow uses [Proposal]:** none for visible Ch1 ground. Greybox blockout may use anything (06 Step 1) provided it is
replaced by modelled chunks before material pass; a GridMap that survives into production ground is a defect.

### 3.4 Option D — Runtime-generated heightmap mesh (REJECTED for Ch1)

Generating an `ArrayMesh` from a heightmap in GDScript (with or without erosion) is the DIY middle path. Rejected: it re-implements a terrain system
badly (LOD stitching, collision, navmesh, splat painting all become our bugs), produces noise-terrain that moves pads/arenas unless masked to death
(26 contract forbids noise moving authored pads), and still cannot make lips/overhangs. Offline heightmap *reference* inside Blender (displacement
sculpt base, then hand-finished) is fine and encouraged (§6.2) — the shipped artefact is still an authored mesh.

### 3.5 Option E — CSG ground (prototype only)

CSG is fine for greybox blockout (06) and forbidden as production ground [Proposal]: boolean seams, uncontrolled triangulation, UV and vertex-colour
poverty, and collision that mirrors the boolean rather than the design. Any CSG ground still present at material pass is a defect, same as GridMap.

### 3.6 Decision summary

| Option | Verdict | Deciding reason |
|---|---|---|
| A. Hand-modelled chunks | **Adopt [Proposal]** | Exact control at Briarford scale; no native risk; pixel-texture native |
| B. Terrain3D heightmap | Reject Ch1 | Experimental Android [Sourced] + unproven on Blazium fork [Verify]; heightfield topology; PBR array regime |
| C. GridMap ground | Reject | Grid-read look [Canon rejection]; navmesh/culling strain [Sourced] |
| D. Runtime heightmap mesh | Reject | Re-implements terrain badly; noise vs authored pads (26) |
| E. CSG | Greybox only | Uncontrolled production artefact |

---

## 4. Ground design system — macro / medium / micro

The three scales [Canon] are a production checklist, not a slogan. Each chunk is authored and reviewed scale by scale, in order. Skipping macro and
polishing micro is how mish-mash happens: detail everywhere, structure nowhere.

### 4.1 Macro — landform (kill failure 1: no relief)

Macro is everything the silhouette knows: height bands, terrace stack, river course and banks, road network topology, cliff/edge lines, arena/town
pads, backdrop landform. Rules:

- **Height bands:** three playable bands per area [Proposal, from 50]: low (ford/ditch/shore), main (street/plaza/arena), raised
  (terrace/porch/bridge). A fourth playable band in Ch1 needs a written reason and a nav/telegraph test, because each band multiplies aim, telegraph,
  nav and occlusion questions (50).
- **Every band change has a built transition:** stair, ramp, causeway or bank — modelled, with riser + top-edge trim + contact cue agreeing (50: ≥3
  cues; colour alone never proves height). A band change that is only a texture change is a bug.
- **Pads are flat on purpose.** Plaza, arena, market, sanctuary and door thresholds sit on authored flat pads; the landform bends around them. Combat
  pads especially: telegraphs assume a plane (§11.4). Sloped combat ground is a designed exception, tested, never an accident of sculpting.
- **River is a landform, not a blue strip.** Course, banks, shelf, ford crossing and flood stain are modelled before water surface exists (§9). If the
  river reads with the water hidden, it will read with water shown.
- **Edges explain themselves.** Playable-area boundary is always a visible thing — cliff face, retaining wall, palisade, deep water, corruption
  growth, fence line with a reason — never an invisible wall in open-looking space (50). Diegetic gating [Canon] starts here.

### 4.2 Medium — surface fields (kill failure 2: material noise)

Medium is the district-scale surface story: plaza paving field, main-street cobble/dirt, residential lane dirt, orchard soil rows, ford gravel, shrine
terrace stone, east-edge stained earth. Rules:

- **One dominant family per field, one accent maximum** [Proposal]. Plaza = paving dominant, worn dirt accent at edges; orchard = soil dominant, grass
  accent between rows. Two accents competing is mish-mash returning.
- **Fields break organically.** Field boundaries follow use — cart swing, foot traffic, drainage, building drip lines — not straight lines or grid
  steps (Bastion rule [Sourced, §17.8]). Straight boundaries are allowed only where the fiction is built: terrace edge, plaza kerb, orchard row.
- **Desire lines are authored.** The worn path where people actually walk (plaza→well, lane→orchard gate, ford→warden post) is lighter, smoother,
  slightly dished (§6.4). Desire lines are wayfinding (06/46) written in the ground.
- **District identity in the feet.** Crossing plaza→lane→orchard→ ford changes surface family, edge trim and sound (14 owns audio) gradually enough to
  feel like one town, clearly enough to navigate by (Genshin transition, adapted [Sourced, §17.10]).

### 4.3 Micro — wear and contact (kill failures 3 and 4 at detail scale)

Micro is ruts, cracks, puddle stains, edge chips, scattered stones/leaves, moss in the damp corner, ash near the forge. Rules:

- **Micro lives in texture + vertex colour first**, instanced geometry second (26/45 own scatter). If micro detail needs its own draw call per
  instance, it is priced wrong.
- **Micro follows cause.** Ruts where carts turn, cracks where paving is old/heaved, damp stain downhill of the well, wear polish on shrine steps'
  centres. Random micro is noise; caused micro is storytelling (32 owns meaning, this file owns placement mechanics).
- **Micro never covers feet or telegraphs** (50 feet-truth). Ground detail density drops to near-zero inside combat pads and door thresholds (§11.4).
- **Micro is the last pass and the first cut.** If a chunk is late, micro thins; macro/medium never thin to pay for micro.

### 4.4 The grey test

Before material pass, each chunk is captured untextured at gameplay camera, both pitches [Canon UNDECIDED]: landform, bands, road route, field
boundaries (as value blocks) and edges must read. If grey reads flat, no texture will save it — return to macro. This test is gate G1 (§14) and is
currently NOT RUN.

---

## 5. Elevation, cliffs, terraces, stairs-as-terrain

### 5.1 Height-band language

One elevation language everywhere [Proposal, aligned with 50]:

| Edge treatment | Meaning | Built as |
|---|---|---|
| Cliff/retaining face + pale top-edge trim | Cannot walk up; may drop if landing visible | Modelled face, trim strip, contact shadow at base |
| Stair treads + side cheeks/rails | Walk up/down here | Visible steps over ramp collider (§5.4) |
| Ramp surface + edge stones/fence gap | Walk up/down here (gentle) | Modelled ramp, worn centre |
| Bank shelf + gravel/wet stain | Shore; walkable to waterline | Modelled shelf, material gradient (§9) |
| Bridge/causeway deck + underside shadow | Over/under; route continues | Deck mesh, supports, shadow gap |

The language is learned once in Briarford and trusted in every later region. A new edge treatment is a design change, not an art variant; it needs the
same review as a new enemy telegraph.

### 5.2 Cliffs and retaining walls

- Cliff faces are modelled geometry with strata/ledge breakup in texture + vertex colour, never a stretched ground texture smeared down a slope.
  Slope-based material switching (§7.3) handles the top lip blend; the face itself is its own UV field at candidate texel density [Canon 64 px/m [superseded → 128 px/m town]
  candidate].
- Retaining walls (terrace, plaza edge, road cut) are built things: stone/timber face, cap stones, drainage stain, slight batter (lean). They are
  where town meets landform, so they carry civic identity (navy banner poles mount here, not on raw cliff).
- Cliff height is a readability budget: hidden ground behind a rise grows with height and shallower pitch (50, derived h·cot(pitch)). Tall south-side
  rises hide feet/telegraphs; prefer tall landform on the north/far side, low edges on the south/near side (50). Test at −30° [Canon candidate], the
  worse case for occlusion, even if −35.264° later wins.
- One-way drops: landing visible before committing, riser clearly unclimbable, reconnection known (50) — otherwise it reads as a trap/bug. Drop
  damage, if any, is 34/48's call; ground only guarantees the read.

### 5.3 Terraces

Briarford's shrine terrace is the Ch1 teaching terrace (06): street band → steps → shrine band, vista back over plaza/orchard/ east edge. Production
rules:

- Terrace top is a pad (§4.1): flat, distinct family (shrine stone), edge trim continuous except at stair/ramp gaps.
- Stair is a leading line: visible from below, aligned with the approach desire line, landing at top where dialogue/sanctuary happens; no fight staged
  half on stairs (50).
- Terrace underside/face is never hollow-looking: retaining face, buttress or building mass fills it. Floating-slab terraces are Death's Door fiction,
  not Eclipsia's [Sourced contrast, §2.1].

### 5.4 Stairs-as-terrain

- **Visible steps, invisible ramp** [Proposal, from 50]: model treads/risers for the eye; collide and navigate on a smooth ramp laid over them.
  Godot's `CharacterBody3D` has no stair climbing of its own, and navmesh stair success does not mean the body can climb [Sourced, §17.2] — the ramp
  solves both at once.
- Step dimensions are a metrics-block value (06/50 own the block); starting test range for ramps is 15–25° for town ramps, short terrace ramps ≤~30°
  wide and framed [Proposal, from 50]. Godot nav defaults (max climb 0.25 m [Sourced], max slope 45° [Sourced]) are engine defaults, not design
  targets — a 45° walkable slope in iso reads as a wall and plays as a slide.
- Stair direction matters at iso: stairs toward/away show treads but hide the landing; across-screen stairs show profile but the entrance can read as
  wall base (50). Every stair is captured from its real approach at both pitches [Canon] before approval.
- Curbs and thresholds: flush, clearly stepped, or blocked — never an accidental lip (50). A lip that stops a dash or snags a capsule is a ground
  defect, severity equal to a hole.

### 5.5 Diegetic gating with terrain

Ordered main quest + diegetic gating [Canon] means terrain does the gating before UI does: ford depth/current at the wrong season, broken causeway,
corruption-choked east path, palisade gate with a warden, terrace stair under repair. Ground production owns building these gates so they read as
*world*, not as locks: the blocked route must look blocked for a reason a character could state, and the open route must look open from the decision
point. Invisible-wall gating in open-looking space is forbidden (50); if design needs a hard block, art owes a visible cause.

### 5.6 Backdrop landform

Beyond playable ground, cheap low-detail landform (hills, treeline silhouette masses, far bank, mountain shoulder) frames the diorama and sells the
compact continent (21 owns macro shape). Backdrop ground: no collision, no navmesh, no micro, one material, vertex- colour value separation,
fog/atmosphere handled by 24/52. It must never be mistaken for playable ground — value, saturation and edge treatment all say "far". Backdrop is also
where heightfield- style sculpting *inside Blender* is welcome: sculpt freely, ship a decimated authored mesh.

---

## 6. Roads and paths — organic, terrain-integrated

Roads are the highest-frequency ground the player reads. A road that reads as a decal breaks the town; a road that reads as a route carries
navigation, story and combat staging at once.

### 6.1 Road hierarchy [Proposal]

| Class | Fiction | Surface family | Edge | Width source |
|---|---|---|---|---|
| Main street | Civic, banner-lined, lamp-lit (06) | Cobble/setts dominant, dirt margins | Kerb stones, building thresholds | 06/50 metrics block |
| Residential lane | Lived-in, quieter | Packed dirt, stone accent at doors | Fence/garden/wall line, drip stain | 06/50 metrics block |
| Orchard lane | Work route | Soil/grass, cart ruts | Row ends, press yard apron | 06/50 metrics block |
| Ford road | Town's reason to exist (06) | Gravel/dirt, wet gradient at banks | Ford posts, warden post, rut fan | 06/50 metrics block |
| Desire line / shortcut | Feet, not carts | Worn lighter earth/grass | None — fade into field | Authored per route |
| East-edge path | Threat gradient | Stained earth → corruption growth | Dead trees, motes (32/45) | 06/50 metrics block |

Widths are deliberately not re-tabled here: 06/50 own the metrics block (BOUNDARIES one-table rule). This file owns how a road of that width is
*built*.

### 6.2 Route authoring

1. **Route intent first** (21/06): endpoints, gating, what the walker sees at each bend. A bend must earn itself — landmark reveal, district change,
   building mass, landform — never a random wiggle, never a grid jog.
2. **Centreline as curve in Blender** [Proposal]: author the road centreline as a spline over the landform, grade it (cut/fill the landform to meet
   the road, not the road floating over bumps), then build roadbed geometry from the curve with authored width variation (wider at junctions/market
   swing, narrower at gates/ford pinch).
3. **Grade discipline:** road grade stays inside ramp test range (§5.4 [Proposal]) except at built stairs/causeway; a road that steepens accidentally
   over a landform bump will read as a ramp and play as a slide. Check grade along the whole centreline, not at endpoints.
4. **Junctions are places:** widen, apron, signpost/well/banner node, desire-line fan. A T-junction of three equal dirt strips is mish-mash; a
   junction with a reason is a node (06).

### 6.3 Roadbed construction

- **Camber and dish:** main street slightly crowned (drains to kerbs), dirt lanes slightly dished (worn centre), ford road fanned and rutted.
  Cross-section is modelled, not textured — at iso pitch, a modelled crown catches light and reads; a painted crown does not.
- **Ruts:** modelled shallow channels or normal/vertex-colour darkening along cart lines, deepening at turns and gate pinches, fading where carts stop
  (market apron). Ruts must not trap the capsule: visual depth, collision stays smooth (§10).
- **Edges:** kerb/setts for civic, edge stones or grass lip for lanes, gravel feather for ford road. Edge is a geometry strip or a hard vertex-colour
  break with trim texture — never a soft alpha fade into grass, which reads as a decal dissolving.
- **Thresholds:** every door meets the road with a stone apron/ step and drip stain; no door opens onto raw grass or a floating step. Thresholds are
  object–ground contact (§8) at building scale.

### 6.4 Wear, desire lines, seasonal/state variants

- Centre wear lighter/polished, margins darker/rougher, junction corners scuffed — painted in vertex colour + texture (§7), so wear follows the
  authored route exactly.
- Desire lines shortcut the authored geometry: plaza corner cut, orchard row gap, well approach fan. They are *evidence of life* (32) and soft
  wayfinding (46); author them where NPC routines (47) actually walk, not decoratively.
- State variants (festival, corruption advance, post-quest repair) are material/vertex-colour swaps + prop dressing on the same roadbed geometry
  [Proposal]; rebuilding road geometry per story state is forbidden scope. Corruption variant never enters the plaza [Canon].

### 6.5 Roads and combat

Roads are fight staging (ford far bank first combat, 06). Road ground inside a combat pocket obeys arena rules (§11.4): flat pad, quiet micro,
telegraph-legible family, exit lanes obstacle-free (06). A picturesque rut/channel crossing a telegraph circle is a defect. Roadside props (carts,
barrels, fences) are collision- audited so knockback/dash lanes stay honest (§10.4).

---

## 7. Ground materials and transitions (pixel-texture compatible)

### 7.1 One shader, fixed layers [Proposal]

All walkable ground in a region shares one spatial shader with a fixed layer set, blended by vertex colour channels + slope/height rules + authored
mask texture where needed:

| Channel / rule | Layer role (West/Briarford example) |
|---|---|
| Vertex R | Dirt / packed earth (lanes, margins, desire lines) |
| Vertex G | Grass / orchard ground |
| Vertex B | Stone / paving / gravel (plaza, shrine, ford) |
| Vertex A or mask | Accent: wet stain, corruption stain (east only [Canon]), ash, worn polish |
| Slope rule | Cliff/rock face above slope threshold; scree/talus below it |
| Height rule | Wet/dark band near waterline; pale dry crest |

Exact channel assignment is locked once in the shader and never per-chunk improvised; a chunk that needs a fifth walkable family is a design
escalation, not a new material. Layer count is a mobile fragment-cost decision (52 owns frame cost): every layer is a texture sample on every ground
pixel, and ground fills most of an iso screen. Starting proposal: 4 blended albedo layers [Proposal] + slope/height rules reusing those layers, no
normal maps on ground in Ch1 unless a capture proves pixel texture + lighting (24) cannot carry the read [Verify]. Triplanar is forbidden on walkable
ground [Proposal] (cost + pixel smear); cliff faces get authored UVs instead (§5.2).

Vertex-colour splat blending is a well-trodden Godot approach — vertex-colour masks painting paths/clearings with edge noise, and slope/height
layering, are demonstrated in current Godot terrain shaders [Sourced, §17.4] — but we author the mesh and shader ourselves; no third-party terrain
addon enters the project without the §3.2 spike discipline. Splatmap-texture painting (up to 4 layers [Sourced]) is the alternative blending source;
vertex colour is preferred here because it travels inside the GLB, needs no extra texture per chunk, and its resolution is exactly the mesh density we
author (§11.2).

### 7.2 Material families (district identity)

Families are palette + texture + edge-trim bundles (30 owns colour law, 04 owns texture craft): plaza paving, main-street cobble, lane dirt, orchard
soil/grass, ford gravel/wet stone, shrine stone, east-edge stained earth, cliff/retaining stone. Rules:

- Families share value range discipline: walkable ground sits in a mid-value band so characters, telegraphs and interactables — darker, lighter or
  saturated against it — always win (Hades stage-set lesson, adapted [Sourced, §17.7]).
- No family uses white-crystal white or corruption purple except where canon places them [Canon]. Grey-purple "moody" ground is how purple leaks into
  the plaza; palette-check every family against the colour law before approval.
- Pixel texture scale is consistent across families at the candidate texel density [Proposal 128 px/m town, 04 EF1; 64/96/128/160-hero A/B NOT RUN, 04 owns the lock]. A
  family whose pixels are visibly larger/smaller than its neighbour reads as a different game glued on — classic mish-mash.

### 7.3 Transition techniques (irregular, caused, cheap)

In priority order [Proposal]:

1. **Geometry break + trim:** kerb, edge stones, terrace lip, bank shelf — the transition is a built thing. Strongest read, zero shader cost. Use
   wherever fiction is built.
2. **Vertex-colour blend with noise breakup:** blend width authored by mesh density; shader adds hash/noise breakup so the blend edge is irregular,
   not a smooth airbrush gradient (noise-breakup blending is standard in Godot terrain shaders [Sourced, §17.4]). Pixel textures must stay crisp
   through the blend — blend the *mask*, never blur the albedo.
3. **Slope/height rule blend:** grass→scree→rock by slope, dry→wet by height above waterline. Automatic, consistent, free of authoring drift;
   thresholds are shader uniforms locked per region [Proposal], not per chunk.
4. **Authored mask texture:** only where vertex density cannot carry the shape (plaza paving pattern break, corruption gradient lobes). One mask per
   chunk maximum [Proposal], priced in §11 budget.
5. **Decal/stain quads:** puddle stains, ash, scuffs — sparse, polygon-offset disciplined, never a substitute for 1–3. Godot decals/transparent quads
   cost overdraw on tile GPUs; budget them like VFX (15/52), not like paint.

Forbidden transitions: straight texture seams across open ground, soft alpha fades with no edge cause, checker/grid-aligned field boundaries outside
built fiction, and any transition that only reads at one camera pitch [Canon UNDECIDED].

### 7.4 Texture and compression discipline

Ground textures follow 41/04: per-class compression, ASTC for large tiling/environment textures, lossless for small pixel atlases, never blanket VRAM
compression on pixel atlases [Canon via BOUNDARIES]. Ground-specific additions [Proposal]: tiling ground textures must tile at the candidate texel
density without visible repeat at gameplay camera (repeat period longer than the visible footprint, or breakup via vertex colour/macro variation); mip
behaviour checked at both pitches — pixel ground that shimmers or melts at −30° [Canon candidate] fails QC (§14) even if it is beautiful in Blender.
Texture size caps are 41's table; this file only insists ground is measured in the worst view, not in isolation.

---

## 8. Object–ground contact

Floating props were failure 4 (§1.3). Contact is a system with four tools, applied in order [Proposal]:

1. **Sink and skirt:** every placed object sinks slightly into ground and/or carries a skirt — foundation stones, dirt mound, gravel apron, root
   flare, post collar. Buildings get foundation + threshold apron (§6.3); fences get post collars and a worn line; trees get root flare + leaf-litter
   stain (45 owns tree construction, this file owns the ground half of the joint).
2. **Contact stain:** a darkened, slightly desaturated vertex- colour/mask patch under and around the object, shaped by cause (drip line, traffic
   scuff, damp). Stain is baked into ground authoring, not a transparent blob per prop — blobs cost overdraw and sort badly; baked stain is free at
   runtime.
3. **Contact shadow:** real shadow from the one directional light [Canon budget via BOUNDARIES] plus, where shadow resolution cannot carry it, baked
   AO in vertex colour at wall bases, terrace feet and under eaves. Blob shadows are for actors/ projectiles leaving the ground (50), not for static
   props.
4. **Ground deformation:** cart ruts deepen at the parked cart, earth banks against the retaining wall, gravel fans at the ford posts. The ground
   reacts to the object; that reaction is what sells weight.

QC rule: in the material capture, pick any prop — if you cannot see *why* it stays there (skirt, stain, shadow, deformation), it floats, and the chunk
fails gate G4 (§14). Scatter (26/45) inherits this: a scattered rock/plant without contact treatment is not placed, it is dropped.

---

## 9. Water — rivers, ford, ponds (Ch1 scope)

### 9.1 Ch1 water scope [Proposal]

- **One river, one ford, zero swimming.** Briarford's river is crossed at the ford (stepping stones / low causeway preferred over a tall bridge in Ch1
  [Proposal, from 50]); elsewhere banks + depth + current read as boundary. No swim, dive, boat or underwater state in Ch1; entering deep water is
  prevented by bank geometry and collision, not by a kill plane.
- **Ponds/wells:** well is a prop with a dark water disc; any pond is a still surface reusing the river material at lower flow. No separate pond
  system.
- **Corruption water:** none in Ch1 plaza/river at town [Canon corruption placement]; east-edge stagnant stain is ground material (§7), not a water
  body.

### 9.2 Water surface construction

- **Geometry:** one low-density plane/strip mesh following the authored river course, slightly below bank shelf, subdivided only enough for gentle
  vertex undulation if used at all. Mobile water mesh density guidance in current Godot shader practice is hundreds-to-low-thousands of tris per lake
  [Sourced, §17.11]; our ford strip should sit at the very low end [Proposal] — ripples live in the shader, not the mesh.
- **Shader:** scrolling dual normal/pattern layers over a shallow→deep colour gradient, foam edge at banks/stones, fresnel-ish sky tint, sun glint —
  all from authored masks and UV flow direction along the river course. Flow direction is authored per-vertex/UV so water runs *around* ford stones,
  not through them.
- **No depth-texture dependency in Ch1** [Proposal]. Depth-based shoreline foam/colour is the standard modern Godot water trick [Sourced, §17.11], but
  depth texture availability and semantics differ by renderer (Compatibility lacks it in the cited implementation [Sourced, §17.11]; Mobile/Forward+
  changed depth convention at Godot 4.3+ [Sourced, §17.11]), and our renderer flip is still owed (BOUNDARIES: project still `gl_compatibility`, Mobile [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
  primary). Authored foam masks + height-rule wet band (§7.3) give the same read with zero renderer risk. Revisit depth-based water only after the
  renderer decision is proven on device (52) — gate G8 (§14).
- **Transparency discipline:** water is transparent and therefore overdraw + sorting risk on tile GPUs (52). Keep water area small on screen, one
  layer, no transparent stacking (no foam quads over water quads over stain quads), depth-draw behaviour chosen once and tested against ford stones,
  legs and telegraph markers at the crossing.
- **Pixel-style fit:** water pattern scale matches ground texel candidate [Canon]; foam is chunky pixel shapes, not photographic noise. Water colour
  stays out of corruption purple and crystal white [Canon]; ford water is clear/grey-green over gravel so the crossing read (stones = walkable) stays
  obvious.

### 9.3 Banks, ford, wet ground

- Bank profile modelled: dry grass → damp stain → wet gravel → waterline → submerged gravel, each a vertex-colour/height-rule band (§7.3). The wet
  band is what sells water level; without it the plane floats in a ditch.
- Ford crossing: stones/causeway tops are dry, pale, flat pads (§4.1) at readable spacing; gaps show moving water; entry/exit ramps are gravel fans
  with rut lines continuing through. Collision on stones is pad-true (§10); slipping off a stone into ankle water is allowed fiction, falling through
  geometry is not.
- Sound/motion cues (water audio 14, drifting motes east edge 06) support the read; ground owns the surface they attach to.

### 9.4 Water cost ceiling

Water in the worst view: 1 draw call [Proposal], 1 transparent layer, shader texture samples counted in §11. If a second water body enters the same
view, it shares the material and merges geometry where possible. Water that needs its own quality tier in Ch1 is over-scoped; cut features, not frame
rate.

---

### 9.5 Water physics verdict — analytic, not simulated [Proposal]

**Chapter 1 water physics is a depth field + authored forces, never a fluid
simulation.** One river/ford (§9.1) needs exactly four behaviours: Elyra
wades slower, deep water blocks with a visible reason, a readable current
pushes gently in marked lanes, and a few props can float. All four are
analytic functions of position/depth evaluated in `_physics_process`
(60 ticks/s default [Sourced, §17.13]); none needs particles, a heightfield
solver, or SPH/PBF/FLIP/MLS-MPM, which are **rejected for gameplay water**
on mobile (substeps/compute, transparent overdraw, thermal cost; particles
are splash VFX only, 15 owns). Rule: *choose the least simulation that
changes a player decision* — scenery is shader/scripted, rules are analytic
and tolerant (Godot/Jolt physics is not guaranteed deterministic
[Sourced, §17.13], so quest/combat correctness must never depend on an
exact prop trajectory).

| Tier | Use | Status |
|---|---|---|
| Fake/scripted | Ch1 default: shader flow/foam, trigger current lane, tweened level, pooled splash rings | Adopt |
| Analytic | Floating props/rafts later: shared wave-height function, 4-point buoyancy (§9.7) | Adapt, post-Ch1 need |
| Local heightfield/grid | One contained flood/ripple puzzle, fixed timestep, active area only | Defer, needs ticket |
| Particle fluid (SPH/FLIP) | Rivers/lakes | **Reject** (mobile) |

### 9.6 Depth, wading, current — CharacterBody truth

- **Area3D detects, script moves.** `Area3D` can override gravity/damping
  for physics bodies (defaults 9.8 / 0.1 / 0.1 [Sourced, §17.13]), but
  `CharacterBody3D` is script-moved and ignores physics forces
  [Sourced, §17.13] — so Area gravity/damping will *not* slow Elyra or
  enemies. Use `body_entered/exited` only as zone triggers (splash, audio,
  current lane); compute depth = water height − bed height at the feet each
  physics tick from authored data (bed height function/mask per chunk, not
  per-tick raycasts [Proposal]).
- **Depth bands [Proposal, aligned 85]:** 0–0.10 m normal speed, ripples
  only; 0.10–0.45 m ankle-to-knee, speed ×0.70 (85: knee wade slows 30%);
  >0.50 m blocked — cancel the velocity component into deeper water and
  slide along the depth contour, bank collision as backup, never an
  invisible wall in open-looking water (85). No buoyancy/breath/swim state
  on Elyra in Ch1. Dash in knee water: shortened, not removed, unless a
  marked rapids lane says otherwise [Proposal; 85/25 own feel numbers].
- **Depth must read before entry:** three bands by more than colour —
  pale ford with visible bed/stones, darker waist band with reeds/posts/
  rope, near-opaque deep — plus foam edge, bed visibility and splash
  height (§9.2–9.3; authored masks, still no depth-texture dependency).
- **Current is authored, visible, escapable:** one flow direction per lane
  shown by stretched foam streaks, drifting leaves, bending reeds, faster
  ripple and rising audio (14). Push 0.3–0.6 m/s scaled by depth, grounded
  only [Proposal]; calm ford water never fights the joystick. Cap total
  horizontal speed so current cannot shove Elyra through the deep blocker
  or into a telegraph. Current stronger than player input is banned.
- **Failure = rescue, not punishment [Proposal]:** swept/deep entry (later
  chapters) returns Elyra to the nearest authored bank (shard pull/fade),
  no HP/energy loss, brief control lock only. No drowning timer, no
  stamina swimming — ever, without a Neonyne canon decision.
- **Enemies/NPCs share the function:** same depth/speed/current query as
  Elyra (§10.4 symmetry); ground enemies path only through ≤0.45 m cells,
  deeper = nav-blocked; flying enemies ignore wading, ripple when skimming
  <0.3 m [Proposal]. Telegraphs/projectiles/loot markers render
  unrefracted above the surface — refraction may distort scenery, never
  gameplay information (50).

### 9.7 Buoyancy — floating props only, 4-point Archimedes

- Props (crate/barrel/log/raft), never Elyra Ch1: sample 4 bottom corners;
  each submerged point applies upward force ∝ submerged fraction, split so
  off-centre submersion creates righting pitch/roll [Sourced, §17.13].
  Voxel/polyhedron-clipped buoyancy is rejected (boat accuracy, ford cost).
- **Drag is mandatory:** buoyancy without drag is an undamped spring that
  bobs forever [Sourced, §17.13]. Starting values [Proposal]: wood density
  ratio 0.45–0.65, linear water drag 2.5–4.0, angular 1.5–3.0, clamp
  upward acceleration ≤2g against pop-out. (One Godot 4 test: float
  strength 2.0 / drag 3.0 settled to 0.07 m residual bob [Sourced].)
- **Rejected:** gravity-override fake buoyancy (`gravity_scale` negative)
  except fully-submerged debris — binary, no partial submersion/torque,
  launches light bodies. Area3D damping override is allowed for
  RigidBody props/projectiles with priority ordering [Sourced].
- **Budget [Proposal]:** ≤12 awake floating RigidBodies in the worst view
  (4 samples × 60 Hz = 2,880 evals/s), primitive colliders only, dedicated
  layers, `can_sleep`, freeze beyond ~35 m/off-screen, no concave moving
  colliders, no per-tick allocations. Puzzles using buoyancy: large, slow,
  resettable objects; never precise-physics solutions (75).

### 9.8 Splash, ripples, projectiles, waterfall

- **Splash:** pooled expanding rings every 0.25–0.4 s while wading/moving +
  6–12 pooled particles on entry/dash/landing [Proposal]; entry splash
  scaled by downward speed (secondary example: start 1.5 m/s, full
  10 m/s, 0.4 s per-body cooldown [Sourced, §17.13]). Feed ≤8 ripple
  centres to the water shader as a fixed array; do not simulate a
  heightfield for footsteps. Splash rate/pitch = depth/speed language (14/15).
- **Projectiles/shards under water:** exponential decay
  `v *= exp(-k·dt)`, k=3–6/s [Proposal], or Area3D damping for RigidBodies;
  `continuous_cd` only for fast projectiles (cost) [Sourced]. Combat
  correctness (hit/miss) must not hinge on underwater trajectory (07).
- **Waterfall:** landmark/gate, not a system — scrolling sheet, mist,
  plunge-pool foam ring, distance-attenuated roar, mild outward push at
  base, impassable curtain in Ch1. No climbing/swimming behind it unless
  authored as a marked crossing (85).
- **Later-chapter adaptations (not Ch1 scope):** spline current lanes as
  transport with exits/rescue banks; flood/drain as scripted level tween
  telegraphed by foam line/debris/bell, never flooding combat without safe
  high ground; temporary ice platforms with crack/creak/shrinking-rim
  warning, authored placements only, no slippery precision combat.

### 9.9 Water physics authoring contract

Per water body, authored in the chunk manifest (§12.2): surface height,
bed-height source, depth-band boundaries, current lanes (direction/speed/
extent), blocked contour, rescue bank points, floating-prop list, splash/
audio profile. One shared query API (`depth_at`, `current_at`,
`is_blocked`) consumed by Elyra, enemies, NPCs, props — no per-actor
water code. All forces in `_physics_process`/`_integrate_forces`, never
`_process`; physics interpolation on for >60 Hz presentation [Sourced].
APIs verified against Blazium 0.9.149 before implementation [Verify] —
cited docs are Godot 4.0–4.4.

### 9.10 Anti-patterns (water physics)

SPH/FLIP river · swimming/drowning added as "small feature" · Area3D
gravity expected to slow a CharacterBody · buoyancy without drag ·
invisible deep-water wall · current stronger than input · murky water
hiding the bed at the ford · telegraph refracted under surface · quest
state depending on exact floating-prop rest position · per-tick raycast
depth probes · concave colliders on floating props.


## 10. Collision and navigation on ground

17 owns the shared nav/AI substrate; 20 owns streaming; this section owns the ground artefacts they consume and the slope/stair/ bank behaviour that
must hold.

### 10.1 Three artefacts, one truth

| Artefact | Authored as | Must agree on |
|---|---|---|
| Visual ground mesh | Blender chunk, §11 | Silhouette, bands, edges |
| Collision mesh | Simplified authored mesh, same chunk | Walkable extent, ramp grades, pad flatness, edge blocking |
| Navmesh | Pre-baked per chunk in Blazium | Route connectivity, stair/ramp joins, door/ford throats |

Disagreement between any two is a defect with a name: visual- without-collision = fall-through; collision-without-visual = invisible wall;
navmesh-without-collision = NPCs pathing through walls; collision-without-navmesh = NPCs refusing a legal route. QC (§14) checks all four.

### 10.2 Collision construction

- **Simplified concave (trimesh) collision for level ground** is Godot's recommended approach for level geometry when not using GridMaps, with the
  caveat that concave shapes are the slowest collision option and belong in `StaticBody3D` only [Sourced, §17.12]. Therefore: collision mesh is a
  *separate, decimated* authored mesh (pads, ramps, banks, blocking faces), never the visual mesh verbatim. Visual micro (ruts, chips, stones) has no
  collision.
- **Primitives where shape allows:** terrace blocking, palisade lines, building footprints, ford posts use box/capsule shapes — cheaper and more
  reliable than trimesh [Sourced, §17.12]. Keep shape count low per body [Sourced, §17.12].
- **Smooth trimesh behaviour** (bumping on concave seams) is a known Godot concern with a project setting and constraints [Sourced, §17.12]; whether
  Blazium 0.9.149 needs it for capsule ground movement is [Verify] in the movement spike (gate G5). Authoring defence regardless: collision mesh has
  no internal seams across walkable pads/ramps, no sliver triangles on routes, consistent winding, origin at chunk origin.
- **Layers/masks:** ground collision layer discipline is 40/17's architecture; ground production guarantees every chunk ships with collision on the
  agreed layer and *nothing* walkable missing it. A chunk without collision is not mergeable.

### 10.3 Navmesh baking on slopes and stairs

- Bake per chunk (or per district where chunks are small), with baking AABB discipline; Godot does not auto-chunk large navmeshes, and whole-world
  navmesh queries are a performance waste — chunk and query locally [Sourced, §17.3]. Streaming interface in §11.5.
- Agent parameters are 17's substrate numbers; ground-relevant facts: defaults are agent radius 0.5 m [Sourced], height 1.5 m [Sourced], max climb
  0.25 m [Sourced], max slope 45° [Sourced], cell size/height 0.25 m [Sourced] — and the rounding traps are real: radius rounds up to cell multiples,
  climb rounds down to cell-height multiples, so a finer cell can make stairs *worse* [Sourced, §17.2]. Ground rule: stair/ramp/door dimensions are
  chosen as clean multiples of the locked cell size once 17 locks it [Proposal]; until then, no throat narrower than the metrics block (06/50) and no
  step relying on max-climb heroics — ramps carry stairs (§5.4).
- Slope rule: navmesh max slope is set to the *design* ramp ceiling (§5.4 [Proposal]), not the engine default, so NPCs never path up a bank/cliff the
  player reads as blocked. If it looks unwalkable, it must be unpathable; if it looks walkable, both player and NPC must succeed. That symmetry is the
  test.
- Ford/bridge throats, stair joins and terrace gates are named nav checkpoints: each gets an automated path query in QC (gate G6) so a re-bake that
  severs Briarford fails loudly.

### 10.4 Movement feel on ground

- Dash, knockback and landing resolve at feet (50); ground must not eat a dash on a lip, launch Elyra off a terrace edge she dashed along, or snag
  knockback on a rut. Lips/curbs obey §5.4; combat pads are flat (§4.1); terrace edges in fight spaces get either a blocking lip with visible cause or
  a clean drop with visible landing — never an ambiguous half-edge.
- Slope movement: no sliding on design ramps, no speed penalty that makes town traversal feel like wading, no camera bob from step geometry (ramp
  collider, §5.4). Exact controller numbers are 25/40's; ground guarantees grades inside the tested range.
- Enemy/NPC ground truth equals player ground truth (§10.3 symmetry). An enemy telegraphing from a bank the player cannot stand on is a ground defect,
  not an AI quirk.

---

## 11. Chunking, streaming interface, mobile cost of ground

### 11.1 Chunk definition [Proposal]

A ground chunk is one Blender-authored mesh set (visual + collision + masks) covering one district-scale area — plaza + main street, orchard, ford +
banks, shrine terrace, east edge — sized so the worst view contains few chunks and each chunk is one draw call per material family. Chunk borders fall
on landform/ district seams (terrace foot, bank top, gate pinch, building mass), never mid-plaza or mid-road where a seam would show. Exact chunk size
in metres is [Verify] against the locked camera footprint (01/50): the rule is *worst view ≤ a handful of ground draw calls* [Proposal], measured in
gate G7, not a magic number copied from another game.

### 11.2 Mesh density discipline

- Density follows need: dense where vertex colour must carry a transition or road camber/ruts are modelled; sparse on pads, backdrop and cliff faces.
  Uniform grid density across a chunk is both wasteful and grid-reading — decimate flats, keep authored irregularity.
- Vertex-colour resolution = mesh density (§7.1): a transition that looks airbrushed means density is too low *at that seam*, not everywhere. Add
  loops at seams, not subdivision everywhere.
- Tri budget: ground's share of ≤250k visible tris [Canon] is allocated by 41; ground production reports per-chunk tris in the asset manifest (41) and
  the worst-view total in gate G7. Ground that eats the character/VFX budget is over-modelled.

### 11.3 Seams

- Border vertices match in position and height across chunks; vertex colour and UV density match at the seam; material is shared so no shading seam
  can appear. Seam audit is a scripted check (border vertex comparison) plus a capture at both pitches [Canon], gate G3.
- Roads crossing chunk borders keep centreline, camber and wear continuous; the border hides at a junction, gate or landform pinch (§11.1), never
  across open roadbed.
- Collision seams: no gap, no overlap lip, no double-wall at borders; capsule walk test across every seam in both directions (gate G5). Navmesh chunk
  joins use the substrate's linking method (17/20); ground guarantees border walkable extent matches so linking is possible.

### 11.4 Arena/telegraph ground contract

Combat ground (07 owns encounters, 50 owns readability) must provide: flat pad, quiet micro, mid-value family, no transparent stacking over the pad,
telegraph marker legible at ≥0.45 s [Canon] on that family in day/night/corruption-adjacent lighting (24), dash lanes free of lips/props, ≤6 enemies /
≤3 telegraphs [Canon] spatially comfortable (06). Every arena family is telegraph-tested before the arena is dressed; a family that fails is
lightened/darkened/desaturated — the telegraph never changes to suit the floor.

### 11.5 Streaming interface (20 owns implementation)

Ground provides, per chunk: visual mesh, collision mesh, navmesh, material family ID, border metadata, backdrop flag, worst-view cost numbers.
Streaming (20) decides load radius, hysteresis and memory policy; ground guarantees chunks are independently loadable, seams are border-matched
(§11.3), and no chunk depends on another chunk's material instance. Fast travel sanctuary→ sanctuary [Canon] means chunk loads cluster at
sanctuaries/town entries — ground must look correct from the arrival frame, no pop-in of terrace/road geometry inside the visible footprint.

### 11.6 Mobile cost summary (52 owns frame; ground owns its spend)

| Cost | Ground discipline |
|---|---|
| Draw calls | Chunks × families, worst view measured; total inside ≤120 target [Canon] |
| Fragment | One ground shader, 4 layers [Proposal], no triplanar, no depth texture in Ch1 (§9.2) |
| Overdraw | Opaque ground; water 1 transparent layer [Proposal]; stain baked, not blobbed (§8) |
| Vertex | Density by need (§11.2); backdrop decimated |
| Physics | Simplified trimesh + primitives (§10.2); shape count low [Sourced] |
| Navmesh | Chunked, local queries [Sourced, §17.3]; pre-baked, no runtime rebake in Ch1 [Proposal] |
| Memory | Shared textures/materials across chunks; per-chunk mask ≤1 [Proposal] |

---

## 12. Production workflow — Blender → Blazium

### 12.1 Pipeline steps [Proposal]

1. **Brief + metrics** (06 Step 0–1): district identity, bands, road hierarchy, metrics block locked. No geometry before brief.
2. **Landform blockout in Blender:** terraces, banks, road centrelines/grades, pads, edges — untextured, true scale. Optional heightmap/displacement
   as sculpt *base* (§3.4), hand-finished; shipped mesh is authored.
3. **Grey capture in Blazium** at gameplay camera, both pitches [Canon]: gate G1. Iterate landform, not texture.
4. **Roadbed + fields:** camber/ruts/kerbs modelled; field boundaries cut into mesh; vertex colour painted (layers §7.1, wear §6.4, contact stain §8).
5. **UV + pixel textures** (04): authored UVs at candidate texel density [Canon], cliff/face fields separate, tiling breakup checked.
6. **Collision mesh** authored simplified (§10.2); **navmesh** baked per chunk (§10.3); checkpoints named.
7. **Export GLB** under `gltfpack -noq -kn -km` only [Canon]; no Draco/meshopt/quantization/KTX2 [Canon]. Vertex colour must survive export — verify
   in the import check (41), because a silently dropped colour attribute turns splat blending into one flat layer.
8. **Import + material assignment in Blazium:** shared ground shader/material family, collision layer, navmesh link, chunk metadata (§11.5). Import
   validation per 41.
9. **Material capture + QC gates** (§14): both pitches, day/night, telegraph test, seam walk, worst-view cost.
10. **Independent QC** (makers never self-QC [Canon process]): PASS/FAIL/NOT RUN per gate, reported in digest format.

### 12.2 Naming and manifest

Chunk assets follow 41 naming/manifest; ground additions: district, band range, family set, border neighbours, nav checkpoints, water flag. A chunk
whose manifest entry cannot state its borders and checkpoints is not integrated, however pretty the capture.

### 12.3 Iteration rules

- Landform changes re-run grey capture + collision + navmesh; texture-only changes re-run material capture + telegraph test; vertex-colour changes
  re-run transition/contact QC. No change class skips its gate because it is "small" — small ground changes are how lips and severed navmeshes ship.
- Movement metrics change (speed/dash) = ground audit (06): re-walk seams, stairs, ford, dash lanes.

---

## 13. Briarford ground plan — application

Applying §§4–11 to 06 §7.1 districts. Layout/circulation remain 06's; this is the ground build sheet.

| District (06) | Band | Ground build | Transition in/out |
|---|---|---|---|
| Plaza | Main pad | Paving family dominant, worn dirt accent at market edges, well apron + damp stain, desire fans to lanes/shrine steps; corruption absent [Canon] | Kerb/trim to lanes; steps to shrine terrace |
| Main street | Main | Cobble crown, kerbs, thresholds, banner-pole collars, junction aprons | Field break to lane dirt at district seam |
| Residential lanes | Main, gentle grade | Packed dirt dish, door aprons, garden edge stones, drip stains | Desire lines to plaza/orchard |
| Shrine terrace | Raised pad | Shrine stone family, continuous edge trim, stair leading line, sanctuary apron (white crystal allowed here only [Canon]) | Stair + ramp; retaining face to street |
| Orchard | Main/low | Soil rows + grass accent, cart ruts to press yard, row-end aprons, hidden-path tell between rows (06) | Lane dirt → soil field break at gate |
| Ford + banks | Low | Gravel fans, wet band, stone/causeway pads, warden post apron, rut lines through water | Bank shelf both sides; road grade into crossing |
| East edge | Main rising | Stained earth gradient clean→stained→overgrown (06), dead-tree contact, corruption growth as edge/gate; never into plaza [Canon] | Material gradient + palisade/patrol post |
| Backdrop | Non-playable | Far bank, hills, treeline masses, value-separated (§5.6) | No seam into playable ground |

First-visit beat sheet (06 §7.2) as ground proof: arrive ford (landform orients) → cross stones (water read) → main street (civic family guides) →
plaza (pad, market wear) → shrine steps (band change taught) → vista (macro reads back) → orchard (district family change) → east edge (stain gradient
teaches threat) → orchard-lane return (desire line/shortcut). If any beat needs a marker to explain the ground, the ground failed that beat.

**Ch1 ground scope cut order** (if schedule forces cuts) [Proposal]: micro density first, backdrop detail second, pond/ secondary water third, orchard
interior dressing fourth. Never cut: macro relief, road integration, contact treatment, collision/ navmesh correctness, telegraph legibility. Those
*are* the fix for "flat and mish-mash" [Canon].

---

## 14. QC gates — PASS / FAIL / NOT RUN

All gates **NOT RUN** at time of writing. A gate passes only on evidence named in its row; internal captures are real Blazium- renderer captures
[Canon process], never mock/PIL substitutes.

| Gate | Test | PASS evidence | Status |
|---|---|---|---|
| G1 Grey read | Untextured chunk at gameplay camera, −30° and −35.264° [Canon] | Bands, roads, edges, fields read without texture; independent reviewer agrees | NOT RUN |
| G2 Material/family | Material capture day + night (24), both pitches | One dominant family/field, transitions irregular+caused, no purple/white canon leak [Canon] | NOT RUN |
| G3 Seams | Border audit script + capture + capsule walk | No visual/collision seam, road wear continuous | NOT RUN |
| G4 Contact | Prop-by-prop inspection in capture (§8) | Every prop shows skirt/stain/shadow/deformation | NOT RUN |
| G5 Movement | Walk/dash/knockback every stair, ramp, ford, seam, threshold | No lip snag, slide, launch, fall-through; smooth-trimesh need decided [Verify] | NOT RUN |
| G6 Navmesh | Named checkpoint path queries + NPC walk (17) | All checkpoints connected; no path over unwalkable-looking ground | NOT RUN |
| G7 Worst-view cost | Profile worst Briarford view on target Android (08/52) | Ground draw calls/tris/fragment inside budgets [Canon]; 60 FPS design held [Canon] | NOT RUN |
| G8 Water | Ford capture + crossing walk, both pitches, day/night | Stones read walkable, foam/wet band sell level, 1 transparent layer, no sorting artefact | NOT RUN |
| G9 Terrain3D revisit | Only if §3.2 trigger fires: throwaway-project spike on Blazium arm64 Android | Loads/renders/collides at budget with pixel textures — else stays rejected | NOT RUN (not triggered) |
| G11 Water physics | Wade/current/block sweep at ford + floating-prop settle test, both pitches | Depth bands read pre-entry; ×0.70 knee slow; deep contour slides, never strands; current escapable; props settle without endless bob/pop-out | NOT RUN |
| G12 Water budget | Worst-view profile with max floating props + splashes (08/52) | ≤12 awake floaters, pooled VFX, 1 transparent layer (§9.4) held on device | NOT RUN |
| G10 Telegraph | Telegraph markers on every arena family, worst lighting | Legible ≥0.45 s [Canon] with ≤3 simultaneous [Canon] | NOT RUN |

Device/FPS/touch verdicts remain Neonyne-gated [Canon process]; G7 evidence informs, never replaces, that verdict.

---

## 15. Checklists and anti-patterns

### 15.1 Chunk author checklist [Proposal]

- [ ] Brief + metrics locked (06); bands named; pads flat.
- [ ] Macro landform reads in grey at both pitches [Canon] (G1).
- [ ] Roads: centreline graded, camber/dish modelled, edges built, junctions are places, desire lines authored.
- [ ] Fields: one dominant family + ≤1 accent; organic breaks.
- [ ] Vertex colour: layers, wear, contact stain, wet/corruption bands; canon colour law checked [Canon].
- [ ] UV/texel consistent with neighbours (04); tiling breakup ok.
- [ ] Collision simplified + primitives; layers correct (§10.2).
- [ ] Navmesh baked; checkpoints named and queried (G6).
- [ ] Borders matched; manifest complete (§12.2).
- [ ] GLB via `gltfpack -noq -kn -km` only [Canon]; vertex colour verified after import (41).
- [ ] Captures: grey, material day/night, both pitches, telegraph family test; independent QC requested.

### 15.2 Reviewer checklist

- [ ] Can I name the district from ground alone, props hidden?
- [ ] Can I tell walkable / blocked / drop / water at a glance?
- [ ] Does any prop float (§8)? Any road read as decal (§6)?
- [ ] Any straight/grid field boundary without built cause?
- [ ] Any purple/white canon leak [Canon]? Any micro over feet/ telegraphs (50)?
- [ ] Worst view cost reported, not average view (G7)?

### 15.3 Anti-patterns (ban list)

1. Decorating flat ground and calling it fixed [Canon failure].
2. GridMap/CSG/heightfield-noise ground surviving into production.
3. Road as texture stripe: straight, flat, soft-faded edges.
4. Material confetti: many families, no dominant, no hierarchy.
5. Floating props; transparent blob shadows under static objects.
6. Invisible walls in open-looking space; ambiguous half-edges.
7. Collision = visual mesh verbatim; navmesh never checkpointed.
8. Stairs collided as steps; ramps at engine-default slope [Sourced default 45°] treated as design.
9. Depth-texture water before renderer proof; transparent stacking.
10. Per-chunk improvised shader/layers/materials; triplanar ground.
11. Chunk border mid-plaza/mid-road; seam discovered by player.
12. Telegraph adjusted to suit floor; arena micro over markers.
13. Installing a native terrain addon into the Ch1 tree "to try".
14. Deleted tools (Tiled/LibreSprite/pixfix/Pixelorama etc.) reappearing in a ground workflow [Canon].
15. Reporting ground done on Blender beauty shots without Blazium capture at gameplay camera, both pitches [Canon].

### 15.4 Failure cases (what bad looks like, evidenced)

- **Our own:** "flat and mish-mash" [Canon] — §1.3 four defects. Any chunk exhibiting one defect is that failure returning.
- **Death's Door narrow diagonals:** hard-to-manoeuvre narrow diagonal paths are a recognised iso flaw even in a praised game [Sourced, §17.5] —
  width/orientation must be tested, not assumed from top-down layout.
- **Tunic occlusion + geometry holes:** hidden-route framing is deliberate there [Sourced, §17.6]; imported uncritically it hides combat ground truth,
  and floor-geometry holes destroy trust instantly. Our answer: hinted routes (06), authored collision (§10).
- **GridMap navmesh collapse:** very large GridMap + default cell settings produced broken/expensive navmesh baking in practice [Sourced, §17.3] —
  chunking and cell discipline are not optional extras.
- **Heightmap terracing:** 8-bit heightmaps terrace visibly; 16/32-bit data is required for smooth heightfields [Sourced, §17.1] — relevant if
  backdrop sculpt bases (§5.6) ever import height data into Blender.

---

## 16. Open decisions

| # | Decision | Owner / gate | Default until decided |
|---|---|---|---|
| D1 | Camera pitch −30° vs −35.264° [Canon UNDECIDED] | 50/01 phone A/B | Pass every ground test at both |
| D2 | Texel density lock (64 px/m [superseded → 128 px/m town] candidate, 32/128 test) [Canon] | 04 well/stairs/house test | Author at candidate, keep UVs rescalable |
| D3 | Ground shader layer count + normal maps yes/no | This file + 52 cost, G7 | 4 layers, no ground normals [Proposal] |
| D4 | Chunk size in metres vs camera footprint | 01/50 + G7 [Verify] | District-scale chunks, worst-view rule (§11.1) |
| D5 | Nav cell size / agent params lock | 17 | Dimensions as clean multiples once locked (§10.3) |
| D6 | Smooth trimesh collision setting need | G5 spike [Verify] | Seamless authored collision regardless |
| D7 | Renderer flip `gl_compatibility` → Mobile + re-capture | 52/29 (BOUNDARIES) | No depth-texture water (§9.2) | [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
| D8 | Ford form: stepping stones vs low causeway | 06/50 + G8 capture | Stones preferred [Proposal, 50] |
| D9 | Drop damage / deep-water consequence | 34/48 + canon | Prevent by geometry; no kill plane |
| D10 | Terrain3D wilderness revisit trigger | §3.2 + G9 spike | Rejected; hand-modelled everywhere |

---

## 17. Sources

Verbatim URLs from search results, 2026-12-27. Local playbook references are by filename in the boundary header; canon/budget locks are from
`BOUNDARIES.md` and the task brief [Canon].

### 17.1 Terrain3D (heightfield GDExtension, Android status)
- https://terrain3d.readthedocs.io/en/0.9.3/docs/platforms.html
- https://www.godotengine.org/asset-library/asset/edit/16388
- https://indietooling.com/posts/terrain3d-1-1-godot
- https://skillmd.com/skills/jasonmello/terrain3d
- https://ruleskill.com/skills/jame581/terrain3d

### 17.2 NavigationMesh defaults, stair/climb rounding
- https://docs.godotengine.org/en/4.2/classes/class_navigationmesh.html
- https://blog.pnscripts.com/godot-4-navigation-mesh-not-baking-doors-stairs-and-stuck-agents
- https://vav-labs.com/blog/3d-pathfinding-in-godot/

### 17.3 GridMap scale, navmesh chunking
- https://forum.godotengine.org/t/navigationregion3d-issues-with-big-gridmap3d/112199
- https://forum.godotengine.org/t/performance-issues-with-lots-of-tilemaplayers-for-large-3d-stacked-worlds/116503

### 17.4 Vertex-colour / splat blending, slope-height layering
- https://inkforgestudio.itch.io/stylized-toon-terrain-for-godot-4
- https://store.godotengine.org/asset/stefan/godot-mobile-terrain-editor/
- https://godotshaders.com/shader/multi-biome-terrain-shader/

### 17.5 Death's Door
- https://www.xboxtavern.com/deaths-door-review/
- https://www.windowscentral.com/deaths-door-xbox-pc-review

### 17.6 Tunic
- https://retrostyle-games1.artstation.com/blog/rD22V/tunic-art-style-isometric-charm-and-readability
- https://boukenshin.net/articles/tunic-hides-a-path-in-the-way-its-world-is-framed/
- https://en.wikipedia.org/wiki/Tunic_(video_game)

### 17.7 Hades
- https://retrostyle-games1.artstation.com/blog/boGL0/hades-game-art-style-a-deep-dive-breakdown

### 17.8 Bastion
- https://www.gamedeveloper.com/game-platforms/road-to-the-igf-supergiant-games-dynamically-narrated-i-bastion-i-
- https://www.engadget.com/2011-04-07-bastion-preview.html

### 17.9 CrossCode / Alabaster Dawn
- https://www.invenglobal.com/articles/21925/alabaster-dawn-an-evolution-inheriting-the-dna-of-crosscode
- https://www.gamesurf.it/en/previews/game/alabaster-dawn-a-preview-of-crosscode-s-successor

### 17.10 Genshin Impact (systems only)
- https://qiqizhu.me/work/genshin-impact
- https://genshin.hoyoverse.com/en/news/detail/103681
- https://genshinimpact.exputer.com/locations/stone-gate

### 17.11 Water shaders, depth texture, mobile cost
- https://itch.io/devlog/1807382/stylized-water-in-godot-4-shallowdeep-colour-shoreline-foam-from-the-depth-texture.amp
- https://docs.mint.gg/guides/godot-4-custom-spatial-shaders-gdshader-water-outline-and-wind-foliage-guide
- https://godotlearning.com/shaders/stylized-water

### 17.12 Collision shapes (trimesh/concave, primitives)
- https://docs.godotengine.org/en/4.0/tutorials/physics/collision_shapes_3d.html
- https://docs.godotengine.org/en/4.0/classes/class_concavepolygonshape3d.html

### 17.13 Water physics (Area3D, CharacterBody, buoyancy, determinism)
- https://docs.godotengine.org/en/4.0/classes/class_area3d.html
- https://docs.godotengine.org/en/4.3/classes/class_characterbody3d.html
- https://docs.godotengine.org/en/4.4/tutorials/physics/interpolation/physics_interpolation_introduction.html
- https://docs.godotengine.org/en/4.4/classes/class_rigidbody3d.html
- https://zanderpolk.com/writing/how-buoyancy-works/
- https://benzar.co.uk/devlog/buoyancy-and-swim-controller/
- https://www.pixeldreamerstudio.com/learn/floating-object-bobs-forever-or-flies-out-of-water-buoyancy-rigidbody3d/
- https://www.pixeldreamerstudio.com/learn/water-splash-when-falling-in/
- https://github.com/godot-jolt/godot-jolt
- https://genshin-impact.fandom.com/wiki/Water
- https://gamedevsuperpowers.com/lessons/real-time-fluids/agent/

*End of Playbook 53. Coordinator integration owed: BOUNDARIES ownership row, ROUTER entry, find_playbook.py route — deliberately not edited by this
file's author.*
## 18. Landform grammar, erosion, slope/aspect (2026-12-28)

Ownership: 53 terrain production; 21 verticality/natural contracts,
45 vegetation, 60 controller slope truth. Proposals, gates NOT RUN.
Decorations never fix ground: landform first, then materials, then props.

- Landform sentences, not noise blobs. Vocabulary: peak, ridge, shoulder,
  spur, slope, hollow, footslope, valley, pit, flat. Chains: ridge→
  saddle→spur→footslope→floodplain (route/landmark); hollow→gully→
  valley→confluence (drainage); plateau→cliff→talus→terrace (barrier);
  knoll→shoulder→bench→hollow (arena). Region dominated by undifferentiated
  "slope" = FAIL. Classify by slope/curvature/position at local + regional
  scale.
- Erosion pipeline: macro silhouette → drainage outlets → valley carving
  → hydraulic erosion → thermal erosion (talus/scree) → protected gameplay
  stamps → derived masks. Every basin has outlet/lake spill/intentional
  pit; flow accumulation sets channel width/depth, rivers never uphill;
  deposition = fertile/marsh/farm/settlement ground; hardness masks protect
  roads/plazas/shrines/arenas. Bake flow/wetness/soil/deposition masks,
  reuse for materials/vegetation/props/audio.
- Slope bands (tune vs controller): 0–8° buildable/plaza/farm, 8–25°
  normal traversal, 25–40° slow/steep sparse vegetation exposed soil/rock,
  >40° cliff, impassable without ramp/stairs. Slope profile varies:
  shallow base, steeper middle, flattening crown, asymmetric sides;
  constant gradient = ramp tell. No straight edge >~5 m unbroken
  (hill foot, path, shoreline, treeline, material boundary).
- Aspect: downslope direction drives sun/moisture — moist/moss/dense on
  shaded faces, dry/eroded/sparse on sun faces (pick hemisphere once per
  region, record it). Camera-facing slopes get clearest strata/paths/
  silhouettes; no important entrance/combat hidden behind a crest unsigned.
- Terraces: flat tread + distinct riser + retaining edge + toe drainage +
  obvious ramp/stair breaks; vary tread/edge, identical stacked rings =
  artificial. Cliffs are mesh inserts (strata, fracture, lip light, gullies,
  talus base), never stretched heightfield; avoid 8-bit height terracing.
- Biome transitions derive from region+elevation+slope+aspect+wetness+
  distance-to-water+noise, smoothstep with wobbled thresholds; sequence
  soil→cover→shrubs/rocks→trees/props→fog tint, ecotone has real width.
  Hard altitude ring / grass-to-snow line = texture error.
- Hybrid construction: heightfield/mesh ground for hills/valleys/drainage/
  masks/collision (one height per XZ — no caves/overhangs), authored meshes
  for cliffs/terraces/arches/cave mouths/retaining/hero rocks/settlement
  platforms. Few materials/draw calls, merge by chunk/material, instance
  rocks/vegetation, backdrop silhouettes beyond playable (52). Budget
  visible terrain, not continent.
- Gates TN1–TN3 NOT RUN: slope/aspect/biome/flow maps reviewed, no
  unintended pits; every cliff legible base + route logic; iso capture
  reads crests/valleys/terraces/camera-facing routes, transitions without
  hard bands, object-ground contact intact.

Sources: https://kreonit.com/services/environment-and-terrain-design/ ·
https://unity.com/blog/video-game-terrain-guide ·
https://sacridini.github.io/terraflux/tutorials/surface-metrics/geomorphons/ ·
https://docs.pinwheelstud.io/vista/docs/nodes-reference/hydraulic-erosion-2-node.html ·
https://docs.godotengine.org/en/stable/classes/class_heightmapshape3d.html
