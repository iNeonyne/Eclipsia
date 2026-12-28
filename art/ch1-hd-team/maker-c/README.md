# Eclipsia Ch1 HD iso ground tiles — maker C (tiles)

Concept-first from approved ch1-final-10-v2 tree/shrine style
(`concepts/` sheet: grass / cracked stone road / marble plaza / dirt /
corruption / terrace+stairs), then crafted as seamless production diamonds.

## Tiles (`tiles/`, transparent PNG)
Ground diamonds **256×128 (2:1 dimetric)**, pivot = diamond centre (128,64):
- `tile_grass_a/b` — green grass, tufts, sparse white wildflowers, pebbles
- `tile_stone_road_a/b` — warm cracked flagstone slabs, moss in joints, chips
- `tile_marble_plaza_a` (gold inlay motif) / `_b` (plain) — white sanctuary
  marble, sparse veins; motif + corner quarters form a pattern on repeat
- `tile_dirt_a/b` — brown dirt, pebbles, dry tufts
- `tile_corruption_a/b` — black-purple cracked earth, glowing purple pool,
  veins, small crystal shard clusters (purple only, no blue)

Terrace **256×240**, pivot = top-diamond centre (128,64), south-corner pieces:
- `tile_terrace_cliff` — grass top, warm stone strata cliff faces (SW darker,
  SE lighter), cracks, hanging moss
- `tile_terrace_stairs` — same cliff + marble landing and 8-step front flight
  with gold stringers/inlay descending south

Variants: mix a/b by deterministic cell hash (suggested 70/30) to break
repetition. Terrace pieces mirror horizontally; other corners need re-authoring.

## Seamless method
Base painted in toroidal iso-UV space (period = one tile step) and
screen-space decals (blades/flowers/pebbles/shards) redrawn at all neighbour
offsets clipped to the diamond — opposite edges match by construction.
Verified visually in `preview_repeat_3x3_dark.png` (3×3 per material, no
seam lines, no edge rim doubling).

## Previews
- `preview_repeat_3x3_dark.png` — 3×3 repeat, all 5 ground materials
- `preview_all_dark.png` / `preview_all_light.png` — all 12 tiles
- `preview_mixed_dark.png` / `preview_mixed_light.png` — mixed mini-map +
  terrace pieces

## Notes
- Light above/front-left; canon palette only (warm stone, white marble+gold,
  green grass, purple corruption). No characters, no placeholder.
- Import: nearest-neighbour, integer scale only. HD 256-wide; at PPU 48 this
  is a 5.33u tile, or downscale ×0.5 nearest to 128×64 if the grid wants it.
- `metadata.json` has per-tile material/role/size/walkable/height band.
- Regenerate: `python3 make_tiles.py` (seeded, deterministic). No Unity edits.
