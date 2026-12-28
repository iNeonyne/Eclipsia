# SpriteTerrain test/integration (2026-12-27, Neonyne approved run)
MIT, waterdolphinkiller/sprite-terrain 0.4.0. Seamless grass/plaza/road_worn
(half-shift cosine feather) from our *_full ground textures; from-template
47-blob atlases per material; generate_iso CLI export. Integrated into
Briarford macro ground bake (west_world.gd _apply_seamless_detail).
Seam metrics: seam_report.json. Capture: Eclipsia-Godot/.qc/spriteterrain/

## All materials (2026-12-27, Neonyne "Make new tiles")
New seamless tiles for all 16 West materials (warm_cracked, cracked,
dirt_a/b/c, grass, grass_edge, stone_path, sanctuary, boss_floor,
corruption, cliff, plaza, corruption_deep, road_worn, ash):
seamless_<mat>.png 256x256 (cosine-feather opposite-edge blend from
west_ground_*_full sources; seam mean 0.38-2.88, seam_report_all.json),
tiled_proof_<mat>.png, template_<mat>.png, from_template_<mat>/
SpriteTerrain 47-blob 128px atlases + Godot/Tiled/Unity/LDtk exports,
contact_sheet_all_materials.png. Integrated: copied to
Eclipsia-Godot/assets/world/west/ground/seamless_*.png, all 16 wired in
west_world.gd SEAMLESS_DETAIL, macro ground rebaked
(west_macro_ground.png), import/world-check/autotest PASS, real-renderer
captures Eclipsia-Godot/.qc/spriteterrain_all/ (10/10). No assets deleted.
