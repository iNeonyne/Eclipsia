# Ground fix round 2 — Maker A (pool / frame / repetition)

Candidate only, **0 final**, no Final Assets promotion. Nothing
in the Unity project was edited; no APK/publish/push; no
deletes. Integrator instructions: `specs/INTEGRATOR-SPEC.md`.

## Contents
- `pool/decal_pool_corruption_{a,b,c}.png` — 1280×1024
  ground-rect UV pool decals (lobed dark body, crust rim,
  scorched halo, broken perimeter extent dashes; c = cleansed
  sector). Replace the builder's flat 0.42/0.26 purple wash
  diamonds; exact code change in the spec.
- `frame/tiles/` — 12 transformed decals (4 contact AO +
  8 road edge) from `tools/frame_fix.py`. The black inset
  frame was the alpha-255 contact-AO band cutting across
  transition tongues; now alpha ≤ 62/117, 0 opaque px.
- `repetition/tiles/` — de-checkered dirt a–c, marble a–d
  (value 145→124 lum, c/d no longer exact mirrors), rock a–c.
- `repetition/transitions/` — 7 masked-transform sample
  transitions (marble seam closed); run
  `tools/repetition_fix.py` over all marble/dirt/rock
  transition stems at integration.
- `proofs/` — offline-simulation before/after boards (labelled
  as sims, not Unity captures): pool, pool grayscale, frame,
  repetition dirt/marble/rock, tuft habitat; plus
  `edge-continuity.json`.
- `tools/` — `build_pack.py` (pool + base tiles),
  `frame_fix.py`, `repetition_fix.py`, `proofs.py`.
  Deterministic; rerun to regenerate.
- `metrics-tiles.json`, `metrics-proofs.json`,
  `repetition/metrics-transitions.json` — measured checks.

## Headline measurements
- Pool body mean lum 35.6–36.3, saturation ≈ 0.40, magenta
  0 px, perimeter dash coverage 59–60%, footprint mean lum
  in sim old → new: corrupted 56.9→45.5, grass 78.8→56.8,
  cobble 88.0→62.1.
- Frame decal alpha max 255 → 62 (AO) / 117 (road); opaque
  px ≈6,100 → 0; alpha outside original mask 0 px.
- Dirt quadrant spread ≤6.6 → ≤3.1; marble bright px
  45–53% → 0%, low-freq std 8.8 → 3.3; rock dark px
  11.6–25.4% → 0–1.2%.
- Tuft sim: marble shelf 26 → 0 tufts; grass spacing CV
  0.32 → 0.49.

## Still owed (not claimed here)
In-engine recapture + independent QC, marble-on-device value
check, atlas/Android/POCO proof (existing P1s), cleansed-pool
state wiring. Gate 1A not passed by this pack.
