# Elyra daggers + spine cores — grey mesh candidate

Mesh only, grey + wire. Candidate only, nothing integrated, user look verdict pending.

- Daggers: short crystal blades (~0.24 m blade, faceted diamond section, root side-shards,
  crack inlay tubes on both faces for the later white-crack material), small guard,
  wrapped grip, crystal pommel. Reverse grip in both hands (x=+-0.315, z=0.86),
  blades pointing down-out, separate parts per hand (blade/guard/grip/pommel).
- Spine: JUST 3 cores, short, upper-back only (z=1.155/1.225/1.295, stops mid-back,
  no chain, no conduit), round orbs in bezel rings with side claws on subtle
  rounded housings, following the back curve, clear of the scarf tails.
- Marmor strict PASS: 11 parts, watertight, NM=0. GLB re-inspected OK:
  6,854 verts / 13,700 tris, bbox 0.76 x 0.16 x 0.75 m in body coordinates
  (1.70 m base, feet z=0, faces -Y, back +Y).
- Review loop: pass 1 housing too boxy / orbs buried / blade long -> rounded
  housings, orbs pushed out, blade shortened. On-body check (Blender Cycles
  grey wire, front/back/right/back-close): grips sit in hands, 3 orbs read
  between scarf tails, nothing visible from front. Stray thin lines in the
  assembly render are a wireframe-modifier artifact, not mesh.
- Later: blue emissive cores + gold bezels, crystal material with white
  glowing cracks, socket to hand bones after rig. No colour done (mesh only).

Files: elyra_daggers_spine.marmor / .glb, elyra_daggers_spine_grey_wire_quad.png
(parts alone), elyra_daggers_spine_on_body_grey_wire_quad.png (on base+scarf+halo),
render_assembly.py.
