# P0-REN-01 — Renderer bake-off Compatibility vs Mobile (gate G0)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Lead: Performance/Release (roles/12). Playbooks: 52, 24, 08, 28, 29.
Engine: Blazium `0.9.149.release (4.8.dev.blazium).60a2daaec`
(`(historical, outside repo) tools/blazium (machine-local)/blazium`). Date: 2026-12-27.
Shared project `game/ (historical name Eclipsia-Godot)` was **not edited** (still
`gl_compatibility` + `.mobile` `gl_compatibility`, read-only check).
Chapter 1 not ready, Gate 1A 0/2 — unchanged by this ticket.

## Recommendation

**Primary: Mobile (Vulkan). Fallback/low tier: Compatibility
(gl_compatibility), authored as the base-look subset. Forward+ banned on
Android.** This matches playbooks 52 §1 / 24 / 28 §3.3 / 29 §3 / 08.

**Do not flip the shared `project.godot` yet on this evidence alone.**
The VM has no Vulkan device (below), so the Mobile arm has **no visual
or performance proof** from this run. Flip is a coordinator decision
inside this ticket, ideally after the same greybox (or Briarford-density
scene) runs on the POCO X6 Pro in both renderers (P1-AND-01 path).
Until then: no look tuning on Compatibility as if it were final, and no
feature that only exists in one arm may carry gameplay readability.

Rationale (playbook-sourced, not VM-measured): dense iso town/combat is
a scaling-cost workload (many meshes/lights/particles) where
Compatibility's low-base/high-scaling cost shape loses; Mobile gives
linear single-pass lighting, full glow for emissive shards, particle
trails/SDF collision, alpha-to-coverage, FXAA/SMAA, ASTC, ubershader
precompile. Compatibility keeps widest/oldest-device reach and is the
automatic fallback when Vulkan/RenderingDevice is unsupported — which
this run demonstrated live (below), including that the fallback look is
the Compatibility look, not the Mobile look.

## Method

Isolated project `project/` (own `project.godot`, main scene built in
`main.gd`): ortho iso camera (size 17, yaw 45°, pitch ≈ −45°), ground +
stone plaza, 12 houses (box + prism roof, pixel-ish nearest-filter
procedural textures), well, 6-step stairs, emissive crystal + 5 shards
(emission energy 3.0), GPUParticles3D ×256 (cyan, left of crystal),
CPUParticles3D ×256 (orange, right), **1 shadowed DirectionalLight3D**
(orthogonal shadow, max distance 45 m, 2048 atlas) + 1 unshadowed omni,
Environment with filmic tonemap, depth fog, glow, and SSAO enabled
(SSAO = Compatibility-only probe). 1280×720. Renderer selected per run
by CLI only: `--rendering-method gl_compatibility --rendering-driver
opengl3` vs `--rendering-method mobile --rendering-driver vulkan`.
Warm-up 5 frames, 14 sampled frame times, viewport capture, monitors
via `RenderingServer.get_rendering_info`. Logs in `logs/`, captures in
`captures/`.

## Results — honest rungs

| Check | Result |
|---|---|
| Compatibility runs under Xvfb (real renderer capture) | **PASS** — Mesa llvmpipe OpenGL 4.5, `method_name=gl_compatibility`, capture `captures/compatibility.png` |
| Mobile (Vulkan) runs under Xvfb on VM | **FAIL (VM limit, not engine verdict)** — `VK_KHR_surface not found`, no Vulkan ICD on VM; engine fell back to OpenGL/Compatibility and ran that. Capture renamed `captures/mobile_request_fell_back_to_compatibility.png` — it is **not** Mobile evidence |
| Headless (`--headless`) Compatibility | **PASS (logic only)** — dummy display, 0 draw calls, no capture possible |
| Headless Mobile | **PASS (logic only)** — reports `method_name=mobile`, dummy display, 0 draw calls; proves scene/scripts load under Mobile setting, nothing visual |
| Mobile visual look (glow/shadows/particles/SSAO absence) | **NOT RUN** — no Vulkan device on VM |
| Device proof (POCO / floor device, thermals, pacing) | **NOT RUN** — Neonyne device gate, P1-AND-01 |
| Shared project flipped | **NOT DONE** (by design; coordinator approval) |

### Observed in Compatibility capture (real Blazium renderer)

- **GPUParticles3D render on Compatibility** (cyan plume visible) in
  Blazium 0.9.149 — transform-feedback path. This **contradicts**
  playbooks 08/24/29 ("silently absent on Compatibility") and confirms
  28 §3.1's `[verify in Blazium]` note. Playbooks need a correction
  (flagged for coordinator/Scout; not edited here — write scope).
  Still absent on Compatibility per 52/28: particle trails, SDF
  collision, sub-emitters, compute shaders.
- CPUParticles3D render (orange plume) — works in both arms by design.
- **Glow works** (halo around crystal/shards, `compatibility.png` vs
  `compatibility_none.png`); simplified/reduced vs Mobile per 52 §2.
- **Directional shadows render** (house/well contact shading); shadowed
  lights are multi-pass sRGB-blended on Compatibility (52/28), so light
  energy tuned here will not transfer 1:1 to Mobile.
- **SSAO is active on Compatibility** and roughly doubled VM frame time
  vs glow-only (below). SSAO **does not exist on Mobile** — it must not
  be part of the shared look (vertex/texture AO instead, 24 §2).
- Fog + filmic tonemap render; plaza reads washed at these settings —
  greybox probe values, not a look verdict.

### Numbers (VM-only, llvmpipe software GL, heavy parallel-agent load)

⚠️ **Not device proof, not a renderer comparison.** CPU software
rendering under load average up to ~16 on a shared VM; frame times are
seconds-scale and contention-dominated. They only show relative post
cost on llvmpipe and that the scene runs.

| Run | Frame ms avg / p50 / p95 (n=14) | Draw calls | Primitives | Objects | Video mem |
|---|---|---|---|---|---|
| Compatibility, glow+SSAO+fog | 1922 / 1589 / 3800 | 107 | 3,432 | 107 | 22.95 MB |
| Compatibility, glow only | 949 / 877 / 1507 | 107 | 3,432 | 107 | 22.95 MB |
| Compatibility, no post | 923 / 831 / 1284 | 107 | 3,432 | 107 | 14.76 MB |
| Mobile requested → fell back to Compatibility | 2379 / 2568 / 3101 | 107 | 3,432 | 107 | 22.95 MB |

Draw calls/primitives are scene-structural (107 mesh/particle objects,
shared materials, no auto-instancing outside Forward+) and should be
similar on Mobile for the same scene — but that is **unmeasured** until
a Vulkan run exists; Mobile and Compatibility also count differently
(role 12 §5.1), so name the renderer with any future number.

## Feature differences that matter (sourced 52 §2 / 24 §2 / 28 §3.1)

| Area | Compatibility | Mobile |
|---|---|---|
| API | OpenGL ES 3.0 (Android) | Vulkan via RenderingDevice |
| Lighting | Forward, shadowed lights multi-pass, sRGB blend | Forward single-pass, linear |
| Glow | Yes, simplified | Yes, full controls |
| SSAO | Yes (simplified, 4.6+) — **trap: vanishes on Mobile** | **No** |
| Particles | GPU particles run (proven above); no trails/SDF/sub-emitters | Trails + SDF collision + compute |
| AA | MSAA 3D, no alpha-to-coverage, no FXAA/SMAA | MSAA + alpha-to-coverage + FXAA/SMAA |
| Colour | RGBA8 LDR | RGB10A2 medium HDR |
| Textures | ETC2 only | ASTC |
| Shader warm-up | Manual (no ubershaders) | Ubershaders/pipeline precompile |
| PCSS soft shadows | No | Omni/spot only (not directional) |
| Resolution scaling | Bilinear only | Bilinear only (FSR is Forward+-only) |

## Forward+-only features — banned for Eclipsia Android

Never design around these; they exist in neither mobile renderer:
SDFGI, VoxelGI, SSIL, SSR, volumetric fog / FogVolumes, TAA, FSR
1.0/2.2, automatic instancing of identical MeshInstance3D (use
MultiMesh/shared materials), clustered lighting scale, normal/roughness
buffer (no normal-based screen outlines), directional PCSS/contact
hardening, RGBA16F HDR pipeline. Forward+ itself: never for Android
exports, and not as a desktop look target (mobile-only game).

## Gate G0 verdict

**BLOCKED on device/Vulkan proof for a final lock; recommendation
recorded.** Compatibility arm: PASS (runs, captures, features probed).
Mobile arm: NOT RUN visually (VM has no Vulkan ICD — `VK_KHR_surface`
missing; fallback to Compatibility proven instead, which is itself
useful evidence). Decision recorded with captures + numbers per ticket
acceptance; the flip + Mobile look/perf proof remain coordinator +
P1-AND-01 device work. Independent QC (Texture/Material look check +
Test/QC) still owed — maker ≠ QC.

Next steps for coordinator:
1. Approve/reject Mobile-primary direction; if approved, schedule the
   `project.godot` flip (`mobile`/`mobile`, keep fallback on) as its
   own change with re-capture — not done here.
2. Run this greybox (or Briarford-density successor) on POCO X6 Pro in
   both renderers via P1-AND-01; record frame-time distribution, draw
   calls with renderer named, thermals; force Vulkan failure once to
   prove Android fallback boots.
3. Correct playbooks 08/24/29 GPUParticles-on-Compatibility claim
   (proven false in Blazium 0.9.149; trails/SDF/sub-emitters still
   Mobile-only).
4. Record explicit floor device (e.g. Vulkan 1.1+, RAM, Android
   version) — "most mobiles" is not testable (28 §3.4).

## Evidence paths

- Report: `studio/p0/P0-REN-01/report.md`
- Project: `studio/p0/P0-REN-01/project/` (`project.godot`,
  `main.tscn`, `main.gd`)
- Captures: `captures/compatibility.png` (glow+SSAO+fog),
  `captures/compatibility_glow.png`, `captures/compatibility_none.png`,
  `captures/compat_bare.png` (no post/particles/shadow reference),
  `captures/mobile_request_fell_back_to_compatibility.png` (fallback
  proof, **not** Mobile)
- Logs: `logs/compatibility.log`, `logs/compatibility_glow.log`,
  `logs/compatibility_none.log`, `logs/mobile.log`,
  `logs/headless_compatibility.log`, `logs/headless_mobile.log`,
  `logs/compat_bare.log`

No publish/spend/send. No shared-project edits.
