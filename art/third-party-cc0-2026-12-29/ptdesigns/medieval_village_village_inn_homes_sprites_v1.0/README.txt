PtDesigns — Village Inn Homes v1.0

24 static 2D medieval village pixel-art props. A wooden bed, wardrobe,
washstand, writing desk, chests and a spinning wheel.

Designed by PtDesigns, Packaged with AI tools. Released under CC0 1.0 (see
LICENSE.txt) — free for personal and commercial use, no attribution required.

WHAT THESE ARE (AND ARE NOT)
- Individual transparent PNG props (RGBA), mixed sizes (117–209 px wide,
  114–205 px tall).
- Painted pixel-art style with soft, anti-aliased edges and an
  isometric-inspired viewpoint.
- Not a tile set or grid-aligned, and not animated (single frame per prop).
- Every prop was generated at roughly the same pixel size, so relative scale
  is not coordinated: small items are as large as furniture. Scale individual
  props down in-engine (the furnished example does this).

CONTENTS
- sprites/ — 24 trimmed PNGs, 8 px transparent padding on every side, named
  NN_name.png.
- atlas.png — all sprites in one sheet (836×1230).
- manifest.json — per sprite: file, size, suggested pivot, atlas_rect [x, y,
  w, h] (top-left origin), sha256.
- asset_index.csv — same data as a spreadsheet.
- previews/ — labelled contact sheets on dark and light backgrounds (1x and 2x
  nearest-neighbour).
- Example renders of these props placed in rooms built from the separate free
  Medieval Village Foundations tile pack (the floor/wall tiles are not
  included here):
- examples/05_village_inn_homes_furnished.png
- examples/05_village_inn_homes_furnished_2x.png
- source/source_sheet.png — the original generated sheet the sprites were cut
  from (alpha-cleaned).
- LICENSE.txt, README.txt.

SPRITES
  No.  name                 size (px)
  01   wooden_bed           190×176
  02   oak_wardrobe         130×199
  03   washstand            152×169
  04   writing_desk         169×171
  05   dining_chair         126×205
  06   linen_chest          164×152
  07   bedside_table        133×157
  08   ceramic_washbasin    155×114
  09   copper_bed_warmer    145×120
  10   patchwork_blanket    187×140
  11   straw_mattress_roll  172×128
  12   chamber_candle       124×161
  13   wall_mirror          122×201
  14   travel_trunk         176×159
  15   hanging_coat_rack    162×189
  16   boot_pair            136×132
  17   wool_cushion         189×134
  18   woven_floor_mat      209×128
  19   ceramic_water_jug    117×140
  20   laundry_basket       164×143
  21   spinning_wheel       170×196
  22   book_stack           169×144
  23   bedside_clock        143×164
  24   potted_fern          180×179

USING IN GODOT 4
Tested in Godot 4.7.2 (Compatibility renderer): all 24 sprites import, match
their atlas regions pixel-for-pixel and display correctly.
- Set Project Settings → Rendering → Textures → Default Texture Filter =
  Nearest (or set the filter per Sprite2D) to keep edges crisp.
- Leave mipmaps off for 2D use.
- For a bottom-centre anchor, set the Sprite2D centered = false and offset =
  -pivot_pixels.
- To use the atlas, create an AtlasTexture from atlas.png with region =
  Rect2(atlas_rect).

PIVOTS
pivot_pixels is a suggested bottom-centre point (width/2, height−8), not a
measured ground-contact point. Wall decor, rugs and items placed on tables
need manual adjustment.

KNOWN LIMITATIONS
- Every prop was generated at roughly the same pixel size, so relative scale
  is not coordinated: small items are as large as furniture. Scale individual
  props down in-engine (the furnished example does this).
- 21 spinning_wheel: thin spokes, many semi-transparent pixels.
- 03 washstand and 08 ceramic_washbasin: similar.
- 23 bedside_clock: clock face only.
- 13 wall_mirror: plain reflection.
- Softest edges after cleanup (share of visible pixels that stay
  semi-transparent): 21 spinning_wheel (31%), 12 chamber_candle (30%), 24
  potted_fern (23%), 09 copper_bed_warmer (19%).

QC APPLIED FOR V1.0
- Opaque areas made fully opaque: body pixels stored at alpha 224–254 (faintly
  see-through) were snapped to 255. Edge anti-aliasing is kept.
- Invisible alpha haze (alpha 1–8) removed around every sprite; hidden RGB
  under fully transparent pixels zeroed (prevents halos when filtering).
- Tiny detached specks removed where found; every sprite re-trimmed with 8 px
  padding and the atlas rebuilt.
- Verified: every PNG opens, RGBA, consistent 8 px padding, no clipping, no
  duplicate sprites, manifest/CSV sizes and atlas rects match the sprites
  pixel-for-pixel.
- The bundled custom permission text was replaced with CC0 1.0.

PtDesigns


NOTES AND DETAILS FROM THE STORE PAGE

VILLAGE INN HOMES (24 PROPS)
A wooden bed, wardrobe, washstand, writing desk, chests and a spinning wheel.
Includes: wooden bed, oak wardrobe, washstand, writing desk, dining chair,
linen chest, bedside table, ceramic washbasin, copper bed warmer, patchwork
blanket, straw mattress roll, chamber candle, wall mirror, travel trunk,
hanging coat rack, boot pair, wool cushion, woven floor mat, ceramic water
jug, laundry basket, spinning wheel, book stack, bedside clock, potted fern.
Notes: 21 spinning_wheel: thin spokes, many semi-transparent pixels. 03
washstand and 08 ceramic_washbasin: similar. 23 bedside_clock: clock face
only. 13 wall_mirror: plain reflection.
Download: medieval_village_village_inn_homes_sprites_v1.0.zip

ABOUT THE MEDIEVAL VILLAGE SET
A complete free medieval village set for 2D games: five themed prop packs of
24 sprites each, plus a Foundations pack of 51 isometric floor, wall, door,
window, fence and edge tiles on a 128x64 grid. Everything is released under
CC0.
Each pack is a separate download on the PtDesigns itch.io page, so grab only
what you need. There is no all-in-one zip.

WHAT'S IN EVERY ZIP (WHOLE SET)
- Individual transparent PNGs (sprites/ or tiles/)
- atlas.png: every asset in one sheet
- manifest.json: size, pivot / anchor, atlas_rect and sha256 for each asset
- asset_index.csv: the same data as a spreadsheet
- Contact sheets on dark and light backgrounds (1x and 2x)
- Furnished example renders
- README.txt with Godot 4 import notes (Nearest filter, pivots, AtlasTexture
  regions) and LICENSE.txt

KNOWN LIMITATIONS (WHOLE SET)
- Every prop was generated at roughly the same pixel size, so relative scale
  is not coordinated: small items (cups, tools, animals) are as large as
  furniture. Scale props individually in your engine; the furnished examples
  do this.
- Props are a painted pixel-art style with soft, anti-aliased edges and an
  isometric-inspired viewpoint. They are static (one frame each), not
  animated, and not grid-aligned.
- Foundations floor tiles have a thin dark outline, so the grid stays visible.
  Material patterns are not edge-seamless and there are no autotile rules.
  Floor variants are subtle, and special walls only come in the primary wall
  material.
- Prop scales in the example scenes were chosen by eye; the props are not
  calibrated to the tile grid.
- Some items repeat in spirit across packs (barrels, baskets, wall clocks,
  blank signs). Signs and screens are intentionally blank, with no readable
  text.

LICENSE
CC0 1.0 (public domain): use in personal and commercial projects, modify
freely, no attribution required (credit is appreciated but optional).

AI DISCLOSURE
Designed by PtDesigns, Packaged with AI tools.
