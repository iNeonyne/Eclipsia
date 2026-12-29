# Elyra scarf fit fix — candidate only

Grey mesh + wire, no hair, no colour. Nothing integrated or pushed.
User look verdict pending. NOT final/ready.

Replaces the single `body__scarf` part in the MC assembly with 6 separate
parts built in Blender CLI (`build_scarf.py`, no MCP):
`scarf_cowl`, `scarf_wrap1`, `scarf_wrap2`, `scarf_tail_front`,
`scarf_tail_back_main`, `scarf_tail_back_side`.

## What changed vs assembly scarf
- Cowl: slimmer soft loft with fold ripples + 2 diagonal wrap ridges
  (was bulky smooth collar, slimmed x0.90 in assembly pass 3).
- Front tail added (art has one, assembly had none): her right side,
  cowl to ankle (tip z~0.10), tattered spike ends.
- Back tails longer: main to calf (tip z~0.16, was z~0.56),
  second to below knee (tip z~0.42, was z~0.82).
- Tails are fold-waved, twisted ribbons with curled edges and tattered
  per-column spike ends (was stiff flat boards).
- Centre back kept clear: back-tail inner edges |x| >= ~0.045,
  3 spine cores fully visible in back view.

## Review / fix loop
1. Pass 1: long front/back tails + soft cowl. Review: folds too subtle,
   tails narrow/straight, wrap ridges invisible, cowl disc-like.
2. Pass 2: fold amplitude +50%, twist up, tails +12% wider, cowl -6%
   radius, wrap tubes larger. Review: folds/ridges read, spine clear,
   front tail to ankle. Marmor inspect: NM=0 but B=144 boundary edges
   (cowl profile loop open).
3. Pass 3: cowl profile loop closed for watertightness, re-render.

## Honest verdict
- PASS (scarf scope): front tail present, back tails calf-length,
  tattered ends, softer cowl with wrap folds, centre back/spine clear,
  fits base/dress without obvious clipping in front/back/iso.
- FAIL / still not 1-to-1: tails still fairly straight ribbons vs art
  flowing cloth (no cloth sim), cowl still reads a little cape-like
  from front, no front diagonal drape flap detail, tail tops emerge
  over shoulders rather than from under cowl wrap.
- NOT RUN: user look verdict, hair, colour/texture/UV, rig/cloth sim,
  retopo, in-engine, device.

Files: elyra_mc_assembly_scarf_fix.glb / .blend,
elyra_scarf_fix_grey_wire_quad.png (front/right/top/iso),
elyra_scarf_fix_back_grey_wire.png, view_*.png, build_scarf.py,
montage.py, scarf_fix_stats.json.
