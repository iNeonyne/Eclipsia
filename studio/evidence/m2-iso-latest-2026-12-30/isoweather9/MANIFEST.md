# isoweather9 - candidate only, do not integrate
Look verdict Neonyne's. Independent QC owed. Beside-real Cainos NOT RUN. In-engine NOT RUN.
No raw Cainos/store PNGs, no spend/push/publish/integration. Not sent shared.

## Method (honest construction)
Built from isoweather8 candidate sprites with Pillow construction/cleanup only; no new
hand-drawn art, no image-gen, no Pixel Snapper/Unfaker claim.
- Rain/snow loops REBUILT per-drop (weather8 loop was whole-cluster translation and is
  superseded, not reused): individual streak/flake bitmaps extracted as connected
  components from weather8 rain_2/rain_4 (36 streaks) and snow_5/snow_2
  (41 flakes), placed on a 128x128 tile (stratified jitter, seeded),
  each drop with its own velocity tier and alpha tier, snow with per-flake sinusoidal
  sway (+-3px, period = loop). Positions computed per frame and drawn with torus wrap
  copies (+-128px), so drops crossing an edge continue on the opposite edge.
  Velocities are quantised so 8 frames return every drop to its start exactly.
- Fog: weather8 fog_1..12 sheared (affine, bilinear - graded alpha) so the principal
  axis lands on a dimetric ground axis (NE -26.565deg odd, SE +26.565deg even, slope
  -+1/2), warm-tinted (R x1.03, B x0.94), flat alpha feathered (gaussian r2.2, max ~120). Renamed fog_iso_ne_*/fog_iso_se_*.
- Warm puddle/glow kept from weather8; rain/splash/snow clusters and sheen kept.
  Magenta fringe despilled on kept sprites: 168 px neutralised.

## Loop / seam measurement (loop_stats.json)
- Rain: 48 drops, velocities {'(-16, 32)': 28, '(-32, 32)': 10, '(-16, 16)': 10} px/frame;
  loop closure frame8 vs frame0 abs diff = 0 (exact);
  seam step X 11.977 vs internal 15.538
  (ratio 0.771), Y 9.554 vs
  9.072 (ratio 1.053);
  avg 6.8 drops crossing an edge/frame (wrap exercised).
- Snow: 56 flakes, velocities {'(0, 16)': 28, '(16, 16)': 14, '(-16, 16)': 14} px/frame + sway;
  loop closure abs diff = 0 (exact);
  seam X 7.052 vs internal 7.009
  (ratio 1.006), Y 4.052 vs
  6.517 (ratio 0.622);
  avg 2.5 flakes crossing an edge/frame.
  Seam ratio ~1 means the tile boundary step is no larger than an average internal
  adjacent-pixel step (sparse drops make both small); wrap copies make tiling exact.
- Fog axis: mean deviation from nearest iso axis 15.2deg before ->
  1.7deg after shear (per-sprite angles in loop_stats.json).

## Pack
43 kept overlays (rain6 splash8 snow5 glow4 puddle12 sheen8, 192x144) +
12 fog_iso + rain/snow loop tile frames x8 each (128x128) + rain_loop.gif
(80ms, tiled 3x2 proof) + snow_loop.gif (140ms, tiled 3x2) + tile_proof_2x2 x2 +
proof_numbered_1x.png (71 items) + preview_2x.png + insitu day (rain+fog+
puddle/splash) / night (snow+glow+fog) 1280x720 on isolayout8 town (separate proof
composites, not one weather state) + loop_stats.json + MANIFEST.md + isoweather9.zip.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only (independent QC owed)
variety 9, palette/warm 8, iso/diagonal 8, loop/tileable 8, pack/proof 8, Cainos exact 5.
Improves weather8 (45/60): loops now registered per-drop with exact closure and
measured seam (not sliding cluster), fog on iso axes and warmed, magenta fringe removed.

## Honest fails
- Loop motion is constructed placement of extracted source drops, not source-animated
  frames; velocity quantisation (multiples of 16px/frame) makes rain tiers coarse and
  the fastest tier may read jumpy at 80ms - in-engine timing NOT RUN.
- Stratified placement can read faintly regular when tiled over a full screen;
  drop shapes repeat from a small extracted set (36 rain / 41 snow bitmaps).
- Fog shear is a transform of painterly wisps: bilinear softening, still grey-leaning,
  SE-axis variants cross NE wind direction if mixed; blend/readability NOT RUN.
- Kept weather8 fails stand: splash/rain pale, sheen/puddle distinction weak, sizes
  vary between merged sources, glow radial alpha is weather8 cleanup construction.
- Cainos exact palette NOT proven beside-real; overlay blend in-engine NOT RUN.
