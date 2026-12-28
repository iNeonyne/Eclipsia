# 15 — VFX Workflow (Particles, Shaders, Trails, Telegraphs, Weather)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric** (locked ortho camera, not free-orbit), Blazium **0.9.149** (Godot 4.x line) / GDScript, Android mobile-only (no desktop). Elyra fights with **flying white crystal shards that visibly assemble** into Dual Blades / Sword / Scythe (never solid conventional weapons, no hilt). **Corruption = purple. Sanctuary = white/gold.** Chapter 1 (Briarford) first; no placeholders shipped as final.
>
> **How to read numbers:** `[Sourced]` = taken from a cited source in §16. `[Proposal]` = a starting budget/design choice for this project that must be validated in-engine and on a real Android device — it is **not** a web fact and must never be quoted to Neonyne as proven. `[Canon]` = locked by master directive / canon (telegraph floor, enemy caps, shard law). If this file conflicts with canon or the master directive, canon wins; flag the conflict, do not silently follow this file.
>
> **Companion files:** `01-godot-3d-isometric.md` (camera/scale), `07-combat-design.md` (telegraph/combat rules), `08-mobile-performance-godot.md` (renderer, frame/draw-call budgets). This file owns *how effects are built and judged*; 07 owns *when attacks may hurt the player*, 08 owns *the overall frame budget*.

## Purpose

Give any agent one repeatable route from "this attack/place needs an effect" to a pooled, budgeted, readable effect proven at gameplay zoom on a phone: design the read first (shape, colour, timing) → pick the cheapest technique that carries it (mesh, shader, particles, decal, light, or nothing) → build it from the shared library → pool it → capture and judge it in a real fight, not alone in an empty scene.

The core idea, in plain words: **VFX in Eclipsia is information first, decoration second.** At isometric distance on a phone screen, an effect has about a quarter of a second to tell the player *what happened, where, and whether to move*. A beautiful effect that hides Elyra, hides a telegraph, or drops frames in a plaza fight is a failed effect, however good it looks in the editor viewport zoomed in.

## When to use

- Any new combat effect: shard form/skill/ultimate, enemy attack, hit reaction, death, status.
- Telegraph markers, aim indicators, danger zones, safe pockets.
- Corruption (places, enemies, props, spread/cleanse) and sanctuary (shrine, respawn, heal, fast-travel) effects.
- Ambient life: dust, embers, fireflies, falling leaves/petals, fountain spray, chimney smoke.
- Weather and day/night: rain, fog, god-ray fakes, lamp glow, wet ground, night emissives.
- Reviewing another agent's effect before it is called done; fixing "too flat / too noisy / can't see anything / phone gets hot".
- **Not for:** combat timing/damage decisions (07), renderer/quality-preset decisions (08), story/canon colour changes (owner gate), UI/HUD effects (own workflow; HUD must never be the only telegraph channel).

## Tools

| Tool | Role | Notes |
|---|---|---|
| Blazium 0.9.149 editor, **Mobile renderer** | Authoring + real-renderer capture | Mobile renderer is the Android target `[Eclipsia proposal, from 08]`: Vulkan, tile-GPU friendly, GPUParticles + particle trails supported `[Sourced]`. Forward+ is desktop-only headroom; never author an effect that only works there. |
| `GPUParticles3D` + `ParticleProcessMaterial` | Default particle system | GPU-simulated, full feature set: trails, sub-emitters, attractors, collision nodes, turbulence `[Sourced]`. |
| `CPUParticles3D` | Fallback / tiny systems | CPU-simulated, widest hardware support, fewer features, far fewer particles before it costs frame time `[Sourced]`. See §5 decision table. |
| `.gdshader` (spatial / particles / sky / fog types) | Dissolve, fresnel rim, telegraph fill, corruption creep, water/wetness, hit flash | Godot shading language is GLSL-like; `spatial` shaders fill material outputs (`ALBEDO`, `EMISSION`, `ROUGHNESS`…) and the renderer does lighting `[Sourced]`. |
| `StandardMaterial3D` | First choice before a custom shader | Billboard mode, `use_particle_trails`, emission, alpha scissor, shading mode unshaded/per-vertex. Reach for a shader only when the standard material cannot say it. |
| Mesh effects (`MeshInstance3D`, `ImmediateMesh`, `RibbonTrailMesh`, `TubeTrailMesh`) | Slash arcs, rings, domes, telegraph shapes, shard trails | Clean large shapes particles cannot make; a slash arc is tens of triangles `[Sourced pattern]`. |
| `Decal` | Ground scorch, corruption stains, cracks, sanctuary ring etching | Projects a texture onto surfaces below it; cheap residue that outlives the burst `[Sourced pattern]`. |
| `WorldEnvironment` / `Environment` | Glow (bloom), fog, tonemap, ambient | One environment resource per area/time-of-day state; animate its properties, do not stack environments. |
| Blender (free) | Effect meshes: arcs, rings, cones, crystal shards, spikes | Low-poly, pivot at effect origin, UV.x along the sweep so shaders can wipe along it. |
| Debug Draw = Overdraw + Debugger Monitors | Overdraw and frame-time proof | Overdraw view shows stacked transparent pixels getting brighter `[Sourced]`; Monitors show frame time while testing `[Sourced]`. |
| Real Android device + release build | Final verdict | Editor FPS is not phone FPS (08). POCO X6 Pro is the current test phone, **not** the minimum spec. |

**Renderer traps to memorise `[Sourced]`:**

1. **Particle trails, attractors, SDF/heightfield particle collision need Forward+ or Mobile — not Compatibility.** Compatibility does not error; the feature silently does nothing, so an effect can look right in the editor and ship broken.
2. **GPUParticles on Compatibility can be silently absent** (08) — if Compatibility is ever chosen, every particle effect becomes a CPUParticles effect and this file's budgets get re-audited.
3. Check the live renderer at runtime if a fallback branch exists (`RenderingServer.get_current_rendering_method()` returns `forward_plus` / `mobile` / `gl_compatibility` `[Sourced pattern]`) — never assume.

---

## 1. The readability contract (design this before building anything)

### 1.1 Value first, colour second, detail last

At gameplay zoom (ortho size ~10–14 world units vertical `[Eclipsia proposal, from 01]`), Elyra is a small figure and a hit spark is a few dozen pixels. So every effect is built in this order:

1. **Silhouette/shape** — the outline must say what it is with colour removed. Sharp streaks = fast/dangerous; round soft puffs = gentle/healing; a flat ring/cone/line on the ground = area that will hurt; a vertical pillar = sanctuary/interactable.
2. **Value (brightness)** — the core is near-white and brightest; colour lives in the mid and outer layers `[Sourced pattern]`. If the brightest thing on screen is not the most important thing, the effect is wrong.
3. **Colour** — two, at most three hues per effect `[Sourced pattern]`, from the reserved palette in §2.
4. **Detail** — noise texture, secondary sparks, wisps. Detail is the first thing cut for performance and the last thing added for beauty.

Test: screenshot the fight, desaturate it, shrink it to phone width. If you cannot still point to Elyra, the danger area, and what just got hit, no amount of colour will save it.

### 1.2 Reserved colour language (never break it)

The strongest lesson from reference games is palette discipline: gameplay colours are *reserved* — they never appear as decoration, and decoration never borrows them. Hades, for example, keeps its per-god effect hues separate from its per-region environment palettes so an effect colour always means the same thing `[Sourced]`. Eclipsia's version:

| Meaning | Colour | Rules |
|---|---|---|
| Elyra / her shards / player-caused good | **White core, pale gold edge** | White crystal is Elyra/sanctuary only `[Canon]`. Her trails and impacts read white-gold even inside corruption. |
| Sanctuary, safety, heal, respawn, fast travel | **White + gold, warm** | Vertical light, slow rising motes, ring on ground. Never purple, never red. Player must feel "safe here" from colour alone. |
| Corruption, enemy danger, corrupted gods | **Purple** (deep violet body, magenta-violet edge) | Purple is never a friendly colour, never a loot/rarity colour, never town decoration. If it glows purple, it can hurt you or the world. |
| Enemy telegraph (about to hurt) | **Purple fill + bright edge + shape** (see §3) | Fill shows exact area; edge shows boundary; a second channel (sound/pose/icon) always accompanies colour `[canon/07]`. |
| Fire / burn (Cinder Halo family) | Orange-amber, small amounts | Only where fire is literally meant. Do not let orange become a second "danger" colour competing with purple. |
| Environment ambience (dust, leaves, mist) | Desaturated, low value, region palette | Ambient particles must stay dimmer and less saturated than any combat effect in the same frame. |
| Hit confirmation on enemy | White flash on the enemy + white-gold sparks | The flash is on the *target*, sparks fly *away from the hit direction* — direction is information (§7). |
| Elyra hurt | Red vignette/flash is UI/screen, brief; purple sparks at Elyra if corruption-caused | Keep it short; a long red screen hides the next telegraph. Photosensitivity: no full-screen strobing, ever (§13). |

Colour-blind safety: meaning is never carried by colour alone `[canon/07]`. Purple danger also has shape + edge + motion (pulsing/filling); sanctuary also has verticality + slow rise; Elyra's shards also have their countable crystal silhouette. Offer a high-contrast telegraph option in settings `[Proposal]`.

### 1.3 Motion language

- **Fast in, slow out** `[Sourced pattern]`: effects expand/burst quickly, then ease to a stop and fade. Linear motion looks cheap; in particles that means high initial velocity plus damping/drag, and size curves that jump then settle.
- **Anticipation → impact → dissipation** `[Sourced pattern]`: gather inward / grow glow / ground ring (0.1–0.5 s) → brightest, fastest moment (0.05–0.15 s) → settle, embers, residue (0.3–1.5 s). Combat effects compress this; sanctuary/corruption-ambient stretch it.
- **Direction must read:** sparks, slash arcs and knockback spray align to the hit direction/normal. A symmetric explosion on every hit teaches the player nothing.
- **Nothing important hides behind an effect.** Cap effect opacity over characters; prefer additive cores (which brighten) over alpha-blended smoke (which occludes) in combat. Celebratory VFX and damage numbers masking hazards is a known readability failure mode in action-roguelites `[Sourced]`.
- **One hero at a time.** In a fight, the loudest effect is the current telegraph or Elyra's ultimate — never ambient weather. Weather/ambient systems duck (reduce amount/alpha) during boss ultimates `[Proposal]`.

### 1.4 The impact timeline (how a hit is layered in time)

A single hit is roughly a 250 ms budget; layering in time is what makes it read `[Sourced pattern]`. Eclipsia's starting template `[Eclipsia proposal, adapted]`:

| Time | Layer | Notes |
|---|---|---|
| t = 0 | Hit confirms: damage applied, hit-stop begins, contact flash/spark at the exact contact point | Biggest visual must land in the first ~60 ms `[Sourced pattern]` |
| t = 0–60 ms | Direction reads: directional spark spray + slash arc aligned to swing; enemy emissive flash | Flash ~60–100 ms, then gone |
| t = 40–140 ms | Shockwave ring / debris / ground dust puff | Ring is a flat mesh, not particles, so its radius is exact |
| t = 80–200 ms | Screen response: small decaying shake biased along hit direction; vignette pulse only for heavy hits | Shake amplitude/frequency in §7.3 |
| t = 150–250 ms | Sound tail + settle: embers fade, decal residue remains, health bar ghost drains | Anything peaking after ~150 ms reads as a separate event `[Sourced pattern]` |

Hit-stop `[Sourced pattern]`: freeze attacker+target briefly — light ~35–50 ms, medium ~60–75 ms, heavy ~90–130 ms, never beyond ~150 ms (reads as a frame drop). Never on damage-over-time ticks or on anything the player must react to *during* the freeze. Implement with a time-scale manager that stacks safely (multiple simultaneous hits must not fight over `Engine.time_scale`) and always restores, even if the attacker dies mid-freeze.

---

## 2. Telegraphs (the most important VFX in the game)

Telegraphing is fairness `[canon/07]`: the player is warned *before* a threat can hurt them, through at least two channels, never colour alone. Locked numbers: **telegraph floor 0.45 s, ≤6 enemies alive, ≤3 simultaneous telegraphs** `[Canon]`. Research on action-roguelite readability proposes similar floors (telegraph window ≥500 ms, hazard-to-background contrast ≥3:1, HUD/VFX occlusion kept to a small share of frames) `[Sourced]` — treat those as supporting evidence, canon numbers govern.

### 2.1 Anatomy of an Eclipsia telegraph marker

One shared marker family (one shader, few meshes), scaled/rotated per attack — never a bespoke texture per enemy:

- **Shape = exact damage area.** Circle, cone, line/rectangle, ring (donut with safe centre), or lane. The visible edge is the damage edge; no "the pretty part is bigger than the hitbox" lies in either direction. Verify by standing Elyra on the edge in a test scene (§13).
- **Fill** = translucent purple, low alpha, so ground/enemies stay visible through it. Fill *grows or brightens* as the strike approaches (a wipe from centre/origin outward, driven by a `progress` uniform 0→1) — the fill itself is the timer the player reads.
- **Edge** = bright, near-white-violet rim line, constant width in screen terms. The edge is what the eye tracks while moving; it must survive bright ground, dark ground, rain and night. Use a shader edge (distance-to-border in UV space) rather than a texture so it stays crisp at any radius.
- **Origin cue** = small bright marker / converging motes at the enemy or cast point, so the player connects marker ↔ attacker.
- **Strike frame** = fill flashes to full brightness for 1–2 frames as damage becomes active, then the damage effect (pillar, slash, eruption) replaces the marker. The marker never lingers into the damage phase pretending the area is still only a warning.
- **Ground-hugging:** markers conform to flat arena ground; on slopes/steps either project (decal-style) or restrict such attacks to flat arenas by design. A floating flat quad clipping through a step reads as a bug and lies about area.

### 2.2 Channels beyond the marker

Stack at least two `[canon/07]`: enemy wind-up pose/silhouette change, rising audio cue, icon above head for special attacks (unblockable, summon, enrage), ground marker, light change. Delayed/feinting attacks stay fair only when the delay itself is readable (held pose + held sound) `[Sourced]`. If the camera can hide the attacker (behind a roof/tree), the marker + audio must still fully warn — never telegraph from a hidden position with pose alone.

### 2.3 Player-side indicators

Elyra's own area skills get a *different* language so they are never confused with danger: white-gold, thinner edge, no purple, shown only while aiming/charging, gone on release. Soft auto-aim target gets a small white-gold bracket/diamond under the enemy `[Proposal]` — subtle, and it must never cover the enemy's own telegraph.

---

## 3. Choosing the technique (cheapest thing that carries the read)

| Need | First choice | Why / notes |
|---|---|---|
| Slash arc, ring, dome, pillar, cone | **Animated mesh + shader** (scale/UV wipe + fade) | Exact shape, 1 draw call, no simulation. Particles cannot make large clean shapes `[Sourced pattern]`. |
| Telegraph area | **Flat mesh + telegraph shader** (§2.1) | Exact edge, progress fill, 1 draw call per marker, pooled. |
| Sparks, embers, dust, debris, rain, motes | **GPUParticles3D** | Many small short-lived things moving independently. |
| Shard trail behind a moving crystal | **Ribbon trail** (particle trail or custom ribbon, §6) | Continuous streak; a dotted particle line reads as separate objects. |
| Hit flash, dissolve death, corruption creep on a mesh | **Spatial shader** on the mesh itself | No extra geometry; uniform-driven (`flash_amount`, `dissolve_amount`). |
| Ground stain, scorch, crack, etched ring | **Decal** or flat mesh with radial-fade shader | Residue that persists cheaply after the burst. Cap count, fade oldest (§11–12). |
| Glow around crystal/lamp/shrine | **Emissive material + Environment glow**, plus a fake halo billboard if needed | Real bloom is a post pass; a small additive halo quad is often enough on mobile and costs one draw. Never a light per shard. |
| Light pop on explosion/ultimate | **One pooled OmniLight3D**, no shadows, short life | A brief light sells impact more than extra particles `[Sourced pattern]`; shadowed dynamic lights are rationed in 08. |
| Screen flash / vignette pulse | **CanvasLayer ColorRect + shader**, or Environment adjustment tween | Heavy hits only, brief, photosensitivity-safe. |
| Weather volume (fog banks, light shafts) | **Height/depth fog + fog cards** (large soft billboards) on Mobile | Volumetric fog is Forward+-class `[Sourced]`; do not author weather that needs it. |

Rule: **layer a few cheap effects instead of one heavy one** `[Sourced pattern]` — e.g. ultimate = 1 ring mesh + 1 spark burst + 1 light pop + decal, not 2,000 particles trying to be all four.

---

## 4. Particle systems: GPUParticles3D vs CPUParticles3D on mobile

Godot has two 3D particle nodes: `GPUParticles3D` (simulated on the GPU, can render very large counts on modern hardware, full feature set) and `CPUParticles3D` (simulated on the CPU, less flexible, but works on a wider range of hardware including older/mobile devices, and cannot render as many individual particles) `[Sourced]`.

| | GPUParticles3D | CPUParticles3D |
|---|---|---|
| Simulation | GPU compute (Mobile/Forward+ renderers) | CPU, per-particle on main thread |
| Features | Trails, sub-emitters, attractors, collision nodes, turbulence, custom particle shaders, multiple draw passes | Single draw pass; no trails/attractors/turbulence class features `[Sourced]` |
| Count ceiling | Hundreds–thousands comfortably; fill-rate (overdraw) becomes the limit long before simulation does | A few dozen to a few hundred; thousands stall the frame `[Sourced pattern]` |
| Compatibility renderer | May silently not appear `[Sourced, 08]` | Works — the safe fallback |
| Reading particle positions from script | Not available (state lives on GPU) | Possible |
| **Eclipsia default** | **Yes — all combat/weather/ambient effects** | Only: (a) a proven Compatibility fallback build, (b) a tiny effect that must report positions to gameplay, (c) a device tier where profiling proves GPU particles are the bottleneck |

Decision checklist per effect:

- [ ] Renderer is Mobile (project decision, 08) → GPUParticles3D. Do not pre-emptively author CPU versions "just in case"; author one good GPU effect with `amount_ratio` quality scaling (§11).
- [ ] Count is in the hundreds+ or needs trails/sub-emitters/attractors → GPU, no debate.
- [ ] Someone proposes CPUParticles "for performance" → demand the profile: on a Vulkan-capable phone, CPU simulation of the same count is normally *more* expensive, and the real cost is usually overdraw, which CPU particles do not fix.
- [ ] Conversion exists in the editor (Convert to CPUParticles3D) but strips features (extra draw passes, turbulence, trails…) `[Sourced]` — a converted effect is a new effect and gets re-QC'd, not assumed equal.

### 4.1 Anatomy of a well-built GPUParticles3D effect

```
VfxHitSparks (Node3D, pooled root, script: play(direction, colour_tier))
└── Sparks (GPUParticles3D)
│     amount, lifetime, one_shot, explosiveness, local_coords=false,
│     visibility_aabb (tight, generated then hand-checked),
│     process_material = ParticleProcessMaterial (shared .tres where possible)
│     draw_pass_1 = QuadMesh (billboard material) or small shard mesh
└── Flash (MeshInstance3D, additive star/quad, shader fade)   [optional]
└── LightPop (OmniLight3D, pooled, shadows off)               [optional, heavy only]
```

Key properties and habits:

- **`one_shot = true`, `explosiveness ≈ 1.0`** for bursts (all particles at once); `emitting = true` / `restart()` to fire. Never instance a new node per hit — pool (§12) `[Sourced pattern]`.
- **`local_coords = false`** for anything that should stay in the world where it was born (sparks, trails, rain): with local coords on, the whole effect sticks to the moving emitter like a stiff tail `[Sourced pattern]`. `local_coords = true` only for auras that must follow a character exactly.
- **`amount` is a cap, not a target.** Author at the lowest count that reads, then `amount_ratio` scales it per quality tier. Cutting count before lifetime, and quad size before count, is the overdraw audit order `[Sourced pattern]`.
- **Curves over lifetime** do the acting: colour ramp (white core → colour → transparent), scale curve (pop then shrink), alpha curve. A particle that is born at full size/alpha and dies abruptly looks like a bug.
- **Emission shape matches the fiction:** sphere for explosion, cone/direction for spray, box for rain volume, ring for ground burst, directed points for shard-tip emission.
- **Gravity/damping:** sparks arc and fall; magic motes drift up with near-zero gravity; corruption wisps sink and crawl. One gravity value for every effect makes everything feel like the same material.
- **`fixed_fps`** (e.g. 30) + interpolation can halve simulation updates for slow ambient systems `[Sourced pattern]`; keep combat bursts at full rate so timing stays crisp. Do not use low fixed-fps to fake slow motion — that is `speed_scale` / time-scale territory.
- **`visibility_aabb`:** set/generate a tight box. Too small and the effect vanishes while particles are still on screen (whole emitter culls when the box leaves view `[Sourced]`); too big and off-screen effects never cull. Test by panning the camera so the effect sits at each screen edge.
- **Draw pass mesh:** billboard quad for soft round things (glow, smoke, motes); small elongated quad or tiny crystal mesh for sparks/shards so direction reads. Trim transparent margins in textures — empty quad area still costs fill `[Sourced pattern]`.
- **Material:** unshaded for fire/sparks/glow (no lighting cost, colour is exact), `cast_shadow = off` on every particle node, depth-write off for additive layers, depth-test on (sparks behind a wall must hide). Particle textures small (64–256 px `[Proposal]`), in a shared atlas where practical, mipmapped.
- **Sub-emitters** for chains (projectile → burst at end; rain drop → splash at collision): modes are constant / at-end / at-collision `[Sourced]`. Remember collision sub-emitters need `collision_mode` set on the process material or they silently never fire `[Sourced pattern]`. Child `amount` caps total sub-particles — budget the chain, not just the parent.
- **Attractors** (`GPUParticlesAttractorSphere3D/Box3D`) for gathering effects: shard assembly sparkle converging, sanctuary motes drawn upward, corruption being pulled into a rift. Enable attractor interaction on the process material. One attractor per hero effect, pooled with it.
- **Particle collision** (box/sphere nodes) only where bouncing is visible and meaningful (sparks on plaza stone, rain splash heightfield). SDF/heightfield collision is Forward+/Mobile-class and costs; on Mobile keep collision to simple box/sphere volumes `[Sourced pattern]`. Most combat sparks can fake ground bounce with a gravity curve and a fade — cheaper and art-directable.
- **Turbulence** (noise-driven swirl) is pretty and costs; reserve for corruption rifts / sanctuary columns at High tier, off at Low `[Proposal]`.

---

## 5. Shaders (the shared library)

Write shaders once, parameterise with uniforms, reuse everywhere. A new `.gdshader` per effect is a maintenance and shader-compile-hitch problem. Prewarm/compile combat shaders before the fight (loading screen or area entry), never on first hit (08).

### 5.1 Library to build for Chapter 1 `[Proposal]`

| Shader | Type | Used for | Key uniforms |
|---|---|---|---|
| `vfx_telegraph.gdshader` | spatial, unshaded, depth-draw never | All enemy danger markers | `progress`, `fill_color`, `edge_color`, `edge_width`, shape via mesh UV |
| `vfx_slash_arc.gdshader` | spatial, additive, unshaded | Sword/scythe/dual-blade arcs | `wipe` (UV.x reveal), `color_core`, `color_edge`, `fade` |
| `vfx_ring_pulse.gdshader` | spatial, additive | Shockwaves, sanctuary ring, dash ring | `radius_progress`, `thickness`, `color`, radial UV fade |
| `vfx_hit_flash.gdshader` (or material overlay) | spatial | Enemy/Elyra flash on hit | `flash_amount`, `flash_color`; per-instance via instance uniforms / local-to-scene material |
| `vfx_dissolve.gdshader` | spatial, cull disabled | Corrupted enemy death, summon-in, corruption cleanse | `dissolve_amount` 0→1, noise texture, `edge_color` (purple burn edge / gold cleanse edge) |
| `vfx_crystal.gdshader` | spatial | Elyra's shards, sanctuary crystal | Fresnel rim emission (white-gold), slight emissive pulse, facet sparkle via normal/UV |
| `vfx_corruption_surface.gdshader` | spatial | Corruption creep on ground/props/enemy skin | `corruption_amount`, noise threshold, purple emissive veins, pulsing |
| `vfx_fresnel_shell.gdshader` | spatial, additive, depth-draw never | Shield bubbles, sanctuary dome, rift shell | Fresnel power, colour, scan/pulse |
| `vfx_ground_decal_fade.gdshader` | spatial, unshaded | Scorch/stain/crack quads where `Decal` is too heavy | Radial fade, `alpha`, noise breakup |
| `vfx_water_wet.gdshader` | spatial | Puddles, wet stone in rain | Darkened albedo, low roughness, ripple rings from noise/time |
| `vfx_fog_card.gdshader` | spatial, alpha, depth-draw never | Fog banks, light shafts, mist layers | Soft edge fade near/far camera, scrolling noise, colour by time of day |
| `vfx_billboard_glow.gdshader` | spatial, additive, billboard | Lamp/shard/shrine halos | Colour, intensity, soft radial falloff |

### 5.2 Shader rules

- **Fresnel rim** is the workhorse for crystal, shells and corruption edges: brightness rises at glancing angles (`pow(1 - dot(NORMAL, VIEW), power)`), fed into `EMISSION` so Environment glow can bloom it `[Sourced pattern]`. Keep emission values deliberate: only true brights (shard cores, sanctuary light, telegraph edge, ultimate flash) should pass the glow threshold, or the whole scene washes out.
- **Dissolve** clips fragments below a noise threshold and lights the cut edge (`smoothstep` band → emissive edge colour) `[Sourced pattern]`. Use `discard`/alpha-scissor style clipping for deaths so sorting stays sane; soft alpha dissolve on a whole character creates see-through sorting artefacts against particles.
- **Hit flash:** drive `flash_amount` 1→0 over ~80 ms. Per-instance values need instance uniforms or a local-to-scene material — forgetting this makes every enemy sharing the material flash together `[Sourced pattern]`. Test with two enemies, hit one.
- **Render modes are decisions, write them down:** `blend_add` (additive: sparks, arcs, halos — black becomes transparent, order-independent-ish, brightens), `blend_mix` (normal alpha: smoke, fog, telegraph fill — occludes, sorts back-to-front), `depth_draw_never` for shells/halos (no self-occlusion artefacts), `cull_disabled` only where both sides truly show (dissolve, arcs seen edge-on), `unshaded` where lighting would only muddy the read.
- **No screen-space refraction/distortion on Mobile by default** `[Proposal]`: it needs screen-texture reads and breaks the tile-GPU budget story; fake shockwaves with ring meshes + brief FOV/ortho-size punch. Revisit only with device proof.
- **Animate uniforms from code/tweens**, not `TIME` alone, for gameplay effects (telegraph progress must match damage timing exactly). `TIME` is fine for ambient pulse/scroll.
- **One noise texture family** (tileable, 256–512 px `[Proposal]`) shared by dissolve/corruption/fog/water, tinted per use. Ten bespoke noise textures is VRAM and inconsistency.

---

## 6. Trails and slash arcs

### 6.1 Which trail for what

| Trail need | Technique | Notes |
|---|---|---|
| Behind each flying shard (short, bright streak) | `GPUParticles3D` trail with `RibbonTrailMesh`, or custom ribbon | Particle trails: enable `trail_enabled`, set `trail_lifetime`, draw-pass mesh is the ribbon, material needs `use_particle_trails` `[Sourced]`. Ribbon `Shape = Cross` (two perpendicular quads) reads more 3D; `Flat` suits billboards `[Sourced]`. Sections × section length = total trail length; curve shapes head→tail taper `[Sourced]`. |
| Weapon-form swing arc (Dual Blades/Sword/Scythe) | **Authored arc mesh** swept by animation + `vfx_slash_arc` wipe shader | The arc must match the hitbox sweep exactly; a particle trail cannot promise that. UV.x along sweep, UV.y across width; bright leading edge, fading tail. |
| Dash afterimage / ghost | Pooled fading silhouette meshes or stretched billboard streaks | 3–5 ghosts `[Proposal]`, white-gold, alpha stepping down; no full character copies with materials cloned per dash. |
| Projectile / thrown shard flight | Ribbon trail + small glow billboard at head | Head must be the brightest point; trail tapers and fades, never brighter than the head. |
| Corruption tendril / rift stream | `TubeTrailMesh` particle trail or tube mesh with scrolling shader | Tube trails emit cylindrical meshes; radius/radial steps control thickness/cost `[Sourced]`. Keep radial steps low (5–8 `[Proposal]`). |

Custom ribbon (ImmediateMesh rebuilt per frame from recent positions) is the fallback where particle trails misbehave (exact control of width/colour per point, works regardless of renderer features) at the cost of per-frame CPU mesh building — cap points (~16–32 `[Proposal]`), reuse arrays, no allocations per frame.

### 6.2 Trail rules

- **Length in seconds, not metres:** trail lifetime ~0.12–0.25 s for shard streaks, up to ~0.35 s for scythe sweep residue `[Proposal]`. Longer trails smear the next telegraph.
- **Taper + fade both:** width curve narrows to tail *and* alpha fades; either alone looks like a solid ribbon.
- **Colour:** white core → pale gold edge for Elyra; purple with magenta edge for corruption projectiles. Trail colour never exceeds head brightness.
- **Budget sections:** start ribbon sections 4–8, section segments 1–2 `[Proposal]`; smoothness beyond that is invisible at gameplay zoom and costs vertices in a tiny screen area (bad on tile GPUs).
- **Trails die with their owner:** on shard recall/form change/death, stop emitting and let the trail fade; never teleport a trail emitter (it draws a line across the arena). On respawn/teleport, clear trail history.

---

## 7. Hit sparks, impact, and feedback layers

### 7.1 Spark recipe (Elyra hitting an enemy) `[Eclipsia proposal, tune in-engine]`

- Burst: 10–18 particles light hit, 20–35 heavy/ultimate hit; lifetime 0.25–0.45 s; cone spread ~50–70° around hit direction; speed fast then damped; gravity light downward arc.
- Draw: elongated streak quads aligned to velocity (direction reads), white core colour ramp → gold → transparent; size small (a few cm) — screen size matters more than count.
- Plus: contact flash quad (additive star, 60–90 ms), enemy hit-flash shader, tiny ground dust puff only if hit is near ground, decal scorch only for heavy/fire hits (decals are rationed, §11).
- Crit / weak-point: same recipe, brighter core + ring pulse + slightly longer hit-stop; do not invent a new colour for crits (white-gold, louder).

### 7.2 Enemy hitting Elyra / corruption hits

Purple directional spray + Elyra flash + brief screen-edge vignette (purple-dark, not full red wash) + stronger shake than Elyra-dealt hits. The player must instantly know *they* were hit vs *they hit something* — different colour, different screen response, different sound. I-frame/dash-through feedback: shards flare white, soft ring at feet, no damage vignette.

### 7.3 Shake and hit-stop guardrails

- Shake: decaying, direction-biased along hit direction, not per-frame random jitter; medium hits a few pixels amplitude at phone resolution, heavy hits more; total 0.15–0.30 s `[Sourced pattern]`. In ortho iso, shake the camera rig pivot in screen-plane axes, tiny amounts — world-space shake that moves the ground under telegraphs hurts fairness, so keep amplitude small and never shake during a telegraph's final 0.15 s on lethal attacks `[Proposal]`.
- Hit-stop per §1.4. Settings: shake intensity slider + reduced-flash option `[Proposal]` (accessibility and motion comfort).
- Deaths: corrupted enemy = purple dissolve with emissive edge + wisp burst + decal stain fading over seconds; normal enemy = fall + dust + fade. Elyra death = shards scatter and dim, white-gold sanctuary pull (respawn), never a purple explosion on the hero.

---

## 8. Elyra's shards: assembly and the three forms

Canon law `[Canon]`: weapons are Elyra's flying white shards visibly assembling — never solid/conventional, no hilt; freeze-frame countable-shards test (pause mid-swing: you can count individual shards forming the shape). VFX must serve that law, not hide it under glow.

### 8.1 Shard system (shared)

- **Shard meshes:** one shared low-poly crystal mesh family (2–3 size variants `[Proposal]`), shared `vfx_crystal` material, pooled instances. No per-shard lights, no per-shard unique materials.
- **Idle orbit:** shards hover around Elyra with gentle bob/rotation, slight lag behind movement (spring toward orbit slots). Idle sparkle: rare tiny motes, very dim — idle must never compete with a telegraph.
- **Assembly motion:** on form change/skill, shards fly from orbit slots to form slots along curved paths (ease-out, slight overshoot/settle), each with a short ribbon trail + a soft chime-synced glint flash as it locks. Assembly time ~0.25–0.45 s `[Proposal]` and is *part of skill execution* — input buffer (200 ms, canon/studio) must not be eaten by pretty assembly; if gameplay needs instant response, shards assemble during the wind-up, not before it.
- **Convergence sparkle:** a small attractor-driven mote burst pulled into the forming weapon sells "gathering" without hiding shards. Cap it hard; shards themselves are the show.
- **Ultimate state:** form enhances (canon): shards gain gold edge emission, trails lengthen slightly, halo brightens, ground ring pulses once on activation. Self-damage (canon, never below 1 HP) reads as a brief purple-dark crackle *on Elyra herself* + HP bar feedback — the one place purple touches Elyra's own effects, deliberately, so the cost is visible. Telegraph this in UI before activation per 07.
- **Recall/disperse:** shards break formation and stream back to orbit; trails fade, no popping. On dash, shards tuck close (streamlined silhouette = speed read).

### 8.2 Per-form VFX identity

| Form | Silhouette read | Arc/trail | Impact | Skill/ultimate flavour `[Proposal]` |
|---|---|---|---|---|
| **Dual Blades** | Two short shard clusters, one per hand side, fast alternating | Short twin arcs, quick white streaks, minimal residue | Small frequent spark bursts, light hit-stop | Speed: afterimage ghosts on dash-strikes, many small hits; ultimate = shard flurry ring around Elyra |
| **Sword** | One long aligned shard blade, clear single edge line | Single broad arc, brightest leading edge, clean wipe | Medium burst + ring pulse on heavy swing | Balance: charged thrust = shards compress to a point, gold flare, line telegraph for player aim |
| **Scythe** | Curved shard crescent on an implied arc, widest silhouette | Long sweeping crescent arc, longest trail, purple-free (still white-gold; scythe ≠ corruption) | Wide spray, ground dust arc, heavier hit-stop | Reach/control: spin = full ring arc; ultimate = giant crescent sweep + ground crack decal |

Form identity must read from silhouette + arc shape with colour removed (all three are white-gold; shape is the differentiator). If a screenshot at gameplay zoom cannot tell which form is active, fix shard arrangement/arc, not brightness.

---

## 9. Corruption and sanctuary (the two poles)

### 9.1 Corruption (purple)

- **Places:** ground creep shader (noise-threshold purple veins, slow pulse), purple mist cards low to ground, floating spores (slow, sinking, dim), crystal growths with purple fresnel, light desaturated/cooled inside corrupted zones. Corruption never appears in Briarford plaza in Chapter 1 `[Canon]` — its first appearance must land as an event.
- **Enemies:** purple rim/vein shader amount scales with corruption level; corrupted attacks use purple telegraphs (§2); death dissolve purple-edged (§7.3). A corrupted enemy must be identifiable before it attacks — silhouette growths + purple accents, not only its telegraph.
- **Spread/cleanse:** corruption amount uniform animated over seconds (creep) vs sanctuary cleanse (gold edge sweeping the dissolve threshold back). Cleanse is a hero moment: white-gold ring expands, purple wisps are pulled in and extinguished (attractor), ground decal fades, ambient colour warms. Budget it as a set-piece, pool it as one.
- **Rift/portal:** fresnel shell + inward-streaming particles (attractor) + tube tendrils; purple core near-black (value contrast: dark core, bright edge — the inverse of sanctuary).

### 9.2 Sanctuary (white/gold)

- **Shrine:** vertical light pillar (additive cylinder/cone mesh with vertical fade shader — mesh, not particles, so it is stable), rising gold motes (slow GPUParticles, long lifetime, tiny count), etched ground ring (decal/flat mesh, gentle pulse), crystal with white-gold fresnel, one warm OmniLight (no shadow or one shadowed if 08 budget allows).
- **Heal/respawn/fast-travel:** motes converge to Elyra (attractor), white-gold flash brief and soft (never strobe), ring pulse outward, shards brighten and re-form. Respawn reads as "pulled back to safety", matching death-returns-to-sanctuary canon.
- **Safe-zone read:** inside sanctuary radius, corruption particles die at the boundary (hide-on-contact collision or shader fade by distance), music/lighting warm — the boundary itself is information.

---

## 10. Weather, day/night, ambient

Weather and time-of-day are *mood systems with a combat veto*: they may never reduce telegraph contrast below the §2 standard. Test every weather state in a fight, not in an empty street.

| System | Technique `[Proposal]` | Mobile notes |
|---|---|---|
| Rain | One GPUParticles3D box volume following camera/Elyra, streak quads tilted by wind, near layer only; splash = sub-emitter or fake ripple rings on ground shader in puddle areas | Count by tier (§11); no per-drop collision except optional heightfield splash at High; rain alpha low so telegraphs punch through; rain sound carries half the effect |
| Snow/ash/petals | Slow drifting billboards, sway via process material curves/turbulence-lite | Ash = corruption-adjacent (grey-purple, dim); petals = sanctuary/town (pale, warm). Never confuse ash with danger purple at full saturation |
| Fog | Environment depth + height fog; fog cards for banks in hollows/streets | Volumetric fog is Forward+-class `[Sourced]` — Mobile look must be complete without it. Fog colour shifts by time of day; fog must not swallow telegraph edges at arena distance |
| Light shafts | Additive shaft meshes/cards with scrolling noise, aligned to sun/moon direction | Fake it; no volumetric requirement. Shafts off/reduced at Low tier |
| Day/night | DirectionalLight rotation/energy/colour + Environment ambient/fog/glow animated as one rig; lamps/shrine emissives + fake halos ramp up at night; real lamp lights rationed (08: mostly emissive/fake) | Night is a readability risk: raise telegraph edge brightness and shard emission at night via a global uniform/quality value; capture QC at noon, dusk, night |
| Wet ground | Wetness shader parameter (darken albedo, lower roughness) + puddle meshes with ripple shader | One global `wetness` value driven by weather state; drying is a slow tween back |
| Lightning | Brief directional/ambient flash + sky flash, thunder delayed | Photosensitivity: cap flash rate/intensity, respect reduced-flash setting; never flash during lethal telegraph final moments `[Proposal]` |
| Ambient life | Dust motes in light, fireflies at night (tiny additive points, slow wander), chimney smoke (few soft billboards), fountain spray, leaves | All dim, desaturated, `fixed_fps` lowered, visibility-range culled; first things cut at Low tier |

Weather state machine: clear / drizzle / rain / storm / fog / ash-fall etc. as data presets (particle amount_ratio, fog density/colour, light energy/colour, wetness target, audio) blended over 5–15 s `[Proposal]`. Story beats may force weather; free-roam weather must never force a fight to be unreadable — if storm + boss fight fails QC, storm ducks during the fight.

---

## 11. Budgets `[Proposal]` — starting caps, validate on device

These are guardrails to design inside, then prove or revise with profiles (draw-call totals are single-source in BOUNDARIES: design ≤120 / target ≤150 / ship-block >300). Count **screen coverage** as well as particles: a few huge soft quads cost more fill than many small ones `[Sourced pattern]`. Overdraw is the mobile boss fight.

| Budget | Low | Medium (target) | High | Notes |
|---|---|---|---|---|
| Concurrent combat particles (all bursts+trails heads) | ≤600 | ≤1,200 | ≤2,500 | Worst frame: Elyra ultimate + 6 enemies + 3 telegraphs `[Canon caps]` |
| Single burst (hit sparks) | ≤14 | ≤24 | ≤40 | §7.1 recipes sit inside this |
| Ultimate / set-piece burst | ≤120 | ≤220 | ≤400 | Plus ring mesh + light pop; profile specifically |
| Ambient particles visible (motes/dust/fireflies) | ≤80 | ≤180 | ≤350 | Dim + small; `fixed_fps` 20–30 |
| Rain particles | ≤400 | ≤900 | ≤1,800 | Streaks are thin; alpha low. Far layer only at High |
| Active pooled VFX instances (all types) | ≤24 | ≤40 | ≤64 | Pool sizes in §12; stealing oldest ambient first |
| Telegraph markers simultaneous | ≤3 `[Canon]` | ≤3 | ≤3 | Gameplay cap, not a quality setting |
| Dynamic VFX lights (no shadow) | ≤1 | ≤2 | ≤3 | Pooled light pops; shrine/lamp lights counted in 08 |
| Decals alive (scorch/stain/ring) | ≤12 | ≤24 | ≤40 | Fade oldest; sanctuary/corruption hero decals exempt but counted |
| Particle texture size | ≤128 px | ≤256 px | ≤256 px (512 hero flipbook only) | Atlas shared; trim transparent margins |
| Transparent screen coverage, combat peak | Aim: no full-screen additive stack; overdraw view mostly ≤3 layers over characters `[Proposal]` | — | — | Judge in Overdraw debug draw, not by particle count |

Quality scaling levers, in order of preference: `amount_ratio` per system → ambient/weather counts → trail sections → turbulence off → fog cards/shafts off → glow strength → resolution scale (08). Never scale: telegraph edge/fill, shard count in a form (canon countable test), hit-flash presence. Low tier must be *the same game, plainer*, not a less fair game.

---

## 12. Pooling and architecture

Instancing scenes and compiling shaders mid-fight causes hitches; allocating per hit causes GC/CPU spikes. Everything combat-frequent is pooled and prewarmed.

### 12.1 Structure `[Proposal]`

```
VfxManager (autoload or scene node)
├── pools: Dictionary[StringName, Array[Node3D]]   # hit_sparks, slash_arc, ring_pulse,
│                                                  # telegraph_marker, decal, light_pop, ghost, ...
├── play(id, transform, params) -> Node3D          # checkout, configure, auto-return on lifetime end
├── quality tier -> amount_ratio / enable flags applied to pooled systems
└── prewarm(): instance pools + force shader compile during load/area entry
```

- **Pool sizes** `[Proposal]`: hit sparks 16, slash arcs 8, ring pulses 8, telegraph markers 6 (3 gameplay + player aim + spare), decals 24, light pops 3, dash ghosts 10, enemy death dissolves handled on the enemy itself (no pool). Size from worst-case maths (≤6 enemies, ≤3 telegraphs `[Canon]`), then verify with a counter in dev builds: pool exhaustion must log, never silently instance.
- **Stealing policy:** if a pool empties, steal the oldest *ambient/decal* instance; never steal a telegraph, never steal Elyra's current form shards. If telegraph pool empties, that is a design bug (cap violated) — fail loud in dev.
- **Return path:** lifetime timer (unscaled where hit-stop must not stretch it) or `finished` signal → hide, stop emitting, reset uniforms/transform, return. Reset is part of the effect's contract: colour, scale, `progress`, flash amount all back to defaults, or the next user inherits a purple gold ring.
- **No per-frame allocation** in VFX code: reuse arrays/vectors, no string building in hot paths, no `load()` in combat. Resources (`.tres` process materials, shaders, meshes) shared and preloaded.
- **Parameters, not variants:** one hit-spark scene parameterised by direction/colour tier/scale beats twelve near-duplicate scenes. Variants only where silhouette truly differs (form arcs, corruption vs sanctuary).
- **Naming:** `vfx_<owner>_<effect>` scenes (`vfx_elyra_hit_sparks`, `vfx_enemy_telegraph_circle`, `vfx_sanctuary_ring`), shaders `vfx_<name>.gdshader`, process materials `pm_<effect>.tres`. Names are API for tickets and pools.
- **Signals over polling:** combat emits `hit_landed(position, direction, tier, target)`; VFX manager subscribes. Gameplay code never reaches into particle nodes directly.

---

## 13. QC at gameplay zoom (how an effect earns "done")

An effect is not done because it looks good alone in the editor. It is done when it reads in a fight, on a phone, at gameplay zoom, in every lighting/weather state it can appear in. Internal capture in the real Blazium renderer is mandatory for visual work; screenshots go to Neonyne only when asked (master directive). Makers do not self-certify proof claims — capture evidence goes in the ticket for review.

### 13.1 The capture set (per effect or effect family)

- [ ] **Gameplay zoom, real scene:** Briarford plaza/arena, Elyra + max enemies for the effect's context, ortho size at shipped value, phone aspect. No zoomed-in beauty shots as proof (they may accompany, never replace).
- [ ] **Freeze-frames:** mid-assembly (count the shards `[Canon]`), mid-telegraph (edge + fill progress readable), contact frame (flash/sparks at contact point), strike frame (marker→damage handoff).
- [ ] **Desaturated + shrunk** version: shape/value read without colour (§1.1).
- [ ] **Lighting states:** noon, dusk, night; rain/fog if the effect can occur in them. Telegraph contrast holds in all.
- [ ] **Worst case together:** ultimate + 3 telegraphs + rain + night. If it fails here, it fails.
- [ ] **Overdraw view** capture of the worst frame; **Monitors** frame time with effect on/off on device.
- [ ] **Video scrub** at 60 fps for timing: count frames first-tell → damage (telegraph floor 0.45 s `[Canon]`), contact → flash peak (≤~60 ms), total impact settle (~250 ms).

### 13.2 Pass/fail questions (any "no" = not done)

1. Can a fresh viewer point to Elyra, the danger area, and what just got hit, within one second?
2. Is the telegraph edge exactly the damage edge (edge-stand test passed)?
3. Does the effect ever hide Elyra, an enemy wind-up, or another telegraph?
4. Is purple only ever danger/corruption, white-gold only ever Elyra/sanctuary?
5. Freeze-frame: can you count Elyra's shards in form? Is the form identifiable by silhouette?
6. On the test phone, release build: frame time holds in worst case; no first-use hitch (prewarmed); pool counters show no exhaustion/instancing.
7. Low tier: same read, plainer — telegraphs and shard forms unchanged.
8. Accessibility: reduced-flash/shake settings respected; no strobing; meaning survives colour-blind simulation (shape/edge/motion carry it).

### 13.3 Common failures and fixes

| Symptom | Usual cause | Fix order |
|---|---|---|
| "Can't see anything in fights" | Alpha smoke occluding, ambient too bright, everything additive stacking | Cut ambient value/count → convert combat layers to additive cores → shrink quad sizes → check overdraw view |
| Effect invisible on phone, fine in editor | Compatibility renderer, trails/attractors unsupported, visibility AABB culling | Confirm Mobile renderer → check feature support table → fix AABB, test at screen edges |
| Telegraph feels unfair | Fill/edge mismatch with hitbox, marker hidden by effect/weather, <0.45 s real duration | Edge-stand test → raise edge contrast, duck weather → frame-count the real tell |
| Phone hot / FPS drops in plaza | Overdraw from big soft particles, too many transparent layers, uncapped FPS | Overdraw audit: count → quad size → layers; `amount_ratio`; see 08 thermals |
| All enemies flash together | Shared material uniform | Instance uniforms / local-to-scene material; two-enemy test |
| Trail line across arena | Emitter teleported / local_coords wrong / history not cleared | Clear trail on teleport/recall; `local_coords=false` for world trails |
| First ultimate hitches | Shader compile / scene instance on first use | Prewarm pools + shaders at load; profile first-use specifically |
| Shards look like a solid sword | Glow/trail too thick, shards too aligned/dense | Thin trails, separate shard spacing, reduce halo; countable-shards freeze test |

---

## 14. Step-by-step: building one effect

1. **Write the read in one sentence** on the ticket: "Player sees a purple cone fill for 0.8 s, then shards of corruption erupt inside it; safe outside the edge." If you cannot, the design is not ready to build.
2. **Pick technique** from §3 table; list layers (mesh / particles / shader / decal / light) with a count/size budget from §11.
3. **Check the library first** (§5.1 shaders, pooled scenes): parameterise before creating. New shader/scene needs a reason recorded on the ticket.
4. **Block out at gameplay zoom** in the real arena scene with Elyra + a dummy enemy: shape, size, timing first, grey/white materials. Judge silhouette before colour.
5. **Colour + value** from §1.2 reserved palette; core near-white, colour in mid/outer layers.
6. **Timing pass:** anticipation/impact/dissipation (§1.3), impact timeline (§1.4), telegraph duration frame-counted if damaging.
7. **Pool + parameterise** (§12): `play()` API, reset contract, quality `amount_ratio`, prewarm entry.
8. **Capture set** (§13.1) + pass/fail questions (§13.2). Fix in the order: shape → timing → value → colour → detail.
9. **Device proof:** release build on test phone, worst case, frame time + overdraw recorded with device/preset/build. PASS/FAIL/BLOCKED/NOT RUN honestly — no editor-FPS claims.
10. **Record** budgets used, pool sizes, and any `[Proposal]` numbers that device proof changed, so the next agent inherits facts, not folklore.

## 15. Checklists

### Author checklist (per effect)
- [ ] One-sentence read written; technique chosen from §3; layers + budget listed
- [ ] Reserved colours obeyed; core near-white; ≤3 hues
- [ ] Shape reads desaturated at gameplay zoom on phone aspect
- [ ] Timing: anticipation/impact/dissipation; biggest visual ≤~60 ms after contact
- [ ] Telegraph (if damaging): ≥0.45 s `[Canon]`, ≥2 channels, edge = damage edge, progress fill = timer
- [ ] GPUParticles3D (Mobile) unless §4 exception proven; `local_coords` deliberate; tight `visibility_aabb`
- [ ] Unshaded where appropriate; shadows off on particles; textures trimmed/atlas, ≤ budget size
- [ ] Pooled, parameterised, reset contract, prewarmed; no instancing/allocation per use
- [ ] Quality tiers: `amount_ratio`/flags wired; telegraphs + shard forms never scaled down
- [ ] Reduced-flash/shake settings respected; no strobing

### Reviewer checklist (independent of maker)
- [ ] Capture set present (§13.1): gameplay zoom, freeze-frames, desaturated, lighting/weather states, worst case, overdraw, device frame time
- [ ] §13.2 eight questions answered with evidence, not opinion
- [ ] Budgets (§11) respected or exception recorded with device proof
- [ ] No new bespoke shader/scene where library parameterisation would do
- [ ] Pool counters clean in worst case; first-use hitch absent
- [ ] Canon intact: countable shards, no solid weapon/hilt, purple=corruption / white-gold=Elyra-sanctuary language, telegraph floor/caps

## 16. Glow deep dive (2026-12-27 research)

Ownership: 24 owns the glow on/off look decision (§8: default OFF, fake
first, High-tier device-measured); this section owns glow *construction*
inside that decision. No bloom-dependent readability, ever.

### 16.1 Renderer truth `[Sourced]`

Glow exists in Forward+, Mobile and Compatibility. Compatibility's is a
simplified low-end implementation (no `glow_levels`/normalized/strength/
blend-mode/mix/glow-map controls; blending effectively Screen). Mobile
supports the fuller controls but dynamic range caps at 2.0; Godot
recommends `glow_hdr_threshold=0.9` with `glow_intensity≈1.5` to
compensate. Verify Blazium 0.9.149 inherits this on device `[Verify]`.
Sources: Godot renderers + Environment docs, Compatibility glow PR
(§17).

### 16.2 Hybrid recipe `[Proposal]`

1. **Fake glow carries identity (all tiers):** one camera-facing
   additive radial-gradient quad per important emitter, depth-test on,
   depth-write off. Radius 1.6–2.2× crystal width (sanctuary),
   1.25–1.5× (shards/weapons); danger telegraphs get a flat ground
   ring, never a halo. Caps: ≤12 large halos, ≤24 small shard halos
   simultaneous; fade by distance. Cost scales with covered pixels —
   radius/count caps are the budget (§11 overdraw law).
2. **Post glow is optional enhancement:** Mobile threshold 0.9
   `[Sourced]`, intensity 1.0–1.5, `glow_bloom=0`, levels 1–2 only,
   Screen blend. OFF on Low; ON only if device-measured ≤1.5 ms of
   the 16.7 ms frame. Tile GPUs dislike multi-pass post (cross-tile
   framebuffer access); restrained half-res bloom ≈1–2 ms class
   `[Sourced pattern]` — measure, don't assume.
3. **Rejected:** `glow_bloom>0` (sub-threshold snow/marble/sky whites
   bloom and compete with sanctuary/crystal white), large hazy levels,
   Additive post-blend, emissive-everything, per-shard lights.

### 16.3 Emissive tiers `[Proposal, inside 70 §11.3]`

Emission >1.0 is the normal threshold trigger; strong overbright
whitens the core and pushes hue into the halo `[Sourced]`. Starting
values: ambient crystal/sanctuary 1.3–1.6, assembled weapon edge
1.7–2.0, transformation/ultimate peak 2.0 (Mobile cap — higher is
clipped/wasted), danger core 1.4–1.8 red. Albedo must read with glow
fully off (Low-tier capture is the proof).

### 16.4 Colour law applied to glow `[Canon]`

White glow = sanctuary / Elyra crystal / safe interactable only —
never decorative lamps or sky. Purple glow = corruption only; Elyra's
scarf/lining stay matte non-emissive. Red glow = incoming danger +
ultimate self-damage, always paired with shape/motion (expanding ring,
inward ticks, HP chunk) so colour is never the sole signal. Form
identity is silhouette (70), never form colours.

### 16.5 Gates — all NOT RUN

| Gate | Proof |
|---|---|
| GL1 | Glow-off/Low capture: every glow-carried read survives (shards countable, telegraph edge exact) |
| GL2 | Device A/B: post glow cost ms recorded; ≤1.5 ms or stays OFF (24 §8 decision) |
| GL3 | Bright-scene capture (marble/snow/plaza noon): no sub-threshold bloom competition |
| GL4 | Worst case (ultimate + 3 telegraphs + night): halo caps held, overdraw view clean |

## 17. Sources

Authoritative engine documentation first; reference-game and craft sources for readability/impact patterns. All techniques above are re-expressed in this project's own wording and budgets; no source text or assets are copied.

- Godot docs — Particle systems (3D) (GPU vs CPU particles, hardware support): https://docs.godotengine.org/en/4.3/tutorials/3d/particles/index.html
- Godot docs — GPUParticles3D class (trail_enabled, trail_lifetime, use_particle_trails): https://docs.godotengine.org/en/4.3/classes/class_gpuparticles3d.html
- Godot docs — 3D particle trails (ribbon/tube trails, sections, curves; Forward+/Mobile only): https://docs.godotengine.org/en/4.1/tutorials/3d/particles/trails.html
- Godot docs — ParticleProcessMaterial class (emission shapes, sub-emitter modes, collision modes): https://docs.godotengine.org/en/4.2/classes/class_particleprocessmaterial.html
- Godot docs — Optimizing 3D performance (transparent objects back-to-front, use as few as possible): https://docs.godotengine.org/en/3.2/tutorials/optimization/optimizing_3d_performance.html
- Hades art direction / visual language analysis (reserved colour: god palette vs region palette, readability tuning): https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- Readability heuristic framework, Hades case study (telegraph ≥500 ms, contrast ≥3:1, VFX occlusion budget): https://www.theseus.fi/bitstreams/e011aaf2-4b1d-4698-8ba7-956babfde381/download
- Telegraphing / honest wind-up analysis (pose, colour, sound, ground markings as a timing budget): https://andradepsa.github.io/dragonfly-game/articles/telegraphing-enemy-attacks-windup-animation-audio-cues-fairness/
- VFX impact layering craft reference (250 ms impact timeline, hit-stop and shake ranges): https://skills.cat/skills/abyssalvoid-bit/world-sim/gamedev-vfx-impact
- Godot particle performance guide (overdraw first: count, quad size, unshaded, AABB, fixed_fps): https://appliedmanifold.com/guides/godot-particle-performance/
- Godot docs — Renderers (glow per renderer): https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
- Godot docs — Environment class (glow controls/threshold): https://docs.godotengine.org/en/4.6/classes/class_environment.html
- Godot PR — Compatibility glow implementation: https://github.com/godotengine/godot/pull/87360
- Arm — mobile post-processing optimisation (tile-GPU cost): https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog/posts/post-processing-effects-on-mobile-optimization-and-alternatives
- VFX shape and timing (anticipation/peak/dissipation): https://gdad.wiki/wiki/game-art/vfx-shape-and-timing

*Internal:* master directive `game/docs/MASTER_AGENT_INSTRUCTIONS.md` (canon §32 shard law, telegraph floor/caps), workflows `01`, `07`, `08` in this folder.
