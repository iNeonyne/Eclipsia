# Elyra MC pixelated-texture test — 2026-12-29 (candidate, NOT final)

User: "Change the texures to pixelted" (on MC textured test front/back).
Source: `art/elyra-mc-textured-test-2026-12-29/elyra_mc_textured_test.blend`
(merged-fix3 candidate, 190 parts / 117,132 polys, no weapons).
Nothing integrated/pushed. Gate 1A 0/18, strictly-final art 0,
user look verdict owed.

## What changed
- Photo fabric/leather textures replaced with generated pixel-palette
  tiles (`pixel_textures/px_*.png`, 13 tiles, 16x16 / hair 32x32,
  deterministic, no external assets): weave-checker fabric, blotch
  leather, strand-column hair, dither skin, sparkle gold, plate dark
  metal, radial-glow blue cores / crimson iris.
- All 13 materials sampled nearest-neighbour (`Closest`) in Blender,
  normal maps removed, roughness up / metallic down for flat pixel read.
- Renders pixel-snapped for sprite presentation: front/back on a
  192x288 pixel grid, 8-direction cells on a 160x160 grid
  (transparent sheet cells 128x128 in 512px cells), palette-quantised
  (128 colours), hard alpha edge. Raw full-res pixel-texture renders
  kept as `*_raw.png`.
- Colour locks unchanged: white bob, crimson iris, black gown,
  purple scarf + lining ONLY, minimal gold, 3 blue spine cores back
  only, black gloves gold trim, no centre panel, no floating
  crystals, no weapons.

## Files
- `elyra_pixel_front_back_numbered.png` (1 front / 2 back)
- `elyra_pixel_sprite_8dir_numbered.png` (1 S .. 8 SE, static pose,
  40-degree elevation)
- `elyra_pixel_sprite_8dir_sheet_transparent.png` (4096x512)
- `hd2d_pixel_town_fit_gamesize_1280x720.png` (SE sprite 210px on M2
  town plaza screenshot, mock composite, not in-engine)
- `elyra_mc_pixel_textured_test.blend` / `.glb` (pixel textures embedded)
- `make_pixel_textures.py`, `build_pixel_test.py`, `post_pixel_sheets.py`

## Honest flaws (FAIL, candidate only)
- Pixelation hides some flaws and creates others: face/eyes/mouth
  nearly lost at pixel size, halo segmented detail gone, gold trim
  becomes stray sparkle pixels.
- Scarf still reads as a huge purple cloak merging with lining;
  skirt panels hidden; waist/hip skin patches read as holes.
- Spine cores read pale lavender-white, not strong blue, at pixel size;
  crimson eyes barely read. Checker weave can read as pyjama/blanket pattern up close;
  cube-projection UV seams/stretch unchanged, texel size varies
  per part (test UV, not production).
- Not 1-to-1 concept: fringe jagged, chin pointed, bodice vest-like,
  claw fingers — pixel style does not fix the mesh.
- No rig/animation: static pose 8 directions only, no idle/run/
  dash/attack, no fluid movement proof.
- Town fit: dark pixel sprite on grey unfinished town, buildings
  need toon/painterly material; mock composite, no sorting/occlusion.
NOT RUN: user look verdict, rig/cloth, engine import, device/FPS/
touch, animation.
