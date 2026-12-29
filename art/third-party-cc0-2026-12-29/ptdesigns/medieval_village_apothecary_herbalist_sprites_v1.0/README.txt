PtDesigns — Apothecary Herbalist v1.0

24 static 2D medieval village pixel-art props. An herbalist cabinet, drying
rack, potions, mortar and pestle and herbs.

Designed by PtDesigns, Packaged with AI tools. Released under CC0 1.0 (see
LICENSE.txt) — free for personal and commercial use, no attribution required.

WHAT THESE ARE (AND ARE NOT)
- Individual transparent PNG props (RGBA), mixed sizes (126–278 px wide,
  167–336 px tall).
- Painted pixel-art style with soft, anti-aliased edges and an
  isometric-inspired viewpoint.
- Not a tile set or grid-aligned, and not animated (single frame per prop).
- Every prop was generated at roughly the same pixel size, so relative scale
  is not coordinated: small items are as large as furniture. Scale individual
  props down in-engine (the furnished example does this).

CONTENTS
- sprites/ — 24 trimmed PNGs, 8 px transparent padding on every side, named
  NN_name.png.
- atlas.png — all sprites in one sheet (1112×2016).
- manifest.json — per sprite: file, size, suggested pivot, atlas_rect [x, y,
  w, h] (top-left origin), sha256.
- asset_index.csv — same data as a spreadsheet.
- previews/ — labelled contact sheets on dark and light backgrounds (1x and 2x
  nearest-neighbour).
- Example renders of these props placed in rooms built from the separate free
  Medieval Village Foundations tile pack (the floor/wall tiles are not
  included here):
- examples/04_apothecary_herbalist_furnished.png
- examples/04_apothecary_herbalist_furnished_2x.png
- source/source_sheet.png — the original generated sheet the sprites were cut
  from (alpha-cleaned).
- LICENSE.txt, README.txt.

SPRITES
  No.  name                     size (px)
  01   herbalist_cabinet        198×336
  02   oak_preparation_table    278×271
  03   potion_shelf             203×304
  04   herb_drying_rack         195×279
  05   mortar_and_pestle        175×196
  06   glass_retort             193×221
  07   copper_still             229×256
  08   medicine_bottle_cluster  190×195
  09   root_basket              212×205
  10   mushroom_tray            243×167
  11   ceramic_ingredient_jars  196×178
  12   herbal_ledger            226×183
  13   balance_scale            216×222
  14   small_brazier            180×193
  15   pestle_bowl              188×192
  16   honey_pot                180×211
  17   dried_flower_vase        173×228
  18   botanical_frame          173×219
  19   herb_planter             219×201
  20   ingredient_chest         213×236
  21   rolling_stool            166×200
  22   linen_bandage_basket     214×190
  23   crystal_specimen         173×185
  24   brass_lantern            126×214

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
- 17 dried_flower_vase: soft semi-transparent petals.
- 13 balance_scale: thin chains, soft edges.
- 06 glass_retort and 07 copper_still repeat the Arcane Laboratory pieces.
- 12 herbal_ledger and 18 botanical_frame: pseudo-writing, no readable text.
- Softest edges after cleanup (share of visible pixels that stay
  semi-transparent): 13 balance_scale (42%), 17 dried_flower_vase (26%), 04
  herb_drying_rack (25%), 06 glass_retort (25%).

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

APOTHECARY HERBALIST (24 PROPS)
An herbalist cabinet, drying rack, potions, mortar and pestle and herbs.
Includes: herbalist cabinet, oak preparation table, potion shelf, herb drying
rack, mortar and pestle, glass retort, copper still, medicine bottle cluster,
root basket, mushroom tray, ceramic ingredient jars, herbal ledger, balance
scale, small brazier, pestle bowl, honey pot, dried flower vase, botanical
frame, herb planter, ingredient chest, rolling stool, linen bandage basket,
crystal specimen, brass lantern.
Notes: 17 dried_flower_vase: soft semi-transparent petals. 13 balance_scale:
thin chains, soft edges. 06 glass_retort and 07 copper_still repeat the Arcane
Laboratory pieces. 12 herbal_ledger and 18 botanical_frame: pseudo-writing, no
readable text.
Download: medieval_village_apothecary_herbalist_sprites_v1.0.zip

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
