# Role 05 — Character Art (Eclipsia, HD-2D Detailed 2D Cast / Isometric 3D Town)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 61, 63, 67, 70, 73, 86, 110, 120 (HD-2D cast, portraits, sprite cleanup).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> **Status / authority warning.** This role brief is written for the
> **3D-isometric, Blender-modelled, pixel-textured** direction recorded in
> `../README.md` (2026-12-27). It does **not** override
> canon or process authority: `gdd-canon.md` governs story/design facts and
> `../../studio/OPERATING-CONTRACT.md` governs
> process — and that master directive still says *pure 2D, do not convert to
> 3D*. That conflict is resolved by the 2026-12-28 HD-2D lock in the header
> above; body text below that assumes a fully 3D-modelled cast is
> superseded/historical for Elyra/NPCs (detailed 2D sprites, 256×384).
> Companion workflows: `../02-blender-character.md` (modelling detail),
> `../04-pixel-textures-3d.md` (palette/texel density),
> `../05-rig-animation.md` (rig/animation), `../01-godot-3d-isometric.md`
> (camera/import), `../08-mobile-performance-godot.md` (device budgets).
> Numbers below are labelled **sourced range** vs **Eclipsia starting
> proposal**; proposals must be validated in-engine at gameplay zoom and on
> device, then locked or revised — never quoted as proven facts.

---

## 1. Purpose

Own every **living (and once-living) figure the player reads as a person or
creature**: Elyra first, then the named cast, NPC families, enemies, bosses,
and corrupted variants. The role converts an approved identity/concept into a
**game-ready 3D asset** — clean deformable topology, pixel-texture UVs and
palette, materials, LODs, and an export that rigging/animation, combat, and
the engine can use without rework.

The character artist is judged on two things at once: (a) the character
**reads instantly at isometric gameplay distance on a phone** — silhouette,
value blocks, faction/role, facing, threat — and (b) the asset **behaves as a
technical object** — deforms without collapsing, stays inside triangle /
texture / material budgets, imports at correct scale/orientation, and
survives day/night lighting [S1][S2]. A beautiful Blender close-up that
turns to mush in the iso camera, or that the rigger has to remodel, is a
failed delivery.

Character art is *not* environment art: characters are bespoke, deforming,
and seen constantly; environments are modular, reused, and optimised for
coverage [S1]. That difference drives every budget and handoff below.

## 2. Responsibilities

### Owns
- **Identity translation:** turn approved concept/canon description into a
  3D blockout, resolving what a 2D sheet doesn't show (back of cloak, how a
  strap fastens, underside of armour) without inventing new canon [S1].
- **Silhouette & proportions** for the iso camera: height in metres, head
  size, limb thickness, costume masses, weapon/shard read.
- **Modelling:** direct low-poly modelling (default for stylised work) and/or
  sculpt → manual retopology for organic forms (face, hands, creatures).
- **Deformation-ready topology:** edge loops at joints, face rings if facial
  deformation is planned, no topology that *requires* >4 bone influences.
- **UVs for pixel textures:** one locked texel density, axis-aligned islands
  where possible, seam placement hidden under costume/hair, padding/dilation
  so mip levels don't bleed (e.g. black cloak into purple lining).
- **Pixel-texture painting:** palette-locked ramps (3–5 hue-shifted steps per
  material), hard-edged texels, Closest interpolation in Blender / Nearest
  in engine, emissive mask where identity needs it (eyes, gems, crystal).
- **Materials:** as few as possible (ideally 1 body atlas + 1 emissive/shard
  material); no unique material per costume piece.
- **Variants & families:** NPC/enemy families from shared base meshes +
  swapped heads/costume pieces/palette variants, so a village or faction
  looks related but not cloned.
- **LODs** (or a documented decision that auto-LOD / visibility range is
  enough at fixed iso distance) preserving silhouette first.
- **In-engine proof:** import the GLB into Blazium/Godot, check at gameplay
  camera, day + night, next to scale reference and environment kit; capture
  internally for visual work (send to Neonyne only on ask, per master ruling).
- **Asset documentation:** brief, budgets actually hit, naming, palette
  exceptions, known compromises, licence provenance for any CC0 base.

### Does not own (collaborates, does not decide alone)
- **Concept/identity approval** — Neonyne identity gate (Elyra look, cast
  identity). Character art proposes variants; it does not lock identity.
- **Rigging & animation** — Role/workflow 05 rig-animation owns skeleton,
  weights sign-off, clips. Character art must design *for* deformation and
  test-pose, but final weights/clips are that role's delivery.
- **Combat design** — telegraphs, shard-form skills, enemy behaviour.
  Character art makes threat/telegraph *readable* (pose masses, emissive
  tells, weak-point contrast) to combat's spec.
- **Shaders / tech art** — outline, rim, corruption dissolve, occlusion
  fade systems. Character art supplies clean masks/vertex data they need.
- **Level/environment** — see `06-prop-environment-art.md`. Character art
  supplies the human scale reference the environment is built around.
- **Canon/story** — writers/continuity may revise within the dark-fantasy
  vision and record it; character art flags when a model would contradict
  recorded canon instead of quietly modelling the contradiction.

## 3. Inputs

Do not start final modelling without these; missing items = BLOCKED, not
improvisation presented as canon.

| Input | Source | Must contain |
|---|---|---|
| Character brief | Planner / writers / art direction | Name, role (hero/named/NPC/enemy/boss), faction, story beat, chapter, on-screen count, gameplay function (talks? fights? telegraphs?) |
| Identity reference | Neonyne-approved concept / canon | Front/side/back or approved description; locked features vs free details explicitly separated |
| Scale & camera lock | Workflow 01 | Metres (1 unit = 1 m), character height, iso azimuth/pitch, gameplay zoom, phone resolution target |
| Texel density & palette lock | Workflow 04 | px/m decision (64 px/m [superseded — current town density 128 px/m; owner 04/BOUNDARIES] primary candidate), palette/ramps, Closest/Nearest chain, texture size standard |
| Budgets | Workflow 08 / performance | Triangle, texture, material, bone-influence, LOD expectations for the asset class |
| Rig/animation needs | Rig-animation role | Bind pose (A/T), joint list, facial deformation yes/no, cloak/hair secondary motion plan, shard attachment points |
| Environment context | Prop/environment role | Ground palette/value range the character must separate from; doorway/stair metrics |
| Licence check | Any external base/CC0 | Source + licence recorded before use; free-only rule, no paid assets/APIs without explicit Neonyne approval |

## 4. Outputs (definition of a delivery)

A character is delivered as a **package**, not a lone `.blend`:

1. **Source:** `.blend` (metric, applied transforms, named objects/materials,
   no `.001` duplicates), sculpt/high-poly source if Route B was used.
2. **Export:** `.glb` (glTF 2.0, +Y-up conversion by exporter, compression
   off for Godot/Blazium, deformation bones only if rig included, character
   facing Blender −Y → engine +Z model-front [S7][S8]).
3. **Textures:** PNG only (never JPEG — compression invents off-palette
   colours), power-of-two, palette-locked; albedo + emissive mask as needed;
   normal map only if it survives the pixel look at gameplay zoom (test, don't
   assume PBR detail reads — see §9).
4. **LODs** or written LOD decision; collision capsule dimensions proposed
   for gameplay (final capsule is gameplay's call).
5. **Separate shard/weapon objects** where applicable — never merged into the
   body mesh (Elyra rule, §10).
6. **Proof captures (internal):** iso gameplay camera, day + night, grayscale
   value check, silhouette (solid-black) check, lineup vs cast/family,
   test poses (run, dash, attack, hurt, death) once rigged.
7. **Handoff note:** tris/texture/materials actually used, texel density,
   palette exceptions, seam/known-issue list, what rig/animation still needs.

## 5. Workflow

Core loop per master directive: Inspect → Research → Design → Prototype →
Implement → Test → Capture → Review → Improve. In character terms:

1. **Brief & reference.** Assemble anatomy/costume/material reference;
   extract locked identity features into a checklist. Benchmark ≥3 reference
   games for substantial work (master rule) — e.g. how iso ARPGs keep hero vs
   enemy vs NPC readable at distance. *(Research is reading, not copying
   assets; licence rules still apply.)*
2. **Silhouette blockout.** Crude masses only — proportion, costume volume,
   hair shape, stance. Judge solid-black and at gameplay size before any
   detail: if two enemies share an outline, players must rely on colour/
   detail and reaction time suffers [S5]. Shape language is a gameplay
   signal: circles/curves read friendly, squares stable/heavy, triangles
   dangerous/fast [S5] — use deliberately per faction/role, then break it
   only on purpose.
3. **Value & colour blocking.** 60-30-10 proportions (dominant / secondary /
   accent) as a starting ratio; accent reserved for focal points (eyes, gems,
   weak points) [S5]. Desaturate: if the character merges with ground/foliage
   in grayscale, fix **value** — hue alone won't save it [S5][S6].
4. **Modelling route.** A: direct low-poly (default: armour panels, bob hair,
   cloak planes — edge flow controlled from the first quad). B: sculpt →
   **manual** retopology for face/organic creature forms; auto-retopo alone
   is not a deforming hero mesh. C: primitive/generated blockout as final —
   never; reference only. (Route detail: `../02-blender-character.md`.)
5. **Retopology / topology pass.** Loops follow deformation: ≥3 loops at
   elbow/knee-type joints as a starting minimum, concentric face rings only
   if facial deformation is planned, quads for modelling, triangles counted
   after export triangulation [S1][S2]. Spend triangles on silhouette, not
   internal detail [S9].
6. **UVs at locked texel density.** Unwrap, straighten/rectify islands to the
   pixel grid where the surface allows, hide seams, pad islands, check with
   a texel-density checker texture so every character shares texel size
   [S3][S4]. Stretched/diagonal texels on hero surfaces = rework, not style.
7. **Pixel-texture painting.** Paint at final resolution (not big-then-shrink
   with bilinear), hard brush, strength 1, constant falloff; Blender Image
   Texture interpolation **Closest**; or paint in LibreSprite/Pixelorama/
   Krita and reload [S3]. Ramps of 3–5 steps, hue-shifted (shadows toward
   purple/blue/red, highlights toward yellow) rather than black/white mixes
   [S3]. Save the image itself — saving the `.blend` does not save unpacked
   painted images [S3].
8. **Materials & emissive.** One atlas material where possible; emissive only
   for identity/gameplay tells (red eyes/gems, crystal, corruption core).
   Albedo stays mostly unlit-flat: paint wear/dirt/edge highlights, let
   engine lighting do day/night — baked directional shading double-darkens
   and stays wrong at night (workflow 04 principle).
9. **Test-pose before handoff.** Even before final rig: bend elbows/knees/
   shoulders/hips, twist torso, check cloak/skirt/hair masses don't collapse
   or clip through body at dash/attack extremes. Topology that only works in
   bind pose is not done.
10. **Export & in-engine test.** GLB into Blazium at gameplay camera next to
    environment kit + scale reference; day/night; crowded scene (hero + ≤6
    enemies per canon combat cap); phone-resolution capture. Judge there,
    not in Blender viewport.
11. **LOD/variant pass.** LOD1 ≈ 40–50%, LOD2 ≈ 15–25% of LOD0 as starting
    ratios, silhouette preserved [S9][S10]; build family variants from shared
    parts; re-check lineup readability.
12. **Review & iterate.** Maker checks (§8) + identity verdict where gated.
    Record PASS / FAIL / BLOCKED / NOT RUN honestly; never present internal
    checks as "character ready" for playtest/device proof.

## 6. Checklist (per character)

- [ ] Brief, locked-identity list, budgets, texel density, palette attached
- [ ] Height in metres locked; feet on Z=0, facing −Y, origin between feet
- [ ] Silhouette test passed (solid black, gameplay size, vs family lineup)
- [ ] Grayscale/value test passed against Briarford ground/foliage values
- [ ] Shape language matches role/faction intent; accent colour reserved
- [ ] Topology: joint loops, no n-gons that triangulate badly, no hidden
      interior faces, no non-manifold/duplicate faces
- [ ] Tris counted post-triangulation, inside class budget (§9)
- [ ] UVs: locked density, seams hidden, padding/dilation, no stretched hero texels
- [ ] Textures: PNG, power-of-two, palette-locked, ramps hue-shifted,
      Closest/Nearest chain verified in engine (no Linear step anywhere)
- [ ] Materials ≤ budget; emissive mask only for tells; backface culling set
- [ ] Transforms applied (mesh + armature), scale 1/1/1, names clean
- [ ] Test poses pass; cloak/hair/shard separation maintained
- [ ] GLB imports clean: scale, orientation, materials, no missing textures
- [ ] In-engine captures: iso day/night, crowd, grayscale, silhouette
- [ ] LOD decision made and, if built, checked at transition distance
- [ ] Handoff note written (actual numbers, exceptions, open issues)

## 7. Handoffs

| To / from | Character art gives | Character art needs back |
|---|---|---|
| Concept / Neonyne identity gate | Blockout + lineup captures at gameplay size, genuinely different variants when exploring | Identity verdict; locked vs free features |
| Rig & animation | Deformation-ready mesh, bind pose, joint-loop topology, separate cloak/hair/shard objects, attachment points | Joint list early; deformation failures fed back as topology tickets, not silent weight hacks |
| Combat design | Readable threat masses, emissive tell placement, weak-point contrast, shard-form silhouettes | Telegraph timing/spec, enemy role list, on-screen counts |
| Prop/environment | Human scale reference, ground-contrast requirements, doorway/stair metrics | Ground/foliage value range, kit palette, occlusion behaviour |
| Tech art / engineering | Clean masks, vertex-colour/emissive data, material count discipline | Shader constraints (outline, corruption, fade), import preset, bone-influence cap (≤4) |
| UI / writers | Portrait-consistent identity features, faction colour coding | Name/role/faction canon, who must be recognisable in dialogue vs crowd |
| Performance / QA | Actual tri/texture/material counts per asset | Scene budget, device proof results, LOD/visibility policy |

Handoff rule: **the receiver can use it without touching it** — correct
scale/pivot/orientation, named, budgeted, documented [S11]. If rigging has to
remodel, or engineering has to rescale, the handoff failed regardless of looks.

## 8. QC gates

> Note the standing art-QC ruling (master reconciliation #5): no separate
> independent art-QC verdict is required for art; candidate art passing maker
> quality/consistency checks is production-usable, and Neonyne's identity/
> look verdict can still reject/reopen anything. Gates below are therefore
> **maker gates + in-engine proof**, with identity gates reserved to Neonyne.
> Code/proof claims still follow makers-never-self-QC.

- **G0 Brief gate:** inputs in §3 present; identity locked/free split written.
  Missing canon = BLOCKED, ask writers/Neonyne — do not invent.
- **G1 Blockout gate:** silhouette + proportions + value blocking pass at
  gameplay size. No detail work before G1 (detail on a wrong silhouette is
  the most expensive rework in the pipeline [S1][S2]).
- **G2 Topology gate:** deformation loops, tri budget, test-pose bend check.
  Rig/animation role confirms joint needs are met.
- **G3 Texture gate:** texel density uniform, palette-locked, seams/padding,
  Closest/Nearest verified, grayscale separation from environment.
- **G4 Engine gate:** GLB in Blazium, iso camera, day/night, crowd scene,
  phone resolution; scale/orientation/materials correct with zero manual fixes.
- **G5 Family/lineup gate:** cast/enemy/NPC lineup — every role distinguishable
  by silhouette + value + accent at a glance; no two same-role clones, no
  faction colour collisions (e.g. harmless NPC wearing enemy accent coding).
- **Identity gate (Neonyne):** Elyra and named-cast look/identity changes.
  Internal PASS never substitutes for this where it applies.
- **Device/playtest gate:** NOT RUN until actually run on device / in
  playtest. Report as such; never upgrade on internal captures alone.

## 9. Budgets (starting proposals — validate, then lock)

Sourced calibration: mobile hero characters are commonly budgeted
5,000–15,000 tris with 1024–2048 textures in painted/PBR pipelines; NPCs/
enemies 1,500–6,000; crowd/distant 300–1,000; visible scene totals
~100,000–250,000 tris; draw calls in the low hundreds can already eat a
mid-range mobile frame budget, so material sharing matters more than raw
tris [S9][S10]. **Eclipsia is pixel-textured, not PBR-painted**, which moves
texture budgets sharply down and makes texel density — not texture size —
the style decision [S3][S4].

| Class | Tris LOD0 (proposal) | Texture (proposal) | Materials | Notes |
|---|---:|---|---:|---|
| Elyra (hero) | 8,000–12,000 excl. shards | 256² atlas (512² only if face/detail test at gameplay zoom proves 256 insufficient) | 1 body + 1 shard/emissive | Seen constantly; silhouette/hair/cloak get the tris. Reconciles `../02` (8–12k) with pixel route: at 64 px/m [superseded — current town density 128 px/m; owner 04/BOUNDARIES] a 1.65 m figure is ~106 texels tall, so a 2048 painted atlas would break texel-size consistency — do not carry the painted-atlas number into the pixel pipeline without a recorded density exception. |
| Named cast (Maren, Nia, Selene…) | 5,000–8,000 | 256² atlas, shared palette | 1 (+emissive if tell) | Recognisable in dialogue-distance and gameplay; family resemblance, distinct silhouettes. |
| Standard enemy | 2,500–5,000 | 128–256², shared family atlas | 1 | ≤6 on screen (canon); threat read > detail. Variants via palette/parts. |
| Boss / corrupted god | 8,000–15,000 | 256–512² | 1–2 | Hero treatment; telegraph tells and weak points get contrast budget. |
| NPC (villager family) | 2,000–4,000 | Shared 256² family atlas | 1 shared | Modular heads/costume/palette swaps; instancing-friendly. |
| Crowd / background figure | 800–2,000 | Shared atlas cell | 1 shared | Silhouette + 2–3 value blocks only. |

- **Texel density:** one locked value for characters *and* environment
  (64 px/m [superseded — current town density 128 px/m; owner 04/BOUNDARIES] primary candidate, tested vs 32/128 — workflow 04). Face may get a
  documented density exception only if eyes/expression are unreadable
  otherwise; undocumented exceptions = inconsistency bug.
- **Bone influences:** ≤4 per vertex (engine/glTF skinning convention [S7][S8]).
- **LODs:** LOD1 ~40–50%, LOD2 ~15–25% [S9][S10]; at fixed iso distance,
  prefer fewer, well-checked LODs + visibility ranges over three sloppy ones.
- **Palette:** small shared palette (~16–32 colours family-wide is a common
  pixel-look constraint [S3]); new colour = palette decision recorded in
  workflow 04, not per-character improvisation.
- **Draw calls:** 1 material per character wherever possible; shards/emissive
  are the justified second call, not costume pieces.

## 10. Eclipsia specifics

### Elyra identity lock (do not drift)
Approved identity: **C Battlefield Wanderer, hood off/down** — short white
bob, red eyes, thin gold halo, gold ear units, tattered black cloak with
**purple scarf/lining only**, black armour dress, mechanical gloves and
boots, **no blue outfit**. In 3D terms:
- **Hair:** bob as large tapered locks over a cap (stylised hair = ~10–30 big
  locks, not strands); white hair needs value separation from white crystal
  and pale stone — shadow ramp toward cool grey/purple, never pure flat white.
- **Halo + ear units:** thin gold geometry, not texture-only; must survive
  silhouette test without becoming a helmet/hat read. Emissive kept subtle —
  halo is identity, not a light source, unless tech art decides otherwise.
- **Cloak:** tattered hem as silhouette (geometry/alpha decision recorded —
  alpha-tested planes risk sorting/fringe on mobile; modelled tatters cost
  tris but read cleanly). Purple appears *only* as lining/scarf accent
  (the 10% in 60-30-10); a purple-dominant Elyra is an identity FAIL.
- **Mechanical gloves/boots:** hard-surface panels, joint loops at fingers/
  ankle; finger bones yes/no decided with rig role *before* retopo.
- **Human-look / damage reveal:** Neonyne's proposal (robot parts showing at
  low health) is **awaiting verdict** — model modularly so it *could* be
  swapped in (separate arm/face panels), but do not ship it as canon.

### Crystal shards (canon §32 wins over generalities)
- Weapons are Elyra's **flying white shards visibly assembling** into forms —
  Dual Blades, Sword, Scythe first — **never solid/conventional weapons, no
  hilt**. Freeze-frame test: shards must remain countable as separate pieces
  in every form.
- Shards are **separate objects/meshes** with their own material/emissive,
  authored by character art for silhouette/countability, animated/assembled
  by rig/combat/VFX. White crystal is **Elyra/sanctuary only** — enemies and
  props must not reuse that exact read (corruption gets its own coding).
- Ultimate enhances the form and damages Elyra herself (never below 1 HP,
  canon) — visual state change (shard brightness/fracture, Elyra tell) is a
  character-art deliverable to combat's spec, not an afterthought.

### Cast, factions, enemies
- One cast style family: same proportion system, texel density, palette
  discipline across Elyra, cast, NPCs, enemies — inconsistency per character
  was a named past failure; lineup gate G5 exists to catch it.
- Races/factions (West humans, South beastfolk, East dwarves/dragons, North
  elves, Center mixed/artificial beings) are **concentrations, never
  exclusive** (dragons' Eastern concentration excepted): build family kits
  with shared traits + individual variation, not species-uniform clones.
- Maren Holt is a man, travelling healer; corrupted arm/hand in epilogue
  (canon) — model the arm as a swappable variant from the start.
  Nia, Selene (warm older-sister ally), Seraphine, Ashkar and the lesser
  gods each need silhouette-first identity sheets before modelling; do not
  invent their looks in the mesh.
- Corruption coding must be consistent and reserved: corrupted enemies/gods
  share a tell language (palette, emissive, silhouette breakage) that
  harmless NPCs/props never borrow. Corruption never appears in Briarford
  plaza (canon asset rule) — character variants respect place rules too.
- Enemy design serves combat readability: role (rusher/tank/ranged/telegraph
  source) readable by shape language + accent before animation starts;
  ≤6 enemies / ≤3 telegraphs on screen (canon) is the crowd-test scene.

### Chapter 1 scope discipline
Chapter 1 / western region first (Briarford, Millow, Veywatch Post,
Aldenmere direction): Elyra + Ch1 cast + Briarford NPC family + Ch1 enemy
set to final quality before later-chapter cast. No placeholder characters
shipped as final; blockouts labelled blockouts and replaced, not polished
into permanence.

## 11. Anti-patterns

- **Close-up hero, iso mush:** detailing face/buckles/straps that vanish at
  gameplay size while silhouette/value stay weak [S5][S6].
- **Texture before topology:** painting before loops/budgets lock — redo
  guaranteed when retopo changes UVs [S1][S2].
- **Painted-density creep:** giving Elyra a 2048 atlas / finer texels than
  the world "because hero" — breaks the pixel style family (see §9 note).
- **Bilinear accident:** one Linear-filter step (export, import, material)
  blurring the whole character; or JPEG textures inventing off-palette colours.
- **Baked lighting in albedo:** bright tops/dark crevices painted in, then
  engine night lighting double-darkens; character glows wrong at night.
- **Solid weapon drift:** modelling a conventional sword/scythe with hilt for
  Elyra instead of assembling shards — canon violation, not a style choice.
- **Identity drift by inches:** hood up, blue outfit creep, purple taking
  over, halo becoming crown — each small change unapproved = identity FAIL.
- **Clone families:** NPC/enemy variants that are palette swaps of one mesh
  with identical silhouettes; or the opposite — every NPC bespoke, blowing
  budget and consistency.
- **Material-per-piece:** separate materials for hair/cloak/armour/boots =
  draw-call multiplication in every crowd scene [S9][S10].
- **Bind-pose-only topology:** no joint loops, cloak welded to legs, hair
  clipping shoulders in dash — discovered by animation, paid for by everyone.
- **Unapplied transforms / wrong facing / 0.01 scale** on export; fixing
  scale in-engine instead of in Blender [S7][S8][S11].
- **Auto-retopo / generated mesh as final** without manual topology, UV, and
  palette passes; licence-unchecked bases.
- **Self-declared ready:** internal capture presented as playtest/device
  proof, or candidate presented as final/identity-approved.

## 12. Sources

- [S1] Character modelling pipeline — role definition, concept→sculpt→
  retopo→UV/baking, silhouette/readability: https://tomstrzal.com/character-modeling/
- [S2] 3D character pipeline for game studios — stage order concept, sculpt,
  retopo, UV/texture, rig/skin, engine, LOD: https://www.cubifycreations.com/blogs/the-complete-3d-character-pipeline-explained-for-game-studios
- [S3] Painting small textures (64/128px, ramps, Closest filtering, Blender
  texture-paint settings, palette discipline): https://learn.sharebox.app/3d-modelling/2-2/
- [S4] Texture painting pixel art onto a mesh in Blender — texel-density
  checker, grid alignment, hard brush: https://bubblehead-game-dev.com/articles/texture-painting-pixel-art-onto-a-mesh-in-blender
- [S5] Character & monster design — silhouette test, shape language,
  60-30-10, value vs saturation: https://gameassets.cloud/en/blog/character-monster-design-silhouette-color-animation
- [S6] Isometric perspective guide — readability, occlusion, depth cues,
  silhouette/colour separation: https://nexvoriagames.com/what-is-isometric-perspective/
- [S7] Blender to Godot — glTF route, −Y front, applied transforms,
  deformation bones, compression off: https://www.zachsimms.com/3d/export/godot/
- [S8] Blender→Godot 4 export checklist — GLB settings, 4 bone influences,
  NLA/actions, collision suffixes: https://app.cinevva.com/guides/blender-to-godot-export-checklist
- [S9] Mobile game asset optimization — tri/texture budgets by class, draw
  calls, atlases, LOD ratios: https://gen3dly.com/blogs/mobile-game-asset-optimization
- [S10] Optimize 3D models for mobile — polycount/LOD/texture budgets,
  ASTC, instancing: https://wandy3d.ai/blog/optimize-3d-models-for-mobile-games
- [S11] Game-ready 3D model checklist — scale/pivot/naming/LOD/collision/
  export acceptance: https://tachyonstudio.net/blog/game-ready-3d-model-checklist

*Internal sources (canon/process, not web): master directive and
reconciliation rulings, `gdd-canon.md` §32 shard law, workflows 01/02/04/05/08,
README direction note. Web sources calibrate general practice; they never
override Eclipsia canon.*
