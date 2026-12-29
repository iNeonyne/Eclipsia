# 151 — Fluid Combat VFX: Slash Arcs, Ground Rings, Dash Afterimages & Hit Feel

> Locks: user 2026-12-29 "100% this style" — fast fluid pixel action, high-angle three-quarter top-down, rigged sprite characters (149), pretty 2D environment (150), RED telegraphs only (never purple), accessibility baseline (reduce flash/shake), Android-only. Reference VFX density is a caution, not a target: impact yes, effects reel no.
> Owner: fluid combat VFX construction — arcs, rings, afterimages, particles, hit feel, VFX budgets. Combat design/windows = 07/25, character rig/animation = 149, camera/sorting/performance/proof = 152, general VFX = 15 (this file beats 15 on fluid top-down combat VFX). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Candidate method, no VFX built/proven in this style. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** Device/FPS/touch/playtest/look-feel verdict NOT RUN.

Fluid feel = timing + arcs + afterimages + hitstop, budgeted so
silhouettes and RED telegraphs always read. If the player cannot
see Elyra, the enemy, and the telegraph at strike moment, the
effect FAILS however pretty it is.

## 1. Slash arcs (signature)

- Ribbon/arc mesh, gradient shader, oriented by **continuous
  attack angle** (not 8-direction), 120–180 ms life, additive,
  purple/white core for Elyra. Plus smear sprite on weapon arm
  (149 combo poses); arc + smear together sell speed.
- Arc size/thickness tuned at game size ~150 px character (140/150/170 test, 152):
  readable over pretty ground (150), never full-screen white.
  Cap simultaneous large additive quads; overdraw is the mobile
  killer (152). Thin arcs, fast fade, pooled instances.
- Enemy arcs use enemy palette/shape language; RED reserved
  telegraphs, never decorative red slashes that read as danger.

## 2. Ground rings, telegraphs, AoE

- Ellipse mesh/decal on ground plane (foreshortened ~0.45 Y in
  Route A; true ground projection Route B, 152): expanding +
  fading for dash landing, AoE, resonance/sanctuary pulses.
- **Enemy telegraphs RED shape+colour** (PB-D5 + accessibility):
  ellipse/arc/cone shape matches actual hit area, fill timing
  shows strike moment, readable on field/plaza/corruption ground
  and under scatter/fog. Telegraph hidden by VFX = FAIL.
- Player AoE rings purple/white/gold per Elyra locks; never RED,
  never confused with enemy danger. Shape language distinct.

## 3. Dash & movement fluidity

- Afterimage snapshots of the rig as flat silhouettes: pooled
  ghost copies of parts, fade shader, 3–5 ghosts, purple/white
  tint. Speed lines sparing; ortho-size/FOV punch 2–3% only.
- Dash is burst, never sustained travel (148 route timing).
  Constant zipping (reference flaw) is not the target: calm
  locomotion between bursts, explosive dash/attack moments.
- Cloak/scarf lag + lean (149 springs) carry fluidity between
  effects; VFX must not mask stride/pose readability.

## 4. Particles

- Unity **Shuriken (CPU) pooled** for sparks, petals, leaves,
  hit bursts, corruption motes. Pool everything; no per-hit
  allocation (118).
- **Avoid VFX Graph as base:** needs compute shaders, unsupported
  on OpenGL ES (Android fallback = effects silently missing),
  no 2D lights/physics. Later only one hero effect behind
  capability check + Shuriken fallback, device-proven.
- Particle counts budgeted per effect + global cap; ambient
  petals/fireflies yield first when combat VFX peaks.

## 5. Hit feel

- Hitstop 30–60 ms on connect, small screenshake (reduce-shake
  setting honoured), enemy flash white 1–2 frames, knockback,
  damage numbers (106 owns floating feedback rules).
- Anticipation 60–90 ms → strike 1–2 frames smear/arc → recover;
  input buffer/cancel windows = 07/25, not invented here.
- Ultimate/halo moments may spend more VFX budget briefly;
  sustained density may not. Flash reduction baseline (PB-D11):
  no full-screen strobe, cap additive white area.

## 6. Budgets & sorting

- Every effect declares: life ms, max simultaneous, additive
  area class, particle count, pool size. Undeclared = not shipped.
- Sorting: ground rings under characters, arcs at character
  depth band, sparks above, UI above all (152 depth stack).
  VFX never sorts through roofs/canopy incorrectly.
- Profile overdraw view in arena slice; VFX budget proven on
  POCO with mob pack + telegraphs + scatter together, not alone
  in empty scene (152 gate).

## 7. Production order

1. One slash arc + smear + hitstop on dummy mob in slice.
2. Dash afterimages + landing ring.
3. RED telegraph ellipse + strike timing readability test.
4. Particles/hit flash/damage numbers polish.
5. Device video game size → user feel verdict; tune density down
   before adding more effects.

## 8. Risks

VFX burying readability (reference flaw); additive overdraw FPS
collapse; telegraph confusion; flash accessibility; pool leaks;
effects masking rig flaws instead of fixing animation (149).
Density is a dial with a cap, not a quality score.

## 9. Checklist

- [ ] Arc continuous-angle, 120–180 ms, pooled, overdraw-counted
- [ ] Telegraphs RED shape+colour, hit-area true, never hidden
- [ ] Dash ghosts 3–5 pooled; calm locomotion between bursts
- [ ] Shuriken pooled; no VFX Graph base on Android
- [ ] Hitstop/shake/flash within accessibility settings
- [ ] Budgets declared per effect; proven together on POCO
- [ ] User feel verdict; candidate ≠ final; Gate unchanged

## 10. Guides researched 2026-12-29 — construction details

- **Slash construction:** arc mesh (strip bent to swing angle,
  e.g. 80° swing = 80° arc) in Particle System Mesh mode, one
  particle per swing, lifetime ~0.3 s ceiling (our 120–180 ms
  target inside it), additive streak texture brightest at
  leading edge, texture scroll via Custom Data curve → Custom
  Vertex Streams → own/Shader Graph shader (URP particle shaders
  do not read custom streams). Layered core+glow, slight scale
  growth. Crescent-texture quad is simpler but only reads
  front-on — arc mesh wins for continuous angles/top-down.
  Mirror arc for combo hit 2 (down-slash → uppercut rhythm).
- **Trails:** Trail Renderer on blade/projectile/dash ghost,
  Time 0.08–0.2 s, width curve narrowing, colour gradient fade,
  URP Unlit/Particles material; offset toward camera / raise Min
  Vertex Distance if flickering through ground. Particle Trails
  module for per-particle trails. Sorting layers VFX fore/back
  declared (§6).
- **Hit burst:** single-burst Particle System — stretched sparks
  + few-frame flash + expanding/fading ring at contact point.
- **Hitstop scale (frames @60):** light 1–2, medium 3–5, heavy
  6–10, crit/parry 8–15 + flourish; our 30–60 ms = light-medium
  default, heavy/ultimate may exceed with accessibility cap.
  Implement Time.timeScale dip + WaitForSecondsRealtime restore,
  never 0; per-entity hitstop alternative keeps UI/world alive.
  Spawn slash on anticipation→active frame, hitstop on confirm.
- **Flash:** shader `_FlashColor` alpha 1→0 over 1–3 frames.
  Juice stack per action: squash-stretch, hitstop, flash,
  particles, shake scaled to weight, sound attack envelope,
  trail, decal — budget-capped (§6), not all maxed.
- Reference caution stands: Reddit clip comments call it
  excessive zipping/VFX showcase; density cap is our correction.
- Links: slash/trail/hit construction
  https://docs.seasidegamestudios.com/vfx-toolkit/guides/slash-and-trails/
  VFX/game-feel lesson (trails, hitstop, sorting)
  https://www.gamineai.com/courses/build-complete-indie-game-unity-2026/lessons/lesson-10-vfx-and-game-feel-polish
