# Eclipsia ground overhaul — CANDIDATE tileset pack

**Status: candidate only, 0 final, 0 integrated.** Independent QC
(consistency side-by-side + measured rubric + in-engine playtest at phone
size) decides final; the maker does not self-promote. No Unity/project
edits were made for this pack.

Pure 2D isometric pixel art, **256 PPU**, ground diamond **512×256 px**
(2×1 world units), centre pivot (0.5, 0.5), **hard alpha** (0/255 only).
Authored procedurally with PIL/numpy pixel clusters
(`tools/generate_ground_overhaul.py`, deterministic seeds) — no 3D, no
renders, no upscales, no pixels copied from earlier packs. Palette
direction was referenced from `ch1-env-vfx-256` and the
`ch1-ground-textures-needed` audit, then **darkened and quietened** so
ground sits below actors/telegraphs and does not checkerboard: one
dominant material per view, variants weighted a ≫ b > c > d, large
value patches first, cluster detail second, no 1-px speckle fields.

Palette law: white crystals = Elyra only (**no pure white** anywhere in
ground, snow/marble are muted); **purple = corruption only**; red =
danger/heraldic (**none used**, no embers/flowers in red); **navy =
church only** (single `stone_paving_church` inlay tile).

## Layout

317 candidate assets (63 materials, 116 transitions, 20 water,
52 roads, 20 terrain-trim, 46 decals) + 17 proof sheets, ~21 MB.
Pack palette 146 colours total, max 51 colours/tile.

- `materials/` — base material fields, 3–4 variants for main materials:
  grass meadow a–d, lush a/b, dry a/b, worn a/b; dirt, packed earth, mud,
  gravel a–c; cobblestone a–d (d = patched repair), stone paving a–c +
  church inlay; natural rock a–c; moss a/b; sand/silt a–c (dry/rippled/
  wet); snow a–c (fresh/trampled/patchy melt); marble a/b, marble
  cracked a–c; ash a–c (c = scorched); cleansed a–c; corrupted a–c;
  shallow water a–c, deep water a–c, marsh pool a/b.
- `transitions/` — autotile sets (4 straight edges + 4 convex corners +
  4 concave corners) for grass↔dirt, dirt↔cobble, grass↔cobble,
  gravel↔dirt, grass↔mud, grass↔paving (natural→constructed),
  grass↔packed, packed↔cobble, rock↔paving. Irregular boundaries with
  causal fringe bands (packed/gravel/silt/moss) and kerb lines on
  constructed edges. Straight edges for grass↔dirt and dirt↔cobble also
  have b-variants.
- `water/` — bank chain grass→wet silt→shallow (edges a/b, convex,
  concave; deep reached via shallow↔deep edges for wide water). Foam decals are in
  `decals/`.
- `roads/` — hierarchy rankable in grayscale: **regional** cobble
  (kerb + drainage ditch on downhill side) > **local** packed (ruts,
  centre ridge) > **service** mud (deep ruts) / **desire** worn grass
  (frayed dirt centre). Each: straights on both axes a/b, 4 bends,
  cross, 2 ends/aprons; regional + local also 4 T-junctions with worn
  junction aprons.
- `terrain-trim/` — slope skirts and cliff trim (edges + corners: top
  lip, strata face, foot rubble/shadow), terrace step strips.
- `decals/` — transparent hard-alpha overlays: foundation aprons
  (stone/packed, full + inset), threshold slab, contact shadows
  s/m/l (dithered), wall shadow strips, crack overlays a–d, moss
  patches, puddles, leaf litter, flower drifts, stressed grass
  (corruption front, no purple), burn scars, straw scatter, wheel
  ruts (both axes a/b), drainage ditch strips, shoulder fringes,
  foam edges.
- `proofs/` — contact sheets (materials colour/white/grayscale,
  transitions, roads+trim, decals), 3×3 repetition proofs
  (grass/dirt/cobble/plaza), 7×7 mixed-variant fields
  (grass/dirt/cobble/plaza), mixed plaza+road+grass scene (+grayscale),
  water-course scene.
- `manifest.json` — every asset: path, category, material, variant,
  role, note, colour count, hash, credit.
- `qc-results.json` — maker QC from `tools/qc_ground_overhaul.py`:
  size/alpha/diamond-mask/palette/duplicates/palette-law/tessellation
  holes/seam discontinuity/luminance by material.

## Naming / autotile semantics

Diamond-lattice coords (s,t): `x = 256 + 256(s−t)`, `y = 128(s+t)`.
All fields are periodic in s and t, so opposite edges continue into
neighbours (s+1 tile offset (256,128), t+1 offset (−256,128)).

- Transition **edge** dir = side material B occupies:
  `se` = s_hi edge, `nw` = s_lo, `sw` = t_hi, `ne` = t_lo.
- **Convex/concave** dir = vertex: `n/e/s/w`. Convex = B quarter-patch
  at that vertex; concave = B everywhere except an A notch at that
  vertex. Edge and corner boundary profiles match where tiles meet
  (shared boundary-wiggle field), so a plaza ring autotiles cleanly —
  see `proofs/scene_plaza_road_grass.png`.
- Pure regions pixel-match the a-variant base tiles (b-variant edges
  match b bases; use b edges in straight b runs, corners are a-profile).
- Roads: `straight_se` runs along the s axis, `straight_sw` along t.
  Corner arms are named by the vertices they run to (`corner_es` = arms
  to east and south vertices). `tee_noX` = T-junction with no arm to X.
  Directional wear (ruts, ditch, flow streaks) must **never be flipped**;
  both axes are authored.
- Slope/cliff/steps: band sits along the named edge/corner, high ground
  at that edge, foot rubble/shadow and grass beyond. Height itself is
  level data; the trim is only the read.

## Integration notes (for the integrator, not done here)

- Import at 256 PPU, centre pivot, no filtering/mip bleed surprises:
  atlas by family with padding; ground sorting below actors, decals on
  a GroundDecals layer above ground, contact shadows above decals but
  below actors.
- Variant weights: a ≈ 45–55%, b ≈ 25–30%, c ≈ 15–20%, d ≈ 10% (rare).
  Scatter by stable cell ID/seed, not per-frame random. Keep one
  dominant material per camera view (~60–75%) or it checkerboards again.
- Terrain, collision, footstep surface and quiet-combat-ground flags
  must change together: water/bank/cliff collision edge = readable
  edge; no hazard-coloured decals in combat centres (corruption/burn
  decals imply a rule or stay out of arenas).
- Contact-shadow decals are hard-alpha dither; if a softer shadow is
  wanted, tint/alpha via material rather than re-authoring semi-alpha.
- Light grounds (marble/snow/shallow/cleansed, mean luminance
  ~117-165 vs grass ~93) need dark-outlined telegraphs/actors checked
  in engine; all other ground sits at ~57-111.
- Footstep/ambience mapping suggestion: grass/lush/dry/worn/cleansed →
  grass; dirt/packed/desire → earth; mud/marsh/service → mud; gravel/
  ford → gravel; cobble/paving/marble/rock/cliff → stone; sand/silt →
  sand; snow → snow; ash/corrupted → ash; shallow/deep → water.

## Honest limits

- Candidate-grade procedural pixel work: richer and quieter than the
  legacy checkerboard tiles and the earlier speckle candidates, but
  still flatter than hand-painted hero props. Expect independent QC to
  ask hand polish on: cobble stone regularity at large plaza scale,
  water streak shapes, bank foam regularity, snow/marble value vs
  actors on device, and transition fringe repetition on very long
  straight runs (boundary wiggle repeats per tile by construction;
  b-edges and decals break it).
- No animated water/foam frames in this pack (static deep/shallow +
  foam decals only); no ford approach/bridge/millrace pieces; no
  field furrow/crop/threshing ground; no grave/shrine/camp ground
  families; cleansed↔corrupted and grass↔ash corner sets not included
  (stressed-grass/burn decals cover fronts meanwhile).
- Not integrated, not playtested in engine, no phone-size screenshot,
  no device proof. Nothing here is final.
