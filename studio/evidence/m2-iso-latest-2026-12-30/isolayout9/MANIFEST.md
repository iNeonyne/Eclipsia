# isolayout9 — candidate only, do not integrate

Maker QC **21/28 = 75.0 AT75 maker-QC only**. Look verdict Neonyne's, independent QC owed,
beside-real Cainos NOT RUN, in-engine NOT RUN. No raw Cainos/store PNGs, no spend/push/publish,
not sent shared.

## Changes vs isolayout8
- **Ground = real isotiles3 autotile**: 311 diamond tiles 128x64 placed with phase rule
  (phase=(col%2,row%2), vertex bits NESW), vertex-material map: river W water, cobble
  plaza+bent lanes, dirt fields SE/orchard E, grass2 patches, grass. 128 transition tiles,
  7 triple-junction fallback (majority full), full counts grass82/dirt3/grass2 17/water46/
  cobble28 (slots.json counts.ground_tiles). Unsupported dirt/cobble-water and grass2-x
  adjacencies buffered to grass so grass-water sandy bank / grass transitions read.
  Dense isodecals4 overlay x300 off-grid hides grid. Period textures copied in-pack.
- **Veg = isoveg4 no-slab** x31 (trees scaled 0.82, tree_bush 0.74, crops 0.92, bush 0.68 —
  veg4 sprites shorter after slab removal, scaled up to compensate), soil_patch decals
  separate under crops (not baked).
- **People = isotowns8** x14 at 1x (46-48px, SW/NW opposite diagonal, farmer hoe),
  brightened x1.3 composite only.
- **Alba's Hearth identity**: separate sign sprite `alba_sign.png` at inn front, board text
  "ALBA'S HEARTH" readable at 1x in insitu (proof zone 4 label overlaps it), slot alba_sign
  with board/post/lantern/door anchors. Procedural Pillow board+text, disclosed — candidate/
  proof grade, not hand-pixel final art.
- Kept: terrace plateau+retaining face+stairs+waterfall, continuous moving water
  (8-frame offset loop water_moving_1280x720.gif + water_frame_01..08 + isowater2 flow
  assets), ford stepping stones, bridge, dock, 11 houses, 28 props, 92 slots + greybox,
  day+night still-light, numbered proof 14 zones, preview 2x NW crop. Sprites copied in-pack.

## Method
Pillow composite of existing candidate sprites only (script clean_isolayout9.py, fork of
clean_isolayout8.py). No new image-gen/hand-pixel art except disclosed procedural sign board
and soil decals (from veg4). Mirrored house variants disclosed in slots.

## QC passes (21)
Dense Watabou; 11 houses clustered; bent lanes; cobble plaza/market+well; stalls/carts/
crates/barrels; grey shingle; continuous water no diamond grid read; no floating slabs;
moving water loop; bent bank + foam; bridge W; ford stepping stones; dock SW;
48px towns8 people; sliceable slots+greybox; day+night still light;
terrace height plateau+retaining+stairs+waterfall; anchors reserved; self-contained pack;
tiles3 seamless autotile ground; Alba sign readable + veg no-slab. (21 counted.)

## Honest fails (7)
1. Cainos exact not met — richer/painterly-soft, cobble lanes dark/blotchy, dirt field SE
   barely reads (only 3 full dirt tiles, mostly transitions), grass/dirt close in value.
2. Water flat teal, mirror-texture patch visible W; motion is texture scroll over tiles3
   water, waterfall static baked foam; in-engine loop NOT RUN.
3. Terrace retaining face still reads partly as ruined wall with gaps; plateau barely
   distinct; elevation/Y-sort across face proposal only.
4. Alba sign procedural/oversized vs inn, modern text rendering — identity readable but
   not final art; baked house sign/lantern/forge/horse separation still owed.
5. People 48px but still dark/small vs houses (door ~65px); readability improved only by
   composite brighten, in-engine NOT RUN.
6. Veg4 trees/crops read small/sparse at layout scale despite scale-up; woodland/orchard/
   crop density weaker than layout8 veg2; soil patches flat ellipses.
7. Collision/Y-sort proposal only; vertex-material ground semantics engine must adopt/
   convert; 7 triple-junction fallback tiles; mirrored houses repeat.
