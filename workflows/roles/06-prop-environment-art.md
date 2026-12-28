# Role 06 — Prop/Environment Art + Texture/Material + VFX/Tech-Art (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: prop/environment art + texture/material (ex-07) + VFX/tech-art; coverage 69, 72, 73, 79, 80, 86, 89–91, 95, 97, 99, 102, 108 (isometric 3D town). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this role; unblock = body evidence.

**⚠️ Identity conflict flag (2026-12-28):** studio LEDGER D24/D25 DECIDED idle 0 crystals, NO ear units, NO chest core (segmented spine core) — conflicts PB-D2/PB-D4/31/121 (12 shards, ear units, chest core). Reconciliation owed (123-Q1); do not draw final identity from this file alone until integrator/Neonyne rules which side wins.

**Scope:** isometric 3D town (Blender) + texture/material + VFX/tech-art. Elyra/NPCs are detailed 2D sprites (PB-D1, roles 05/08) — never modelled as 3D cast. Precedence: `../../studio/OPERATING-CONTRACT.md` §1.
Topic workflows: `../03-prop-modeling.md` (modelling/modular kit detail),
`../04-pixel-textures-3d.md` (palette/texel density),
`../06-level-town-design.md` (Briarford layout/greybox),
`../01-godot-3d-isometric.md` (camera/occlusion/import),
`../08-mobile-performance-godot.md` (device budgets).
Numbers below are labelled **sourced range** vs **Eclipsia starting
proposal**; proposals must be validated in-engine at gameplay zoom and on
device, then locked or revised — never quoted as proven facts.

---

## 1. Purpose

Own the **playable world's physical fabric**: props, modular architecture
kits, terrain/ground surfaces, vegetation, set dressing, and the material/
texture system that binds them — everything Elyra walks through, around,
into, and fights beside. The role sits between level design (what a space
*does*) and rendering technology (what it can *afford*): it produces and
assembles geometry/materials so the level **reads clearly, supports how it
is meant to be played, and runs inside a fixed memory/frame-time budget**
[S1].

The output is rarely one hero object. It is a **library of parts plus
judgement about arrangement** [S1]: a modular kit, trim/atlas textures,
ground material families, and dressing rules from which Briarford (Chapter 1
first) and later regions are built without every wall becoming a bespoke
asset. Success looks like: a player at iso distance on a phone instantly
knows where they can walk, what they can interact with, where danger/
sanctuary lies, and which culture built this place — while the scene holds
its frame budget with Elyra + a full combat encounter on screen.

## 2. Responsibilities

### Owns
- **Modular kits:** wall/floor/roof/stair/door/window/fence/bridge pieces on
  one shared grid with predictable pivots, corners/edges/fills/transitions,
  designed from the greybox layout — not prefabricated assets dropped on a
  flat grid (Neonyne level directive).
- **Props:** hero/interactable (well, shrine, gate, market stall), standard
  (barrel, lamp, fence run), clutter (crate, sack, bucket), each with
  silhouette-first modelling, collision, and LOD/visibility decision.
- **Ground & terrain surfaces:** macro/medium/micro ground construction —
  elevation, natural irregular material transitions, distinct material
  families (dirt road, cobble plaza, grass, stone, mud), terrain-integrated
  roads, object–ground contact. *Adding decorations does not count as fixing
  the ground* (standing directive).
- **Pixel textures & materials:** palette-locked ramps, trim sheets and
  atlases, tiling materials at the one locked texel density, emissive masks
  (lamp glass, shrine crystal, windows at night), vertex-colour variation
  where it saves textures/draw calls.
- **Environmental storytelling:** wear, repair, abandonment, faction/
  heraldry, culture-reflecting architecture per region, story-state variants
  (before/after) to writers' brief — placed with intent, not uniform clutter.
- **Occlusion-aware construction:** splitting shells so roofs/front walls
  can fade/clip, classifying occluders, keeping navigation cues visible
  behind tall geometry (with tech art/engineering) [S7][S8].
- **Collision & navigation data:** simple convex/primitive collision,
  walkable vs blocker vs interactable classification, navmesh-friendly
  footprints — art must never silently change how the level plays.
- **Performance discipline:** instancing/MultiMesh for repeats, shared
  materials, LODs, visibility ranges, streaming-friendly chunking of kits.
- **In-engine proof:** assembled test street/plaza in Blazium at gameplay
  camera, day + night, with Elyra-scale reference; internal capture for
  visual work (send to Neonyne only on ask, per studio ruling).
- **Kit documentation:** grid/pivot/texel-density/palette rules, piece
  catalogue with budgets actually hit, assembly examples, licence provenance
  for any CC0 base.

### Does not own (collaborates, does not decide alone)
- **Level design** — layout, circulation, encounter placement, quest flow
  (workflow 06). Environment art builds the kit the layout needs and flags
  when art would break traversal; it does not move gameplay metrics to fit a
  pretty building.
- **Character art** — see `05-character-art.md`; environment supplies the
  value/palette backdrop characters must separate from.
- **Lighting design / shaders** — day/night rig, fog, occlusion-fade system,
  water/corruption shaders are tech-art/lighting; environment supplies
  clean albedo/emissive/masks and fade-ready shell splits.
- **Canon/world facts** — region cultures, heraldry, sanctuary/corruption
  placement rules come from canon/writers; environment art asks writers when
  asset details are needed rather than inventing lore in geometry.
- **Identity/publish gates** — Neonyne. A new regional architecture identity
  is an identity-adjacent decision: propose with a test street, don't lock
  a whole region unreviewed.

## 3. Inputs

Lock these six before modelling a kit — they protect everything downstream
[S9]: **modular grid, pivot rule, player metrics, texel density, material/
mask convention, lighting method.**

| Input | Source | Must contain |
|---|---|---|
| Place brief | Level design / writers | Location, chapter, function (hub/combat/sanctuary/route), culture/faction, story state, landmark role |
| Greybox layout | Workflow 06 | Footprints, streets/alleys/plaza, elevation, door/stair/bridge metrics, encounter space — layout approved before final art (late layout change after final art costs ~10× [S2]) |
| Player metrics | Gameplay / character art | Elyra drawn height/capsule, door height/width, stair step, dash clearance (no jump verb in Ch1, 60/85), camera pitch/zoom |
| Texel density & palette | Workflow 04 | Locked 128 px/m town (PB-D7/BOUNDARIES; 64 px/m superseded), material ramps, trim/atlas layout, Closest/Nearest chain |
| Budgets | Workflow 08 + BOUNDARIES (draw calls PB-D15, pointer only) | Per-class tris, materials, texture memory, draw-call/scene totals, LOD/visibility policy |
| Lighting/occlusion spec | Tech art | Day/night rig, emissive rules, roof/wall fade behaviour, shadow approach |
| Canon place rules | `gdd-canon.md` / writers | Heraldry, crystal/corruption placement, sanctuary read, regional architecture notes |
| Licence check | Any CC0/external base | Source + licence recorded; free-only, recoloured/reworked to palette; never assume "free" = CC0 |

## 4. Outputs (definition of a delivery)

1. **Kit/prop sources:** `.blend` per kit or prop family (metric, applied
   transforms, clean names — e.g. `SM_Env_Wall_Corner_2m`, `T_…`, `M_…`
   conventions [S10][S11]), one predictable pivot per class (§5).
2. **Exports:** `.glb` per piece/prop (glTF 2.0, compression off for
   Godot/Blazium, backface culling set, collision as named simple meshes —
   Godot suffix hints such as `-col`/`-convcol`/`-colonly` where the
   installed Blazium build supports them; verify, don't assume [S12]).
3. **Textures:** PNG, power-of-two; shared trim sheet/atlas + tiling ground
   materials + emissive masks; palette-locked; padding/dilation against
   mip bleed; no JPEG.
4. **LODs / visibility ranges** per class, or documented decision that
   auto-LOD + range is sufficient at fixed iso distance.
5. **Assembled proof scene:** test street/plaza/hero-interior corner (Ch1: 3 hero in-place interiors, shrine open, other houses honest facades, 43) built only
   from the kit, Elyra-scale reference in frame, day + night, occlusion
   behaviour demonstrated, crowd/combat space readable.
6. **Kit catalogue + handoff note:** every piece, footprint, pivot, tris,
   material, collision type, intended use, known gaps (missing corner/
   transition pieces listed, not discovered by level design mid-build).

## 5. Workflow

Core loop: Inspect → Research → Design → Prototype → Implement → Test →
Capture → Review → Improve. Environment translation:

1. **Brief & benchmark.** Place function, culture, story state; benchmark
   ≥3 reference games for substantial work (master rule) — how iso ARPG
   towns handle roofs/occlusion, plaza readability, material families.
2. **Greybox first, with level design.** Primitive masses at correct scale:
   streets, plaza, building footprints, elevation, landmark sightlines.
   Design spatial identity, focal point, circulation, functional building
   relationships, transitions, terrain integration *before* placing assets
   (standing directive). Lock layout before final art [S2].
3. **Derive the kit from the layout.** Minimum viable kit first: straight/
   corner/end wall, floor, roof edge/peak, door, window, stair segment,
   trim/transition pieces [S1][S2]. Grid unit and pivot rule written down
   (e.g. walls on 2 m modules, pivot at base grid-corner for modular pieces;
   base-centre for loose props; hinge for doors [S9][S10][S11]).
4. **Blockout pieces → silhouette pass.** Each piece/prop reads by outline +
   big value shapes at gameplay size; 1–3 identity features per hero prop.
   Spend triangles where the outline curves/breaks; flat panels need almost
   none; delete never-seen faces [S10][S13].
5. **UVs to trim/atlas at locked density.** Many meshes share one trim sheet
   (horizontal bands of moulding/plank/stone-course detail) or atlas, so
   dozens of objects share one material/texture — cutting memory and draw
   calls [S1][S3]. Tiling materials cover large ground/wall areas at full
   density without unique textures [S1]. Verify with texel checker: same
   texel size on well, house, and ground (town 128 px/m, PB-D7) [S4][S5].
   Elyra is a 256×384 sprite authored finer than town (04 EF1 ratio
   1.25–1.75:1) — she is the scale reference in frame, never a texel-
   density match target.
6. **Pixel-texture painting.** Final-resolution painting, hard edges,
   palette ramps (3–5 hue-shifted steps), Closest in Blender / Nearest in
   engine, PNG only [S5]. Albedo mostly flat: dirt/wear/moss/edge highlight
   painted, directional light left to the engine so night stays correct.
   Neutral midday upper-left *reference* light for judging; no baked ground
   shadow/base under props (contact comes from engine shadow/AO decision).
7. **Ground construction pass (its own step, not dressing).** Macro
   elevation and routes → medium material zones with irregular transitions
   (no checkerboard/grid read, no hard tile seams) → micro detail (edge
   stones, puddle/mud variation, worn path centre). Roads integrate with
   terrain; every prop gets ground contact (skirt stones, dirt ring, shadow
   catcher decision) so nothing floats.
8. **Dressing with hierarchy.** Primary landmarks (shrine, gate, well) →
   secondary structure (stalls, fences, lamps) → tertiary clutter, with
   density varied by function: plaza purposeful, alleys sparse, doorways
   storytelling. Uniform clutter everywhere is an anti-pattern [S2].
   Interactables get a consistent visual code (contrast/accent/emissive)
   that decoration never borrows.
9. **Occlusion pass.** Classify occluders: roofs/front walls split for
   fade/clip when interior/active; tall props fade locally only when hiding
   Elyra/objective; characters may get outline treatment from tech art.
   Selective transparency, not everything translucent [S7][S8]. Test:
   Elyra behind every building/tree/wall type on the route.
10. **Collision/nav pass.** Simple convex/primitive collision per blocker;
    stairs/bridges walkable as designed; interactable volumes proposed.
    Walk the route in-engine: no invisible walls wider than the visual,
    no visual blockers Elyra walks through.
11. **Performance pass.** Instance repeats (fence runs, trees, crates,
    kit pieces), merge static same-material geometry where streaming allows,
    LOD/visibility ranges set, material count audited per scene [S13][S14].
12. **In-engine review & iterate.** Gameplay camera, day/night, phone
    resolution, combat crowd in a combat pocket (plaza itself is a
   no-combat safe node, 07/17; plaza-combat captures are perf-benchmark
   fiction only). Grayscale + squint test: path,
    interactables, threats, landmark still read [S7]. Record
    PASS/FAIL/BLOCKED/NOT RUN honestly.

## 6. Checklist (per prop / kit piece / dressed area)

- [ ] Brief, class, budget, footprint/height in metres, pivot rule attached
- [ ] Greybox/layout approved before final art; player metrics respected
- [ ] Silhouette + value read at gameplay size; identity features present
- [ ] Grid snap exact: two pieces meet with no gap/overlap/z-fighting,
      no hand-nudging [S9]
- [ ] Tris inside class budget (§9), counted post-triangulation
- [ ] UVs on trim/atlas/tiling at locked texel density; seams hidden;
      padding/dilation; no stretched hero texels
- [ ] Textures PNG, power-of-two, palette-locked, Closest/Nearest verified
- [ ] Materials: shared kit material; emissive mask where night read needs it
- [ ] Pivot correct for class (base-centre prop / grid-corner module / hinge door)
- [ ] Transforms applied, scale 1/1/1, names per convention, no `.001`
- [ ] Collision simple + classified (blocker/walkable/interactable/none)
- [ ] Occlusion behaviour defined and tested (fade/clip/none + why)
- [ ] Ground contact solved; no floating, no baked shadow blob
- [ ] LOD/visibility decision made; repeats instanced
- [ ] In-engine captures: iso day/night, grayscale, Elyra-scale, crowd
- [ ] Catalogue/handoff note updated (actual numbers, gaps, exceptions)

## 7. Handoffs

| To / from | Environment art gives | Environment art needs back |
|---|---|---|
| Level design | Kit catalogue, footprints/pivots, assembly examples, gap list | Approved greybox, metrics, encounter/route needs, layout-change warnings early |
| Character art | Ground/foliage value range, doorway/stair metrics, plaza contrast backdrop | Elyra scale reference, character accent colours to keep clear of decoration |
| Combat design | Arena-readable spaces, cover/blocker classification, telegraph-safe ground contrast | Encounter sizes, telegraph ground language, destructible/interactable list |
| Tech art / engineering | Fade-ready shell splits, masks, instancing groups, collision meshes | Occlusion/streaming/LOD systems, shader constraints, import preset |
| Lighting | Flat albedo + emissive masks, neutral-light judging captures | Day/night rig, shadow/AO approach, fog/atmosphere targets |
| Writers / canon | Test street showing culture/heraldry/story-state read | Place lore, heraldry, corruption/sanctuary placement rules, asset detail answers |
| Performance / QA | Per-piece + per-scene actual counts (tris/materials/textures) | Scene budget, device proof, streaming chunk policy |

Handoff rule: **level design can assemble without touching the assets** —
snap, pivot, scale, collision, and material all correct on import
[S9][S10][S11]. A kit that needs per-piece nudging has failed even if each
piece is pretty alone.

## 8. QC gates
Cite qualified outside this file (`role 06 G0`–`role 06 G5`; bare G-numbers collide across topics, BOUNDARIES tie-break rule 8).

> Standing art-QC ruling (master reconciliation #5): no separate independent
> art-QC verdict is required for art; candidate art passing maker quality/
> consistency checks is production-usable, Neonyne's identity/look verdict
> can reject/reopen anything. Gates below are **maker gates + in-engine
> proof**; regional identity and canon-place decisions stay gated as noted.
> Code/proof claims still follow makers-never-self-QC.

- **G0 Brief gate:** six locks in §3 written (grid, pivot, metrics, density,
  material convention, lighting method [S9]). Missing canon place rules =
  BLOCKED, ask writers.
- **G1 Greybox gate:** layout, circulation, landmark, elevation approved
  with level design before final pieces. No final art on unapproved layout.
- **G2 Kit gate:** minimum viable kit assembles a test street/plaza corner
  with exact snap, shared material, locked density, Elyra-scale correct.
- **G3 Ground gate:** macro/medium/micro ground reads as terrain, not grid;
  material transitions irregular; roads integrated; contact solved.
  Decorations added ≠ ground fixed.
- **G4 Readability/occlusion gate:** iso camera day/night, grayscale/squint,
  Elyra hidden-behind-building tests, interactable code unambiguous,
  navigation cues visible [S7][S8].
- **G5 Performance gate:** scene tris/materials/draw calls inside budget
  with combat crowd; instancing/LOD/visibility verified in-engine, device
  proof reported separately as PASS/FAIL/NOT RUN.
- **Identity/canon gate:** new regional architecture identity, heraldry,
  sanctuary/corruption placement — writers/Neonyne verdict where gated.
- **Chapter gate:** Chapter 1 place (Briarford/west) at `production`
  quality (58 §11A.1) before later-region kits; placeholders labelled
  `blockout`/`candidate` and replaced, never shipped as `production`;
  Neonyne look verdict separate (PB-D14).

## 9. Budgets (starting proposals — validate, then lock)

Sourced calibration: mobile guides put small props ~100–500 tris, hero/
interactable props ~500–2,000, environment pieces ~500–2,000, buildings
~3,000–10,000 (modular), visible scene ~100,000–250,000 tris, with draw
calls/material sharing usually hurting before raw triangles do
[S13][S14][S15]. Pixel texturing moves texture budgets down: density and
palette, not texture size, define the look [S5][S6]. Per-asset
budget truth is `../41-asset-pipeline-import-validation.md` §5.1 (the
only per-asset table, BOUNDARIES); the rows below are this role's
working summary of it — where they differ, 41 wins and the row here is
a defect. Aligned with `../03-prop-modeling.md` proposals:

| Asset class | Tris LOD0 (proposal) | Materials | Texture | Notes |
|---|---:|---:|---|---|
| Small clutter (mug, bucket, sack, small crate) | 50–300 | 1 shared atlas | Atlas cell | Silhouette + palette; instance/merge repeats. |
| Standard prop (barrel, lamp, fence segment, stall part) | 300–1,000 | 1 shared | Atlas/trim | Fence = one segment, instanced. |
| Hero / interactable (well, shrine, gate) | 800–2,000 | 1–2 max | 256² unique or atlas | Well/stairs are existing reference pieces — match their scale/texel/edge treatment or record a deliberate change applied to them too. |
| Stair module (one flight + landing) | 200–600 | 1 shared | Trim/atlas | Repeatable segment + railing variants. |
| Modular wall/floor/roof piece | 100–500 each | 1 shared kit | Trim sheet | Kit economics: shared material is the point [S1][S3]. |
| House shell (assembled kit) | 1,500–4,000 total | 1–2 | Trim + atlas | Exterior + fade-ready roof/front split; interior only if gameplay space. |
| Tree / large vegetation | ≤1,000 (cards + trunk; 41 §5.1 vegetation row) | 1 shared | Atlas, alpha-tested | Alpha fringe/sorting tested on mobile; LOD to impostor/range-hide. |
| Background filler (distant roof, ruin chunk) | 100–500 | 1 shared | Atlas | Visibility range does the rest. |

- **Texel density:** one locked value everywhere (locked town texel density, PB-D7; owner 04/BOUNDARIES;
  256² then covers 2 m). 64 px/m is superseded (BOUNDARIES texel row); verify on well/stairs at
  gameplay zoom (workflow 04). Hero props get stronger silhouette/contrast,
  **not** finer texels.
- **Cylinders:** 8 sides small/background, 12 standard (barrel, well ring),
  16 only large hero curves. **Bevels:** 1 chamfer segment ~1–2 cm on hero
  edges to catch light/hold a 1-texel highlight; none on clutter.
- **LODs:** LOD1 ~40–50%, LOD2 ~15–25% [S13][S14]; hand-make only where
  auto-LOD breaks silhouette (houses/hero props); clutter gets visibility
  range instead.
- **Scene discipline:** 1 shared kit material target; every unique material
  justified in the handoff note. Repeated geometry instanced, never
  duplicated as unique meshes [S3][S14].

## 10. Eclipsia specifics

### Chapter 1 / western region first
Briarford (village), Millow, Veywatch Post, Aldenmere (West capital
direction) — West is the opening subregion; Banner Road is a shrine, not a sanctuary — demotion/identity still pending LEDGER D4 (95); do not seed either ruling in assets until it closes. Ch1's sole sanctuary is the battlefield one. Build the Briarford kit + ground +
plaza to final quality before later regions. Existing well + stairs
(historical Sculta/Blender provenance — Sculta deleted/NOT INSTALLED,
not a current route; procedural 256 px pixel textures, Closest) are the
style/technical reference pieces until a recorded decision replaces them.
Chapter 1 asset list (116 entries with lore look) is the scope source;
ask writers when asset details are needed.

### Canon place rules (hard constraints)
- **Heraldry:** #14101C field with small red cross (West/Briarford, PB-D4). Every
  banner/flag must match — inconsistent heraldry was a named past mistake.
- **White crystal = Elyra/sanctuary only.** A sanctuary may share
  Elyra's crystal read; a shrine (open structure, not a sanctuary —
  sole Ch1 sanctuary is the battlefield wake, 95) and ordinary
  props/enemy places must not borrow sanctuary services or reads.
- **Corruption never in Briarford plaza.** Corruption dressing belongs to
  corrupted places/story states, with a consistent reserved visual language.
- **Sanctuaries** are respawn/save places (death returns to last sanctuary):
  landmark-readable from routes, calm value/emissive coding distinct from
  danger and from ordinary shrines.
- **Regions/cultures:** West humans/battlefield, South beastfolk, East
  dwarves/dragons, North elves, Center mixed/artificial + ruined divine
  capital — each region distinct culture-reflecting architecture, capitals/
  hubs + small villages, species concentrations never exclusive. One kit
  recoloured five ways is not five cultures: silhouette, roofline, material
  family, and ornament language must differ, within shared grid/density/
  palette discipline.
- **Open world:** one dense compact continent, ordered main-quest chain,
  diegetic/soft gating (danger/terrain/story, not invisible walls),
  sanctuary-to-sanctuary fast travel (later chapters; no fast-travel
  network in Ch1, 95), streaming as a core system — kits and
  ground must chunk/stream cleanly and landmarks must navigate without
  relying on quest markers (marker toggle is optional for the player).

### Ground & town quality bar (standing directives)
Spatial identity, focal point, circulation, functional building
relationships (well/plaza/market/smithy/shrine logic), transitions,
public spaces, terrain integration, environmental storytelling, depth —
designed before assets are placed. Organic streets/alleys/bridges/stairs,
clustered varied buildings, purposeful plazas, landmark navigation.
**Never:** prefabricated assets on a flat grid, repetitive grid layout,
empty meaningless space, decoration-as-ground-fix, visible checkerboard,
flat "mish-mash" towns. Strong contrast, elements must not blend; props
need 3D-like volume/depth and verticality while staying pixel-textured;
present well in scene day and night (and identity pieces on light screens
where shown standalone).

### Modular, separate, consistent (asset rules adapted to 3D)
Modular parts assembled in-game (Neonyne's choice over full-house-only);
each object its own mesh/asset, no baked ground shadow/base, neutral
midday upper-left reference light (not sunset), consistent style/scale/
palette across the kit, quality + consistency as hard rules. Normal +
emissive masks per asset where day/night needs them (lamp/shrine/window
emissive; normal only if it survives pixel density at gameplay zoom —
test, don't cargo-cult PBR). Free/CC0 material only, licence-checked,
recoloured/reworked to palette, provenance recorded; no paid tools/assets
without explicit Neonyne approval.

## 11. Anti-patterns

- **Assets on a flat grid:** pretty props, no spatial design — the exact
  failure Neonyne rejected. Layout/ground first, dressing last.
- **Bespoke everything:** every house unique mesh/material/texture; kit
  economics and consistency collapse, streaming/draw calls explode [S1][S3].
- **Mixed texel density:** well texels ≠ house texels ≠ ground texels —
  neighbouring props look like different games [S4][S5].
- **Material-per-prop:** unique material per crate/barrel/lamp = draw-call
  multiplication across every street [S13][S14].
- **Pivot roulette:** centre pivots on props (half-sunk), random module
  pivots (hand-nudging every wall), door pivot not on hinge [S9][S10].
- **Occlusion blindness:** roofs/trees/walls hiding Elyra, objectives, or
  telegraphs with no fade/clip classification [S7][S8].
- **Interactable ambiguity:** decoration borrowing interactable accent/
  emissive (or vice versa) — players pull the wall decoration [S7].
- **Uniform clutter:** same density everywhere; plaza, alley, and battlefield
  dressed identically; storytelling replaced by noise [S2].
- **Baked sunset/shadow albedo:** directional light and ground blobs painted
  in; night scene double-dark, props glued to fake shadows.
- **Collision lies:** invisible walls wider than visuals, walk-through
  blockers, stair collision fighting the visual steps.
- **Alpha-card carelessness:** foliage/banner alpha fringe, sorting pops,
  double-sided overdraw on mobile without testing.
- **Heraldry/crystal/corruption drift:** banners all different, white
  crystal as generic decoration, corruption dressing in Briarford plaza.
- **Placeholder permanence:** greybox/blockout polished and shipped as
  final; or final art built on unapproved layout and defended against
  level-design change.
- **Self-declared ready:** Blender viewport or internal capture presented as
  device/playtest proof; candidate kit presented as region identity locked.


## Texture / Material ownership (merged from role 07, 2026-12-28)

Role 07 is merged into this role; this section carries its unique
content. Topic 04 owns texel/palette numbers, topic 54 paint craft,
topic 41 import validation; this role owns RACI/handoffs and material
production for the 3D town (locked texel density/pitch, PB-D7).

- **Owns:** palette/material ramps (3–5 hue-shifted steps per family;
  adding a colour is a recorded palette decision, not per-texture
  improvisation); texel-density enforcement at the locked town texel density (PB-D7)
  (checker + side-by-side proof); tileable materials (stone, plaster,
  timber, roof, ground), trim sheets, prop atlases, emissive masks
  (windows, lamps, crystal); UV quality sign-off with the modeller
  (islands, margins/dilation, seams hidden from the iso camera);
  Blender Principled BSDF inputs that glTF actually exports (procedural
  nodes do not export — bake them) and matching Blazium
  `StandardMaterial3D` settings (Nearest filtering, roughness ≈1 /
  metallic 0 unless truly metal/crystal, alpha scissor vs blend,
  backface culling, lit vs unshaded per surface — deliberate, never
  drift); texture budgets/atlas packing/mipmaps/compression per
  topic 41; the reusable named material library; licence provenance
  (CC0 only, recoloured/reworked, recorded per asset).
- **Naming:** `T_<kit>_<material>_<map>` (e.g. `T_briarford_stone_albedo`),
  materials `M_<kit>_<material>`. No `final_v2`. Source PNGs
  power-of-two; atlases with documented cell map, padding + dilated
  edges so mip levels don't bleed.
- **Workflow:** inspect scale/UVs with checker → palette first (reserve
  saturated accents: banner red, crystal glow) → block values (25%
  shrink + phone-size test; forms separate by value first) → author
  with installed tools only (Blender; Pillow/ImageMagick cleanup;
  Material Maker/Krita/LibreSprite/Aseprite are NOT installed — Aseprite
  is paid) → tile/atlas verify → material setup → in-engine day+night
  review beside approved assets → optimize → manifest + material sheet.
  Albedo stays mostly flat: no baked sunset/ground shadow; engine
  lighting owns day/night. Wear/dirt/moss + 1-texel edge highlights.
- **Checklist:** density matches lock; colours all from ramps; PNG
  power-of-two, no JPEG, Closest→Nearest end to end; tiling seamless,
  atlas padded/dilated, no mip bleed; seams hidden, no stretched
  texels on hero faces; no double-lit albedo, night check done;
  roughness/metallic deliberate (no plastic default); alpha mode
  correct; emissive = story signal only; `.import` filter/mipmap/
  compression verified; licence recorded; day+night captures inspected.
- **Reserved signals:** white crystal = Elyra/sanctuary only; purple =
  corruption (+ Elyra scarf); corruption never in Briarford plaza;
  #14101C field + small red cross heraldry (West/Briarford, PB-D4) consistent
  on banners/gate/warden post; regions differ by material culture
  (West timber/stone vs South/East/North/Center), planned as ramp
  variants before mass production. Blue/navy allowed (PB-D4); Elyra's small glowing blue chest core is her signal, not a town accent. Pure black/white albedo banned (white-crystal emissive excepted — Elyra/sanctuary only);
  dark fantasy ≠ crushed blacks. Photographic noise at 128–256 px,
  raising resolution instead of fixing value contrast, and one unique
  material per prop are anti-patterns.
- **Handoffs:** modelling returns UV/density defects with screenshots;
  level never stretches a mesh to fit a texture (request a variant);
  lighting owns exposure, this role owns surfaces surviving day+night;
  performance/QA get texture memory, atlas count, compression format.
  Maker checks are the art gate (no art-QC gate); Neonyne look verdict
  wins. Sources carried from role 07: Godot importing-3D-scenes docs;
  pixel-texture→GLB pitfalls (nearest/density/padding/roughness);
  mobile atlas/compression guides — full list in git history of
  the deleted ex-role-07 file (merged into this role 2026-12-28).

## VFX / Tech-Art ownership (role 06)

Role 06 is accountable for VFX construction and tech-art; topic 15
owns VFX/glow construction rules, topic 24 lighting look, role 04
combat timing/telegraph rules, role 08 animation timing surfaces.
No separate VFX role file.

- **Owns:** particle/shader VFX for shard trails/assembly glow,
  corruption tells, sanctuary/healing (sanctuary+draughts), cooking
  Ch1 (steam/fire/food), weather/sky couplings, impact/hit feedback
  surfaces with 04/106; telegraph marker material family execution
  (RED shape+fill+colour, never purple fill or colour alone — PB-D5;
  accessibility sign-off role 09); sprite lighting-map consumption
  and clamped response with topic 04 (no banned/deleted normal
  generators: Pixel Snapper BANNED, spritefusion/laigter/pixellight
  NOT installed — hand/facet/authored maps only unless a role-12
  ticket installs a route); glow/emissive construction within 24's
  on/off look decision; VFX budgets/pooling with role 12 (topics
  100/118 caps).
- **Gate:** VFX never occludes a RED telegraph, shard count, or feet/
  grounding; every effect has a reduced-motion/flash variant data for
  role 09; performance claims need device proof (NOT RUN until run);
  shader/pipeline code gets independent code QC (11), look verdict is
  Neonyne's (no art-QC gate).
- **Handoffs:** ← 04 timing/telegraph shapes, ← 08 clip markers,
  ← 05 shard/corruption sprite surfaces; → 10 audio cue sync,
  → 12 draw/overdraw budgets, → 09 accessibility variants.


## 12. Sources

- [S1] Game environment art — role definition, modular kits, trim sheets,
  tiling materials, lead responsibilities: https://tomstrzal.com/game-environment-art/
- [S2] Game environment art pipeline — blockout→kit, grid, trim/atlas,
  hierarchy, budget-first: https://skilldb.dev/skills/game-art-pipeline-skills/environment-art
- [S3] Asset artist responsibilities — modular kits/trim sheets, UV/texel
  density, LOD, atlasing/ASTC: https://www.torchora.com/job-specification/asset-artist
- [S4] Pixel-art texture painting in Blender — texel-density checker, grid
  alignment, uniform pixel size: https://bubblehead-game-dev.com/articles/texture-painting-pixel-art-onto-a-mesh-in-blender
- [S5] Painting small textures — 64/128px, ramps, Closest filtering, palette
  discipline: https://learn.sharebox.app/3d-modelling/2-2/
- [S6] Retro low-poly GLB guide — locked px/m density, nearest filtering,
  UV inset/bleed mitigation: https://docs.mint.gg/guides/crocotile-3d-picocad-and-dust3d-retro-low-poly-ps1-modeling-to-glb-guide
- [S7] Isometric perspective game guide — spatial model first, roof fade/
  clip, occlusion, readability testing: https://korvexagames.com/isometric-perspective-game/
- [S8] Isometric game view guide — position/orientation/depth/intention,
  selective transparency, ground anchors: https://draxorinstudios.com/isometric-game-view/
- [S9] Environment art outsourcing guide — six locks before modelling
  (grid/pivot/metrics/density/material/lighting), arrival check order:
  https://www.lemonskystudios.com/insights/game-environment-art-outsourcing
- [S10] Game-ready 3D model checklist — scale/pivot/naming/LOD/collision/
  export acceptance: https://tachyonstudio.net/blog/game-ready-3d-model-checklist
- [S11] Game-ready asset checklist — pivot by function, naming, LOD/collision/
  rig checks: https://www.creatuneagency.com/en/blog/game-ready-3d-asset-checklist/
- [S12] Blender to Godot — glTF route, collision suffix hints, applied
  transforms, compression off: https://www.zachsimms.com/3d/export/godot/
- [S13] Mobile game asset optimization — tri/texture budgets by class, draw
  calls, atlases/trim, LOD ratios: https://gen3dly.com/blogs/mobile-game-asset-optimization
- [S14] Optimize 3D models for mobile — polycount/LOD/texture budgets,
  atlasing, instancing: https://wandy3d.ai/blog/optimize-3d-models-for-mobile-games
- [S15] Low-poly mobile budgets by device tier — prop/environment tri ranges,
  Blender export hygiene: https://triverse.ai/blog/how-to-create-low-poly-models-for-mobile-games

*Internal sources (canon/process, not web): studio contract and
reconciliation rulings, `gdd-canon.md` place/heraldry rules, workflows
01/03/04/06/08, README direction note. Web sources calibrate general
practice; they never override Eclipsia canon.*
