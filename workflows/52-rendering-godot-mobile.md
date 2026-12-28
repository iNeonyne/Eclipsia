# 52 — Rendering: Godot/Blazium on Mobile (Android)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Verdict in one page; 2. Renderer feature matrix (what exists where); 3. How a frame is rendered (and where the money goes); 4. Draw calls, instancing, culling, LOD; 5. Lights, shadows, GI; 6. Resolution, AA, dynamic resolution — the first lever; 7. Transparency, particles, overdraw; 8. Textures, shaders, skinning, UI cost; 9. Presets, fallback flavour, capture regression; 10. Renderer bake-off and acceptance gates. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Precedence (audit order 1, 2026-12-28): latest Neonyne direction > canon §36/§32 > master process directive > owner Playbook (BOUNDARIES) > B-pilot (studio 02 §11 / Playbook 39 §19) beats older research-first / blocked-agent-prep sections.**

Researched 2026-12-27, three parallel tracks (Godot renderer/pipeline ·
mobile GPU optimisation · bake-off/profiling/presets), synthesised by one
writer. Direction: Eclipsia is a **3D isometric, pixel-textured, dark-fantasy
action RPG, mobile-only Android** (Neonyne locks 2026-12-27), Blazium
0.9.149 (Godot 4.8 line), 60 FPS design target, POCO X6 Pro current test
device. Canon/master directive win on conflict.

**Labels:** `[Sourced]` official/vendor source cited · `[Proposal]`
Eclipsia recommendation or starting budget, **not measured** ·
`[Verify]` must be confirmed in Blazium 0.9.149 / on device before being
claimed. Nothing in this file is device proof; every Eclipsia performance
number is **NOT RUN** until the bake-off in §10 executes.

**Boundaries — who owns what.** This playbook owns the *renderer pipeline
and frame cost*: renderer choice, draw calls, culling/LOD, resolution/AA,
texture/shader cost, presets/dynamic resolution, profiling, thermal proof.
It does **not** re-own: the look itself (24 shader/lighting, 30 art
direction), general mobile budgets/device matrix (08, 29), engine choice
(11, 28), asset import contract (41), vegetation specifics (45), code
optimisation (40), QA method (27). Where numbers overlap those files,
reconcile in one ticket; do not quote two budgets.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns renderer/frame cost; EF8/EF9 post limits (no DOF/glow blur on actors/telegraphs) and the POCO device leg are costed here, cohesion numbers stay in 04.


## 1. Verdict in one page

- `[Proposal]` **Mobile (Vulkan) primary, Compatibility (GLES3) as an
  equally-tested fallback tier, never Forward+ on Android.** This matches
  24/28/29, but it is a *proposal to test*, not a decision: it becomes a
  decision only when the §10 bake-off passes its pre-registered gates on
  the POCO. The current project setting is `gl_compatibility` [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
  (`project.godot`: `renderer/rendering_method="gl_compatibility"`, also
  `.mobile`) — that build is the control arm, not a mistake.
- `[Sourced]` Godot: Forward+ is desktop; on mobile "supported, but poorly
  optimized. Use Mobile or Compatibility instead." Mobile = Vulkan (via
  RenderingDevice), for newer mobile devices wanting advanced features
  within mobile limits. Compatibility = OpenGL, widest/oldest hardware.
  Cost shape: Compatibility "low base cost, high scaling cost"; Mobile
  "medium base, medium scaling."
  https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
- `[Proposal]` That cost shape is the whole Eclipsia question. A dense iso
  town/combat view (many meshes, lights, shadows, particles) is a
  *scaling-cost* workload, so Mobile may win at worst-view density even if
  Compatibility wins an empty room. Only a worst-view benchmark answers it.
- `[Proposal]` Author the **base look to survive Compatibility** (baked/
  ambient light, depth+height fog, tonemap, glow, alpha-scissor foliage)
  and let Mobile add quality (better shadows, particle trails, SMAA/FXAA,
  debanding, alpha-to-coverage). No gameplay-readability feature may exist
  only in Mobile. Never design around SDFGI/VoxelGI/SSR/SSIL/volumetric
  fog/TAA/FSR — none exist in either mobile renderer (§2).
- `[Sourced]` **Fallback is not a safety net.** Since Godot 4.4, Mobile
  falls back to Compatibility when RenderingDevice is unsupported, but the
  result "may look different," and upstream Android Vulkan→GLES3 fallback
  was historically broken (surface-type mismatch; fix verified upstream
  only recently). `[Verify]` Force Vulkan failure on the POCO and prove
  the fallback boots (§9) before relying on it.
  https://github.com/godotengine/godot/pull/114922
- `[Proposal]` The five levers that will actually decide Eclipsia's frame
  rate, in order: **(1) 3D resolution scale, (2) transparent overdraw,
  (3) shadow-casting lights/casters, (4) draw calls/material variants,
  (5) full-screen post passes.** Optimise in that order; triangle count
  alone is rarely the binding constraint on a tile GPU (§3–§7).

## 2. Renderer feature matrix (what exists where)

`[Sourced]` Godot renderers overview (URL in §1) unless noted. `[Verify]`
every row in Blazium 0.9.149 — public Blazium docs found are the 0.6 line
(Godot 4.3), not the pinned 0.9.149 (Godot 4.8 line), and Godot "stable"
docs may describe post-4.8 changes. https://docs.blazium.app/tutorials/rendering/renderers.html

| Area | Compatibility (GLES3) | Mobile (Vulkan) | Forward+ (not for us) |
|---|---|---|---|
| API | OpenGL ES 3.0 Android | Vulkan 1.0 baseline via RenderingDevice | Same as Mobile |
| Lighting | Forward; **shadowed lights multi-pass, blended in sRGB (less accurate)** | Forward single-pass | Clustered forward |
| Omni/Spot per mesh | 8 + 8 (raisable, costs perf + compile time) | 8 + 8 per mesh, 256 + 256 per view | 512 per cluster |
| Directional lights | 8, shared shadow atlas | 8 | 8 |
| Soft shadows (PCSS) | No | Omni/Spot yes, Directional no | All |
| GI | LightmapGI render only (bake needs RD hardware); ReflectionProbe 2/mesh | LightmapGI full; probes 8/mesh | + VoxelGI, SDFGI, SSIL |
| Post | Fog, tonemap, glow (reduced), adjustments; SSAO simplified (since 4.6) | Fog, tonemap, glow, adjustments, DOF, CompositorEffects; **no SSAO/SSR/SSIL** | Everything incl. volumetric fog, SSR |
| AA / scaling | MSAA 3D (no alpha-to-coverage); bilinear 3D scaling; no FXAA/SMAA/TAA/FSR | MSAA 2D+3D, FXAA, SMAA, alpha-to-coverage; bilinear scaling only | + TAA, FSR 1.0/2.2 |
| Colour/depth | RGBA8 LDR, no HDR/tonemap pass | RGB10A2 medium HDR, 24-bit reverse-Z | RGBA16F, 32-bit reverse-Z |
| Particles | No trails, no SDF collision | Trails + SDF collision | Yes |
| Compute/RenderingDevice | No | Yes (penalty on older devices) | Yes |
| Pipeline precompilation/ubershaders | **No** — legacy warm-up required | Yes (since 4.4) `[Verify]` | Yes |

Traps that bite in practice:

- **SSAO exists in Compatibility but not Mobile** — an SSAO-based look
  built in the current `gl_compatibility` project silently vanishes when
  flipping to Mobile. SSAO cannot be part of the shared look.
- **FSR is Forward+-only.** On Mobile/Compatibility, dynamic resolution
  is bilinear `scaling_3d_scale` only (§6). There is no FSR safety net.
- **Automatic instancing is Forward+-only.** Identical MeshInstance3D +
  same mesh/material do **not** batch into one draw call on Mobile or
  Compatibility. Sharing materials cuts state changes, not draw calls.
  MultiMesh is the portable instancing path (§4).
- **Compatibility shadowed lights change appearance** (sRGB multi-pass):
  retune light energy per renderer; expect the two arms to need separate
  lighting values, captured in per-renderer goldens (§9.5).
- Docs disagree on Compatibility depth (24-bit with vs without reverse-Z).
  `[Verify]` in-engine; don't design around either claim. Iso camera with
  a tight near/far range makes this mostly moot — keep depth range tight.

## 3. How a frame is rendered (and where the money goes)

`[Sourced/Synthesis]` Godot internal rendering architecture:
https://docs.godotengine.org/en/stable/engine_details/architecture/internal_rendering_architecture.html

1. **CPU cull** — frustum culling automatic; visibility-range/HLOD and
   mesh-LOD selection; optional CPU occlusion culling (Embree, low-res
   buffer) if enabled (§4).
2. **Shadow maps** — directional PSSM splits + positional shadow atlas
   (cached; re-rendered when light/occluders change). Every shadow caster
   is drawn again here (§5).
3. **Opaque pass** — sorted by material/shader to cut state changes.
   Forward+ has a depth prepass; **Mobile has none** (for performance),
   so opaque overdraw shades fully — front-to-back discipline and
   occlusion matter more on Mobile.
4. **Sky/background**, then **transparent pass back-to-front** (cannot be
   material-sorted; minimise count and screen coverage).
5. **Post** — glow (multi-level blur), tonemap, adjustments. Screen/
   depth-texture reads and glow **break Vulkan subpasses** on Mobile and
   carry "a notable performance penalty" — data leaves tile memory.
6. **2D/UI canvas** — separate LDR buffer in Mobile; stays at native
   resolution even when 3D scales down. HUD crispness is free; keep it.

**Tile GPUs.** `[Sourced]` Mali (POCO's G615) and Adreno are tile-based
renderers (geometry binned per tile, fragment work in on-chip tile
memory); PowerVR/Apple are true tile-based *deferred* (visibility before
shading). Advice for one family does not transfer wholesale.
https://armkeil.blob.core.windows.net/developer/Files/pdf/graphics-and-multimedia/GDC2017/Achieving-Console-Quality-Games-on-Mobile.pdf
https://docs.qualcomm.com/doc/80-78185-2/topic/overview.html

Consequences `[Proposal]`:

- **Bandwidth is the budget**, not raw ALU. Minimise full-screen passes;
  fuse effects into material shaders (rim, emissive pulse, fake fog tint)
  instead of screen-space passes; keep render targets narrow (Mobile's
  RGB10A2 already halves bandwidth vs RGBA16F — don't undo it with HDR
  output/HDR-2D unless measured necessary).
- **Opaque-first discipline.** Early-Z / Forward Pixel Kill (Mali) / LRZ
  (Adreno) can kill hidden fragment work only if occluders are truly
  opaque: no blending, no `discard`, no alpha-to-coverage. Iso view over
  mostly-opaque architecture is good news — the threats are self-inflicted
  transparent layers (§7).
- **Vertex cost is real on tiled GPUs**: geometry is processed in binning
  and again per tile it touches; tiny triangles waste a 2×2 fragment quad
  each. Dense small props/foliage at iso distance can be vertex/quad
  bound while the town plaza is fragment bound. Profile which one you
  have before optimising (§11).

## 4. Draw calls, instancing, culling, LOD

- `[Sourced]` **MultiMesh**: one draw for thousands of instances, but **no
  per-instance frustum culling** — all-or-none visibility, and one LOD
  level for all instances. Partition by streaming cell.
  https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html
- `[Sourced]` **Occlusion culling**: CPU rasterisation of baked
  `OccluderInstance3D` shapes; occludee must be *fully* occluded; best
  indoors/many small rooms; large open scenes benefit more from LOD/
  visibility ranges; enabling it costs CPU — profile before global use.
  https://docs.godotengine.org/en/4.3/tutorials/3d/occlusion_culling.html
- `[Sourced]` **Automatic mesh LOD**: generated on import (meshoptimizer),
  selected by screen-coverage metric, `lod_bias` per node; also generates
  welded shadow meshes. https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html
- `[Sourced]` **Visibility ranges (HLOD)**: per-`GeometryInstance3D`
  begin/end + margins + fade; one merged far mesh replaces many near
  meshes; combinable with auto LOD.
  https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html

`[Proposal]` Eclipsia rules:

- Repeated props/trees/rocks/fences/shards → **MultiMesh partitioned by
  streaming cell** (chunk size = culling granularity; one MultiMesh for
  the whole map defeats culling and LOD).
- Static unique architecture → merge by material atlas per chunk, balanced
  against culling (one giant merged town mesh is always drawn).
- **Few shared materials/shaders, texture atlases per asset family**
  (architecture kit, props, foliage, characters). Variation via vertex
  colour / instance uniforms, not material duplication. Every material
  feature toggle (normal map, emission, alpha mode…) is a shader variant
  and a pipeline to compile (§8) — keep a small approved archetype set.
- Iso camera = predictable view footprint: lean on streaming-cell
  activation + visibility ranges + HLOD clusters for settlements; occlusion
  culling selectively in interiors/dense streets (43), profiled.
- LOD by **screen size at gameplay camera**, not metres. Props 20 px tall
  don't need bevels. Watch auto-LOD on pixel-textured assets — decimation
  can break crisp silhouettes; hero/character meshes may need LOD off or
  hand-made levels. Strip unused vertex attributes (extra UVs, tangents
  without normal maps) — attribute bandwidth is paid per vertex per tile.
- `[Proposal — starting gate, unmeasured]` Worst view budget is the
  BOUNDARIES authoritative table: **draw calls design ≤120 / target ≤150 / ship-block >300 (BOUNDARIES single source), visible tris ≤250k, primitives ≤750k, p95 ≤16.7 ms @60**
  ("few hundred" superseded 2026-12-28). First POCO capture proves or
  revises it via BOUNDARIES, then enforce as content rule (§10 G10).
  Track `raster/total_draw_calls_in_frame`, objects, primitives in
  Debugger Monitors + Visual Profiler per stage.

## 5. Lights, shadows, GI

- `[Sourced]` Shadowed lights are the expensive ones in all renderers;
  unshadowed are much cheaper. Directional PSSM: an object spanning 4
  splits is drawn 5× total; lower shadow **Max Distance** improves quality
  *and* performance. Omni shadow = cube (6 faces) or dual-paraboloid (2,
  faster, deformed); spot = 1 face, much cheaper. Positional atlas holds
  ~88 shadowed lights at decreasing resolution; overflow loses shadows.
  https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html
- `[Sourced]` On Mobile/Compatibility the only GI is **LightmapGI +
  ReflectionProbes** (+ ambient/sky). LightmapGI: up to 16 bounces, hybrid
  per-light bake modes (Static = fastest), dynamic objects via light
  probes; baking is editor-only and needs RenderingDevice hardware,
  rendering works in Compatibility. Probe `Once` cheap, `Always` expensive.
  https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html

`[Proposal]` Budget: **1 shadowed directional** with a tight ortho box
around the iso view (cascades usually wasted here); positional shadows
only for hero lights, prefer spots over omnis; everything else unshadowed,
baked, emissive-faked, or blob shadows for small props.
`cast_shadow=Off` on small props/particles/grass. Distance-fade lights to
avoid pop at the 8-per-mesh limit; split large ground/architecture meshes
so per-mesh light limits and culling behave. Bake indirect + static
positional lights per area; keep directional dynamic for day/night (24);
probes `Once` at settlements/interiors. Dynamic emissive (shards,
corruption) won't bounce — fake with a few unshadowed lights. Lightmap
UV2 + texel density become asset-pipeline requirements (41); `[Verify]`
LightmapGI bake works in the Blazium editor before committing.

## 6. Resolution, AA, dynamic resolution — the first lever

### 6.1 Device maths

- `[Sourced]` POCO X6 Pro: 2712×1220 AMOLED, up to 120 Hz, Dimensity
  8300-Ultra, Mali-G615. https://www.mi.com/my/product/poco-x6-pro/specs/
- `[Proposal — arithmetic]` Native = **3.31 MPix/frame** (~60% more than
  1080p, ~4.3× 720p) ≈ 198 MPix/s at 60 FPS before overdraw, shadows,
  glow or UI. The panel resolution, not the GPU tier, makes native
  expensive. 3D scale is per-axis, so pixels fall with the square:
  0.85 → 2.39 MPix · 0.75 → 1.86 · 0.67 → 1.48 · 0.50 → 0.83.
- `[Proposal]` **Native resolution is the Ultra preset, not the default.**
  Design the 60 FPS default around scale **0.67–0.85**; pixel textures
  upscale forgivingly if filtering is deliberate (§6.4), and UI stays
  native-res regardless. A slightly soft 3D view under a sharp HUD reads
  far better than the reverse.

### 6.2 Scaling in Godot

- `[Sourced]` Resolution scaling renders 3D below native, 2D/UI native;
  adjustable at runtime via Viewport `scaling_3d_scale`; bilinear in all
  renderers, **FSR 1.0/2.2 Forward+-only**. Negative mipmap bias is
  auto-applied below 1.0 in Forward+/Mobile, not Compatibility — texture
  sharpness at 0.67 will differ between arms; judge screenshots.
  https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html
- `[Sourced]` Diagnostic: if scale 0.5 doesn't help, the bottleneck is
  elsewhere (draw calls/CPU/effects). Same source. Use this A/B first,
  before optimising anything (§11).

### 6.3 Anti-aliasing

- `[Sourced]` MSAA 3D in all renderers (alpha-to-coverage Mobile/Forward+
  only); FXAA/SMAA Mobile+Forward+; TAA Forward+ only. MSAA smooths
  geometry edges without blur, cost rises significantly 2×→4×→8×; FXAA
  cheapest but blurry; SMAA slightly slower, less blur.
  https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
- `[Sourced]` Qualcomm/Arm: MSAA is efficient in tile memory on
  Adreno/Mali; 2× likely near-free, but it grows tile footprint and can
  increase bin count — cheap ≠ free. 8× at ~446 ppi is waste.
  https://docs.qualcomm.com/doc/80-78185-2/topic/overview.html
- `[Proposal — pixel-art specific]` **MSAA 2× is the default candidate**:
  it cleans model silhouettes (roof lines, stairs) without blurring pixel
  texels. FXAA blurs deliberate pixel edges — likely wrong as default.
  SMAA is the fallback if MSAA proves costly at a given scale. No AA at
  reduced scale may pass on this panel but shimmers in motion — judge in
  motion, never from stills. Cutout edges need alpha-to-coverage (Mobile)
  to benefit from MSAA; Compatibility cutouts stay hard-edged.
- `[Proposal]` Test matrix on POCO + one Adreno device: (a) 1.0 no AA ·
  (b) 0.85 + MSAA 2× · (c) 0.75 + MSAA 2× · (d) 0.75 + MSAA 4× ·
  (e) 0.75 + SMAA · (f) Compatibility 0.75 + MSAA 2×. Pick by sustained
  frame time + motion shimmer.

### 6.4 Dynamic resolution controller

`[Proposal]` Implement and tune; fixed-scale presets may honestly beat it
if pumping is visible on pixel edges — prototype both, decide from device
video.

1. Drive from smoothed GPU/frame time (EMA ~30 frames, percentile of
   window), not raw FPS (VSync-quantised, hides headroom).
2. Target p95 ≤ 15.5 ms (headroom under 16.7). Steps of 0.03–0.05,
   quantised ladder (0.50/0.58/0.67/0.75/0.85/1.00), max one step per
   0.5 s, hysteresis: lower after 0.5 s over budget, raise only after 3 s
   comfortably under. Faster down than up.
3. Ignore single spikes (loading, pipeline compile). Freeze in menus,
   cutscenes, screenshot capture. Log every change; show scale in debug
   overlay.
4. Never let DRS mask a CPU/draw-call bottleneck: if drops don't recover
   frame time, stop dropping and log it.
5. Couple to thermal state where available (§9): resolution first, then
   particle density, shadow quality, LOD bias/view distance. Small
   granular steps, sequential, user opt-out — Android ADPF guidance
   `[Sourced]` https://developer.android.com/games/optimize/adpf/best-practices-adpf

### 6.5 Pixel-texture filtering doctrine

`[Proposal]` Decide per texture class and test at scale 0.67: nearest
preserves crunch but shimmers at non-integer scales; linear+mipmaps is
stable but soft. This single art decision drives mip/aniso/AA/DRS choices
throughout — lock it with 04/24 before the bake-off, then capture both
renderers (§9.5).

## 7. Transparency, particles, overdraw

- `[Sourced]` Transparency cost order: Disabled (fastest) < Alpha
  Scissor/Hash (opaque-style, casts shadows, no sorting issues) < Depth
  Pre-Pass < Alpha Blend (slowest, no shadow casting, sorting artifacts).
  Transparent objects render back-to-front, cannot be material-sorted —
  use as few as possible.
  https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- `[Sourced]` Vendor tension: Arm/Imagination warn `discard`/alpha-test
  breaks FPK/HSR occlusion (PowerVR even prefers blending over discard);
  Godot guidance still ranks scissor above blend. Reconcile for
  Mali-primary/Adreno-secondary `[Proposal]`:
  - **Opaque modelled silhouettes by default** (roofs, crates, rocks,
    characters). Geometry is cheap; transparency is not.
  - **Alpha scissor** for foliage/fences/banners/shards with hard pixel
    edges — preserves depth write, shadows, sorting sanity. **Trim cutout
    quads tightly to the silhouette**; minimal transparent texels inside
    the quad matters more than the scissor-vs-blend debate.
  - **Alpha blend only where partial transparency is the effect** (VFX,
    water, ghosting, UI). Cap overlapping layers. Additive still costs
    fill/bandwidth at large coverage — "additive is cheap" is false here.
  - Alpha hash: prototype for hair/foliage transitions; check dither
    against the pixel look at low render scale. Alpha-to-coverage
    selectively (Mobile+MSAA), not globally (disqualifies FPK).
  - Never leave `discard` in a general shader "just in case" — its mere
    presence can impose alpha-test cost on some GPUs.
- `[Proposal]` **Budget transparent screen coverage, not particle count.**
  Particle cost ≈ coverage × layers × shader cost; a few large soft smoke
  cards near camera out-cost hundreds of sparks. Rules: unshaded, no
  shadow casting, tight `visibility_aabb`, visibility-range cutoff on
  ambient effects, pooled emitters (no per-hit instantiation), fewer
  richer flipbooks over many plain ones, shrink/fade near camera, no
  full-screen flash quads. Sort-order bugs: `sorting_offset`/render
  priority deliberately, tested in both renderers. Trails/SDF collision
  are Mobile-only — shard trails need a Compatibility fallback (ribbon/
  stretched billboard/CPU particles).
- `[Proposal — starting gates, unmeasured]` Worst combat view: opaque
  overdraw ≲1.5× average, total ≲2.5×, no large region >~4×; transparent
  VFX coverage ≲30–40% of screen at ≤2 layers average. Measure with
  overdraw debug view + device capture, then set real gates.

## 8. Textures, shaders, skinning, UI cost

### 8.1 Texture compression and filtering

- `[Sourced]` ASTC is the preferred primary format on modern Android,
  ETC2 the fallback; Godot importer `compress/high_quality=true` → ASTC
  on mobile, `false` → ETC2. `[Verify]` which ASTC block size Blazium
  emits and whether both variants can ship (Play texture targeting).
  https://developer.android.com/games/optimize/textures
  https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html
- `[Proposal — pixel-art warning]` Block compression smears hard pixel
  edges and bleeds across boundaries, especially with alpha. Don't
  blanket-compress: **lossless** for small hero sprites/UI/icons whose
  pixels are individually authored; **ASTC** for large environment/ground/
  roof textures where bandwidth savings are real. Test ETC2 alpha cutouts
  specifically (punchthrough + block artifacts on foliage edges).
- `[Sourced]` Mipmaps +33% memory but cut bandwidth/cache misses/flicker.
  Bilinear is the balance point; trilinear costs significantly more;
  bilinear + 2× aniso often beats trilinear + 1×; aniso >2× is critical-
  assets-only. Filtering can be up to half of GPU energy.
  https://developer.android.com/games/optimize/textures
- `[Proposal]` Iso ground is the grazing-angle case aniso helps — but
  nearest pixel textures fight trilinear/aniso. Per family: pixel-crisp
  (nearest + mipmaps, aniso off/2× max) vs smooth (bilinear/trilinear +
  aniso 2×). No global high aniso "for quality." Generated mips average
  pixels to mud at distance — test mip filtering, consider limiting mip
  levels on hero textures. Atlas + mipmaps = bleeding: pad cells to
  survive the mip level actually sampled at gameplay distance.

### 8.2 Shaders and pipeline compilation

- `[Sourced]` Each shader spawns many pipelines; since Godot 4.4,
  Forward+/Mobile use ubershaders + load-time pipeline precompilation to
  kill first-draw stutter. **Compatibility gets neither** — legacy
  warm-up required: display every material/shader/particle in frustum
  ≥1 frame during loading. `[Verify]` ubershader behaviour in 0.9.149.
  https://docs.godotengine.org/en/latest/tutorials/rendering/jitter_stutter.html
- `[Proposal]` Build a loading-screen warm-up scene exercising every
  material variant, particle system and light/shadow combination per
  area — mandatory for Compatibility, cheap insurance on Mobile. Audit
  pipeline count; test cold-cache first run (cleared app data), not warm
  editor runs. First-encounter stutter in combat is a feel-killer.
- `[Proposal]` Shader cost levers in Godot's language (limited explicit
  precision control): fewer texture samples/fragment, avoid per-pixel
  `pow`/transcendentals (precompute in textures/vertex stage), move work
  to vertex shader where interpolation is acceptable, unshaded VFX.
  Uniform branches cheap; divergent per-fragment branches with texture
  fetches expensive — prefer `step`/`mix` for short selects, never branch
  around sampling with implicit derivatives. `[Verify]` generated-shader
  precision on Mali vs Adreno.

### 8.3 Skinning/animation

`[Proposal]` (no official Godot bone budget found — measure): cap
influences/vertex (2 common mobile target; 4 hero only if camera ever
gets close — iso likely doesn't); lean rigs (tens of bones, no finger/
face bones at iso distance); secondary motion via shader displacement or
few bones, not simulated chains; animation LOD (distant NPCs reduced/
frozen, skeleton updates culled off-view); skinned meshes pay again in
shadow pass — another reason to limit casters. `[Verify]` GPU vs CPU
skinning and bone limits per renderer in Blazium. (Rig contract: 05.)

### 8.4 2D/UI canvas

- `[Sourced]` 2D batching in all renderers; breaks on texture/material/
  primitive changes, respects painter's order.
- `[Proposal]` Atlas icons/fonts, group same-texture controls, avoid
  stacked full-screen transparent overlays over the 3D view (fill rate),
  no per-frame `queue_redraw`/layout thrash in HUD, keep UI out of glow
  unless intended. UI native-res under scaled 3D is a feature — protect it.

## 9. Presets, fallback flavour, capture regression

### 9.1 Preset ladder `[Proposal — starting values, tune from bake-off]`

| Knob | Low | Medium (default target) | High | Ultra |
|---|---|---|---|---|
| 3D scale | 0.50 | 0.67 | 0.85 | 1.00 |
| Dynamic resolution | On 0.45–0.60 | On 0.60–0.80 | On 0.75–0.95 | Off/fixed |
| MSAA 3D | Off | 2× | 2×–4× | 4× |
| Screen-space AA | Off | SMAA (Mobile only) | SMAA | SMAA |
| Directional shadow | Low res/short | Medium | High | High |
| Shadow-casting lights | 1 | 1–2 | 2–3 | 3+ |
| Glow | Off/cheap | On | On | On |
| Particle density | 50% | 75% | 100% | 100% |
| LOD/visibility | Short | Medium | Long | Long |
| FPS cap | 60 (30 option) | 60 | 60 | 60 (120 experimental, off default) |

Glow note `[Proposal]`: crystal glow is Eclipsia's signature but breaks
Mobile subpasses — keep it, few levels, threshold-driven so only
emissives bloom; measure glow on/off frame cost on POCO. Depth/height fog
hides streaming/LOD transitions and works everywhere — use it.

### 9.2 Settings architecture `[Proposal]`

- One `GraphicsSettings` resource/autoload = single source of truth;
  presets are named value bundles; touching any knob → "Custom". Persist
  versioned `user://settings.cfg`.
- Split **runtime-applicable** knobs (viewport scale/MSAA/screen AA, glow/
  fog, shadow toggles, particle ratios, `Engine.max_fps`) from
  **restart-required** (renderer choice). Label restart honestly, offer
  "Restart now".
- Renderer-aware UI: hide/disable knobs the current renderer can't do
  (no SMAA row in Compatibility, no SSAO row in Mobile) — never silent
  no-ops.
- First-boot auto-detect from a 10 s worst-view micro-benchmark (or
  device-tier table fallback); never auto-*raise* mid-session, only lower
  for thermals.
- `[Sourced]` Project settings can be overridden per feature tag, queried
  via `OS.has_feature(...)`. Use for build-flavour defaults, not
  per-device logic. https://docs.godotengine.org/en/latest/tutorials/export/feature_tags.html

### 9.3 Fallback flavour strategy `[Proposal, in preference order]`

1. **Single APK, Mobile primary, engine fallback enabled** — requires
   forced-failure test passing (§10 G5), designed Compatibility look,
   renderer-adaptive settings UI, telemetry segmented by actual
   renderer+driver+GPU.
2. **+ in-settings renderer toggle** (restart-required) for buggy-but-
   initialising Vulkan drivers — the failure engine fallback can't catch.
   `[Verify]` override mechanism in Blazium.
3. **Two flavours** (separate export presets/APKs) only if (1) proves
   broken or store targeting forces it. Double QA matrix forever.
- Boot-marker safety net: write "boot started, renderer=X" early, clear
  after main menu + 10 s stable; stale marker next launch → offer/force
  Compatibility. GDScript runs after renderer init, so init crashes are
  only detectable next launch — exactly what the marker does.
- Maintain a GPU/driver denylist *process* from telemetry/tester reports;
  empty list at launch is fine.

### 9.4 Frame pacing and refresh rate

- `[Sourced]` Android 15 defaults games to 60 Hz; higher rates must be
  explicitly requested and may be overridden for battery/thermal.
  Requesting an unsustainable rate wastes power/heat.
  https://developer.android.com/games/optimize/display-refresh-rate-change
- `[Sourced]` `Engine.max_fps` caps rate (power/heat/battery); VSync
  takes precedence over the cap. Mobile supports adaptive/mailbox VSync;
  Compatibility doesn't. https://docs.godotengine.org/en/4.4/classes/class_engine.html
- `[Proposal]` **Default 60 FPS cap, VSync on.** 90/120 opt-in only if
  sustained testing proves it at reduced scale; stable 60 beats 90↔60
  oscillation; 90 on a 120 Hz panel judders without correct pacing (60/120
  divide cleanly). Decouple simulation from render rate. Menus/pause:
  cap low or stop rendering 3D behind full-screen UI — pure heat otherwise.
- `[Verify]` How Blazium requests refresh rate on Android (Frame Rate API/
  Swappy setting presence + default) — without it a "120 FPS" toggle may
  do nothing. A/B frame pacing in the bake-off; pacing bugs masquerade as
  renderer slowness. Measure present-to-present histograms, not avg FPS.

### 9.5 Capture / screenshot regression

`[Proposal]` Fixed hero poses (plaza, combat, interior, night/lamps, UI)
× renderer × preset; deterministic seed, frozen animation, DRS frozen at
preset scale, fixed viewport. Compare against **per-renderer goldens**
(never cross-renderer pixel equality — colour precision, AA, mipmap bias
legitimately differ). Metrics: % pixels beyond threshold + perceptual
score + human review of flagged diffs. Internal real-renderer captures
mandatory for visual work, sent to Neonyne only on ask (standing rule).
Golden shifts require explicit accept-and-rebaseline in the digest.
`[Verify]` capture API (`RenderingServer.frame_post_draw` →
`get_viewport().get_texture().get_image()`) in Blazium export.

## 10. Renderer bake-off and acceptance gates

### 10.1 Protocol `[Proposal]`

**Arms** (same content, same commit, same assets): A Compatibility
(current baseline) · B Mobile (proposed primary) · C Mobile with fallback
forced (proves §9.3, not benchmarked). Forward+ excluded (§1).

**Two modes, never mixed:** *iso-feature* (identical settings both arms →
"which is faster for the same picture?") and *iso-quality* (each tuned to
its best 60 FPS picture → "which picture do we ship?"). Record both.

**Controls:** same APK content hash except renderer; same device/OS build;
battery ≥80% start; airplane mode; fixed brightness, auto-brightness off;
Game Turbo state recorded and held constant; case off; ambient temp
noted; device cooled to defined start state between runs. Record the
*actual* renderer/driver at runtime, not the project setting. `[Verify]`
`RenderingServer.get_current_rendering_method()` /
`get_current_rendering_driver_name()` in Blazium.

**Runs per arm:** cold (fresh install/cleared data — shader/pipeline
stutter) · ≥5 warm repeats, discard run 1, median-of-runs · 30-min soak
(the only run that speaks to sustained 60 FPS).

**Metrics — frame times, not average FPS** (average FPS as headline is
banned; it hides jank): p50/p90/p95/p99/max, % frames >16.7/>25/>50 ms,
1%/0.1% lows in ms. `[Sourced]` Android vitals: slow frames >16 ms,
frozen >700 ms; "slow sessions" >25% frames missing target.
https://developer.android.com/google/play/vitals/render
Also: draw calls, primitives, objects/frame, VRAM, pipeline compilations
during gameplay, RAM PSS, battery Δ, thermal timeline, screenshot set,
feature-parity checklist (what silently disappeared per renderer).

**Decision rule — pre-register before seeing results** `[Proposal]`:
Mobile becomes primary only if at iso-quality (a) soak p95 ≤16.7 ms,
(b) cold run has no frame >100 ms after loading, (c) no identity feature
missing (crystal glow, shadow readability), (d) fallback arm C boots and
is playable. If Mobile wins warm but loses the soak, Compatibility stays
primary and Mobile becomes the "High" flavour.

### 10.2 Benchmark scene — worst view, not average view `[Proposal]`

One versioned route (`bench_worst_view`) + two supporting scenes, built
from real Chapter 1 content at final density (a synthetic cube field
proves nothing):

1. **Worst-view plaza (primary):** densest iso view producible — max
   buildings/props/trees in frustum, longest street sightline (most depth
   layers/overdraw), stalls, banners, lamps on, NPC crowd at design max,
   Elyra + shards, scripted combat burst at fixed timestamp. Camera:
   slow pan + push-in spline, 60 s loop, no input, deterministic seed,
   fixed time-of-day.
2. **Combat stress:** max enemies + all three shard forms' skills/
   ultimate in sequence — VFX/particle/transparency worst case.
3. **Traversal/streaming:** fastest legitimate movement across chunk
   boundaries — hitches, pipeline compiles, texture uploads.
Plus cold-start capture: install → first controllable frame → first combat.

Freeze content hash per bake-off; any content change re-baselines. Log
route phase markers into the CSV so spikes attribute ("t=23.4 s, ultimate
cast"). The benchmark is a budget-enforcement tool: content that breaks
the gate doesn't merge until optimised or the budget is consciously
renegotiated.

### 10.3 Gates `[Proposal — ratify thresholds before bake-off]`

Every gate reports PASS / FAIL / NOT RUN / BLOCKED with evidence (CSV,
trace, screenshots). NOT RUN is honest, never silently upgraded. All
gates currently **NOT RUN**.

| # | Gate | PASS criterion (POCO X6 Pro, release export) |
|---|---|---|
| G1 | Worst-view sustained | Soak last-5-min p95 ≤16.7 ms, p99 ≤25 ms, frames >50 ms <0.1% |
| G2 | Combat burst | p95 ≤16.7 ms; no frame >100 ms outside loading |
| G3 | Cold start | First controllable frame ≤ agreed budget; zero >100 ms hitches in first combat |
| G4 | Dynamic resolution | Holds G1 within preset bounds; >2 direction changes/min = FAIL |
| G5 | Fallback | Forced Vulkan failure → boots Compatibility, playable, UI correct, screenshots captured |
| G6 | Visual parity | Per-renderer goldens accepted; no identity feature missing either arm |
| G7 | Thermal | 30-min soak ends below THERMAL_STATUS_SEVERE; last-5-min p95 degradation ≤15% vs first-5-min |
| G8 | Battery | Drain ≤ agreed %/hour at Medium (set from first soak, then frozen) |
| G9 | Memory | PSS + VRAM in budget, no growth trend across soak |
| G10 | Budgets | Draw calls / primitives / overdraw at worst view within BOUNDARIES authoritative table (≤120/>150/>300 draws, ≤750k primitives), revised only by bake-off evidence recorded in BOUNDARIES |

## 11. Profiling stack and diagnostic logic

### 11.1 In Godot/Blazium

- `[Sourced]` **Visual Profiler**: CPU+GPU rendering time by category, all
  renderers; rendering CPU only (scripting/physics → standard Profiler);
  results vary heavily with viewport resolution — identical size for
  comparisons. https://docs.godotengine.org/en/4.3/tutorials/scripting/debug/debugger_panel.html
- `[Sourced]` **Performance monitors**: `TIME_PROCESS`,
  `RENDER_TOTAL_OBJECTS/PRIMITIVES/DRAW_CALLS_IN_FRAME` (excludes culled),
  video/texture/buffer memory, `PIPELINE_COMPILATIONS_*`. Caveats: some
  return 0 in release, some lag ~1 s; `TIME_FPS` updates 1×/s — too
  coarse for jank. https://docs.godotengine.org/en/4.4/classes/class_performance.html
- `[Proposal]` **In-game benchmark recorder** (the workhorse): debug-only
  autoload armed by launch flag/preset; per-frame timestamp, frame ms
  (own delta timing), draw calls, primitives, objects, VRAM, scale/
  preset, thermal status if exposed; buffered CSV/JSON to `user://bench/`,
  flushed at route end so I/O doesn't pollute the trace. This — not the
  editor profiler — produces bake-off/gate numbers, because it runs in the
  release export on the real device. Profiler runs are for attribution,
  never headline numbers (profiling itself costs).

### 11.2 Android/vendor tools (POCO = Mali)

| Tool | POCO? | Use |
|---|---|---|
| Android GPU Inspector (AGI) | If device supported `[Verify]` | System profile (CPU/GPU/memory/battery) + single-frame Vulkan profile. Needs debuggable app, Android 11+, validation layers for Vulkan; GLES via ANGLE. https://developer.android.com/agi/start |
| Perfetto | Yes | Long traces: CPU scheduling, SurfaceFlinger timeline, `gpu.counters`/`gpu.renderstages` (vendor-suffixed, e.g. `.mali`). https://perfetto.dev/docs/data-sources/gpu |
| Arm Streamline / Performance Advisor | **Yes — primary Mali tool** | FPS attainment, overdraw/pixel, draw calls, primitives, shader cycles, vertex vs fragment queues, bandwidth read/write. https://developer.arm.com/dev2/tools-and-software/performance-advisor |
| Snapdragon Profiler | No (Adreno only) | Future Snapdragon test device. |
| Samsung GPUWatch | No (Galaxy only) | Samsung test devices only. |

`[Proposal]` Escalation order: in-game recorder (every run) → Visual
Profiler (category) → AGI system/Perfetto (overlap, pacing) → AGI frame/
Arm Performance Advisor (which pass/draw/shader) → vendor tools when those
devices enter the matrix. Test matrix minimum: POCO (Mali) + one Adreno +
one low-end Compatibility device, cold and after 20 min.

### 11.3 Diagnostic logic `[Proposal]`

- Draw calls high + GPU time low → CPU/submission bound (batch, MultiMesh,
  merge statics, fewer materials).
- Primitives high → vertex/tiler bound (LOD, culling, simpler proxies).
- GPU time falls when scale drops → fragment/bandwidth bound (overdraw,
  post passes, texture reads).
- GPU time *doesn't* fall at scale 0.5 → bottleneck elsewhere `[Sourced]`
  (§6.2). Stop lowering resolution; fix the real cause.
- Spikes only on first encounter → pipeline compilation (§8.2 warm-up).
- Minute-2 fast, minute-25 slow → thermal (§12), not content.

## 12. Thermal and battery — design for minute 20

- `[Sourced]` Android Thermal API: `getThermalHeadroom()` forecasts
  throttling (0.0 none → 1.0 severe); monitor and shed load *before* the
  device throttles — once overheated, workload must drop below sustainable
  to dissipate. https://developer.android.com/games/optimize/adpf/thermal
- `[Proposal]` Acceptance is a **20–30 min sustained session**, not a cold
  benchmark. A build holding 60 cold and collapsing to 40 hot has failed.
  Leave headroom: target ~12–13 ms GPU time in the worst scene at default
  settings, not 16.6, so clock reduction doesn't immediately break pacing.
- `[Proposal]` Soak protocol per arm/preset: start ≥90% battery,
  **unplugged** (charging adds heat, invalidates both), airplane mode,
  fixed brightness, case off, ambient noted, pre-cooled. Loop worst-view +
  combat 30 min. Per-minute: frame p50/p95, DRS scale, thermal status/
  headroom if exposed `[Verify — likely needs Android plugin/GDExtension;
  until then adb dumpsys between runs, labelled as such]`, battery %.
  Report **first-5-min vs last-5-min p95** — the delta is the thermal story.
- `[Proposal]` Thermal ladder in-game (when API wired): headroom rising →
  DRS ceiling down → particle density/glow down → offer 30 FPS cap with
  clean pacing rather than unstable 45. Never fight the governor at
  SEVERE. Until wired: NOT RUN, presets simply conservative enough to
  survive unaided. Battery evidence: %/hour + mAh from `dumpsys battery`
  deltas, cross-checked with Perfetto power tracks; Battery Historian is
  legacy/secondary.

## 13. Failure modes (seen in sources / project history)

- Flipping renderer late and re-lighting everything (Compatibility sRGB
  shadow blending, glow differences, mipmap bias) — decide via bake-off
  before mass content, per 24/28.
- Designing the look around SSAO/FXAA/trails, then discovering the other
  renderer doesn't have them (§2 traps).
- Trusting auto-fallback without a forced-failure test (§9.3).
- Native-resolution default on a 3.31 MPix panel; thermal collapse at
  minute 20 (§6.1, §12).
- Transparent foliage/water/VFX layers stacking into full-screen overdraw;
  untrimmed cutout quads (§7).
- Unique material per prop → draw-call + pipeline-variant explosion (§4).
- One MultiMesh/merged mesh for the whole map → culling/LOD defeated (§4).
- Blanket ASTC on pixel hero textures; atlas mip bleeding (§8.1).
- Cold-cache shader stutter in first combat; warm editor runs hiding it (§8.2).
- Average-FPS reporting hiding jank; profiler numbers quoted as gate
  numbers (§10.1, §11.1).
- DRS masking a CPU bottleneck; DRS pumping on pixel edges (§6.4).
- 120 FPS toggle that does nothing (refresh-rate request missing) or
  cooks the phone (§9.4).
- Glow/DOF/screen-texture stack breaking subpasses every frame (§3).

## 14. Implementation order (tickets) `[Proposal]`

1. **Renderer parity spike**: Mobile + Compatibility export/run on POCO;
   actual method/driver at runtime; FSR list under Mobile; ubershader
   monitors; SSAO/PCSS/trails presence; LightmapGI bake; glow difference.
   Closes the `[Verify]` list (§15) or files fork bugs.
2. **Benchmark recorder + worst-view route** (§10.2, §11.1) in release
   export; CSV schema frozen.
3. **Bake-off** (§10.1) with pre-registered decision rule; ratify preset
   ladder (§9.1) and budget caps (G10) from data.
4. **GraphicsSettings + preset UI** (§9.2), renderer-aware, persisted.
5. **Dynamic resolution controller** (§6.4) + debug overlay.
6. **Warm-up scene** (§8.2) per area; cold-start gate G3.
7. **Fallback proof** (§9.3): forced failure, boot marker, settings toggle.
8. **Capture regression** (§9.5) per-renderer goldens in verify pipeline (40).
9. **Thermal/battery soak** (§12) as milestone gate; ADPF/thermal plugin
   decision.
10. **Content budgets enforced**: draw calls/overdraw/material archetypes
    checked in asset validation (41) against G10 caps.

## 15. Open decisions and VERIFY list (all NOT RUN)

Decisions for Neonyne/studio:

1. Minimum-device floor: if Compatibility must run well on genuinely old
   phones, budgets tighten vs "rare fallback."
2. Is 90/120 FPS a marketed feature or a settings extra? Decides whether
   sustained high-refresh is a release gate.
3. Pixel-texture filtering doctrine (nearest everywhere vs mixed) — drives
   mip/aniso/AA/DRS (§6.5).
4. Battery %/hour budget at Medium (set after first soak, then frozen).

Verify in Blazium 0.9.149 / on POCO:

1. FSR availability under Mobile; Swappy frame-pacing setting/default;
   ubershader + pipeline precompilation; renderer/driver API names.
2. Forced Vulkan-init failure → Compatibility actually boots.
3. AGI + Arm Performance Advisor capture on POCO X6 Pro / Mali-G615.
4. Thermal API exposure path and headroom values on HyperOS.
5. ASTC block size emitted; ETC2/ASTC dual-variant shipping.
6. Screenshot capture API + deterministic freeze in export.
7. Refresh-rate requesting behaviour (Frame Rate API).
8. Depth/reverse-Z behaviour at iso far distances; generated-shader
   precision Mali vs Adreno; skinning path and bone limits.
9. Reconcile budgets/presets with 08/24/27/28/29/40 before ratifying
   §9.1/§10.3 — one budget, one owner.

## 16. QC checklist (per rendering change)

- [ ] Playbook route named in ticket (52 + 24 look / 08 budgets / 41 assets).
- [ ] Change measured on device, release export, worst view — not editor,
      not empty scene, not average FPS.
- [ ] Frame-time percentiles + draw calls/primitives/overdraw recorded;
      cold and warm; soak if preset/renderer touched.
- [ ] Both renderers captured (per-renderer goldens); parity checklist
      reviewed for silent feature loss.
- [ ] Scale/AA/DRS state logged; DRS oscillation checked.
- [ ] Pipeline compilations during gameplay = 0 after loading (warm-up).
- [ ] Thermal/battery impact stated; NOT RUN named honestly.
- [ ] Independent QC (maker ≠ checker); digest reports PASS/FAIL/NOT RUN.

## 17. Trick stack — adoption rules (2026-12-28) `[Proposal]`

One source, many densities: quality master (≤100k hero) → dialogue
close-up → gameplay iso → far/HLOD → impostor. Never duplicate identity;
LOD swap on same rig/materials where possible (41 §5.7 shares).
- **LOD/HLOD:** visibility ranges + margins, fade OFF (transparent
  transition costs); each level ~½–¼ tris; distant clusters merge to one
  proxy mesh, then backdrop/impostor card (102), then fog/hidden.
  Auto-instancing is Forward+-only — never rely on it (Mobile/Compat).
- **Instancing:** MultiMesh per chunk × per LOD (one whole-level
  MultiMesh = no per-instance LOD/culling); instance colour for variants.
- **Atlas/trim/vertex colour:** shared atlas + trim sheets (54) so kits
  share 1–2 materials; palette-atlas UV points + vertex colours for
  variation/AO/wind masks, zero extra textures; channel-pack masks.
- **Baked depth:** AO/contact into albedo or vertex colour (24/54);
  blob/fake shadows + fake glow halos before dynamic lights/bloom.
- **Occlusion:** roof/wall fade for player (43) + occluder/distance
  culling for town; transparent objects few, split small alpha surfaces.
- **Pooling/streaming:** pool shards/VFX/enemies/projectiles (118);
  chunk + threaded load, spatial tick staggering (115/117/21); never
  synchronous chunk load, never move occluders at runtime.
- **Shader masks:** one material, mask channels drive damage/corruption/
  sanctuary/dissolve (15/24) instead of duplicate meshes/materials.
- **Modular kits:** shared parts + variants (69), merge static same-
  material geometry per chunk; collision/nav stay separate proxies.
Gates TRK1–TRK3 NOT RUN: town worst-view draw-call/primitive audit,
Elyra dialogue↔gameplay swap capture, device FPS town+Elyra+enemies.
Sources: Godot optimizing-3D docs; slicker.me mobile guide; forest
MultiMesh/LOD guide (URLs in studio/TRICKS-ADOPTION-2026-12-28.md).

## Sources

Official/vendor, accessed 2026-12-27. Godot "stable" docs may describe
post-4.8 behaviour; Blazium public docs are the 0.6 line — verify in
0.9.149 (§15).

- https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
- https://docs.godotengine.org/en/stable/engine_details/architecture/internal_rendering_architecture.html
- https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html
- https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html
- https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html
- https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html
- https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html
- https://docs.godotengine.org/en/4.3/tutorials/3d/occlusion_culling.html
- https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html
- https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
- https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html
- https://docs.godotengine.org/en/4.4/classes/class_performance.html
- https://docs.godotengine.org/en/4.4/classes/class_engine.html
- https://docs.godotengine.org/en/4.3/tutorials/scripting/debug/debugger_panel.html
- https://docs.godotengine.org/en/latest/tutorials/rendering/jitter_stutter.html
- https://docs.godotengine.org/en/latest/tutorials/export/feature_tags.html
- https://docs.blazium.app/tutorials/rendering/renderers.html
- https://github.com/godotengine/godot/pull/114922
- https://developer.android.com/games/optimize/textures
- https://developer.android.com/games/optimize/adpf/best-practices-adpf
- https://developer.android.com/games/optimize/adpf/thermal
- https://developer.android.com/games/optimize/display-refresh-rate-change
- https://developer.android.com/google/play/vitals/render
- https://developer.android.com/topic/performance/issues/slow-session
- https://developer.android.com/agi/start
- https://perfetto.dev/docs/data-sources/gpu
- https://developer.arm.com/dev2/tools-and-software/performance-advisor
- https://docs.qualcomm.com/doc/80-78185-2/topic/overview.html
- https://armkeil.blob.core.windows.net/developer/Files/pdf/graphics-and-multimedia/GDC2017/Achieving-Console-Quality-Games-on-Mobile.pdf
- https://docs.imgtec.com/starter-guides/powervr-architecture/html/topics/rules/do-not-use-discard.html
- https://www.mi.com/my/product/poco-x6-pro/specs/
