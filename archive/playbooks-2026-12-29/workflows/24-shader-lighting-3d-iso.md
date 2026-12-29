# 24 — Shader & Lighting: HD-2D Cast in 3D Isometric Town

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: shader/lighting for HD-2D cast in 3D town under gl_compatibility. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** Elyra identity per D25 locked refs — **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn), purple scarf + inside lining (<15%)**; idle **0 floating crystals** (D24). The only live crystal weapon material is the Dual short pure-crystal daggers, separate combat layer (D26); Sword/Scythe/shard-orbit materials are paused/spec-ready. Shrine/world crystal props are environment, not Elyra identity. D27 guides/WARN (no hard RAM cap) govern resident cost.

> Summary: Renderer lock (fact-checked); 1. The look decision in one page; 2. Renderer feature matrix (Compatibility LOCKED; other columns = do-not-design-around); 3. Lighting architecture (the rig); 4. Shadows under an orthographic iso camera; 5. Pixel-style rendering: textures, resolution, AA; 6. Outlines; 7. Day/night system; 8. Emissive, crystals and glow; 9. Fog and atmosphere; 10. Occlusion fade (seeing Elyra behind roofs/walls); 11. Shader family catalogue (what to actually write); 12. Performance rules for shaders/lighting; 13. Implementation order (tickets); 14. QC checklist (per lighting/shader change); 15. Failure modes (seen in sources / project history); 16. Lighting deep dive — light as design (added 2026-12-27); Sources.

## Renderer lock (fact-checked)

`game/project.godot` sets `renderer/rendering_method="gl_compatibility"`
and `.mobile="gl_compatibility"`, features `("4.8", "GL Compatibility")`.
**gl_compatibility is LOCKED** — this file is written for Compatibility
only. Mobile (Vulkan) / Forward+ columns below are reference for what
NOT to design around; there is no renderer flip ticket.

- GPUParticles3D **does run** in Compatibility (transform-feedback
  path; verified in-build capture + Godot 4.7/4.8 reports). What it
  lacks: particle trails, sub-emitters, SDF colliders, and
  `emit_particle()` — design VFX without those; CPUParticles3D is the
  fallback for small counts. Per-effect Blazium proof still owed
  (owner: 24; evidence: capture + frame time, NOT RUN until recorded).
- No compute/RenderingDevice, no volumetric fog, no SDFGI/VoxelGI/
  SSR/SSIL, no FXAA/SMAA/TAA/FSR2, LDR colour. Texture compression per BOUNDARIES texture row (lossless cast/hero/UI; ASTC large tiling town) — ETC2-only claims elsewhere are superseded, verify in-build (41 CA1).
  Glow is the simplified Compatibility glow — cost it on device.
- Cast is HD-2D 2D sprites (256×384, 8/16-dir) in the 3D town:
  sprite lighting = shared-light tint/rim in the sprite shader or
  baked value + contact shadow; never a skinned-mesh toon shader.
  Dual daggers are separate combat-layer 2D sprites (0 idle crystals). Heraldry = #14101C field + small red cross (single spec);
  white=sanctuary, purple=corruption+Elyra scarf, red=danger+RED
  telegraphs.

## 1. The look decision in one page

Three viable families. Pick by prototype capture, not by taste in chat.

| Family | Recipe | Strengths | Risks |
|---|---|---|---|
| **A. Hybrid HD-2D `[Eclipsia proposal — recommended]`** | `StandardMaterial3D` Diffuse=Toon / Specular=Disabled for 3D town kit; 2D cast sprites (256×384, 8/16-dir) with shared-light tint/rim + contact shadow, Dual daggers as separate combat-layer sprites (D26, idle 0 crystals D24); pixel textures Nearest+mipmaps; selective outlines on props; vertex-colour AO; 1 shadowed directional + ambient/sky fill | Fast to author, materials inspectable by agents, day/night still works, cheap | Built-in toon gives one terminator step, softness tied to roughness `[Sourced]`; two material families must be colour-matched |
| **B. Full custom toon everywhere** | One spatial shader family with banded `light()`, coloured shadow tint, rim, dither-fade + outline variants for everything | Total control: bands, shadow colour, night tint in one place | Every material feature (alpha scissor, emission mask, vertex colour, fog, lightmap) must be reimplemented/tested; shader-variant and maintenance cost; easy to break lightmaps/decals |
| **C. Unshaded + baked vertex AO** | Unshaded materials, AO/gradient baked into vertex colours in Blender, fake blob shadows, emissive accents | Cheapest possible, very "pixel diorama", zero light cost | No real day/night, no lamp light on actors, flat at night, shadows don't ground combat; Neonyne already rejected "flat" repeatedly |

**Recommendation `[Proposal]`:** A, with custom shaders only
where they earn it (sprite shared-light, crystals, occluders). Revisit only if A/B
side-by-side captures at Briarford plaza show A cannot hit the palette.

Non-negotiables from Neonyne direction (memory/canon): strong contrast,
elements must not blend, consistent style family across cast, quality +
consistency are hard rules, no placeholders, real-Blazium-renderer
captures for visual verdicts (sent only when asked).

## 2. Renderer feature matrix (Compatibility LOCKED; other columns = do-not-design-around)

`[Sourced]` from Godot renderer overview (latest docs; Blazium 4.8 line
— verify each row we depend on):

| Feature | Mobile | Compatibility | Forward+ | Eclipsia consequence |
|---|---|---|---|---|
| Lighting model | Forward single-pass | Forward single-pass, shadowed lights multi-pass | Clustered forward | Compatibility: shadowed lights are multi-pass — cap shadowed lights |
| Omni/Spot per mesh | 8 + 8, 256/view | 8 + 8 (adjustable) | 512/cluster | Plaza lamp overlap is the budget, not total lamp count |
| DirectionalLights | 8 | 8 | 8 | Sun+moon possible; shadowed ones are the cost |
| LightmapGI | Supported | Render only, bake needs RenderingDevice | Supported | Bake in editor either way (not a desktop target) |
| VoxelGI / SDFGI / SSIL / SSR | ❌ | ❌ | ✔ | No realtime GI on Android. Bake or fake bounce |
| SSAO | ❌ | ✔ (newer) | ✔ | Do **not** design around SSAO; vertex/texture AO instead |
| Volumetric fog / FogVolume | ❌ | ❌ | ✔ | Atmosphere = depth/height fog + sprites (§9) |
| Depth + height fog | ✔ | ✔ | ✔ | Core atmosphere tool |
| Glow | ✔ | ✔ (simpler) | ✔ | Usable but costed (§8) |
| Tonemapping / adjustments | ✔ | ✔ | ✔ | Palette control point |
| MSAA 3D | ✔ + alpha-to-coverage | ✔, no alpha-to-coverage | ✔ | MSAA 2× candidate (§5) |
| FXAA / SMAA | ✔ | ❌ | ✔ | FXAA blurs pixel edges — test, don't assume |
| TAA / FSR2 | ❌ | ❌ | ✔ | No temporal smoothing for dither/shimmer |
| Screen / depth texture in shader | ✔ | ✔ | ✔ | Depth outlines possible; costed (§6) |
| Normal/roughness buffer | ❌ | ❌ | ✔ | **No normal-based screen outlines in Compatibility** |
| Compute shaders | ✔ | ❌ | ✔ | No compute in Compatibility; GPUParticles3D still runs (transform feedback), minus trails/sub-emitters/SDF/`emit_particle()` |
| Decals | ✔ 8/surface | ✔ 8/surface, 64/view (newer docs) | ✔ | Blob shadows / light pools / grime (§3) |
| Colour precision | RGB10A2 MDR | RGBA8 LDR | RGBA16F HDR | Emissive>1 + glow threshold behaves differently per renderer |
| Depth | 24-bit reverse-Z | 24-bit, no reverse-Z | 32-bit reverse-Z | Depth-shader maths from pre-4.3 tutorials is wrong on Mobile |
| CompositorEffects | ❌ | ❌ | ✔ | Post = fullscreen quad / Environment only |

Stencil buffer (Godot 4.5+): `BaseMaterial3D` Outline / X-Ray / Custom
modes and spatial-shader `stencil_mode`, supported on all backends,
documented as **experimental** (API may change) `[Sourced]`.
`[Verify in Blazium]` — if present in 0.9.149 it is the cleanest
Elyra-through-roof safety net (§10). Stencil writers render in the
transparent pass, so sorting rules apply `[Sourced]`.

## 3. Lighting architecture (the rig)

### 3.1 The rig `[Proposal]`

```
WorldEnvironment (Environment: sky/colour bg, ambient, fog, tonemap, glow?)
DirectionalLight3D "SunMoon"  — the ONLY shadowed light outdoors
[optional] DirectionalLight3D "Fill" — no shadows, low energy, opposite azimuth
OmniLight3D pool (≤3 active near camera) — lamps/forge/shrine, no shadows
Emissive materials + halo sprites — every other lamp/crystal
Decal blob shadows / light pools — grounding + fake lamp pools
Vertex-colour AO (Blender) + texture AO — contact grounding
LightmapGI (optional, static interiors / fixed-time areas only — §3.4)
```

- [ ] **One shadowed directional** is the sun by day and moon by night
  (§7). Shadowed omni/spot lights are banned outdoors by default;
  exceptions need a measured device pass `[Proposal]`.
- [ ] **Ambient is a design colour, not a leftover.** Sky ambient
  (`ambient_light_source` = Sky, `ambient_light_sky_contribution`)
  vs flat colour ambient: flat colour is more predictable for a
  palette-locked pixel look and cheaper to keyframe day/night
  `[Proposal]`. Test both in the prototype; lock one.
- [ ] **Fill light:** a second unshadowed directional from the
  camera-side at ~0.15–0.3× sun energy `[Proposal]` stops
  camera-facing walls going muddy in iso view (we always see the same
  two wall faces — if both are in shade the town reads flat).
  Alternative: raise ambient. Do not do both blindly; capture A/B.
- [ ] **Lamps:** emissive bulb + halo sprite + baked/decal light pool
  for all; real `OmniLight3D` only for the ≤2–3 nearest hero lamps,
  small range, distance fade on, shadows off `[Eclipsia proposal,
  consistent with workflow 08 sourced ranges]`. Pool/reuse light nodes
  as Elyra moves instead of one light per lamp post.
- [ ] **Interiors:** separate lighting state (dim ambient, warm omnis,
  no sun shadow reliance) swapped on enter, or LightmapGI bake if the
  interior is fixed-time. Decide per interior; never leak plaza sun
  settings indoors.
- [ ] **ReflectionProbes:** only if metallic/crystal materials need
  them; static probes, few, boxed to plaza/shrine. Pixel-style matte
  materials (roughness ~1, metallic 0) mostly don't `[Proposal]`.
- [ ] **Material defaults for pixel kit:** roughness 0.9–1.0,
  metallic 0, specular disabled/toon, diffuse toon (world) — PBR
  specular sparkle on nearest-filtered textures reads as noise
  `[Proposal]`.

### 3.2 Fake bounce / grounding (no GI under gl_compatibility)

- [ ] **Vertex-colour AO baked in Blender** on static kit (under
  eaves, wall bases, inside corners, prop undersides): exports via
  glTF `COLOR_0`, read as `COLOR` in shader / "Vertex Color > Use as
  Albedo" multiply in StandardMaterial `[Sourced pattern]`. Near-zero
  runtime cost; resolution limited by vertex density — subdivide or
  add loop cuts where AO must turn a corner.
- [ ] **Texture AO** only where vertex density can't carry it (door
  reveals, window frames); pack into albedo multiply at authoring time
  rather than a second texture sample `[Proposal]`.
- [ ] **Blob/contact shadows** under Elyra, NPCs, enemies: Decal
  (Compatibility: 8/surface cap, 64/view newer docs) or a simple dark quad with
  radial-gradient alpha, slightly above ground, `render_priority`
  sorted. Keeps actors grounded at night / in baked areas where the
  directional shadow is weak or absent; Godot docs explicitly cite
  blob shadows for mobile + lightmapped scenes `[Sourced]`.
  Quad is cheaper and renderer-proof; Decal conforms to steps/slopes.
  Prototype both on Briarford stairs.
- [ ] **Ground contact darkening** baked into ground texture/vertex
  colour under buildings/fences (macro AO) — this is part of "ground
  doesn't look flat", not decoration.

### 3.3 Light count discipline

Compatibility cap is **8 omni + 8 spot per mesh** (table above);
the practical cap is far lower. `[Proposal]` budgets
(validate in plaza worst-case, workflow 08):

| Item | Budget |
|---|---|
| Shadowed lights visible | 1 directional |
| Unshadowed directional | ≤1 fill |
| Real omni/spot affecting plaza meshes | ≤3 |
| Decals per ground mesh | ≤4 (cap 8) |
| Emissive-only lamps/crystals | unlimited count, capped screen area |

- [ ] Split very large ground meshes into chunks: one giant mesh
  intersects every lamp's range, so it pays for all of them and
  defeats culling `[Sourced pattern]`.
- [ ] Light `cull_mask` / layers: lamps don't light UI-layer or
  sky-layer objects; sun shadow casters exclude tiny props (§4).

### 3.4 LightmapGI vs dynamic day/night — decide once

Baked lightmaps are near-free at runtime and work on mobile, but are
completely static; `Dynamic` bake mode bakes indirect only and keeps
direct light/shadows realtime, allowing *subtle* light changes;
`Static` bakes direct+indirect (best perf, blurrier shadows, dynamic
objects cast no shadow from baked lights); hiding a light does **not**
exclude it from bake — use bake mode `Disabled` `[Sourced]`.

- [ ] If **full day/night cycle is core**: do not bake sun-dependent
  lightmaps for outdoors. Bake only neutral AO-ish indirect at low
  strength (`Dynamic` mode) or skip LightmapGI outdoors and rely on
  vertex AO + ambient keyframes `[Proposal]`. A noon-baked
  town at midnight looks wrong in a way no ambient tweak fixes.
- [ ] If an area is **fixed-time** (interior, dungeon, scripted night
  scene): LightmapGI `Static` is the cheapest quality available.
  Import: Light Baking = Static Lightmaps, UV2 generated on import,
  texel size set **before** MeshLibrary conversion `[Sourced]`.
- [ ] Two-lightmap-set day/night swap/blend: not a built-in Godot
  feature; custom blending is a research project, not a Ch1 task.
  `[Proposal]` Reject for Chapter 1.
- [ ] Lightmap probes: dynamic actors in baked areas need probes or
  they shade wrong; check Elyra walking plaza→interior transition.

**[gate 24 G1]** Lighting architecture recorded: renderer, ambient mode,
fill on/off, lamp strategy, lightmap policy per area type. No town
lighting built twice.

## 4. Shadows under an orthographic iso camera

Iso is a gift: fixed angle, fixed distance, small visible ground area.
Shadow settings should exploit that instead of copying open-world FPS
defaults (PSSM 4 splits over 100 m).

- [ ] **Mode:** `directional_shadow_mode = Orthogonal` (single cascade)
  `[Proposal]` — PSSM splits exist for perspective frustums;
  ortho view has uniform texel need across screen. Fallback:
  Parallel 2 Splits if orthogonal shows edge artefacts in capture.
  `[Verify in Blazium]` enum names/behaviour.
- [ ] **Max distance:** `directional_shadow_max_distance` = visible
  ground diagonal + caster-height margin, not 100. Worked example
  `[Proposal]`: camera size (ortho height) **~9 m (P0 working lock, pitch −35.264°/
  yaw 45°)**, 16:9 → visible width ≈21 m, ground diagonal ≈24 m;
  shadow distance ~30–38 m covers tall casters at frame edge. Recompute from the
  locked camera size (workflow 01) and record the maths.
- [ ] **Atlas size:** start 2048 (`rendering/lights_and_shadows/
  directional_shadow/size`), positional atlas 2048 `[Sourced example
  in workflow 08]`. Shadow texel size ≈ shadow frustum width / 2048;
  at ~32 m coverage that's ~1.6 cm/texel — crisp at iso zoom. 4096 only
  if capture shows blockiness *and* device frame time allows.
- [ ] **Softness:** PCF filter quality project setting; PCSS
  directional is Forward+-only `[Sourced]` — don't design for
  contact-hardening. Pixel look tolerates (even likes) harder shadows;
  `shadow_blur` small. Test hard vs soft in capture: hard shadow
  edges + toon terminator = coherent style `[Proposal]`.
- [ ] **Bias:** tune `shadow_bias` + `shadow_normal_bias` at gameplay
  zoom on Briarford roofs/ground: acne (stripes) → raise normal bias
  first; peter-panning (shadow detached from feet/wall base) → lower.
  Normal bias thins shadows `[Sourced]`. Record final values; bias is
  scale-dependent, recheck if kit scale changes.
- [ ] **Shadow colour:** `shadow_color`/opacity — never pure black.
  Purple-black (#14101C family)/violet shadow tint is core dark-fantasy palette; blue/navy allowed (PB-D4), telegraphs stay RED (PB-D5)
  `[Proposal]`; keep shadowed areas readable (telegraphs
  must read in shadow, workflow 07).
- [ ] **Casters:** `cast_shadow` off for tiny props, grass tufts,
  particles, Dual daggers (emissive-look), halo sprites, faded occluders'
  *visible* mesh handling per §10 (shadow stays solid). Shadow-only
  simplified meshes (`cast_shadow = Shadows Only` proxy) for hero
  buildings if triangle count in shadow pass is measured hot.
- [ ] **Receivers:** ground + roofs + walls receive; ensure material
  isn't `unshaded` (unshaded receives no shadow) on anything that
  must ground actors.
- [ ] **Shimmer test:** camera pans slowly across plaza; shadow edges
  must not crawl/swim. If they do: check shadow distance tightness,
  atlas size, and whether shadow camera texel snapping exists in
  Blazium `[Verify in Blazium]` before adding shader hacks.
- [ ] **Night:** moon shadow = same directional, lower energy, cooler
  colour, maybe softer/longer. Shadow must still ground Elyra;
  blob shadow (§3.2) carries readability if moon shadow is faint.

**[gate 24 G2]** Shadow capture set passes independent QC: plaza noon,
plaza night, alley (acne check), stairs (bias check), slow pan
(shimmer check), combat in shadow (telegraph readability).

## 5. Pixel-style rendering: textures, resolution, AA

Two different things both called "pixel look" — don't conflate:

**Route 1 — Native-res 3D + pixel textures `[Eclipsia proposal,
default]`:** render at the 52 §9.1 preset scale (Medium 0.67 default; design range 0.67–0.85),
pixel-art textures with Nearest filtering + mipmaps, toon banding,
selective outlines. Crisp, readable telegraphs/UI, scales to 120 FPS
target. Pixel-ness comes from texture texel density (workflow 04,
128 px/m locked, PB-D7) + palette + banding.

**Route 2 — Low-res render + nearest upscale:** SubViewport at e.g.
480×270 / 640×360, integer upscale, UI outside at native res
`[Sourced pattern]`. Strong retro pixel grid, huge fill-rate saving,
but: sub-pixel camera motion causes swimming/jitter unless camera is
snapped to the texel grid with sub-pixel compensation slide
`[Sourced]`; moving actors must snap too or slide against world;
telegraphs/text in 3D get chunky; phone aspect ratios break integer
scaling (letterbox or non-integer = uneven pixels).

- [ ] Prototype Route 2 as an A/B capture only; adopt only if it
  clearly beats Route 1 *in motion* on the POCO X6 Pro and a weaker
  phone, at phone aspect. Screenshot-only verdict is invalid here.
- [ ] Texture filter: Nearest + mipmaps on 3D pixel textures
  (shimmer at iso distance is worse than slight softness — workflow
  01). Anisotropy: test 2×/4× on ground plane at iso angle; ground
  is the most oblique surface and benefits most; cost is bandwidth.
- [ ] MSAA 3D 2× `[Eclipsia proposal start]`: geometry edges clean,
  no blur, tile GPUs handle MSAA well; alpha-scissor foliage has no alpha-to-coverage in Compatibility —
  it stays aliased or uses alpha-hash. No FXAA/SMAA/TAA in
  Compatibility; MSAA + resolution scale are the only AA levers.
- [ ] **Vertex snapping (PSX wobble): reject** `[Proposal]`.
  It fights iso readability, roof lines and telegraph precision.
  Pixel style ≠ PS1 instability for Eclipsia.
- [ ] **Palette quantization / colour banding post:** fullscreen quad
  shader quantizing to palette steps + ordered dither can unify
  materials, but costs a fullscreen pass, bands fog/sky gradients,
  and can destroy emissive gradation. `[Proposal]` Prefer
  palette discipline at authoring (workflow 04) + toon bands; test
  quantization only as an optional High-tier flavour, never load-bearing.
- [ ] Debanding (Mobile ✔ `[Sourced]`): enable if sky/fog gradients
  band on device; check it doesn't soften pixel edges.

## 6. Outlines

Outline *everything* is the fastest way to double draw calls and turn
Briarford into a colouring book. Outline by gameplay job:

| Subject | Outline? `[Proposal]` |
|---|---|
| Elyra | Baked into sprite (selout) + occlusion safety (§10) — never hull |
| Enemies (combat) | Yes, thin, dark; telegraph colour must win over outline |
| Interactables / pickups | Yes or emissive rim, state-driven |
| NPCs | Optional thin; decide from cast capture |
| Buildings/props | No hull outline; bevelled edges + AO + texture edge darkening + roof/wall value separation |
| Ground/terrain | Never |

Methods compared:

1. **Inverted hull (next pass / Grow):** second pass, `cull_front`,
   unshaded, vertices pushed along normals (`VERTEX += NORMAL *
   thickness`, or StandardMaterial Grow + Cull Front) `[Sourced]`.
   Works all renderers. Costs: mesh drawn twice (draw calls + vertex
   cost), hard-edged meshes split at corners (split normals) unless
   smooth normals are baked (e.g. into vertex colour) `[Sourced]`,
   world-unit thickness thins with distance (ortho fixed distance
   makes this mostly moot — another iso gift).
2. **Stencil outline (4.5+):** `STENCIL_MODE_OUTLINE` writes stencil,
   grown copy draws ring where stencil differs; no inner lines
   `[Sourced]`. Still a second draw; experimental API; transparent-
   pass sorting. `[Verify in Blazium]`
3. **Depth-only screen outline:** fullscreen pass, Sobel/Roberts on
   `hint_depth_texture`; catches silhouettes + creases, one pass for
   whole scene, but: normal buffer unavailable in Compatibility so crease
   detection is depth-only `[Sourced]`, fullscreen cost at native res,
   outlines buildings/ground too unless masked, depth maths must be
   no reverse-Z in Compatibility — depth maths must match, ortho depth distribution needs care.
4. **Baked edge darkening:** texture/vertex-colour darkening near
   edges + bevel geometry catching light. Zero runtime cost, no
   silhouette against busy background.

**Recommendation `[Proposal]`:** Method 1 (or 2 if verified)
for Elyra/enemies/interactables only; Method 4 for world. Outline
colour = very dark desaturated violet/near-black from palette, never
pure black; thickness tuned at gameplay zoom (~1.5–2.5 px screen
equivalent), constant because ortho distance is fixed. 2D cast sprites: outline is baked into the sprite / alpha edge, never a hull (no skeleton/weights on cast); Dual daggers get emissive-look rim instead of hull (D26).

- [ ] Outline pass: `shadows_disabled`, unshaded, fog handling
  decided (outline fading with fog or popping?) — test at plaza edge.
- [ ] Occluded Elyra: outline alone doesn't show through roofs;
  pair with §10 (dither fade and/or stencil X-ray).
- [ ] Count outline draw calls in budget: every outlined mesh = +1
  draw call + shadow-pass exclusion check.

**[gate 24 G3]** Cast lineup capture (Elyra + NPC + enemy + prop) at
gameplay zoom, day + night, passes independent QC for separation
against plaza ground/roofs. Makers don't self-QC.

## 7. Day/night system

### 7.1 Design rules `[Proposal]`

- **One clock, keyframed states** (72 owns clock/weather gameplay, 108 celestial state; Ch1 = fixed daytime, 108 §2 — cycle below is later-chapter proposal), not free-running astronomy:
  Dawn / Day / Dusk / Night (+ scripted states: Eclipse, corruption
  surge, interior). Gameplay areas may lock a state; open world
  transitions slowly. Chapter 1 Briarford: decide locked-time vs
  cycle before lighting the town (see §3.4).
- **Sun azimuth stays in a readable arc.** Full 360° rotation sweeps
  shadows across streets and eventually lights the camera-facing
  walls from behind/below. Rotating the light alone also lights the
  scene from under the ground at night and leaves a daytime sky —
  energy must go to 0 below horizon and sky/ambient must be driven
  from the same clock `[Sourced failure mode]`.
- **Iso readability beats realism:** shadow direction should ground
  objects and reveal street layout at every state; if dusk shadows
  hide telegraphs, dusk is wrong, not the telegraphs.

### 7.2 What the clock drives (single source of truth)

One `DayNight` controller (autoload or level node) interpolating
keyframes; everything else reads it. No per-material time logic
scattered in scenes.

| Channel | Dawn | Day | Dusk | Night |
|---|---|---|---|---|
| Sun/moon elevation | low | high | low | moon mid |
| Directional colour | warm rose | neutral-warm white | amber/violet | pale white-violet (moon) |
| Directional energy | 0.5–0.8 | 1.0–1.2 | 0.4–0.7 | 0.25–0.45 |
| Ambient colour/energy | warm-violet low | pale neutral | violet low | purple-black #14101C family, low but readable |
| Sky top/horizon | rose/violet | pale white/violet | violet/amber | purple-black #14101C/pale violet |
| Fog colour/density | pale rose | pale violet-white, thin | violet, thicker | purple-black, thicker |
| Emissive/lamp factor | 0.6 | 0.15 (off-ish) | 1.0 | 1.0 |
| Real lamp lights | some | off | on (pooled) | on (pooled) |
| Shadow tint/opacity | soft violet | desaturated violet | deep violet | faint purple-black |

Values are `[Proposal]` starting points for capture tuning,
not sourced constants. Sky: `ProceduralSkyMaterial` keyframed
(top/horizon/ground colours) or custom sky shader; iso camera sees
little sky — sky mostly matters as ambient/reflection source and at
frame edges/cliffs. Don't spend a ray-marched cloud shader on a
camera that looks at roofs `[Proposal]`. Stars/moon disc:
cheap sky-shader points or a backdrop; only if frame edge shows sky.

### 7.3 Shader plumbing

- [ ] **Global shader uniforms** for shared state: `night_factor`
  (0–1), `emissive_boost`, `fog_tint`, wind, player position (for
  occlusion/cutaway). Declared `global uniform` in shader, registered
  in Project Settings > Shader Globals, set via
  `RenderingServer.global_shader_parameter_set()` `[Sourced]`.
  One call updates every material; no scene-tree hunting.
- [ ] **Instance uniforms** for per-object state (occlusion fade
  amount, hit flash, outline highlight): `instance uniform`,
  set per node without duplicating shared materials; max 16 per
  shader `[Sourced]`.
- [ ] Emissive windows/lamps/crystals scale by `night_factor` in
  shader or material energy — windows lit at noon looks broken.
- [ ] Transition duration + easing recorded; state changes during
  combat/cutscene follow story rules, not just clock.
- [ ] Save/load: clock state is saved state (workflow 20); loading
  into night must restore lamp/emissive state, not just sun angle.

**[gate 24 G4]** Four-state capture set (same plaza camera): Dawn/Day/
Dusk/Night + transition video/pan. Telegraphs, Elyra silhouette and
NPC faces readable in all four; no under-ground lighting; no daytime
sky at midnight; blue/navy allowed (PB-D4), night palette stays purple-black/violet by choice.

## 8. Emissive, crystals and glow

Emission adds to final image, unaffected by scene lighting, and does
not light neighbours without GI `[Sourced]` — fake spill with decal
light pools / halo sprites / pooled omni (§3).

- [ ] **Dual crystal daggers (D26, combat layer only; idle hidden, 0 floating crystals D24):** emissive-look material +
  fresnel-ish rim in custom shader + small additive halo sprite;
  energy keyed to attack/ultimate state. No per-dagger dynamic light;
  ultimate may borrow one pooled omni, measured `[Proposal]`.
- [ ] **Glow/bloom (Environment):** Compatibility supports simplified glow `[Sourced]`
  but it's a multi-level fullscreen cost and Mobile colour precision
  is LDR — emissive>1 threshold behaviour differs from Forward+.
  `[Proposal]` Default OFF; fake glow first. Enable only
  with: threshold above lit-surface values (only emissive blooms),
  few levels, High tier only, device-measured. Bloom over pixel
  textures smears the pixel grid — capture must prove it helps.
- [ ] Emissive masks: one mask texture (or vertex-colour channel)
  per hero asset (windows, shrine runes, forge) instead of separate
  emissive meshes where draw calls matter; separate mesh where
  state toggling matters.
- [ ] Corruption emissive: distinct hue family from Elyra's white/
  red crystal identity and from lamp amber — colour language is
  gameplay information. Never in Briarford plaza (canon).
- [ ] Night emissive must not blow out to white blobs on phone OLED/
  LCD; check on device, not editor monitor.

## 9. Fog and atmosphere

Volumetric fog is Forward+-only `[Sourced]`. Compatibility atmosphere =
depth fog + height fog + sprites + colour grading.

**Ortho warning:** depth fog measures distance from camera. Under an
orthographic iso camera, ground-plane depth varies diagonally across
frame (far corner farther than near corner), so depth fog becomes a
diagonal gradient across the town — usable as aerial perspective if
subtle, broken-looking if strong `[Eclipsia proposal analysis —
verify in capture]`.

- [ ] Prefer **height fog** for valley/mist pooling (fog below a
  world Y) + very subtle depth fog for distance softening; or custom
  fog in world shader family keyed to world position/distance from
  Elyra. Built-in fog applies to StandardMaterial automatically;
  custom shaders must handle fog explicitly or opt out consistently
  — mixed fog behaviour between material families is a visible seam.
- [ ] Fog mode: exponential (density) vs depth (begin/end/curve)
  `[Sourced options]`; depth mode with begin beyond plaza, end at
  streaming edge hides pop-in at view border.
- [ ] `fog_sky_affect`: sky fully fogged (1.0) vs sky visible (0.0)
  `[Sourced]`; iso frame-edge sky should match fog colour or the
  town floats on a hard horizon line.
- [ ] `fog_sun_scatter` / sun colour: dawn/dusk glow toward sun
  azimuth; subtle or it washes palette.
- [ ] **Mist sprites:** few large, very low-alpha, slow-drifting
  quads in alleys/hollows at dawn/night; overdraw-capped (workflow
  08), depth-fade to avoid hard intersections with walls. Additive
  mist at night = grey soup; use normal blending, purple-black.
- [ ] Fog colour is keyframed by DayNight clock (§7.2) — fog that
  stays noon-pale at midnight is the classic tell.
- [ ] Interiors/dungeons: fog off or local height fog; never inherit
  plaza fog through a doorway transition without a fade.

## 10. Occlusion fade (seeing Elyra behind roofs/walls)

Layered, cheapest first (extends workflow 01 §7):

1. **Level design:** tall geometry far side, low fences camera side,
   shallow overhangs. Cheapest fix is not needing the system.
2. **Roof/wall separation:** roofs as separate meshes/materials from
   walls so only roof fades; whole-house fade only when Elyra is
   inside/behind fully.
3. **Detection:** raycast camera→Elyra (feet/chest/head), require
   2-of-3 blocked briefly (~0.2 s pattern) to avoid lamp-post flicker
   `[Sourced pattern, workflow 01]`. Physics layers: occlusion ray
   mask only hits occluder layer.
4. **Fade rendering — dither, not alpha blend** `[Proposal]`:
   Bayer 4×4 ordered dither discard (screen-door) driven by instance
   uniform `fade_amount`; stays in opaque pass, writes depth, no
   sorting artefacts, matches pixel style. Alpha-hash transparency
   mode is the built-in cousin (dithered, can cast shadows
   `[Sourced]`). Costs: `discard` can hurt tile-GPU early-z; only
   occluder materials carry it, and only while fading if variant
   switching is feasible. Pattern must be screen-space stable
   (no swimming while camera pans) — test in motion.
   Alternative cutaway hole (round dithered hole around Elyra) keeps
   more building visible; more shader complexity. Prototype whole-
   roof dither first.
5. **Shadow stays solid** while faded `[Sourced pattern]` — dithered
   shadow = checkerboard floor. If fade shader's discard also runs
   in shadow pass, add shadow-only proxy mesh or material variant.
6. **X-ray safety net:** Elyra stencil X-ray silhouette
   (`STENCIL_MODE_XRAY`, flat colour where depth test fails
   `[Sourced]`) or depth-test-disabled outline pass, subtle alpha/
   colour, so combat behind a tree never loses her. `[Verify in
   Blazium]` stencil availability; fallback = always-on-top outline
   mesh copy (sorting risks, test).
7. **Enemies/telegraphs** behind occluders follow combat readability
   rules (workflow 07): telegraph visible or enemy not allowed to
   attack from full occlusion — design rule, not shader rule.

- [ ] Shared-material safety: fade via instance uniform or duplicated
  material; mutating a shared material fades the whole street.
- [ ] Fade in/out speed, hysteresis (don't strobe at roof edge),
  multiple occluders in a row, interior entry/exit all tested.
- [ ] GridMap tiles: per-tile fade is not natural; hero buildings
  free-placed (workflow 01) partly for this reason.

**[gate 24 G5]** Occlusion test scene passes: behind house, inside
house, behind tree, behind market stall, two buildings in a row,
enemy behind house, slow pan along roof edge (no strobe/swim).

## 11. Shader family catalogue (what to actually write)

Keep the family small. Every shader = compile time, variants,
maintenance, QC surface.

| Shader | Used by | Key features | Cost notes |
|---|---|---|---|
| `world_toon` (or StandardMaterial Toon) | Buildings, props, ground | Albedo nearest, vertex-colour AO multiply, emission mask optional, alpha-scissor variant for foliage | 1 texture sample ideal; no screen/depth reads |
| `sprite_shared_light` (quad shader, 04 SL1–SL8) | Elyra, cast, enemies (2D sprites) | Shared-light tint/rim, clamped response, hit-flash instance uniform; outline baked in sprite | One quad/actor; no hull, no skeleton |
| `crystal` | Dual daggers (D26), shrine/world crystal props | Emissive + rim + pulse (global time/night), alpha-scissor or opaque | Additive halo separate, capped |
| `outline_hull` | 3D props/interactables next pass (cast outline is baked in sprite) | Unshaded, cull_front, normal push | +1 draw call per outlined mesh (BOUNDARIES pointer) |
| `occluder_fade` | Roofs/walls variant of world | Bayer dither discard, instance `fade_amount` | Discard cost; occluders only |
| `sky_gradient` (or ProceduralSky) | Sky | Keyframed gradient, stars/moon optional | Frame-edge only; keep cheap |
| `mist_sprite` / halo | Atmosphere, lamps | Soft alpha, depth fade | Overdraw cap |
| (optional) `post_palette` | Fullscreen quad | Quantize + dither | Fullscreen pass; High tier only |

Custom toon `light()` skeleton `[Eclipsia proposal — own code,
verify built-ins in Blazium]`:

```glsl
shader_type spatial;
render_mode cull_back, specular_disabled;

uniform sampler2D albedo_tex : source_color, filter_nearest_mipmap;
uniform vec3 shadow_tint : source_color = vec3(0.35, 0.38, 0.55);
uniform float band_threshold : hint_range(0.0, 1.0) = 0.35;
uniform float band_softness : hint_range(0.01, 0.2) = 0.04;
uniform float rim_strength : hint_range(0.0, 1.0) = 0.25;
instance uniform float hit_flash = 0.0;

void fragment() {
    vec4 tex = texture(albedo_tex, UV);
    ALBEDO = tex.rgb * COLOR.rgb; // vertex-colour AO / tint
    ROUGHNESS = 1.0;
    EMISSION = ALBEDO * hit_flash;
}

void light() {
    float ndl = max(dot(NORMAL, LIGHT), 0.0);
    float lit = ndl * ATTENUATION; // ATTENUATION carries shadow+falloff
    float band = smoothstep(band_threshold - band_softness,
                            band_threshold + band_softness, lit);
    vec3 ramp = mix(shadow_tint, vec3(1.0), band);
    // LIGHT_COLOR includes energy * PI; divide by PI. ALBEDO is
    // multiplied by the engine afterwards — do not multiply here.
    DIFFUSE_LIGHT += ramp * LIGHT_COLOR / PI;
    float rim = pow(1.0 - max(dot(NORMAL, VIEW), 0.0), 3.0);
    SPECULAR_LIGHT += rim * rim_strength * band * LIGHT_COLOR / PI;
}
```

Notes: `light()` is called for every light in every pixel; use `+=`
so lights add `[Sourced]`. `vertex_lighting` render mode disables
`light()` `[Sourced]` — don't combine. Ambient/sky contribution is
added by engine outside `light()`; if shadow tint + ambient double-
darkens, tune ambient down or tint up — capture decides. Fog,
lightmap and decal interaction with custom shaders must be tested
per family; StandardMaterial gets them free, custom may not.

Outline next-pass skeleton:

```glsl
shader_type spatial;
render_mode unshaded, cull_front, shadows_disabled;
uniform vec3 outline_color : source_color = vec3(0.05, 0.04, 0.09);
uniform float thickness = 0.015; // world units; ortho = stable
void vertex() { VERTEX += NORMAL * thickness; }
void fragment() { ALBEDO = outline_color; }
```

Hard-edged meshes split this outline at corners `[Sourced]` — cast sprites never use hulls (outline baked in); blocky props stay un-outlined (§6) or need
smooth normals baked into vertex colour and read in `vertex()`.

Dither fade core (inside occluder fragment):

```glsl
instance uniform float fade_amount : hint_range(0.0, 1.0) = 1.0; // 1=solid
// 4x4 Bayer threshold from screen position; discard below fade level.
float bayer(vec2 p) { /* ordered matrix lookup */ }
void fragment() {
    if (fade_amount < bayer(FRAGCOORD.xy)) discard;
    // ... normal world shading
}
```

## 12. Performance rules for shaders/lighting

Extends workflow 08; shader-specific discipline:

- [ ] **Texture samples per fragment:** world/actor ≤2 (albedo +
  optional emissive mask), crystal ≤1. Every sample is bandwidth on
  tile GPUs. No normal maps on pixel kit by default (they fight
  nearest-filter pixel look and cost samples + tangents); bevel
  geometry + AO carries form `[Proposal]`.
- [ ] **No screen/depth texture reads** in world/actor shaders.
  Refraction, soft particles, depth outlines are fullscreen-cost
  features needing individual justification + device measurement.
- [ ] **Branching:** uniform branches (same for all pixels) OK;
  per-pixel dynamic branches with texture reads inside = avoid.
- [ ] **Discard:** alpha-scissor foliage + dither fade only; tight
  alpha margins on foliage cards to cut overdraw.
- [ ] **Transparency:** sorted, unbatched, overdraw. Split meshes so
  only truly transparent part uses transparent material `[Sourced]`.
  Halo/mist/trail screen area capped, pooled.
- [ ] **Next-pass outlines double draw calls** for outlined meshes;
  count them. Instanced/MultiMesh props: outline pass breaks
  instancing assumptions — test before outlining instanced kit.
- [ ] **Shader variants:** each render-mode/feature toggle
  (alpha scissor, emission, fade) is a variant; keep family small
  (§11), prewarm combat materials before fights (first-use hitch).
- [ ] **Vertex cost:** hull outlines (props only) + shadow + main pass;
  cast sprites are quads — keep shadow casters simplified.
- [ ] **Resolution scale** is the big lever: preset ladder owned by
  52 §9.1 (Medium 0.67; BOUNDARIES design range 0.67–0.85), bilinear
  (FSR Forward+-only, unavailable); UI native. No second ladder here. Pixel textures tolerate
  scale-down better than PBR detail — use that.
- [ ] **Quality tiers** map to: resolution scale, MSAA 2×/off,
  shadow atlas 2048/1024, shadow distance, real lamp count,
  glow on/off, mist count, sprite outline baked in (no runtime toggle).
  Renderer itself is not a runtime setting `[Sourced]`.

**[gate 24 G6]** Device proof (workflow 08 method): Briarford plaza
worst case — Elyra + max enemies + ultimate + NPCs + lamps at night —
on POCO X6 Pro **and** a weaker mid-range phone, release build,
sustained minutes (thermals), frame time + draw calls recorded.
Editor numbers prove nothing about Android; proof = gl_compatibility on device.

## 13. Implementation order (tickets)

1. **P0 Renderer lock** (24 G0): gl_compatibility is LOCKED — capture in it, record; no flip.
2. **P0 Lighting prototype scene:** one street corner (house, roof,
   lamp, well, tree, Elyra stand-in, enemy stand-in) with rig §3,
   four day/night states, A/B: Standard-Toon town vs sprite shared-light,
   ambient sky vs colour, fill on/off, MSAA 2× vs none,
   Route 1 vs Route 2 pixel rendering. Capture set → independent QC.
3. **P1 Shadow tuning** (24 G2) on prototype, then plaza.
4. **P1 Outline + occlusion** (24 G3, 24 G5): hull/stencil verify, dither
   fade, X-ray fallback.
5. **P1 DayNight controller** (24 G4): keyframes, global uniforms,
   emissive/lamp coupling, save/load state.
6. **P2 Fog/atmosphere + emissive/glow decision** (§8–9) with
   device A/B for glow.
7. **P2 Quality tiers + device proof** (24 G6), then lock values into
   project settings + this file's appendix.

Do not build Briarford-wide lighting before P0 prototype passes;
relighting a town is the expensive version of this lesson.

## 14. QC checklist (per lighting/shader change)
> Gate status 2026-12-28: NOT RUN until run; owner: 24 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

- [ ] Real Blazium renderer captures, phone aspects only (16:9 + tall 20:9; mobile-only, no desktop schema)
- [ ] Day + dusk + night (not just noon)
- [ ] Gameplay zoom (not editor close-up) + slow camera pan (shimmer)
- [ ] Elyra/enemy/telegraph readability in shadow and behind roof
- [ ] Shared-material check: fade/flash affects one object only
- [ ] Draw calls + frame time in worst view, release build, device
- [ ] No Mobile/Forward+-only feature silently absent in gl_compatibility
- [ ] Palette: shadow tint, outline, fog, emissive hues from palette
- [ ] Independent QC (maker ≠ checker), PASS/FAIL/NOT RUN recorded

## 15. Failure modes (seen in sources / project history)

- Tuning on any other renderer, shipping gl_compatibility — look changes,
  features vanish silently.
- Rotating sun only for day/night → daytime sky at midnight, light from
  under ground `[Sourced]`.
- Every lamp a shadowed omni → atlas thrash, thermal throttle.
- Outline everything → doubled draw calls, colouring-book town.
- Normal-buffer screen outline designed, then discovered Compatibility has
  no normal buffer `[Sourced]`.
- Pre-4.3 depth shader maths on Mobile reverse-Z → broken outlines/
  soft particles.
- Lightmap baked at noon + dynamic night → glowing noon town at
  midnight; hiding lights doesn't exclude them from bake `[Sourced]`.
- Alpha-blend building fade → sorting artefacts, shadow disappears
  or dithers; shared material fades whole street.
- Bloom over pixel textures → smeared grid, washed palette.
- Depth fog strong under ortho → diagonal gradient across town.
- FXAA on pixel art → blurred texels, "muddy" verdict.
- Custom shader forgetting fog/lightmap/decal handling → seam
  between material families at plaza edge.

## 16. Lighting deep dive — light as design (added 2026-12-27)

§§1–15 own the rig/shader mechanics. This section owns *placement and
meaning*: where light goes, what it tells the player, and how a lit
scene is judged. 52 owns renderer cost, 30 palette/colour law, 72
weather/clock gameplay, 15 VFX, 06 map layout. All numbers
`[Proposal]` until Briarford capture + device proof.

### 16.1 Value first, colour second

- [ ] Lighting is value design first: a scene that reads in greyscale
  at phone thumbnail size survives any palette `[Sourced practice]`.
  Judge every lighting state greyscale + blurred before colour.
- [ ] One focal point per screen: highest local contrast + warmest/
  most saturated accent sit there (sanctuary, objective, Elyra in
  combat); everything else calmer. If the brightest spot is a random
  prop, lighting is sending a false signal `[Sourced practice]`.
- [ ] Value bands per plane (proposal, L* 0–100): night background
  15–30, midground 20–40, foreground frame 5–15 silhouette, focal
  70–95; day background 70–90, midground 45–65, foreground 25–40.
  Avoid >5% pure black/white pixels unless intentional.
- [ ] Key:fill ratio is the mood dial: ~2:1 soft day, ~4:1 dramatic
  hero/combat, 8:1+ noir/corruption pockets. Fill that lets you see
  everything equally has flattened the scene — reduce fill, don't
  raise key. Rim/back edge separates Elyra/enemies from ground;
  in iso, rim comes from actor shader (§11), not a placed light.
- [ ] Hue-shift shadows toward purple-black/violet (blue/navy allowed, PB-D4; shadow family by palette choice) and highlights warm;
  never just darken albedo. Corruption purple vs dark #14101C heraldry at
  night separates by value/shape/motion, not hue alone (30 §4.9).

### 16.2 Practicals: motivated light pools

- [ ] Every real light has a visible source (lamp, window, forge,
  shrine crystal) and every bright emissive source implies spill
  (pool decal / halo / pooled omni, §3). Unmotivated light reads
  as a bug in a palette-locked game.
- [ ] Pools with quiet dark gaps between them; uniform brightness
  kills depth. ≤3–5 practicals competing per screen; secondary
  pools guide along streets/paths toward plaza/objective (06 owns
  layout, light confirms it).
- [ ] Temperature language: warm practicals ~2200–3200 K feel
  (amber) = safety/home/food; cool ambient/moon = world/danger;
  white crystal = Elyra/sanctuary only; purple = corruption;
  red = danger/telegraph. Never spend a meaning colour on decor.
- [ ] Flicker only where flame exists, subtle amplitude, never on
  telegraphs/sanctuary crystal (steady = safe). Flicker is a
  shader/material energy wobble, not a moving light node.
- [ ] Windows: lit = occupied/alive, dark = empty/asleep; window
  state follows NPC schedule (47) and night_factor (§7), not
  per-house hand toggles scattered in scenes.

### 16.3 Light as gameplay information

- [ ] Telegraphs, Elyra silhouette, enemy tells readable in every
  state incl. full shadow and dusk (G4); if a state hides them,
  the state is wrong. Combat pockets get a readability floor:
  ambient/shadow opacity never below the capture-proven minimum.
- [ ] Sanctuary = steady white-crystal pool visible before arrival
  (navigation beacon, 46); corruption areas dim/desaturate ambient
  and steal warm practicals before any purple emissive appears —
  dread by subtraction, plaza ban still absolute (canon).
- [ ] Interactables/objective get slightly warmer/stronger pool or
  rim, not a floating marker flood (31/46 signalling rules).
- [ ] Damage/ultimate light borrowing (§8) is brief, capped, and
  never whites out telegraphs; hit-flash is material, not light.

### 16.4 Region & interior lighting identity

- [ ] Each region gets a lighting card (key angle/colour, ambient,
  fog, practical temperature, shadow tint) within the one rig —
  West battlefield grey-amber, South warm-green shade, East forge
  orange/pale stone, North pale white-violet, Center ruined divine
  white/grey (proposals; canon culture wins). Same rig, different
  keyframes — never per-region shader forks.
- [ ] Interior/exterior transition: swap Environment + ambient +
  lamp pool on threshold with short fade; doorway shows interior
  warmth before entry (invitation) or darkness (warning) by design.
  No plaza sun leaking indoors, no interior fog leaking out (§9).
- [ ] Weather (72) modulates this rig (overcast = fill up/key down/
  shadows soft; rain = practical pools stronger, ground darker);
  weather never adds shadowed lights.

### 16.5 Placement & validator rules

- [ ] Distance Fade on every omni/spot; range as small as readable
  (cost grows with range² overlap); exceeding per-mesh light limits
  pops lights in/out during camera move `[Sourced]`. Chunk ground
  so one mesh never intersects every lamp (§3.3).
- [ ] Cull masks: lamps don't light sky/UI layers; cull-masked
  objects still cast shadows unless cast_shadow set `[Sourced]` —
  validator checks both, not one.
- [ ] Automated scene lint (41/58 machinery, code QC): per-chunk
  real-light count, shadowed-light count = 1 directional outdoors,
  omni range/attenuation within card, emissive screen-area cap,
  no Forward+-only feature flags, Environment values match the
  area lighting card, night_factor wiring present on emissives.
- [ ] Golden captures: permanent Briarford plaza + street + interior
  scenes, 4 states × greyscale/colour, phone aspect; re-baseline
  only by checker (58). Lighting change without capture diff =
  not done.

**[gate LT1–LT5, all NOT RUN]** LT1 greyscale focal test (find
objective/Elyra <1 s at phone size, 4 states) · LT2 practical audit
(every light motivated, ≤5 competing pools/screen) · LT3 combat
readability floor in shadow/dusk/night · LT4 interior transition
no-leak capture · LT5 device worst-case night plaza (24 G6 method).
Open: glow on/off, ambient sky-vs-colour, fill on/off — all owed
to P0/P1 prototype capture, not decided here.


## Sources

- Godot renderer overview (feature matrix, Mobile vs Compatibility vs
  Forward+): https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html
- Godot spatial shaders (`light()`, ATTENUATION, render modes):
  https://docs.godotengine.org/en/4.3/tutorials/shaders/shader_reference/spatial_shader.html
- Godot StandardMaterial3D (toon diffuse, Grow outline, emission,
  transparency/alpha-hash, stencil 4.5+):
  https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- Godot LightmapGI (bake modes, static/dynamic, mobile):
  https://docs.godotengine.org/en/4.2/tutorials/3d/global_illumination/using_lightmap_gi.html
- Godot decals + blob shadows (Mobile 8/surface):
  https://docs.godotengine.org/en/4.2/classes/class_decal.html
- Godot 3D antialiasing (MSAA/FXAA/TAA renderer support):
  https://docs.godotengine.org/en/4.3/tutorials/3d/3d_antialiasing.html
- Godot Environment class (fog modes, glow, tonemap):
  https://docs.godotengine.org/en/4.3/classes/class_environment.html
- Godot 4.5 stencil announcement (all backends, outline/x-ray):
  https://godotengine.org/article/dev-snapshot-godot-4-5-beta-1/
- Godot global/instance shader uniforms:
  https://godotengine.org/article/godot-40-gets-global-and-instance-shader-uniforms/
- Toon shader practice (bands, inverted hull, hard-edge splits):
  https://zyreaninteractive.com/devlog/godot-4-toon-shader
- Day/night failure mode + one-clock driver pattern:
  https://www.pixeldreamerstudio.com/learn/day-night-cycle-sun-and-sky/
- 3D pixel-art camera snapping / swimming pixels:
  https://pixelpawproductions.com/devlog/3d-pixel-art-godot/
- See-through occluder patterns (dither cutout, shadows stay solid;
  commercial add-on — pattern reference only, do not buy, free tools
  rule): https://petaf.itch.io/see-through-walls-godot
- Vertex-colour AO/masks via glTF for stylized mobile assets:
  https://quickpoly.com/blog/vertex-colors-in-blender-paint-game-ready-assets-without-textures
- Godot 3D lights and shadows (limits, distance fade, cull mask):
  https://docs.godotengine.org/en/4.3/tutorials/3d/lights_and_shadows.html
- Lighting value/focal/practical practice (§16, adapted in own words):
  https://gamineai.com/blog/game-lighting-design-creating-atmosphere-and-mood-in-your-games
- Internal: `01-godot-3d-isometric.md`, `04-pixel-textures-3d.md`,
  `08-mobile-performance-godot.md`, `15-vfx.md` (this folder);
  `game/project.godot` (renderer warning above).
