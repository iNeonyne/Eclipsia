# PtDesigns small-room proof — 1

Offline numbered proof only. No Unity run, no Unity scene/project files edited,
no downloads, no purchases, no push. Candidate evidence, not final art and not
a user look verdict.

## Files

- `01-ptdesigns-small-room-proof.png` — 1280×720 proof, badge/caption "1".
- `compose_proof_01.py` — reproducible composer (Python PIL). Re-running it
  rewrites only the PNG above.
- `README.md` — this file.

## What the image is

A small 7×5-tile tavern/inn room composed only from PtDesigns sprites:
timber floor, burgundy accent back walls with a closed door (left) and window
(right), foundation front edges, corner pilaster, and Tavern + Inn props
(hearth, bar counter, keg rack, barrel, table/bench/stools with roast,
tankard and candle, rug, bed, bedside table + candle, wardrobe, writing desk,
chair, travel trunk, potted fern, firewood basket, wall lantern).

The only non-PtDesigns element is the Elyra scale reference (existing sprite
`art/ch1-assets/cast_enemies_vfx_ui/cast/char_elyra_body_s.png`, read-only,
trimmed to its alpha bbox and scaled to 150 px tall at 720p). She is a
candidate, not final/locked art. Backdrop gradient, her ground-shadow ellipse,
number badge and caption bar are drawn overlays, not sprites.

## Sources and licence

Local packs under `art/third-party-cc0-2026-12-29/ptdesigns/`:

- `medieval_village_foundations_tiles_v1.0` — floor/wall/door/window/edge tiles
- `medieval_village_village_tavern_sprites_v1.0` — tavern props
- `medieval_village_village_inn_homes_sprites_v1.0` — inn props

Each pack's `LICENSE.txt`: PtDesigns waives copyright/related rights under
CC0 1.0 Universal; use, modify and redistribute, commercially or otherwise,
without required attribution; provided without warranty.
https://creativecommons.org/publicdomain/zero/1.0/legalcode
Credit line in packs: "Designed by PtDesigns, Packaged with AI tools"
(manifests flag `ai_generated: true`, `license: CC0-1.0`).

## Method / crops (verified, not guessed)

- Every piece was cropped from its pack `atlas.png` using the exact
  `atlas_rect` [x, y, w, h] (top-left origin) in that pack's `manifest.json`,
  then asserted pixel-identical to the individual tile/sprite file.
- Separately verified all six local PtDesigns packs: every atlas crop
  (51 foundations tiles + 24×5 prop sprites) is pixel-identical to its
  individual file — 0 mismatches.
- Placement uses the Foundations manifest formula, uniformly scaled S=1.25:
  `screen_x = 560 + 64·S·(u−v)`, `screen_y = 178 + 32·S·(u+v)`,
  tile top-left = `(screen_x − 66·S, screen_y − 130·S)`; tile canvas 132×196,
  origin (66,130), wall height 128 (160 px on screen).
- Props anchor on manifest `pivot_pixels` (bottom-centre), drawn back-to-front
  by u+v, rug first, tabletop items lifted. Prop display widths were chosen by
  eye against the 150 px Elyra reference (pack README warns prop scale is not
  coordinated: small items are generated as large as furniture).
- Scaling is nearest-neighbour at the non-integer 1.25× grid scale.

Used pieces (33 unique, 83 pastes) with atlas rects:

| Pack | File | atlas_rect |
|---|---|---|
| foundations | tiles/floor_timber_clean.png | [0,0,132,196] |
| foundations | tiles/floor_timber_aged.png | [132,0,132,196] |
| foundations | tiles/floor_timber_stained.png | [396,0,132,196] |
| foundations | tiles/floor_timber_cracked.png | [264,0,132,196] |
| foundations | tiles/foundation_edge_u.png | [660,980,132,196] |
| foundations | tiles/foundation_edge_v.png | [264,1176,132,196] |
| foundations | tiles/wall_accent_v.png | [792,588,132,196] |
| foundations | tiles/wall_doorway_v.png | [396,784,132,196] |
| foundations | tiles/wall_accent_u.png | [660,588,132,196] |
| foundations | tiles/wall_window_u.png | [528,784,132,196] |
| foundations | tiles/door_closed_v.png | [0,1176,132,196] |
| foundations | tiles/corner_pilaster.png | [528,1176,132,196] |
| tavern | sprites/24_woven_rug.png | [816,1427,272,204] |
| tavern | sprites/05_stone_hearth.png | [23,280,226,274] |
| tavern | sprites/23_firewood_basket.png | [568,1423,224,211] |
| tavern | sprites/14_wall_lantern.png | [337,857,141,232] |
| tavern | sprites/03_barrel_bar_counter.png | [554,24,252,230] |
| tavern | sprites/01_oak_tavern_table.png | [8,30,256,218] |
| tavern | sprites/02_wooden_bench.png | [296,46,223,185] |
| tavern | sprites/06_round_stool.png | [328,317,159,199] |
| tavern | sprites/04_keg_rack.png | [841,15,221,247] |
| tavern | sprites/21_storage_barrel.png | [44,1409,184,239] |
| tavern | sprites/13_candleholder.png | [57,866,157,214] |
| tavern | sprites/12_roast_platter.png | [829,610,245,169] |
| tavern | sprites/07_ale_tankard.png | [596,322,168,190] |
| inn | sprites/01_wooden_bed.png | [9,14,190,176] |
| inn | sprites/07_bedside_table.png | [456,229,133,157] |
| inn | sprites/02_oak_wardrobe.png | [248,3,130,199] |
| inn | sprites/04_writing_desk.png | [647,17,169,171] |
| inn | sprites/05_dining_chair.png | [41,205,126,205] |
| inn | sprites/14_travel_trunk.png | [225,638,176,159] |
| inn | sprites/24_potted_fern.png | [641,1038,180,179] |
| inn | sprites/12_chamber_candle.png | [669,432,124,161] |

## Honest flaws / fit verdict

- **Camera mismatch (main flaw):** PtDesigns is classic 2:1 isometric diamond
  with full-height dollhouse back walls and no front walls/roof. That is not
  the locked high-angle three-quarter top-down (~50–60° pitch, upright
  characters, elliptical rings, layered cutouts with fade). This proof shows
  what the sprites look like in their native projection; using them in the
  locked camera would need repaint/re-projection, not just placement.
- **Scale tension:** at Elyra = 150 px, wall height is 160 px and the door is
  shorter than she is; furniture reads roughly right only because prop widths
  were hand-tuned. There is no calibrated prop scale in the packs.
- **Mixed viewpoints:** several props (wardrobe, chair, lantern, trunk) are
  near-front-facing while table/bed/bar are isometric; they sit in the room
  but do not share one exact projection.
- **Wall material clash:** doorway/window special walls exist only in cream
  plaster, so they appear as pale patches in the burgundy accent wall.
- **Floor repetition:** every timber tile has a dark outline, so the grid is
  always visible; patterns repeat identically and are not edge-seamless
  (pack README says the same). Aged/stained/cracked variants are subtle.
- **No contact shadows/AO** under props (only Elyra has a drawn ellipse), no
  light falloff from hearth/lantern/candles; static single-frame props, no
  animation, no collision, no autotile rules.
- **Non-integer 1.25× nearest scaling** gives uneven pixel sizes; in motion
  this would shimmer. Integer scale or repaint needed for production.
- Elyra reference is an older candidate sprite, front-facing only; she does
  not prove direction set, rig, or final design.

## Verification

- PNG exists, 1280×720, RGB, 635,721 bytes,
  sha256 `1f206e0f802c0a9641c48d84134e9df78a5ba8176be1e4fd25d3457d870b3c3c`,
  non-blank (88,334 unique colours, luma extrema 0–255).
- Image was visually inspected after composing (backdrop, rug, stool and
  firewood-basket placement fixed over two iterations).
- NOT RUN: Unity import/scene, device/FPS/touch, playtest, user look verdict.
