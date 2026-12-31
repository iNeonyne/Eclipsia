---
name: android-device-proof
description: POCO X6 Pro device proof for Eclipsia Blazium 0.9.149 builds - 1080p internal, FPS/frame-time/thermal/touch, draw-call guardrails, APK export, adb/Perfetto/scrcpy profiling. Use before scale-up or any performance/playable claim. NOT RUN until on device.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# Android Device Proof (re-based 2026-12-31)
POCO X6 Pro 5G, 12GB RAM class first, don't use it all. No perf/
playable claim without on-device numbers. Today: NOT RUN.
## Current lock (2026-12-31, wins over history in this file)
- Blazium 0.9.149 + GDScript, Android, POCO X6 Pro 5G (12 GB) class first.
  Chapter 1 NOT READY, Slice Proof NOT PASSED (only gate), final art 0.
  POCO/FPS/touch/thermal + fresh-player playtest NOT RUN until run.
- Character: 128px hair-to-feet, 4 heads (head 32px), 160x160 cell,
  anchor (80,144), 8 directions ALL DRAWN (no mirror/flip), walk 8,
  full MC set 40/dir=320 (named NPC 144, background 96, same 128px),
  24fps timeline holds, 64-colour GAME palette (~34/hero, ~24-34 NPC),
  1px dark outline, normal map (+spec where needed), ellipse runtime
  shadow, 1080p (1920x1080) internal/judging. Concept = reference only,
  redraw simplified; never trace/convert the concept image as sprite.
- QC: visual >=85 AND style >=85 = lock candidate; 70-84 usable for
  integration/device only; <70 redo. Maker never self-QC. Owner look
  verdict final both ways. Candidate != done (validator PASS + IQC
  PASS + integration + owner verdict). Temporal proof for motion.
  Specific measured defects + concrete fixes. Breaker max 3 rounds.
- Roles: Mue1 orchestrator/code/pipeline/characters only; Mue2
  art/environment, no characters; Mue3 research/QC/acquisition.
- Money excluded (owner 2026-12-31): free/open/our-built only. Any
  step needing money = parked, free alternative or NOT RUN
  (blocked-money-excluded). No spend/publish/delete without owner.
- Superseded, do not judge by: 75+75 lock bar (raised to 85+85,
  owner 2026-12-31), Cainos/iso 64x32/48px, >=90 sendable,
  iso >=80, 640x360 judging, pixel filter, selout, mirrored dirs,
  150px/720p cast, Unity. History/variants kept, not authority.
  Authority: Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md,
  CHARACTER-PIPELINES.md, STUDIO-PIPELINES.md.

## Proof sequence (smallest first)
1. Export debug APK (Blazium 0.9.149 templates), record SHA-256,
   install via adb on POCO, cold start to first playable frame timed.
2. Fixed camera path + free walk of slice route at 1080p internal:
   FPS avg + 1% low, frame time mean/p95/max, draw calls, tris,
   memory (Performance monitors + Perfetto), screenshot/video at
   game size (character 128px read, normal/shadow under moving light).
3. Touch only: joystick/buttons latency, multi-touch combat,
   mis-tap count, Back/pause/background-resume, save/load on device.
4. Worst scene: town centre day+dusk+night+rain, max lights/
   particles/cast; 10+ min thermal soak, FPS before/after, throttling
   noted. Emulator/desktop/Xvfb never substitutes.
5. APK size; AAB/signing path only when release decision exists.
   Install/in-game updater download NOT RUN until done on phone.
## Budgets = chosen guardrails, device decides
Quality > caps; exceed with coordinator note when quality needs it,
never cut visible quality to hit a number, never present cap as
hardware truth. Starting guardrails: 1080p internal (640 comparison
only, labelled, never judging basis); draw calls target <~150 town
view, investigate >500; 1 directional shadow, atlas <=2048; real
lights small, fake pools/emissive first; MultiMesh repeats chunked
for culling, shared materials/atlases, ASTC/ETC2 where palette-safe
(check palette diff), lossless Nearest sprites, mipmaps off sprites.
Renderer (Mobile vs Forward+) undecided until this proof: Forward+
effects must pass on POCO/Mali or be replaced; silent fallback =
finding, report renderer actually used.
## Tools (free/open/our-built only)
adb/Android SDK/JDK17, Blazium templates, Perfetto, scrcpy, odiff,
RenderDoc/AGI CLI where headless works (GUI NOT RUN if not run),
astcenc/KTX, our perf-logger/proof-capture when built. Debuggable
build for capture. Money-needing step = parked + free alternative
or NOT RUN (blocked-money-excluded).
## Gate / report
Slice Proof needs this + fresh-player + IQC>=85+85 + owner verdict.
Report: build SHA · device/Android · renderer/resolution actually
used · FPS avg/1%low, frame ms, draws/tris, cold start, memory,
APK size · thermal soak result · touch defects · screenshots/video
paths · PASS/FAIL/NOT RUN per axis · NOT run named. Candidate != done.
