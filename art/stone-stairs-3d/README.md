# Eclipsia stone stairs 3D (west_stone_steps match)

Reference: `reference_west_stone_steps.png` (copy of buildings/west_stone_steps.png from contact sheet)
Tool: Sculta 0.5.1 headless (Blender only present as unextracted tarball in tools/blender-download at build time, so not used)

Match: 5 treads + top landing, sloped cheek walls both sides with segmented cap stones,
warm beige slab treads (3 across, seams, light nosing), darker segmented risers,
dark blue-teal block-course shadow side wall, grey-green far side, moss clusters in
tread joints / cap seams / wall joints / feet, cracks, plinth, back block courses.
Size: 3.24 m wide x 2.48 m deep x 1.57 m high. Front = bottom step.
557 named parts, editable via make_stairs.py -> west_stone_steps_3d.sculta

Files: west_stone_steps_3d.glb / .obj / .sculta, preview_iso/front/right/quad.png,
comparison_reference_vs_3d.png, inspect.json, make_stairs.py

Proof: sculta eval --scene --strict exit 0 all views; GLB inspect exit 0; previews visually inspected vs reference (3 iterations: cap slope sign, proportions, moss, colours).
Limits honest: flat materials, no painted pixel texture/UVs, moss is geometry blobs not texture,
edges are clean boxes not hand-worn sculpt. Geometry/proportions/colours match reference;
literal 1:1 texture match needs Blender sculpt + texture painting.

## Textured version (Blender 5.2.4)
west_stone_steps_3d_textured.glb/.obj/.blend + textures/ (6 tileable 256px pixel textures:
warm_stone, riser_stone, teal_block, grey_block, moss, dark_stone; palette from reference,
Closest interpolation, world-space box-projection UVs 0.55 repeats/m).
Previews: preview_iso/front/right_textured.png (Cycles CPU). GLB embeds 6 images, 557 meshes.
Limits: procedural pixel texture, not hand-painted 1:1; box UV seams on angled caps.
