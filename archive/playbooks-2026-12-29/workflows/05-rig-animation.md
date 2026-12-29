# 05 — 2D Rig + Animation Craft: HD-2D Sprite Cast (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 05 — 2D rig/animation craft (§16D/§16E). Combat feel/frame data 25; combat rules 07; paused shard choreography 70; sprite production 02. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D28 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. **No hard RAM cap (D27):** ~512 MiB resident-sprite / ~1.5–2 GB game are guides, 12 GB class first, leave headroom, over = WARN debt. **D28 checked:** rig/animation restates no gating rule; clip sets never gate region access (06/21 own soft gating). State/look verdicts: `studio/CURRENT.md`.

## Purpose

Animate the detailed 2D cast (Elyra/NPC 256×384, 8 directions guaranteed /
16 stretch) inside the isometric 3D town: cutout/mesh-deform rig where it
survives the poses, frame-by-frame redraw where it does not, and a timing
discipline that serves combat readability on a phone. There is no 3D cast
rig: no skeletons, skinning, weights, or GLB animation for people. Blender
animation remains only for town/props (03/12).

§16D (2D skeletal cutout + mesh deform) and §16E (HD-2D rig + frame-by-frame
combat) below are the deep craft sections and govern where this summary and
they differ in detail. This front section is the contract they implement.

## Locks applied in this body

- **Cast:** detailed 2D sprites in 3D iso town; camera ortho ~9 m,
  pitch −35.264°/yaw 45°, 128 px/m; renderer `gl_compatibility`;
  mobile-only Android, touch only, no desktop/WASD.
- **Dual crystal daggers = separate combat-only layer (D26); idle 0 crystals (D24).** Daggers are never
  rigged to the body, never merged into body frames, never weighted/baked
  into a solid weapon. This file owns the body gesture + sync marker;
  70 owns paused shard assembly/choreography (Dual live, D26); 15 owns trails/glow presentation.
- **Black cloth gloves with gold trim; damage reveals robotics, LOCKED.**
  Hand poses are gloved hands; damaged state swaps in torn-glove robotics
  overlays (02). Light-armour fighting outfit, less arm armour.
- **Colour law in motion:** white = sanctuary/Elyra, purple = corruption +
  scarf/lining, red = danger/RED telegraphs/eyes/gems. Animation never
  recolours a telegraph purple to match a corrupted enemy.
- **Move speed 4.5 m/s LOCKED; input buffer 200 ms LOCKED** (25 owns feel
  implementation, 07 owns rules; numbers restated here only as locks).
  Walk/run cycles are timed to 4.5 m/s ground speed — feet do not slide.
- **QC:** independent code QC for animation code/scripts; **no art-QC
  gate** — user look verdict decides art. NOT RUN is never a pass.

## Method verdict: rig the body, redraw the extremes

| Need | Method |
|---|---|
| Idle, walk/run, talk, hurt flinch, direction turns | Cutout rig (Skeleton2D/Bone2D + Polygon2D mesh deform) or layered sprite parts, per §16D |
| Attack extremes, dash smears, ultimate poses, cloak/scarf hero shapes | Frame-by-frame redrawn keys, rig interpolates only where shapes survive |
| Cloak/scarf/hair secondary motion | Lagged layer transforms + redrawn extremes; no cloth sim, no jiggle physics on the 2D cast |
| Dual daggers | Separate combat-only layer, idle hidden — 0 floating crystals (D24/D26); body gesture syncs via markers. 12-shard orbit/assembly paused/spec-ready (70) |
| NPC ambient life | Rig + small redrawn gesture set; behaviour/routines are 47 |

Pick the lightest mode that survives the poses (§16D.2). A rig that needs
constant corrective redraws is frame-by-frame with extra steps — switch.

## Direction sets

- 8 directions guaranteed; 16 is stretch and starts only after 8-dir
  in-engine approval. Interleaved headings are new poses, not rotations.
- Sector hysteresis prevents direction flicker at boundaries; lean +
  cloak/scarf lag hide pops (§16D.5). Held crossfades between directions
  ghost — rejected.
- Mirrored directions only where asymmetry survives (02): Elyra's scarf,
  cloak tear and spine-core/scarf asymmetry (no ear units, D25) make mirrors candidates to check, not defaults.
- Facing/aim is separate from movement direction; soft auto-aim (07/25)
  selects the facing sector, animation follows.

## Clip sets (counted, per class)

Counts are production proposals to validate on the first direction, not
canon. Frame economy starting ranges: idle 4–6, walk 8, run 8, dash 4–6,
attack 4–8 keys with uneven holds (§16E.4 — ms timeline, never flat fps).

| Class | Clips |
|---|---|
| Elyra | idle, walk, run, dash, hurt, death/respawn, talk, interact; Dual (live): light combo, skill 1–3 gestures, ultimate gesture — body only, daggers separate; Sword/Scythe gestures paused/spec-ready only, no production (D26). **Production staging set; Ch1 player availability = Dual + Dawnbrand only (49/70)** |
| Named NPC | idle, walk, talk (2-frame minimum), gesture set per role (47) |
| Enemy | idle, move, windup (telegraph pose), strike, recover, hurt, death; windup silhouette must differ from idle at town zoom |
| Boss | enemy set + phase-change, stagger, arena-entry; telegraph floor 0.45 s (07/18) is never eaten by animation |

Every combat clip carries markers: `windup_start`, `active_start`,
`active_end`, `recover_end`, `cancel_open`. Frame data in milliseconds is
25's; clips are authored to it, never the reverse. Buffered input
(200 ms) fires at the first legal cancel window.

## Timing and motion rules

- **Uneven holds:** anticipation held, strike fast, recovery readable.
  Flat-fps playback of evenly spaced frames is a review failure (§16E.4).
- **Root vs code motion:** code moves the body (4.5 m/s, dash distance
  from 07/60); animation is in-place. No root-motion translation baked
  into sprite frames — feet origin stays constant (02 contract).
- **Hit-stop** freezes attacker+target briefly (15 owns durations);
  input buffer, UI and camera stay real-time during hit-stop.
- **Secondary motion:** cloak/scarf/hair lag behind turns and dashes,
  settle after stops; halo follows head anchor with slight float.
  Amplitude is capped so secondary motion never hides a RED telegraph.
- **Telegraph poses:** windup silhouette + RED ground marker + audio cue
  (07/15/14); pose alone never carries the warning.
- **Animation LOD:** off-screen/distant NPCs update at reduced rate or
  freeze on idle; combat actors never LOD. Budget proof is 08's gate.

## Implementation shape (Blazium, gl_compatibility)

- Actor = `CharacterBody3D` (60 owns controller/collision) + visual child:
  `AnimatedSprite3D`/`Sprite3D` layers, `FIXED_Y`, alpha-scissor,
  feet origin (01 §11–§12 owns sorting/occlusion).
- Rigged parts: `Skeleton2D`/`Bone2D` + `Polygon2D` mesh deform inside a
  `SubViewport` or as layered `Sprite3D`s — choose per §16D.3/§16E.6 and
  prove sorting against town geometry before mass production.
- State machine: explicit states (idle/move/dash/attack/hurt/dead/talk)
  with cancel windows from markers; no AnimationTree blend webs that hide
  cancel logic. Direction is a sector parameter, not 8 duplicated trees.
- Dual daggers: 2 separate sprite nodes, scripted transforms, idle
  hidden (D24/D26); sync via clip markers, never parented to a hand
  bone. (Paused: 12 shard nodes, 70.)
- Particles in animation (dust, sparks): `CPUParticles3D` default;
  GPUParticles3D runs in Compatibility minus trails/sub-emitters/SDF/`emit_particle()` (15 §4, 24/28) — never depend on those four.
- Atlas/import: lossless, Nearest-with-mipmaps per 04, padding/dilation
  checked; animation data is frame/marker tables in text form, diffable.

## Tools (installed truth)

Tool status truth = BOUNDARIES Tool Status (single source; do not
restate the installed list here). This file uses: Python+Pillow,
ImageMagick, Unfaker (cleanup only; **Pixel Snapper BANNED**, mention
only as banned), Blazium capture; Blender is town/props only here.
Onion-skin/preview via Pillow scripts + Blazium capture — NOT-installed
editors (BOUNDARIES) are never claimed.

## Validation

1. First-direction proof: one Elyra direction, full clip set, in town at
   ortho ~9 m — timing, feet slide at 4.5 m/s, dagger sync (idle 0 crystals), telegraph
   overlap. Only then multiply directions.
2. Direction sweep capture: 8 sectors turning in place + moving, check
   pops, mirror asymmetry, cloak/scarf lag.
3. Combat capture: combo + dash-cancel with 200 ms buffer, hit-stop,
   RED telegraph readability with animation at full amplitude.
4. Device capture: phone aspects, frame time with worst-case cast count
   (08 owns perf gate; editor numbers are not device proof).
5. Script checks (independent code QC): marker presence/order, frame
   counts vs manifest, origin constancy, dagger count = 2 separate nodes, idle-hidden (D24/D26).

## Gates — PASS / FAIL / NOT RUN
> Gate status 2026-12-28: NOT RUN until run; owner: 05 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

> Gate owner: 05 (2D rig/animation). NOT RUN = not a pass; unblock = run the named proof, record evidence. Code QC is independent (maker never self-QCs); no art-QC gate — user look verdict decides art.

| Gate | Measure | Evidence | Status |
|---|---|---|---|
| G05-1 First direction | Full Elyra clip set, one direction, town zoom | Real-renderer capture | NOT RUN |
| G05-2 Direction set | 8 dirs, no pops/ghosting, mirrors checked | Sweep capture | NOT RUN |
| G05-3 Ground speed | No feet slide at locked 4.5 m/s | Capture + timing table | NOT RUN |
| G05-4 Combat sync | Markers, cancel windows, 200 ms buffer, Dual dagger sync, idle 0 crystals (D24) | Capture + script check | NOT RUN |
| G05-5 Telegraph read | Windup + RED marker readable at full anim amplitude | Combat capture | NOT RUN |
| G05-6 Look verdict | User approves animation look | User verdict recorded | NOT RUN |

Superseded 3D gates (skeleton/weight/GLB-animation validation for the cast)
are removed, not carried as NOT RUN noise.

## Anti-patterns

- Rigging daggers to hands/body, or baking weapons into body frames (12-shard rigging = paused form, D26).
- Flat-fps timing; evenly spaced in-betweens instead of held extremes.
- Root-motion drift; feet origin wandering between frames/directions.
- Direction crossfades that ghost; mirroring asymmetric Elyra unchecked.
- Secondary motion so large it covers telegraphs or Elyra's silhouette.
- Claiming uninstalled tools, or a banned cleanup tool, as the route.
- Maker self-verdict on animation look.

## Historical appendix — superseded 3D rig/animation (short, do not execute for cast)

Kept only so old tickets are intelligible: the cast was once planned as
skinned 3D meshes (skeleton standards, weights, AnimationTree blends,
root motion, jiggle/secondary physics, Blender→GLB validation). That route
is **superseded for the cast** by the HD-2D lock. Transferable craft:
marker/cancel discipline, anticipation–strike–recovery timing, secondary
lag, and validating at gameplay camera. Blender rig/animation remains
current only for animated town props (03/12). Do not reopen a 3D cast rig
without a recorded user decision reversing the lock in BOUNDARIES.

## 16D. Rigging 2D designs — skeletal cutout + mesh deform (2026-12-28 research)

Owner split: **05** 2D rig/deformation/animation contract; 30/31 identity
and concept goal, 04 pixel density/sampling, 01/52 HD-2D presentation in
the 3D world, 25 timing/feel, 41 atlas/import/budgets, 70 paused shard motion.
Neonyne direction 2026-12-28: 3D MC model work stopped; 2D Elyra follows
concept art; ask was how to rig 2D designs and whether facing can be
smoother than 8 directions. This section is a **proposal/spike plan**, not
a canon/style lock and not proof: no 2D rig has been built or device-run.

### 16D.1 Verdict

Yes — a 2D design can be rigged like a puppet. Bones move layered art
pieces; optional mesh vertices + weights bend soft pieces (cloak, scarf,
hair, skirt) instead of rotating them as stiff cards `[Sourced S68][S72]`.
The catch: **one flattened PNG is not a rig-ready character.** The current
2D Elyra (877×1446 single pose, not a repo path — see 02/31) is a
look target / single pose. Full motion needs the same design re-authored
as separated layers with hidden overlap painted under joints; weights
cannot separate pixels that overlap in one flat image (arm over chest,
cloak over leg) without smearing the neighbour `[Sourced S73]`.

Recommended Elyra mode = **hybrid**:
- **Rigid cutout** for face/head, halo (no ear units), the light armour's
  reduced arm armour (less arm armour — minimal guards), gloved hands,
  bone panel, thigh armour, boots — armour bending reads broken.
- **Mesh-deformed** for cloak panels + lining, scarf wraps/tails, hair
  locks, dress skirt/tassets, detached sleeves — silhouette motion lives
  here, exactly where the 3D candidate read blocky.
- **Code-driven separate layer** for the Dual crystal daggers (123; 70 paused forms): never bake
  daggers into the body rig; draw/strike/hide stays gameplay code
  (12-shard orbit/assembly paused, D24/D26).

### 16D.2 Three modes — pick lightest that survives the poses

| Mode | Construction | Use | Failure |
|---|---|---|---|
| Whole-figure mesh | One mesh over flat art, rigid cores + local joint weights | Idle breathe/sway, dialogue bust, small gestures only | Large bends drag overlapping pixels; no draw-order change |
| Rigid cutout | Layered parts, each parented to a bone, pivot at joint | NPCs, enemies, armour-heavy cast, fast production | Wooden cloth/hair; visible seams without hidden caps |
| Hybrid mesh cutout | Layered parts; soft parts get triangulated mesh + weights | Elyra + named cast hero motion | Most authoring; weight/triangulation defects need pose sweeps |

Declare an amplitude budget per joint before cutting (max bend degrees /
displacement at source pixels) and test on the real mesh; exceeding it
means redrawn frames or a new directional set, not wider weight falloff
`[Sourced S73]`. Redraw/frame animation remains correct for extreme
silhouette changes (ultimate, death collapse, big cloak flare).

### 16D.3 Native Blazium/Godot route (default, free)

Godot's built-in 2D skeletal system is the default: `Skeleton2D` +
`Bone2D` hierarchy, `Polygon2D` textured meshes assigned to the skeleton,
per-vertex bone weights painted in the UV editor, rest pose overwritten
once setup is final, `AnimationPlayer`/`AnimationTree` keying bone
transforms `[Sourced S68]`. Rigid pieces are `Sprite2D` children of bones;
bending pieces are `Polygon2D` siblings with skeleton + weights. Internal
triangulation must be authored across bends (extra vertices / polygon
hints) — automatic outline triangulation bends unpredictably `[S68]`.

HD-2D bridge into the 3D town (01/52 own presentation numbers):
1. **Live rig:** 2D rig inside a `SubViewport` (transparent bg) →
   `ViewportTexture` on a `Sprite3D` billboard at feet pivot. SubViewports
   are Godot's supported route for rendering 2D elements in a 3D game
   `[Sourced S71]`. Cost = one extra render target/pass **per live
   character**; reserve for Elyra + at most a few named cast on screen.
2. **Baked atlas:** author/rig once, bake clips × directions to sprite
   atlas frames, play on `Sprite3D`/`AnimatedSprite3D`. Cheapest runtime,
   best for NPC crowds/enemies; loses live IK/procedural lean unless
   baked variants exist.
3. Never fake it by overlaying `Node2D` on the 3D scene — no depth,
   occlusion or sorting against town geometry.

`SpriteBase3D` gives billboard modes, `alpha_cut` discard/opaque-prepass
and `alpha_scissor_threshold` for sorting/shadow sanity `[Sourced S70]`;
fixed-Y billboard + alpha-scissor + nearest sampling is the starting
proposal, A/B against full billboard at iso pitch −35.264° (04/52).
Contact shadow/blob + lighting tint sell ground contact; a flat sprite
with no shadow floats no matter how good the rig is.

### 16D.4 Elyra rig spec `[Proposal]`

- Source canvas: author at 2× gameplay display height minimum, feet
  origin, consistent ground line + head height across every direction/
  clip; downscale with nearest/cluster rules (04), never smooth-blur
  pixel clusters.
- Layers (back→front slots): cloak back panels, lining, scarf tails,
  back hair, legs/boots, skirt/tassets, torso/light armour, bone panel,
  arms (less arm armour)/gloved hands, scarf wraps, head/face, front hair
  locks, halo (no ear units, no chest/side core — blue spine core is a back layer, D25). Every cut gets **hidden-cap overlap** painted under
  the joint (starting rule 6–10% of limb width at source res) so bends
  never open transparent holes `[Sourced S72][S73]`.
- Bones 28–38 hero: root/hips/spine/chest/neck/head, shoulder/upper/
  fore/hand ×2, thigh/shin/foot ×2, cloak columns ×3 (2 bones each),
  scarf tail ×2–3, hair locks ×3–4, skirt ×2. NPC 16–24, crowd baked.
  Mobile skeletal guidance converges on ~20–40 bones humanoid `[S72]`.
- Mesh density only where bending: cloak/scarf/hair/skirt grids with
  vertex rings across fold lines; rigid parts stay quads. Weights:
  ≤3 influences/vertex hero, ≤2 NPC, prune near-zero weights — vertex
  transform cost scales with vertices × influences `[Sourced S74]`.
- Draw order is an animated state, not a fixed tree: arm behind/in-front
  of cloak, scarf over/under reduced arm armour, leg crossing skirt. Native route
  = discrete `z_index`/visibility keys at occlusion beats; pop hidden by
  switching during fast motion or behind cloak mass `[Sourced S75]`.
- IK: `SkeletonModification2DTwoBoneIK` exists for arms/legs but the
  modification classes are **experimental** in Godot docs — spike in
  Blazium 0.9.149 before depending on them `[Sourced S69]`. FK clips
  must read correctly with IK off (low tier / fallback), same rule as
  §16D.3. Procedural layer after clips: breathing, turn lean, dash
  squash, cloak/scarf spring lag (code springs on tip bones; secondary-motion
  tuning spirit: 25), hurt flash via modulate/material zone.
- Face: swap sprites (eyes/mouth/brows) on head bone, dialogue set
  larger; never mesh-deform the face at gameplay size.

### 16D.5 Directions — smoother than 8 `[Proposal]`

A 2D rig animates **within one facing**; it cannot truly rotate the
drawing. Smooth facing = more authored/baked facings + transition tricks:
- **8 directions guaranteed:** Elyra/NPC default. **16 = stretch** (not guaranteed) —
  sector step 22.5°, turn pops mostly hidden by cloak/hair mass + lean.
  **32:** bake-only hero experiment; storage/authoring doubles again for
  small visible gain at iso gameplay size. 64/continuous = 3D model or
  rendered-sprite territory, rejected for hand-authored 2D cast.
- Authoring shortcut: mirror left/right halves where design allows
  (Elyra asymmetric scarf/cloak/hair clip breaks pure mirroring — mirror
  body, hand-fix asymmetric slots), share one skeleton/clip set across
  directions when bone names + part topology match, re-pose per facing.
- Transitions: nearest-sector switch with hysteresis (no flicker on
  boundary), 80–120 ms turn lean/squash, cloak/scarf lag sells rotation;
  alpha crossfade between facings only as a short turn effect — held
  crossfades ghost double silhouettes and break pixel clusters.
- Facing is gameplay state (60): movement vector → sector; attack/aim
  facing may override locomotion facing (soft-aim, 07/25).

### 16D.6 Free tools verdict

| Tool | Verdict |
|---|---|
| **Blazium/Godot native Skeleton2D** | **Default.** Free, no runtime licence/plugin, AnimationTree reuse `[S68]` |
| Krita | **NOT INSTALLED** — historical/research only; layered parts via Pillow/ImageMagick + Blender paint |
| COA Tools 2 (Blender addon, GPL-3.0) | **NOT INSTALLED locally** (historical/research mention only; no local enable proof claimed) as authoring aid only `[S76]`; repo Godot importer unverified for Blazium — own converter/bake to native Skeleton2D, prove round-trip on one NPC before adopting |
| Pixelorama 1.2.5 (MIT) | **INSTALLED** (127/tools/pixelorama): frame/tag/palette authoring + headless sheet export. LibreSprite/Krita NOT INSTALLED |
| Importality 0.4.0 (MIT, editor-only) + rectpack 0.2.2 (Apache-2.0) | **NOT INSTALLED locally** (historical/research mention only), not integrated: Pixelorama/LibreSprite/Krita → SpriteFrames/AnimatedSprite3D; deterministic atlas packing, we own .tres generation |
| DragonBones / LoongBones | Legacy editor, runtimes open but Godot path unproven; successor is paid cloud — **not** the free pipeline `[S77]` | (not in installed set — see tool truth above)
| Spine | Paid + runtime licence terms — reference craft only, rejected under free-only rule | (not in installed set — see tool truth above)
| Rigby2D / OpenBone (new open-source claims) | Watch/spike only: beta, no Android arm64 build — gated on device proof before any production dependence `[S78]` |
| Live2D / Rive / Synfig / OpenToonz | Rejected: proprietary/free-tier traps, no Linux/Godot runtime, or bake-only |

Tool truth = BOUNDARIES Tool Status: every non-native tool in this table is NOT INSTALLED unless BOUNDARIES says otherwise — historical/research mentions only, never a prescribed route. Installing any is a 22-policy ticket, not assumed here.

### 16D.7 Mobile budgets + production order `[Proposal]`

- Live-rig characters on screen: Elyra + ≤3 named; everyone else baked
  atlas. SubViewport starting size = display height ×2, power-of-two-ish,
  update only when visible/animating (115 tick staggering).
- Per hero: ≤38 bones, ≤1,500 mesh vertices, ≤3 influences, 1 atlas
  (parts packed, trim transparent margins — transparent pixels still
  cost fill `[S74]`), ≤24 draw items before viewport composite.
- Build order: (1) layered Elyra S-facing rig + idle/walk/dash proof in
  Briarford plaza capture; (2) 8-direction set + turn test; (3) 16-dir
  A/B vs 8 at gameplay camera, Neonyne look verdict; (4) combat poses
  Dual Blades contact + hurt/death; (5) NPC template from same skeleton
  (Nia/Maren/Alba 2D assets exist as look targets); (6) bake pipeline
  for crowds. Dual daggers stay code (123; 70 paused forms) through every step.

Gates **R2D1–R2D6 NOT RUN**: R2D1 layered-parts + hidden-cap audit (no
holes at joint extremes); R2D2 bend sweep every joint vs amplitude
budget, gameplay + dialogue framing; R2D3 in-engine Briarford capture
billboard/alpha/shadow/occlusion vs town; R2D4 8-vs-16 direction turn
test + Neonyne verdict; R2D5 device FPS/thermal live-rig Elyra + town +
6 baked enemies; R2D6 COA/importer spike round-trip or explicit reject.


## 16E. 2D animation — HD-2D rig + frame-by-frame combat (2026-12-28 research)

Owner split: **05** 2D animation method/clip set/frame maths; 04 pixel
density/cell size (256×384 Elyra cell, 04 environment-fit EF1–EF9; 128×160 superseded), 01 HD-2D
presentation in the 3D world, 25 timing/feel numbers (ms, contact frame,
hitstop), 07 combat data, 41 atlas/import, 70 paused shard forms. Neonyne
direction 2026-12-28: HD-2D style liked, better/bigger 2D characters,
MC 2D, Dual daggers 2D separate combat layer (idle hidden, 0 floating crystals), **start 8 directions, more later** — this supersedes
§16D.5's 16-dir-first proposal and 01 §11's 3D-shard option where they
conflict. Proposal only: no clip set built, gates A2D1–A2D6 NOT RUN.

### 16E.1 What the reference games actually do `[Sourced]`

HD-2D references do **not** bone-rig their pixel characters. Octopath
characters are redrawn 2D pixel art against 3D backgrounds; I reused
animations across skills, II bought per-skill animations + taller bodies
only after I succeeded, 0 capped recruitables at 30+ because every
character needs illustration + pixel art + abilities + effects
`[S79][S80][S81]`. DQIII spends on front-facing monsters and hides party
action behind first-person execution `[S82]`; Triangle Strategy rations
character animation, portraits carry expression, HD-2D "costs more than
you'd think" `[S83]`; Live A Live redrew sparing decisive frames and
still doubled expected movements `[S84]`; Star Ocean R re-lit inherited
sprites with a dedicated shader instead of re-animating `[S85]`; Eiyuden
proves bigger-than-Octopath sprites viable only by simplifying field
acting across 100+ characters `[S86]`. Sea of Stars (not HD-2D) is the
direction warning: 8 angles + ~60 navigation animations per character
before combat `[S87]`. No official sprite-FPS/frame-count spec was found
for any of them — exact "Octopath walks at X fps" claims are unproven.

Lesson: their economy is redrawn key poses + reused poses + whole-sprite
translation (lunge/hop/knockback) + effects/camera/light carrying motion
+ portraits for emotion + hard limits on directions/cast/visibility.
A Skeleton2D rig is **not** how Octopath does it; for Eclipsia it is a
production shortcut that must not destroy the pixel silhouette (§16E.3).

### 16E.2 Verdict: rig the body, redraw the extremes `[Proposal]`

Pure frame-by-frame Elyra at 8 directions = ~1,120 unique paintings
(lean, mirrored; §16E.5 — full 3-form combat scope; the production contract is 121 §3/§8: 293 body frames + 71 overlays, form difference via weapon layer (Dual live, D26), so §16E.5 is rig-economics planning, not a second production count) and every timing/identity edit repaints ×5
authored facings. Pure rig = rubbery armour, smeared overlaps, no true
facing change (§16D). Hybrid, per clip:

| Clip | Method | Why |
|---|---|---|
| Idle / walk / talk / NPC ambient | Rig-only (+ face swaps) | Long screen time, low amplitude; interpolation smoothness beats drawing count |
| Dash, form switch, hurt, enemy telegraph | Rig + procedural (squash, cloak lag, flash, knockback) | Speed/effects mask interpolation; telegraph = silhouette hold, not frame count |
| Basic attack contact | Rig + 2D dagger trail/arc; redraw only if capture reads weak | Basics repeat; trail is the smear (25 §4) |
| Skill contact (Dual live; Scythe paused, D26) | Redrawn smear/contact pose (partial: arm+cloak+arc), body rigged | Contact frame keys hitstop/VFX/audio (25 §2); silhouette sells weight |
| Ultimate ×3, death | Redrawn key poses on rig body | Extreme silhouette/cloak flare/collapse exceeds joint amplitude budget (§16D.2) |

Net redrawn budget ≈40 partial poses/direction × 5 authored ≈200
attachment swaps vs 1,120 full frames. Part-swap library (discrete keys,
never mesh-deformed): hands (relaxed/open/fist/grip/damaged-robotic/
smear), faces (neutral/blink/hurt/determined/casting; back facings omit),
cloak/scarf flare poses (dash/spin/landing/ultimate), torso twist/lunge
extremes `[S88][S89]`. Rigid parts rotate; soft continuous surfaces
(cloak/scarf/hair/skirt) mesh-deform; joints need painted hidden overlap
or bends open transparent holes `[S88]`. Dual daggers are a separate 2D
rig/sprite layer, never baked into body frames, idle hidden
(0 floating crystals, D24) — draw/strike/trails stay code (70 paused
forms; 123 production), rendered in Elyra's
viewport for exact layering unless depth vs enemies proves otherwise.

### 16E.3 Combat pose craft `[Sourced + Proposal]`

Phase order: anticipation → smear → held contact → follow-through →
recovery → overshoot/settle. Elyra: ≤1 anticipation pose, visible answer
next rendered frame (25 §1); weight lives in contact hold + recovery.
Enemies: anticipation is the telegraph — held readable silhouette
(raised weapon, widened stance, coiled body) ≥0.45 s floor `[Canon]`,
ground marker/audio only as redundant channels `[S90]`. A smear is a
distorted **drawing** replacing in-betweens (elongated form, multiples,
trail/blob), opaque in the object's own bright colours, ~30–60 ms,
connecting real arc positions, then a sharp contact pose already
displaced past the target `[S90][S91]`. Never stretch the normal arm/
cloak texture as a fake smear. Recovery uses a different arc from the
strike and must not read as idle before control returns (25 §2).
Hitstop freezes attacker+victim animation clocks on the **contact pose**
(not the smear), input buffer/UI/camera stay real-time; starting tiers
light 40–60 / medium 70–100 / heavy 130–200 ms, capped so multi-hit
dagger attacks don't stutter `[S92]` (25 §5 owns final numbers).
Dead Cells precedent: pose-to-pose keys, minimal interpolation, VFX
carry movement, bake frames for shipping — cheap retiming in authoring,
simple playback at runtime `[S93]`.

### 16E.4 Timing: ms timeline, uneven holds — never flat fps

Gameplay timing is ms (25 §2); drawing rate is per-clip. Sprite
convention 8–15 drawings/s, 12 = "on twos" default, idle 2–6 / walk
4–8 / attack 3–8 unique drawings `[S94][S95]`. Decisive constraint:
Dual Blades startup 60–90 ms (25 §3) is shorter than one 12 fps hold
(83 ms) — uniform-fps playback cannot represent Eclipsia combat; contact
lands late or anticipation vanishes. Combat = key poses on an ms
timeline: anticipation ≤16.7 ms after press, smear/contact 30–50 ms at
the exact hitbox timestamp, recovery easing out. Rates: idle ~8,
walk 12 (8 drawings = 667 ms cycle; at locked 4.5 m/s that needs a 3.0 m
stride/cycle or feet slide — so walk cycle rate/stride must be solved
against 4.5 m/s in the first-direction proof, not assumed at 12), dash 15–24-equivalent, talk 8 + face swaps, death 12 with
held tail. 24 fps judders at 60 Hz display (2.5 holds/drawing); fine
for one-shot contact sequences timed in ms, not loops. A rig keys this
natively; baked frames must preserve per-frame durations
(`SpriteFrames` relative duration ÷ fps), never flat fps `[S96]`.

### 16E.5 Frame + memory maths (planning, validate on first direction)

Unique poses/direction, lean set: locomotion/social 36 (idle4 walk8
dash5 talk4 hurt2 death8 switch5) + combat 188 = **224/dir; combat is 84% of the budget** — the 188 is paused 3-form arithmetic (Sword/Scythe paused, D26), not live scope; a Dual-only recount is owed before budgeting production. Rich set
278/dir. × directions: 8-dir mirrored (5 authored S/SE/E/NE/N) lean
**1,120**, unmirrored 1,792, 16-dir mirrored 2,016. Named NPC 110,
common enemy 220, boss 425 (mirrored). Cast multiplication kills pure
frame-by-frame: 10 enemy types = 2,200 paintings, 29 named NPCs =
3,190. Mirroring saves 37.5% (8→5) but flips Elyra's asymmetric scarf/
cloak/hair clip — accept for locomotion, hand-fix asymmetric slots on
the rig, unmirrored only for ultimate/death/talk close-ups; Neonyne
mirror verdict owed (04). Rig cost model: parts sets + 5 directional
rigs + keyframed poses retargeted across facings + ~200 redrawn partials
≈180–300 frame-equivalents vs 1,120 painted ≈4–6× cheaper, more at
larger cells; new character on same skeleton ≈15–30% of first. Texture
area ~140× less (parts atlas vs frame cells) `[S97]`.

Memory (trimmed ~50%, mips ×4/3, ASTC 6×6 = 16 B/36 px): the full
1,120-frame lean set at 256×384 cells ≈ **31 MiB** — wasteful baked
whole against the D27 resident-sprite guide. The production contract is smaller: 121's 293 full body
frames ≈ 8.1 MiB on the same maths (+71 small overlay parts, not full
cells), which is why 121, not this planning set, governs residency.
ASTC 4×4 (1 B/px) would put 293 frames at ≈18 MiB, so block size
decides guide headroom. Rigged parts atlas ≤2 MiB even at 512 lossless.
Proposed resident guides (D27 — guides, not hard caps; over = WARN
debt recorded, never a gate failure by itself): Elyra ≤16 MiB (needs
ASTC 6×6-class or rig/bake split — prove, don't assume), enemy type
≤4 MiB, NPC ≤2 MiB, inside the ~512 MiB resident-sprite guide.
Verify Blazium 0.9.149 exposes ASTC block-size control before budgeting
6×6; if absent, baked sets pay 4×4 rates (2.25×) `[Verify]`.

### 16E.6 Godot implementation shape `[Proposal]`

- Elyra (+ ≤3 named on screen): live hybrid rig in `SubViewport` →
  `Sprite3D` fixed-Y billboard, alpha-scissor, contact blob (01/§16D.3).
  One `AnimationPlayer` keys bones **and** discrete part-swap/frame
  tracks (update mode Discrete — continuous tries to blend non-existent
  frames) plus method/VFX/audio sync `[S98]`.
- NPCs/enemies: same rig authored once, baked pose-to-pose to atlas,
  `AnimatedSprite3D` + `SpriteFrames` with per-frame durations;
  `AnimationPlayer` drives combat sync (hitbox/telegraph/flash) `[S96][S98]`.
- Each direction = own part set/pose library sharing bone names, pivots,
  timing, clip structure; a rig cannot rotate a drawing into a new
  facing. Sector switch with hysteresis, preserve clip phase, feet
  pivot constant (§16D.5).
- Risks to prototype first: viewport alpha sorting vs roofs/props,
  pixel shimmer from rotating/deforming parts at phone size (mesh deform
  warps the pixel grid under nearest filtering `[S99]`), diagonal cloak
  cost, live-Elyra vs baked-enemy style match, fill-rate of large
  transparent viewports over the 3D town.

Gates **A2D1–A2D6 NOT RUN**: A2D1 one-direction (S) Elyra rig idle/walk/
dash + Dual contact capture in Briarford at gameplay camera; A2D2 8-dir
turn + mirror-asymmetry Neonyne verdict; A2D3 combat ms-timeline proof
(contact pose timestamp = hitbox, hitstop tiers, telegraph ≥0.45 s);
A2D4 redrawn-pose set (ultimate/death/smear) vs rig-only A/B capture;
A2D5 atlas/resident-memory audit vs D27 guides (WARN debt, no hard cap) + Blazium ASTC block check;
A2D6 POCO device FPS/thermal live Elyra + 6 baked enemies + town.


## Sources

2D rig/animation sources govern (§16D/§16E). Early Blender/3D-rig entries are historical reference for the superseded cast route and for animated town props only.

- [S1] Blender rigging: Rigify, weights and game export (DEF bones, 4 influences, single-hierarchy/B-Bone measurements): https://voyager.so/blog/blender-rigging
- [S2] Rigging in Blender for games (enable Rigify, automatic weights, weight painting): https://cada-edu.com/guides/rigging-in-blender-how-to-rig-a-character-for-games?hs_amp=true
- [S3] Godot documentation — Using AnimationTree (blend spaces, root motion, deterministic blending, T-pose preference): https://docs.godotengine.org/en/4.4/tutorials/animation/animation_tree.html
- [S4] Blender 5.2 LTS Manual — glTF 2.0 exporter (deform bones only, bone influences, reset pose): https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html
- [S5] Rigging overview (max 4 influences, weights sum to 1): https://github.com/roble3/cc-blender-skill/blob/HEAD/knowledge/10-rigging/00-overview.md
- [S6] Blender rigging from scratch (weight cleanup sequence, data transfer for accessories): https://docs.mint.gg/guides/blender-rigging-from-scratch-armatures-ik-fk-switches-and-bone-constraints-guide
- [S7] Retopology in Blender (joint loop counts): https://quickpoly.com/blog/retopology-in-blender-turn-a-dense-sculpt-into-a-game-ready-mesh
- [S8] Godot 4 AnimationPlayer from Blender GLB (NLA/actions, leaf bones off, import FPS): https://bitsoulhosting.com/marketplace/blog/godot-4-animationplayer-skeletal-animation-blender-glb-workflow
- [S9] Cloth simulation for game characters (bake to bones, pin group, proxy collision): https://bitsoulhosting.com/marketplace/blog/cloth-simulation-game-characters-blender-unity-unreal-godot
- [S10] Cape/chain/tail bone counts and weight rules: https://gameslash.app/en/item/ai-3d-model-to-game-character-claude-blender-12-steps
- [S11] Blender Manual — Rigify basic usage (metarig types, generate, 1 unit = 1 m, regeneration): https://docs.blender.org/manual/ja/3.0/addons/rigging/rigify/basics.html
- [S12] AI character to game-ready model (Rigify prep, weight bleed cleanup, deform-only export): https://getimgai.org/blog/turn-ai-character-art-into-game-ready-3d-models
- [S13] Godot documentation — Importing 3D scenes (glTF, facing, loop token, shape-key warning): https://docs.godotengine.org/en/4.1/tutorials/assets_pipeline/importing_scenes.html
- [S14] Animation timing/frame budgets (anticipation, strike, recovery, loop seams): https://skillmd.com/skills/kyh/animation
- [S15] Sprite animation presets (walk/run/dash/attack/hurt phase vocabulary): https://github.com/yuki001/game-dev-skills/blob/HEAD/skills/game-image-generation-rules/references/sprite-sheet/sprite-animation-presets.md
- [S16] Blender to Godot export checklist (Actions mode, +Y Up, compression off, loop naming): https://app.cinevva.com/guides/blender-to-godot-export-checklist
- [S17] Blender–Godot glTF export reference (sampling, what doesn't export): https://github.com/buckster123/hermes-vr-devkit/blob/HEAD/skills/blender-godot-pipeline/references/gltf-export.md
- [S19] Godot documentation — Retargeting 3D Skeletons (BoneMap, Rest Fixer, remove tracks; 4.0 page, verify against Blazium): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/retargeting_3d_skeletons.html
- [S20] Godot documentation — SkeletonProfile (humanoid profile bone counts): https://docs.godotengine.org/en/4.1/classes/class_skeletonprofile.html
- [S21] Godot documentation — ResourceImporterScene (animation FPS, remove immutable tracks, trimming): https://docs.godotengine.org/en/4.4/classes/class_resourceimporterscene.html
- [S22] Godot documentation — SkeletonModifier3D (post-animation modification, influence): https://docs.godotengine.org/en/4.4/classes/class_skeletonmodifier3d.html
- [S23] Blazium documentation — SpringBoneSimulator3D (stiffness/drag/gravity, colliders, unscaled warning; docs version ≠ 0.9.149, verify): https://docs.blazium.app/classes/class_springbonesimulator3d.html
- [S24] Hades art direction/pipeline analysis (two base models, portrait authority, frame volume): https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- [S25] Hades II real-time 3D transition (turn/lean blending, smoother transitions): https://www.digipen.edu/showcase/news/hades-2-graphic-programmer
- [S26] Genshin Impact extracted-asset analysis, one character (rig/clip scale; low certainty, third-party): https://github.com/4163/faruzan-assets
- [S27] Animation LOD systems (update rates, bone LOD tiers, significance): https://mocaponline.com/blogs/mocap-news/animation-lod-performance-guide
- [S28] Mobile game animation constraints (bone/influence targets, skinning cost): https://mocaponline.com/blogs/mocap-news/mobile-game-animation-guide
- [S29] Unity Manual — Modeling Characters for Optimal Performance (dated; ~30-bone mobile guidance): https://docs.unity.cn/520/Documentation/Manual/ModelingOptimizedCharacters.html
- [S30] Unreal Engine — Intro to Animation Retargeting (shared skeleton requirement, translation scaling): https://www.unrealengine.com/blog/intro-to-animation-retargeting-in-ue4
- [S31] VRM SpringBone physics system (verlet chains, colliders, parameter model): https://deepwiki.com/vrm-c/vrm.dev/4.3-springbone-physics-system
- [S32] Skeletal animation compression across engines (Godot track reduction/compression claims; low certainty, verify): https://bitsoulhosting.com/marketplace/blog/skeletal-animation-compression-unity-unreal-godot
- [S33] Animation principles for games / silhouette readability: https://rigmatik.com/blog/animation-principles-for-games · https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/
- [S34] Timing and spacing rules (read-hold): https://pixeli.pebbly.space/knowledge/rules/40-timing-and-spacing
- [S35] Walk cycle key poses / walk-and-run: https://cada-edu.com/guides/walk-cycle-animation-key-poses-frames-and-looping-for-games · https://pixeli.pebbly.space/knowledge/rules/42-walk-and-run
- [S36] Godot 4 AnimationTree character guide (crossfade times): https://bitsoulhosting.com/marketplace/blog/godot-4-animationtree-character-animation-guide
- [S37] Godot AnimationMixer (callback modes): https://docs.godotengine.org/en/4.3/classes/class_animationmixer.html
- [S38] Physics-driven lean: https://docs.vulkan.org/tutorial/latest/Advanced_glTF/Procedural_Animation_IK/06_physics_driven_lean.html
- [S39] Hair/cloth physics (damping): https://spritestudio.app/docs/workflows/hair-and-cloth-physics
- [S40] Godot import configuration (loop, settings): https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html
- [S41] Telegraphing enemy attacks (wind-up fairness): https://andradepsa.github.io/dragonfly-game/articles/telegraphing-enemy-attacks-windup-animation-audio-cues-fairness/
- [S42] Blocking→spline→polish workflow: https://cgiacademyhub.com/blog/animacion-3d-blocking-spline-polish
- [S43] Mixamo licence (royalty-free commercial): https://community.adobe.com/mixamo-694
- [S44] CMU mocap database licence: https://mocap.cs.cmu.edu/
- [S45] Motion QA method: https://skillmd.com/skills/arhen/motion-film-qa
- [S46] Crowd animation performance (forum): https://forum.godotengine.org/t/performance-of-crowds-of-animated-rigged-characters-in-3d/130409/4
- [S47] Blender Manual — Rigify rig features (IK/FK blend, snapping, space switching, poles, stretch): https://docs.blender.org/manual/uk/4.1/addons/rigging/rigify/rig_features.html
- [S48] Character rigging basics (FK spine standard, spline-IK film overkill): https://mocaponline.com/blogs/mocap-news/character-rigging-basics-guide
- [S49] Skeleton/twist-bone setup (parallel twist bones, ~half rotation): https://locomotion.pablopx.com/docs/skeletons.html
- [S50] Godot forum — bone scale inheritance vs Blender: https://forum.godotengine.org/t/scaling-issue-in-3d-project/149181
- [S51] Azri rig extras (foot roll/bank/toe controls): https://www.gameanim.com/book/tutorials/azri-rig-extras/
- [S52] Blender Studio — drivers/custom properties for IK/FK switching: https://studio.blender.org/training/blender-fundamentals-45-lts/blender_4-5_lts_rigging_drivers/
- [S53] Blender rigging + weights guide (joint placement, hinge loops, twist gradients, quadruped budgets): https://skillmd.com/skills/anthonyhanba-boop/blender-rigging-weights
- [S54] Animation/rigging fundamentals (glTF LBS, Preserve Volume/DQS does not export): https://www.zachsimms.com/3d/fundamentals/animation-rigging/
- [S55] Godot MeshInstance3D (blend shape values): https://docs.godotengine.org/en/4.3/classes/class_meshinstance3d.html
- [S56] Blend shapes glossary (morphs apply before skinning, rest-space deltas): https://www.npcmotion.com/glossary/blend-shapes
- [S57] Blender Manual — Corrective Smooth / delta mush (modifier, not exportable): https://docs.blender.org/manual/vi/2.92/modeling/modifiers/deform/corrective_smooth.html
- [S58] Blender Studio — rig with shape keys (posed sculpt → corrective delta): https://studio.blender.org/blog/rig-with-shape-keys-like-never-before/
- [S59] Blender Manual — weight paint editing (mirror/transfer rules): https://docs.blender.org/manual/en/3.6/sculpt_paint/weight_paint/editing.html
- [S60] Auto-rigging tools survey (Rigify creature metarigs, Mixamo/AccuRIG/Auto-Rig Pro verdicts): https://vibegamer.io/blog/ai-auto-rigging-3d-characters
- [S61] Godot TwoBoneIK3D / FABRIK3D class docs: https://docs.godotengine.org/en/stable/classes/class_twoboneik3d.html · https://docs.godotengine.org/en/4.6/classes/class_fabrik3d.html
- [S62] Godot 4.6 IK/procedural animation overview (CCDIK/FABRIK/SplineIK additions): https://www.strayspark.studio/blog/godot-46-inverse-kinematics-procedural-animation
- [S63] Blender Manual — Rigify metarigs (sub-rig recombination): https://docs.blender.org/manual/en/4.0/addons/rigging/rigify/metarigs.html
- [S64] Responsive game animation: player owns timeline, cancel windows, root vs in-place, IK correction: https://falcon.so/resources/game-design/game-animation
- [S65] Responsiveness beats fidelity — cancel windows/control-return, commitment as design dial: http://adventuresincausality.com/principles/GDC-L1-ANIM-0002/
- [S66] Godot AnimationTree architecture: state machine modes, BlendSpace1D speed, OneShot upper-body, root-motion extraction: https://github.com/jacobelder/jakes-skills/blob/HEAD/game-development/references/animation-trees.md
- [S67] Character skinning techniques: LBS volume loss/candy-wrap, DQS, corrective/PSD fixes: https://game-ace.com/blog/game-character-skinning/
- [S68–S78] 2D skeletal/cutout research citations in §16D: URLs not retained in this file — re-verify before quoting (44); §16D claims resting on them are `[Proposal]` until re-sourced.
- [S79] Octopath II HD-2D interview (2D pixel characters, 3D backgrounds, camera/Sequencer): https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style
- [S80] Octopath II taller bodies, per-skill animations vs I reuse: https://www.nintendolife.com/news/2022/10/octopath-traveler-ii-devs-aimed-to-make-its-hd-2d-visuals-picture-perfect
- [S81] Octopath 0 recruitable cap tied to per-character production: https://www.square-enix-games.com/en_EU/news/interview-octopath-traveler-0-developers-talk-town-building-ultimate-techniques-more
- [S82] DQIII HD-2D battle presentation / monster animation spend: https://www.nintendolife.com/reviews/nintendo-switch/dragon-quest-iii-hd-2d-remake
- [S83] Triangle Strategy HD-2D cost/proportion limits: https://www.nintendolife.com/news/2022/05/triangle-strategy-producers-talk-hd-2d-and-why-other-devs-havent-used-it
- [S84] Live A Live sparing frames, doubled movements: https://www.polygon.com/23278977/live-a-live-hd-2d-remake-square-enix-jrpg · https://nintendoeverything.com/live-a-live-dev-on-how-long-the-remake-has-been-in-the-works/
- [S85] Star Ocean R preserved sprites + pixel shader: https://www.inverse.com/gaming/star-ocean-second-story-r-interview-developers-square-enix
- [S86] Eiyuden bigger sprites, simple field acting, portraits: https://www.gamerbraves.com/eiyuden-chronicle-hundred-heroes-review-echoing-classic-marred-with-flaws/
- [S87] Sea of Stars 8 angles, ~60 navigation animations/character: https://www.nintendolife.com/features/i-dont-want-to-copy-paying-homage-to-childhood-rpgs-with-sea-of-stars
- [S88] 2D part separation, rigid vs mesh-deform, hidden overlap: https://quivo.in/blog/spine-2d-part-separation
- [S89] Slot/attachment swaps inside skeletal rigs: https://en.esotericsoftware.com/forum/d/17719-best-practices-for-character-art
- [S90] Attack phases, smears, contact/recovery craft: https://pixeli.pebbly.space/knowledge/rules/44-attacks-and-impacts
- [S91] Pixel motion smears: https://skillmd.com/skills/2meterscale/pixel-motion-smears.md
- [S92] Hitstop tiers, per-actor freeze, buffer during freeze: https://gamedesignerx.com/blog/hit-feedback-in-frames-designing-impact-with-hit-stop-shake-and-knockback
- [S93] Dead Cells pose-to-pose authoring, baked sprite shipping: https://fxrnd.tistory.com/106
- [S94] Sprite fps conventions 8–15, 12 default: https://smarttoolkit.app/blog/understanding-sprite-animation
- [S95] Walk/attack unique-drawing ranges: https://spriteforge.live/blog/how-many-frames-walk-cycle
- [S96] Godot SpriteFrames per-frame duration / AnimatedSprite3D: https://docs.godotengine.org/en/4.1/classes/class_spriteframes.html · https://docs.godotengine.org/en/4.3/classes/class_animatedsprite3d.html
- [S97] Skeletal vs sprite-sheet size/cost comparisons: https://esotericsoftware.com/spine-demos · https://boneloom.com/guides/skeletal-vs-sprites
- [S98] Godot AnimationPlayer discrete frame tracks vs AnimatedSprite: https://spriteworkbench.com/guides/godot-animatedsprite-vs-animationplayer/ · https://spriteworkbench.com/guides/godot-animation-from-images/
- [S99] Pixel cutout rig grid-warp risk: https://github.com/haingt-dev/godot-pixel-cutout-rig/blob/HEAD/docs/WHY-CUTOUT-RIG.md
- Internal: [02](02-blender-character.md), [12](12-blender-3d-modeling-deep.md), [15](15-vfx.md), [25](25-animation-combat-feel.md), [31](31-character-design.md), [41](41-asset-pipeline-import-validation.md), [44](44-how-to-research-game-dev.md), [47](47-ambient-npc-town-life-companion.md), [61](61-enemy-creature-roster-design.md), [70-elyra-shard-forms-production.md](70-elyra-shard-forms-production.md) (new), [BOUNDARIES](BOUNDARIES.md), tools/blender.md, tools/blender-addons.md. Precedence: `studio/OPERATING-CONTRACT.md` §1 (7-step order).
