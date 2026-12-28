# 29 — Mobile-Only Android: Touch, Performance, Play Store

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Direction lock (Neonyne, 2026-12-27): Eclipsia is mobile-only. No desktop.**
> Android phones first and only. Landscape, two-thumb, 3D isometric action RPG,
> Blazium/Godot, Elyra crystal-shard combat (dash, soft auto-aim, 3 skills +
> ultimate per form, form swap, text dialogue).
> Companions: `08-mobile-performance-godot.md` (renderer/budgets deep),
> `16-ui-ux.md` (HUD/dialogue), `27-qa-playtest.md` (proof ladder).
> Where older files said desktop, this file supersedes: desktop
> keyboard/mouse/gamepad layouts, Forward+ desktop look, and ultrawide checks
> are **out of scope**. Editor-on-VM is a build tool, never a target platform.
>
> **Number labelling:** `[S]` sourced, `[P]` Eclipsia proposal to tune on
> device. Never quote `[P]` as a standard. Publish/spend/signup gates need
> explicit Neonyne go — this file authorises none of them.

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
  tablets only if deliberately supported (see §7 decision).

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
  Skill 1–3, Ultimate. Form-swap 7th, smaller, outer arc. Interact is
  contextual, appears in an otherwise-empty slot — positions never move.
  Genshin's 7 right-thumb combat controls are the overload to avoid `[S]`;
  Diablo Immortal's iso skeleton (floating stick left, big attack right,
  skills in arc, menus top corners) is the proven pattern `[S]`.
- `[P]` **Contextual dimming, same positions:** town/dialogue → skills/ult
  ~35% opacity, Interact prominent; combat → full. Never relocate buttons.
- `[P]` Frequency = distance: Attack at right-thumb rest, Dash adjacent
  (panic press), Skills inner arc, Ultimate/Form outer arc. Ultimate also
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
  is above this — `[P]` A/B on device; maybe dash ~200 ms, skills shorter
  (over-long buffer queues a skill no longer wanted after a dash).
- `[S]` Aim model (Diablo Immortal): tap skill = auto-aim nearest; hold-drag
  from button = manual aim + ground telegraph, release fires. `[P]` Adopt:
  tap = soft auto-aim (canon), drag = line/AoE precision, drag back onto
  button cancels, telegraph shown **before** release.
- `[P]` Attack tap or hold-repeat; charged-variant hold threshold
  350–450 ms `[S]`.
- `[P]` Form-swap cycles Dual Blades → Sword → Scythe, icon+colour always
  visible; long-press radial later if needed. A/B position: right outer arc
  vs above joystick — decide by mis-tap data.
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
  dialogue text size/speed. (No separate accessibility programme — Neonyne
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
  anim/skinning ≤1.5, draw submission ≤2.5, GPU+shadows+post ≤8.0,
  UI ≤1.0, headroom ≥3 ms. Proposal — rebalance after device capture.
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

### Renderer

- `[S]` Godot: Forward+ / Mobile (Vulkan, default mobile, compute → GPU
  particles, ~2018+ devices) / Compatibility (GLES, widest/oldest, **no
  compute — GPUParticles silently absent**, verify Blazium). Forward+ never
  Android. Mobile has no depth prepass → occlusion culling pays off.
  Resolution scaling bilinear all renderers; FSR Forward+-only — plan
  bilinear upscale only. Per-platform override exists.
- `[P]` **Primary Mobile (Vulkan); Compatibility fallback flavour only if
  low tier fails.** Author Compatibility-safe subset where cheap (simple
  materials, baked static light, capped dynamic lights, CPU-particle
  fallback for critical VFX). One AAB Mobile first; second flavour rather
  than dragging main build down.
- `[P]` **Never switch renderer late** — lighting/fog/glow/particles differ.
  Decide by vertical-slice bake-off, same scene both renderers, 20-min soak,
  low/mid/high devices, before Ch.1 content scales. Note: project currently
  `gl_compatibility` per workflow 24 — flip + re-capture is a known ticket. [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
- `[P]` Iso helps: fixed angle, limited view, aggressive far plane, chunk
  culling, baked occlusion. Exploit ruthlessly.
- **Blazium caveat `[P]`:** all Godot renderer claims re-tested in actual
  Blazium 0.9.149 on real phone. Docs ≠ proof for the fork.

### Draw calls, triangles, overdraw

`[S]` Sources disagree; conservative end wins. Low (Mali-G52/Adreno 610):
120–250k tris, 50–80 draws. Mid: 350–700k tris, 80–150 draws; other guide
60–90 draws / 80–150k tris @60. Godot guide: <~100 draws mid; <200 safe,
200–500 borderline, >500 throttles budget chips. Per-asset: background prop
200–900 tris, interactive 1.5–4k, hero prop 5–12k, player 12–22k. Tris
<~8–16 px on screen waste quad shading.

`[P]` Eclipsia visible worst-combat budgets (incl. shadow pass):

| Metric | Low 30/60 | Mid 60 default | High 90 | High 120 |
|---|---:|---:|---:|---:|
| Draw calls (BOUNDARIES: design ≤120 / target ≤150 / ship-block >300) | ≤80 | **≤120 design** | ≤150 target | ≤120 |
| Visible tris | ≤150k | **≤250k pre-shadow (BOUNDARIES single source; older ≤350k/≤500k tiers superseded)** | ≤250k | ≤250k |
| Shadow tris | ≤60k | ≤120k | ≤180k | ≤100k |
| Dynamic lights | 1 dir + ≤2 pt | 1 + ≤4 | 1 + ≤6 | 1 + ≤3 |
| Transparent layers avg | ≤2 | ≤3 | ≤4 | ≤2–3 |
| Skinned chars | ≤12 | ≤20 | ≤30 | ≤20 |
| Particles alive | ≤800 | ≤2,000 | ≤3,500 | ≤1,500 |

`[P]` Asset LOD0 caps: Elyra 15–20k; major NPC 8–12k; common enemy 4–8k;
crowd NPC 1.5–3k; building module 1–4k shared; tree 800–2,500 (alpha
foliage = overdraw); small prop 100–600; shard instanced 20–200.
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
- `[P]` **ASTC primary, ETC2 fallback flavour.** Albedo/ORM ASTC 6×6; hero
  face/cloak + normals 4×4/5×5; distant foliage/lightmaps/sky 8×8; UI/text
  lossless or ASTC 4×4 after QC, never ETC2. Remaining 2D pixel UI/VFX
  lossless + nearest. Caps: hero atlas 1024–2048; enemy/NPC 512–1024 shared;
  district atlases 1024–2048; no solo 1024 small props; mips everything but UI.
- `[P]` Texture resident: Low ≤200 MB, Mid ≤350, High ≤600 (anchors `[S]`
  250 low / 500 mid; proposal tighter for framebuffers/shadows/streaming).
- `[S]` Android lmkd kills on total PSS; >~400 MB PSS risks kills on 4 GB
  budget (typical apps; games exceed — warning not cap). Genshin: 4 GB min,
  6 GB rec. Godot guide anchor ~512 MB mid.
- `[P]` PSS ceilings steady open world: Low (4 GB) ≤900 MB, Mid (6–8 GB)
  ≤1.4 GB, High (8–12 GB) ≤2.0 GB. Streaming cache hard cap + LRU; never
  whole Ch.1 resident; music streamed Ogg, short SFX RAM; pools for
  shards/projectiles/VFX/enemies, zero per-frame combat allocation;
  low-memory trim drops caches/mip bias. Measure `dumpsys meminfo` PSS.
- `[P]` Size: initial download ≤350 MB (ideally ≤250), installed Ch.1
  ≤1.2 GB, full game ≤4–6 GB via chapter packs. Engine+code+UI+fonts
  ≤80 MB, audio Ch.1 ≤120, textures ASTC ≤400 disk, meshes/anim ≤200.
  AAB arm64-only Play; ASTC targeting; install-time Ch.1, on-demand later;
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
  UI native. Iso hides bilinear upscale.

### Device tiers and acceptance

`[P]` Low: 4 GB, Mali-G52/Adreno 610 class, Compatibility, scale 0.5–0.67,
shadows off/blob, 30 stable. **Mid design target: 6–8 GB, Dimensity
8000/Snapdragon 7 class, POCO X6 Pro upper-mid, Mobile Vulkan, scale
0.75–0.9, 1 shadow light, 60 sustained.** High: flagship, scale 0.9–1.0,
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

`[P]` Gates worst route (plaza + 15+ enemies + ultimate + weather):
Balanced 60 median ≤14 ms min 25–30, p95 ≤16.7, <5% missed, spike <50 ms,
battery ≤18%/h, PSS ≤1.4 GB, 0–1 thermal step-downs no FPS drop.
90: median ≤9.5, p95 ≤11.1. 120: median ≤7.2, p95 ≤8.3, <10% missed.
Every claim reported as device+SoC/GPU+RAM+Android+renderer+preset+scale+
route+duration+cold/warm+median/p95/p99+battery+PSS. Bare "120 FPS" = marketing.

Implementation order `[P]`: renderer bake-off → chunk/cull/LOD/MultiMesh/
atlas + draw ceiling in debug/CI → baked light, 1 shadow light → ASTC
pipeline + import audit → adaptive ladder + presets → pools/async/shader
pre-warm → AAB/size/API checks → soak in definition of done, independent
QC verifies on device, makers don't self-certify FPS.

## 4. Play Store workflow

Research date 2026-12-27. No signup/spend/upload performed. Recheck official
pages before acting; rules move yearly. **Every step below that spends,
signs up, uploads, or publishes needs explicit Neonyne go.**

### Hard gates, late 2026

1. Signed **AAB**, not APK (new apps since Aug 2021 `[S]`).
2. **Target Android 16 / API 36+** new phone/tablet apps+updates from
   31 Aug 2026 `[S]`; extension ended 1 Nov 2026. API 35 availability rule
   doesn't help a new submission.
3. **Play App Signing** + protected upload keystore.
4. New **personal** account: closed test **≥12 testers opted in continuously
   14 days** + production-access application `[S]`.
5. Listing, privacy policy, Data safety, content rating, target audience,
   ads, app-access declarations before closed test properly begins.
6. **16 KB page-size** support (target API 35+ scope; updates blocked from
   1 Feb 2027 `[S]`). Native engine `.so` = in scope, verify alignment +
   launch in 16 KB environment + Play bundle explorer clean.

Biggest schedule risk: verification, genuine testers, 14 days without
opt-outs, review, late discovery Blazium targets wrong API / unaligned libs.

### Account

- `[S]` One-time **US$25**, no annual fee; identity/contact verification;
  personal may need physical non-rooted Android 10+ device via Play Console
  app; organization needs D-U-N-S (up to ~30 days), docs, verified website.
- Personal: simpler, 12/14 rule if created after 13 Nov 2023, legal info may
  display. Organization: only if genuine entity exists; never fictitious
  shortcut. `[P]` Assume personal; recruit **18–25 testers** so departures
  don't restart cohort.

### Identity, versioning, export

- Package ID permanent: `com.eclipsia.game` (confirmed). Changing = new
  listing, lose installs/ratings/update path.
- Version code strictly increases every upload incl. test/rejected/discarded;
  never reuse. Scheme e.g. 10000=1.0.0, +1 hotfix, 10100=1.1.0 `[P]`.
- AAB: Play generates per-device APKs (ABI/density/language). APK local test
  only; AAB every Play track; test exact AAB-derived build via track.
- **Blazium risk:** don't infer target API from version/docs (public docs
  lag). Inspect actual AAB: target/min/compile SDK, ABIs (arm64-v8a),
  version code/name, cert fingerprint, native lib alignment. Target ≤35 =
  not Play-ready whatever preset says.
- minSdk = product decision (performance/features/coverage/support), not
  forced old-device support. Decide explicitly.
- Signing: upload key (developer `.keystore`, RSA ≥2048, Google can reset)
  vs app signing key (Google-held, signs player APKs, unretrievable).
  Godot: keystore+key password same, alphanumeric long, password manager.
  Custody: generate outside repo, ≥2 encrypted backups separate places,
  alias/passwords in vault, record SHA-1/256 fingerprints, clean-env export
  test, restricted access, never debug keystore, never commit. Services
  (Sign-In/Play Games/Firebase) register **Play app-signing fingerprint**,
  not upload fingerprint.
- Export: JDK 17 + Android SDK, templates matching exact Blazium, Android
  build template, Gradle build ON, format AAB, package/version/arch/min/
  target set, release keystore via secure env, Export With Debug OFF,
  inspect+test bundle. Regenerate stale `android/build` on engine upgrade.
  Blazium 0.9.83–0.9.142 Android launch bug reportedly fixed 0.9.149 —
  still prove launch from actual AAB. arm64-v8a in; armeabi-v7a only if
  worth testing cost; x86 out unless Chromebook/emulator strategy. No debug
  tools/cheats/placeholders/verbose sensitive logs in release.

### Size limits (official, recheck)

`[S]` Compressed download: base 500 MB, feature module 500 MB, asset pack
1.5 GB, modules+install-time packs 4 GB, fast-follow/on-demand 30 GB,
whole app 34 GB, ≤100 packs, >200 MB mobile-data warning. `[P]` Stay far
under (§3 size budgets); chapter packs = engineering feature in Godot/
Blazium, don't design Ch.1 around unproven asset delivery. Measure via
Play Console/bundletool per device, not raw AAB.

### Tracks and 12/14 rule

- Internal: ≤100 testers, fast, can start before full setup, does **not**
  satisfy production access. Verify AAB install/launch/update/version.
- Closed: email lists/Google Groups, not public-searchable, setup complete
  first, **satisfies 12/14**.
- Open: public join, public listing; new personal accounts only after
  production access. Public beta.
- Production: selected countries, review; first release no staged %;
  updates staged.
- `[S]` 12/14: personal accounts created after 13 Nov 2023; was 20, cut to
  12 Dec 2024 (old guides obsolete). At application ≥12 currently opted in,
  each continuously preceding 14 days; opt-out+rejoin restarts that tester;
  internal ≠ closed unless opted into closed; testers must actually install/
  use — application asks conduct/feedback/issues/readiness. No fake/bought
  testers (policy + useless evidence).
- `[P]` Tester plan: 18–25 real users, varied makers/tiers/Android/aspect/
  refresh, ≥1 low/mid, structured feedback, "don't opt out" instruction,
  one mid-test update proving Play update path if stable. Allow days–week+
  application review; not day-15 approval.

### Listing and declarations

- Text `[S]`: name ≤30 chars, short ≤80, full ≤4,000, support email,
  privacy URL, category/contact. Accurate only: no keyword stuffing, no
  "#1/best/Editor's Choice" unawarded, no prices in graphics, real gameplay
  screenshots, no others' IP, no promised absent features/chapters.
- Graphics `[S]`: icon 512×512 32-bit PNG alpha ≤1,024 KB; feature
  1024×500 JPEG/24-bit PNG no alpha; screenshots ≥2, ≤8/device type, phone
  sides 320–3,840 px, JPEG/24-bit PNG no alpha ≤8 MB, long ≤~2.3× short.
  `[P]` Credible game set: shard combat, Briarford exploration, form/boss,
  dialogue, sanctuary/progression, distinct region/time if real. Landscape
  fits iso. Tablet shots only if supported — else test large-screen or
  deliberately restrict availability. Video optional YouTube public/unlisted,
  ads off, not age-restricted, embeddable, gameplay fast.
- Localisation: only languages supportable accurately; English-only game
  must not imply more. (Neonyne deprioritised localisation — ship honest.)
- App content declarations: privacy, ads, reviewer app-access, target
  audience, content rating, Data safety, news/COVID/government/financial/
  health normally no, account deletion if accounts. Reviewers reach full
  game; offline no-login stated clearly; credentials if gated.

### Privacy / Data safety

- `[S]` Data safety mandatory even no-collection; privacy policy link still
  required. Policy: stable public non-geofenced URL, browser-readable, not
  PDF-only, labelled, developer-associated, listing-linked, in-game
  accessible, consistent with declaration. Covers accessed/collected/shared,
  why, third parties, security, retention/deletion, contact, children,
  account deletion if applicable.
- Collection includes SDKs: analytics/crash/ads/auth/cloud/multiplayer/
  plugins/device IDs transmitted. Local-only saves ≠ transmitted, still
  declare per Google definitions.
- `[P]` Lowest-risk Ch.1: no account, no ads SDK, no third-party analytics,
  no identifier crash SDK unless declared, local saves, minimal permissions,
  no location/contacts/mic/camera/storage, INTERNET only if needed (consider
  removing if fully offline). Add SDK later → update policy+Data safety
  **before** that release. Accounts later → in-app + web deletion path.

### Rating, audience, policy

- `[S]` IARC questionnaire mandatory; violence/blood/sex/language/drugs/
  gambling/UGC/location/purchases/fear. Answer darkest content actually in
  build (corruption/death/gods/monsters/weapons). Misrepresent = rerate/
  removal/suspension; update questionnaire if later chapters stronger.
- Target audience separate; children in audience → Families policy (ads/
  data/content/SDK strict). Dark-fantasy ARPG: don't select young-child
  groups for reach; youngest group genuinely fitting, explicit decision.
- Ads declaration truthful incl. SDK promo; no-ads = ensure no bundled SDK
  displays promo. Later ads fit rating/audience.
- IP/provenance register: fonts, music/SFX, stock/CC0 attribution,
  AI-asset terms, names, store graphics. "Generated/found" ≠ rights record.
- Quality: fresh-install complete playthrough, save/load + update-over-save,
  interruption (call/notify/switch/lock/low battery/process death), aspect/
  cutout/refresh/nav variety, offline, no optional permissions, vitals +
  pre-launch report crashes/ANR/compat.
- Permissions minimal, feature-visible; sensitive = declarations/review.
  UGC/chat/leaderboard names later = moderation/report/block/child-safety.
  Paid random/gacha later = odds + regional gambling review; avoid.

### Pricing / IAP — one-way door

- `[S]` Paid → free allowed; **free → paid same package impossible** (new
  package/listing). Decide before first public free offer: paid upfront /
  free+IAP / free+ads / completely free / free chapter + paid unlock.
- Paid: simple premium story fit, no ads/energy design; install friction,
  refund/review risk if Ch.1 short/unstable, regional pricing.
- Free+unlock: lower friction, needs Play Billing plugin, products, restore,
  refunds/pending/entitlement, clear free-vs-paid disclosure, licence
  testers. Plugin maintenance/API/16 KB/Data safety = release-critical.
- `[S]` Digital goods in Play app generally must use Play Billing; no
  steering external except permitted programs/regions.
- `[S]` Fees 2026 region/install-dependent; practical planning ~**15%**
  under US$1M annual (10% service + 5% billing in rolled-out markets;
  15% reduced tier elsewhere), standard higher, subscriptions 10+5.
  Recheck official fee page + buyer region/tax/refunds before pricing.
- Merchant/tax/payout setup depends Neonyne country/legal status; verify
  before paid model. Developer account ≠ payout guarantee.

### Timeline, updates, rollout

- `[S]` New-account review up to 7 days+, exceptional longer; ≥1 week
  buffer; avoid changing bundle/listing/declarations mid-review. Managed
  publishing not for first publication same way; closed track controls timing.
- `[P]` Ready-build timeline: verification days, internal 1–3 d, listing/
  declarations days, closed ≥14 d, access review days–week+, production
  review ≤7 d+, contingency ≥1 week → **5–7 weeks account→launch**.
  Organization D-U-N-S can add ~month.
- Update flow: fix → version code++ → signed AAB same upload key → internal
  → closed/open → pre-launch/vitals/feedback → production notes → review →
  staged rollout → monitor vitals/reviews/crash/ANR/save → increase %.
  Promote exact tested bundle, don't rebuild "identical".
- Staged rollout updates only, random cohort, country-limitable.
  `[P]` 5–10% → 24–48 h → 25 → 50 → 100; small base = few users, testing
  still matters; save-corruption = halt immediately.
- Halting fully-rolled release restores previous for not-yet-updated; can't
  halt first track release; doesn't uninstall bad version — fixed higher
  version code still required.
- Save compatibility every update: format version, migration, pre-migration
  backup, upgrade tests from each recent public version, rollback/hotfix
  without deleting progress. Save corruption > crash severity.
- Availability explicit: countries, tablet/Chromebook, min Android, hardware
  features, languages, content/consumer law. Don't default all countries
  if unlocalised/unsupported/restricted/tax-unreviewed/server-absent.
  Device exclusion evidence-based, not convenience.

### Release sequence checklist

- [ ] A. Engineering proof: Blazium+templates exact, clean Gradle preset,
  release AAB, target API 36+, ABIs/alignment, Play-derived install devices,
  fresh+update+save+Ch.1 complete, download size, no debug/placeholder/
  excess permissions.
- [ ] B. Account/legal: personal vs org, identity/payments/tax, US$25 only
  on Neonyne go, verification, monetisation decided, privacy URL, support.
- [ ] C. Store/policy: permanent package, listing text/graphics, Data
  safety, rating, audience/ads, reviewer access, countries/devices, pricing.
- [ ] D. Testing: internal exact RC, fixes new version code, recruit 18–25,
  closed only when genuinely playable, ≥12 continuous 14 d, structured
  feedback/devices, mid-test update, document for access application.
- [ ] E. Launch: access application, respond Google, promote tested RC or
  final higher code, production review ≥1 week, publish only Neonyne go,
  monitor crash/ANR/reviews/refunds/support first 72 h.
- [ ] F. Post-launch: internal/closed every update, staged rollout, save
  migration tests, declarations updated on feature change, annual target-API
  deadline tracked, key/account access audited.

### Decisions still Neonyne/studio

Account type; monetisation; youngest audience; countries; tablet support/
tolerate/exclude; min Android/device tier; online features (account/cloud/
analytics/crash/leaderboards/none); Ch.1 scope honesty (complete paid /
free prologue / early access); support capacity; tester recruitment source.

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
