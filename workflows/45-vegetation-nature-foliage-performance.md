# 45 — Vegetation / Nature Art + Foliage Performance (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. Scope, inputs, canon constraints; 2. Reference games — take / adapt / reject; 3. Construction taxonomy — geometry vs cards vs crossed planes; 4. The canopy A/B test (decide once, before vertical slice); 5. Building each plant class (Blender, pixel-texture 3D iso); 6. Materials, alpha and texture rules; 7. Wind sway — cheap mobile shader; 8. Instancing, chunking, LOD, impostors; 9. Budgets — per asset, per screen, per chunk. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


Researched 2026-12-27. Eclipsia: story dark-fantasy action RPG, **3D isometric, orthographic camera, pixel-style textures, mobile-only Android touch (no desktop), Blazium 0.9.149 / Godot 4.8-line + GDScript, Blender models, free tools only**. Chapter 1 (Briarford / West) first, vertical slice next. Canon/master directive win on any conflict with this file.

> **How to read numbers — every number in this file is one of:**
> - `[Sourced: <source>, <date>]` — taken from a cited source in §18. General calibration, **not** an Eclipsia measurement.
> - `[Canon]` — locked story/design law (see §1.2).
> - `[local NN]` — already decided/proposed in another playbook; this file cross-references it instead of re-deciding it.
> - `[Proposal]` — a starting budget/rule invented here for Eclipsia, to be validated in-engine at gameplay zoom and on a real phone, then locked or revised. Never quote a proposal as a measured result, and never report editor FPS as phone FPS `[local 08]`.
>
> Dates on web sources are the access date (2026-12-27) unless the source itself carries a publication date, which is then given.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns vegetation craft/perf; canopy cluster scale, saturation ceiling and quiet-vs-focal detail follow 04 EF2/EF4 so trees stop competing with Elyra.


## 0. Verdict in one page

1. **Solid geometry first, alpha cards second** `[Proposal]`. Eclipsia's fixed ortho camera, pixel textures and phone GPU all argue against the classic realistic-foliage stack (hundreds of stacked alpha leaf cards). Tree canopies and bushes are **faceted solid volumes** (displaced icosphere/cone lobes, pixel-textured, vertex-colour AO) — opaque, no sorting, no discard, real shadows, clean occlusion fade. Alpha-scissor **cards** are reserved for things that are genuinely thin: ferns, flowers, reeds, ivy, hanging moss, pine-needle fringe; grass is geometry blades (§5.3). This is the single biggest performance and readability decision in this file; §4 gives the A/B test that could overturn it for canopies before the vertical slice locks.
2. **Alpha scissor, never alpha blend, for foliage** `[Sourced: Godot docs, accessed 2026-12-27]`. Godot's own docs call alpha scissor "ideal for foliage and fences"; alpha-blended materials are slow, sort badly and cannot cast shadows. Alpha **hash** (dither) is kept for fades only (occlusion, LOD/distance fade), matching `24 §10` / `43 §5`. Blend remains VFX territory (`15`), not vegetation.
3. **Everything repeated is a chunked MultiMesh** `[local 08/26/41]`. One `MultiMeshInstance3D` per **cell × species/kind × LOD band**, tight custom AABB, shared material. A single world-wide MultiMesh defeats frustum culling and per-instance LOD because Godot culls and LODs the node as one object `[Sourced: Godot MultiMesh docs, accessed 2026-12-27; local 26 §7.3]`.
4. **Wind is one cheap vertex shader, shared by all vegetation** `[Eclipsia proposal, §7]`. Two sine terms (slow sway + small flutter), weight painted into vertex colour, phase from instance custom data / world position, gust travelling in world space. No noise texture fetch, no per-frame GDScript, no skeleton. Amplitude in centimetres, not metres — at iso zoom, big sway reads as jelly and hides telegraphs.
5. **Vegetation never hides gameplay** `[canon-adjacent: local 07/15/24/43]`. Elyra, enemies and telegraphs must read through, over or around every plant. Tall masses go on the far side of play space, camera-side planting stays low, arenas have keep-clear radii, and canopy occlusion uses the same dither-fade + X-ray safety net as roofs (`43 §5`). A tree that hides a telegraph is a level bug, not an art choice.
6. **Density is budgeted per screen, not per km²** `[Eclipsia proposal, §9]`. The ortho camera sees a known, small ground area; budgets are written as "instances/tris/draw calls in the worst visible screen" and enforced by the scatter bake (`26 §7.3`), not wished for.
7. **Corruption and sanctuary colour law applies to plants exactly as to everything else** `[Canon, §1.2]`: purple = corruption, white crystal = sanctuary/Elyra only, corruption never in Briarford plaza, navy = Briarford heraldry. No purple flowers as decoration, no white crystal trees as set dressing.

What this file does **not** do: re-decide prop budgets (`03`/`41`), texel density/palette (`04`), frame/draw-call totals (`08`), VFX and telegraph design (`15`), world/region structure (`21`), lighting/shader family (`24`), scatter algorithm/seed architecture (`26`), or roof/occlusion policy (`43`). It plugs vegetation into those decisions.

---

## 1. Scope, inputs, canon constraints

### 1.1 Scope

In scope: trees, bushes/hedges, grass, flowers, ferns/undergrowth, reeds/wetland plants, ivy/vines, crops/orchard rows, dead/corrupted vegetation, distant forest/backdrop planting, their construction, materials, wind, instancing, LOD/impostors, placement rules, ground contact, occlusion/readability, region/season variants, Blender→GLB route, and QC gates.

Out of scope (owned elsewhere): terrain/ground material itself (`21`/ `26` + ground work), rocks/ruins as props (`03`), weather particles and falling leaves as VFX (`15 §10`), sanctuary crystal and corruption VFX (`15 §9`), enemy/actor art (`02`/`31`), lighting rig and day/night (`24`), streaming/save architecture (`20`), scatter determinism and seed scheme (`26 §3`). Where vegetation touches those systems, this file states the interface, not a second design.

### 1.2 Canon constraints `[Canon]`

- **Purple = corruption.** No decorative purple foliage, flowers or glow-plants in healthy areas. Purple enters vegetation only as corruption stages (§12.3), increasing toward corrupted zones.
- **White crystal = sanctuary / Elyra only.** No crystal trees, crystal flowers or white-crystal undergrowth as generic fantasy dressing. Sanctuary planting is healthy, pale/gold-accented *living* growth around the crystal, never crystal itself (`15 §9.2`).
- **Corruption never in Briarford plaza.** Plaza planting is tended, healthy, civic: planters, a hero tree, hedges, flower beds. The first corrupted plant the player sees is a story beat outside the plaza, placed by a writer/level designer, not by scatter.
- **Navy banners = Briarford heraldry** (small red cross). Vegetation must not compete: no navy-blue flower drifts massed under banners where they would read as heraldry, and banner poles keep a vegetation keep-clear so the banner silhouette stays clean.
- **Five regions, distinct identity** `[Canon; local 21]`: West (humans/battlefield — Aldenmere, Briarford, Millow, Veywatch), South (beastfolk), East (dwarves/dragons), North (elves), Center (mixed/ artificial beings, ruined Threnos). Each region's vegetation is part of its nameable identity (§12.1), not a recolour.
- **Chapter 1 first.** Only West/Briarford vegetation is production scope now. Other regions get species *direction* (§12) so West assets are not built in a way that blocks them — no production assets for later chapters before Chapter 1 is ready.

### 1.3 The camera fact that shapes everything

- Ortho camera, `size` (vertical world units visible) starting at **10–14** for town combat `[local 01]`. Zoom = `size`, not camera distance.
- Consequence 1 — **screen ground area is roughly constant**. At `size = 12` `[Eclipsia proposal, mid of local 01 range]` on a landscape phone (aspect ≈ 16:9 to 20:9 `[Eclipsia proposal — confirm landscape lock, §16]`), the visible ground patch is on the order of **20–27 m wide × 15–20 m deep** once the iso pitch is accounted for `[Eclipsia proposal — measure in the real rig, do not trust this arithmetic]`. Every density budget in §9 is per that patch.
- Consequence 2 — **distance-based LOD barely varies across one screen**. In ortho, everything on screen is at a similar camera distance; LOD/impostors earn their keep at the streaming ring and in backdrop forests, not between the top and bottom of one view (§8). `visibility_range_end` measured from the camera therefore behaves unintuitively for ground planting — prefer chunk-ring logic driven by distance to Elyra (§8.3).
- Consequence 3 — **the player sees tops**. Canopy top surfaces, hedge tops and grass-tip colour carry more of the read than trunks or stems. Budget texture/silhouette effort accordingly (§5).

---

## 2. Reference games — take / adapt / reject

Benchmark rule: ≥3 reference games for substantial work `[canon/local AGENTS]`. Five are used here, each for a different question. None of them is Eclipsia's exact stack (3D iso + pixel textures + Android), so every borrowing is labelled take/adapt/reject.

### 2.1 Alabaster Dawn / CrossCode (Radical Fish) — pixel readability in lush scenes

Alabaster Dawn is a 2.5D action RPG "combining pixelart with a subtle 3D perspective", building on CrossCode; environments are described as lusher and larger than CrossCode's while keeping combat readable, with a "restoring nature" arc from wasteland to green `[Sourced: Radical Fish press kit; Power Up Gaming EA review 2026-05-12; RPGFan 2025-09-18 — all accessed 2026-12-27]`.

- **Take:** vegetation density must survive combat readability — lush framing at screen edges, calmer ground where fights happen. Nature restoration as a visible state change (wasteland → green) maps directly onto Eclipsia's corruption/sanctuary axis (§12.3).
- **Adapt:** their pixel art is authored sprites over 3D; Eclipsia's pixels are textures on 3D geometry. The lesson transfers as *silhouette + value discipline* (§5.4), not as a sprite pipeline.
- **Reject:** sprite-card trees as the main construction. In a real 3D ortho scene with dynamic light/shadow and occlusion fade, flat billboards fight the lighting rig (`24`) and the fade system (`43`).

### 2.2 Hades (Supergiant, 2020) — reserved colour + stage-set biomes

Fixed isometric-ish camera, environments art-directed "like a stage set", strict per-biome palette identity, reserved colour discipline (hero colour never a region colour), readability tuned iteratively in combat `[Sourced: ArtStation Hades art-style breakdown, accessed 2026-12-27; teemo.dev art-direction systems analysis, accessed 2026-12-27]`.

- **Take:** reserved-colour law for vegetation (already canon for purple/white crystal — Hades is the proof it works at combat speed); each region gets a vegetation palette *and* silhouette family, not just a hue shift (§12.1); foreground planting frames, never covers, the fight.
- **Adapt:** Hades biomes are enclosed rooms; Eclipsia is an open world with gradual transitions (`21`). Palette discipline applies per ecotope with transition corridors, not hard room cuts.
- **Reject:** painterly high-detail foliage texture. Eclipsia's pixel texel density (`04`: 64 px/m [superseded → 128 px/m town] primary candidate) cannot carry it and must not try — detail comes from silhouette and value steps.

### 2.3 TUNIC (Andrew Shouldice, 2022) — chunky solid vegetation in iso 3D

Low-poly isometric diorama: "trees are fat and round, grass patches are chunky", warm palette with cool shadows, baked AO + directional light instead of surface noise, route/actor/interactables readable together `[Sourced: ArtStation Tunic art-style breakdown; artstyle.games miniature/diorama guide — accessed 2026-12-27]`.

- **Take:** this is the closest construction reference for Eclipsia trees/bushes — solid, chunky, slightly oversized vegetation volumes that read as crafted objects, grounded by AO/contact darkening (§10). Slight scale exaggeration (fat canopy, thick trunk) beats naturalistic scale at iso distance.
- **Adapt:** TUNIC is smooth-shaded and untextured-looking; Eclipsia adds pixel texture + palette ramps (`04`) and a darker fantasy value range. Keep the volume language, change the surface language.
- **Reject:** hiding gameplay-critical space behind vegetation as a puzzle device. TUNIC hides secrets behind geometry on purpose; Eclipsia combat/telegraph rules forbid the equivalent (`43 §5`).

### 2.4 Ghost of Tsushima (Sucker Punch, GDC 2021) — grass as instanced geometry + clumping

Procedural per-blade grass: ~83,000 blades drawn in ~2.5 ms in the representative scene, blades as cubic Bézier geometry (15 verts near, 7 far), GPU culling stages, Voronoi clumping so fields have structure instead of uniform randomness, wind from scrolling noise, broad coherent swaths of one grass/flower type rather than mixed noise `[Sourced: GDC 2021 talk summary, accessed 2026-12-27]`.

- **Take (principles, not numbers):** geometry blades/tufts instead of alpha cards where possible; **clumping** — controlled randomness beats pure random scatter (§11.3); broad single-species swaths read better than confetti mixes; layered culling (cheap tests first); wind as a travelling field, not per-plant random jitter (§7).
- **Adapt:** Eclipsia has no compute-shader grass pipeline and does not need one — the visible patch is ~20 m, not a horizon. The same principles land as: baked scatter into chunked MultiMesh (`26`), tuft geometry (§5.3), vertex-shader wind (§7).
- **Reject:** the scale and the tech. 83k blades / compute generation / indirect draws are console-horizon solutions; copying them to a phone iso game would spend the whole frame budget proving a point nobody can see. Also reject grass tall enough to hide the character — in Eclipsia that is a readability failure, not immersion.

### 2.5 CrossCode (2018) — height, occlusion and ground clarity (supporting)

CrossCode's isometric pixel world is the local reference for height readability `[local 21]`. For vegetation specifically:

- **Take:** ground plane stays visually quiet under combat; vertical elements (trees, cliffs) mark edges and height changes; the walkable surface is never ambiguous because of decoration.
- **Reject:** 2D Y-sort tricks. Eclipsia has real depth, real shadows and a fade system; planting must work in 3D, not imitate sorting.

### 2.6 What no reference gives us

No reference above ships pixel-textured 3D vegetation on Android with touch combat. Density, overdraw and thermal numbers therefore cannot be borrowed — they are proposals (§9) until device proof (`08` method) replaces them. Any agent claiming a reference game "proves" an Eclipsia foliage budget is overclaiming; flag it in review.

---

## 3. Construction taxonomy — geometry vs cards vs crossed planes

### 3.1 The three constructions

| Construction | What it is | Strengths | Weaknesses |
|---|---|---|---|
| **Solid volume** | Closed low-poly mesh (lobes/cones/icosphere-derived), opaque pixel texture | No discard/overdraw, real shadow, clean fade, reads from iso top view, cheap fragment | Silhouette can look blobby; needs good lobe shapes + texture breakup |
| **Alpha card(s)** | One or more textured quads, alpha-scissor cutout | Leafy/fern/flower detail cheap in tris; thin shapes possible | Discard kills early-Z for that draw `[Sourced: foliage overdraw analyses, accessed 2026-12-27]`; flat from some angles; shadow needs cutout in shadow pass too |
| **Crossed planes** | 2–3 cards intersecting at 60–90° (classic grass tuft / small bush) | Volume illusion from iso angle, very low tris, instancing-friendly | Visible X from top if cards too tall/wide; overdraw where cards overlap on screen |

Overdraw maths that drives the choice: stacked alpha cards make the GPU shade the same screen pixel many times — dense realistic foliage can run the leaf shader 10–15× per pixel before depth rejection helps, because `discard` prevents early-Z rejection `[Sourced: Cinevva foliage-overdraw analysis 2026-05-11, accessed 2026-12-27]`. On tile-based mobile GPUs, discard can also disable hidden-surface removal benefits for the draw `[Sourced: same; local 08 §7]`. Solid opaque volumes have none of this cost. That is why §0 rule 1 exists.

### 3.2 Assignment per plant class `[Proposal]`

| Plant class | Construction | Why |
|---|---|---|
| Broadleaf tree canopy | **Solid lobes** (3–7 displaced icosphere/cone lobes) + optional card fringe at silhouette edge only if A/B test (§4) demands it | Top-down read, shadow, fade, no overdraw |
| Pine/conifer | **Solid stacked cones** (3–5 tiers, faceted) or solid tier discs with jagged rim geometry | Tier silhouette is geometry, not alpha |
| Bush / hedge | **Solid volume** (squashed lobe / rounded box hedge) | Camera-side hedges must fade/hide cleanly; cards shred under dither fade |
| Grass tuft | **Geometry blades** (tapered triangle strips, §5.3) in a tuft; crossed-card tuft only as Low-tier/LOD variant | No alpha at all = cheapest fragment; Ghost-of-Tsushima principle at Eclipsia scale |
| Fern / undergrowth frond | **Alpha cards**, tight-cut, few per plant | Genuinely thin, layered shape geometry can't fake cheaply |
| Flowers | **Crossed cards** (2 planes) or tiny geometry head on stem quad; heads as small solid octahedra for hero flower beds `[Proposal]` | Colour pop is the read; keep cards small so overdraw stays trivial |
| Reeds / wheat / crops | **Crossed cards or blade geometry**, instanced in rows/swaths | Thin verticals; rows read as agriculture (§11.4) |
| Ivy / vines on walls | **Alpha cards** hugging the wall + a few solid leaf clumps at base | Must follow architecture; keep off doors/signs/banners |
| Hanging moss / willow strands | **Alpha cards**, sparse, far-side only | Occlusion risk; never over paths/arenas |
| Dead tree / corrupted tree | **Solid trunk/branches, no canopy or sparse card remnants** | Silhouette storytelling; corruption stages §12.3 |
| Distant forest backdrop | **Merged solid cones/lobes or impostor cards** (§8.4) | Never individual detailed trees beyond the play ring |

### 3.3 Card discipline (when cards are used)

- **Tight-cut the card mesh to the silhouette.** Replacing rectangular quads with tight 6–12-triangle cutouts can cut transparent screen coverage by roughly 40–65% in realistic foliage `[Sourced: Mint foliage guide, accessed 2026-12-27 — realistic-foliage calibration, direction transfers, exact % does not]`. Eclipsia rule: transparent margin **< 20% of card area** `[Eclipsia proposal, adopting the sourced ceiling from same guide]`.
- **Binary alpha in the texture.** Pixel-art cutouts are authored 0-or-255 alpha, threshold 0.5 `[Proposal]`; semi-transparent edge texels only create mip erosion and halo problems (§6.3). Production alpha-test cutoffs in realistic foliage sit around 0.38–0.50 `[Sourced: Mint foliage guide, accessed 2026-12-27]`.
- **Double-sided, normals bent up/out.** Cards shade as one volume, not as noisy flat patches: bend card normals toward the canopy centre / upward (spherical/radial normals) `[Sourced: Foliage Prep and foliage-normal guides, accessed 2026-12-27]`. For grass, normals bent toward up make tufts light like the ground they grow from `[Proposal]`.
- **Cull mode:** cards `cull_disabled` (double-sided) `[Proposal]`; solid volumes `cull_back` as normal `[local 24]`. Double-sided doubles fragment coverage where cards overlap — another reason cards stay small and sparse.
- **No card bigger than it needs to be.** A 4 m canopy card is an overdraw billboard; a 0.4 m fern card is decoration. Card size caps are in §9.2.

---

## 4. The canopy A/B test (decide once, before vertical slice)

Solid vs card canopy is the one construction choice big enough to deserve a measured test instead of an opinion `[Proposal]`:

1. Build **one** Briarford broadleaf tree both ways, same trunk, same palette, same texel density (`04`), same triangle ballpark (§9.2): - **A — solid lobes**, pixel texture, vertex AO. - **B — alpha cards** (tight-cut, radial normals), same texture family.
2. Place **20 instances** `[Eclipsia proposal — worst-screen tree count from §9.1]` of each in the test street/plaza scene, gameplay zoom, day + night, wind on, Elyra + enemies + telegraphs active.
3. Capture in the real Blazium renderer (internal capture mandatory for visual work `[canon/master]`) and profile on device (`08` method): frame ms, draw calls, overdraw debug view, shadow quality, occlusion-fade behaviour walking behind both.
4. **Decision rule:** solid wins ties (cheaper, safer fade/shadow). Cards win only if solid reads as "green rocks" in captures *and* card version holds frame budget on the weaker test phone with margin. Record the result in this file + `30` art bible; delete the losing variant's assets (non-needed material is deleted, not archived `[canon/master]`).

Until that test runs, canopy construction status is **NOT RUN** (§15) and all canopy assets are candidates, not final.

---

## 5. Building each plant class (Blender, pixel-texture 3D iso)

General rules inherited, not repeated: real scale 1 unit = 1 m, base pivot at ground centre, silhouette first, one texel density, one palette, judge in-engine at game camera `[local 03/04]`. Vegetation additions below. All dimensions `[Proposal]` unless labelled otherwise; Elyra height is the scale reference in every capture `[local 03]`.

### 5.1 Trees

- **Trunk:** 6–8-sided tapered cylinder `[Eclipsia proposal, in line with local 03 cylinder guidance: 8 small/background, 12 standard]`, slight lean/bend baked per variant (not per instance — instance rotation/scale gives variety, §11.3), 2–4 root flares as geometry wedges at base for ground contact (§10), 2–3 main branches as tapered cylinders disappearing into canopy. Bark texture from the shared atlas/trim (`04`), vertical streaks, darker at base (vertex-colour gradient).
- **Canopy (solid):** 3–7 lobes, each a subdiv-1/2 icosphere displaced with noise, squashed vertically (wider than tall reads better from iso top view), overlapping so no gaps show sky/ground through the crown. Flat-shaded facets *or* smooth with strong texture breakup — pick per species family and stay consistent within it; mixing facet styles inside one species reads as two games `[Proposal]`. Underside lobes darker (vertex AO), top lobes carry the highlight ramp step. Silhouette must be irregular: a perfect sphere canopy is a rejected asset (§14).
- **Canopy height clearance:** lowest canopy point **≥ 2.2 m** over paths/doors where Elyra/NPCs walk under `[Proposal]`, or the tree is placed so nobody walks under it. Orchard trees may be lower only inside fenced orchard plots with no through-route.
- **Species variants per region:** minimum **3 tree variants + 1 hero tree** for Briarford/West `[Proposal]` (e.g. plaza hero oak-like, street tree, orchard tree, wildwood tree). One tree model repeated is the fastest "same asset" tell Neonyne has rejected in other asset families; variation comes from variant × yaw × scale (0.85–1.15 `[Proposal]`) × tint (§11.3), never from non-uniform squash that breaks texel density visibly.
- **Pines/conifers:** stacked faceted cones, tier rims jagged by vertex displacement, trunk mostly hidden, snow/dust only as region variant (§12), never white-crystal sparkle `[Canon]`.

### 5.2 Bushes, hedges, shrubs

- Solid squashed lobes, **0.5–1.2 m** tall `[Proposal]`; camera-side (south) planting **≤ 0.8 m** so it never covers Elyra's feet/telegraph edge `[Eclipsia proposal, extends local 43 §5 low-camera-side rule]`.
- Hedges: rounded-box runs with lobe breakup on top edge, built as 1–2 m segments instanced/merged like fence runs `[local 03 fence pattern]`; corners as dedicated pieces, not stretched segments.
- Flowering shrubs: solid green volume + small card/geometry flower dots on top surface only (visible from iso), colour from palette accents — never purple in healthy areas `[Canon]`.
- Berry/fruit dots: tiny solid octahedra merged into the bush mesh, one material, no separate draw.

### 5.3 Grass

- **Tuft = geometry blades.** One tuft mesh: **5–9 tapered blades**, each blade a 2-triangle tapered strip (or 4 triangles with a mid bend for hero tufts) `[Proposal]`, blades fanned at varied yaw/lean, heights **0.18–0.45 m** by ecotope `[Proposal]` — ankle-to-shin on Elyra, never knee-high in combat areas (feet and telegraph edges must stay visible, §10.3).
- Blade colour: vertex-colour root→tip gradient (dark root = fake AO, lighter tip), ground-matching hue family; texture optional — a flat palette colour + gradient beats a noisy blade texture at this size `[Proposal]`. If textured, one atlas cell shared by all grass.
- Normals bent upward so tufts shade like ground, not like walls `[Proposal]`.
- **Ground texture does the heavy lifting.** Grass tufts are accent and edge-breakup over a good ground material (`04`/`21`), not a carpet. If removing tufts makes the ground look broken, fix the ground; adding 5,000 tufts to hide bad ground is an anti-pattern (§14) and repeats the "decorations ≠ ground fix" lesson `[Canon]`.
- Trampled/worn grass near paths: density mask, not shorter models (`26 §7.2`).

### 5.4 Flowers, ferns, undergrowth

- **Value before hue.** At gameplay zoom a flower reads as a bright dot cluster; paint heads at the palette's light steps, leaves one step darker than surrounding grass, or they vanish `[Eclipsia proposal, applying local 15 §1.1 value-first rule]`.
- Flower patch = one instanced crossed-card or geometry-head mesh, planted in **drifts/swaths of one colour** (§2.4), not confetti. Briarford civic beds: ordered rows in planters/beds; wild meadow: clumped drifts.
- Ferns: 5–7 tight-cut cards radiating from a centre, darker than grass, placed in shade/under trees/near water (`26 §7.2` moisture bias). Fern card alpha silhouette must be chunky pixel shapes — hair-thin fronds erode in mips and shimmer (§6.3).
- Gatherable herbs (gameplay): distinct silhouette + slight emissive- free highlight ring/base readability per interactable rules (`42`); never distinguished by purple/white-crystal colour `[Canon]`. Stable IDs and respawn anchors are `26`/`19` territory.

### 5.5 Reeds, crops, orchard, wetland

- Reeds: blade-geometry tufts taller (**0.8–1.4 m** `[Proposal]`) at water edges only, keep-clear from crossings/fords where combat happens; reflection is not required on Mobile renderer — fake with darker water-edge ground band (`24` owns water/atmosphere).
- Wheat/crops: instanced crossed cards or blade tufts in **rows** with head colour band; fields are a West/Briarford identity element (farmed, tended land vs battlefield wilds). Harvest state variants (green → gold → stubble) are story/season states (§12.2), built as tint + height-scale variants of one mesh where possible.
- Orchard: lower, rounder canopies in grid rows with fruit dots; rows must not create a maze that hides enemies — row spacing **≥ 3 m** with clear sight lanes `[Proposal]`.

### 5.6 Ivy, vines, moss, dead wood

- Ivy cards hug walls, avoid doors/windows/signs/banners/interactables; top edge irregular, bottom denser. Ivy never covers a quest-critical surface.
- Dead trees: solid gnarled trunk/branches, no canopy, silhouette storytelling for battlefield/corruption-edge areas. A dead tree in Briarford plaza is a story decision, not scatter output.
- Fallen logs/stumps: solid props (`03` budgets), moss = green vertex tint on top faces, not extra cards.

---

## 6. Materials, alpha and texture rules

### 6.1 Material family

Vegetation uses the shared world material family (`24 §11`: `world_toon` / StandardMaterial equivalent), with **one foliage variant** added `[Proposal]`:

| Material | Used by | Key settings |
|---|---|---|
| `mat_veg_solid` | Canopies, bushes, hedges, trunks (atlas), dead wood | Opaque, `cull_back`, nearest-mipmap sampling per `04` lock, vertex colour multiply (AO/tint/wind weight is *not* colour — see §7.2), roughness ~1, no normal map `[local 24 §12]` |
| `mat_veg_card` | Ferns, flowers, reeds, ivy, moss, card fringe | **Alpha scissor**, threshold 0.5 `[Proposal]`, `cull_disabled`, same atlas, wind shader (§7) |
| `mat_veg_grass` | Grass/reed blade geometry | Opaque (no alpha), `cull_disabled` (blades seen both sides), vertex gradient, wind shader |
| `mat_veg_fade` | Occlusion/LOD fade variant of the above | Alpha hash / Bayer dither discard, instance `fade_amount` `[local 24 §10]` — only occluder materials carry it |

- **One atlas for all Chapter 1 vegetation** `[Proposal]`: bark, leaf-canopy breakup, fern, flower heads, reed, ivy, moss in one **512×512** atlas `[Proposal]` at locked texel density (`04`: 64 px/m [superseded → 128 px/m town] candidate ⇒ 512 px ≈ 8 m of surface — ample for cells). One material + one atlas = MultiMesh batches stay batched. Per-species unique materials are a review flag (§14).
- Texture samples per fragment ≤ 2 `[local 24 §12]`; vegetation target is **1** (albedo atlas only). No normal/ORM maps on vegetation `[Eclipsia proposal, extends local 24]`.
- Emissive: **none** on healthy vegetation. Corruption glow and sanctuary accents are VFX/emissive systems (`15 §9`), counted there, not smuggled into plant materials.

### 6.2 Alpha test vs blend vs hash — the decision table

| Mode | Verdict for vegetation | Reason |
|---|---|---|
| Opaque (Disabled) | **Default** — solid volumes, grass blades | Fastest, all features supported `[Sourced: Godot StandardMaterial docs, accessed 2026-12-27]` |
| Alpha scissor | **Cards only** | Faster than blend, no sorting issues, can cast shadows, "ideal for foliage and fences" `[Sourced: Godot docs, accessed 2026-12-27]`; cost = discard/early-Z (§3.1), contained by tight cards |
| Alpha hash | **Fades only** (occlusion, distance/LOD fade) | Dithered, can cast shadows `[Sourced: Godot docs, accessed 2026-12-27]`; noisy as a permanent leaf edge, wrong for pixel look |
| Alpha blend | **Banned for vegetation** | Slow, sorted, cannot cast shadows `[Sourced: Godot docs, accessed 2026-12-27]`; crossed blended planes sort wrong from every angle. Blend belongs to mist/halos/trails (`15`) with screen-coverage caps |

Settlement test inherited from `08 §7`: if a card-heavy area misses frame budget on device, A/B scissor vs opaque-geometry replacement for that plant class and keep the measured winner — do not argue from desktop/editor numbers.

### 6.3 Mip erosion, halos, shimmer

- Alpha-tested foliage erodes at distance: mip averaging drops thin features below threshold and canopies "go bald" `[Sourced: Mint foliage guide, accessed 2026-12-27]`. Eclipsia mitigations, in order: (1) chunky pixel silhouettes — no 1-texel fronds/stems in card alpha; (2) binary alpha + threshold 0.5; (3) dilate RGB colour outward into transparent margins so mip/compression bleed pulls leaf colour, not black/white halo `[Eclipsia proposal, adopting sourced dilation practice; margin ≥4 px at 256 in local 04]`; (4) nearest-with-mipmaps sampling per `04` lock — verify shimmer in motion at gameplay zoom, day and night.
- ETC2/ASTC VRAM compression on mobile `[local 08]`: check card alpha edges after compression on device; block compression + binary alpha can fringe. If fringe appears, the fix order is: bigger atlas cell → thicker silhouette → lossless for that atlas (tiny at 512², `[Proposal]`) — never accept haloed leaves as "style".
- Alpha antialiasing modes exist for scissor/hash materials `[Sourced: Godot docs, accessed 2026-12-27]`; default **off** for pixel look `[Proposal]` — hard texel edges are the style. Revisit only if captures show crawling edges worse than softening.

### 6.4 Shadows

- Trees/bushes/hedges: **cast shadows** (solid volumes make this cheap and correct). Shadow map/atlas discipline is `08`/`24` (2048 start, tight distance).
- Grass tufts, flowers, ferns: **cast_shadow off** `[Proposal]` — thousands of tiny casters buy noise in the shadow map and vertex cost in the shadow pass; grounding comes from root darkening + contact blob (§10). Wind shader `vertex()` also runs in shadow passes for casters `[Sourced: foliage shader guides, accessed 2026-12-27]` — another reason small plants don't cast.
- Card plants that must cast (hero fern by a door): alpha scissor casts cutout shadows correctly `[Sourced: Godot docs]`; verify the shadow is leaf-shaped, not rectangle-shaped, in capture — rectangle shadow = shadow pass ignoring cutout = FAIL (§15).
- Faded occluder canopy: shadow stays solid while faded `[local 24 §10]`; dithered checkerboard shadow on the ground is a FAIL.

---

## 7. Wind sway — cheap mobile shader

### 7.1 Design rules

- **One wind system for the whole game** `[Proposal]`: global uniforms (direction, strength, gust speed) driven by one controller (weather/story states scale strength; `15 §10` owns weather). Trees, grass, banners and reeds must agree on wind direction or the scene reads as broken.
- **Two frequencies:** slow sway (whole plant) + small flutter (tips/ leaves). Centimetres, not metres `[Sourced principle: foliage guides, accessed 2026-12-27]`. Starting amplitudes `[Proposal]`: grass tip ≤ **0.06 m**, fern/flower ≤ **0.04 m**, bush canopy ≤ **0.03 m**, tree canopy ≤ **0.08 m** at crown top, trunk base exactly 0. Storm/story states may scale global strength ×2–3 `[Proposal]` — test telegraph readability at max strength, not just calm.
- **Gusts travel.** Phase from world position so a gust visibly crosses a field/street; neighbours move together, distant plants don't sync `[Sourced principle: Ghost of Tsushima wind field; foliage guides]`. Whole-forest identical sway = phase bug (§14).
- **No texture fetch, no noise texture** in the vertex shader `[Proposal]`: two sines + hash phase is enough at iso zoom and costs nothing measurable. Curl-noise fields and baked gust textures are rejected for Chapter 1 (complexity without visible payoff on a 20 m screen).
- **Player/enemy bend (grass parting):** cheap enough to include in Chapter 1 **if capture-clean** `[Eclipsia proposal, §17.7]`: pusher uniforms (player + ≤3 nearest large enemies) in vertex shader; small enemies do not bend grass (telegraph noise). Cut without regret if it fights telegraphs. Trails/trample memory rejected for Ch1 (§17.7).
- **Quality scaling:** Low tier may halve flutter or freeze wind phase updates `[Proposal]`; wind is never gameplay information, so scaling it is always safe.

### 7.2 Data contract (authored once, used by every plant)

| Channel | Meaning | Authored where |
|---|---|---|
| Vertex colour **R** | Sway weight: 0 at root/trunk base → 1 at canopy/tips | Blender vertex paint / scripted gradient by height `[Proposal]` |
| Vertex colour **G** | Flutter weight: 0 stem → 1 leaf/tip edge | Blender; grass blades: G = height fraction |
| Vertex colour **B** | Per-branch/per-card phase offset (constant per branch/card) | Blender script: random constant per connected component `[Proposal]` |
| Vertex colour **A** | Baked AO / interior darkening multiplier | Blender bake or hand gradient (underside dark) |
| Instance custom data **R** | Per-instance phase | Scatter bake (`26`) via `set_instance_custom_data` |
| Instance custom data **G** | Per-instance tint variation (dry↔lush) | Scatter bake, low-frequency patches (§11.3) |
| Instance colour | Overall tint multiplier (season/region/corruption stage) | Scatter bake / runtime state change (§12) |

Conflict warning: vertex colour is also the AO/tint channel in `mat_veg_solid` (§6.1). The contract above resolves it: **RGB = wind data, A = AO**, and visible tint comes from texture × instance colour × A. Do not also paint visible colour into RGB or wind weights become colour noise. Validator checks channel ranges (§13.3). If a future asset needs painted vertex colour, it needs a different material and a written exception.

Godot mechanics: `INSTANCE_CUSTOM` carries per-instance custom data into the shader; `MODEL_MATRIX[3].xyz` is the per-instance world origin (using `NODE_POSITION_WORLD` instead syncs the whole MultiMesh — a known bug pattern) `[Sourced: Godot spatial shader docs 4.4; foliage shader guides — accessed 2026-12-27]`. Enable `use_custom_data` (and `use_colors` if instance colour is used) **before** setting `instance_count`, or buffers resize wrong `[Sourced: Godot MultiMesh docs, accessed 2026-12-27]`.

### 7.3 Reference shader skeleton `[Eclipsia proposal — own code, verify built-ins in Blazium 0.9.149]`

```glsl
shader_type spatial;
render_mode cull_disabled, diffuse_lambert, specular_disabled,
            world_vertex_coords;
// cull_disabled only for card/grass variant; solid variant: cull_back.
// Card variant adds: ALPHA_SCISSOR_THRESHOLD in fragment().

uniform sampler2D albedo_tex : source_color, filter_nearest_mipmap;
uniform vec2  wind_dir = vec2(0.86, 0.51);      // global, normalised
uniform float wind_strength = 1.0;               // global state scale
uniform float sway_amp = 0.06;                   // metres at weight 1
uniform float flutter_amp = 0.02;
uniform float gust_scale = 0.08;                 // world-space frequency
uniform float gust_speed = 1.4;
uniform vec3 dry_tint : source_color = vec3(0.92, 0.88, 0.72);
uniform vec3 lush_tint : source_color = vec3(0.85, 1.05, 0.85);

varying vec4 v_col;      // vertex colour: RGB wind data, A = AO
varying vec3 v_tint;     // instance colour tint

void vertex() {
    v_col = COLOR;
    v_tint = mix(dry_tint, lush_tint, INSTANCE_CUSTOM.g); // §7.2 tint variation
    vec3 origin = MODEL_MATRIX[3].xyz;
    float phase = INSTANCE_CUSTOM.r * 6.2831853 + COLOR.b * 6.2831853;
    float gust = sin(dot(origin.xz, wind_dir) * gust_scale
                     - TIME * gust_speed + phase * 0.35);
    float sway = (0.55 + 0.45 * gust) * sway_amp * COLOR.r;
    float flutter = sin(TIME * 3.7 + phase + VERTEX.y * 2.0)
                    * flutter_amp * COLOR.g;
    vec2 disp = wind_dir * (sway + flutter) * wind_strength;
    VERTEX.xz += disp;               // world_vertex_coords: VERTEX is world
    // Keep roots planted: COLOR.r = 0 at base guarantees no slide.
}

void fragment() {
    vec4 tex = texture(albedo_tex, UV);
    ALBEDO = tex.rgb * v_tint * v_col.a;
    ALPHA = tex.a;
    ALPHA_SCISSOR_THRESHOLD = 0.5;   // card variant only
    ROUGHNESS = 1.0;
}
```

Notes for the implementer:

- `world_vertex_coords` makes displacement direction true world wind regardless of instance yaw — without it, rotated trees sway in rotated directions `[Eclipsia proposal; verify render mode in Blazium]`. Alternative is inverse-transforming the displacement; pick one, test with rotated instances in capture.
- Expand `custom_aabb` / cull margin on wind-displaced MultiMeshes so swaying tips are not frustum-clipped at screen edge `[Sourced practice: grass shader guides, accessed 2026-12-27]` — margin **0.25 m** `[Proposal]` covers max amplitude + scale.
- Shader variants: solid / card / grass / fade = 4 variants of one shader via render-mode defines or duplicated files kept in sync. Variant count is a compile/QC cost (`24 §12`); do not fork per species.
- Prewarm vegetation materials before combat areas load (first-use hitch rule `[local 08/24]`).

---

## 8. Instancing, chunking, LOD, impostors

### 8.1 MultiMesh chunking `[local 26 §7.3, extended]`

- One `MultiMeshInstance3D` per **cell × kind × LOD band**. Cell size for vegetation: **16 m** `[Proposal]` (streaming cell is 64 m `[local 21 proposal]`; vegetation sub-chunks 4×4 per streaming cell so frustum culling actually culls). Smaller cells = more draw calls; larger = less culling. 16 m ≈ one screen width, so a screen touches ~4–9 vegetation chunks per kind `[Eclipsia proposal — measure]`.
- Tight `custom_aabb` per chunk, grown by plant radius + wind margin (§7.3). Default/zero AABB or world-sized AABB = culling silently off = FAIL (§15). Godot draws every instance in a MultiMesh when the node is visible; instances are spatially indexed as one object `[Sourced: Godot MultiMesh docs, accessed 2026-12-27]`.
- Per-instance data set **once** at bake/load; zero per-frame buffer rebuilds, zero GDScript loops over instances `[Eclipsia proposal, sourced pattern]`. Runtime changes (corruption stage, season) touch instance colour/custom data for affected chunks only, on state change, not per frame.
- `visible_instance_count` may be used for quality-tier density scaling **only if instances are sorted** (e.g. by importance/ distance from paths at bake) so reducing count thins evenly instead of deleting one corner `[Proposal]`. Unsorted truncation is a bug (§14).
- Lights-per-object limit applies to a whole MultiMesh as one object `[Sourced: Godot MultiMesh docs, accessed 2026-12-27]` — vegetation must not depend on many local lights; lamps light ground/actors, plants take directional + ambient (`24`). Test plaza-at-night capture for unlit chunks.

### 8.2 What is *not* instanced

- Hero trees (plaza tree, sanctuary tree, story trees): individual `MeshInstance3D` / wrapper scene, authored placement, may have unique material variant, occlusion-fade group, interactable hooks (`42`).
- Trees that block movement: instanced visual + merged static trunk colliders per cell or spatial-grid blocking — never a physics body per tree `[local 26 §7.3]`. Navmesh baked after scatter and validated against blockers (`26 §10`).
- Anything animated by skeleton/particles (falling tree set-piece): bespoke scene, VFX budget (`15`), not scatter.

### 8.3 LOD bands in an ortho game

Because screen distance is near-constant (§1.3), LOD is organised by **ring around Elyra**, managed per chunk, not by per-mesh screen size:

| Band | Where | Vegetation shown |
|---|---|---|
| **Near** (visible screen + margin) | Current + adjacent chunks | Full: trees, bushes, grass, flowers, ferns, wind on |
| **Mid** (streamed, off-screen) | Loaded ring `[local 21: 3×3 load / 5×5 keep proposal]` | Trees/bushes full or LOD1; grass/flowers hidden or thinned; wind shader still runs only if drawn |
| **Far / backdrop** | Beyond keep ring, visible over roofs/ridges | Merged forest masses / impostors (§8.4), no grass, no wind or sway-only |
| **Unloaded** | Beyond streaming | Nothing; deterministic scatter regenerates identical on return (`26 §3`) |

- Implementation: chunk manager toggles chunk visibility / `visible_instance_count` by ring with hysteresis (no boundary thrash `[local 21]`). `visibility_range_*` on the MultiMesh node is a secondary guard, not the primary mechanism, because camera distance in ortho misrepresents ground distance (§1.3) and a world-sized AABB makes range checks never/always fire `[Sourced failure mode: Godot MultiMesh/visibility-range analyses, accessed 2026-12-27]`.
- Mesh LOD (automatic import LOD, meshoptimizer) `[local 41 §6.1]`: **on** for tree/bush meshes (silhouette check at gameplay zoom), **off** for grass tufts/cards (already minimal; auto-LOD on cards breaks alpha silhouettes) `[Proposal]`. Hand-made `_LOD1` meshes in a GLB arrive as stacked nodes, not LODs — artist LODs use visibility ranges/HLOD `[local 41 §6.1]`.
- LOD ratios where hand LODs exist: LOD1 ≈ 40–50%, LOD2 ≈ 15–25% of LOD0 `[local 03/41, sourced calibration]`.
- Fade mode for LOD/distance transitions: **disabled (hard switch)** by default on mobile; dither fade only where a pop is visible in capture and measured affordable `[local 26 §7.3 / 41 §6.1]`. Alpha- blend fade is banned (§6.2). Pixel-dither distance fade keeps fragments in the opaque pipeline `[Sourced: Godot material guides, accessed 2026-12-27]` if a fade is truly needed.

### 8.4 Impostors and backdrop forest

- Godot visibility ranges support impostor setups (detailed mesh near, `Sprite3D` impostor far; one merged mesh replacing many at distance reduces draw calls) `[Sourced: Godot visibility-ranges docs, accessed 2026-12-27]`. Automatic instancing is Forward+-only, so none of this may assume desktop batching `[local 08/41]`.
- Eclipsia backdrop `[Proposal]`: forest edge beyond play space = merged solid canopy masses (big displaced lobes/cones, dark value step, no trunks visible) + a front row of real trees at the play boundary. Impostor cards only for distant tree lines seen over roofs/ridges, alpha-scissor, wind off, fogged (`24 §9`). Octahedral impostors are **rejected** for Chapter 1: ortho fixed angle needs at most one view direction, so octahedral capture is wasted work.
- Backdrop must never read as walkable space: darker/desaturated value, no paths entering it except authored routes, soft gating by geography/corruption (`21`), not invisible walls.

---

## 9. Budgets — per asset, per screen, per chunk

Frame/draw-call totals are single-source in BOUNDARIES (design ≤120 / target ≤150 / ship-block >300) and scene tris by `41` (≤250k visible pre-shadow `[local 41 §5.2]`). Vegetation gets a **share** of those totals, below. All vegetation numbers are `[Proposal]` until device proof.

### 9.1 Per-screen budget (worst visible screen, Medium tier)

Assumes §1.3 screen patch, combat happening, plaza/street/field worst case. Low/High scaling in §9.4.

| Class | Instances on screen | Tris each (LOD0) | Tris subtotal |
|---|---:|---:|---:|
| Trees (all variants) | ≤ 24 | ≤ 800 | ≤ 19,200 |
| Bushes/hedge segments | ≤ 60 | ≤ 200 | ≤ 12,000 |
| Grass tufts | ≤ 1,500 | ≤ 18 (9 blades × 2) | ≤ 27,000 |
| Flowers (patch instances) | ≤ 250 | ≤ 8 | ≤ 2,000 |
| Ferns/undergrowth cards | ≤ 120 | ≤ 14 | ≤ 1,680 |
| Reeds/crops (when present, replaces grass share) | ≤ 800 | ≤ 12 | ≤ 9,600 |
| **Vegetation total** | — | — | **≤ ~60,000 tris** |

- 60k ≈ 24% of the 250k visible-tris design target `[local 41]` — vegetation is the biggest single environment consumer and must not starve characters/combat. If a scene needs more, it takes from backdrop/props with a written reason, not silently.
- **Vegetation draw calls ≤ 20** in worst screen `[Proposal]`: ~4–9 chunks × 2–3 kinds + hero trees + backdrop. Exceeding it means chunking/material discipline broke (§8.1), not that the budget is wrong.
- **Card screen coverage:** alpha-card plants (fern/flower/reed/ivy) together cover **≤ 15% of screen pixels** in worst view, overdraw debug view mostly ≤ 2–3 layers over characters `[Eclipsia proposal, aligned with local 15 transparent-coverage discipline]`. Solid canopy coverage is opaque and exempt from this cap but bound by occlusion rules (§10).
- Shadow pass: only trees/bushes/hedges cast (§6.4); their tris count again in shadow rendering — rendered primitives budget is `41 §5.2`, vegetation casters ≤ 30k tris `[Proposal]`.

Sanity check against sourced calibration: realistic hero trees run 9,000–26,000 tris with 2048px atlases `[Sourced: Mint foliage guide, accessed 2026-12-27]` — Eclipsia's ≤800-tri pixel tree is two orders of magnitude below that, which is correct for iso phone scale and must not creep upward "for quality". Quality here is silhouette, palette and placement.

### 9.2 Per-asset budgets

Extends `41 §5.1` vegetation row (card-based ≤1,000 tris, 1 material, atlas, alpha-scissor, chunked MultiMesh `[local 41]`):

| Asset | Tris LOD0 | Materials | Texture | Notes |
|---|---:|---:|---|---|
| Hero tree (plaza/sanctuary) | ≤ 1,500 | 1–2 | Atlas + optional unique cell | Individual scene, fade group |
| Standard tree | ≤ 800 | 1 | Atlas | Trunk+canopy one mesh if possible |
| Pine/conifer | ≤ 600 | 1 | Atlas | Tier cones |
| Bush / hedge segment | ≤ 200 | 1 | Atlas | Hedge segment 1–2 m |
| Grass tuft | ≤ 18 | 1 (shared grass) | None/atlas cell | Geometry blades |
| Flower patch | ≤ 8 | 1 (card) | Atlas cell | Crossed cards or geo heads |
| Fern | ≤ 14 | 1 (card) | Atlas cell | 5–7 tight cards |
| Reed/crop tuft | ≤ 12 | 1 | Atlas cell | Rows/swaths |
| Ivy patch (per wall segment) | ≤ 40 | 1 (card) | Atlas cell | Tight-cut, wall-hugging |
| Dead tree | ≤ 500 | 1 | Atlas | Branches are the silhouette |
| Backdrop forest mass (per chunk) | ≤ 2,000 merged | 1 | Atlas/flat | No per-tree detail |

Card size caps `[Proposal]`: fern card ≤ 0.6 m, flower card ≤ 0.4 m, ivy card ≤ 1.0 m, moss strand ≤ 1.5 m (far-side only). Bigger leafy shapes are solid volumes, full stop.

### 9.3 Per-chunk bake budget (enforced by scatter)

The scatter bake (`26 §7.3`) reports per 16 m chunk: instance counts by kind, tris, draw calls (kinds present), card coverage estimate. **Bake fails over budget** `[local 26]` — density is tuned to budget. Starting chunk caps `[Proposal]`: trees ≤ 16, bushes ≤ 40, grass ≤ 900, flowers ≤ 160, ferns ≤ 80 per 16×16 m chunk in dense wild areas; town chunks typically far below. These caps plus §9.1 screen caps must both hold; whichever binds first wins.

### 9.4 Quality tiers (vegetation levers only; tiers owned by `08`)

| Lever | Low | Medium (target) | High |
|---|---|---|---|
| Grass density (`visible_instance_count`, sorted §8.1) | 40% | 100% | 130% bake headroom |
| Flower/fern density | 50% | 100% | 100% |
| Wind | Sway only, flutter off | Sway + flutter | Sway + flutter |
| Backdrop impostors | Merged masses only | + impostor tree line | + impostor tree line |
| Tree/bush count, silhouette, colour law | **Never scaled** | — | — |

Low tier must be the same game, plainer — never a less readable game `[local 15 principle]`: keep-clear zones, occlusion rules and colour law do not scale down.


## 10. Ground contact, shadows blobs, occlusion & readability

### 10.1 Ground contact (no floating plants)
- Every plant sinks a class fraction into ground and has a contact cue `[local 26 §7.3]`: tree root flares + dark soil/mulch disc decal or ground-texture darkening under canopy; bush base skirt lobe touching ground all round; grass root gradient dark + tuft base at/below ground plane; hedge bottom edge buried, never a visible gap line. Sink amounts `[Proposal]`: trees 0.05 m, bushes 0.08 m, tufts 0.02 m, on slopes sink more on downhill side / align tufts partly to slope normal, trees stay upright with small lean only `[local 26]`.
- **Contact shadow blob:** where real shadow is absent (night, Low tier, grass/flowers), a soft dark ellipse decal/quad under trees/bushes `[Proposal]`: alpha-blend decal counted in `15` decal budget (≤12 alive `[local 15]` — so blobs are merged into ground texture/decal atlas per chunk or baked into ground darkening mask, **not** one decal node per plant). Preferred: scatter bake stamps canopy darkening into a per-chunk ground AO/darkening texture `[Proposal]`; blob quads only for hero trees. Blob must not darken telegraphs into invisibility — telegraphs render/read above ground darkening, test explicitly `[local 43 §5]`.
- Canopy ground shadow shape sells tree height at iso angle; if shadow direction/length disagrees with buildings' shadows, lighting is wrong (`24`), not the tree.

### 10.2 Occlusion policy for vegetation (extends `43 §5`, `24 §10`)
Layered, cheapest first:
1. **Design it away:** tall trees/hedges on far (north/west/east) side of play space; camera-side (south) planting low (§5.2); no tall planting in street bends, door approaches, arena entries where Elyra walks behind it blind. South-edge walk test for every tall plant mass, same as buildings `[local 43]`.
2. **Canopy dither-fade:** hero/individual trees in the occlusion system fade canopy (trunk stays) via `mat_veg_fade` when camera→Elyra rays are blocked (2-of-3 rays, ~0.2 s hysteresis `[local 24/43]`). Instanced forest trees do **not** individually fade (MultiMesh has no per-instance material fade without shader work) — instead forest placement keeps walkable lanes clear of canopy cover, or the whole chunk's canopy material fades only in authored grove scenes `[Proposal]`. Do not promise per-instance fade until a shader prototype proves it (instance-uniform/dither by distance-to-Elyra in vertex/fragment is the candidate route; NOT RUN §15).
3. **X-ray safety net:** Elyra silhouette/outline through occluders `[local 24/43]` covers the tree case too; test behind hero tree, hedge row, orchard row.
4. **Enemies/telegraphs:** telegraph visible or enemy may not attack from full vegetation occlusion `[local 24/43]`. Tall grass/fern patches are not stealth cover for enemies unless a designed encounter says so in writing (then telegraph rule still holds).

### 10.3 Readability rules (hard)
- Elyra's feet + ground telegraph edge visible in every combat area: grass ≤0.45 m (§5.3), no fern/flower drifts inside arena keep-clear (§11.2), ground darkening never swallows telegraph contrast (§10.1).
- Enemy silhouettes against vegetation: enemies read by value/outline (`15`/`31`); do not place dark enemies in dark undergrowth without a value step or rim/outline check in capture, day and night.
- Interactables (herbs, quest plants, sanctuary growth) read above ambient planting by silhouette + prompt (`42`); ambient plants never mimic interactable silhouette/colour.
- Path readability: paths are vegetation keep-clear with worn edges (§11); if the player cannot trace the route in a capture, planting failed, however pretty.
- Motion readability: wind amplitude caps (§7.1) exist so plant motion never competes with enemy wind-up motion (`15 §1.3` motion language). Falling-leaf particles are ambient VFX budget (`15`), sparse, never over arenas at combat peak.

## 11. Placement & scatter rules (vegetation layer of `26`)

Algorithm, seeds, determinism and validator catalogue are `26`; this section is the vegetation-specific rule set fed into it.

### 11.1 Priority order `[local 26 §7.1]`
Reserve roads/paths/plaza/pads/doors/quest staging/sanctuary radius first → hero trees/POIs authored → forest/street trees → hedges/bushes → undergrowth/ferns → grass/flowers → clutter. Later layers read the occupied buffer stamped by earlier layers. Authored beats scatter: plaza, sanctuary, story trees, first-corruption reveal, arena dressing are hand-placed; scatter fills wilds, field edges, forest, street verges.

### 11.2 Keep-clear masks (vegetation) `[Eclipsia proposal distances]`
Roads+shoulder (no trees/bushes within 1.0 m of path edge; grass worn to zero on path, sparse at shoulder), plaza (authored only), arena radius + 2 m (no tall planting, grass short/sparse), doors/gates + 1.5 m, sanctuary radius (authored healthy planting only), banner poles + 1 m, signs/quest boards sight cone, NPC routes, water (except reeds/wetland class), building walls (ivy allowed, trees ≥1.5 m from walls so canopy/roof don't intersect), telegraph readability cone in combat zones `[local 26]`. Keep-clear violations found in playtest are level bugs with the same severity as invisible walls.

### 11.3 Distribution & variation
- **Clumping over uniform random:** cluster centres + children falloff for trees/undergrowth; low-frequency density/tint patches; gaps are part of the design `[local 26 §7.2; sourced Ghost of Tsushima clumping principle]`. Pure Poisson alone looks like a park `[local 26]`.
- **Swaths, not confetti:** one dominant species/colour per patch (meadow drift, fern bank, wheat field), accents at edges `[Sourced principle §2.4]`.
- Variation per instance: yaw full 360° for wild plants, aligned rows for crops/hedges/orchard; scale 0.85–1.15 clamped gaussian `[local 26]`; tint from low-frequency patch noise (dry↔lush), never per-instance rainbow; lean small, slope-aware for rocks only — trees upright `[local 26]`.
- Species by ecotope: moisture/height/slope/corruption bands per class `[local 26 §7.1]` — ferns/reeds near water and shade, dry grass on battlefield high ground, tended species near settlement. Ecotopes per region are `26 §5`; vegetation species lists per ecotope are authored with writers when lore detail is needed `[Canon: ask writers for asset details]`.
- Spacing: min trunk distance per species, canopy-gap checks so crowns don't merge into one green roof over paths `[local 26]`; hedge/orchard rows exempt by design but sight-lane rule (§5.5) applies.

### 11.4 Settlement vs wilds (Briarford language) `[Proposal]`
Tended = rows, planters, pruned round canopies, flower beds, hedges, orchard grid, swept paths. Wild = clumps, lean, dead wood, fern banks, uneven heights. Battlefield (West identity): scarred ground, sparse dry grass, dead/broken trees, no lush drifts — vegetation tells the war story before dialogue does (`32` environmental storytelling). The tended→wild gradient leaving Briarford is a transition corridor (`21`), not a line.

## 12. Seasons, regions, corruption

### 12.1 Region vegetation identity `[Eclipsia proposal direction; canon regions]`
Production only for West now (§1.2); other rows are direction so West kit choices (atlas layout, shader, scatter classes) leave room.

| Region | Vegetation identity | Silhouette / palette notes |
|---|---|---|
| **West** (humans/battlefield) — Ch.1 | Oak-like broadleaf, orchard, wheat, hedgerows, meadow drifts; battlefield dead trees/dry grass | Round canopies, tended rows vs scarred wilds; muted greens, gold wheat accent |
| South (beastfolk) | Dense broadleaf, big-leaf undergrowth, hanging vines (far-side), wetland reeds | Larger leaves, layered canopy, saturated deep greens — still no purple |
| East (dwarves/dragons) | Pine/conifer tiers, hardy shrubs, sparse alpine tufts, dragon-scorched dead stands | Vertical tier silhouettes, blue-green needles, rock-integrated planting |
| North (elves) | Tall slender trees, pale bark, fern banks, ordered groves | Vertical trunks, high canopy clearance, cool desaturated greens |
| Center (ruined Threnos) | Overgrown ruins: ivy, root-split paving, pioneer shrubs in rubble, sanctuary-tended pockets | Vegetation reclaiming architecture; corruption stages strongest here |

Each region sheet (`21`) records: species list, canopy silhouette family, palette ramp, ground pairing, weather/wind character, corruption state. Biome = climate/vegetation/ground; district = culture/architecture — both layers, not the same `[local 21]`.

### 12.2 Seasons & story states
- No full four-season simulation for Chapter 1 `[Proposal]`. Season is an authored state per area/chapter beat: tint ramp shift (instance colour) + flower/fruit visibility + crop stage, swapped on story state change, not a calendar system. Decide with writers whether any area ever changes season on-screen (§16).
- Implementation: same meshes, instance-colour tint sets + optional flower/fruit MultiMesh chunk toggled. Never a second full asset set per season without a written budget reason.
- Day/night is lighting (`24`), not vegetation variants: plants must read at night by value separation + warm light accents `[local 04]`, checked in night captures. No glowing plants at night except corruption/sanctuary VFX systems (`15 §9`) `[Canon colour law]`.

### 12.3 Corruption vegetation `[Canon colour law; Eclipsia proposal stages]`
Stages, increasing toward corrupted zones, transition via ash buffer + lobed spread `[local 21]`:
1. **Stressed:** desaturated, drooping tint, sparse leaves (canopy scale/tint), dry grass. No purple yet.
2. **Touched:** purple veining in bark/ground darkening, purple-tipped dead branches, flowers gone. First purple is a deliberate reveal.
3. **Corrupted:** dead black-purple trees, purple crystal-adjacent growths are corruption VFX/props (`15 §9.1`), not plants; ground ash/purple overwrite. No healthy green inside stage 3 except story exceptions.
4. **Sanctuary-restored:** healthy green returns around sanctuary, pale/gold accents, white crystal only at the sanctuary itself `[Canon]`. Restoration state change (Alabaster Dawn lesson §2.1) is a story beat with authored planting swap, not scatter randomness. Corruption never in Briarford plaza `[Canon]`; scatter corruption mask has a hard zero there, validator-checked (§15). Purple flowers/plants as decoration anywhere healthy = FAIL.

## 13. Blender → GLB route & validation

Pipeline, naming, export preset, banned extensions and validator layers are `41`; vegetation specifics:

### 13.1 Authoring checklist (per species)
- [ ] Brief first: class, construction (§3.2), tris/material/texture budget (§9.2), ecotope/region, wind weights, collision (trunk blocker or none), shadow cast on/off, fade group or instanced.
- [ ] Model at real scale, base pivot at ground centre, front +Z convention `[local 41]`; canopy clearance and footprint recorded in brief.
- [ ] Solid lobes displaced/irregular; card meshes tight-cut (§3.3) with UVs to atlas cells at locked texel density (`04`), margins + dilation (§6.3).
- [ ] Normals: solid canopy smooth/faceted per species family; cards radial/up-bent (§3.3); grass normals up-bent. Check backface shading — glTF double-sided flips normals and can darken card undersides `[Sourced: foliage guides, accessed 2026-12-27]`; capture underside in-engine.
- [ ] Vertex colour contract painted/scripted (§7.2): R sway, G flutter, B phase, A AO. Script the gradient by height/component where possible — hand-painting every tuft does not scale.
- [ ] One material (atlas), no unused maps embedded, no normal/ORM `[local 04/41]`.
- [ ] Collision: trunk cylinder proxy for blocking trees (merged per cell at bake, §8.2), none for grass/flowers/ferns/bushes Elyra can brush past — decide per class in brief, navmesh agrees (`26`).

### 13.2 Export/import
- GLB via scripted preset `[local 41 §7.1]`; vertex colours must survive export (glTF `COLOR_0`) — validator asserts presence and channel ranges, because wind silently dies if colours are dropped `[Proposal]`.
- Import: Generate LODs on for trees/bushes, off for cards/tufts (§8.3); material sampling nearest-mipmap per `04` lock (imported materials must not default to Linear `[local 04]`); alpha scissor + threshold set on card material, verified in scene walk `[local 41 §8.3]`.
- Wrapper/inherited scenes for hero trees; MultiMesh source meshes referenced by chunk bake, not hand-placed instances in level scenes `[local 41 §7.4]`.
- Free tools only `[Canon]`: Blender (+ built-in Sapling/tree add-ons if licence/version verified), Krita/Material Maker for atlas (`04`), scripted scatter in GDScript/Python. Paid foliage packs/add-ons (SpeedTree, paid wind packs) are rejected — techniques may be studied, assets/shaders not copied without licence check recorded in manifest (`41 §10`).

### 13.3 Automated validation additions `[Eclipsia proposal, extends local 41 §8]`
Assert per vegetation asset/chunk: tris ≤ class budget; materials = shared `mat_veg_*`; atlas texture + filter correct; alpha mode correct per class (blend = FAIL); vertex colours present, R=0 at base verts, ranges 0–1; AABB size vs brief; pivot at base; card transparent-margin ratio ≤20% (sampled from alpha); chunk instance/tris/draw counts ≤ §9.3; keep-clear mask violations = 0; corruption mask = 0 in Briarford plaza; no purple albedo in healthy-region atlas cells (palette check `04`). Automation cannot judge silhouette/readability — those are judged gates (§15) `[local 41 §8.4]`.

## 14. Anti-patterns (instant review flags)
- Alpha-blend foliage; huge rectangular leaf cards; card canopy without §4 test; transparent margin >20%.
- One tree/bush model repeated everywhere; per-instance rainbow tint; uniform Poisson park planting; confetti flower mixes.
- Grass carpet hiding bad ground; tufts taller than shin in combat areas; planting inside keep-clear/arena/plaza-authored zones.
- Purple decorative plants; white-crystal plants; glowing healthy plants at night; navy flower masses under banners.
- World-wide MultiMesh; zero/world AABB; unsorted `visible_instance_count` truncation; per-frame instance buffer rebuilds; a physics body per tree.
- Whole forest swaying in sync; wind from `NODE_POSITION_WORLD`; trunk bases sliding (R≠0 at base); storm sway hiding telegraphs.
- Every plant casting shadows; rectangle card shadows; dithered checkerboard shadow under faded canopy; blob decals per plant eating `15` decal budget.
- Per-species unique materials/textures; normal maps on pixel foliage; 2048px leaf atlases; realistic-foliage tri counts creeping in "for quality".
- Backdrop forest that reads as walkable; impostors with wind; octahedral impostor work for a fixed camera.
- Editor/desktop FPS quoted as vegetation proof; maker self-QC; candidate called final without independent QC + device capture.

## 15. QC gates — PASS / FAIL / NOT RUN / BLOCKED

Status language `[local 41 §11]`: **PASS** = checked with evidence (capture/profile/log attached); **FAIL** = checked, does not meet rule, ticket stays open; **NOT RUN** = not yet checked (honest default, never implied pass); **BLOCKED** = cannot check, blocker named (device, build, decision). Makers never self-QC `[Canon]`; independent checker re-runs captures/profiles.

| Gate | Check | Evidence required |
|---|---|---|
| **V1 Construction** | §4 canopy A/B test run and recorded; species match §3.2 assignment | Captures day/night + device profile, decision written in §4/`30` |
| **V2 Asset** | Per species: budget, pivot, atlas, alpha mode, vertex-colour contract, normals/backface, silhouette irregular | Validator log (§13.3) + in-engine strip-scene capture beside Elyra/well reference `[local 04]` |
| **V3 Placement** | Keep-clear, clumping/swaths, spacing, tended-vs-wild language, corruption mask zero in plaza | Bake report per chunk (§9.3) + top-down debug + gameplay captures |
| **V4 Readability** | Elyra/enemies/telegraphs/paths/interactables read through planting; south-edge walk; behind-tree/hedge/orchard occlusion + X-ray; max-wind combat | Capture set: plaza combat, street, field arena, orchard, night — independent reviewer sign-off |
| **V5 Performance** | Worst-screen instances/tris/draw calls/card coverage vs §9; chunk culling actually culls; shadow casters counted | Device profile (`08` method): POCO X6 Pro + weaker mid-range phone, release build, sustained/thermal, frame ms + draws recorded. Editor numbers = NOT RUN |
| **V6 Wind** | Gusts travel, no sync, roots planted, amplitudes within caps, rotated instances sway in world direction, screen-edge tips not clipped | Video/capture sequence + AABB margin check |
| **V7 States** | Season/story tint swap, corruption stages, sanctuary restoration, night read | Before/after captures per state; colour-law check (no purple/white-crystal violations) |
| **V8 Streaming** | Chunk ring load/unload, no pop-in at screen edge, deterministic return identical, backdrop never walkable-looking | Boundary-crossing capture + bake determinism log (`26`/`20`) |

Current status at writing (2026-12-27): **V1–V8 all NOT RUN** — no vegetation assets, scatter bake or device profile exist yet under this playbook. Chapter 1 vegetation is not final, not candidate, not started; this file is the plan it will be built and judged against. Any status claim beyond NOT RUN needs the evidence column filled.

### Checklists (copy into tickets)
**Maker — per species/batch:** brief with budgets ☐ construction per §3.2 ☐ tight cards/binary alpha/dilation ☐ vertex-colour contract ☐ one shared material/atlas ☐ collision/shadow/fade decisions ☐ GLB validator green ☐ strip-scene + gameplay captures day/night/wind ☐ counts vs §9 recorded ☐ **Independent checker:** re-run validator ☐ captures at gameplay zoom on phone resolution ☐ readability questions (§10.3) all yes ☐ keep-clear/colour-law spot checks ☐ device profile re-run for batch gate ☐ PASS/FAIL/NOT RUN/BLOCKED per gate with evidence links ☐ **Per area:** ecotope/species list ☐ authored beats placed ☐ scatter bake within chunk budgets ☐ transition corridors ☐ arena/path/plaza keep-clear verified in playtest ☐ backdrop/gating read ☐ worst-screen profile ☐

## 16. Open decisions (for Neonyne / studio — not assumed)
1. **Canopy construction** — solid vs card, decided by §4 A/B test evidence, not preference. Until then: NOT RUN.
2. **Landscape lock + exact ortho `size`** — §9 budgets assume landscape phone, size ≈12 `[local 01 range 10–14]`. Confirm orientation/size; re-derive screen patch and §9.1 counts from the real rig.
3. **Texel density lock** (`04`: 32/64/128 px/m test) — atlas cell sizes and card silhouette chunkiness depend on it.
4. **Grass player-bend** (§7.1) — in or out for Chapter 1/vertical slice; cost is one uniform + shader branch, risk is telegraph noise.
5. **Per-instance canopy fade** for instanced groves (§10.2) — prototype shader route or accept placement-only solution.
6. **Season system scope** (§12.2) — authored state swaps only, or any on-screen seasonal change; writers decide story need.
7. **Region species final lists** beyond West — direction in §12.1 only; production deferred until Chapter 1 ready `[Canon]`.
8. **Minimum-spec phone** for V5 gate — POCO X6 Pro is current test target, not minimum spec `[local 41]`; weaker device must be named before budgets can PASS.
9. **Gatherable/herb gameplay** — which plants are interactable, respawn/economy rules (`19`/`42`) before herb assets are briefed.
10. **Wind strength states** — calm/breeze/storm values tied to weather/story (`15 §10`); max-strength readability test owner.

## 17. Grass production deep dive (expansion 2026-12-27)

Researched in 3 parallel tracks (construction/art · Godot/mobile performance ·
placement/pipeline). This section **owns grass** inside 45; §5.3/§7/§9 remain
the summary contract, this is the production detail. All numbers
`[Proposal]` unless sourced; gates GR1–GR8 (§17.10) are **NOT RUN**.

### 17.1 Construction decision (settled, with rejects)

| Construction | Verdict | Why |
|---|---|---|
| **Geometry blade tufts** | **Primary, ~80–90% of grass** | Silhouette survives iso top view; opaque, no discard/overdraw; wind bends per blade. Cards collapse to thin strips from a high camera `[Sourced: vidar.games grass methods]` |
| Ground-texture-only | **Essential base layer** | Plaza lawns, trampled areas, arenas, Low-tier fallback, under props. Designed state (root/tip clusters, patch variation), not "no grass" `[Sourced: pixel ground cluster guidance]` |
| Crossed alpha cards | Specialist only: ferns, flower heads, broad leaves, reed seed heads | Overdraw from discarded pixels, mip thinning, flattening from above `[Sourced: fragmentshack billboards]`. If used: alpha-scissor, tight-cut, ≤20–30% transparent area, colour dilation, same palette/wind contract |
| Shell/fur grass | **Rejected for fields** | 8–32 stacked layers = that many× fill, layer separation at oblique iso angle, carpet/fur read not pixel blades `[Sourced: shell texturing guide]`. Niche moss on hero rock only, after device proof |

Hybrid stack bottom→top: pixel ground field → root/contact clusters in ground
→ geometry tufts → accent plants (flowers/reeds/broad leaves) → hand-composed
hero patches → sparse particles (pollen/motes, VFX budget `15`, never a grass
substitute).

**Fragment maths that settles it** `[Eclipsia proposal calc]`: at Medium
(1,500 tufts), geometry blades shade ~225k px (~10% of a 2400×1080 frame);
3 crossed cards/tuft shade ~3.6M px — more than the whole screen — because
`discard` defeats early-Z/hidden-surface removal on tile GPUs
`[Sourced: overdraw analyses §18]`. Even tight-cut cards (40–65% saving
`[Sourced: Mint]`) still shade ~4–6× geometry here. Grass is
**fragment-bound, never vertex-bound** (54–162k verts/frame is trivial), so
the grass fragment shader stays minimal: **no texture sample** (flat palette
colour × root→tip gradient × instance tint), specular off, directional +
ambient only, shadow *receiving* only, never casting (§6.4).

### 17.2 Blade & tuft construction

Blade topologies (budget by tris + screen coverage, not tris alone):

| Blade | Construction | Tris | Use |
|---|---|---:|---|
| Spike | root pair + tip | 1 | lawn filler, dry wisps, Low fallback |
| Kinked spike | root + offset mid + tip | 2 | standard filler, one bend point |
| Ribbon-2 | root + mid pair + tip | 3 | main meadow blade |
| Ribbon-3 | root + 2 mid pairs + tip | 5 | tall hero/reed/sanctuary only |
| Broad leaf | wider ribbon, soft taper | 3–5 | sanctuary, wet, clover-like |
| Thorn | narrow kinked, asymmetric | 1–2 | corrupted |

Tuft recipes inside ≤18 tris `[Proposal]`: meadow 5×Ribbon-2+2×Spike
=17; dense short 9×Kinked=18; lawn 7×Spike+3×Kinked=13; tall 3×Ribbon-3+
1×Ribbon-2=18 (sparingly — coverage); sanctuary 4×Broad+3×Spike=15;
corrupted 6×Thorn+4×Spike=16; dry mixed spikes 12–16 (sparseness is the look).
**A/B test owed:** 6 wider blades (0.05–0.07 m, 12 tris) vs 9 thin — chunkier
fits pixel style, frees budget for ~2,000 tufts at same tris. Decide by
capture at gameplay zoom, not taste.

- **Width in screen pixels first:** main blade base projects **2–4 px** at
  normal zoom (~90 px/m at size 12, 1080p); 1 px bases shimmer in motion.
  Tip ends in a deliberate point. Taper profiles named in generator:
  `soft` (broad to t≈0.65), `meadow`, `wiry`, `broad` (widest t≈0.35–0.5),
  `thorn`. Width varies ±25% per blade `[Sourced principle: stylized grass
  width profiles]`.
- **Lean / bend / droop / twist are four controls**, not one. Bend displacement
  quadratic root→tip (root fixed, mid ≈¼, tip full) `[Sourced]`. Twist capped
  low (blade vanishes edge-on mid-height); stronger only on corrupted thorns.
  Dry = high lean+droop; wet = clumped droop; sanctuary = low ordered lean.
- **Segments by class/tier, not distance** (ortho: no in-screen distance LOD):
  spike short, 2-seg main, 3-seg tall hero only.
- **Normals:** up-bent (§5.3) + test horizontal rounding (edge normals angled
  out) so ribbons don't shade as flat cards `[Sourced: Ghost of Tsushima
  curved normals]`. True V-keel ridge only on broad hero leaves. Double-sided
  (`cull_disabled`); back-face normal behaviour verified in Blazium, not
  Blender viewport.
- **Tuft hierarchy, never equal blades:** 1–2 hero (tallest, back of tuft
  relative to camera), 3–5 medium fan, 2–4 short dark front filler, optional
  accent in separate variant. Golden-angle/jittered azimuths — equal radial
  lean reads as asterisk/flower from above. Root spread small but non-zero.
- **Yaw policy is a prototype decision:** full-random vs quantized
  (0/90/180/270 ±12°) vs camera-biased (±35°). Fixed camera means some
  random-yaw tufts present edge-on and read thinner/darker. Capture all three
  same patch; expectation quantized/camera-biased wins for pixel readability.
- Scale 0.8–1.25 uniform, height decorrelated from footprint; never scale a
  lawn tuft up into tall grass (wrong silhouette — use another variant).
- Folded-double blade (Ghost density cheat `[Sourced]`) is prototype-only:
  may read as chevron/bowtie in iso.

### 17.3 Patch authoring (the scale most grass failures live at)

Three scales: **tuft** (mesh variant) → **patch/clump** (~0.6–1.8 m, placement
recipe) → **field/zone** (density mask + ground). Authoring only the tuft and
scattering uniformly is the failure mode.

Named patch recipes, each specifying variant weights, density+falloff, height
multiplier, colour offset, lean/combing, accent probability, edge feather:
`meadow_open`, `meadow_dense`, `lawn_edge`, `roadside` (taller/drier, lean
away from path), `orchard_understory` (shade-dark, broad leaves),
`waterside` (reeds, wet dark roots), `dry_scrub` (sparse, straw, bare ground
shows), `sanctuary_calm` (ordered, soft, low wind), `corruption_edge`
(healthy→grey-green→purple thorn gradient), `trampled` (short, flattened,
bare centre), `ruin_crack` (sparse from cracks, moss ground).

Clumping: nearby tufts share height band, tint offset, lean direction, state
intensity, wind phase — individual variation inside shared character
`[Sourced: Ghost Voronoi clumping]`. Fully independent randomness = noise;
fully shared = clones. Negative space is design: patch islands with calm
ground gaps read better and cost less than uniform carpet.

### 17.4 Masks: one field, three outputs

Industry pattern (Horizon ecotopes/density maps `[Sourced]`) adapted baked,
offline, per chunk. **Every mask modulates density + height + tint** — a mask
that only changes count looks wrong (worn grass is sparser *and* shorter
*and* drier; moist is denser, taller, deeper green).

```
density = ecotopeBase × slope × moisture × shade × heightBand
        × (1−keepClear) × clumpField × authoredPaint
heightScale, tint/dryness = f(same inputs)
```

Starting curves `[Proposal]`: path tread density 0 (hard,
validator-checked); worn shoulder 0–0.6 m ramp to 0.35×, height ×0.4–0.7,
dry/pale; fringe 0.6–1.0 m overshoot ×1.15 (suppress in civic/plaza); plaza
0 except authored cracks/planters; arena ≤0.25×, height cap ≤0.22 m,
desaturated; slope full ≤20°, ramp 20–35°, 0 above ~40°; moisture ×0.6 dry
→×1.3 moist, height ×0.8→×1.25; canopy shade grass ×0.35–0.6, fern ×1.5,
cooler/darker (bake *ecology* from canopy discs; cast shadow is lighting —
never conflate; noise-perturb disc edges or orchard rings read as decals);
height measured **above local water/terrace**, not absolute Y; authored paint
multiplier 0–1.5 is the art-director override every scatter system needs.

Mask edges: analytic distance fields at bake (crisp worn bands), every soft
edge noise-perturbed ±0.15–0.4 m **with the same noise field as ground
vertex-colour breakup** (`53`) — mismatched breakup = tufts floating on dirt.
Mask debug image (density/height/dryness/keep-clear, top-down per chunk) is a
required bake output.

### 17.5 Ground coupling — why tufts float or pop

Grounding failure, not triangle failure `[Sourced: grass realism research]`:

1. **Shared swatches:** ground family + tuft root/tip from same named palette
   swatches; no tuft colour not derived from a ground family. Root never
   black (sticker outline) — deep green/olive/brown-green.
2. **Bake-time ground sampling:** sample blended ground colour at each tuft,
   store as instance colour; shader mixes instance ground tint at root →
   palette tip colour by height fraction, dryness from `INSTANCE_CUSTOM`.
   This refines §7.2 (instance colour = root/ground tint, not whole-tuft
   multiplier, which muddies tips) — **A/B capture owed before lock**.
3. **Ground carries field colour:** ground under dense grass painted toward
   root/mid colour with patch variation shared with tuft tint (same
   low-frequency noise). Thinning (Low tier/distance/gap) then doesn't change
   field colour — the anti-pop, anti-"Low looks broken" mechanism
   `[Sourced: ground stands in for missing blades]`.
4. **Value ladder:** ground mid quiet → root one step darker/cooler → tip one
   step lighter/warmer, light tip only top 15–30% of blade; Elyra/enemies/
   telegraphs win contrast. **Banded gradient** (3 stops root/mid/tip or
   shader-quantized t) — smooth gradient over 12–24 px reads airbrushed, not
   pixel. Ground lower contrast/saturation than actors (squint test).
5. **Contact without decals:** sink 0.02 m, root gradient, baked per-chunk
   ground AO stamp (canopy/hedge/wall/fence) from same tree data that drives
   shade suppression — one source, three consumers. No per-tuft decals
   (Mobile: 8 decals/mesh `[Sourced: Godot Decal docs]`).
6. **Four-band path edge:** tread → worn margin → ragged fringe → field
   (§17.4 widths); civic edges skip to kerb geometry break, tufts only in
   authored cracks. Blend the *mask* with noise breakup, never blur albedo;
   authored edge loops in ground mesh or blend facets show.

### 17.6 Scatter algorithm & pipeline

- **Candidates:** world-aligned jittered grid, cell ~0.40 m (1,600 candidates
  /16 m chunk; meadow acceptance ~0.55 ≈ 880 ≈ chunk cap), jitter ≥±40% cell,
  grid rotated ~15–25° per region vs axis ghosting, deterministic hash from
  world cell + kind salt, assigned to chunk by position (no border dup/gap).
- **Structure:** clump centres ~1.2–2.0 m (swaths 3–6 m), nearest-centre
  inheritance of height/tint/facing/density falloff, ~20–30% loose fraction.
  Poisson/blue-noise is **not** for grass (min-distance = park evenness);
  reserve for trees/rocks/flower centres (`26`) `[Sourced: Blender scatter
  guidance — random suits grass, Poisson suits rocks]`.
- **Wheat/crops:** separate row generator — field polygon + authored row
  direction, bundle instances ≤12 tris, row ~0.45 m / in-row ~0.35 m, jitter
  ≤10% spacing, density reduced by *skipping plants* not randomising position
  `[Sourced: crop-row principle]`, headland/tramlines keep-clear, ripeness
  gradient. **Wheat 0.7–0.9 m hides feet/telegraphs:** non-combat traversal
  or cleared fight pockets, decided per encounter in writing.
- **Authored vs scatter:** author the meaning, scatter the coverage. Plaza,
  sanctuary, arena clearing, first-corruption reveal, orchard grid, wheat
  parcels, desire lines, mowing stripes = authored/authored-masked. Meadow,
  wild, battlefield tufts inside authored scar mask, fringe = scatter.
- **Zone language** (density/height/tint/order/edge all specified per zone in
  ticket): mowed (ground-dominant, 0.10–0.18 m, mowing stripes in ground
  vertex colour, crisp kerb) → tended verge → orchard (lane green, under-
  canopy cool + mulch discs, headland) → meadow swaths → wild/fern → battlefield
  (low density, bare churned earth dominates, dry straw/ash, **no lush green,
  no flower drifts**). Leaving Briarford each gradient step changes ≥2 of
  {density, height, tint, order, edge crispness} or it reads as a level seam.
- **Blender generator owns tufts** (scripted, seeded, measured report:
  tris/bounds/pivot/colours/normals), not hand duplication. Inputs: topology
  mix, height/width/taper/lean/bend/droop/twist, root spread, azimuth mode,
  colour stops, normal mode, wind curve, state. Geometry Nodes = viewport
  preview only; shipping data = tuft GLBs + placement transforms for MultiMesh
  chunks (GN instances don't survive as instancing). Golden-count check GN
  preview vs bake per chunk catches formula divergence.
- **Variant count Ch1:** 3 grass meshes (`tuft_short/meadow/dry`) + wheat
  bundle, reed, fern, flower. **One grass variant dominates per chunk** —
  each variant = one MultiMesh/chunk; 4–9 chunks × 3 variants = 12–27 draws,
  blowing §9.1 ≤20 veg draws. Variety inside chunk from per-instance
  yaw/scale/lean/height/dryness/tint/phase. Repetition fix order: clump/tint
  patch scale first, 4th variant last.
- GLB pitfalls: vertex colours export only if material uses them / exporter
  set Active; validator parses `COLOR_0` and asserts, never eyeballs
  `[Sourced: vertex-colour export guidance]`.

### 17.7 Runtime: chunking flaw, collapse, bend, tiers

- **§9 budget flaw found:** a MultiMesh draws *every* instance in a
  frustum-visible chunk `[Sourced: Godot MultiMesh docs; Terrain3D instancer]`.
  16 m cells + ~27×17 m visible patch ⇒ drawn tufts ≈ **2–3× visible** in
  uniform meadow `[Eclipsia proposal calc]`. Fix: **per-instance collapse in
  vertex shader** (tuft → root point, degenerate) when outside view rect +
  margin / above density rank / beyond ring radius with shrink band. Vertex
  cost paid for all (trivial), fragment only for visible. Also gives density
  thinning + ring fade free. Verify degenerate triangles safe on Mali/Adreno.
  Alternative 10 m grass sub-cells raises veg draws to ~28 — collapse preferred,
  keep 16 m cells. **Budget drawn tufts ≤2,200 Medium, not just visible.**
- Meadow density reality: 1,500 tufts / ~450 m² ≈ 3.3/m² average — accent
  planting. Meadows must concentrate locally (drifts 8–15/m², paths/plaza ~0)
  or read as scattered weeds. Screen cap binds total; placement makes lush.
- **Bend:** pusher `vec4` (xyz+radius) per actor, measured from instance
  root, tip lowers as it pushes (no stretch), height-checked (bridges don't
  flatten grass below) `[Sourced pattern]`. Player + ≤3 large enemies,
  radius 0.6–0.9 m. **Trails/trample memory rejected Ch1:** render-target
  pass / vertex texture fetch / 8-decals-per-mesh limit for a cosmetic effect;
  authored worn paths + bend-only is the scope. Ring-buffer positions only if
  design later demands.
- **Grass ignores omni/spot lights** (directional + ambient + shadow receive):
  Mobile 8+8 lights/mesh chosen per whole chunk, irrelevant-light picking is
  a known Godot issue `[Sourced]`; lamp pools fake in ground, flickering grass
  is worse than unlit-by-lamp grass. Verify clean shader route in Blazium.
- **LOD:** none in-screen (ortho). Ring load radius ≥~24 m ⇒ pop off-screen,
  no fade needed; shrink-by-rank is safety net. Visibility-range fade modes
  that force alpha-blend are banned on grass chunks; dither fade still pays
  discard + fights pixel look — prefer shrink-to-ground. Mesh LOD off for tufts.
- **Tiers:** Low ~600 visible tufts (40%), 5-blade mesh, sway only, player
  bend only; Medium ≤1,500; High ≤2,000 bake headroom. Bake at High, thin
  down. **Prefix-uniformity:** rank-ordered instances so any fraction thins
  evenly — validator checks; unsorted truncation = bake bug. Zoom coupling:
  size >~14 thins density proportionally. Never scale keep-clears, colour law,
  shadow receiving, telegraph readability.
- Custom data: 4 floats `INSTANCE_CUSTOM`, Compatibility packs 16-bit vs
  32-bit Mobile `[Sourced]` — phase/tint/rank survive half precision; never
  pack world positions. Skip instance colour *or* custom data duplication —
  buffer ~64 B/instance, 20k ring instances ≈1.3 MB, non-issue.
- **Addons rejected as runtime system** (licence/state checked 2026-12-27):
  SimpleGrassTextured (MIT, current, but editor-paint alpha-card workflow vs
  deterministic mask scatter — study interaction only), ProtonScatter
  (editor-only at most, must bake into chunk format), Spatial Gardener
  (painting, stale), Terrain3D (GDExtension, adopting terrain for grass
  inverts architecture), Fernscatter (proprietary licence), paid kits
  (free-only rule, Forward+/compute). Build own ~200-line system.

### 17.8 States — shape + density + value + motion, not recolour

| State | Shape | Colour | Density/motion |
|---|---|---|---|
| Meadow | medium fan, soft taper | olive root, yellow-green tip | patch islands, coherent gust waves |
| Mown/trampled | short spikes, flattened lean | paler worn centre | ground-dominant, edge tufts; plaza no tall wild `[Canon]` |
| Dry | narrow wiry, high droop | straw/ochre tip, olive-brown root | sparse, bare earth shows, stiff small jitter |
| Wet | clumped, heavy droop, broader | darker, saturated, cool `[Sourced: wet vegetation darkens]` | appears denser by clumping, slow sway |
| Sanctuary | soft broad, ordered, uniform | fresh green, pale gold-green tip, **never white blades** `[Canon]` | even not carpet, slow low sway, cream accents sparse |
| Corrupted | thorn kinked asymmetric hooked | grey-green/black root, purple **tips/veins only** `[Canon]` | patchy tendril edge: healthy→stressed→grey sparse→purple thorn→core; irregular phase |
| Ash/frost/autumn/shade | later only | — | do not build before Ch1 states pass |

State swap mechanics: season = instance colour + dryness rewrite per affected
chunk on event, **ground tint changes in step** or §17.5 breaks; flowers =
pre-baked chunk toggle; wheat ripeness = mesh swap; corruption Ch1 =
pre-baked two-state east-edge chunks + authored reveal (uniform-driven smooth
transition later if needed); sanctuary restoration = reverse toggle. Every
state validator-checked (plaza clean in *all* states) and capture-checked.

Wind in pixels: ordinary tip 1–3 screen px, gust tall grass 4–5 px briefly;
dry stiff/fast, wet slow/heavy, sanctuary slow coherent, corrupted irregular.
Sub-pixel motion shimmers; over-motion rubberises. Tune at game zoom.

### 17.9 Failure catalogue (grass-specific review flags)

Asterisk tufts (equal radial) · sticker roots (black/mismatched root) · neon
tips (half blade bright) · card strips from above · shell carpet · uniform
park scatter · grid ghost (jitter too small / axis-aligned) · density cliff
(hard mask edge, canopy ring) · wheat moiré (rows alias at ortho pitch) ·
night mismatch (chunk light selection) · story leak (lush battlefield, purple
healthy, corruption plaza, navy flower mass) · telegraph hiding (tall/dense/
dark AO/wheat in combat) · shimmer in motion (stills lie) · mip baldness on
cards · pop (ring/tier/colour — §17.5/17.7 fixes) · Low tier bald (no ground
compensation).

### 17.10 Grass QC gates GR1–GR8 (under V1–V8, all NOT RUN)

| Gate | Pass condition |
|---|---|
| GR1 Mask legality | keep-clear/plaza/arena/corruption violations =0; mask debug reviewed |
| GR2 Grounding | no float/sink beyond tolerance; root pixel sample vs ground within agreed delta; contact AO under trees/hedges; day+night |
| GR3 Language | each zone reads as its §17.6 row unlabelled; gradient no unexplained seam; blind read by independent checker |
| GR4 Readability | feet + telegraph edges visible at max wind; path traceable; motion clip per combat area |
| GR5 Stability | no shimmer/crawl/pop in pan+walk motion, both pitches (−30°/−35.264°), Low vs High same viewpoint field colour matches |
| GR6 Performance | drawn tufts/tris/draws in budget; **grass GPU ≤1.0 ms weaker phone, ≤0.5 ms POCO** `[Proposal]`; AGI per-draw evidence; thermal soak minute-25 verdict; editor = NOT RUN |
| GR7 States | every state passes GR2–GR4 own capture; plaza clean all states |
| GR8 Determinism | re-bake hash identical; boundary crossing no pop/gap/dup; return identical |

Capture matrix minimum: every zone day/High/both pitches still; combat zones
+telegraph+max wind+motion; every zone once night; meadow/wheat/battlefield
Low-vs-High pairs; boundary clip; per-state east edge/sanctuary. Real Blazium
renderer, internal unless Neonyne asks. Prototype order before locking:
yaw policy → blade width 1/2/3/4 px pan → gradient banding → tuft hierarchy →
patch vs uniform → ground coupling 3 families → 6-vs-9 blades → state sheet
greyscale silhouette → tier ground compensation → Android worst meadow +
combat + wind + bend profile.

Open grass decisions: instance-colour contract A/B (§17.5.2), yaw policy,
6-vs-9 blades, wheat height/combat, grid cell/rotation, clump scale,
corruption mechanism, bend in/out final, weaker phone unnamed (GR6 cannot
PASS without it).


### 17.11 Grass is a community, not a carpet (ecology → composition)

§17.1–17.10 settled construction. This expansion owns **what mixture grows
where, and what it means**. Real meadows are not one species at one height:
grasses, broadleaf forbs and seasonal flowers occupy different heights and
patches, shaped by moisture, soil, light, grazing/mowing and disturbance
`[Sourced: grassland ecology overview, accessed 2026-12-27]`. Copy the
*structure*, not botany: the player reads variety, management and neglect.

- **Three layers, always distinguishable** `[Proposal]`: (1) ground
  mat — texture + darkest value, carries coverage; (2) tuft layer — geometry
  blades, carries silhouette and wind; (3) accent layer — seed heads, flower
  drifts, ferns/reeds where wet/shaded, carries identity. A screen with only
  layer 2 reads as green sticks; only layer 1 reads as felt.
- **Dominance rule:** one grass family dominates a patch (60–80% of tufts),
  one companion at 15–30%, accents ≤10% `[Proposal]`. Equal mixes
  read as noise/confetti; a single mesh everywhere reads as lawn. Change the
  dominant, not every blade, to change place.
- **Patch before plant:** compose in drifts 2–6 m across with soft,
  overlapping edges; inside a drift vary height/tint, between drifts vary
  dominant/height/order `[Proposal]`. Hard circular scatter discs,
  checkerboard alternation and straight material edges are review flags
  (extends §17.3/§17.9).
- **Ecotone gradients:** moisture, shade, trampling and fertility are fields,
  not borders. Density/height/tint/species blend over 2–6 m at path, wall,
  water, tree-canopy and field edges `[Proposal]`. The mask field
  (§17.4) must output all four; a density-only fade leaves a visible species
  cliff.
- **Disturbance tells the story:** mown = short, even, few accents; grazed =
  short patches + taller refused clumps; trampled = bent/short along desire
  lines, bare centre; neglected = tall, seed heads, invading scrub at edges;
  battlefield = broken, dry, sparse, bare scars — never lush meadow with
  props on top `[Proposal]`. Management state is authored per zone
  (§17.6), scatter only fills it.
- **No purple/white accents** `[Canon]`: flower drifts use West palette
  (cream, gold, muted red/blue in small amounts); purple only as corruption
  stage, white crystal never as flower/seed-head dressing.

### 17.12 Briarford / Chapter 1 grass recipe `[Proposal]`

| Zone | Dominant / height | Accents + edge | Read |
|---|---|---|---|
| Plaza + planters | tended short tufts 0.12–0.22 m, sparse over stone | ordered flower beds, hedge base | civic, safe, corruption zero |
| Street edges / yards | short–mid 0.18–0.32 m, worn at doors/gates | weeds at wall bases, bare thresholds | lived-in, paths obvious |
| Orchard | mid 0.25–0.40 m rows, mown lanes ≥3 m sight lanes (§5.5) | clover-like pale drifts, fallen-fruit clearings | tended abundance |
| Meadow / ford approach | meadow tufts 0.30–0.45 m in drifts | seed heads, one flower colour per drift, reeds only at water | wild but welcoming |
| Battlefield / ruin edge | dry sparse 0.15–0.35 m, broken lean | bare scars, dead stems, scrub invading | aftermath, not pretty |
| Sanctuary approach | healthy mid, even, light tips | pale/gold living accents, no crystal plants | restoration, calm |
| Corruption edge (outside plaza) | thinning, grey-green, drooping, still | purple only as staged corruption (§12.3) | wrongness by loss of life first |

Combat areas cap height so feet/telegraphs read (§10.3); tall meadow is for
traversal/vista pockets, never arena floors. If a zone cannot be named from
an unlabelled capture, its recipe is wrong (GR3).

### 17.13 Colour, value and seed heads at phone size

- **Value bands before hue:** root darkest, mid blade = ground family, tip
  one step lighter; accent heads two steps lighter or one saturated step
  `[Proposal]`. Greyscale thumbnail must still show patch structure;
  if patches vanish in greyscale they were hue noise.
- **Hue drift is patch-scale:** warm dry drift beside cool wet drift reads
  natural; per-blade random hue reads as static. Per-instance tint (§17.5)
  stays inside the drift's band.
- **Seed heads are silhouette punctuation:** a few taller, paler heads per
  drift (≤10% of tufts) catch wind/light and mark meadow vs lawn. Every tuft
  headed = wheat field; none = mown. Wheat/crops keep their row generator
  (§17.6) and gold band; do not scatter seed heads into combat grass.
- **Wind must be visible as weather, not vibration:** gust = travelling
  bend + slight tip lightening across a drift; flutter is small and local
  `[Sourced: stylized-grass practice, accessed 2026-12-27]`. Roots planted,
  bend grows with height², tip lowers as it bends; combined lean+wind+bend
  is clamped so blades never fold through ground or telegraphs.
- **Night:** grass drops value faster than paths/actors; tips keep a faint
  separation from ground, accents dim first. Purple-vs-navy separation is
  by value/shape/motion, never hue alone (`24`/`30`).

### 17.14 Interaction tiers (gameplay, not simulation)

1. **Bend (Chapter 1 candidate):** Elyra/NPC/enemy pushers (§17.7) part
   tufts radially + down; recovery ~0.4–0.8 s, no permanent state
   `[Proposal]`. Must not hide feet, loot, interactables or
   telegraph edges; disable/reduce in arenas if capture shows noise.
2. **Trail memory (defer):** temporary flattened trail via a small fading
   render-target/decal field only if a stealth/tracking beat needs it.
   Cost, save/streaming and determinism reviewed first; not ambient polish.
3. **Cut/burn/freeze (reject for Chapter 1):** destructible grass implies
   state, respawn, loot/economy and performance systems Eclipsia has not
   designed. Shard skills may *visually* ripple grass (bend tier) without
   changing world state.
- **Concealment:** tall grass never hides enemies/telegraphs by default.
  If a future ambush uses grass, the tell (movement, sound, accent
  disturbance) is authored and fair (`07`/`61` own enemy fairness).
- **Sound interface:** footstep/rustle layer by zone density+height, gust
  noise tied to the same wind field; audio owns mix (`14`), grass supplies
  zone tags. Listening verdict is Neonyne's gate, NOT RUN.

### 17.15 Authoring variants without multiplying meshes

- Chapter 1 set stays lean (§17.6): `tuft_short / tuft_meadow / tuft_dry`
  + wheat + reed + seed-head accent. New look = new drift recipe, tint band,
  height scale (0.85–1.15) and accent mix before a new mesh
  `[Proposal]`; scale outside that band breaks blade width in
  screen pixels (§17.2).
- Variant sheet per mesh: front/iso/top, greyscale, day/night, max wind,
  beside Elyra + house/tree references, at phone size. Maker checks +
  Neonyne look verdict; no independent art-QC gate (`58 §11A`).
- Naming/registry: `grass_<family>_<height>_<state>`; one registry entry
  with budgets, material, mask behaviour and zones allowed. No duplicate
  tuft meshes under different names (reuse rule); variants are data.

### 17.16 Prototype order + gates GR9–GR12 (all NOT RUN)

Prototype in this order, one variable at a time: drift recipe (dominance
ratios) → ecotone width → seed-head density → gust lightening on/off →
bend radius/recovery → night value drop → Low-tier drift preservation
(fewer tufts, same patches — never uniform thinning that erases structure).

| Gate | Pass condition |
|---|---|
| GR9 Community | unlabelled captures: checker names zone + management state; dominance/accent ratios in recipe; no confetti/checkerboard |
| GR10 Ecotone | path/water/wall/canopy edges blend over authored width; no species/density cliff or straight edge |
| GR11 Interaction | bend parts and recovers, feet/telegraphs/loot readable at max wind+bend; no state leak after leaving |
| GR12 Tier parity | Low vs High same viewpoint: same drifts/zones/read, only density/detail reduced; device profile per GR6 |

Honest limits: ecology is structure inspiration, not simulation; ratios,
heights and recovery times are proposals until Briarford capture + device
profile. No grass asset/shader/scatter exists yet under this section.


## 18. Sources
Accessed 2026-12-27 unless a publication date is shown. Web sources are calibration/principle evidence, not Eclipsia measurements.
- Godot docs — Standard Material 3D (transparency modes: alpha slow/no shadow, alpha scissor ideal for foliage, alpha hash dithered): https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- Godot docs — MultiMesh (single draw call, one spatial index/AABB, user-provided AABB, lights-per-object limit, custom data): https://docs.godotengine.org/en/4.0/classes/class_multimesh.html
- Godot docs — Visibility ranges / HLOD (impostors, merged far mesh, per-node ranges): https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
- Godot docs — Spatial shaders (`INSTANCE_CUSTOM`, `MODEL_MATRIX`, render modes): https://docs.godotengine.org/en/4.4/tutorials/shaders/shader_reference/spatial_shader.html
- Godot docs — Optimizing 3D performance (transparency, LOD, billboards/impostors): https://godot.nfalperen.org/tutorials/performance/optimizing_3d_performance.html
- Radical Fish Games — Alabaster Dawn press kit (2.5D pixel + 3D, restoring nature): https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Power Up Gaming — Alabaster Dawn EA review, 2026-05-12 (lusher environments, combat readability): https://powerupgaming.co.uk/2026/05/12/alabaster-dawn-early-access-review/
- RPGFan — Alabaster Dawn hands-on, 2025-09-18: https://www.rpgfan.com/2025/09/18/alabaster-dawn-gorgeous-pixel-art-rpg/
- Hades art-style breakdown (stage-set biomes, reserved colour, silhouette): https://retrostyle-games1.artstation.com/blog/boGL0/hades-game-art-style-a-deep-dive-breakdown
- Tunic art-style breakdown (chunky solid trees/grass, diorama readability): https://retrostyle-games1.artstation.com/blog/rD22V/tunic-art-style-isometric-charm-and-readability
- Ghost of Tsushima procedural grass, GDC 2021 talk summary (83k blades ~2.5 ms, Bézier blades 15/7 verts, clumping, layered culling): https://youtubesummary.com/summary/Ibe1JBF5i5Y
- Foliage overdraw analysis, 2026-05-11 (discard vs early-Z, 10–15× leaf shading): https://app.cinevva.com/blog/2026-05-11-foliage-overdraw
- Mint foliage guide (tight-cut cards 40–65% coverage saving, <20% transparent margin, alpha cutoff 0.38–0.50, mip erosion, radial normals, realistic tri calibration): https://docs.mint.gg/guides/3d-foliage-and-speedtree-alpha-cards-wind-vertex-colors-and-billboards-guide
- Foliage Prep (soft/radial canopy normals, wind colour channels, base origin): https://polyhart.itch.io/foliage-prep
- Godot foliage wind shader examples (`INSTANCE_CUSTOM` phase, travelling gust, player bend, cull margin): https://gamecrew.ai/techniques/godot/multimesh-foliage-wind and https://godotshaders.com/shader/grass-wind-shader-swaying-blades-with-moving-gusts/
- Grass ecology/composition expansion 2026-12-27: grassland/meadow structure https://regardingplanet.com/grass-meadow/ ; stylized grass art-first/clumps/gust lightening https://www.theboringblog.ai/posts/making-stylized-grass and https://www.quaternionstudios.com/blog/wind-you-can-see ; Godot gust/bend patterns https://godotshaders.com/shader/grass-wind-shader-swaying-blades-with-moving-gusts/ and https://hexaquo.at/pages/grass-rendering-series-part-3-animating-and-interacting-with-grass-in-godot/
- Grass expansion 2026-12-27: vidar.games grass methods https://vidar.games/posts/grass-drawing-methods/ ; crossed cards/overdraw https://fragmentshack.com/posts/billboards-trees/ ; shell texturing https://appliedmanifold.com/guides/shell-texturing-moss/ ; pixel ground clusters https://pixeli.pebbly.space/knowledge/rules/65-ground-rocks-grass ; pixel tufts https://pixor.art/learn/pixel-art-grass/ ; stylized blade width/bend https://www.theboringblog.ai/posts/making-stylized-grass ; Ghost clumping/normals https://tigerabrodi.blog/grass-in-ghost-of-tsushima and https://www.threenames.dev/posts/grasslands ; Horizon ecotopes https://breakender.com/post/procedural-scatter-placing-millions-of-plants ; grounding/trail bands https://csarko.sh/research/grass-and-trail-realism ; crop rows https://www.dienerbrothers.de/blog/vegetation_system/ ; Blender scatter https://mekaigames.com/devlog/blender-geometry-nodes-scatter-props ; Godot decal limit https://docs.godotengine.org/en/4.2/classes/class_decal.html ; Terrain3D instancer (MultiMesh culling) https://terrain3d.readthedocs.io/en/stable/docs/instancer.html ; player bend pattern https://reeboolabs.itch.io/godot-grass-wind/devlog/1873667/make-godot-4-grass-bend-away-from-the-player-one-vec4-and-a-short-vertex-shader ; SimpleGrassTextured https://store.godotengine.org/asset/icterusgames/simplegrasstextured/ ; Android transparency cost https://developer.android.com/games/optimize/materials ; AGI frame profiler https://developer.android.com/agi/frame-trace/frame-profiler
- Local playbooks cross-referenced (not duplicated): `01` camera, `03` prop budgets, `04` pixel textures/palette, `08` mobile performance, `15` VFX/telegraphs, `21` world/regions, `24` shader/lighting/occlusion fade, `26` procedural scatter, `41` asset pipeline/validation, `43` interiors/occlusion policy.
