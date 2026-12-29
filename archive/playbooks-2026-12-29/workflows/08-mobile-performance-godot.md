# 08 — Mobile Performance for Godot / Blazium 3D

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 08 — mobile performance proof/profiling gate. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

**D24–D28 audit sync (2026-12-28):** **D27 no hard RAM cap** — 12 GB RAM class first, leave headroom; ~512 MiB resident-sprite / ~1.5–2 GB full-game are **guides (over = WARN/optimisation debt, never a hard gate)**; lower tiers are later optimisation. Live weapon = Dual pure-crystal daggers, separate combat layer, idle **0 floating crystals** (D24/D26); Sword/Scythe/12-shard text is paused/spec-ready. Identity per D25; D28 proximity-only loading, no story-flag load gates.

## Purpose

Keep Eclipsia smooth, cool and stable on Android without gutting the look: use the locked gl_compatibility renderer, set project settings correctly, budget draw calls / lights / textures / transparency, profile on real hardware, and fix the actual bottleneck (CPU vs GPU vs bandwidth vs thermals) instead of randomly deleting art. Mobile-only Android — no desktop target (older desktop wording superseded).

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

### 1. Renderer LOCKED — gl_compatibility for Android

Godot 4 has three renderers: `forward_plus`, `mobile`, `gl_compatibility` (`rendering/renderer/rendering_method`) `[Sourced]`.

- [ ] **Android: `gl_compatibility` LOCKED** (BOUNDARIES). OpenGL ES, widest hardware. Consequences are design inputs, not fallbacks: **no compute shaders; GPUParticles3D runs (transform feedback) minus trails/sub-emitters/SDF colliders/`emit_particle()` (24/28) — CPUParticles3D is the small-count default**; Decals run (≤8/surface) but rationed, ground quads preferred for telegraphs; no Forward+/Mobile-only features (SDFGI, SSAO/SSR, volumetric fog, TAA, FSR). Author every effect to work here first.
- [ ] **Forward+ and Mobile renderers never for Android exports** and never as an editor-only look target (mobile-only Android, no desktop enhance path).
- [ ] Per-platform override exists: `rendering/renderer/rendering_method.mobile` `[Sourced]` — do not use it to run Forward+/Mobile anywhere or to add a second platform: one APK, one renderer, `gl_compatibility`, mobile-only Android (PB-D6/PB-D12). An override that changes the Android renderer is a defect, not a configuration choice; "works in editor" proves nothing about Android.
- [ ] Changing renderer requires restart and usually material/lighting rework `[Sourced]` — and a new user lock superseding PB-D6 first; recording it as an architecture decision does not authorise the flip.

**Why mobile is different:** tile-based GPUs shade small screen tiles on-chip; bandwidth and overdraw (shading the same pixel repeatedly) are the scarce resources, MSAA can be near-free on tiled GPUs, render-target switches/post passes flush tile memory, and a ~3–6 W power budget means thermal throttling after minutes `[Sourced, general mobile]`. Optimise for pixels/bandwidth/heat, not just triangles.

### 2. Project settings baseline (set once, then measure changes)

Starting point — apply, capture, profile; do not cargo-cult further without data:

```ini
rendering/renderer/rendering_method="gl_compatibility"
rendering/textures/vram_compression/import_etc2_astc=true
rendering/textures/vram_compression/import_s3tc_bptc=false
rendering/lights_and_shadows/directional_shadow/size=2048
rendering/lights_and_shadows/positional_shadow/atlas_size=2048
rendering/environment/ssao/quality=0
rendering/environment/ssil/quality=0
```

- [ ] Glow/bloom: off or minimal by default; emissive materials + halo sprites fake crystal glow first. Fullscreen post multiplies pixel work `[Sourced, general mobile]`.
- [ ] AA: test MSAA 2× on device (near-free on some tiled GPUs, restrictions apply `[Sourced]`) vs none-with-pixel-look. FXAA/SMAA/TAA do not exist in gl_compatibility (24/28/52) — never put them in a test matrix. Pixel-style route (workflow 01 §8) may want AA off — decide from moving capture, not stills.
- [ ] Frame cap: `Engine.max_fps = 60` baseline `[Sourced]`; 120 FPS is a high-end option only if frame time + thermals prove it (120 FPS = 8.3 ms budget, 60 = 16.6 ms, 30 = 33.3 ms `[Sourced]`). Uncapped chasing refresh rate burns battery → throttling spikes that look like random lag `[Sourced]`. Expose 30/60/(120 if proven) in settings.
- [ ] Physics ticks: one guide suggests 30/s `[Sourced]`, but Eclipsia combat (dash, Dual dagger hits, input buffer) may need 60. `[Proposal — budget]` Start 60, profile physics time; only drop ticks with a combat-feel test, never as a blind "mobile tweak".
- [ ] 3D resolution scaling: Bilinear available in all renderers; FSR 1.0/2.2 are Forward+-only `[Sourced]` — on gl_compatibility, scaling = bilinear (or nearest-style integer scaling if the build proves support). Scale is per-axis: 0.5 scale = ¼ the megapixels (1080p 2.07 MPix → 960×540 0.52 MPix) `[Sourced]`. `[Proposal — budget]` Quality presets are owned by 52 §9.1 (Low 0.50 / Medium 0.67 / High 0.85 / Ultra 1.00; BOUNDARIES design range 0.67–0.85) — do not restate a second ladder here; dynamic step-down if sustained frame time misses. UI stays native res.
- [ ] Occlusion culling project setting on + baked occluders for town blocks (§6); benefit on gl_compatibility, which has no depth prepass `[Sourced]`.

### 3. Budgets (guardrails, then device proof)

| Budget | Value | Status |
|---|---|---|
| Frame time | p95 ≤16.7 ms @60 sustained (BOUNDARIES; 8.3 @120, 33.3 @30 maths) | BOUNDARIES |
| Draw calls | BOUNDARIES.md only (pointer; no restated budget in this file) | Measure worst combat view on device |
| RAM | **D27: no hard cap** — 12 GB class first, leave headroom; ~512 MiB resident sprites / ~1.5–2 GB full game are guides (over = WARN debt) | Track static+VRAM/PSS in overlay, investigate growth; guide values never fail a gate alone |
| Textures | Per-class caps in 41/BOUNDARIES (hero atlas 256², 512 only on proof; lossless pixel/UI/hero, ASTC large tiling only); power-of-two | 41 owns; guide caps ≤1024²/2048² are `[Sourced]` calibration, not Eclipsia budgets |
| Dynamic lights | 1 directional (shadowed) + ≤2 shadow-casting local lights (BOUNDARIES/41); guide ranges of 2–3 dynamic / 3–5 shadowed omni are `[Sourced]` calibration above the Eclipsia cap | `[Sourced]` ranges → `[Proposal — budget]` Briarford night: 1 shadowed directional (moon) max, lamps mostly emissive/fake |
| Shadow distance | As short as gameplay allows; example cuts directional max distance 100 → 40, orthogonal single cascade on mobile | `[Sourced]` example → tune to iso view size (camera sees limited ground, shadows beyond view+margin are waste) |
| Transparent overdraw | Few, small, short-lived | `[Sourced]` principle; Dual dagger trails/particles capped in §7 |

Draw-call counting note: monitor counts rendered calls, culled objects excluded `[Sourced]` — measure in the worst real view (a real combat pocket — ford/orchard/east edge, 07 — with particles and NPCs; the plaza itself is a no-combat safe node, 07/17, so a plaza-combat capture is perf-benchmark fiction only, never gameplay), not an empty street.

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

- [ ] **MultiMeshInstance3D** for repeated identical geometry: trees, rocks, fence posts, grass tufts, debris, crowd dressing — thousands of instances, one draw call `[Sourced]`. Partition spatially (per street/block) so one MultiMesh bound does not defeat culling `[Sourced]`.
- [ ] Automatic instancing of identical MeshInstance3D is **Forward+-only**, not gl_compatibility, and needs opaque/alpha-tested materials `[Sourced]` — on Android, do not assume identical nodes batch; use MultiMesh/shared materials deliberately.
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
- [ ] Omni/Spot: small range, distance fade, shadows off by default; lamp glow = emissive + halo sprite + baked light pool decal. gl_compatibility per-mesh light limits exist — verify caps in Blazium 0.9.149 on device `[Sourced]` — overlapping lights in the plaza add up fast.
- [ ] No SDFGI/VoxelGI/SSAO/SSR/volumetric fog in the Android look `[Sourced renderer limits]`; fake bounce with ambient/hemisphere fill + vertex/texture AO.
- [ ] Characters/enemies: blob/contact shadow or one real shadow from directional; do not give every enemy a shadow-casting light. Dual daggers (combat layer, D26): emissive-look sprites, no dynamic light per dagger (one fake light for ultimate at most, tested); idle 0 crystals (D24).

### 7. Transparency, particles, shaders (overdraw discipline)

- [ ] Transparent objects render back-to-front, cannot sort/batch like opaque, cost overdraw: **as few as possible** `[Sourced]`. Split meshes so only the truly transparent part uses a transparent material `[Sourced]`.
- [ ] Cutouts (foliage, fences, banners): alpha-scissor/hash instead of alpha blend where edges allow `[Sourced]` — **but** discard can defeat early-Z/hidden-surface removal on some mobile GPUs `[Sourced, conflicting]`. Settlement test: A/B the Briarford tree/fence set on device (blend vs scissor vs opaque low-poly) and keep the measured winner per asset type. Pixel-art hard edges usually favour scissor; large screen-covering cutouts are the risk case.
- [ ] Particles: GPUParticles3D runs in Compatibility minus trails/sub-emitters/SDF/`emit_particle()` (24/28); CPUParticles3D default for small deterministic counts. Per-effect device proof owed (NOT RUN). Cap count **and screen size** — a few huge soft particles cost more fill than many small ones `[Sourced, general mobile]`. Dual dagger trails, hit sparks, corruption wisps: pooled, capped, no fullscreen additive layers stacking.
- [ ] Shaders: minimal custom shader beats StandardMaterial3D ubershader for simple props `[Sourced guide]`; precompute in vertex, pass varyings; avoid dependent texture reads, dynamic branching, screen/depth texture reads (refraction etc. are mobile killers) `[Sourced]`. Few texture samples per fragment; no `discard` without the A/B above.
- [ ] Pixel-style shader (nearest, palette, dither fade) must be profiled in the plaza at native phone res — "simple looking" ≠ cheap if it samples screen texture every pixel.

### 8. CPU: GDScript, physics, AI, navigation

- [ ] Cache node refs in `_ready()` (`@onready`), never `$Node` lookups / group scans per frame; throttle AI/pathfinding (e.g. every N frames, staggered per enemy); reuse arrays, avoid per-frame allocations `[Sourced guide]`.
- [ ] No `print()` in hot paths in device builds `[Sourced checklist]`.
- [ ] Physics: simple collision shapes, layer/mask discipline (workflow 01 §6), sleeping/static bodies for town, Dual dagger hits via areas/shape queries with masks — not rigid bodies per dagger (daggers are a 2D combat layer, D26). Profile `Time > Physics Process` before changing tick rate.
- [ ] Navigation: repath on interval/target-move threshold, not every physics frame per enemy; avoidance only for agents that need it; cap active combat AI count per arena `[Proposal — budget]` and prove worst case in a real combat pocket (ford/orchard/east edge) with NPCs fleeing — never stage it as plaza gameplay (plaza = no-combat safe node, 07/17; a plaza-fight variant is benchmark fiction only).
- [ ] Animation: the cast is detailed 2D sprites (PB-D1), never skinned 3D characters — limit sprite-animation updates in view and reduce distant NPC animation rate; the skinned-mesh cap binds only any separately approved 3D enemy/prop, and no per-frame skeleton work runs for off-screen actors.
- [ ] Loading/streaming: threaded loads, prewarm shaders/materials for combat effects before the fight (first-use hitch), pool enemies/projectiles/particles/damage numbers.

### 9. Profile properly (the workflow, not a vibe)

1. **Reproduce on device:** worst view script — Briarford plaza as a **benchmark-fiction capture only** (the plaza has no combat in gameplay, 07/17; enemies are capture-spawned for load, never a gameplay encounter): Elyra (Ch1 kit = Dual + Dawnbrand; any ultimate load is later-kit fiction, not Ch1) + max enemies + NPCs + lamps (night if applicable), 60 FPS cap, record device model, renderer, resolution scale, build type (debug vs release). Pair it with the same load in a real combat pocket (ford/orchard/east edge) so the fiction never substitutes for a gameplay worst case.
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
- [ ] Renderer = gl_compatibility for Android, documented; Forward+/Mobile absent from Android export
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
> Gate status 2026-12-28: NOT RUN until run; owner: 08 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).
- [ ] Release build, two devices, worst-view scenario, 25+ min thermal soak
- [ ] 60 FPS sustained on minimum-spec device at Medium preset (or recorded, owner-visible exception)
- [ ] No VRAM growth across area transitions; no first-use shader hitches in combat
- [ ] Low preset capture still readable; settings menu works
- [ ] Numbers reported with device/preset/build — PASS/FAIL/BLOCKED/NOT RUN, no editor-FPS claims
- [ ] Independent QC re-ran the scenario (maker does not self-QC)

## Settings / numbers summary

| Item | Start value | Status |
|---|---|---|
| Renderer (Android) | `gl_compatibility` LOCKED | BOUNDARIES lock |
| Frame budget | p95 ≤16.7 ms @60 (BOUNDARIES) / 8.3 @120 / 33.3 @30 maths | BOUNDARIES |
| Draw calls | BOUNDARIES.md only (pointer) | Measure worst view on device |
| Shadow atlases | 2048 directional + positional (vs 4096 default) | `[Sourced]` example |
| Directional shadow distance | ~40 example, orthogonal cascade | `[Sourced]` example, tune to iso view |
| Resolution scale presets | 52 §9.1 ladder (pointer; Medium 0.67) bilinear | `[Proposal — budget]`; scale maths `[Sourced]` |
| Texture caps | 41 per-class table (pointer); POT; compression per class, never blanket VRAM on pixel atlases | 41/BOUNDARIES |
| Dynamic lights visible | 1 directional + 2–3 omni/spot | `[Sourced]` guide range |
| Physics ticks | 60 start (30 only with feel test) | `[Proposal — budget]`; 30 is `[Sourced]` suggestion |
| Thermal soak | 30 min continuous | `[Sourced]` checklist |

## Pitfalls

- **Profiling in editor / Forward+ or Mobile and shipping gl_compatibility** — different GPU, different renderer, meaningless numbers `[Sourced]`.
- **ETC2/ASTC enabled but not reimported** — uncompressed textures ship anyway `[Sourced]`.
- **Designing VFX on trails/sub-emitters/SDF/`emit_particle()`** — those four do not run in Compatibility (GPUParticles3D itself does, 24/28); mesh ribbons/pooled emitters/scripted convergence instead.
- **Assuming identical MeshInstance3D batch on Android** — automatic instancing is Forward+-only `[Sourced]`; use MultiMesh.
- **FSR/TAA/SDFGI/SSAO in the Android plan** — unavailable on gl_compatibility; bilinear scaling is the route `[Sourced]`.
- **Uncapped FPS** — heat → throttling → "random" stutter `[Sourced]`.
- **Alpha blend everywhere / huge soft particles / stacked glow** — overdraw is the mobile boss fight `[Sourced]`.
- **Discard everywhere without testing** — can kill early-Z on some GPUs; A/B cutouts `[Sourced, conflicting]`.
- **Every lamp a shadowed OmniLight** — atlas thrash, clustered-light cost, thermal throttle.
- **Optimising triangles while fill-bound** (or vice versa) — do the 0.5-scale split test first `[Sourced]`.
- **Minute-2 FPS as the verdict** — thermal soak or it did not happen.
- **Debug build / mismatched templates** — wrong numbers or instant-close Android builds (0.9.149 templates, workflow 01).

## Eclipsia-specific notes

- **Briarford plaza combat load is a benchmark fiction, not a scene:** the plaza is a no-combat safe node in gameplay (07/17; corruption never in plaza) — enemies/telegraphs placed there exist only in a labelled perf capture, never as an encounter, tutorial, or story beat. As a capture it is still the densest load available: Elyra (Ch1: Dual + Dawnbrand; ultimate load = later-kit fiction) + capture-spawned max Chapter 1 enemies + NPCs + banners/foliage cutouts + lamps. If that holds 60 on minimum-spec at Medium, streets/interiors will follow — and the same load must also be proven in a real combat pocket (ford/orchard/east edge), where combat actually happens.
- **Dual crystal daggers (D26):** 2 separate combat-layer 2D sprites + trail (never meshes/MultiMesh, never baked into the body sheet; idle hidden, 0 floating crystals D24), pooled nodes, emissive-look + halo fake glow, capped ribbon trails; no per-dagger lights, no per-attack instantiation. The paused 12-shard route is spec-ready only. Ultimate is the particle/overdraw worst case — profile it specifically.
- **Pixel-style textures help performance** (small textures, few samples) only if nearest/mipmap/compression settings are right; pixel look via fullscreen post can cost more than it saves — measure (workflow 01 §8).
- **Iso camera is a performance gift:** fixed angle/distance = tight shadow distance, predictable view size, aggressive culling/chunking, baked lighting that matches the one view. Spend the savings on characters/combat readability, not on unseen geometry.
- **120 FPS** is a stretch goal for strong phones, never the baseline that minimum-spec must meet; battery/heat honesty in settings.
- **Open world later:** streaming/chunk budgets get their own ticket with device proof; do not pre-pay streaming complexity in Briarford, but keep chunked spatial layout (workflow 01 §5) so it remains possible.
- **Reporting:** every performance claim names device, preset, build type, scenario and duration. "Smooth" without those is NOT RUN.

## Sources

- Optimizing Godot for Mobile field guide (renderer hierarchy, settings, texture caps, lighting/shader/CPU rules, pre-ship checklist): https://slicker.me/godot/mobile-optimization.html
- Godot 4 mobile optimization Android/iOS (Mobile vs Compatibility, renderer feature limits, ETC2/ASTC reimport trap, per-platform override, real-hardware profiling): https://gtstu.com/godot-4-optimize-android-ios/
- Resolution scaling docs (bilinear all renderers, FSR Forward+ only, per-axis scale maths, CPU-vs-GPU troubleshooting): https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html
- Optimizing 3D performance (culling, occlusion, transparency, LOD, MultiMesh, baked lighting, Forward+-only auto-instancing): https://github.com/godotengine/godot-docs/blob/4.1/tutorials/performance/optimizing_3d_performance.rst
- Occlusion culling docs source (Mobile renderer benefit, occluder setup, fully-occluded AABB rule): https://docs.godotengine.org/pt-br/4.5/_sources/tutorials/3d/occlusion_culling.rst.txt
- The Profiler docs (frame/physics/idle time, Self vs Total): https://docs.godotengine.org/en/4.4/tutorials/scripting/debug/the_profiler.html
- Performance class docs (monitors, draw calls, debug-only/delay caveats): https://docs.godotengine.org/en/4.2/classes/class_performance.html
- Godot optimization skill (frame budgets 8.3/16.6/33.3 ms, monitor thresholds): https://github.com/siyangsun/godot-skills/blob/HEAD/skills/godot-optimization/SKILL.md
- Optimize 3D assets for Godot (LOD/HLOD, MultiMesh partitioning, AABB/culling, import options): https://www.messypoly.com/learn/optimize-3d-assets-godot
- Rendering pipeline skill (renderer feature gaps: SDFGI/VoxelGI/SSAO/SSR/TAA/FSR, scaling modes): https://mcpfield.com/en/skills/rendering-pipeline
- 3D lights and shadows guide (Mobile per-mesh light limits, directional atlas sharing, bake modes): https://godotlab.org/en/tutorials/3d-lights-and-shadows
- Mobile 2D performance, general mobile principles (tile-based GPUs, fill rate, overdraw, ETC2/ASTC bandwidth): https://egmatic.com/blog/optimize-2d-games-mobile-performance
- Blazium engines docs (0.9.149 Android fix, template matching): https://docs.blazium.games/docs/engines
