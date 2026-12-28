# Ground fix2 — slope / stairs / terrace candidate pack

Candidate only, not integrated, not final. Replaces S5 grey slabs
(review R7: "S5 cliff/stairs/foundations are flat grey untextured
slabs"). Pure 2D pixel-cluster authoring, 256 PPU, hard alpha,
palette sampled from ground-overhaul rock/grass families.
No live project files touched.

## Geometry contract
- Face pieces **512×384**: top edge = one 2u ground-diamond front
  edge (SW: W→S, SE: S→E), extruded **128 px = 0.5u** vertical drop
  (one height band). Pivot bottom-centre (0.5, 0).
- Diamond pieces **512×256** (2×1u), pivot centre.
- Stack two face pieces vertically (offset −128 px) for a 1.0u /
  two-band drop; alternate a/b/c variants, never same variant
  adjacent in a camera view.
- Place face piece origin at the upper tile's diamond origin; its
  top edge coincides with the tile's front edge (see
  `proofs/scene_terrace_candidate.png`, PIL composite, not Unity).

## Pieces (24)
- `cliff_face_{sw,se}_{a,b,c}` — strata rock, cracks, moss (b
  heavier), dirt streaks, lip highlight, neutral base contact shadow.
- `cliff_corner_s`, `terrace_corner_s` — both faces + corner pillar/coping.
- `slope_grass_{sw,se}` — grass slope face, erosion/dirt streaks.
- `terrace_retaining_{sw,se}` — built stone-block retaining wall,
  staggered joints, coping cap, moss at joints.
- `stair_flight_{se,sw}` — 4 steps, worn-centre treads, nosing
  highlight, moss/dirt at tread edges, textured cheek walls.
- `stair_landing_top`, `stair_apron_bottom` — worn landing / dirt apron diamonds.
- `talus_skirt_{sw,se}` — scree apron overlay for cliff foot.
- `coping_trim_{sw,se}` — coping cap overlay only.
- `contact_shadow_base_{sw,se}` — neutral (24,23,20) attached base
  shadow, dithered fade; never purple (review R7/R9).
- `foundation_apron`, `threshold_worn` — building-foot diamonds.

## Sorting / collision notes for integrator
- Sort face pieces by **base foot-Y** (bottom edge), same rule as
  props; actor behind upper edge sorts behind face, actor at base
  in front. Walk-test both lanes (owed, not proven here).
- Collision: cliff/retaining/slope faces block at the **upper
  tile edge** (band change), not at sprite base; stairs are the
  only band-crossing, apron/landing non-blocking, talus/coping/
  shadow non-blocking decoration.
- One-way drops: face without stairs = drop-only if design allows;
  never let drop land in blocking/water cell.
- Stair flight occupies the face slot; cheek walls block its sides.

## QC (maker, measured — not independent QC)
24 pieces; semi-alpha 0, magenta 0, vivid purple 0, bright red 0
(`qc.json`). Contact sheets white/dark/grayscale in `proofs/`.

## Honest limits
Procedural candidate grade: strata bands are regular, stair flight
is front-on rather than true iso-diagonal, no NE/NW back faces
(camera never sees them), no snow/corruption variants. Independent
QC, in-engine sorting walk-test, phone-size and device proof owed
before any final claim. Gate 1A not passed; 0 final.
