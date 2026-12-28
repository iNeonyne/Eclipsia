# Batch10 — orchard tree + stone well (day variant)

Pipeline: media.image_gen (2240x1120, solid magenta #FF00FF, neutral midday upper-left, NOT sunset, no ground/shadow)
-> pixfix `process --chroma-key FF00FF --chroma-tolerance 0.12 --no-quantize --min-confidence 1.0 --overwrite --no-config` (grid snap declined: tree conf 0.62 pitch 5.33, well conf 0.06)
-> combined despill/choke (2x edge choke magenta-ness>40, 2px despill band) -> trim + 8px pad, binary alpha
-> spritefusion-sprite-normals (OpenGL) for `_n`, alpha forced to base; `_e` black RGB with base alpha.
Script: `process_batch10_tree_well.py`. Manifest: `manifest_tree_well.json`. Preview: `preview_day_tree_well.png` (also `preview_day.png`, light+dark).

## west_orchard_tree
- Files: `west_orchard_tree.png`, `west_orchard_tree_day.png` (identical), `west_orchard_tree_n.png`, `west_orchard_tree_e.png`
- Size 1324x1069, opaque 738022 px, alpha [0,255], magenta fringe edge 0 px (was 3117 pre-despill), magenta opaque 45 px (interior apple-highlight pink, not fringe)
- Gnarled twisted trunk/roots, clustered green leaf masses (yellow-green top-left light, blue-green shadow), 12 red apples. Magenta key opposite green worked cleanly.
- Caveat: canopy/trunk read slightly more frontal than true 2:1 dimetric (trees tolerate this; well is strongly dimetric). Candidate, not final — independent QC decides.

## west_well
- Files: `west_well.png`, `west_well_day.png` (identical), `west_well_n.png`, `west_well_e.png`
- Size 844x1052, opaque 575535 px, alpha [0,255], magenta fringe edge 0 px (was 1438), magenta opaque 0 px
- Circular grey stone-block ring with moss, dark water, timber posts, shingle pitched roof, crank axle + rope + banded wooden bucket + side crank handle. Strong 2:1 dimetric read.

## Verification
All 8 PNGs same size per asset, binary alpha, `_n`/`_e` opaque counts match base, emissive max RGB 0.
Preview inspected on light and dark: no magenta fringe, no holes, no ground/shadow baked in.
Raw sources kept in `raw/west_orchard_tree_magenta.png`, `raw/west_well_magenta.png` + `_pixfix_raw.png`.
Note: batch10 is shared by parallel agents; per-asset manifest/preview names above are the authoritative ones for this pair.
