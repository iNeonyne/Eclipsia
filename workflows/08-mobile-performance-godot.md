# 08 — Mobile Performance for Godot / Blazium 3D

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Update 2026-12-27: mobile-only, no desktop (Neonyne). See `29-mobile-only-android.md`, which supersedes desktop scope in this file.**

> **Project lock:** Eclipsia — 3D isometric action RPG, Blazium **0.9.149** (Godot 4.8 line), Android mobile-only (no desktop), orthographic iso camera, pixel-style textures/shader, Elyra crystal-shard combat, Briarford town (Chapter 1). Free tools only. Current test phone is a POCO X6 Pro, but it is **not** the minimum spec — budgets must protect weaker mid-range Android.
>
> **How to read numbers:** `[Sourced]` = from a cited source below. `[Proposal — budget]` = a project budget to validate on device, not a web fact. Where sources disagree (draw calls, alpha discard), this file says so and gives the test that settles it. Never report editor FPS as phone FPS.

## Purpose

Keep Eclipsia smooth, cool and stable on Android without gutting the look: choose the right renderer once, set project settings correctly, budget draw calls / lights / textures / transparency, profile on real hardware, and fix the actual bottleneck (CPU vs GPU vs bandwidth vs thermals) instead of randomly deleting art. Mobile-only Android — no desktop target (older desktop wording superseded).

## When to use

- Project/renderer setup, Android export preset changes, quality-settings design.
- Any "laggy / hot / stutter / battery drain / crash on phone" report.
- Before adding: a new light type, post effect, particle system, shader, large texture set, enemy count increase, or open-world streaming.
- Pre-milestone performance gate for Briarford / Chapter 1.
- **Not** for: publishing approval (owner gate — every push/APK/distribution needs explicit Neonyne go), buying tools/assets (free only), or optimising a scene that has never been profiled.

## Tools

| Tool | Role |
|---|---|
| Blazium editor Debugger → Profiler + Monitors | Frame/physics/idle time, script hotspots, draw calls, VRAM, object/primitive counts `[Sourced]` |
| `Performance.get_monitor(...)` debug overlay in-game | FPS, draw calls, primitives, video memory on device `[Sourced]`; note some monitors return 0 in release / update ~1 s late `[Sourced]` |
| Real Android device(s) over USB debug | The only trustworthy GPU/thermal numbers; editor = desktop GPU, misleading `[Sourced]` |
| Android GPU Inspector / Perfetto (free) | Per-draw GPU timing, system tracing; Godot 4.6+ has Perfetto integration per guide `[Sourced]` |
| Resolution-scale A/B test | Fast CPU-vs-GPU split: drop scale to 0.5, if FPS barely moves the bottleneck is elsewhere (draw calls/CPU/effects) `[Sourced]` |

---

## Step-by-step workflow

### 1. Pick the renderer once — Mobile for Android

Godot 4 has three renderers: `forward_plus`, `mobile`, `gl_compatibility` (`rendering/renderer/rendering_method`) `[Sourced]`.

- [ ] **Android: Mobile renderer** — Vulkan on Android, tuned for tile-based GPUs (Adreno/Mali), supports compute shaders so GPUParticles work, correct for 3D targeting roughly 2018+ devices `[Sourced]`.
- [ ] **Compatibility** only if minimum-spec testing proves Mobile/Vulkan is not viable: OpenGL ES, widest/oldest hardware, lowest overhead — but **no compute shaders: GPUParticles3D silently do not appear, no error** `[Sourced]`. If Compatibility is ever chosen, particles become CPUParticles3D and shaders/lighting get re-audited.
- [ ] **Forward+ never for Android exports** — desktop pipeline, deferred/clustered overhead mobile handles poorly `[Sourced]`. Desktop may run Forward+ **only** if every effect degrades gracefully on Mobile (SDFGI, VoxelGI, SSAO/SSIL/SSR, volumetric fog, TAA, FSR are Forward+-only class features `[Sourced]`) and both looks are captured/QC'd. `[Proposal — budget]` Prefer **Mobile renderer everywhere** until Briarford is proven — one look, one QC, no silent missing effects. Revisit desktop Forward+ as a deliberate enhancement ticket, not a default.
- [ ] Per-platform override exists: `rendering/renderer/rendering_method.mobile` `[Sourced]` — if used, document exactly what each platform runs; "works in editor" then proves nothing about Android.
- [ ] Changing renderer requires restart and usually material/lighting rework `[Sourced]` — treat as architecture decision, record it.

**Why mobile is different:** tile-based GPUs shade small screen tiles on-chip; bandwidth and overdraw (shading the same pixel repeatedly) are the scarce resources, MSAA can be near-free on tiled GPUs, render-target switches/post passes flush tile memory, and a ~3–6 W power budget means thermal throttling after minutes `[Sourced, general mobile]`. Optimise for pixels/bandwidth/heat, not just triangles.

### 2. Project settings baseline (set once, then measure changes)

Starting point — apply, capture, profile; do not cargo-cult further without data:

```ini
# Renderer
rendering/renderer/rendering_method="mobile"
# Textures: mobile VRAM compression (see §4 — reimport required)
rendering/textures/vram_compression/import_etc2_astc=true
rendering/textures/vram_compression/import_s3tc_bptc=false   ; desktop-only formats off for mobile-first project [Sourced example]
# Shadows: 2048 atlases instead of 4096 default [Sourced example]
rendering/lights_and_shadows/directional_shadow/size=2048
rendering/lights_and_shadows/positional_shadow/atlas_size=2048
# Post: off unless a ticket proves value on device
rendering/environment/ssao/quality=0
rendering/environment/ssil/quality=0
```

- [ ] Glow/bloom: off or minimal by default; emissive materials + halo sprites fake crystal glow first. Fullscreen post multiplies pixel work `[Sourced, general mobile]`.
- [ ] AA: test MSAA 2× on device (near-free on some tiled GPUs, restrictions apply `[Sourced]`) vs FXAA vs none-with-pixel-look. Pixel-style route (workflow 01 §8) may want AA off — decide from moving capture, not stills.
- [ ] Frame cap: `Engine.max_fps = 60` baseline `[Sourced]`; 120 FPS is a high-end option only if frame time + thermals prove it (120 FPS = 8.3 ms budget, 60 = 16.6 ms, 30 = 33.3 ms `[Sourced]`). Uncapped chasing refresh rate burns battery → throttling spikes that look like random lag `[Sourced]`. Expose 30/60/(120 if proven) in settings.
- [ ] Physics ticks: one guide suggests 30/s `[Sourced]`, but Eclipsia combat (dash, shard hits, input buffer) may need 60. `[Proposal — budget]` Start 60, profile physics time; only drop ticks with a combat-feel test, never as a blind "mobile tweak".
- [ ] 3D resolution scaling: Bilinear available in all renderers; FSR 1.0/2.2 are Forward+-only `[Sourced]` — on Mobile, scaling = bilinear (or nearest-style integer scaling if the build proves support). Scale is per-axis: 0.5 scale = ¼ the megapixels (1080p 2.07 MPix → 960×540 0.52 MPix) `[Sourced]`. `[Proposal — budget]` Quality presets: High 1.0, Medium 0.85, Low 0.67–0.75, plus dynamic step-down if sustained frame time misses. UI stays native res.
- [ ] Occlusion culling project setting on + baked occluders for town blocks (§6); greatest benefit is on Mobile renderer because it has no depth prepass `[Sourced]`.

### 3. Budgets (guardrails, then device proof)

| Budget | Value | Status |
|---|---|---|
| Frame time | 16.6 ms @60 FPS (8.3 @120, 33.3 @30) | `[Sourced]` maths |
| Draw calls, mid-range Android | **~100** safe rule-of-thumb in one field guide; another optimisation guide flags **>~500 mobile** as needs batching | `[Sourced, disagree]` → `[Proposal — budget]` design Briarford inside BOUNDARIES single-source tiers: **design ≤120 / target ≤150 / ship-block >300** in worst combat view (older ≤150-design/>500 wording superseded) |
| RAM | ~512 MB mid-range budget / <300 MB total target for safe mid-range in one guide | `[Sourced]` guide values → `[Proposal — budget]` track static+VRAM in overlay, investigate growth, not just absolute |
| Textures | ≤1024² props, ≤2048² hero/large env; power-of-two; mobile GPUs typically ≤4096² | `[Sourced]` |
| Dynamic lights | 1 directional (shadowed) + 2–3 dynamic omni/spot visible; shadowed omni ~3–5 / spot ~2–4 caps in lighting guides | `[Sourced]` ranges → `[Proposal — budget]` Briarford night: 1 shadowed directional (moon) max, lamps mostly emissive/fake |
| Shadow distance | As short as gameplay allows; example cuts directional max distance 100 → 40, orthogonal single cascade on mobile | `[Sourced]` example → tune to iso view size (camera sees limited ground, shadows beyond view+margin are waste) |
| Transparent overdraw | Few, small, short-lived | `[Sourced]` principle; shard trails/particles capped in §7 |

Draw-call counting note: monitor counts rendered calls, culled objects excluded `[Sourced]` — measure in the worst real view (plaza combat, particles, NPCs), not an empty street.

### 4. Textures & memory (biggest silent killer)

- [ ] Enable **Import ETC2 ASTC** (`Project Settings → Rendering → Textures → VRAM Compression`), set 3D textures to **VRAM Compressed** in import dock, mipmaps **on** `[Sourced]`.
- [ ] **Reimport after enabling** — setting alone ships uncompressed textures; delete `.godot/imported` or use Fix Imports, then verify `[Sourced]`. This is the most common "we enabled compression" false claim.
- [ ] Source textures PNG/TGA (DDS cannot transcode to mobile formats) `[Sourced]`; pixel-style albedo stays small (workflow 01) — compression still applies for bandwidth.
- [ ] Power-of-two sizes; non-POT may fail repeat/compress/mipmap on some drivers `[Sourced]`. Repeat-wrapped ground textures must be POT.
- [ ] Pack channels (ORM-style) instead of separate roughness/metallic/AO textures; every texture sample is bandwidth — target few samples per fragment on low-end `[Sourced, general mobile]`. Pixel-style materials should need albedo (+ emissive mask for crystals/lamps) only.
- [ ] Atlases/shared materials for kit props so batching/instancing can work; mixed compression in an atlas breaks batching `[Sourced]`.
- [ ] 4096² uncompressed RGBA = 64 MB, ASTC ≈ 8 MB `[Sourced example]` — audit any texture >1024² with a written reason.
- [ ] Stream/load areas threaded (`ResourceLoader.load_threaded_request`), free unused scenes, watch VRAM monitor for steady growth across scene transitions (leak signal) `[Sourced]`.
- [ ] Audio: music OGG streamed ≤128 kbps, short SFX WAV in memory, cap simultaneous voices `[Sourced guide]`.

### 5. Draw calls, instancing, LOD, culling

- [ ] **MultiMeshInstance3D** for repeated identical geometry: trees, rocks, fence posts, grass tufts, debris, crowd shards — thousands of instances, one draw call `[Sourced]`. Partition spatially (per street/block) so one MultiMesh bound does not defeat culling `[Sourced]`.
- [ ] Automatic instancing of identical MeshInstance3D is **Forward+-only**, not Mobile/Compatibility, and needs opaque/alpha-tested materials `[Sourced]` — on Android, do not assume identical nodes batch; use MultiMesh/shared materials deliberately.
- [ ] Shared mesh + shared material resources everywhere; hundreds of near-identical unique materials = state changes + broken batching `[Sourced]`.
- [ ] Mesh LOD on import for distance-visible assets; visibility ranges (HLOD) to swap/hide small props at range, with margins so levels do not flicker; fade transitions can force transparent rendering (cost) `[Sourced]`. Iso camera distance is fixed-ish, so LOD value is mostly at view edges / zoom-out / streaming distance — measure before adding LOD complexity to every prop.
- [ ] Frustum culling is automatic; help it: correct AABBs (skinned/shader-displaced geometry may need custom bounds, but giant bounds disable culling), spatial chunks, no single merged whole-town mesh `[Sourced]`.
- [ ] **Occlusion culling:** enable project setting, bake simplified occluders from large static geometry (houses, walls); occludee AABB must be fully hidden to cull, so smaller objects + larger occluders work best; most effective in dense/indoor scenes `[Sourced]`. In iso Briarford, test honestly: camera looks over roofs, so gains may be modest outdoors and large in interiors/alleys. Keep only if draw calls/frame time improve on device; CPU raster cost is real.
- [ ] Lights/decals distance fade; `VisibleOnScreenEnabler3D/Notifier3D` to pause animation/AI off-screen; reduce animation rate for distant/occluded NPCs `[Sourced]`.
- [ ] GridMap octants help rendering/physics for kit tiles `[Sourced class docs via workflow 01]`; hero/scripted objects stay free-placed but counted in the same budget.

### 6. Lighting & shadows (bake the town, light the actors)

- [ ] **Bake static lighting:** LightmapGI for Briarford static kit, lights' bake mode **Static** (skips realtime cost), not Dynamic default `[Sourced]`. Hiding a light does not exclude it from bake — set bake mode Disabled `[Sourced]`. Denoiser on for bakes (OIDN/JNLM) `[Sourced]`.
- [ ] Day/night: if time-of-day is dynamic, lightmaps alone cannot follow; use hybrid (baked ambient/AO + one dynamic directional with tight shadow distance) and prove cost, or lock key scenes to baked states. Decide before building the town lighting twice.
- [ ] One shadowed directional; shadow atlas 2048 start; orthogonal/single-cascade fits fixed iso view better than 4-split PSSM for large worlds `[Sourced example]`; tune bias (acne vs peter-panning) in capture at game zoom.
- [ ] Omni/Spot: small range, distance fade, shadows off by default; lamp glow = emissive + halo sprite + baked light pool decal. Mobile renderer per-mesh light limits exist (guide cites max 8 omni + 8 spot per mesh) `[Sourced]` — overlapping lights in the plaza add up fast.
- [ ] No SDFGI/VoxelGI/SSAO/SSR/volumetric fog in the Android look `[Sourced renderer limits]`; fake bounce with ambient/hemisphere fill + vertex/texture AO.
- [ ] Characters/enemies: blob/contact shadow or one real shadow from directional; do not give every enemy a shadow-casting light. Shards: emissive, no dynamic light per shard (one fake light for ultimate at most, tested).

### 7. Transparency, particles, shaders (overdraw discipline)

- [ ] Transparent objects render back-to-front, cannot sort/batch like opaque, cost overdraw: **as few as possible** `[Sourced]`. Split meshes so only the truly transparent part uses a transparent material `[Sourced]`.
- [ ] Cutouts (foliage, fences, banners): alpha-scissor/hash instead of alpha blend where edges allow `[Sourced]` — **but** discard can defeat early-Z/hidden-surface removal on some mobile GPUs `[Sourced, conflicting]`. Settlement test: A/B the Briarford tree/fence set on device (blend vs scissor vs opaque low-poly) and keep the measured winner per asset type. Pixel-art hard edges usually favour scissor; large screen-covering cutouts are the risk case.
- [ ] Particles: GPUParticles3D works on Mobile renderer, silently absent on Compatibility `[Sourced]`. Cap count **and screen size** — a few huge soft particles cost more fill than many small ones `[Sourced, general mobile]`. Shard trails, hit sparks, corruption wisps: pooled, capped, no fullscreen additive layers stacking.
- [ ] Shaders: minimal custom shader beats StandardMaterial3D ubershader for simple props `[Sourced guide]`; precompute in vertex, pass varyings; avoid dependent texture reads, dynamic branching, screen/depth texture reads (refraction etc. are mobile killers) `[Sourced]`. Few texture samples per fragment; no `discard` without the A/B above.
- [ ] Pixel-style shader (nearest, palette, dither fade) must be profiled in the plaza at native phone res — "simple looking" ≠ cheap if it samples screen texture every pixel.

### 8. CPU: GDScript, physics, AI, navigation

- [ ] Cache node refs in `_ready()` (`@onready`), never `$Node` lookups / group scans per frame; throttle AI/pathfinding (e.g. every N frames, staggered per enemy); reuse arrays, avoid per-frame allocations `[Sourced guide]`.
- [ ] No `print()` in hot paths in device builds `[Sourced checklist]`.
- [ ] Physics: simple collision shapes, layer/mask discipline (workflow 01 §6), sleeping/static bodies for town, shard hits via areas/shape queries with masks — not rigid bodies per shard. Profile `Time > Physics Process` before changing tick rate.
- [ ] Navigation: repath on interval/target-move threshold, not every physics frame per enemy; avoidance only for agents that need it; cap active combat AI count per arena `[Proposal — budget]` and prove worst case (plaza fight + NPCs fleeing).
- [ ] Animation: limit simultaneously skinned characters in view; distant NPC animation rate reduction; no per-frame skeleton work for off-screen actors.
- [ ] Loading/streaming: threaded loads, prewarm shaders/materials for combat effects before the fight (first-use hitch), pool enemies/projectiles/particles/damage numbers.

### 9. Profile properly (the workflow, not a vibe)

1. **Reproduce on device:** worst view script — Briarford plaza, Elyra + max enemies + shard ultimate + NPCs + lamps (night if applicable), 60 FPS cap, record device model, renderer, resolution scale, build type (debug vs release).
2. **Overlay on:** FPS, frame ms, draw calls, primitives, VRAM, physics ms. Note: some monitors are debug-only / 1 s delayed `[Sourced]`.
3. **Split CPU vs GPU:** resolution scale 1.0 → 0.5. Big gain = GPU/fill/bandwidth (§§4,6,7). Little gain = CPU/draw calls/effects (§§5,8) `[Sourced troubleshooting]`.
4. **Profiler capture:** Debugger → Profiler, Start, play the scenario, Stop; read Self time + Calls, not just Total `[Sourced]`. Monitors graph for draw calls/VRAM trend.
5. **One change at a time,** re-measure same scenario; record before/after in the ticket. Batch "optimisations" with no attribution get reverted.
6. **Thermal soak:** 20–30 min continuous play on device `[Sourced checklist: 30 min]`; FPS at minute 2 is marketing, minute 25 is the game. Test plugged vs battery, warm room if possible.
7. **Two-device rule:** flagship/current phone + weaker mid-range minimum-spec device `[Sourced]`. POCO X6 Pro alone does not pass the gate.
8. **Release build check:** debug FPS ≠ release FPS; final gate on release export with matching Blazium 0.9.149 templates (delete stale `android/build` after template updates — instant-close trap, workflow 01).

### 10. Quality settings to ship (design early)

- [ ] Presets Low/Medium/High controlling: resolution scale, shadow atlas/distance/on-off for non-essential, particle count, lamp real-light count, texture size limit where feasible, FPS cap (30/60), post on/off.
- [ ] Auto-detect first launch conservatively (mid preset), let player change; dynamic resolution step-down only with hysteresis (no oscillating blur).
- [ ] Settings apply without restart where possible (viewport `scaling_3d_scale` is runtime-adjustable `[Sourced]`); renderer itself is not a runtime setting.
- [ ] Every preset captured in Briarford plaza — Low must still be readable/beautiful enough, not a punishment mode.

## Checklists

### Project setup (once)
- [ ] Renderer = Mobile for Android, documented; Forward+ absent from Android export
- [ ] ETC2/ASTC enabled **and** reimport verified in export resources
- [ ] Shadow atlases 2048, SSAO/SSIL off, glow justified or off
- [ ] FPS cap set; physics tick rate decided with combat test
- [ ] Debug overlay (FPS/ms/draws/VRAM) available in dev builds
- [ ] Export templates match editor 0.9.149; stale `android/build` deleted after updates

### New area / asset batch performance pass
- [ ] Worst-view draw calls / primitives / VRAM recorded on device
- [ ] Repeated geometry in MultiMesh/shared materials; no unique-material spam
- [ ] Textures POT, ≤ budget, VRAM-compressed, mipmaps on
- [ ] Static lighting baked; dynamic light count + shadow casters counted
- [ ] Transparency/particles counted by screen coverage, not just node count
- [ ] Occlusion/LOD kept only with measured gain
- [ ] Nav/AI/animation throttling in place; off-screen work paused

### Pre-milestone gate (Briarford / Chapter 1)
- [ ] Release build, two devices, worst-view scenario, 25+ min thermal soak
- [ ] 60 FPS sustained on minimum-spec device at Medium preset (or recorded, owner-visible exception)
- [ ] No VRAM growth across area transitions; no first-use shader hitches in combat
- [ ] Low preset capture still readable; settings menu works
- [ ] Numbers reported with device/preset/build — PASS/FAIL/BLOCKED/NOT RUN, no editor-FPS claims
- [ ] Independent QC re-ran the scenario (maker does not self-QC)

## Settings / numbers summary

| Item | Start value | Status |
|---|---|---|
| Renderer (Android) | `mobile` | `[Sourced]` recommendation |
| Frame budget | 16.6 ms @60 / 8.3 @120 / 33.3 @30 | `[Sourced]` |
| Draw calls | design ≤120 / target ≤150 / ship-block >300 worst view (BOUNDARIES single source; older tiers superseded) | `[Proposal — budget]` from sourced ~100 / ~500 guides |
| Shadow atlases | 2048 directional + positional (vs 4096 default) | `[Sourced]` example |
| Directional shadow distance | ~40 example, orthogonal cascade | `[Sourced]` example, tune to iso view |
| Resolution scale presets | 1.0 / 0.85 / 0.67–0.75 bilinear | `[Proposal — budget]`; scale maths `[Sourced]` |
| Texture caps | 1024² props, 2048² hero, POT, ETC2/ASTC + mipmaps | `[Sourced]` |
| Dynamic lights visible | 1 directional + 2–3 omni/spot | `[Sourced]` guide range |
| Physics ticks | 60 start (30 only with feel test) | `[Proposal — budget]`; 30 is `[Sourced]` suggestion |
| Thermal soak | 30 min continuous | `[Sourced]` checklist |

## Pitfalls

- **Profiling in editor / Forward+ and shipping Mobile** — different GPU, different renderer, meaningless numbers `[Sourced]`.
- **ETC2/ASTC enabled but not reimported** — uncompressed textures ship anyway `[Sourced]`.
- **GPUParticles on Compatibility** — silently invisible, no error `[Sourced]`.
- **Assuming identical MeshInstance3D batch on Android** — automatic instancing is Forward+-only `[Sourced]`; use MultiMesh.
- **FSR/TAA/SDFGI/SSAO in the Android plan** — Forward+-only; bilinear scaling is the Mobile route `[Sourced]`.
- **Uncapped FPS** — heat → throttling → "random" stutter `[Sourced]`.
- **Alpha blend everywhere / huge soft particles / stacked glow** — overdraw is the mobile boss fight `[Sourced]`.
- **Discard everywhere without testing** — can kill early-Z on some GPUs; A/B cutouts `[Sourced, conflicting]`.
- **Every lamp a shadowed OmniLight** — atlas thrash, clustered-light cost, thermal throttle.
- **Optimising triangles while fill-bound** (or vice versa) — do the 0.5-scale split test first `[Sourced]`.
- **Minute-2 FPS as the verdict** — thermal soak or it did not happen.
- **Debug build / mismatched templates** — wrong numbers or instant-close Android builds (0.9.149 templates, workflow 01).

## Eclipsia-specific notes

- **Briarford plaza combat is the benchmark scene:** Elyra + shard form + ultimate + max Chapter 1 enemies + NPCs + banners/foliage cutouts + lamps. If that holds 60 on minimum-spec at Medium, streets/interiors will follow.
- **Crystal shards:** shared mesh/material, pooled, emissive + halo fake glow, capped trails; no per-shard lights, no per-attack instantiation. Ultimate is the particle/overdraw worst case — profile it specifically.
- **Pixel-style textures help performance** (small textures, few samples) only if nearest/mipmap/compression settings are right; pixel look via fullscreen post can cost more than it saves — measure (workflow 01 §8).
- **Iso camera is a performance gift:** fixed angle/distance = tight shadow distance, predictable view size, aggressive culling/chunking, baked lighting that matches the one view. Spend the savings on characters/combat readability, not on unseen geometry.
- **120 FPS** is a stretch goal for strong phones, never the baseline that minimum-spec must meet; battery/heat honesty in settings.
- **Open world later:** streaming/chunk budgets get their own ticket with device proof; do not pre-pay streaming complexity in Briarford, but keep chunked spatial layout (workflow 01 §5) so it remains possible.
- **Reporting:** every performance claim names device, preset, build type, scenario and duration. "Smooth" without those is NOT RUN.

## Sources

- Optimizing Godot for Mobile field guide (renderer hierarchy, settings, ~100 draw calls, texture caps, lighting/shader/CPU rules, pre-ship checklist): https://slicker.me/godot/mobile-optimization.html
- Godot 4 mobile optimization Android/iOS (Mobile vs Compatibility, GPUParticles silent failure, ETC2/ASTC reimport trap, per-platform override, real-hardware profiling): https://gtstu.com/godot-4-optimize-android-ios/
- Resolution scaling docs (bilinear all renderers, FSR Forward+ only, per-axis scale maths, CPU-vs-GPU troubleshooting): https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html
- Optimizing 3D performance (culling, occlusion, transparency, LOD, MultiMesh, baked lighting, Forward+-only auto-instancing): https://github.com/godotengine/godot-docs/blob/4.1/tutorials/performance/optimizing_3d_performance.rst
- Occlusion culling docs source (Mobile renderer benefit, occluder setup, fully-occluded AABB rule): https://docs.godotengine.org/pt-br/4.5/_sources/tutorials/3d/occlusion_culling.rst.txt
- The Profiler docs (frame/physics/idle time, Self vs Total): https://docs.godotengine.org/en/4.4/tutorials/scripting/debug/the_profiler.html
- Performance class docs (monitors, draw calls, debug-only/delay caveats): https://docs.godotengine.org/en/4.2/classes/class_performance.html
- Godot optimization skill (frame budgets 8.3/16.6/33.3 ms, monitor thresholds ~500 mobile draw calls): https://github.com/siyangsun/godot-skills/blob/HEAD/skills/godot-optimization/SKILL.md
- Optimize 3D assets for Godot (LOD/HLOD, MultiMesh partitioning, AABB/culling, import options): https://www.messypoly.com/learn/optimize-3d-assets-godot
- Rendering pipeline skill (renderer feature gaps: SDFGI/VoxelGI/SSAO/SSR/TAA/FSR, scaling modes): https://mcpfield.com/en/skills/rendering-pipeline
- 3D lights and shadows guide (Mobile per-mesh light limits, directional atlas sharing, bake modes): https://godotlab.org/en/tutorials/3d-lights-and-shadows
- Mobile 2D performance, general mobile principles (tile-based GPUs, fill rate, overdraw, ETC2/ASTC bandwidth): https://egmatic.com/blog/optimize-2d-games-mobile-performance
- Blazium engines docs (0.9.149 Android fix, template matching): https://docs.blazium.games/docs/engines
