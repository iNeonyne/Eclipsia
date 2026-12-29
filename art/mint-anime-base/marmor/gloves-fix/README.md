# Elyra gloves / hands / dagger grip fix — candidate only

Grey mesh + wire, no hair, no colour/texture/rig. Nothing integrated or
pushed. User look verdict pending. NOT final/ready.

## Root cause found
Assembly dagger offset was applied in rotated parent space (source GLB
node transforms), shifting grips ~70 mm inboard/up from the hands —
blades read beside open claw hands. Fix script bakes world transforms
(single-user mesh copies first) before any offset, then translates each
dagger so its grip centroid sits in the fist centre (±0.315, -0.002, 0.820).

## New gloves (procedural, Blender CLI, no MCP)
- Slim tapered forearm loft: ~76 mm cuff -> ~51 mm wrist diameter
  (old gauntlet ~85 mm), pointed elbow cuff spike like art, cuff/wrist
  trim rings + outer seam trim.
- Palm behind grip; 4 fingers as curled tubes stacked along the grip
  axis wrapping front->inner, thumb diagonal across fist front.
  Reverse grip kept: pommel up in fist, guard below fist, blade down-out.
- Base forearm/hand hidden inside glove removed from assembly base
  (2,108 verts, |x|>0.19, z 0.68-1.09) — open base hand poked through fist.

## Review / fix loop (3 passes)
1. Fingers wrapped but base hand/forearm poked through glove front,
   cuff spike hidden behind forearm.
2. Hidden base removed, glove shifted forward: fist wrap readable,
   forearm plain cylinder, flat cuff cap gap to upper arm.
3. Taper increased, cuff overlaps upper arm, spike moved outward
   (visible pointed cuff front view), outer seam trim added.
   Front + close front/iso: fingers wrap grip, guard below fist,
   blade down-out both sides symmetric.

## Verdict
- PASS (this fix scope): grip inside fist both hands, fingers wrap,
  gloves slimmer/tapered with pointed cuff, fit base arms, separate
  glove/trim/dagger parts, exported GLB re-import checked
  (grip centroid ±0.315, z 0.820; glove bbox z 0.77-1.20 incl. spike).
- FAIL / remaining: forearm still plain smooth cylinder (no armour
  panel detail), fingers segmented rope-like tubes, pommel mostly
  hidden in fist, no knuckle/claw detail like art. Assembly still
  not 1-to-1 overall (see ../assembly/README.md). Dress tri count
  in stats rose vs prior assembly (39,194 vs 27,688) after transform
  bake — unexplained, decimate/retopo still owed.
- NOT RUN: user look verdict, hair, colour/texture/UV, rig/weights,
  cloth, retopo, in-engine, device.

Assembly: 40 parts / 93,741 tris, 0.741 x 0.417 x 1.800 m incl. halo.
Files: elyra_mc_assembly_glovesfix.glb/.blend,
elyra_gloves_daggers_fix.glb (gloves+daggers only),
elyra_gloves_fix_grey_wire_sheet.png (full front, both hands,
hand close front/iso), view_*.png, assembly_stats.json, fix_gloves.py.
