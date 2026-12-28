# ASSET-01 — duplicate shipped waste (Studio Production, cycle2)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker only; independent QC owed. Ch1 NOT ready, Gate 1A 0/2.
Playbook 41 §7.3 (mipmaps ON for 3D, extract shared over embedded
copies), §13 (unique texture per prop anti-pattern). Touch map obeyed.

## Verdict: 11/13 -> 12/13 PASS; duplicate waste FAIL remains, ticketed

| Check | Before | After |
|---|---|---|
| model_mipmaps_on | FAIL 1/783 unmipmapped | PASS 0/783 |
| duplicate_shipped_waste_le_2mib | FAIL 94 groups, 273.41 MiB RGBA | FAIL unchanged (see ticket) |
| worst_resident | PASS 51.77 MiB (30.52+13.00+8.25) | PASS 51.77 MiB |
| all_shipped | 325.83 MiB RGBA / 1006 textures | unchanged |

273.41 MiB is the if-all-resident RGBA bound; real APK file-byte
waste is 11.70 MiB (audit now prints both).

## Root cause (hash + reference cross-check)

94 dup groups / 782 files = 665 registry sidecars + 75
`registry/shared/` canonicals + 42 UI convention dupes.
Registry GLBs still EMBED their atlas (bufferView images);
`gltf/embedded_image_handling=1` (extract) makes Godot write a
per-GLB sidecar PNG that the imported scene references at runtime
(`region_models.share_atlas_textures` dedupes in memory only).
The cycle6/7 "deduped to shared/ uri refs" claim in the audit
comment was false for the current tree — corrected in audit.
`shared/` canonicals are referenced by nothing today. UI dupes
(button_secondary_*, tab_*, marker_* vs icon_*) are referenced by
`assets/ui/manifest.json` id/file convention. Therefore NO export
exclude is safe: excluding sidecars/UI breaks placed-model and UI
textures; excluding shared/ removes the canonicals the real fix
points at. export_presets.cfg deliberately untouched.

Unplaced cross-check: 537 GLBs ship; catalog placed 324 + lod1 194
(all regions — open-world streaming, `plan_region` loads placed
per region), state_alternate 17 (STATE_SWAPS story swaps),
elyra_hq+lod1 (player visual, player_proto.gd), catalog-excluded
4 have no path/ship nothing. No safe unplaced exclude exists;
"~28 placed" understates runtime-planned placement.

## Fix applied (safe subset)

- `assets/models/registry/tex_tree_detail_256.png.import`:
  mipmaps/generate false->true (the 1/783; already export-excluded
  via `*assets/models/registry/tex_*.png`, catalog texture entry).
  Needs headless reimport to rebuild .ctex — NOT RUN (would touch
  tree-wide import state mid-drift; next frozen import picks it up).
- `tools/residency_audit.py`: stale dedupe comment corrected;
  mipmap check names offenders; dup check prints byte waste +
  class counts. Thresholds unchanged, FAIL not weakened.

## Ticket ASSET-02 (needs coordinator go: GLB rewrite + deletion)

Run `tools/dedupe_atlas.py --apply` (dry-run verified this cycle:
glbs=537 rewritten=514 canonical=75 sidecars=665
glb_bytes_saved=11.70MiB). It rewrites embedded images to
uri=shared/<canonical>, strips bufferView bytes, deletes the 665
hash-identical sidecars. Forbidden here (asset deletion + GLB
touch outside map), so stopped per instructions. After apply:
reimport, rerun residency_audit (expect dup waste = UI-only
~1.5 MiB RGBA PASS), playthrough + capture, independent QC.
UI dupes (19 groups) need a manifest/code reference dedupe ticket
if the <=2 MiB budget is to hold with margin.

## Files touched / rollback

Touched: the two files above + this report. Rollback: revert
mipmaps line to false; restore residency_audit.py from git/prior
copy (diagnostics only, no behaviour change). No assets deleted,
no export/build/publish/send.

NOT RUN: APK build/export read-back, headless reimport, device/
FPS/touch, listening, playtest, Neonyne verdict, independent QC.

## Hash manifest (94 groups; canonical = shared/ keeper if present)

| sha256[:16] | files | canonical / first |
|---|---|---|
| 2543e705d22e6a16 | 80 | assets/models/registry/shared/south_atlas_512.png |
| 7e50c8679c6c30e0 | 78 | assets/models/registry/shared/east_atlas_512.png |
| ba3768f201a02ac5 | 77 | assets/models/registry/shared/ch2_atlas_512.png |
| 50e3a35b23d47f33 | 57 | assets/models/registry/shared/center_atlas_512.png |
| 1036b841d89724fe | 57 | assets/models/registry/shared/north_atlas_512.png |
| 0b9be240625426c9 | 47 | assets/models/registry/shared/ch9_atlas_512.png |
| a50352fd4f690dfc | 30 | assets/models/registry/shared/crossgame_atlas_512.png |
| f3d0b897b125a317 | 29 | assets/models/registry/shared/batchd_atlas_512.png |
| 2d0ac424f0b0917e | 19 | assets/models/registry/shared/tex_briar_timber_128.png |
| 4455d1f32372f64a | 18 | assets/models/registry/shared/tex_briar_stone_128.png |
| a4ad378c78160831 | 13 | assets/models/registry/shared/tex_briar_planks_128.png |
| e5de521738cecd60 | 13 | assets/models/registry/shared/tex_briar_window_128.png |
| 6fccac42ae418cca | 12 | assets/models/registry/shared/tex_briar_marble_128.png |
| 9ce425d977f27de0 | 10 | assets/models/registry/shared/tex_tree_detail_256.png |
| 4707d4bfc2617f6c | 9 | assets/models/registry/shared/tex_door_wood_256.png |
| fd283d09ba4aa84e | 8 | assets/models/registry/shared/tex_briar_banner_128.png |
| 5225e6a2f4a56937 | 7 | assets/models/registry/shared/prop_atlas_256.png |
| 6fc1434b9c9bce88 | 7 | assets/models/registry/shared/tex_briar_slate_128.png |
| c8b3d8bce7982c2f | 7 | assets/models/registry/shared/tex_cottage_stone_wall_256.png |
| ae08bcfd3b3ead26 | 7 | assets/models/registry/shared/tex_cottage_timber_256.png |
| 76b9b83f48651ca2 | 5 | assets/models/registry/shared/tex_bark_256.png |
| 578b91c1e7128c18 | 5 | assets/models/registry/shared/tex_briar_door_128.png |
| 9d81104df36f7e53 | 5 | assets/models/registry/shared/tex_briar_plaster_128.png |
| 89b26d37a6211606 | 5 | assets/models/registry/shared/tex_briar_sign_128.png |
| 1e0bc92b975395c1 | 5 | assets/models/registry/shared/tex_briar_thatch_128.png |
| 2aa934130ca3b6fd | 5 | assets/models/registry/shared/tex_briar_tile_128.png |
| 0eb5be59044fef12 | 5 | assets/models/registry/shared/tex_card_ivy_256.png |
| 411abc93934e80a9 | 5 | assets/models/registry/shared/tex_herb_256.png |
| 3249ef50cc324752 | 5 | assets/ui/icons/icon_scythe_locked.png |
| f9a758ce6062cfee | 3 | assets/models/registry/shared/tex_ch2_ground_corruption_pool_256.png |
| 2e888ce2f592f336 | 3 | assets/models/registry/shared/tex_ch2_ground_grass_marble_256.png |
| 5ddaa56748d49165 | 3 | assets/models/registry/shared/tex_ch2_ground_marble_plaza_256.png |
| 922e1cdc2b58f437 | 3 | assets/models/registry/shared/tex_ch2_ground_marble_road_256.png |
| 5f435de7fe3be46a | 3 | assets/models/registry/shared/tex_ch9_ground_church_plaza_256.png |
| 72d2d24a1112e366 | 3 | assets/models/registry/shared/tex_ch9_ground_graveyard_256.png |
| c9b2f8237dd8b84e | 3 | assets/models/registry/shared/tex_ch9_ground_pilgrim_road_256.png |
| 8f6134ff38000fe1 | 3 | assets/models/registry/shared/tex_bark_dead_256.png |
| 7a78cad0568c77f9 | 3 | assets/models/registry/shared/tex_briar_brick_128.png |
| e1ec9284a7692e0d | 3 | assets/models/registry/shared/tex_briar_plaster_warm_128.png |
| 61ecdae7366bd3c0 | 3 | assets/models/registry/shared/tex_bush_blossom_256.png |
| f2a43752f9ffe119 | 3 | assets/models/registry/shared/tex_hay_256.png |
| 4b555275a03bd5c3 | 3 | assets/models/registry/shared/tex_leaf_orchard_256.png |
| cc505c34e7cc94d4 | 3 | assets/models/registry/shared/tex_leaf_pine_256.png |
| 5dbaba419e6937b3 | 3 | assets/models/registry/shared/tex_south_ground_ash_ember_256.png |
| 5d21b43d4ea1534c | 3 | assets/models/registry/shared/tex_south_ground_badland_earth_256.png |
| 2e17553da2ef6866 | 3 | assets/models/registry/shared/tex_south_ground_caravan_road_256.png |
| 52430ad5368818c2 | 3 | assets/models/registry/shared/tex_south_ground_cracked_dry_256.png |
| 0fa3626531ccccdf | 3 | assets/models/registry/shared/tex_south_ground_riverbank_sand_256.png |
| 5ff61025abae8733 | 3 | assets/models/registry/shared/tex_south_ground_spring_wet_256.png |
| c7987f8c3e0ed0fc | 3 | assets/models/registry/shared/tex_south_ground_warm_forest_floor_256.png |
| 721f4222db4dce1f | 3 | assets/ui/icons/icon_quest.png |
| f7e1a5530f0ee5a8 | 2 | assets/models/registry/shared/tex_center_ground_ash_marble_256.png |
| c17b8706cfd5e45b | 2 | assets/models/registry/shared/tex_center_ground_crater_ash_256.png |
| 5ac5e7745c77c51e | 2 | assets/models/registry/shared/tex_center_ground_dead_forest_256.png |
| e859e03dc72795a2 | 2 | assets/models/registry/shared/tex_center_ground_garden_soil_256.png |
| 3f0a37fde97cc354 | 2 | assets/models/registry/shared/tex_center_ground_memorial_grass_256.png |
| 95159b8f31ff8b27 | 2 | assets/models/registry/shared/tex_center_ground_rift_scorched_256.png |
| 58f17fd2c27084c5 | 2 | assets/models/registry/shared/east_ground_ember_lit_stone_256.png |
| 3322127ed02f3807 | 2 | assets/models/registry/shared/east_ground_forge_ash_256.png |
| d44b77ea1ba28b27 | 2 | assets/models/registry/shared/east_ground_mine_dirt_256.png |
| 75a888873eacfd11 | 2 | assets/models/registry/shared/east_ground_mountain_path_256.png |
| 077fbedcb872c765 | 2 | assets/models/registry/shared/east_ground_scree_256.png |
| 1c3dc5149b4850f4 | 2 | assets/models/registry/shared/east_ground_slate_terrace_256.png |
| 698b5724cb4e6fb4 | 2 | assets/models/registry/shared/east_ground_valley_grass_256.png |
| 3a62b65db75bf606 | 2 | assets/models/registry/shared/tex_north_ground_archive_marble_256.png |
| aeb09220d0502447 | 2 | assets/models/registry/shared/tex_north_ground_black_ice_256.png |
| 13e02981edd307a0 | 2 | assets/models/registry/shared/tex_north_ground_frozen_lake_256.png |
| 319a45bdd1f29f72 | 2 | assets/models/registry/shared/tex_north_ground_meltwater_mud_256.png |
| 2ea8d300db78dbc2 | 2 | assets/models/registry/shared/tex_north_ground_pine_floor_256.png |
| d036cf73a2cbe247 | 2 | assets/models/registry/shared/tex_north_ground_shore_shingle_256.png |
| 1dce64fa27338004 | 2 | assets/models/registry/shared/tex_north_ground_snow_256.png |
| d5c2c0e07cb439a6 | 2 | assets/models/registry/shared/tex_canvas_cream_256.png |
| b1cb0f42b91ebcf1 | 2 | assets/models/registry/shared/tex_card_flower_patch_256.png |
| 6f0b74ad78b57818 | 2 | assets/models/registry/shared/tex_card_grass_tuft_256.png |
| 19ae7ceff9269c57 | 2 | assets/models/registry/shared/tex_card_reeds_256.png |
| e89cb675b009bd4d | 2 | assets/models/registry/shared/tex_card_wheat_256.png |
| a8ae44c3c2935877 | 2 | assets/models/registry/shared/tex_corruption_stain_256.png |
| 01c1411623daa214 | 2 | assets/ui/buttons/button_primary_disabled.png |
| a43b39dc6e9fcf94 | 2 | assets/ui/buttons/button_primary_hover.png |
| e31f90b2f7d8bf06 | 2 | assets/ui/buttons/button_primary_locked.png |
| 9fdbcc56efa35785 | 2 | assets/ui/buttons/button_primary_normal.png |
| 130c5d7e834e71ed | 2 | assets/ui/buttons/button_primary_pressed.png |
| c178e59a778fc018 | 2 | assets/ui/icons/icon_bread.png |
| 425badfe1c022594 | 2 | assets/ui/icons/icon_codex.png |
| f32cb1e2c88ad9d1 | 2 | assets/ui/icons/icon_danger.png |
| 8e26a4710b32008e | 2 | assets/ui/icons/icon_dash.png |
| 71b875b395dbbcc2 | 2 | assets/ui/icons/icon_defense.png |
| 37e70b0d2d11cb5a | 2 | assets/ui/icons/icon_fast_travel.png |
| 70a2027d91b7cd3e | 2 | assets/ui/icons/icon_fast_travel_emissive.png |
| 0dacd86f218024a6 | 2 | assets/ui/icons/icon_herb.png |
| 868ff76e2b65e82a | 2 | assets/ui/icons/icon_inn.png |
| a7c452971c0beb84 | 2 | assets/ui/icons/icon_key.png |
| 0d730d995fcde5f9 | 2 | assets/ui/icons/icon_quest_emissive.png |
| 421105a9aa248c63 | 2 | assets/ui/icons/icon_trader.png |
