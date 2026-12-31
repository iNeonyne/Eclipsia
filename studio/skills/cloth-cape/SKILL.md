---
name: cloth-cape
description: >
  Cloth, cape, scarf and skirt for Eclipsia 3D-pixel characters — sheet
  construction with fold waves, twin-panel flame cape, material-band
  gradients, spring-bone/verlet lag instead of cloth sim, collision
  clearance, 640 readability. Use for Elyra cape/scarf, cast cloaks,
  banners/flags. Body/cloth base = marmor-character; rig = rigging-animation-3d.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Cloth & cape (Eclipsia)

Owner context: no Blender currently (2026-12-30 15:19) — Marmor sheets
first. Judged at 640 in-engine, 64 palette, quality > caps, POCO proof
decides. Candidate ≠ done; IQC ≥85 + owner verdict.

## Route decision (cheapest that reads)
1. **Rigid sheet + spring lag** (default hero): authored sheet mesh,
   chain of 3–5 segments/bones, procedural angle-lag + clamp in code.
   Controllable, zero sim cost, never clips unpredictably.
2. **Bone verlet** (Silkload-style, MIT technique): only if lag looks
   dead in motion proof. Bone chains + distance constraints + capsule
   colliders on torso/thighs. Budget: hero only, never townsfolk.
3. **GPU/full cloth sim: rejected** for Ch1 — compute shaders, Mobile
   renderer risk, cost vs 640 payoff. Revisit only with device proof.

## Sheet construction
- Cross-sections top→hem, width grows, hem points varied lengths
  (flame tips: irregular, never equal sawtooth — past defect).
- Thickness: solidify/sheet with real edge; single-sided sheet reads
  dark underside / disappears back-on (HairMesh test precedent).
- Fold waves: 3–5 vertical folds, amplitude grows toward hem, phase
  offset per panel; flat panel = FAIL (repeated Elyra defect).
- Twin panels angled out from spine so arms + open back stay visible
  back-on; gap between panels ≥ silhouette notch at 640.
- Attach: shoulder/waist anchors, top edge tucked under scarf/collar
  trim so no floating gap at any pose extreme.
- Scarf: wrap torus/sheet around neck + one diagonal tail sheet,
  tail tip pointed, folds diagonal; ribbon-flat tail = FAIL.

## Colour (the recurring bug)
- Gradient black→purple→violet as **3–4 material bands** or baked
  texture. Vertex colour alone was ignored by toon shader twice —
  verify in-engine every export, never trust painter render.
- Band steps hard (pixel look), each band ≥2px tall at 640 or merge.
- Lining lighter than outer so panel separation reads back-on.

## Motion
- Lag: segment angle = clamp(parent lag × 0.6–0.8), spring back with
  overshoot; idle sway ±2–3°, run flare out, attack snap.
- Stepped 8–12fps feel matches pixel pipeline; smooth sim breaks it.
- Collision: capsule/sphere keep-out on torso+thighs; range-test pose
  extremes, clearance cloth↔skin > 0, no poke-through.
- Wind: global direction + per-panel phase; banners same system.

## QC checklist
Front/back/side 640: panels separate, arms visible, gradient purple
in-engine (not white), folds read, tips irregular, no clip at pose
extremes, hem ≥2px features. HQ secondary.
