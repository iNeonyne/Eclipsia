# 2D skills sweep — gaps only (2026-12-26)

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

> **256 PPU (2026-12-26/27, supersedes any PPU48/128 statement below):** new world-space art at 256 PPU; 48/128 PPU assets are legacy migration inputs only. See `pixel-rig-spec.md`.

All useful 2D areas re-checked against existing merges (pixel deep,
character, isometric, vegetation, VFX deep, UI batch-3, atmosphere,
batch-1 shaders, level design). Only non-duplicate gaps below. Own
wording; licences/credits in THIRD_PARTY.md. No install, router,
scripts, renderer migration, or canon change. Compatibility
renderer, isometric dimetric, 256 PPU, authored frames stand.

## Contents
- Parallax (isometric adaptation)
- 2D lighting without realtime lights / normal maps / long shadows
- Clipping / masks
- Animation state machines (authored frames)
- Sprite-sheet audit / trim contract
- 2D physics joints, effectors, trigger occupancy
- Vector/Inkscape + pixel fonts discipline
- UI-kit state/density/stretch proof
- TileMapLayer pipeline / terrains / dual-grid Wang
- Mockup-first tileset extraction / semantic catalog / seam scoring
- Isometric spec validation / elevation data
- Rejected / already covered

## Parallax (isometric adaptation)
- Backdrop + sparse foreground framing only; never move the iso
  ground plane. Drive from camera screen-space movement, not raw
  world axes, or diagonal travel drifts wrong.
- One camera, sprite layers (extra cameras cost culling/fill on
  Android). Layer count: 3 minimal, 4–5 standard. Starting ratios
  sky ~0.05, far ~0.15, mid ~0.40, near ~0.75, gameplay 1.00;
  foreground iso start 1.05–1.15 (side-view 1.25 too aggressive).
- Quantize layer offset to whole rendered pixels (PPU grid) —
  sub-pixel parallax shimmers pixel art. Background light/glow is
  rigid to its layer; screen-space glow slides against parallax.
- Saturation-by-distance bands as starting check (far quieter);
  haze per plane, far planes 2–4 tones; one mover per plane.
- Proof: coverage at camera clamp bounds + zoom steps + 4 diagonal
  directions; measure ratios/haze on a capture, not by eye alone.

## 2D lighting without realtime lights / normal maps / long shadows
- No realtime `PointLight2D`/`DirectionalLight2D` default (Compatibility
  cost + pixel-art banding): baked shading default; fake lights only
  where they earn it. Any light adoption needs device proof.
- Fake point lights as shader uniforms (capped count per scene,
  recorded in ticket), distance falloff, quantized 3–5 lighting
  bands so pixel art never turns smooth/plastic.
- Normal maps only hero/boss/large props, never every tile/frame.
  Smooth normals, flat areas uniform (#8080FF), no noisy normals;
  data texture, sRGB off; same size/alpha as diffuse. Small-sprite
  real-time self-shadow is noise — bake it or use rim/top-light.
- Emissive/glow mask layer for core/crystals/sanctuary/corruption
  instead of lighting everything. Layer set per lit asset:
  diffuse + optional normal + optional emissive + optional occlusion.
- Long shadows beyond contact shadow: skewed dark silhouette sprite,
  alpha falloff, clipped to ground plane, light direction recorded;
  shadow never moves collision/sorting truth. Budget: no full-screen
  additive overdraw; static environment stays baked.

## Clipping / masks
- Blazium route: `CanvasItem.clip_children_mode` on a parent node,
  `Polygon2D`/shader alpha-cutoff masks, or `BackBufferCopy` only
  with device proof. Design the clip per use so UI/VFX/unrelated
  bands never clip; verify Y-sort/z behaviour in an Android build,
  not editor only.
- Eclipsia uses: foreground cutaway around Elyra (complement to
  occluder fade), corruption pool/light-cone clipping, water edge,
  doorway reveal, transition wipe.
- No soft feather from a hard mask alone — feather is authored in
  the clipped art or a second fade.

## Animation state machines (authored frames)
- Blend trees/skeletal/IK/root-motion exclusions stand. Authored
  frames play via `SpriteFrames`/`AnimatedSprite2D`; timed or
  multi-track sequences via `AnimationPlayer`; `AnimationTree` only
  where state blending earns its complexity over a GDScript state
  machine.
- Enemy/NPC variants sharing one topology reuse the same
  `SpriteFrames` structure with swapped textures; differing clip
  lengths must not silently break transition timing — exit conditions
  in ticks/seconds, tested per variant.
- True interrupts only (hit-stun/death/knockdown) bypass normal flow;
  routine flow through an any-state path makes priority unreadable.
  Group 16-dir locomotion vs skill states explicitly.
- One project-wide reset policy for part-sprite visibility/pose on
  state entry; mixed policy = stale part-sprite across states (pose
  corruption). Test with part swaps before locking.
- State enter/exit hooks: presentation cleanup only (audio/VFX/
  overlay), never combat timing; per-actor state lives on the actor,
  never on a shared state resource.
- Off-screen ambience animation pauses (`AnimatedSprite2D` processing
  off / `VisibleOnScreenNotifier2D`), never Elyra/combat actors;
  proof = update cost ∝ visible actors.
- Animation advance mode (idle vs physics callback, time-scale
  behaviour) chosen per actor class against hitstop/pause policy,
  not by accident.

## Sprite-sheet audit / trim contract
- Three-way audit with exit code: declared frames vs metadata
  frames vs drawn cells; grid-misfit, empty frame in clip,
  pre-upscaled k×k block art, near-twin colours, duplicate frame
  → merge into longer duration. Audit real export PNG, never preview.
- Pass card before audit (SkillMD vet 2026-12-27, own wording):
  asset/subject/kind, native cell + margin/spacing, frame count,
  per-frame durations against the 60 Hz sim tick, foot pivot and
  allowed foot/centre drift, palette budget or locked palette,
  binary-vs-soft alpha, actual background(s), display scale and
  256 PPU import intent. A defaulted field is recorded as a
  default, never silently treated as an art decision.
- Check taxonomy, severity-ordered, one defect class per fix round
  with re-audit: block = grid/frame-count/off-palette (report each
  stray with its nearest legal colour); fix = empty frame,
  pre-upscaled blocks, palette over budget, half-alpha in
  binary-alpha art, loop last-frame repeat, non-integer display
  scale; warn = near-twin colours, soft-edge halo risk, dust/
  speckle, edge-touch (tiles exempt), duplicate frame, foot/centre
  drift, loop-seam jump larger than normal steps, one-shot still
  drawn on its last frame, frame duration not a whole number of
  60 Hz ticks, silhouette edge too close in contrast to its real
  background, oversize sheet vs the 3072 Android cap. Effects get
  subject-aware rules: sparks and soft alpha are expected, an
  empty final frame is a correct ending. Script verdict and
  visual verdict are reported separately — neither substitutes
  for the other, and in-game proof at real scale/speed is its
  own line, done or NOT RUN.
- Pass ledger per asset: verdict + accepted warnings with reasons +
  in-game proof done or not; never edit the card to fix a finding;
  re-run on changed PNGs.
- Trim only if importer restores source-size offsets, else feet
  jitter — default keep fixed cell (hero 96×128). Extrusion = paste
  1px border strips exactly; metadata states whether rects include
  extruded pixels. frameTags range+direction, per-frame ms duration.
  Premultiplied-alpha mismatch = dark halos; packer matches engine.
  Atlas padding ≥4px stands (reject 2px defaults).

## 2D physics joints, effectors, trigger occupancy
- Joints = articulated-prop exception only (banner, lift chain,
  tendril), never cast: `PinJoint2D` (pivot/limits/motor),
  `DampedSpringJoint2D` (chain/rope/spring), `GrooveJoint2D`
  (lift/piston slider). Breakable = explicit break threshold in code;
  default never breaks. Anchor local space and collision-between-
  bodies deliberate; no connected body = fixed to world.
- Area forces ambient only: `Area2D` gravity/damping overrides
  (wind/current); never combat truth. Platformer/water effectors
  rejected (no use).
- Trigger occupancy: disabling/destroying/deactivating either
  collider inside a trigger fires NO exit event — enter/exit pairs
  stick on. Record overlaps, reconcile per physics tick, clear on
  disable, count per actor not per collider (foot-box+hitbox =
  multiple enters). Hits sanctuary/telegraph/pickup zones, pooled
  enemies. Verify behaviour in the pinned Blazium build (Area2D
  body/area entered-exited signals) before relying on it.

## Vector/Inkscape + pixel fonts discipline
- Headless Inkscape: CLI actions for text-to-path, booleans,
  simplify, trace, layer/object export, batch PNG/SVG, render
  verify. Pin Inkscape version; action names vary by version.
  Icons authored vector → exported at exact integer densities.
- Pixel font source is text-reviewable (glyphs as #/. grid or
  one-glyph-per-cell sheet in declared order); export BMFont .fnt
  from sheet rectangles; glyphs never touch cell edges; 1×
  readability proof mandatory. Font licence recorded per font —
  bundled fonts keep own terms.
- Constructed display face: spec before drawing, control glyphs
  (n o H O) approved first, derivation chains, spacing before
  kerning, coverage gate, proof sheet, rights recorded.
- Fonts in Blazium: `FontFile`/`LabelSettings` with explicit sizes
  per role, bounded fallbacks, no auto-shrink on live counters.
  Pixel roles choose bitmap/raster explicitly — MSDF advice never
  applied blindly to pixel fonts.

## UI-kit state/density/stretch proof
- Validator-enforced state×density matrix: every state exists at
  every integer density; provenance hash per asset; content-safe
  region inside nine-slice centre declared.
- Separate proof boards: state board + stretch board (nine-slice
  smear/seam/repeat-edge/alpha-hole/spill check, stretched previews,
  normal vs pressed geometry compare).
- Interaction states derived from normal with explicit freeze-list;
  overlay-compare geometry; no text baked into buttons/panels/icons
  (localisation); wordmarks read back letter by letter.
- Evidence review gate per screen: ordered passes usability →
  readability → hierarchy → feedback timing → completeness →
  consistency → fit; state matrix capture or explicit N/A; contrast
  measured from captured glyph/background; colour-blind simulation;
  verdicts cite evidence. Sizes/safe areas = current test device, not 1080p desk.

## TileMapLayer pipeline / terrains / dual-grid Wang
- Canonical: **Blazium `TileMapLayer` + `TileSet` is the map source
  of truth** (`isometric-merge.md` Map data): isometric tile shape,
  terrains, physics/navigation/custom-data layers, Y-sort, `set_cell`
  generation. Tiled/TMX is greybox/reference only (importer gated by
  tool ticket); logic lives in TileSet custom data / scene metadata,
  never magic tile IDs; dedicated invisible collision/navigation
  layers.
- Terrain sets: corner/edge/mixed peering bits (47-blob = reduced
  mixed) authored as TileSet terrains with `terrain_set`/`terrain`
  and peering-bit masks; verify by readback (terrain count, peering
  bits, exactly one tile per rule) after any editor/tool edit.
  Tile flips/alternatives cut painted variants — but never flip
  asymmetric authored art (Elyra rule generalises).
- Automapping-style generation is GDScript over `set_cell` with
  recorded rules; generated cells are regenerable from seed/rules,
  never hand-edited inside generated output.
- Dual-grid corner-Wang for overlays (paths/shore/corruption edge
  over 47-tile base): data grid vs half-cell-offset display grid,
  16 corner tiles, only 4 display cells update per corner change,
  diagonal masks 5/10 need recorded join/separate decision,
  multi-terrain by skipping all-lower tiles. Edge-Wang for linear
  features (roads/fences/rivers), corner-Wang for areas. Offset is
  grid-space, not screen; needs dimetric sorting proof.

## Mockup-first tileset extraction / semantic catalog / seam scoring
- Paint whole-tile-multiple mockup → deduplicate into tileset +
  exact reconstruction map; mockup hidden not deleted (diffing).
  cellCount vs tileCount reuse ratio = grid-discipline gate;
  near-identical merge tolerance off by default, affected-cell
  count reported when on; wangset export refuses incomplete set.
- Semantic tile catalog before agent stamps tiles: contact sheet,
  ID badges, searchable labels. Map edits via stamp-skip-empty /
  replace-in-box / clear-box, never blind overwrite. Tall-tile
  extrusion → tileoffset computed, not eyeballed.
- Automated Wang seam verification: annotated seam image + JSON
  report + fail threshold, beyond visual pan proof.

## Isometric spec validation / elevation data
- Every tile-spec line maps to a validator check (dimensions, alpha
  halo, edge bleed, anchor offset, palette overflow) with failing
  exit code. Unit elevation (px per z-step) pinned in spec.
- Sort: z is tie-break AFTER (x+y), never added into it — x+y+z
  puts tall near objects behind short far ones.
- Terminology: 26.565° dimetric ≠ 30° true iso; reference rigs
  dimetric RotX 60°/RotZ 45° (true-iso 54.736°) for Sculta/Blender.
- Height as gameplay data: height map + per-level screen offset,
  height-aware picking searched highest-first (tall tile occludes
  cell behind), elevated side faces, traversal by height diff
  (diff>1 impassable, =1 cost) adapted to continuous movement/dash
  + stairs-only terrace transitions already locked.

## Rejected / already covered
Realtime-lighting wholesale, Phaser/RPG-Maker formats, paid
generation (fal/RetroDiffusion/Layer/SpriteCook), TexturePacker
paid route, skeletal/IK, platformer effectors,
multi-camera parallax default, MCP/editor-control machinery,
scripts/installs from any source. Already covered and not repeated:
camera follow, sorting/foot-box, palette/cluster/dither, vegetation,
VFX registry, icon grid/metaphor, typography tokens, atlas padding,
physics tuning, autotile basics, environment storytelling.
