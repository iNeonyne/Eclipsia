# m2smithy1 — Smithy interior (M2 candidate)

**Maker QC 45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · scale/read 7 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No raw store art, no spend/publish/push/integration. Not sent shared.

Dense furnished smithy interior, low-poly Robert-K direction, muted Cainos palette, vertex colours flat. Python-authored GLBs (script `m2_smithy1.py` in pack + workspace root; Marmor not CLI-driven in this lane, no Blender). Metres, +Y up, base y=0, facing -Z. Each GLB: visual mesh + `_LOD1` mesh + `COL_` proxy box (alpha 0.35) + named anchors where relevant.

## Contents — 12 GLBs, 4360 tris total
- `sm_forge.glb` 544 tris (LOD1 270), dims [3.9, 3.15, 1.7]
- `sm_anvil.glb` 292 tris (LOD1 184), dims [1.7, 1.3, 1.15]
- `sm_quench.glb` 504 tris (LOD1 216), dims [2.1, 1.85, 1.1]
- `sm_workbench.glb` 452 tris (LOD1 84), dims [2.3, 1.45, 0.95]
- `sm_tool_rack.glb` 432 tris (LOD1 120), dims [2.0, 2.45, 0.5]
- `sm_weapon_rack.glb` 388 tris (LOD1 288), dims [2.25, 2.0, 0.7]
- `sm_grindstone.glb` 232 tris (LOD1 112), dims [1.85, 1.45, 1.15]
- `sm_coal_ingots.glb` 328 tris (LOD1 176), dims [2.7, 0.95, 1.5]
- `sm_armor_stand.glb` 280 tris (LOD1 116), dims [1.55, 2.35, 0.7]
- `sm_barrels_crates.glb` 620 tris (LOD1 396), dims [2.15, 1.45, 1.5]
- `sm_lamp_stand.glb` 144 tris (LOD1 84), dims [1.35, 2.3, 0.85]
- `sm_chest.glb` 144 tris (LOD1 60), dims [1.5, 0.9, 0.8]

Forge with chimney/bellows/coal box, anvil on stump with hot workpiece, quench barrel with tongs/steam, workbench with hammers/sword/ingots, tool rack (hammers/tongs), weapon rack (swords/shield/spear), grindstone, coal pile + ingot stack, armor stand, barrels/crates, lamp stand, chest.

## Proof
`proof_scene_480x270_day.png` + `proof_scene_480x270_night.png` (480x270, local software raster, pixelated), `preview_sheet.png` (12 items). Scene: forge back-centre, anvil/quench mid, tool/weapon racks, workbenches, grindstone, coal, armor stand, storage — dense furnished, no checker/slab ground (plank floor + stone forge apron). `scene_placements.json`, `anchors.json`, `stats.json` included. All 12 GLBs re-parsed post-write (magic/length verified).

## Fails / honest limits
Procedural Python forms; forge body blends with back wall at 480x270 and fire read is small; left foreground floor comparatively empty in proof framing; anvil horn approximate; steam cones static; vertex-colour only, no textures/UV; LOD1 is detail-omission not decimation; COL single box untested; night is grade only, no engine light pools; painter-sort proof, not Robert-K pipeline. Scale vs Elyra/house, beside-real Robert-K, in-engine/device NOT RUN.
