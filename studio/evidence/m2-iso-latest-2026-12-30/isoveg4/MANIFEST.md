# isoveg4 — candidate only, do not integrate

Maker QC **45/60 = 75.0 AT75 maker-QC only** (veg3 was 44/60).
Look verdict Neonyne's, independent QC owed, beside-real Cainos NOT RUN,
in-engine NOT RUN. No raw Cainos/store PNGs, no spend/push/publish, not sent shared.

## Fixes vs isoveg3
- **Weak six replaced** with stronger isoveg1 variants, no slab, scaled to
  neighbour size, binary alpha, baseline y=184, canvas 192x192:
  bush_04<-bush_d w66 (316->2621 alpha px), bush_09<-herb_bush w62
  (312->2907), crop_07<-cabbage w72, crop_09<-carrot_b w76 (409->3472),
  crop_10<-strawberry w74 (923->3687), tree_bush_09<-stump_tree w70
  (397->3516). Note veg3 crop_07 was already a strong cabbage row; replaced
  per order with single-head cabbage.
- **Edge remnants removed**: thin diagonal line components (h<=7, w>=18)
  + tiny fragments erased per sprite (bush_03 22px, bush_06 18px, etc.,
  edit_stats.json). Wing-tip lines gone; some side tips trimmed with them.
- **Flat/arch bottoms grounded**: tapered dark root/soil fringe (2-4px,
  irregular) added under near-ground bottom contour of bush/crop/tree_bush.
- **Crop saturation muted** HSV x0.62 all crop_* (mean sat e.g. crop_01
  0.59->0.37, crop_08 0.59->0.37, strawberry 0.35->0.22), bush_06 x0.75.
- **Soil contact patch = separate decal**: soil_patch_01/02/03
  (96x40/80x34/112x46 speckle ellipses, dirt colours sampled from crops),
  NOT baked into sprites; place under crop/bush, Y-sort below sprite.
  Shown under crops in in-situ.

## Method (honest, disclosed)
MANUAL/PILLOW EDIT, not image-gen. Script `clean_isoveg4.py` (workspace
root) on isoveg3 + isoveg1 clean sprites. No Pixel Snapper/Unfaker claim.
Soil patches are Pillow speckle decals (procedural, disclosed) — proof/
candidate grade, not final art. Shadows reused veg3 separated ellipse
#39160A alpha77. In-situ = Pillow composite of 12 veg4 sprites + soil
under crops over isolayout8 dense-town day/night, proof only; night
sprites graded x0.5 composite-only, packed sprites ungraded.

## Pack
41 sprites (7 tree, 9 tree_bush, 9 bush, 16 crop) + 41 shadows +
3 soil_patch decals + anchors.json + edit_stats.json +
proof_numbered_1x.png (44: bush 1-9, crop 10-25, tree 26-32,
tree_bush 33-41, soil 42-44) + preview_2x.png + insitu day/night
1280x720 + MANIFEST.md + isoveg4.zip.

## QC breakdown /10
iso perspective 6, Cainos palette/style 7, clean separation/alpha 8,
coverage 9, scale/footprint/anchors 7, proof/usability 8 = 45/60.

## Honest fails
1. Replacements are isoveg1 front-on art: denser, more saturated-green
   and less iso than veg3 neighbours; density/scale family mismatch
   remains (bush_09/cabbage/strawberry read bigger than row mates).
2. crop_07 single blue-grey cabbage head vs crop-row family; hue clash
   vs Cainos muted olive despite saturation mute.
3. Canopy front-leaning, not SE/SW faces (inherited); true iso read
   rests on footprint/shadow/soil, not canopy geometry.
4. Remaining sparse sprites not in order: tree_bush_08 (535px),
   tree_06/07, bush_03 still thin; arch reads reduced by fringe, not gone.
5. Soil patches are procedural speckle ellipses, flat, no iso diamond
   edge; ground contact still approximate per clump.
6. Painterly-soft 1x; no seasonal/sway layers; canopy not separable for
   occlusion; footprint/collision proposals only, scale in-engine NOT RUN.
