# Props + Environment method (inside Environment pipeline, not separate)
Updated 2026-12-31: Sunset style implemented into this pipeline
(owner: "Implement into the pipeline"). Mue2 owns env/art, no
characters; Mue1 gate/GitHub. Read `studio/GITHUB-CENTER.md` first,
record base SHA, no stale work. QC lock >=85 visual + >=85 style
(owner may change bar); below bar no owner pictures unless owner
explicitly asks, text scores/defects/fixes fine. Money excluded,
free/open/ours only, bans lifted judged on merit. Candidate != done.
Chapter 1 NOT READY, Slice NOT PASSED, final art 0, POCO NOT RUN
(not blocking candidate work).

## Sunset style (owner world/env feel vision, 2026-12-31)
Feel: voxel/pixel diorama town, timber houses, clocktower/steps/
water, warm window/lamp pools, fog + fake tilt-shift, tiny sprite
in a dense detailed scene, dark houses against a sun shaft.
**Feel reference only, own implementation:** never copy Sunset
Steps scene layout, geometry, brand marks, preview images or prompt
text into assets. Licence verified at pinned commit `22120cf5`
(`studio/research/netaart-sunset-steps-source-check.md`): content
CC BY 4.0, original `src/`+`tools/` code MIT, brand/third-party/
hosted player excluded. If code/content is ever adapted, retain
MIT/CC BY notices, credit "3D Skill Book — Neta", indicate changes,
no implied endorsement. Constants are re-derived for Briarford
metres/sprite scale, never lifted.

Style rules every kit/proof must meet:
- **Voxel/pixel diorama:** parametric/scripted geometry only
  (seed/param/palette), no hand-drawn, no hand-placed one-offs;
  variant = parameter set. Chunky block masses on a declared
  module (manifest `voxel_module_m`, 0.25m reference), trim/
  shadow-gap edges, no env shader outline. Vertex-palette colour,
  texture only where pattern names material (roof bands, cobble,
  planks) at env 64px/m vs sprite 80px/m.
- **Depth + height:** foreground/subject/background layers modelled
  separately (occlusion, fog, fake tilt-shift); tiered diorama
  height mandatory (terraces/steps/bridges, back raised). Flat
  slab horizon / foreground void is a defect. One shared profile
  function (height + quantized stair row + street carve) is ground
  truth for geometry, placement, collision and sprite Y-sort;
  steps/parapets/bricks generated from it, bricks instanced along
  treads, parapets follow tread height.
- **Timber houses:** dark wood trim framing plaster one value step
  below `hair-pale`, stone plinth, ridge/eave shadow line, cape-red
  roof ramp reuse with per-tile offset/checker (flat stripes are a
  defect). Shrunk-to-sprite scale: door 2.0m, lamp 3.0m, eaves
  ~3.4m, ridge ~5m, hero eaves ~5m, tree top 4-6m. Doors face
  paths, >=1.0m clear approach, riser <=0.24m.
- **Warm lamp pools are data, not light nodes:** pool record
  {position, radius, strength, colour}, radial-gradient/gaussian
  falloff to ~0 at rim (hard rectangular pools are a defect), one
  cue drives window pane + spill together per state (alpha
  reference day 0 / sunset 0.38 / night 0.55), per-group timed
  dips, never global flicker. Sprite/NPC tint sampled from the
  same pool field; sunlight shaft is a world-space mask as data,
  never a baked texture. No dynamic point-light showcase.
- **Fog/DOF:** fog light and state-coloured (palette hue, never
  grey), depth cue only. Fake tilt-shift first; real DOF/bloom
  gated on POCO proof (NOT RUN). Sunset needs a sky gradient and
  capped orange (manifest `orange_scale` <=0.6, the -40% wash fix).
- **Dense detail:** 5 layers always (texture/trim/props/ground/
  light-life), calm ground + busy objects, value order character >
  interactive > dressing > ground. Context-first per plot:
  neighbours/elevation/door-path/collision/scale/palette/light in
  the brief. Lived-in small > large empty; plot slabs are
  gallery-only, production export is plot-less.
- **Tiny sprite:** tiny relative to diorama masses, never below
  the 128px standard or the 0.85 luminance readability floor.
  Character-in-scene proof at 1080p, day/sunset/night same
  framing, greyscale check (sprite survives value-only), temporal
  contact sheet for flicker/water/wind.

## Camera — classic iso (owner, 2026-12-31)
Orthographic, ~35° elevation, fixed yaw 45°, Fixed-Y billboard
sprites (upright, yaw only). High ~55° top-down was compared
in-engine and **not chosen**: roofs/ground dominate, upright sprite
squashes, faces/doors/windows hide. Low HD-2D perspective is no
longer the judging/play camera. Layouts are iso-built, not
low-camera scenes re-shot: door/window/sign faces readable at
35/45, foreground masses never hide player/door/path (fade/cut
foreground where needed), roof planes detailed but never the main
read, terraces/steps read as height at 35°, occlusion checked at
the exact preset in every proof (day/sunset/night, same framing).
Demo preset: `CAM_PITCH_DEG=-35`, `CAM_YAW_DEG=45`, ortho in
`game3d/scripts/demo/demo_main.gd`. Any pitch/yaw change is an
owner decision and re-opens sprite-facing + layout proofs.

## Research first
Octopath/Live A Live: sprite in lit 3D diorama, shrunk buildings,
lamp pools, readability floor. Eastward/Sea of Stars: dense town
detail, split pieces, normal light; reject multi-year hand scale/
dynamic-light showcase. CrossCode/Chrono: town services, ledge
secrets, calm ground busy objects. A Short Hike: flat masses,
pattern only where it names material. Adopt context-first kits,
fake pools, texel cohesion; reject grid arena, generic store kit
final, alpha-blend foliage mass, per-prop hand normals.

## Inputs/gates
Map-planner Watabou natural layout adapted to canon/height, never
grid/arena; Azgaar region only. Briarford west ford/bridge ->
curved street -> Market Green -> Alba's Hearth, terrace/stairs.
Style bible 64 palette (env 21 + ramp reuse), sprite 80px/m env
64px/m ratio 0.8, value tiers above, trim/shadow-gap.
Stages: 1 brief plot/context 2 layout greybox collision/nav/camera
3 taxonomy hero/modular/dressing/scatter budgets 4 block masses,
silhouette proof 1080p character-in-scene 5 detail 5 layers
6 palette/atlas/merge MultiMesh chunk visibility LOD 7 day/sunset/
night fake pools emissive windows temporal proof 8 validator +
independent QC85 + owner + POCO when owner tests.
Silhouette first, render tricks second (tree lesson: tricks on a
blob canopy stayed FAIL).

## Prop rules
Context-first exact plot, pivot ground-centre/hinge/socket,
forward -Z, 1 unit = 1m, chunky silhouette + naming detail,
contact shadow/embed, no floating, interactable accent + approach,
collision proxy simpler than visual, scatter no collision and
excluded from paths/doors/water, variation by seed/tint/rotation/
scale. Budgets (guardrails, device decides): dressing 50-400,
scatter 20-200, modular 100-800, hero 500-2500, tree 300-1500
tris; <=30 draws per prop/variant after merge. One atlas/material
per kit, merge/instance before decimating a readable silhouette.
Tree fix order encoded: 18-30 canopy clusters r0.35-0.60m with sky
gaps, recursive curved branches, tapered radial roots <=1.6x trunk,
dapple 18-28%, smoke alpha <=0.25.

## Taxonomy + catalogue (owner 2026-12-31)
Every prop categorized/organized: `studio/PROPS-TAXONOMY.md`,
registry `studio/props/taxonomy.json`, entries
`studio/props/catalogue.json`, generated index
`studio/props/CATALOGUE.md`. Axes never mix: category=what,
tier=budget, tags=function, interaction=verb, placement/context=where,
status/QC=gate, kit/variants=how made. One entry per parametric
family, variants inside; seed/tint = instance, never entry.
Validator requires taxonomy fields on every manifest prop and
validates the catalogue (`--catalogue`); scatter/interaction and
QC-gate honesty enforced. Stage 3 taxonomy now reads this catalogue
first (reuse-first, nearest existing prop) before making new props.

## Moving parts, pivots, weather states (ready in every kit)
- **Pivots declared, never implied:** every prop manifest entry has
  `pivot` {type, axis, origin_m}. Types: `ground-centre` (props/
  scatter stand on terrain, zero offset), `hinge` (door/gate/awning
  edge), `socket` (lantern/sign attach point), `axle` (crank/
  waterwheel/clock hands), `hang` (lantern/sign swing from bracket),
  `sway-root` (tree/grass/laundry wind root). Forward -Z, 1 unit=1m.
- **Moving parts are data:** `moving_parts[]` each with name, own
  pivot, motion (`rotate/swing/slide/bob/spin/sway`), range
  (deg <=180 or m <=2), period_s, phase seed, `collision_follows`
  declared, temporal proof required. Examples ready in proof kit:
  door swing, hanging sign/lantern, well crank, awning sway, canopy
  sway. Motion stepped/quantised to the sprite timeline, phase
  offsets per instance so a street never moves in sync; moving
  parts merge/instance like static kit, pivots stay as nodes only
  where motion needs them. Contact sheet proof, not one still.
- **Weather states ready:** clear/rain/snow prepared in every kit
  (manifest `style.weather`), activation `prepared` until slice +
  POCO proof turns it live. Pixel-sized rain streaks/snow flakes,
  starting particle guardrails rain <=700 / snow <=450 (device
  decides), splash/ripple decals, wet darkening, snow caps on
  roofs/ground/props, wind sway via reserved vertex channel,
  cloud-shadow/godray modulation off in rain/night. Per-prop
  `weather` hooks: wet mode, snow_cap 0-1, wind_sway 0-1.
- **Readability in weather:** overlay alpha cap <=0.35, sprite
  luminance floor and RED telegraphs survive rain/snow/fog;
  lamp pools stay warm against wet ground, snow caps stay palette
  (never pure white blow-out). Proof matrix: day/sunset/night
  clear + rain + snow temporal sheets, character-in-scene.

## Validator (mechanics + style manifest, never look PASS)
`studio/tools/env-pipeline/env_pipeline.py <manifest.json>`
(exit 1 on FAIL; tests `test_env_pipeline.py`). Manifest must carry
a `style` block: preset `sunset-steps-feel`, own_implementation,
attribution (empty = own; adapted source requires credit/notice),
bible_version, parametric/no hand-drawn, voxel module, 5 detail
layers, depth layers, lamp-pool data rules, fog/DOF rules, sunset
gradient/orange cap, sprite 128px + readability floor + in-scene
proof, day/sunset/night proof states, weather block (states,
particle budgets, wet/snow/wind hooks, readability cap, activation
gate). Every prop declares a pivot; moving parts and per-prop
weather hooks are checked when declared. Optional measured prop
fields (canopy clusters/radius, root ratio, dapple, smoke alpha,
door width, riser, draws) are checked when declared; thresholds
are candidate until QC confirms them on a passing proof.
House (70/64) and tree (69/66) both passed old mechanics and
failed look -- validator PASS never locks art; independent QC
>=85+85 + owner verdict do.

## Tools free
Marmor/Python parametric kits, layout-to-greybox, env_pipeline
validator, Pixelorama/Krita, LDtk/Tiled, Laigter/SpriteFusion
selective, Blazium, odiff, oxipng, perf-logger. Paid excluded.

## Proof
Briarford prop manifest `studio/tools/env-pipeline/
proof_briarford_props.json` validator PASS mechanics + style
manifest; art scores text only below 85; in-engine/POCO NOT RUN
in this lane.

## Sunset research options (2026-12-31, PR24)
Full: `studio/research/sunset-voxel-diorama-2026-12-31.md`.
Options A parametric voxel kit (base) / B voxel-editor input hero /
C split-layer hybrid hero only. (Superseded as routing by the
Hybrid production decision below, owner 2026-12-31.) Grammar adjacency->roof/arch/stair/
window, voxel unit preset 0.125m, face-cull+greedy merge <=30
draws/prop, contact AO, clone-breaker seed jitter, layered horizon,
silhouette greyscale/64px gate before detail. Lighting fake-first:
1 sun+ambient/state, lamp pool core+halo+ground quad bending over
treads, pane+pool one cue, sprite tint same field, <=4 real omni,
fake DOF, glow/DOF ab-test only, no volumetric/screen-reflection
on Mobile. Water fake-streaks: banded depth, shore foam, lamp
broken-bar streaks, shortened strip reflection, temporal proof.
Free tools vengi MIT/Goxel GPL/MagicaVoxel freeware optional/
Material Maker/Laigter/ProtonScatter/glTF tools; paid rejected.
Validator also checks optional `sunset` per-map preset block +
`sunset_preset_briarford.json` example.

## Hybrid production routing (owner decision 2026-12-31, "Sure adapt that")
Current decision, owner may change; not a hard rule. Inside the
Environment pipeline (still 8 pipelines, no new pipeline).
Evidence: 4-scene pixel compare, independent QC, all FAIL 85+85 --
Hybrid 71/72 (Marmor house+tree, code rock, 72 draws) > Marmor
68/70 (44 draws) > Code 63/65 (283 draws, merge needed) >
Robert-K 57/61 (toon crushes blacks). Lessons in
`studio/PIPELINE-LEARNING-LOG.md`.

Routing by prop type:
- **Code parametric = mass making:** rock, lamp, small props,
  paths, and anything needing seed variants, sway/moving pivots,
  or strict palette consistency. Variants = seed/params, merged
  geometry/materials, low draws, validator/manifest checked.
- **Marmor = hero mass/silhouette:** house and tree hero geometry
  where draws and shape matter (house 21 draws vs code ~250-350;
  tree 7 vs 22 draws). Strict/watertight checked; candidate GLBs
  local/gitignored until QC-pass pack.
- **Hybrid finish:** Marmor hero geometry + code generated
  textures/details/props dressing (house textures, tree canopy,
  ground dressing). Port good Marmor shapes into code generators
  (e.g. lamp gooseneck + larger lantern) instead of keeping a
  second production route per prop.
- **Bake 3D->pixel route D:** ramp-restricted palette, binary
  alpha, 1px dark outline, one global palette all frames/dirs.
  Bake does not fix silhouette; fix shape in 3D first.
  Robert-K: steal texel-snap + depth outline only.
- Marmor quirks: `pivot()` works; `add()` drops 2nd material, so
  glow/emissive is a separate node sharing the pivot.

**Do not mass-make yet.** Hybrid v2 fix round first: ground
density (55-65% flat empty frame was the top defect), falloff
shadows, amber light balance, rock warm remap + moss, Elyra
outline/halo/readability at internal resolution. Mass making
starts only after Hybrid v2 passes independent QC 85+85 + owner
look verdict; POCO proof NOT RUN (not blocking candidate work,
required for LOCKED). Chapter 1 NOT READY, Slice Proof NOT
PASSED, final art 0.
