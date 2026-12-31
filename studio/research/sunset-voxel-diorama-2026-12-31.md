# Sunset voxel diorama — research, tricks, free tools, pipeline options (2026-12-31)

Owner: research Sunset style more, incl. tricks, free tools, water +
lighting. Base SHA `4651c8f0`. Feel reference only, own implementation,
no copied scene/geometry/brand/assets. Money excluded (free/open/ours),
no hand-drawn (parametric seed/params, variants easy), QC current bar
85 visual + 85 style to lock/show, candidate ≠ done.
Chapter 1 NOT READY · Slice NOT PASSED · final art 0 · POCO NOT RUN.

Known FAILs designing against: house 70/64 (sunset palette collapse,
flat sky/ground, smooth low-poly not voxel, 1,235 draws), tree 69/66
(faceted ball clusters, root disc, hard rectangular pools, sunset wash,
slab horizon). Validator PASS ≠ look PASS.

## Verdict in one line

Adopt the HD-2D *system* (shared light, pixel-density 3D set, per-map
preset) + voxel grammar (Townscaper/Crossy/Touryst) + fake-first
post/water/lighting on Mali; real glow/DOF/screen-reflection only as
measured A/B toggles behind POCO proof.

## Similar games — adopt / adapt / reject

| Game | Technique | Decision for Eclipsia |
|---|---|---|
| Octopath / Live A Live | Billboard sprites lit + shadow in real 3D set; pixel textures matching sprite density; narrow FOV, tiered back-raised maps, buildings shrunk; per-map post (DOF/bloom/vignette/grade); sprite brightness floor | **Adopt system, fake post.** Sprite3D shaded, alpha-scissor (blend casts no shadow), foot pivot, ellipse blob always. Env 64px/m vs sprite 80px/m. FOV 28–35°, pitch ~38°. Per-map preset JSON. |
| Eastward | Assets split roof/wall/trim, rebuilt 3D, hand bump per asset, plum/teal shadows, fog/sunbeams | **Adapt, reject hand cost.** Split layers = generator contract; normal/bump derived from geometry + procedural height; shadows plum/teal never grey/black. |
| Sea of Stars | Custom pipeline, normal sprites, dynamic shadow length | **Adapt, reject pipeline.** Fixed sunset sun angle per preset, long shadows baked in preset, no custom renderer. |
| CrossCode | Discrete height levels, shadow marker = true ground | **Adopt.** Steps/terraces discrete levels; blob shadow on actual tread; height data separate from visual mesh. |
| Townscaper | Irregular grid, adjacency grammar: blocks → roofs/arches/stairs/windows automatically; small palette; sun angle control | **Adopt grammar idea.** Parametric adjacency rules for Briarford houses: neighbour/height/colour → roof type, arch, stair, window lit, trim. Irregular (map-planner) plots, never grid skeleton. |
| Crossy Road | Unit cubes, restricted desaturated palette + accent character, single warm sun, AO contact, procedural colour variation | **Adopt.** Voxel unit discipline, env contrast capped below sprite, per-face tint variation seed-based to kill flat/clone read. |
| The Touryst | MagicaVoxel models → engine, HDR-ish contrast, strong DOF tilt-shift, no AA (hard voxel edges), dynamic resolution | **Adapt.** Voxel editor as optional input only; no-AA/nearest discipline; DOF fake first; dynamic res is POCO A/B, not default. |
| A Short Hike | Low-poly flat colour, low internal res, aggressive fog, soft outline, calm textures | **Adapt.** Flat colour masses, pattern only where it names material; fog melts background aliasing/noise; do NOT re-add pixel filter (owner removed it) — calm surfaces instead. |
| Cloudpunk | Voxel city, fixed cinematic camera, neon/fog grade | **Adapt grade only.** Fog colour = horizon, emissive accents sparse. Reject neon palette for Briarford. |

## Tricks that fix our measured defects

1. **Silhouette before detail.** House/tree FAILs were silhouette first
   (ball canopy, slab roof/horizon). Gate: greyscale + 64px thumbnail +
   flip test before texture/detail. Tree: 18–30 small clusters
   r0.35–0.60, sky gaps, recursive curved branches into foliage,
   tapered radial roots ≤1.6× trunk. House: varied roof pitch/ridge,
   jettied floor, chimney/dormer asymmetry by seed.
2. **Voxel unit discipline.** One unit (preset 0.125m, range
   0.0625–0.25) for house/tree/props/steps; mixed units = style clash.
   Face-cull + greedy-merge coplanar same-material faces; merge per
   material (house 1,235 → target ≤30 draws/prop, tree 647→105 done).
3. **Contact AO / grounding.** Baked vertex-colour AO at wall bases,
   under eaves (dark band), step risers, trunk/root contact, prop
   undersides. No AO = floating, however good the model.
4. **Value/palette cap.** Env saturation/contrast below sprite;
   brightest values only lamp cores + water glints; sprite outline
   darkest; env plaster one step below hair-pale. Sunset wash fix:
   −40% orange, sky gradient, plum ambient, fog = horizon colour.
5. **Layered horizon.** Foreground framing (dark, soft), mid play
   sharp, background tree-line/clocktower fog-lifted. Slab horizon =
   missing background layer, not a texture problem.
6. **Clone-breakers.** Seed jitter: tint ±1 ramp step, rotation,
   scale 0.92–1.08, window lit pattern, roof colour from ramp reuse.
   Same kit, no two neighbours identical (validator/QC check).
7. **Density clusters, calm paths.** Props clustered at edges/doors,
   path readable; 5 detail layers without noise (style bible §8).

## Lighting tricks (fake-first, Mali)

- **One sun + ambient per state** (day/sunset/night preset), coloured
  shadows, no dynamic point-light showcase.
- **Lamp pool 3 layers:** emissive core + additive radial halo
  billboard `falloff=max(0,1-r²)³` (depth-test on, write off, shared
  texture, instanced) + ground pool quad conforming per tread /
  world-XZ distance shader so pool bends over steps (hard rectangle
  pool was a tree FAIL). Pane + pool share one cue uniform so windows
  and spill dim together; timed local dips, incommensurate periods,
  no global flicker (Neta source-check, own implementation).
- **Sprite tint from same pool field** + emissive floor ≥0.35
  (preset 0.45) so Elyra enters pool visibly, never muddy/swallowed.
- **Real lights budget:** ≤4 OmniLight3D no-shadow nearest camera,
  rest fake. Mobile: ≤8 positional/mesh, glow/DOF break tile
  sub-passes = notable penalty; volumetric fog/SSAO/SSR Forward+-only.
- **Fake DOF/tilt-shift:** foreground silhouettes pre-softened/dark,
  background desat + fog-lift, vignette + per-map grade (one cheap
  pass). Real glow/DOF = `ab-test` only in preset/validator.
- **Sun shaft mask:** world-space projected mask over steps/street,
  moves with preset, survives variants (not baked texture).
- **Temporal proof:** flicker/water/wind = contact sheet/sequence,
  never one still.

## Water tricks (fake-streaks first)

- **Banded depth colour:** 3–4 hard bands shallow→deep (palette ramps,
  crystal blue reuse), shore foam band + broken dash foam, no smooth
  gradient soup. Depth from baked map / vertex colour / tread height,
  not screen/depth texture (breaks tile sub-passes).
- **Lamp streaks:** vertical broken-bar streak under each lamp/window,
  widening + fading, row wobble ±1px, only bright sources reflect
  (square the reflection so dark stone drops out). Sun glint path:
  sparse sparkle dashes toward sun azimuth.
- **Reflection fake:** mirrored silhouette strips shortened ~25%,
  one ramp darker, horizontal strip offsets alternate frames.
  No SSR/screen reflection on Mobile (validator rejects).
- **Motion:** surface dashes move <1px/frame, loop shift divides
  period; foam ring pulses at posts/steps. Temporal proof required.
- **Ford/canal variants:** same shader, params = band colours, streak
  density, foam width, flow direction/speed.

## Free tools (money excluded, cherry-pick, audit/pin at install)

| Tool | Licence | Use / decision |
|---|---|---|
| vengi | MIT | **Adopt trial:** voxel edit/convert, glTF/Godot scene export; already local `~/workspace/tools/vengi` |
| Goxel | GPL-3.0 desktop | Trial: open voxel editor, .vox/glTF/OBJ, large scenes; quiet since 2024 |
| MagicaVoxel | Freeware closed | Optional editor only (Touryst route); not open, Win/Mac, no redistribution of tool |
| Blockbench | GPL | Trial: boxy/voxel variants, animation preview |
| Material Maker | MIT | Parametric material families, regenerate variants |
| Laigter / SpriteFusion Sprite Normals | free / MIT | Sprite normals A/B; facet normals preferred over smooth |
| ProtonScatter | MIT addon | Scatter → bake MultiMesh, POCO proof; demo textures not redistributable |
| glTF-Validator / glTF-Transform | Apache-2.0 / MIT | Mechanical GLB gate, inspect/dedup/prune |
| oxipng / pngquant | MIT / BSD-ish | PNG export copies |
| Pixelorama / Krita / LDtk / Tiled | GPL/MIT | Sprite/layout support, no hand-drawn one-offs for props |
| Godot water shaders (SphereX MIT, BuldiDev CC BY) | MIT / CC BY 4.0 | **Reference/trial only:** banded depth, foam, lite no-depth-read variants; rewrite own shader, credit if adapted, audit first |
| Qubicle / paid packs / Aseprite / TexturePacker | paid | **Reject** (money excluded) |

Nothing installed in this lane. Licence re-verify + pin before use.

## Pipeline options (pick by proof, not taste)

- **A. Parametric voxel kit (recommended base):** style-kit JSON
  (palette, voxel unit, roof/trim/glow params) + seed → house/tree/
  prop variants + collider + contact sheet. Townscaper grammar rules
  for adjacency. Validator + in-engine character-in-scene + IQC85.
- **B. Voxel-editor input:** vengi/Goxel/MagicaVoxel blockout →
  convert/merge → palette snap → same gates. For hero shapes grammar
  can't reach; variants still by param/palette, not hand copies.
- **C. Split-layer hybrid (Eastward-lite):** parametric geometry +
  generated pattern textures + geometry-derived normals. For hero
  buildings (Alba's Hearth, clocktower) only; cost highest.

All options share: per-map preset, fake pools/water, contact AO,
merged draws, temporal proof, POCO A/B for glow/DOF.

## Implemented in this lane

- `studio/tools/env-pipeline/env_pipeline.py`: Sunset checks —
  preset required fields, sprite floor ≥0.35, ≤4 real omni, fake
  pools + sprite pool-tint + contact AO required, DOF/glow
  `off|ab-test` only, no volumetric fog, water fake-streaks/
  banded-shader + lamp streaks + temporal proof, no screen
  reflection, voxel unit range, draws ≤30/prop. Backward compatible.
- `sunset_preset_briarford.json`: Briarford sunset preset example.
- `test_env_pipeline.py`: 7 tests PASS (old manifest, preset,
  muddy sprite, DOF-on, omni flood, unmerged draws, voxel unit).

## Smallest proof next

One diorama corner ~24×18m: 5–7 steps to water, clocktower base,
2–3 timber facades (grammar variants), 6 lamps, tree, 5 sprites.
Toggles A flat / B fake pools+water+fog+vignette / C +glow / D +DOF.
Gate: B independent QC ≥85+85 + owner verdict; C/D only if visibly
better and POCO frame-time acceptable (POCO when owner tests,
not blocking). If B fails, fix palette/grounding/camera, not post.

## Sources

- https://en.wikipedia.org/wiki/HD-2D
- https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures
- https://www.digitalfoundry.net/articles/digitalfoundry-2019-the-touryst-switch-analysis
- https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/
- https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
- https://docs.godotengine.org/en/4.1/contributing/development/core_and_modules/internal_rendering_architecture.html
- https://github.com/guillaumechereau/goxel
- https://futigo.io/insights/open-source-3d-tools-for-games-2026
- https://rkspherex.itch.io/free-low-poly-water-shader-godot-4
- https://buldidev.itch.io/godot-water
- https://pixeli.pebbly.space/knowledge/rules/64-water
- Internal: `studio/research/netaart-sunset-steps-source-check.md`,
  `studio/STYLE-BIBLE-v1.md`, `studio/PROPS-ENV-PIPELINE.md`

## Addendum — deep lanes (grammar / meshing / tools detail)

**Deterministic grammar (Townscaper lesson):** priority rules, seed =
variants only, never structural validity; same occupancy+seed =
identical hash. Rules: top exposed ≥2×2 → pitched/hip roof ridge long
axis +1-voxel eave; taller neighbour → lean-to, no shared eave; party
wall → no windows/eave; 1-cell gap + path → arch ≥2.2m; height diff
1 + door/path → stair + landing; enclosed flat → garden; corner ≥2
floors → quoin/corner window (not every corner); street frontage →
door recess+step+awning; no rule → terrace+parapet + validator
warning, never hole/floating. House = base/shaft/cap, recessed
openings, asymmetric L/T footprint; box+prism+flush windows = FAIL.
Irregular grid for lots/paths/coast only — do not warp voxel cubes.
Full WFC rejected default (contradiction/silent-fail risk).

**Tree spec:** lobes 5–9 offset voxel ellipsoids, asymmetry
0.15–0.35, notch carve 0.15–0.30, ≥2 sky gaps, fork limbs 2–4 into
lobes, colour by position (sun warm / underside cool), no random
confetti, no smooth normals. Pine = stacked stepped tiers with gaps.

**Sunset wash quantified:** saturated orange <15–20% frame pixels,
emissive accent <3%, active colours ≤32 of 64 by role, albedo
pre-cooled, warm key + cool indigo fill, shadows violet-blue,
diffuse quantised 3 steps. Validator pixel-audit these on proof.

**Meshing:** chunk 16×16 footprint + 1-voxel apron; exposed faces
only; greedy merge same palette+normal+AO only (never across trim/
roof steps/lobes); flat normals; vertex colour = palette×AO;
per-vertex AO `side1&&side2?0:3-(side1+side2+corner)`, flip quad
diagonal on uneven AO; 1 ArrayMesh+1 material/chunk = 1 draw.
MultiMesh only repeated scatter, split by chunk with AABB.
Vertex colours preferred over palette texture (no bleeding).
LOD1 = scatter removed, silhouette preserved; no auto decimation.

**Lighting extras:** baked vertex AO always; LightmapGI trial for
static architecture (desktop bake, UV2, sprites don't receive —
blob+floor instead); palette LUT 17³/1D grade trial, bake into
palette preferred; ETC2/ASTC + mipmaps for env textures, lossless
careful for sprite/normal atlases; sprite normals via custom
billboard quad shader (AnimatedSprite3D has no normal slot),
alpha-scissor, Y-locked, facet normals subtle.

**Tool risks:** GDExtension plugins (Terrain3D, godot_voxel) not
proven on Blazium 0.9.149/Android — reject for slice, own mesher.
Draco/meshopt GLB rejected for import (Godot importer), uncompressed
GLB + glTF-Transform inspect/dedup/prune/palette/join/weld selective,
never default optimize. Laigter free GitHub/source build only
(itch binaries paid — reject). ProtonScatter editor-only, bake to
chunked MultiMesh, strip demo textures, smoke-test Blazium first.
Froxel/Yamms/MeshCombiner trial-only, no second scatter system.
