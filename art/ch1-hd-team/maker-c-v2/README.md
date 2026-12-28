# Eclipsia Ch1 HD iso ground tiles v2 — maker-c-v2

Re-authored after QC FAIL of maker-c (flat procedural / neon grass /
checkerboard stone / gold-diamond marble / purple crystal glyphs).
Concept-first, like the approved props. No Unity edits.

## Concepts (`concepts/`)
Four HD detailed-pixel concept sheets generated with the approved
`ch1-final-10-v2` shrine / house / ancient tree as style references:
- `concept_grass_dirt.webp` — muted grass | battlefield dirt
- `concept_stone_marble.webp` — irregular warm cracked flagstones | subtle marble
- `concept_corruption_cliff.webp` — near-black corruption, organic violet
  veins/pools, **no crystals/glyphs** | fractured cliff face
- `concept_terrace_stairs.webp` — iso grass-topped cliff block + marble
  staircase block (true dimetric, steps descend the SE face)

## Method (`make_tiles_v2.py`, deterministic)
Panel split → edge-match crop search (a/b = genuinely different crops,
b also rotated/flipped in UV) → grade to muted background values →
periodic-Poisson seamlessify (keeps concept detail/gradients, edges match
exactly, no ghosting, no procedural fill) → square UV texture warped to
256×128 2:1 diamond (supersampled, hard alpha). Terrace blocks extracted
from the iso concept, masked to exact 256×240 silhouette; uncovered side
triangles filled with shaded cliff-face texture from the cliff concept.
Transitions blended in UV space with ragged boundary + dark soil fringe.

## Tiles (`tiles/`, 18, transparent PNG, 0 semi-alpha)
Ground diamonds **256×128**, pivot = centre (128,64), **PPU 128**
(diamond = 2.0×1.0 u; resolves maker-c's undecided size, per QC systemic #1):
- `tile_grass_a/b` — muted olive grass clusters, dark soil, sparse flowers
- `tile_stone_road_a/b` — large irregular warm cracked flagstone slabs,
  dark mortar, moss in joints (not checkerboard)
- `tile_marble_plaza_a/b` — pale warm-grey marble, subtle veins/cracks,
  **no gold motif**, below shrine-step value
- `tile_dirt_a/b` — clodded brown dirt, embedded stones, dry tufts
- `tile_corruption_a/b` — near-black cracked earth, violet veins, small
  irregular pools, **no crystal shapes**
- 6 transitions: grass_stone, grass_dirt, dirt_corruption, marble_grass,
  stone_dirt, grass_corruption. First material = NW side, second = SE side;
  mirror horizontally for the other boundary axis, flip H+V to reverse order.

Terrace **256×240**, pivot = top-diamond centre (128,64), south-corner:
- `tile_terrace_cliff` — grass top, fractured rock faces (SW darker),
  roots/moss, overhang shadow
- `tile_terrace_stairs` — same terrace, cracked marble flight cut into the
  SE face with stone side walls (not front-facing, no gold line/emblem)

Variants: mix a/b by deterministic cell hash (suggested 70/30).

## Previews / QC
- `preview_repeat_3x3_dark/light.png` — 3×3 seam test per material,
  pure-a and a/b mix: no seam lines/gaps; pure-a slab/pool repetition is
  visible as with any single tile, a/b mix breaks it
- `preview_all_dark/light.png` — all 18 tiles labelled
- `preview_mixed_dark/light.png` — mini-map with transitions + terrace
  pieces + approved shrine/tree composited for style-family check
  (props not copied into this folder)
- `qc.json` — per-tile size/colours/semi-alpha/luma/saturation:
  4.5k–26.4k colours (maker-c: 65–705), 0 semi-alpha everywhere
- `metadata.json` — per-tile material/variant/size/pivot/crop/orientation

Known limits: transition set covers one boundary axis per tile (mirror/flip
as above; corners not included); terrace is the south-corner piece only
(other corners need re-authoring, mirroring gives the symmetric piece);
marble→grass transition edge reads as broken/ruined marble into grass.
Regenerate: `python3 make_tiles_v2.py`.
