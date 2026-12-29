# Elyra hair mesh — candidate only, separate part

Grey mesh + wire, no colour/texture, NOT attached/finalized/integrated/pushed.
Built with Blender CLI (`build_hair.py`, no Blender MCP) as anime solid
sculpted clumps: inner cap shell + 2-layer bob clumps + side locks/wisps +
7 fringe clumps + top/back/front sweep clumps. 53 separate parts,
8,248 tris, bbox 0.247 x 0.254 x 0.287 m, z 1.425–1.712, faces -Y.
Marmor inspect of `elyra_hair.glb`: WT=ok, NM=0, B=0 (7% sliver tris).

Fit measured from final-mesh assembly head (crown z=1.699, width ~0.184,
face front y~-0.107). Scratch fit renders import the assembly without
modifying it: halo clear above hair, bob tips clear of scarf cowl
(side locks touch cowl top visually), fringe above eye line.

Review/fix loop: pass 1 cap dome dominated, icicle tips; pass 2 cap shrunk,
clumps widened/fullered, fringe raised; pass 3 back-top clumps + hairline
raised; pass 4 front-top clumps; pass 5 front-top widened; tip caps added
(WT BAD B=416 -> WT ok B=0).

PASS: short bob silhouette front/side/back, pointed fringe + side locks,
separate clump parts, halo/scarf clearance, watertight export.
FAIL: not 1-to-1 — small dark patch/shadow gap at centre hairline, cap dome
still smooth at back crown, tips more icicle than art's soft points, fringe
sawtooth-uniform vs art swept strands, no strand grooves.
NOT RUN: user look verdict, colour/texture/UV, rig/cloth, attach to final
assembly, in-engine, device.

Files: elyra_hair.glb / .blend, elyra_hair_grey_wire_quad.png
(fit front/right/back + hair iso), fit_head_*.png, fit_full_front.png,
hair_head_*.png, build_hair.py, hair_stats.json.
