# Batch C — Cottage A game version + Trees A/B/C kit + Ground set (CANDIDATES, not final)

Inputs: `house-blender-no-textures/` hero cottage (63,244 tris), `tree-3agents/` A/B/C.
Playbooks (lean section reads): 03 prop, 45 vegetation, 53 terrain/ground, 04 pixel textures, 41 pipeline; 74 lean brief.
All candidates — independent QC + in-engine/device proof NOT RUN. No characters.

## Cottage A (`cottage/`)
Method: shell-ish rebuild from hero cores/gables/roof underlays/timber/door/windows/banner (raw decimation of
1,599 bevelled detail boxes would mush silhouette); individual tiles/stones/ivy/flowers/slats deleted and replaced
by pixel textures; planar-dissolve decimation; joined by material; world-space box UVs, 4 m tile = 64 px/m, Closest.
- `cottage_a_LOD0.glb` 3,904 tris (budget 1,500–4,000 ✓), 300 KB, 3 embedded 256px textures
  (stone wall / roof tile / timber in `textures/`), 14 materials (flat accents + 3 textured — atlas/vertex-colour
  merge is the known next optimisation, draw calls bind before tris per 41), + 2 collision boxes
  `cottage_main/right_collision-convcolonly` (24 tris, Godot suffix last per 41 §3).
- `cottage_a_LOD1.glb` 1,594 tris, 140 KB, visual only (collision lives in LOD0 file; swap visuals in wrapper).
- `cottage_a_game.blend` source (LOD0+LOD1+COL), iso renders LOD0/LOD1.
Limits: exterior shell only, collision boxes block doorway (carve in wrapper if interior becomes gameplay);
window glow is day-look emissive; roof tile scale reads large/checkery at close zoom; no roof-occlusion fade setup.

## Trees (`trees/`) — kit kept, original LOD0 geometry untouched
Each: `tree_X_LOD0.glb` (original + trunk collision proxy `tree_X_trunk_collision-convcolonly`, 8-sided, 28 tris),
`tree_X_LOD1.glb` (decimate 0.38, canopy+trunk, visual only), `tree_X_game.blend`, iso renders.
- A: LOD0 1,424t / LOD1 540t, COL r=0.45 h=2.32, height 5.16 m
- B: LOD0 786t / LOD1 295t, COL r=0.36 h=2.40, height 6.19 m (6 meshes by material part)
- C: LOD0 1,495t / LOD1 567t, COL r=0.45 h=2.18, height 4.84 m
Limits: flat-colour materials (7/6/8 mats, no pixel texture yet — canopy texture is next pass if QC wants it);
LOD1 is whole-tree decimation (trunk included); instancing/MultiMesh chunking is level-side (45), not in these files;
tree A GLB exporter warned one mesh "not valid" on export — re-validate on import.

## Ground (`ground/`) — 6 seamless pixel textures, 256×256, tile = 4 m @ 64 px/m, Nearest in engine
`tex_ground_plaza_cobble_256`, `tex_ground_grass_256`, `tex_ground_stone_path_256`, `tex_ground_road_worn_256`
(ruts run horizontally), `tex_ground_sanctuary_marble_256` (gold inlay diamond), `tex_ground_grass_plaza_edge_256`
(transition tile: seamless in X only by design, grass top → cobble bottom).
`ground_preview_sheet.png` shows each 2×2 tiled for seam check. Wrap-drawn in PIL (shapes drawn at ±256 offsets);
edge-continuity checked numerically + visually. Stone path slabs intentionally leave grass gaps (path, not pavement).

## Proof
3 visual passes used: (1) ground sheet → fixed polka-dot cobble/oval slabs/scratchy marble/regular ruts;
(2) contact sheet → found texture-scale + shared-mesh/object-linked material bugs, fixed world box UVs + slot links;
(3) contact sheet → cottage silhouette/roof/stone/teal/glow/banner read, tree LOD1 silhouettes preserved.
GLB JSON audited (nodes/materials/images). In-engine import, device, FPS: NOT RUN.
Scripts: `build_all.py`, `build_cottage.py`, `textures.py`, `fixtex.py`. Stats: `stats.json`.
