# Elyra MC no-weapon assembly — candidate only

User: no weapon for now. Daggers removed from final-mesh assembly,
kept separate for later. Mesh only grey + wire, no hair/colour/texture.
Nothing integrated into game or pushed. NOT ready/final.

- Removed: 8 dagger parts / 5,396 tris (blade/grip/guard/pommel x2)
- Kept separate: `elyra_daggers_separate.glb` (same coordinates)
- Assembly: 55 parts / 95,762 tris (Marmor inspect GLB: 95,754 tris,
  NM=0, B=0, WT=BAD hidden shrink overlap as before, no open edges)
- BBox 0.696 x 0.432 x 1.812 m incl. halo, feet z=0
- Gloves/hands remain (4 parts / 4,848 tris). Empty hands read as
  closed fists front/iso/close; fingers still segmented/rope-like,
  no grip hole visible. Relaxed open hands would need remodel later.
- Spine cores remain (daggers_spine__spine_* are spine, not weapons).

PASS: weapons gone, gloves/hands intact, daggers preserved separate.
FAIL/NOT RUN: user look verdict, hair, colour/texture/UV, rig,
retopo/decimate, in-engine, device. Still not 1-to-1 overall.

Files: elyra_mc_no_weapon.glb/.blend, elyra_daggers_separate.glb,
elyra_mc_no_weapon_grey_wire_quad.png,
elyra_mc_no_weapon_front_grey_wire.png,
elyra_mc_no_weapon_back_grey_wire.png, view_hand.png, view_hand_l.png,
no_weapon_stats.json, remove_weapons.py.
