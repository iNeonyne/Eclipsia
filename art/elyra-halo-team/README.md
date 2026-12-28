# Elyra halo team — candidate, not final
Concept: floating, tilted, incomplete gold circle, warm glow, faint runic engraving (`1000536271_2_pbko.png` GOLD HALO inset).
Playbooks: 02 (halo spec corrected torus->flat ribbon), 30/31 identity, 15 glow/ultimate.

## Built
- Flat ribbon band 30mm wide x 8mm thick, chamfered, outer diameter 0.31m (~1.15x bob), centre 35mm behind crown, pitch ~20deg front-down, roll ~11deg screen-right dips.
- 4 broken arcs 116/70/58/58deg, gaps 12-14deg, tapered ends, 1 diamond fragment.
- Dialogue: 1852 tris, 4 meshes merged by material (gold/dark rails/recess/rune glow), geometry glyph insets.
- Gameplay: 808 tris, 1 mesh/material (runes to texture pass), same silhouette.
- Integrated copy `elyra_v5_halo.blend`: old v5 wire halo removed, new halo 100% Head bone, idle frame. V5 shape team's file not overwritten.
- Materials: gold C9973F metallic .75 rough .38 warm emissive .35; bronze recess 6B4A1F; rune glow FFB84D.

## Proof / limits
- Blender build + GLB export PASS, GLB parse verified, previews face/front/iso/back rendered Cycles.
- NOT RUN: Blazium import, gameplay-camera 12m capture, greyscale/light-dark ground, dash/hurt/ultimate poses, device/FPS, Neonyne look verdict.
- Next: texture pass strip UV runes (gameplay), Godot spring lag + ultimate brighten (emission <=2.0), merge into latest shape version by integrator.
