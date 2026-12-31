# Netaart 3D Skill Book — Sunset Steps source check

Date: 2026-12-31. Status: source study only. No implementation, no copied
code/assets in this note. Owner vision: Eclipsia world/environment should
feel like Sunset Steps (voxel/pixel diorama, warm lamp pools, timber
houses, steps/water, fog/DOF, tiny sprites, dense detail), own
implementation. Owner decision: no hand-drawn stuff; use generated /
3D / script / render methods so variants are easy.

## Sources checked (pinned commit)

Repo: https://github.com/netaart/3d-skill-book
Commit: 22120cf5017e246a5b6ee0591c952ad3c391ab9e

- stairHeight — src/world/profile.js (function at line 60 in pinned file;
  owner link anchored L29)
  https://github.com/netaart/3d-skill-book/blob/22120cf5017e246a5b6ee0591c952ad3c391ab9e/src/world/profile.js#L29
- lampPools — src/world/night88.js (GLSL lampPools; nightCues above it)
  https://github.com/netaart/3d-skill-book/blob/22120cf5017e246a5b6ee0591c952ad3c391ab9e/src/world/night88.js#L31
- frame — src/camera.js (frame + project)
  https://github.com/netaart/3d-skill-book/blob/22120cf5017e246a5b6ee0591c952ad3c391ab9e/src/camera.js#L13
- LICENSE (root) and src/LICENSE at same commit; README licensing section.

## Licence (verified at pinned commit, not assumed)

- Content (prompts, translations, original metadata, preview images,
  documentation): Creative Commons Attribution 4.0 International
  (CC BY 4.0), except where otherwise noted. Share/adapt including
  commercially with credit, attribution/notices kept, licence linked,
  changes indicated, no implied endorsement. Suggested attribution in
  repo: "3D Skill Book — Neta, https://github.com/netaart/3d-skill-book,
  CC BY 4.0", plus entry ID and original credits.
- Code: original source files in src/ and tools/ under MIT License
  (src/LICENSE, tools/LICENSE), including procedural geometry
  generators. Copyright (c) 2026 Neta and contributors. MIT notice must
  be included in copies/substantial portions.
- Excluded / retain original notices: bundled Three.js in
  src/world/lib/ keeps its MIT notice; Neta splash/brand marks in
  src/neta-splash/ are excluded, no rights granted; third-party works
  cited as inspiration, trademarks, external linked assets, full hosted
  player and external 3D model packs are not licensed by the repo.
- Eclipsia rule from this: techniques may be studied and reimplemented;
  if any code/content is ever adapted, retain MIT/CC BY notices and
  credit, indicate changes, never use brand marks or third-party assets.
  This note copies no code; constants below are described, not lifted
  as implementation.

## What each technique actually does

### stairHeight / profile (procedural ground + steps)
- Analytic heightfield, not hand-placed meshes: polar coordinates with
  an elliptical squash, a ridge radius modulated by summed sines, ground
  height from radial falloff + small cosine/sine undulation + hillside
  gaussians (saddle/ridge/banks), street carved by min() against a
  street profile, route distance helper.
- stairHeight quantizes depth into 7 discrete rows and returns a stepped
  height per row: steps are a function of position, so geometry, props
  and character grounding can all query the same profile. That is the
  reusable idea: one shared profile function = no floating/sunk props,
  variants by changing parameters.
- Relevance: Briarford terraces/steps/ford. A Blazium/GDScript profile
  (height + stair row + street carve) driving greybox, prop placement,
  collision and sprite Y-sort would fix floating props and make terrace
  variants parametric. Concentric steps: generate rings/treads from the
  profile, parapets as ring segments following tread height, bricks
  instanced along each tread oriented to tread tangent — all scripted,
  seed/parameter variants, no hand-drawn pieces.

### lampPools / night88 (fake light, no light objects)
- One vec4 uniform (nightCue) drives both window panes and their spill,
  so buildings stay in a static cache; timed local dips/failures per
  building group with smoothstep easing and incommensurate periods, not
  global flicker; a diffuse cloud glow term, no rapid flash.
- panePower classifies world position into zones (tower/left/right/
  default) to pick cue channel; pane colour mixes dark blue base + warm
  fire colour scaled by power (+ quadratic term).
- lampPools adds small warm gaussian pools at fixed points under window
  banks (exp falloff of squared distance), plus a depth-aware halo
  gather around lantern pixels in post. Warm pools are shader math on
  world position — no per-lamp light nodes, cheap, static geometry.
- Relevance: exactly our fake lamp pools, but stronger: pool position/
  radius/strength as data (uniform array / instance data), pane and
  pool sharing one cue so windows and ground spill dim together, sprite
  tint sampled from same pool field so Elyra/NPCs light correctly
  standing in a pool. Variants: move/add pool points, change fire
  colour per district/time. Sunlight mask is the same family: project a
  mask/shaft over the middle flight in shader (world-space polygon/
  texture projection) so the shaft stays on steps while camera orbits,
  instead of a baked texture that breaks on variants.

### frame / project (camera framing)
- frame places camera on a sphere around a pivot: azimuth/elevation to
  position, distance scaled by aspect with a floor, multiplied by zoom
  factor, lookAt pivot. project preserves a reference lens: FOV widens
  when aspect is narrower than 3:4 so subject scale/water colour hold
  on tall phones, plus a small vertical view offset.
- Relevance: Eclipsia is fixed-ish diorama camera, not free orbit, but
  framing discipline transfers: preserve vertical bounds + horizontal
  centre across POCO aspect, recompute horizontal FOV from aspect,
  small view offset for HUD/joystick clearance, pivot = street/steps
  focal point. Acceptance test from prompt: match portrait frame, orbit
  90 degrees, zoom once, light shaft stays, silhouettes distinct —
  adapt as in-engine proof angles, not player orbit.

## Modelling tricks to adapt (own implementation)

- Concentric steps + parapets: ring/tread generation from profile,
  bricks instanced along treads oriented per tread, parapet segments
  following height; seed jitter for variants.
- Sunlight mask: shader projection over middle flight; mask as data so
  time-of-day variants move the shaft.
- Shared geometry/materials: batch static parts, one material family,
  instancing (MultiMesh in Blazium) for bricks/props/trees; retain
  pivots only on moving parts. Sampled scene ~86k visible triangles is
  context, not a budget; POCO proof decides.
- Foreground / subject / background modelled separately for correct
  occlusion as camera moves; distant layers simplified, clearest shapes
  reserved for subject. Depth layers also serve fog/DOF and Y-sort.
- Pause rendering offscreen / static cache: buildings static, cues in
  uniforms — fits mobile perf and day/night without rebuilding meshes.
- Variants easy, no hand-drawn: every trick above is parametric
  (profile params, pool points, mask, palette, seed). A variant is a
  parameter set, QC'd in scene beside character, not a new hand-made
  asset. This supersedes the earlier "hand cleanup mandatory" lesson
  for environment/props; character pixel cleanup route is owner-blocked
  as hand-drawn and needs a generated/script alternative.

## Risks / not to copy
- Do not copy scene layout, clocktower geometry, brand marks, preview
  images or prompt text into game assets; feel/technique reference only.
- Constants are tuned to that island scale; re-derive for Briarford
  metres/sprite scale. Three.js/WebGL assumptions do not transfer
  directly to Blazium Forward+/Mobile — shader cost and alpha/DOF must
  be POCO-proved, NOT RUN.
- Current state unchanged: Chapter 1 NOT READY, Slice Proof NOT PASSED,
  final art 0, POCO NOT RUN. This study is not implementation proof.

Attribution for this study: 3D Skill Book — Neta,
https://github.com/netaart/3d-skill-book, CC BY 4.0 (content) / MIT
(original src/tools code). Changes: summarized and mapped to Eclipsia;
no code copied.
