# 29 — Mobile-Only Android: Touch, Performance, Play Store

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: mobile touch/performance only; release/Play = 35, privacy = 38. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** live touch kit = Dual short pure-crystal daggers only (D26), idle **0 floating crystals** (D24); form-swap/Sword/Scythe controls are **paused/spec-ready**, no button to ship. **D27 no hard RAM cap:** 12 GB RAM class first, leave headroom; ~512 MiB sprite / ~1.5–2 GB game guides — tier/PSS numbers below are calibration/WARN debt, not hard gates or authoring ceilings that fail a build alone; lower tiers = later optimisation. **D28:** proximity-only loading, no borders/story-flag load gates.

## 1. What mobile-only changes

- One input scheme to perfect: thumbs on glass. No keyboard shortcuts hiding
  a broken touch flow, no mouse hover, no right-click, no Esc key.
- One performance envelope: passively cooled phone, ~3–6 W, thermal
  throttling after minutes `[S]`. A cold 2-minute FPS number is not proof.
- One store: Google Play. AAB, target API, signing, testing tracks, Data
  safety, content rating — a 5–7 week process, not a final upload task.
- Sessions are interruptible: calls, notifications, lock screen, low battery,
  process death. Save/pause/resume must survive all of them.
- Screen variety is the variety: 16:9 → 20:9+, notches/cutouts, rounded
  corners, gesture vs 3-button nav, 60/90/120 Hz, small vs large phones,
  tablets only if deliberately supported (tablet support undecided; phone-first, §1).

## 2. Touch controls — layout to build first

Isometric is an advantage: no camera-rotation thumb (unlike Genshin), so the
right thumb is free for combat. Spend that on clarity, not more buttons.

```text
┌──────────────────────────────────────────────────────────────┐
│ HP/form        objective            minimap   pause/menu     │ top = infrequent
│                    clear centre: Elyra,                      │
│                    enemies, telegraphs                       │
│  ◯ floating joystick              Ult ○    Form ○            │
│                                   Skill3 ○                   │
│        (left thumb: move)    Skill2 ○   Skill1 ○             │
│                                   Dash ○  ATTACK ◎           │
│                                        Interact ◌ (context)  │
└──────────────────────────────────────────────────────────────┘
        safe-area inset on all sides; nothing critical at edges
```

- `[P]` **Landscape lock.** Portrait crushes an iso field + 6-button cluster.
- `[P]` **Max 6 always-visible combat buttons** right: Attack, Dash,
  Skill 1–3, Ultimate. No form-swap button (paused, D26). Interact is
  contextual, appears in an otherwise-empty slot — positions never move.
  Genshin's 7 right-thumb combat controls are the overload to avoid `[S]`;
  Diablo Immortal's iso skeleton (floating stick left, big attack right,
  skills in arc, menus top corners) is the proven pattern `[S]`.
- `[P]` **Contextual dimming, same positions:** town/dialogue → skills/ult
  ~35% opacity, Interact prominent; combat → full. Never relocate buttons.
- `[P]` Frequency = distance: Attack at right-thumb rest, Dash adjacent
  (panic press), Skills inner arc, Ultimate outer arc. Ultimate also
  damages Elyra, so it must not sit in the mash arc; distinct colour/shape,
  readiness pulse, red HP-cost ring at low HP, no confirmation modal.
  Optional "hold 250 ms to confirm ultimate" setting `[P]`.

### Sizes and reach

- `[S]` Floor: Android/Material targets ≥ **48×48 dp**, ≥ **8 dp** between
  targets. Menu minimums; mashed action buttons larger; hit area may exceed
  visible icon.
- `[P]` Hit-area diameters (dp): Attack 76–84, Dash 64–72, Skills 56–64,
  Ultimate 64–72, Form 52–56, Interact 56–64, pause/menu ≥48. Gap ≥8 dp
  `[S]`, aim 12 dp `[P]` Dash/Skills. Visible art ~15% smaller than hit area.
- `[P]` Design in dp/mm, scale by density, clamp HUD scale (don't shrink on
  1.5K phones, don't balloon on tablets). Opacity ~60–75% idle, ~95% +
  scale-up on press; every press acknowledged same frame — no physical
  click on glass `[S]`.
- `[S]` Frequent actions where thumbs rest (lower corners landscape),
  centre clear, nothing critical under a thumb or at system-gesture edges.

### Virtual joystick

- `[S]` **Floating, not fixed:** appears where thumb lands in a large left
  zone; centre follows if thumb pushes past edge. Fixed sticks are the top
  complaint (thumb drift).
- `[P]` Zone: left ~40% width, lower ~65% height, excluding top HUD band.
  Faint ghost ring at rest so new players find it.
- `[P]` Travel radius 36–44 dp; dead zone 0.12–0.18 of travel (general
  guidance 0.15–0.25 `[S]`; start low for fast ARPG, raise only on drift).
- `[S]` Response curve (fine → full speed), keep tracking finger outside
  ring, reset cleanly on release/cancel.
- `[P]` Stick up = screen up (camera-relative), 360° analogue, no 8-way
  snap. Walk/run by deflection; no sprint button — dash is burst movement.
- `[P]` No tap-to-move as primary (fights combat, hides destination under
  finger). Town-only optional, never in combat.

### Combat input rules

- **Buttons for everything timed; gestures only as redundant extras.**
  Swipe/double-tap dash fails under pressure, collides with system gestures;
  double-tap windows 250–300 ms `[S]` are unreliable for critical verbs.
- `[P]` Dash direction: joystick direction if held, else facing/last move.
  Dash must work while left thumb never lifts.
- `[S]` Forgiveness starting points: input buffer 83–133 ms, dodge cancels
  last 30–40% of attack recovery. **Flag:** existing Eclipsia 200 ms buffer
  is above this — `[P]` A/B on device; buffer is LOCKED 200 ms for all verbs — do not shorten per-verb without a user decision.
- `[S]` Aim model (Diablo Immortal): tap skill = auto-aim nearest; hold-drag
  from button = manual aim + ground telegraph, release fires. `[P]` Adopt:
  tap = soft auto-aim (canon), drag = line/AoE precision, drag back onto
  button cancels, telegraph shown **before** release.
- `[P]` Attack tap or hold-repeat; charged-variant hold threshold
  350–450 ms `[S]`.
- **No form-swap control** (D26: Dual daggers only live, Sword/Scythe
  paused). A form-swap button/radial is spec-ready only if a later
  decision unpauses form-switching; do not reserve thumb space for it.
- `[P]` Cooldowns: radial sweep + seconds under 3 s, greyed icon, flash +
  tick when ready. Pressed-on-cooldown = dull denied shake, never silence.
- Gestures allow `[P]`: drag-aim, tap-enemy soft-lock (clear marker, tap
  empty/re-tap releases), pinch zoom explore-only clamped, double-tap reset.
  Ban: edge swipes, swipe-only dash, two-finger combat, tilt/gyro essential.

### Safe areas, notches, system gestures

- `[S]` World bleeds edge-to-edge; interactive HUD inside safe area.
  Android 15/API 35+ draws under system bars/cutouts by default — mandatory.
  Combat buttons need gesture-safe inset, not just unobscured.
- `[S]` Godot route: `DisplayServer.get_display_safe_area()`,
  `get_display_cutouts()`. `[P]` Convert window px → canvas units, apply as
  HUD margins, **re-apply on every size/orientation change**; test both
  landscape rotations (cutout flips sides). Extra margin safe-area +12–16 dp
  `[P]` before any hit area.
- `[S]` Back = inward edge swipe; home = bottom swipe, cannot opt out.
  Immersive mode in gameplay `[P]`, buttons out of bottom gesture strip,
  Back = close menu/pause, never instant exit.
- `[P]` Bias Elyra slightly above screen centre (telegraphs below her not
  under thumbs); boss HP/objective top-centre.

### Multi-touch implementation (Blazium/Godot)

- `[S]` Track fingers by `InputEventScreenTouch/Drag` **index** in a dict;
  `canceled` = release. Plain `Control` buttons (mouse emulation) fire on
  release, no multi-touch — menus only. Combat buttons: custom touch or
  `TouchScreenButton`-style.
- `[P]` Fire on **press-down**, acknowledge same frame, resolve ≤~100 ms.
  `<~50 ms` feels instant, 100–150 ms noticeable `[S, secondary]`.
- `[P]` Robustness: move+dash+skill (3 touches) all register; second
  right-thumb touch doesn't cancel first; palm/edge touches outside hit
  areas ignored; pause/focus-loss/call clears all touch state, zeroes stick;
  slide off/on a button doesn't re-trigger.
- `[P]` Verify in actual Blazium 0.9.149 (e.g. built-in VirtualJoystick
  node?) — introspect classes, don't assume upstream Godot docs.

### Dialogue, menus, haptics, settings

- `[S]` Tap during typewriter = complete line; tap again = advance.
  `[P]` Whole dialogue box + margin is the target. Choices full-width rows
  ≥56 dp `[P]`, ≥8 dp gaps, no timed choices Ch.1.
- `[P]` **Fall-through trap:** tap ending dialogue must not become Attack.
  Switch input mode, swallow input 200–300 ms or until finger lifts. Same
  entering dialogue mid-combat.
- `[P]` Menus: drag-scroll with tap-vs-drag threshold; destructive actions
  separated + confirmed; Back closes topmost first; Skip needs hold/confirm.
- `[S]` `Input.vibrate_handheld(ms, amplitude)` + `VIBRATE` permission;
  slider/off switch. Richer Android primitives need plugin — `[P]` not Ch.1.
- `[P]` Sparse haptics, never every attack: dash 10–20 ms, ready/confirm
  15–25 ms, ultimate 40–60 ms, hurt 30–50 ms, denied double micro-tick.
  Tune on POCO X6 Pro (budget motors smear short pulses).
- `[P]` Cheap settings that fix mis-taps: button size, HUD opacity,
  drag-to-reposition + reset, left-handed mirror, haptics on/off+intensity,
  dialogue text size/speed. (Accessibility is in scope — see Renderer/settings; Neonyne
  deprioritised it; these are mis-tap fixes.)

### Touch testing

- `[S]` Real phone, two hands, one small + one large; mouse emulation
  cannot reveal drift/occlusion/multi-touch failure.
- `[P]` Matrix: POCO X6 Pro + smaller/older phone; 16:9, 19.5:9, 20:9;
  gesture + 3-button nav; both rotations; 60 + 120 Hz (buffers in ms).
- `[P]` Pass/fail tasks: run+dash+skill together; dash out of attack on
  reaction; ultimate under pressure without mis-tap; drag-aim + cancel;
  fast dialogue without attack on exit; Back through every menu;
  20–30 min fatigue/heat session.
- `[P]` Instrument: log mis-taps (between buttons), repeat presses <400 ms
  (believed dropped), stick re-grabs; debug heatmap + safe-area/hit-area/
  touch-index overlay. Film finger+screen for touch-to-response latency.

## 3. Performance — design target

**`[P]` 60 FPS is the design target. 90 = optional upper-mid/high mode.
120 = opt-in Performance mode, strong devices, reduced resolution/effects.
Never design around sustained 120.**

- `[S]` Budgets: 16.67 ms @60, 11.11 @90, 8.33 @120. CPU/GPU overlap —
  don't just add them; stalls matter.
- `[S]` Aim ~65–70% of frame budget at peak to stay smooth when warm.
- `[P]` Presets: **Battery 30 / Balanced 60 (default) / Smooth 90 /
  Ultra 120 (gated)**. Auto-detect first launch, player override,
  auto-step-down resolution/effects before FPS target.
- `[P]` Sustained design ceilings (worst combat, warm): ≤12.5 ms @60,
  ≤8.5 @90, ≤6.5 @120. Split @60: logic/AI/combat ≤3.5, physics ≤2.0,
  sprite anim ≤1.5, draw submission ≤2.5, GPU+shadows+post ≤8.0,
  UI ≤1.0, headroom ≥3 ms. Split figures are per-system ceilings under CPU/GPU overlap, not simultaneous entitlements — the ≤12.5 ms sustained ceiling binds. Proposal — rebalance after device capture.
- `[P]` Physics tick 60 Hz even at 90/120 render (interpolation if stable
  in Blazium — verify). 120 Hz sim doubles cost, ~no iso-ARPG benefit.
- `[P]` Spike rule: no normal-combat frame >2× target except loading.
  Streaming/shader-compile/texture-upload/save chunked/async.
- `[S]` PUBG Mobile gates 120 behind lowest graphics + specific chips;
  Genshin Android is 30/60 in practice. `[P]` Copy structure: 120 mode =
  lower scale + shadows low/off + fewer particles + no expensive post.
  Never "120 + Ultra". Promise only "up to 120 on supported devices".

### Thermals — the real boss

- `[S]` ADPF Thermal API: headroom 0.0→1.0, reduce workload before OS
  throttles. Documented adaptive-quality case: FPS stability 75%→96%,
  throttling delayed to ~22 min.
- `[S]` Cold phone > warm phone; compare first 2 min vs last 5 of 20 min.
- `[P]` **Soak test is acceptance:** 30 min town+combat+travel, fixed
  brightness, no charger, report min 0–2 / 10–15 / 25–30 separately.
  Cold results = NOT RUN as sustained proof.
- `[P]` Adaptive ladder, one step ≥20–30 s, hysteresis: render scale −0.1
  → shadow res/distance → particles/transparent VFX → foliage/distant NPC
  anim rate → FPS cap 120→90→60 (last, subtle notice). Frame-time-driven
  ladder works without ADPF plugin; don't block Ch.1 on ADPF.
- `[P]` Balanced tuned thermally sustainable indefinitely on mid tier.

### Renderer — gl_compatibility LOCKED

- `[LOCK]` `gl_compatibility` only (project.godot `rendering_method`
  + `.mobile`). No Mobile (Vulkan) primary, no Forward+, no flip
  ticket, no per-platform renderer override.
- GPUParticles3D runs in Compatibility (transform feedback); trails,
  sub-emitters, SDF colliders and `emit_particle()` do not — VFX
  must not depend on them. No compute/volumetric fog/SDFGI/SSR/
  FXAA/SMAA/TAA/FSR2. Simplified glow, LDR, ETC2 textures.
- Never switch renderer late: lighting/fog/glow/particles differ;
  a change is a user decision + full re-light/re-proof (28 §3.3).
- Accessibility in scope: text size/speed, shake off, colour never
  sole channel (RED telegraphs + shape/motion), hold/toggle and
  remap where 27 §7.5 requires; settings persist across update.

### Draw calls, triangles, overdraw

`[S]` Guide ranges disagree and sit above Eclipsia's caps (e.g. mid
350–700k tris / 80–150 draws, hero prop 5–12k) — calibration only,
never budgets. Eclipsia numbers: BOUNDARIES perf table + 41 §5.1
per-asset table (pointers). Tris <~8–16 px on screen waste quad shading.

`[P]` **Perf budgets: BOUNDARIES pointer only** — draw calls, tris,
frame time and renderer numbers live in BOUNDARIES (single source);
29 owns device tiers/touch, 08 owns device-proof method, 52 frame
cost. No second perf table in this file.

`[P]` Cast = 256×384 sprites (no triangle caps); 3D LOD0 caps live in
41 §5.1 (vegetation shares in 45 §9) — no second per-asset table here.
Dual daggers are a separate combat-only sprite layer, not instanced meshes (PB-D2: 0 floating idle crystals, Sword/Scythe paused).
LOD1 ~40–50%, LOD2 ~15–25% `[S convention]`.

- `[S]` MultiMesh = thousands of instances, one draw; no per-instance
  frustum culling → split by chunk. Mesh LOD + visibility ranges + occlusion
  culling core. Transparent = sorted, expensive, minimise/split. Bake static
  lighting; realtime lights/shadows/GI costliest.
- `[P]` Iso tactics: streaming cells ~1.5× frustum; full-rate AI/anim only
  in view+margin, distant AI 5–10 Hz, freeze distant anim; merge static
  modular pieces per chunk/material; atlas by district; shared material per
  atlas; no shadow casting small clutter/grass/distant LOD; blob shadows
  crowd NPCs low tier.
- `[P]` **Overdraw is the hidden risk:** foliage alpha + fog + crystal VFX +
  glow over dense town busts GPU while tris look fine. Budget transparent
  screen coverage. Worst-case test: rain/fog + forest + ultimate + town lights.

### Textures, memory, size, battery

- `[S]` ETC2 mandatory GLES3, universal fallback, medium quality. ASTC
  4×4 8bpp → 12×12 0.89bpp; 6×6 3.56bpp diffuse balance, 8×8 2bpp
  aggressive, 4×4 normals/UI. 2048² RGBA 16 MiB (+mips 21.3); ASTC 6×6
  ~1.78/2.38 MiB; ETC2 RGB ~2/2.67. Mips +33%. ASTC broad on Vulkan-era
  Android. Godot: Import ETC2 ASTC + reimport.
- `[S]` Pixel-art warning: VRAM compression ~4× smaller but shifts flat
  colours; ETC2 worst (44.2% px off ≥16 levels), ASTC 4×4 best compressed
  (3.9%) still alters alpha edges.
- `[P]` **ETC2 only (gl_compatibility LOCKED; ASTC inert).** 3D albedo/ORM
  ETC2; UI/text and 2D cast/UI/VFX lossless + nearest (compression shifts
  flat pixel colours). Caps: cast atlas 1024–2048; enemy/NPC 512–1024 shared;
  district atlases 1024–2048; no solo 1024 small props; mips everything but UI.
- `[P]` Texture resident tier figures (Low ~200 MB, Mid ~350, High ~600; anchors `[S]`
  250 low / 500 mid) are **calibration under D27, not hard caps**: resident
  sprites vs the ~512 MiB guide = WARN/optimisation debt, 12 GB class first.
- `[S]` Android lmkd kills on total PSS; >~400 MB PSS risks kills on 4 GB
  budget (typical apps; games exceed — warning not cap). Genshin: 4 GB min,
  6 GB rec. Godot guide anchor ~512 MB mid.
- `[P]` PSS calibration steady open world: Low (4 GB) ~900 MB, Mid (6–8 GB)
  ~1.4 GB, High (8–12 GB) ~2.0 GB — read against the D27 ~1.5–2 GB game
  guide as WARN debt, **never a hard RAM gate** (12 GB class first, leave
  headroom; lower tiers later optimisation). Streaming cache cap + LRU is a
  cache policy, not a RAM cap; never
  whole Ch.1 resident; music streamed Ogg, short SFX RAM; pools for
  Dual/projectiles/VFX/enemies, zero per-frame combat allocation;
  low-memory trim drops caches/mip bias. Measure `dumpsys meminfo` PSS.
- `[P]` Size budgets are 68 §4.1's (owner; summary only): Ch1 compressed download
  ≤200 MB target (>350 ship-block), installed ≤900 MB after Ch6 / ≤1.6 GB after
  Ch12. Component ceilings here must sum inside those: engine+code+UI+fonts
  ≤80 MB, audio Ch.1 per 14 §14 (music ≤25 + ambience ≤8 + SFX ≤12 MB).
  AAB arm64-only Play; ETC2 textures; install-time Ch.1, on-demand later;
  delta-friendly packing. Report per milestone: raw AAB, bundletool
  per-device download, installed, .pck breakdown. Test APK ≠ Play size.
- `[S]` 120 Hz display +15–25% display power vs 60; rendering 120 vs 60
  +30–50% GPU. POCO X6 Pro: Dimensity 8300 Ultra, Mali-G615 MC6,
  1220×2712 120 Hz, 5000 mAh.
- `[P]` Battery targets @50% brightness: Balanced 60 ≤18%/h mid, Battery
  30 ≤12, Smooth 90 ≤24, Ultra 120 ≤30 + "high heat/battery" label.
  Levers in order: FPS cap → render scale → shadows → overdraw/post →
  draw-call CPU → streaming bursts → radios idle. Cap menus/dialogue
  30–60 FPS; pause rendering backgrounded; dialogue ≠ full 3D @120.
- `[P]` Render scale: POCO native 3.31 MPix; 0.75≈1.86, 0.67≈1.49,
  0.5≈0.83 `[S quadratic]`. Balanced ~1080p-equivalent (0.7–0.8 on 1.5K),
  UI native. Iso hides bilinear upscale. Preset scales are 52 §9.1's
  (Low 0.50 / Medium 0.67 default / High 0.85 / Ultra 1.00) — tier lines
  below map onto that ladder, they do not restate a second one.

### Device tiers and acceptance

`[P]` Low: 4 GB, Mali-G52/Adreno 610 class, Compatibility, 52 Low preset (scale 0.50),
shadows off/blob, 30 stable. **Mid design target: 6–8 GB, Dimensity
8000/Snapdragon 7 class, POCO X6 Pro upper-mid, `gl_compatibility` (BOUNDARIES PB-D6; Mobile Vulkan wording superseded), 52 Medium preset (scale 0.67 default; High 0.85 only on device proof),
1 shadow light, 60 sustained.** High: flagship, 52 High/Ultra presets (0.85/1.00),
90 sustained, 120 performance mode.

`[P]` Publish minimum only after validation: Android 10+, 64-bit ARM, 4 GB,
Vulkan 1.1 or GLES 3.0, 2 GB free Ch.1. Recommended 6–8 GB Dimensity
8300/Snapdragon 7+ class. Matrix minimum: 1 low, POCO (owned), 1 Adreno
mid/high, 1 flagship. POCO-only proof proves only POCO (Mali≠Adreno drivers).

`[S]` Tools: Godot remote profiler USB (editor = desktop GPU, misleading);
Android GPU Inspector frame profiler; Perfetto/Performance Analyzer;
`dumpsys surfaceflinger timestats`; `dumpsys meminfo` PSS. `[P]` Debug
overlay: FPS, frame ms avg/p95/p99, CPU/GPU ms, draws, tris, texture MB,
PSS, thermal, render scale, chunks; CSV per soak.

`[P]` Gates worst route (plaza + 6 enemies (canon cap) + ultimate + weather):
Balanced 60 median ≤14 ms min 25–30, p95 ≤16.7, <5% missed, spike <50 ms,
battery ≤18%/h, PSS ≤1.4 GB, 0–1 thermal step-downs no FPS drop.
90: median ≤9.5, p95 ≤11.1. 120: median ≤7.2, p95 ≤8.3, <10% missed.
Every claim reported as device+SoC/GPU+RAM+Android+renderer+preset+scale+
route+duration+cold/warm+median/p95/p99+battery+PSS. Bare "120 FPS" = marketing.

Implementation order `[P]`: gl_compatibility lock → chunk/cull/LOD/MultiMesh/
atlas + BOUNDARIES draw pointer in debug/CI → baked light, 1 shadow light → ETC2
pipeline + import audit → adaptive ladder + presets → pools/async/shader
pre-warm → AAB/size/API checks → soak in definition of done, independent
QC verifies on device, makers don't self-certify FPS.

## 4. Play Store — pointer (owner: 35)

Release, tracks, signing, listing, Data safety, rating, pricing and
rollout are owned by `35-release-google-play.md`; privacy programme
by `38-security-privacy.md`; analytics inventory by
`23-analytics-telemetry.md`. Do not maintain a second Play workflow
here. Mobile-only facts this file hands to 35: package ID
`com.eclipsia.game` (truth: `game/export_presets.cfg`
`package/unique_name`; absent from project.godot), landscape,
touch-first, device tiers (§3). Gate owner: 35; evidence there.

## 5. Sources

Touch: https://paxl.co/blog/mobile-touch-controls-design ·
https://ayzastudio.com/blog/mobile-game-controls-tips/ ·
https://support.google.com/accessibility/android/answer/7101858 ·
https://m1.material.io/layout/metrics-keylines.html ·
https://keymap.io/games/genshin-impact/ ·
https://www.yudum.net/en/game/diablo-immortal/guide ·
https://developer.android.com/develop/ui/compose/system/insets ·
https://docs.godotengine.org/en/4.0/classes/class_displayserver.html ·
https://codelabs.developers.google.com/codelabs/gesture-navigation ·
https://docs.godotengine.org/en/4.3/classes/class_input.html

Performance: https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html ·
https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html ·
https://developer.android.com/games/optimize/adpf/thermal ·
https://developer.android.com/games/optimize/adpf ·
https://developer.android.com/agi/frame-trace/frame-profiler ·
https://developer.android.com/topic/performance/issues/slow-session ·
https://meshyflix.com/polycount-budgets/ ·
https://slicker.me/godot/mobile-optimization.html ·
https://bugnet.io/blog/how-to-test-your-godot-game-on-low-end-android-phones ·
https://www.gsmarena.com/xiaomi_poco_x6_pro-12717.php

Store (official first, recheck before acting):
https://support.google.com/googleplay/android-developer/answer/11926878 ·
https://support.google.com/googleplay/android-developer/answer/14151465 ·
https://support.google.com/googleplay/android-developer/answer/9845334 ·
https://support.google.com/googleplay/android-developer/answer/9859348 ·
https://support.google.com/googleplay/android-developer/answer/9859372 ·
https://support.google.com/googleplay/android-developer/answer/10787469 ·
https://support.google.com/googleplay/android-developer/answer/9859655 ·
https://support.google.com/googleplay/android-developer/answer/6334373 ·
https://support.google.com/googleplay/android-developer/answer/9859751 ·
https://support.google.com/googleplay/android-developer/answer/6346149 ·
https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html ·
https://developer.android.com/games/engines/godot/godot-export ·
https://docs.blazium.app/tutorials/export/exporting_for_android.html
