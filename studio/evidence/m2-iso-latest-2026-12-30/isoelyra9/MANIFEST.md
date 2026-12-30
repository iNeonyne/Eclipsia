# isoelyra9 — Elyra seam/cloak/sway polish candidate

Candidate only. Look/identity verdict Neonyne's. Independent QC owed.
Beside-real Cainos NOT RUN. In-engine/device NOT RUN.
No raw Cainos/store PNGs. No spend/publish/push/integration. Not sent shared by maker.

## Method (honest)
MANUAL/PILLOW EDIT (clean_isoelyra9.py), not image-gen, no Pixel Snapper/Unfaker.
Base isoelyra8 sprites (= isoelyra7 manual leg-swap construction, seams disclosed there).
- NE/NW opposite separation: whole lower body (cloak hem + legs, y>=40, taper to
  full at y>=52) sheared 2px — stride_a away from facing side, stride_opp toward it.
  Cloak-hem overlap was dominating the y>=44 IoU; leg-only shift made it worse, rejected.
- Cloak mute: teal pixels (g>r+8, b>r+5, sat>0.15) HSV saturation x0.62, value x1.03.
- Seam polish: isolated <=2px components removed, enclosed holes <=3px nearest-filled
  (edit_stats.json), palette quantized to <=56 colours/sprite (median cut).
- Sway frame NEW per dir: pass + hair/cloak subset shifted 2px trailing opposite
  facing, tapered by height, gaps nearest-filled. GIF cycle now
  stride_a -> pass -> stride_opp -> sway (160ms).
Town base isolayout8 insitu day/night (candidate composite, its fails stand).
Night Elyra composite-only grade; packed sprites ungraded. Shadows reused #39160A alpha77.
Canvas 96x68, baseline y=60, sprites 48-49px.

## Contents
16 sprites (se/sw/ne/nw x stride_a/pass/stride_opp/sway) + 16 shadows + 4 walk GIFs +
proof_numbered_1x (16) + preview_2x + insitu day/night 1280x720 + plaza crops 2x +
anchors/metrics/edit_stats/placements.

## Measured (metrics.json)
Leg alpha IoU y>=44 a-vs-opp before -> after: SE 0.066->0.066,
SW 0.072->0.072,
NE 0.44->0.332,
NW 0.409->0.295.
y>=48: NE 0.241->0.136, NW 0.19->0.083.
Cloak mean saturation stride_a before -> after: SE 0.416->0.284,
SW 0.401->0.296, NE 0.443->0.291,
NW 0.464->0.296.
Hair/cloak centroid x pass -> sway: SE 41.77->40.71,
SW 52.36->52.93,
NE 49.24->48.04,
NW 45.3->46.4.

## QC 77/100 — ABOVE QC75 (maker only, candidate)
identity 12/15, facing 10/15, opposite 13/20, passing/cycle/sway 11/15,
scale/registration 9/10, Cainos style 8/15, pack/proof 9/10, blade/cape 5/10.
Pass: 48px identity readable dense town day+night, NE/NW opposite measurably
separated, cloak muted toward town, sway frame in cycle, seams/quantize cleaned.
Fail / caveats:
- NE/NW opp still mirrored leg layer + shear construction, not redrawn; cloak hem
  sheared with legs, hip joins approximate at zoom; pixel-artist polish owed.
- Sway is subset-shift construction, subtle (centroid ~1px), hair/cloak only,
  free arm/blade static; cycle coherence NOT proven in-engine.
- Side/back three-quarter, true top-down iso diagonal NOT proven.
- Cloak still teal hero accent vs muted Cainos; beside-real NOT RUN.
- Quantize may band hair gradient at zoom. Town composite, not engine scene;
  collision/Y-sort/occlusion proposals only.
