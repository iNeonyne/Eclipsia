# Elyra MC textured fast test — 2026-12-29 (candidate, NOT final)

User override: "For the mc do it" — download textures, finish model fast to test.
Source model: merged-fix3 candidate (190 parts / 117,132 polys, no weapons).
Nothing integrated/pushed. Gate 1A 0/18, strictly-final art 0, user verdict owed.

## Textures downloaded (free CC0)
- ambientCG Fabric030 1K JPG (cloth) — https://ambientcg.com/a/Fabric030
  zip sha256 82d4d00ccf901cf4707c5489005945ab8574933fc60437e26c6737f0436699e0
- ambientCG Leather011 1K JPG (leather) — https://ambientcg.com/a/Leather011
  zip sha256 e499febfd8b696cec89eff289fc85d7735440c0d4862171104974b3a04b8cc1d
ambientCG assets are CC0. Colour+NormalGL maps used, tinted per colour lock.
Skin/hair/gold/metal/eyes/cores are flat Principled materials (no photo texture).

## Fast finish method
- Materials assigned by part name (190 parts): skin 2, hair 65, dress 12,
  lining 4, scarf 6, leather boots/gloves 26, gold 39, dark metal 22,
  spine cores 3, eyes/iris/dark/mouth 11.
- Colour locks: white bob, crimson iris, black gown, purple scarf + lining
  ONLY, minimal gold (trim/clasp/halo, shin/knee plates dark metal),
  3 blue spine cores back only, black gloves gold trim, no centre panel,
  no floating crystals, no weapons.
- UV: 130 parts missing UV got Blender cube-projection (cube_size 0.6);
  all 190 parts now have a UV layer. This is test UV only — seams/stretch
  expected, NOT production retopo/UV.
- Render: Blender 5.2.4 Cycles, 32 samples, AgX, ortho camera.
  Front/back 640x960; 8-direction isometric cells 512x512 transparent,
  40-degree elevation, azimuth every 45 degrees (labels camera-relative).
- HD-2D town fit: sprite_dir_8_SE at 210px tall composited with contact
  shadow on existing M2 town_plaza screenshot, 1280x720 game size.
  Mock composite, not in-engine.

## Files
- elyra_textured_front_back_numbered.png (1 front / 2 back)
- elyra_sprite_8dir_numbered.png (1_S..8_SE, 4x2)
- elyra_sprite_8dir_sheet_transparent.png (4096x512, 8x512 cells)
- sprite_dir_*.png individual cells
- hd2d_town_fit_gamesize_1280x720.png
- elyra_mc_textured_test.blend / .glb (9.9MB, textures embedded)
- build_textured_test.py, textures/ (CC0 zips + extracted maps)

## Honest flaws (FAIL, candidate only)
- Not 1-to-1 concept: fringe jagged/blocky, chin pointed, face small,
  crimson eyes tiny dots, mouth dot.
- Scarf tails read as a huge purple cloak, merging with purple lining;
  skirt panels mostly hidden behind it.
- Skin patches at waist/hips read as holes at game size.
- Bodice vest-like, gold centre line; glove fingers claw-like.
- Halo reads plain thin ring at distance, segmented detail lost.
- Texture is tinted photo fabric/leather, not hand-painted anime;
  cube-projection UV seams/stretch; 117k polys, no retopo/decimate.
- No rig/animation: sprite sheet is static pose 8 directions only,
  no idle/run/dash/attack, no fluid movement proof.
- Town fit: dark sprite on grey unfinished town, buildings need
  toon/painterly material; scale hero-larger than NPC placeholder.
NOT RUN: user look verdict, rig/cloth, engine import, device/FPS/touch,
sorting/occlusion, animation.
