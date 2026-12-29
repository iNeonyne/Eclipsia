# Elyra MC mesh assembly — candidate only

Grey mesh + wire, no hair (user instruction this pass), no colour/texture/rig.
Nothing integrated or pushed. User look verdict pending. NOT final/ready.

## Assembly
40 separate parts / 86,106 tris, 0.756 x 0.394 x 1.812 m incl. halo,
feet at z=0, faces -Y. Built by `assemble_elyra.py` (Blender CLI, no MCP)
from: clean stomach-fixed base + scarf + detailed broken halo (6),
dress (15), boots/gloves (8, duplicate base excluded), daggers/spine (11).
Marmor inspect of exported GLB: WT ok, NM=0, 43,223 verts / 86,106 tris.

Tri split: body group 30,306 (base 19,120), dress 27,688 (dense sheet
grids — decimate/retopo owed), boots/gloves 14,412, daggers/spine 13,700.

## Review / fix loop
1. Pass 1 assembly + independent review vs all-sides art: FAIL 1-to-1.
   Stray wireframe-modifier spikes in renders, washed-out greys, halo on
   crown, skirt side panels hidden behind thighs, spine cores large balls,
   scarf cowl bulky, daggers beside open hands.
2. Pass 2: shader wireframe (spikes gone), distinct grey shades per group,
   halo raised 12 mm, skirt side panels moved out/forward 18/20 mm.
3. Pass 3: light levels down (parts readable), halo scaled x1.07 for hair
   clearance, spine cores/housing scaled x0.82 and inset 10 mm (subtle),
   scarf cowl slimmed x0.90, dagger grips lowered 30 mm into palms and
   out 8 mm, boots lifted to ground plane.

## Fit verdict
- PASS: parts present/separate, no duplicate base, boots on ground,
  dress over torso/hips with no centre front panel, open back with just
  3 short spine cores upper-back only clear of scarf tails, halo clear
  of head, gloves over forearms, scarf tails clear of spine.
- FAIL (not 1-to-1 yet): base stocky/youthful vs tall slender art, head
  large/round, hands oversized claw fingers not wrapping dagger grips
  (blades read beside hands), scarf cowl still bulky and tails stiff
  flat boards shorter than art (knee vs calf/ankle, no front tail),
  dress bodice vest-like without corset cinch/visible straps, skirt
  panels stiff slabs, boots loose cylinders with flat duck feet and
  weak heel, gloves bulky gauntlets, halo detail illegible at full-body
  scale, upper-arm plates/robo seams not visible.
- NOT RUN: user look verdict, hair, colour/texture/UV, rig/weights,
  cloth, retopo/decimate, in-engine, device.

Note: art sheet shows a centre front dress panel; assembly follows the
lock (sides/back only, no centre panel).

Files: elyra_mc_assembly.glb / .blend, elyra_mc_assembly_grey_wire_quad.png
(front/right/top/iso), elyra_mc_assembly_back_grey_wire.png,
view_*.png, assembly_stats.json, assemble_elyra.py.

## Dress v5 fix pass (2026-12-29)
Bodice corset cinch + boning/lacing/double waist band; skirt folds/flare/
tattered hems. Pass 1 clipped base at waist; pass 2 widened, gaps gone.
Assembly now 40 parts / 97,604 tris (dress 39,186 — decimate owed),
Marmor inspect WT ok NM=0. Still candidate only, NOT ready/final.
