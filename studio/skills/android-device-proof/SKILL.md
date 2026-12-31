---
name: android-device-proof
description: POCO X6 Pro device proof for Eclipsia Blazium builds — Mobile renderer FPS/thermal/touch test plan, draw-call/shadow/texture budgets, APK/AAB export, profiling with RenderDoc/AGI/adb. Use before scale-up, pivot adoption, or any performance claim.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/android-device-proof/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

# Android Device Proof (Eclipsia)

Device: POCO X6 Pro 5G, 12GB RAM. Target that class first, don't use
it all. No performance claim without on-device numbers: PASS/FAIL/NOT RUN.

## Proof sequence (smallest first)
1. Export debug APK (Mobile renderer), install via adb, boot to scene.
2. Fixed camera path + free walk: FPS avg/1% low, frame time, draw
   calls, triangles (Performance monitors), 10 min thermal soak.
3. Touch: joystick/buttons latency, multi-touch combat, Back/pause.
4. Worst scene: town centre day + night + rain, max lights/particles.
5. Cold start time, memory, APK size; AAB + signing for release path.

## Budgets (chosen starting limits, device decides)
- Internal render 640x360; shadow atlas 2048 max, 1 directional shadow.
- Draw calls target <~150 in town view (rule of thumb, verify).
- MultiMesh repeats, shared materials, ASTC/ETC2 textures, atlases.
- Real lights small budget; emissive/fake pools first.
- No Forward+-only features unless this proof passes with them on.

## Tools installed
adb/Android SDK/JDK17, Blazium export templates 0.9.149, RenderDoc 1.47
CLI, Android GPU Inspector 3.3.3 gapit CLI (GUI NOT RUN), astcenc,
KTX-Software, gltfpack/glTF-Transform. GUI profilers may fail headless;
CLI capture is the agent path. Device capture needs debuggable build.

## Gate
Slice Proof gate before Gate 1A (rewrite brief): playable slice +
device proof + user look verdict. Freeze direction after verdict until
this proof passes. Candidate != done.
