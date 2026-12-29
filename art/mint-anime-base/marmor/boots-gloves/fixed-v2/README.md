# Elyra boots fit fix v2 — candidate only

Grey mesh + wire, no hair, no colour/texture/rig. Nothing integrated or
pushed. User look verdict pending. NOT final/ready. Blender CLI, no MCP.

## What changed vs old boots
Old FAIL: loose cylinders, flat duck feet, weak/hidden heel.
- Shaft rebuilt as a loft over measured base leg cross-sections
  (elyra_base_stomachfix.glb, +~4 mm shell): narrow ankle, shin taper,
  calf bulge, knee narrowing, thigh flare, pointed top edge high at the
  front-outer diagonal (top point z~0.86, back-inner ~0.77), top rim trim.
- Foot rebuilt as a high-heel shoe: centre shifts outward to the base
  foot (cx 0.096 ankle -> 0.117 forefoot), pointed toe to y=-0.182,
  angled sole/arch shank, exposed tapered stiletto heel behind the shoe
  (tip y=0.112, z=0). Sole and heel tip grounded at z=0.
- Armour detail from art: pointed knee shield, shin plate, chevron trim
  under knee, ankle criss-cross straps, outer side chain line.
  (Thigh plate tried in pass 1, removed — read as a flat diamond.)

## Review / fix loop
1. Pass 1: FAIL — armour plates oversized flat diamonds, ankle straps
   read as floating rings, base foot poked out of the shoe.
2. Pass 2: plates shrunk/darkened, straps re-wrapped diagonally, shoe
   widened/lowered. Still FAIL: base foot centre offset (x~0.117) not
   matched, heel hidden inside shoe back.
3. Pass 3: shoe centre shifted outward per section, heel moved back and
   thinned, thigh plate removed, straps tightened. Marmor inspect first
   WT=BAD (80 boundary edges, uncapped trim tubes) -> curve fill caps ->
   WT=ok, NM=0, B=0.
4. Assembly swap check: old boot_l/boot_r/trim removed from
   elyra_mc_assembly.glb in a scratch scene, fixed boots inserted,
   front/right rendered. Assembly file itself NOT modified.

## Verdict
- PASS: shaft fitted to legs (no loose cylinder), pointed toe, clear
  stiletto heel, grounded sole+heel, knee/shin armour + chevron + ankle
  straps present, separate parts, Marmor inspect WT=ok NM=0 B=0,
  22 parts / 6,304 tris, bbox 0.363 x 0.309 x 0.863 m, symmetric in X.
- FAIL / remaining: not 1-to-1 with art. Base flat foot still pokes out
  under the arch and at the inner toe (base foot pose is flat; a true
  heeled fit needs the base foot deformed/trimmed in assembly, not done
  here). Ankle straps still read as an oval ring in pure side view.
  Knee/shin plates are flat diamonds, no sculpted relief. Exposed thigh
  patches above the boot top edge read as holes against the base shorts.
  15% sliver tris (loft/tube topology, retopo owed).
- NOT RUN: user look verdict, hair, colour/texture/UV, rig/weights,
  cloth, retopo, in-engine, device.

Files: elyra_boots_fixed.glb / .blend, elyra_boots_fixed_grey_wire_quad.png
(front/right/back/iso on base), view_side_close.png (ankle/heel/toe),
view_assembly_front.png, view_assembly_right.png, view_*.png,
boots_stats.json, build_boots_fixed.py, check_assembly.py.
