# Ground help variants — b/c repetition pack (candidate)

40 candidate ground tiles, **0 final, not integrated**. Made 2026-12-27 as
ground-help agent 1 of 3 while the main ground-overhaul integrator worked
inside the Unity project; this pack touches nothing in the project.
Strictly-final count is unchanged (10 HD props).

## Contents

- `tiles/` — 40 PNGs, exact 512×256 isometric diamonds, 256 PPU, 2×1 world
  units, centre pivot (0.5, 0.5), hard alpha (0 semi-alpha pixels).
- `manifest.json` — per-tile material/family/variant, suggested weights, QC.
- `qc.json` — maker QC numbers. `contact-sheet-white.png` /
  `contact-sheet-dark.png` — all 40 labelled. `repeat-proof-3x3.png` —
  six 3×3 mixed-variant lattice proofs.
- `generate_variants.py` / `qc_and_sheets.py` — reproducible generator + QC.

Families (8 each): grass (lush/dry/worn/flower/shade b/c), dirt
(packed/loose/mud/gravel/silt), paving (cobble/worn/cracked, stone paving,
broken, marble worn — voronoi stones with mortar + bevel shade), natural
(moss/rock/sand/snow b/c), water (shallow/deep, foam edge, wet bank, marsh,
ford gravel).

## Edge contract

Pattern space is the diamond un-rotated to a unit square with toroidal
noise, a family-shared low-frequency field, and detail blended to the
family field at tile edges — so b/c variants of a family mix adjacently
without a seam step, and any single variant tiles with itself.
`foam_edge_b/c` are **directional**: the broken foam line sits inside the
NW edge. Place them only along a shoreline with that edge to land; never
fill an area with them (the line would repeat as stripes).

## Maker QC (measured, `qc.json`)

- Magenta 0, vivid purple 0, bright red 0, vivid navy 0, semi-alpha 0
  across all 40 tiles (2,621,440 opaque pixels). Palette law held: purple
  stays corruption-only, red/navy absent from ground, white only as
  foam/snow/marble highlight.
- 3×3 lattice proofs (grass, cobble, dirt, water, snow, moss; b/c mixed):
  **0 overlaps, 0 interior holes** in all six.
- Visually checked on white and dark contact sheets and the repeat proof;
  snow still reads on white via blue-grey shading.

## Integrator guidance

- Suggested deterministic weights vs the main pack's a-variants: a 0.40 /
  b 0.35 / c 0.25 per material, seeded by stable tile ID/position — never
  per-frame random. Distinctive tiles (flower, marble, cracked) ≤10% of a
  camera view; keep dominant/support/accent ≈ 60–75/20–30/≤10 per view.
- Habitat logic still rules placement: dry grass on exposed/high ground,
  lush/flower where untrampled, worn at thresholds and path centres, mud
  in hollows and gate traffic, silt/ford gravel at crossings, moss on
  shaded stone and north banks, marsh only where water actually sits.
  Variants reduce repetition; they do not replace material fields,
  transitions/ecotones, or causal boundaries.
- Combat ground stays quiet: prefer lush_b/shade_b/packed_b under arenas;
  keep flower/marble/cracked accents out of telegraph centres.
- Honest limits: procedural candidate grade — flatter and less painterly
  than hand-authored props, no tuft/cluster silhouettes baked in (scatter
  layer still owns those), cobble stone layout differs per variant so
  mortar lines will not continue across a b/c boundary (stones read as
  separate setts; acceptable, check in-engine). Needs independent QC,
  in-engine sorting/readability at phone size, and device proof before
  any final claim. Maker does not grade own work.
