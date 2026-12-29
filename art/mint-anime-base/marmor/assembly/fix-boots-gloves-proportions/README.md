# Elyra MC fix lane: boots/gloves/proportions — candidate only

Review vs all-sides art, 2 passes, grey+wire only, no hair/colour/texture.
Input no-weapon assembly; final/no-weapon files NOT overwritten.
Nothing integrated into game or pushed. NOT ready/final, not 1-to-1.

Fixes:
- Proportions: gentle slenderize x0.94/y0.97 all but halo (no rejected waist pass).
- Thigh patches: base legs shrunk inside boots below z0.94 blend; white poke-through gone front.
- Boots: shaft/top narrowed, top lowered ~0.86->0.815 with pointed front rise,
  knee plate smaller/curved forward, shin plate narrow ridge, chevron forward,
  toe shortened -0.182->~-0.159, foot narrowed, heel/ground kept.
- Gloves: forearm slimmed, fist front pulled back/lengthened to palm,
  4 relaxed fingers + thumb per hand as separate parts (10 new parts).

Stats: 65 parts / 96,370 tris, bbox 0.678x0.405x1.812 m, feet z=0.
Marmor inspect GLB: NM=0, B=0, WT=BAD (pre-existing hidden shrink overlap).
Pass1: fingers paddle-thick, knee diamond huge -> pass2 slimmer fingers,
smaller knee/shin plates, tube caps B=80->0.

PASS scope: thigh patches gone, boot top/plates/toe closer to art, empty
relaxed fingers read at full-body, slimmer silhouette, parts separate.
FAIL: not 1-to-1 — fist ridges still on palm, fingers stiff/paddle in closeup,
boot plates still simple, bare thigh still short vs art, head large/bald (hair separate),
96k tris dense. NOT RUN: user verdict, hair attach, colour/texture/UV, rig, retopo, in-engine, device.

Files: elyra_mc_fix_boots_gloves_proportions.glb/.blend, fix_lane.py, stats.json,
elyra_mc_fix_grey_wire_sheet.png, view_1_front/2_back/3_left/4_right/hand/boots.png.
