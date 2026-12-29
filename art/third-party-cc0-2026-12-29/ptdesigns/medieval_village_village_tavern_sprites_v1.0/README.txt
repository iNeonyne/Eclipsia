PtDesigns — Village Tavern v1.0

24 static 2D medieval village pixel-art props. Tavern tables, a barrel bar,
hearth, tankards, stew pots, a lute and a dartboard.

Designed by PtDesigns, Packaged with AI tools. Released under CC0 1.0 (see
LICENSE.txt) — free for personal and commercial use, no attribution required.

WHAT THESE ARE (AND ARE NOT)
- Individual transparent PNG props (RGBA), mixed sizes (141–272 px wide,
  146–278 px tall).
- Painted pixel-art style with soft, anti-aliased edges and an
  isometric-inspired viewpoint.
- Not a tile set or grid-aligned, and not animated (single frame per prop).
- Every prop was generated at roughly the same pixel size, so relative scale
  is not coordinated: small items are as large as furniture. Scale individual
  props down in-engine (the furnished example does this).

CONTENTS
- sprites/ — 24 trimmed PNGs, 8 px transparent padding on every side, named
  NN_name.png.
- atlas.png — all sprites in one sheet (1088×1668).
- manifest.json — per sprite: file, size, suggested pivot, atlas_rect [x, y,
  w, h] (top-left origin), sha256.
- asset_index.csv — same data as a spreadsheet.
- previews/ — labelled contact sheets on dark and light backgrounds (1x and 2x
  nearest-neighbour).
- Example renders of these props placed in rooms built from the separate free
  Medieval Village Foundations tile pack (the floor/wall tiles are not
  included here):
- examples/01_village_tavern_furnished.png
- examples/01_village_tavern_furnished_2x.png
- source/source_sheet.png — the original generated sheet the sprites were cut
  from (alpha-cleaned).
- LICENSE.txt, README.txt.

SPRITES
  No.  name                size (px)
  01   oak_tavern_table    256×218
  02   wooden_bench        223×185
  03   barrel_bar_counter  252×230
  04   keg_rack            221×247
  05   stone_hearth        226×274
  06   round_stool         159×199
  07   ale_tankard         168×190
  08   ceramic_jug         154×204
  09   stew_pot            220×182
  10   bread_board         241×158
  11   cheese_wheel        203×159
  12   roast_platter       245×169
  13   candleholder        157×214
  14   wall_lantern        141×232
  15   lute                189×235
  16   dartboard           200×217
  17   coin_bowl           195×146
  18   dice_cup            190×180
  19   cloak_rack          190×251
  20   tavern_signboard    185×255
  21   storage_barrel      184×239
  22   broom               185×278
  23   firewood_basket     224×211
  24   woven_rug           272×204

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
- 16 dartboard: generic, fine.
- 20 tavern_signboard: tankard icon only, no text.
- 21 storage_barrel: barrels repeat across bundles.
- 07 ale_tankard, 18 dice_cup: tiny items at furniture size.
- Softest edges after cleanup (share of visible pixels that stay
  semi-transparent): 22 broom (22%), 13 candleholder (21%), 06 round_stool
  (18%), 02 wooden_bench (18%).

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

VILLAGE TAVERN (24 PROPS)
Tavern tables, a barrel bar, hearth, tankards, stew pots, a lute and a
dartboard.
Includes: oak tavern table, wooden bench, barrel bar counter, keg rack, stone
hearth, round stool, ale tankard, ceramic jug, stew pot, bread board, cheese
wheel, roast platter, candleholder, wall lantern, lute, dartboard, coin bowl,
dice cup, cloak rack, tavern signboard, storage barrel, broom, firewood
basket, woven rug.
Notes: 16 dartboard: generic, fine. 20 tavern_signboard: tankard icon only, no
text. 21 storage_barrel: barrels repeat across bundles. 07 ale_tankard, 18
dice_cup: tiny items at furniture size.
Download: medieval_village_village_tavern_sprites_v1.0.zip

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
