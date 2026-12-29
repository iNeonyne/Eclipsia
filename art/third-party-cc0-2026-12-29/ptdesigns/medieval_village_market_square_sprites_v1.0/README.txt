PtDesigns — Market Square v1.0

24 static 2D medieval village pixel-art props. A market stall, produce cart,
baskets, cloth racks, pottery and a fountain.

Designed by PtDesigns, Packaged with AI tools. Released under CC0 1.0 (see
LICENSE.txt) — free for personal and commercial use, no attribution required.

WHAT THESE ARE (AND ARE NOT)
- Individual transparent PNG props (RGBA), mixed sizes (165–257 px wide,
  166–274 px tall).
- Painted pixel-art style with soft, anti-aliased edges and an
  isometric-inspired viewpoint.
- Not a tile set or grid-aligned, and not animated (single frame per prop).
- Every prop was generated at roughly the same pixel size, so relative scale
  is not coordinated: small items are as large as furniture. Scale individual
  props down in-engine (the furnished example does this).

CONTENTS
- sprites/ — 24 trimmed PNGs, 8 px transparent padding on every side, named
  NN_name.png.
- atlas.png — all sprites in one sheet (1028×1644).
- manifest.json — per sprite: file, size, suggested pivot, atlas_rect [x, y,
  w, h] (top-left origin), sha256.
- asset_index.csv — same data as a spreadsheet.
- previews/ — labelled contact sheets on dark and light backgrounds (1x and 2x
  nearest-neighbour).
- Example renders of these props placed in rooms built from the separate free
  Medieval Village Foundations tile pack (the floor/wall tiles are not
  included here):
- examples/03_market_square_furnished.png
- examples/03_market_square_furnished_2x.png
- source/source_sheet.png — the original generated sheet the sprites were cut
  from (alpha-cleaned).
- LICENSE.txt, README.txt.

SPRITES
  No.  name                     size (px)
  01   canvas_market_stall      229×274
  02   produce_cart             236×210
  03   merchant_counter         239×209
  04   weighing_scale           180×242
  05   apple_basket             175×177
  06   cabbage_crate            224×200
  07   turnip_sack              194×205
  08   bread_basket             204×180
  09   cloth_bolt_rack          211×234
  10   pottery_shelf            199×231
  11   fish_basket              215×176
  12   cheese_basket            202×175
  13   coin_strongbox           211×195
  14   wooden_signpost          171×239
  15   striped_awning_on_frame  257×255
  16   basket_stack             185×210
  17   flower_bucket            189×226
  18   spice_jars               204×186
  19   rope_coil                203×166
  20   rain_barrel              169×233
  21   merchant_stool           165×178
  22   wicker_hamper            200×196
  23   folded_market_tent       248×179
  24   stone_fountain           222×230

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
- 05 apple_basket, 12 cheese_basket, 16 basket_stack, 22 wicker_hamper: many
  similar baskets.
- 24 stone_fountain: scaled like a small prop.
- 14 wooden_signpost: blank.
- Softest edges after cleanup (share of visible pixels that stay
  semi-transparent): 04 weighing_scale (37%), 15 striped_awning_on_frame
  (18%), 14 wooden_signpost (17%), 21 merchant_stool (17%).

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

MARKET SQUARE (24 PROPS)
A market stall, produce cart, baskets, cloth racks, pottery and a fountain.
Includes: canvas market stall, produce cart, merchant counter, weighing scale,
apple basket, cabbage crate, turnip sack, bread basket, cloth bolt rack,
pottery shelf, fish basket, cheese basket, coin strongbox, wooden signpost,
striped awning on frame, basket stack, flower bucket, spice jars, rope coil,
rain barrel, merchant stool, wicker hamper, folded market tent, stone
fountain.
Notes: 05 apple_basket, 12 cheese_basket, 16 basket_stack, 22 wicker_hamper:
many similar baskets. 24 stone_fountain: scaled like a small prop. 14
wooden_signpost: blank.
Download: medieval_village_market_square_sprites_v1.0.zip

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
