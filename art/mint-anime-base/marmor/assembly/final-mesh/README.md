# Elyra MC final mesh integration — candidate only

Mesh only grey + wire, no hair, no colour/texture/rig. Nothing integrated
into game or pushed. User look verdict pending. NOT final/ready.
Textures later (user: finish mesh first).

## Integration
One integrator merged all fixed candidate parts, separate parts kept:
- Base assembly: dress v5 (15) + scarf fix (6) + detailed broken halo (4)
  + spine (3) + base (1), from `../scarf-fix/elyra_mc_assembly_scarf_fix.glb`
- Gloves/daggers fix: gloves (4) + daggers (8), from
  `../../gloves-fix/elyra_mc_assembly_glovesfix.glb`
- Boots fix v2: boots (22), from
  `../../boots-gloves/fixed-v2/elyra_boots_fixed.glb`
- Old boots/gloves/daggers removed (16 parts), no duplicates.
- Base hidden forearm/hand and flat foot shrunk inside glove/boot
  (2,122 + 1,723 verts) so nothing pokes through fist or under boot arch.
  Deletion was tried first: open stumps WT=BAD B=105; holes_fill on the
  unwelded-triangle base made garbage NM=1861. Shrink keeps NM=0 B=0.

Total: 63 parts / 101,158 tris, 0.741 x 0.432 x 1.812 m incl. halo,
feet z=0, faces -Y. Dress 39,194 tris is the dense part — decimate/
retopo owed before game use. Marmor inspect exported GLB: NM=0, B=0,
WT=BAD (hidden shrink self-overlap inside glove/boot; no open edges).

## Review / fix loop
1. Merge + render quad/back/front/foot/hand. Review vs all-sides art:
   all fixes present together, grip wrapped, foot poke gone, 3 spine
   cores clear on back, front scarf tail to ankle. WT=BAD B=105 (stumps).
2. holes_fill attempt: NM=1861 garbage — rejected/reverted.
3. Shrink-hidden-region: NM=0 B=0, renders rechecked front/foot.

## Verdict
- PASS: all four fixes integrated without losing any, parts separate,
  boots grounded with heel, dress no centre front panel, open back with
  just 3 short spine cores upper-back clear of scarf tails, halo clear
  of head, gloves wrap dagger grips reverse-grip, bare upper arms,
  no floating crystals, no hair (current build lock).
- FAIL / not 1-to-1: bald head large/round, base stocky vs tall slender
  art, bodice plainer than art (no diagonal drape/chain detail), skirt
  stiff vs flowing, scarf tails straight ribbons, boot knee/shin plates
  flat diamonds, exposed thigh patches read as holes, small crumple
  artifact at ankle from foot shrink, halo detail illegible full-body,
  101k tris too dense (dress/base decimate+retopo owed), WT=BAD hidden
  overlap. Art centre front panel not followed (lock: sides/back only).
- NOT RUN: user look verdict, hair, colour/texture/UV, rig/weights,
  cloth, retopo/decimate, in-engine, device.

Files: elyra_mc_final_mesh.glb / .blend,
elyra_mc_final_mesh_grey_wire_quad.png (front/right/top/iso),
elyra_mc_final_mesh_back_grey_wire.png,
elyra_mc_final_mesh_front_grey_wire.png, view_*.png (incl. foot/hand),
final_mesh_stats.json, integrate_elyra.py.
