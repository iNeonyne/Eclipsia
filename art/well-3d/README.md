# Eclipsia stone well 3D (Sculta)

Reference: `reference_west_prop_well.png` (ch1-assets/props/west_prop_well.png)
Tool: Sculta 0.5.1 headless. Generator: `make_well.py` -> `west_well_3d.sculta` (290 parts)

Model: circular stone-block well (4 courses + cap stones + plinth, moss in joints),
dark water disc, two timber posts with braces, windlass axle with iron rings and crank,
rope coils + drop rope + knot, stave bucket with iron bands/handle/water,
pitched shingle roof (5 rows/slope, ridge, eaves, gable beams).
Size: 3.01 x 2.46 x 3.38 m incl. crank/roof. Front = -Y (crank on +X right).

Files: west_well_3d.glb (1.2M) / .obj (1.5M) / .sculta, preview_iso/front/quad.png, inspect.json
Proof: sculta eval --scene --strict exit 0; renders iso/front/quad exit 0, visually inspected
(3 iterations: roof slope sign, shingle offset/raise, palette); GLB inspect exit 0,
13,840 verts / 14,084 faces, watertight ok.
Limits honest: flat materials, no pixel texture/UVs, moss/sparkles are geometry,
clean primitive edges, not hand-sculpted 1:1. Texture pass in Blender if wanted.
