# Elyra head only — Blender replica attempt

Reference: `~/workspace/user/files/1000536375_7_lp0r.jpg`
Scope: head only (face, white bob, red eyes, gold halo, neck/upper purple scarf). No body/dress/boots.

## Files
- `elyra_head.blend` — Blender 5.2.4 scene, 83 objects
- `build_head.py` — procedural build + render script (Cycles CPU; Eevee unavailable, libEGL missing)
- `renders/head_front.png`, `head_right.png`, `head_left.png`, `head_back.png`, `head_threequarter.png`
- `renders/contact_sheet.png`
- `checks/check_v1.png` … `check_v9.png` — reference (top) vs render (bottom) each iteration
- `specs/proportions.md`, `specs/colours.md`, `specs/details.md`

## Verdict: FAIL vs 1:1 (honest)
9 check iterations. Front/back read as Elyra: silver bob silhouette, centre-part fringe, red eyes, gold halo, purple scarf cowl, colours sampled from reference.
Not 1:1: side profile face/fringe separation wrong (fringe reads detached, forehead exposed), hair clumps too regular/striped vs painted strands, face longer/rounder than reference, eyes rounder/brighter, scarf is a smooth cowl not draped cloth, halo is a line in side view (true ring geometry; reference drawing shows ellipse in all views).
Next step to close gap: hand-sculpt/retopo hair as merged strand mesh + profile sculpt pass in Blender GUI, or accept stylised head.
