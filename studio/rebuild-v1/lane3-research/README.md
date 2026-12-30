# Lane 3 — Research gaps for Eclipsia 3D-pixel studio

Date: 2026-12-30. Research only: no installs, spend, or repo edits in this pass.
Scope: only gaps not already covered in
`~/workspace/your_files/3d-pixel-game-research/README.md` (rendering pipeline,
Robert-K/Mobile/Forward+, outline choice, Elyra readability, tool/skill audit,
decision matrix, build sequence) and `workflow-rewrite-brief.md` (TRUTH.md,
freeze, one QC bar 75, one project, Slice Proof gate, CI existence, prune).
This file fills: town/world generation + Watabou adaptation, modular buildings,
environment density/perf on mobile, narrative/quest in Godot, procedural
scatter, day/night/weather implementation detail, QC automation / visual
regression. Context locks assumed: Blazium/Godot + GDScript, Android POCO X6
Pro 5G, 640x360-class internal render, Mobile renderer, Chapter 1 slice only
(crater→sanctuary→gate→Remnant→west road→Briarford: west ford/bridge, Market
Green, Alba's Hearth), height terraces/cliffs/stairs/bridges, QC >=75,
candidate != final, user look verdict final, device proof before scale-up.

Verification labels: **Verified** = read in official docs / primary page in
this pass. **Reported** = secondary source / search snippet, plausible,
not independently reproduced. **Unverified** = claim, date, or number not
confirmed; do not budget on it. Every finding has: source, applies how,
cost/risk, verdict Adopt / Reference / Reject.

## Top recommendations (read this first)

1. **Watabou as layout law, not as runtime generator.** Roll offline, extract
   4 rules (one street system, gate→market shortest main street, market stays
   open, street-facing plots / interior = courtyard), then hand-author the
   Briarford greybox to canon + height. Do not build a Voronoi town generator
   for Chapter 1.
2. **Modular kit on one grid, one master material, vertex-colour zones.**
   0.5 m or 1 m grid (pick in TRUTH.md), pivots at grid corners, wall/roof/
   door/window/trim pieces, flat colour + vertex colour first. This is how
   density stays cheap at 640x360; trim sheets only if flat reads too plain
   in v2 verdict.
3. **Density budget is draw calls + overdraw, not triangle count.** Target
   <~100–150 draw calls in town view (already in prior research; corroborated
   below), chunked MultiMesh for repeats, visibility ranges (HLOD) for
   clutter, occlusion culling only where buildings actually occlude.
   POCO is strong; the risk is thermal + many small nodes, not raw polys.
4. **Scatter is authored-then-baked, never runtime-random in the slice.**
   ProtonScatter (already staged) in Instancing mode + chunking + cache,
   exclusion shapes for paths/doors/combat space, seed locked, transforms
   committed. Copies mode = reject for foliage/props.
5. **Narrative: Dialogue Manager `.dialogue` text + one GameState autoload +
   quest-as-flags/stages, not a quest framework.** Chapter 1 has 2 authored
   rewards and a linear spine; a generic quest system is over-build.
   Conditions/mutations call GameState; UI is a dumb balloon. Validate
   dialogue graph in CI (existing dialogue validation strength — keep it).
6. **Day/night = authored grades + 1 directional + emissive/fake pools;
   weather = camera-following GPUParticles + heightfield collision, capped.**
   No volumetric clouds/fog, no Sky3D/TCA-style full weather stack on Mobile
   for Chapter 1. Rain/snow prepared, mass production later (existing lock).
7. **Visual regression: deterministic golden screenshots, CI-captured
   baselines, 1–2% diff threshold, diff image artifact on failure.** This
   directly serves the rewrite brief's CI gap and the candidate-vs-final
   problem: a shader/palette change that silently breaks the look fails CI
   before it reaches the user. Baselines must be captured in CI, not locally.

---

## 1. Stylized town / world generation — Watabou adaptation

### 1.1 Watabou's actual method and licence posture
- Source: https://watabou.itch.io/medieval-fantasy-city-generator
  (primary page). Also analysis:
  https://git.gi7b.org/gi7b/procedural-maps/src/branch/main/analysis/01-core-concepts.md
  and https://depuschm.github.io/procedural-generation-guidelines/examples/procgen-arcana/
- Finding (Verified, primary page): goal is "a nice looking map, not an
  accurate model of a city"; maps may be used as you like including
  commercial RPG adventures, attribution appreciated not required; JSON
  export can be imported into a City Viewer for a 3D model. Analysis
  (Reported): spiral seed placement (denser centre) → Voronoi patches →
  central patches labelled wards → wall = outer boundary of inner patches →
  streets = A* shortest paths on patch graph → per-ward building subdivision.
  Only an early (2017) city generator source is public, GPL-3.0; current
  generators are closed source (Reported).
- Applies: Briarford roll is a reference image + optionally JSON footprints
  to trace, not code to embed. GPL early source must not be copied into a
  closed/commercial codebase without licence review.
- Cost/risk: Low if reference-only. High legal/maintenance risk if porting
  GPL code or scraping the closed generator.
- Verdict: **Adopt** (reference workflow + JSON trace if useful);
  **Reject** (embedding/porting generator code for Chapter 1).

### 1.2 The four transferable rules (Bestia town-layout breakdown)
- Source: https://docs.bestia-game.net/docs/server/world/town-layout/
  (production design doc, Reported — read via search extract)
- Finding: towns read well because (1) streets are only quarter edges, short
  edges merged, sharp junctions refused — one street system, not two;
  (2) main street = shortest path gate→market square, few and never blind;
  (3) market quarter builds nothing, it is the square; (4) plots not touching
  a block edge are removed and become courtyards. Then: reserve large plots
  on the square first (hall/temple/inn), ring plots facing streets with yards
  inside, houses as grid prefabs (L/T = two rectangles), bridge wherever a
  main street meets river, fields on level/open sides only.
- Applies directly: west ford/bridge entry → main street → Market Green
  (kept open) → Alba's Hearth reserved on/near the Green before housing;
  houses face streets, interiors of blocks = yards/gardens/clutter, which is
  exactly where scatter density can live without blocking navigation.
  Height adaptation is Eclipsia's addition: main street must also be the
  readable stair/terrace route; never let a Watabou lane imply a slope the
  controller/navmesh cannot do.
- Cost/risk: Authoring discipline, ~zero tool cost. Risk: copying a 2D roll
  literally produces pretty plan, unplayable section (stairs, door thresholds,
  camera occlusion). Mitigate with greybox walk + nav bake before dressing.
- Verdict: **Adopt** as Briarford layout checklist in TRUTH.md / slice spec.

### 1.3 District/POI-first structure for mobile readability
- Source: https://80.lv/articles/designing-large-scale-mobile-game-cities-production-optimization-worldbuilding-expertise
  (80 Level interview, 21 May 2026 per extract, Reported; large-scale mobile
  city, Unreal — scale does not transfer, method does)
- Finding: define POIs and district identity/density rules before content;
  full blockout to validate scale/proportions/perception before production;
  oversize streets/open spaces for movement; streaming chunks + LOD to hold
  mobile memory/perf.
- Applies: scaled down to one town: 3 POIs only (ford, Green, Alba), density
  gradient centre→edge, streets wider than "realistic" for touch movement +
  combat readability at 640x360. Blockout-first matches Slice Proof gate.
- Cost/risk: Low. Risk: importing open-world streaming architecture for a
  slice that fits in one scene — reject that part.
- Verdict: **Reference** (method); **Reject** (streaming/open-world scope).

## 2. Modular buildings

### 2.1 One grid, corner pivots, shared master material, vertex-colour zones
- Sources: https://stonefletcher-productions.itch.io/streetwright
  (commercial kit page, Reported; $19.99 Complete per page — do not buy on
  this research) and
  https://dreamlands.ai/blog/building-modular-architecture-kits-for-open-world-games/
  (Reported)
- Finding: working kits share one grid (Streetwright 1 m, walls on grid line,
  pivots at grid corners, door/window inserts share wall transform;
  Dreamlands 0.5 m, greedy wall runs 4/2/1/0.5 m, openings snapped outward),
  few shared materials (tiling for large areas, trim sheet strips for linear
  detail, decals/vertex colour for variation), collision + LOD per piece,
  recolour via vertex-colour zones (inside/outside/trim/caps) under one
  master material.
- Applies: Eclipsia kit = ArrayMesh/GDScript-generated pieces (prior
  research) following the same contract: pick grid (recommend 1 m pieces,
  0.5 m snap), corner pivots, both roof ridges, lit-window insert as emissive
  variant of same piece, timber trim as geometry/vertex colour not texture.
  Palette variation per house = vertex-colour zone tint from Cainos-muted
  palette, zero new materials = zero new draw-call groups.
- Cost/risk: Up-front kit spec ~1 focused pass; saves every later house.
  Risk: kit too generic → pastel suburb look (v1 failure mode). Mitigate:
  muted palette law, roof silhouette variety, clutter density, user verdict
  on one hero house (Alba's Hearth) before kit scale-up.
- Verdict: **Adopt** (contract); **Reference** (kits as spec examples);
  **Reject** (buying a kit whose style then has to be fought).

### 2.2 Roof-off / cutaway and z-fighting discipline
- Source: https://itch.io/devlog/1762192/-launch-announcement-apocalypse-survival-town-modular-3d-mega-pack-182-assets-5-isometric-scenes-roof-off-houses-5.amp
  (vendor devlog, Reported; style/price irrelevant)
- Finding: floor slabs / interior walls / roof modules separated on a strict
  grid so camera can hide roofs/upper floors indoors; wall segments stop
  short of corners against corner pillars to avoid coplanar z-fighting
  shimmer in ortho cameras; baked vertex-colour AO/contact shading so scenes
  read on unlit/cheap mobile shaders.
- Applies: ortho texel-snapped camera makes z-fighting and roof occlusion
  first-order problems. Spec: roof = separate node group (hide/fade on
  enter), no coplanar overlapping faces in kit pieces, baked contact AO in
  vertex colour under eaves/doorsteps (cheap density cue at pixel res).
- Cost/risk: Low if in kit spec from piece #1; expensive retrofit.
- Verdict: **Adopt**.

### 2.3 Trim sheets — later, only if flat fails verdict
- Source: https://forums.unrealengine.com/t/mechmanwarehouse-modularhamletkit-medieval-village-thatch-houses-rustic-buildings-prefabs/2859682
  (Reported) + Dreamlands above.
- Finding: single trim sheet (base/normal/AORM) + mask tinting gives low draw
  calls + variation for timber/thatch villages.
- Applies: at 640x360 with toon bands, trim texture detail mostly dies;
  geometry silhouette + vertex colour carries. Trim sheet becomes relevant
  only for close interior hero surfaces.
- Cost/risk: UV authoring + texture memory + style drift toward realistic.
- Verdict: **Reference / defer** until v2 verdict says flat is too plain.

## 3. Environment density & performance on mobile

Prior research already set budgets (<~150 draw calls, MultiMesh chunks,
ASTC/ETC2, 1 shadow atlas). Gaps filled here: corroboration, HLOD/visibility
ranges, occlusion-culling limits on Mobile, density-vs-readability rule.

### 3.1 Draw-call ceiling and batching discipline
- Sources: https://slicker.me/godot/mobile-optimization.html and
  https://gtstu.com/godot-4-optimize-android-ios/ (both secondary guides,
  Reported; numbers are rules of thumb, not measurements on POCO)
- Finding: ~100 max draw calls / 16 ms frame / ~512 MB RAM as mid-range
  starting budget; mobile driver overhead per draw call 2–5x desktop;
  MultiMeshInstance3D for repeats (thousands of instances, one call);
  shared material/texture or batching breaks; ETC2/ASTC VRAM compression;
  profile on real hardware, editor profiler reflects desktop GPU.
- Applies: POCO X6 Pro is above mid-range, so 100–150 town-view ceiling is a
  chosen safety limit (thermal, lower-end expansion), not a hardware wall —
  label it as chosen in TRUTH.md per user preference. Unique material per
  prop/house is the silent budget killer; master-material kit (§2.1) is the
  fix.
- Cost/risk: Discipline + a draw-call counter in the slice debug overlay.
- Verdict: **Adopt** (budget + counter); numbers **Reported**, verify on device.

### 3.2 Visibility ranges (HLOD) + automatic mesh LOD, together
- Source: https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
  (official docs, Verified via extract)
- Finding: visibility ranges on any GeometryInstance3D (incl. GPUParticles3D,
  Sprite3D, Label3D) hide/fade by camera distance to origin; HLOD lets one
  larger mesh replace several smaller at distance, cutting draw calls while
  keeping close-up culling; automatic import mesh LOD and visibility ranges
  can combine on the same mesh.
- Applies: clutter tiers by distance — grass tufts/small props fade out
  first, house detail inserts next, house mass never. In a fixed-ortho town
  view distances are predictable, so ranges can be tuned once per tier.
  Also fade weather particles / godray quads by range.
- Cost/risk: Low; risk is visible pop at pixel res — use fade margin, test
  in motion, not stills.
- Verdict: **Adopt**.

### 3.3 Occlusion culling: useful in town, not a default win
- Sources: https://docs.godotengine.org/en/4.0/classes/class_occluderinstance3d.html
  and official optimizing-3D-performance / occlusion-culling docs via
  https://git.rcslabs.dev/john4064/Documentation/src/branch/main/Godot-Documentation/02_2d_and_3d_development/3d/occlusion_culling.md
  (official docs, Verified via extract)
- Finding: CPU Embree rasterisation to low-res buffer, AABB fully-occluded
  test (small objects cull best); mostly static, moving occluders trigger
  background recomputation; enabling has CPU cost, large open scenes benefit
  more from LOD/visibility ranges; greatest benefit on Mobile renderer
  because it has no depth prepass, so culling actively cuts shading overdraw.
  Exclude dynamic/small/fixture objects from bake via visual layers.
- Applies: Briarford streets between houses = real occlusion opportunities;
  crater/road open areas = probably net loss. Bake occluders from house mass
  only, measure on POCO with/without per area, keep the toggle data-driven.
- Cost/risk: Bake step + CPU cost; risk of wrongly culled tall roofs/terraces
  if occluder simplification is aggressive.
- Verdict: **Adopt conditionally** (town only, device-measured);
  **Reject** as blanket always-on.

### 3.4 Density vs readability: quiet frame share, focal hierarchy
- Sources: https://www.gamineai.com/courses/build-stylized-3d-environment-art-blender/lessons/lesson-8-foliage-and-set-dressing-blender
  (course lesson, Reported) and general environment-design extract via
  https://skillmd.com/skills/claude-dev-suite/gamedev-2d-art-environment-design
  (Reported, 2D — principle transfers)
- Finding: three-pass dressing (focal props on read path → support props →
  noise only where empty), foreground/midground/background separation,
  filling all negative space is the common mistake; ~30–50% of frame visually
  quiet; reserve colour/contrast for interactables; too much density =
  player cannot read traversal/landmarks at gameplay distance.
- Applies: Cainos law already says flat grounds + busy objects — this gives
  the stopping rule: paths/doors/combat space stay quiet, density lives at
  edges, yards, eaves, market stalls. QC check at 640x360: can a fresh
  player find door, path, enemy telegraph in 2 seconds? If not, density
  fails regardless of beauty.
- Cost/risk: Zero tool cost; requires QC rubric line (add to art-qc).
- Verdict: **Adopt** as QC criterion.

## 4. Narrative / quest systems in Godot

### 4.1 Dialogue Manager: text-first, conditions/mutations into GameState
- Sources: https://dialogue.nathanhoad.net/v4.x/conditions-and-mutations
  (primary docs, Verified via extract); version posture Reported via
  http://promptbuild.io/skills/github/jame581/GodotPrompter/dialogue-manager
  (v4.x needs Godot 4.6+, v3.x for older 4.x — **Unverified** against
  Blazium's exact base version; check before pinning)
- Finding: `.dialogue` screenplay-style text, branching responses,
  if/elif/match/while conditions, mutations (`$>` in v4, `set`/`do`
  deprecated) assigning state / calling methods / emitting signals, inline
  conditions and mutations, randomised lines, translation export. It owns
  only the dialogue layer — not rooms/inventory/quests.
- Applies: already staged per prior research. Canon dialogue authored as
  diffable text (good for two-Muse handoff + GitHub), mutations only into
  one GameState autoload (flags, stage enums, 2 reward grants), balloon UI
  dumb and native-res. Pin version to Blazium base; do not upgrade mid-slice.
- Cost/risk: Low; risk is mutation spaghetti (dialogue secretly driving game
  logic). Rule: mutations set flags / emit signals only; systems react.
- Verdict: **Adopt** (pin + flag-only mutation rule).

### 4.2 Architecture split: data / runner / UI / quest-as-state
- Sources: https://codingquests.io/blog/godot-4-dialogue-system-tutorial ,
  https://www.strayspark.studio/blog/godot-4-dialogue-quest-systems-signals-resources ,
  https://www.skillsdirectory.com/skills/el4cteo-godot-narrative
  (secondary, Reported; convergent advice)
- Finding: three separated parts — data (graph/text), manager/runner autoload
  walking it and emitting signals, UI listening; story state in one place,
  saved with save system; quests as Resources + progress via signals /
  state machine; never hardcode lines in GDScript, never store conversation
  state in UI node, validate node IDs (typo = mid-conversation crash).
- Applies: Chapter 1 spine = stage enum + flags, not a quest database.
  Objective text derives from stage; rewards are authored grants at stage
  transitions. This keeps save/load surface tiny (rewrite brief: save-slot
  bugs already exist — do not widen it).
- Cost/risk: Low. Risk: building generic quest editor/log UI nobody needs
  in Chapter 1.
- Verdict: **Adopt** (split + stage/flags); **Reject** (generic quest
  framework, Dialogic alpha, Ink/Yarn unless writer workflow demands it —
  Ink needs .NET build, Dialogic 2 reported alpha with changing API,
  Yarn GDScript port reported beta in 2026; all **Reported/Unverified**,
  none needed for authored slice).

### 4.3 Dialogue validation in CI
- Finding (synthesis of §4.2 + rewrite brief strength: existing dialogue
  validation): every `.dialogue` file parses, every jump target exists,
  every condition/mutation references a known GameState member, every stage
  transition reachable, no orphan titles. Headless test, fails CI.
- Applies: protects two-Muse parallel writing; cheap because text-first.
- Cost/risk: One validator script + CI wiring (brief item 8).
- Verdict: **Adopt**.

## 5. Procedural scatter

### 5.1 ProtonScatter render modes, chunking, cache
- Sources: https://deepwiki.com/HungryProton/scatter/6-performance-optimization ,
  https://deepwiki.com/HungryProton/scatter/1-overview ,
  https://store.godotengine.org/asset/hungryproton/protonscatter/
  (DeepWiki = generated docs, Reported; store page primary-ish. Prior
  research: 4.2.0 staged, MIT, demo textures not redistributable)
- Finding: three render modes — Instancing (MultiMesh, default/recommended),
  Copies (individual nodes, expensive), Particles (GPUParticles, tens of
  thousands, grass/leaves); chunking splits domain into per-chunk
  MultiMeshInstances for frustum culling; cache stores transforms in external
  resource; ScatterItem LOD generation; modifier stack (create/transform/
  project/relax etc.), shapes Box/Sphere/Path combinable.
- Applies: grass/flowers/rocks/trees/crates = Instancing + chunking sized to
  camera view (~one screen per chunk, tune on device) + cache committed;
  path/door/combat exclusion via subtractive shapes or post-filter;
  projection onto terraces must respect height steps (no floating/sunk props
  — prior M2 defect class). Seed locked per area; re-roll = explicit act,
  diff reviewed like art.
- Cost/risk: Editor-time cost only if cached/baked; runtime-random scatter
  would break QC goldens (§7) and save consistency.
- Verdict: **Adopt** (Instancing+chunk+cache); **Reject** (Copies for
  dressing, runtime re-scatter in slice).

### 5.2 MultiMesh culling caveat (why chunking is mandatory)
- Sources: https://docs.godotengine.org/en/4.0/classes/class_multimesh.html
  (official, Verified via extract) and
  https://leonstansfield.github.io/Posts/rendering_dense_foliage_in_godot/rendering_dense_foliage_in_godot.html
  (2023, Reported)
- Finding: MultiMesh = one draw call but spatially indexed as one object —
  one visible instance renders all; AABB user-provided; same max-lights-per-
  object restriction. Chunked smaller MultiMeshes balance draw calls vs
  polygons drawn.
- Applies: one town-wide grass MultiMesh defeats culling and the light
  budget; chunk by street/block. Also: scattered lit props share the
  MultiMesh light limit — another reason for fake light pools + emissive
  windows over many real lights.
- Cost/risk: More chunks = more draw calls; tune chunk size on POCO.
- Verdict: **Adopt** (chunking rule).

### 5.3 Scatter for structures — reference only
- Source: https://deepwiki.com/HungryProton/scatter/7.2-creating-structures
  (Reported)
- Finding: Array modifier stacks bricks/walls/towers, Proxy modifier reuses
  sub-patterns (windows, floors, roofs).
- Applies: tempting for fences/walls/stalls; but buildings need collision,
  doors, nav, occlusion groups — authored kit assembly (§2) stays primary.
  Fences, woodpiles, market stall rows are safe scatter-structure uses.
- Cost/risk: Hidden collision/nav debt if used for houses.
- Verdict: **Reference** (fences/stalls); **Reject** (houses via scatter).

## 6. Day/night & weather

Prior research locked: clock + emissive windows + small real-light budget,
fake godrays, particles re-proved at pixel size. Gaps: implementation shape
and what to refuse.

### 6.1 Day/night as authored grades, not simulation
- Sources: synthesis from https://github.com/ladvien/pixy_terrain/blob/HEAD/slop/research/2026-01-23-3d-pixel-art.md
  (secondary research note, Reported) + prior Cainos day/night grades.
- Finding: rotate DirectionalLight3D on east–west arc, energy/colour by sun
  height, ambient/Environment colour day→sunset→night; full systems
  (Sky3D MIT, reported Godot 4.3+) add sun/moon/stars/dynamic clouds/exposure.
- Applies: Eclipsia sun is fixed SE in iso law — in 3D, keep authored key
  direction per phase (dawn/day/dusk/night grades as Environment + light
  colour/energy keyframes, interpolated), windows/lamps emissive ramp at
  dusk, fake light pools fade in. Story beats can pin phase (hook in first
  5 minutes must read). Free-running clock only where it cannot break a beat.
- Cost/risk: Low. Risk: physically rotating sun breaks texel/palette read
  and shadow budget; night too dark at 640x360 on phone outdoors.
- Verdict: **Adopt** (authored grades); **Reference** (Sky3D);
  **Reject** (full sky simulation for Chapter 1).

### 6.2 Weather particles: camera-following volume + heightfield collision
- Sources: https://docs.godotengine.org/en/4.4/tutorials/3d/particles/collision.html
  and https://docs.godotengine.org/en/4.1/classes/class_gpuparticlescollisionheightfield3d.html
  (official, Verified via extract);
  https://www.pixeldreamerstudio.com/learn/rain-falling-through-roof-collision-box/
  (measured test, Reported)
- Finding: GPUParticlesCollisionHeightField3D regenerates heightmap from
  meshes in bounds, can follow camera, update When Moved vs Always (Always =
  significant cost), resolution trades accuracy/perf, cannot represent
  overhangs/indoors. Measured roof test: thin collision boxes fail because
  fast drops step ~0.6 m per particle update (30 fps fixed) and skip through;
  >=1 m tall box + Hide On Contact worked (0–16 stray vs 205–352 outside).
- Applies: one camera-following rain volume + one snow volume, amount ratio
  by intensity, heightfield at lowest resolution that stops roof penetration
  at pixel res, When Moved + snapped follow (avoid shimmer), interiors =
  weather off / roof boxes, not heightfield. Particle counts from generic
  guides (8k–15k rain, Reported/Unverified for Mobile) are desktop numbers —
  start far lower, prove on POCO; at 640x360 fewer, larger, stepped streaks
  read better and cost less overdraw.
- Cost/risk: Overdraw is the mobile killer; transparent particles + toon +
  upscale stack. Budget weather as % of frame, quality tier can halve count.
- Verdict: **Adopt** (shape + caps); **Reject** (desktop particle counts,
  Always-update heightfield).

### 6.3 Full weather stacks — refuse for slice
- Sources: https://github.com/kS222138/TCA_Weather_System ,
  https://inkforgestudio.itch.io/dynamic-weather-vfx-for-godot-4-rain-snow-storms-fog-weather ,
  https://deritu.itch.io/cielo-clima-godot ,
  https://jv18creator.itch.io/emberset-world (vendor/repo pages, Reported;
  prices/versions not verified, no spend recommended)
- Finding: 2026 Godot weather packs offer volumetric clouds, wetness/snow-
  cover surface shaders, roof occlusion, lightning, presets, deterministic
  weather; some note Mobile/Compatibility fog fallbacks (FogVolume is
  Forward+-leaning) and pre-tinted particles because particles are unlit.
- Applies: useful checklist (preset crossfade of amount/fog/wind/light/sky
  tint; global wind vector shared by rain + foliage shader; wetness =
  albedo darken + roughness drop) — implement the checklist natively in
  ~1 controller, do not import a system whose volumetric/fog assumptions
  fight Mobile + pixel pipeline.
- Cost/risk: Import = shader compile, overdraw, style drift, licence audit.
- Verdict: **Reference** (checklist); **Reject** (adopting a weather pack).

## 7. QC automation & visual regression

Rewrite brief already demands CI for game tests. Gap: visual regression
specifically, which protects look verdicts between user reviews.

### 7.1 Deterministic golden screenshots + threshold diff + CI artifacts
- Sources: https://bugnet.io/blog/how-to-automate-screenshot-comparison-testing ,
  https://bugnet.io/blog/automated-regression-testing-game-builds ,
  https://bugnet.io/blog/how-to-use-visual-snapshot-testing-for-game-ui-regressions
  (secondary, Reported; convergent, practical)
- Finding: capture at fixed camera/resolution/seed/time-of-day, compare vs
  baseline with per-pixel tolerance + overall threshold (start 1–2%, guides
  cite 1–5%), generate diff image on failure, attach as CI artifact, block
  merge; intentional change = reviewed baseline update. Software rendering
  on CI differs from GPU — separate CI baselines or GPU runner.
- Applies: golden set = slice hero views (ford, Green, Alba exterior/interior,
  crater, combat telegraph, dialogue balloon, HUD) × day/dusk/night ×
  clear/rain. Fixed seed scatter (§5) + pinned phase (§6) makes this
  deterministic. Diff failure routes to QC reviewer, not auto-accept;
  user verdict still final for intentional look changes.
- Cost/risk: Baseline maintenance; flaky goldens if animation/weather/time
  not frozen — freeze stepped animation frame, disable particles or seed them.
- Verdict: **Adopt**.

### 7.2 Headless logic tests vs rendered visual tests are different modes
- Source: https://github.com/youichi-uda/godot-qa (repo page, Reported;
  created 2026-07 per extract, Godot 4.4+, tested 4.6.1 — **Unverified**
  for Blazium)
- Finding: logic mode fully headless (input replay, node/text asserts, JUnit
  XML, exit code gate); visual mode needs real rendering (xvfb + software GL,
  gl_compatibility), screenshot step under --headless is explicit error not
  silent blank; baselines captured in CI are byte-stable CI-to-CI (0.0% diff
  observed by author, Reported), local baselines differ (fonts/drivers).
- Applies: do not adopt the tool blind; adopt the split. Existing 759-test
  claim (brief, unverified) runs headless in CI; visual goldens run in a
  separate rendered job with CI-captured baselines. Compatibility-renderer
  goldens will not match Mobile-renderer device look — goldens catch
  regression, device screenshots + user verdict judge beauty. Never present
  CI golden pass as art PASS.
- Cost/risk: CI time + baseline storage (LFS budget — keep goldens small,
  640x360 PNGs are tiny).
- Verdict: **Adopt** (split + CI baselines); **Reference** (godot-qa tool,
  evaluate vs GdUnit4/existing harness before adding).

### 7.3 Snapshot tester primitive in-engine
- Source: https://www.agskills.dev/thedivergentai/Game-Dev-Agentic-Skills/godot-testing-patterns?file=scripts%2Fsnapshot_tester.gd
  (Reported)
- Finding: await RenderingServer.frame_post_draw, viewport texture → Image,
  Image.compute_image_metrics vs reference, threshold on max diff, first run
  saves reference.
- Applies: ~30-line in-house harness suffices; no new dependency. First-run-
  saves-reference must be explicit flag, never silent in CI (missing-content-
  as-pass is a brief-flagged anti-pattern).
- Cost/risk: Low.
- Verdict: **Adopt** (pattern); **Reject** (silent baseline creation).

## 8. YouTube guides — metadata only

No video downloaded or watched in this pass; titles/channels/dates from
search metadata only. Dates derived from "days ago" at search time are
approximate and labelled Unverified; confirm on page before citing elsewhere.

| Title | Channel | Date | Link | Use |
|---|---|---|---|---|
| Recreating t3ssel8r style 3D pixel art in Godot | Dylearn (inferred from linked demo repo DylearnDev — Unverified) | ~2025 (673 days before search — Unverified) | https://www.youtube.com/watch?v=g1vH3HeePco | Reference: chapter list (camera projection, pixels, stepped lighting, edge highlights, Blender models, grass) matches pipeline gaps; toon + outline shader links in description |
| How I made grass better than 99% of games \| Stylized grass 3D pixel art | Dylearn (same series — Unverified) | Unknown (Unverified) | https://www.youtube.com/watch?v=OxsuWDtjuGw | Reference: heterogeneity/accents, stepped framerate, character displacement, hybrid toon, clouds — density without uniform noise (§3.4, §5) |
| 3D Pixel Art in Godot 4.4 (Tutorial) | wabsastudios (from description handle) | ~2025 (566 days before search — Unverified) | https://www.youtube.com/watch?v=gcdYZzAqkJ0 | Reference: credits David Holland subpixel camera; check shader files licence before any use — do not copy blind |

Written companion (preferred over video for studio use):
https://www.davidhol.land/articles/3d-pixel-art-rendering/ — David Holland,
2024-09-24 (Verified date on page extract): depth+normal outlines, texel-snap
camera + screen-space shift, custom Godot 4.3 build caveats. Already cited
in prior research; listed here only as the citable source behind the videos.
Verdict for all video: **Reference** only; no technique adopted from metadata
alone — verify in docs/proof before use.

## 9. What this changes in the build sequence

Insert into prior sequence without expanding scope:
- Step 4 (greybox): apply §1.2 four rules + POI/density gradient; reserve
  Alba plot first; streets oversized for touch.
- Kit spec before houses: §2.1 grid/pivot/master-material/vertex zones +
  §2.2 roof separation, no-coplanar rule, baked contact AO.
- Dressing: §5 scatter baked/cached/chunked with exclusions; §3.4 quiet-frame
  QC line; §3.2 visibility tiers; §3.3 occlusion town-only, measured.
- Systems: §4 flag-only mutations, stage enum, dialogue validator in CI.
- Atmosphere: §6 authored grades + capped camera-following weather; no pack.
- QC/CI: §7 golden views × phase × weather, CI baselines, diff artifacts,
  rendered job separate from headless logic job.

## 10. Unverified / do-not-budget list

- Dialogue Manager v4 Godot 4.6+ / v3 for older — check against Blazium base.
- Draw-call/RAM/particle numbers from secondary guides — rules of thumb only.
- Weather pack features/prices/versions; Streetwright price/piece counts.
- YouTube channel/date details marked Unverified above.
- godot-qa CI byte-stability claim; Dialogic/Yarn maturity claims.
- Bestia/80 Level extracts read via search snippets, not full-text audit.
