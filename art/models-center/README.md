# Eclipsia — Center models (Ch.11 Capital of Ruin + Ch.12 Corpse of God / epilogue)

**Status: candidates, not final** (independent QC decides final). Architecture only —
no characters/enemies/bosses/gods/entity/Aevon body/humanoid statues. Finale depths
are abstract rib/vault environment forms only. Plan: `studio/MODELS-WHOLE-GAME.md` §6e+§1.

- 30 groups + 6 ground sets; LOD1 on buildings/landmarks (20 LOD1 files, ~50% tris); `COL_` proxy boxes in every GLB.
- Origin ground centre, metres, Z-up in Blender (glTF Y-up export), shared pixel atlas
  `textures/center_atlas_512.png` (8x4 cells of 64px, nearest), ground textures 256px in `ground/`.
- Colour law: ash-white marble + gold + purple; white crystal **only** in
  `center_asha_sanctuary_grand` (CRYSTAL special); purple = corruption/rift; red = danger
  warning flags only; no navy (West/church only).
- Reuse ~60%: Ch.2 marble/ruin/sanctuary kit language (column/arch/wall/steps/rubble/
  name-wall/dome/stall/table/irrigation) re-skinned ash/gold/purple; new geometry is the
  storm-rift gate, craters x3, dead forest, tilted/floating ruins, finale vault, state sets.
  Registry checked before build: no `center_*` ids existed; registry not edited by this batch.
- Special separate meshes: `RIFT_CORE` (storm-rift gate, finale vault portal), `CRYSTAL`
  (Asha sanctuary), `GATE_DOORS` (Asha defence wall). State variants are separate models
  (`states/`): corruption receded, epilogue memorial garden, epilogue quiet meal.
- Budgets: props/dressing 100-900 target where applicable, shells 1.5-6k, storm-rift gate
  4776 tris (hero 4-8k; arena set = gate incl. floor rings/cover/bollards, under 15k).

## Rebuild

```
python3 make_textures.py
BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts \
  ~/workspace/tools/blender/blender -b --factory-startup -noaudio --python build_center.py
BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts \
  ~/workspace/tools/blender/blender -b --factory-startup -noaudio --python render_sheet.py
python3 validate_glb.py
```

Contact sheet: `contact_sheet.png` (ortho, pitch -35.264, yaw 45). Machine list: `manifest.json`.

| id | path | tris LOD0 | LOD1 tris | dims m | note |
|---|---|---:|---:|---|---|
| center_threnos_shell_human | `threnos/center_threnos_shell_human.glb` | 1156 | 588 | 6.01x6.18x5.75 | Ch2 marble house kit, ash/gold skin + human dressing |
| center_threnos_shell_elf | `threnos/center_threnos_shell_elf.glb` | 1484 | 764 | 5.03x5.38x9.1 | shared shell, elf tall-arch/spire dressing |
| center_threnos_shell_mixed | `threnos/center_threnos_shell_mixed.glb` | 1460 | 780 | 6.55x5.33x5.94 | shared shell, beastfolk/dwarf/artificial dressing |
| center_threnos_grand_plaza | `threnos/center_threnos_grand_plaza.glb` | 2912 | 1460 | 10.65x8.97x4.9 | plaza + names wall; Ch2 name-wall kit scaled |
| center_threnos_pantheon_shrine_row | `threnos/center_threnos_pantheon_shrine_row.glb` | 2976 | 1512 | 12.7x7.5x6.58 | 8 niches, abstract symbols, no statues |
| center_threnos_broken_dome | `threnos/center_threnos_broken_dome.glb` | 1776 | 900 | 8.09x8.03x3.82 | Ch2 fallen dome kit, grand scale |
| center_threnos_broken_towers | `threnos/center_threnos_broken_towers.glb` | 1492 | 752 | 10.01x5.75x8.67 | twin towers, snapped bridge |
| center_threnos_storm_rift_gate | `threnos/center_threnos_storm_rift_gate.glb` | 4776 | 2388 | 12.6x12.6x9.12 | HERO arena; RIFT_CORE special; arena set incl floor/cover |
| center_threnos_crater_rim_street | `threnos/center_threnos_crater_rim_street.glb` | 1896 | 972 | 12.2x6.21x3.54 | tilted slabs + crater bite |
| center_garden_farmhouse | `garden-rows/center_garden_farmhouse.glb` | 1268 | 636 | 6.21x6.13x5.28 | shell reuse + garden dressing |
| center_garden_ration_rows | `garden-rows/center_garden_ration_rows.glb` | 1636 | - | 7.8x4.95x1.04 | ration-garden rows with gaps |
| center_garden_communal_pot_irrigation | `garden-rows/center_garden_communal_pot_irrigation.glb` | 1260 | - | 7.26x4.58x1.58 | communal pot + Millow irrigation reuse |
| center_asha_refuge_shell | `asha/center_asha_refuge_shell.glb` | 1378 | 692 | 6.5x6.43x5.5 | sanctuary-keeper refuge |
| center_asha_defence_wall_gate | `asha/center_asha_defence_wall_gate.glb` | 1068 | 536 | 11.95x2.81x6.3 | GATE_DOORS special, walk-through |
| center_asha_meal_hall | `asha/center_asha_meal_hall.glb` | 2272 | 1148 | 8.35x8.9x5.74 | shared-meal hall dressing, open front |
| center_asha_sanctuary_grand | `asha/center_asha_sanctuary_grand.glb` | 1892 | 1004 | 7.1x8.33x5.17 | K-SANCT grand; CRYSTAL special; only white crystal |
| center_crater_market_bowl | `crater-market/center_crater_market_bowl.glb` | 1404 | 744 | 10.78x12.01x4.0 | crater bowl + stall ledges |
| center_crater_market_stalls | `crater-market/center_crater_market_stalls.glb` | 924 | - | 9.06x2.67x2.8 | stall frame reuses west_prop_market_stall language |
| center_crater_market_rift_pocket | `crater-market/center_crater_market_rift_pocket.glb` | 1304 | - | 7.72x7.1x2.88 | dangerous pocket, red warning flags |
| center_dead_forest_set | `wilderness/center_dead_forest_set.glb` | 2548 | - | 9.0x9.0x5.67 | signature dead trees x5 |
| center_crater_small | `wilderness/center_crater_small.glb` | 1040 | - | 6.71x5.25x4.15 | crater S |
| center_crater_medium | `wilderness/center_crater_medium.glb` | 1260 | - | 9.51x8.43x2.57 | crater M |
| center_crater_large | `wilderness/center_crater_large.glb` | 2272 | 1148 | 12.64x12.39x4.89 | crater L, enormous |
| center_rift_shard_clusters | `wilderness/center_rift_shard_clusters.glb` | 1408 | - | 7.83x4.64x2.8 | K-CORR grand skin |
| center_tilted_floating_ruins | `wilderness/center_tilted_floating_ruins.glb` | 1820 | 1020 | 9.23x5.7x6.23 | reality distortion, authored floats; no COL on floats |
| center_ancient_battlefield_grand | `wilderness/center_ancient_battlefield_grand.glb` | 2068 | 1076 | 10.85x6.69x3.92 | K-RUIN scale-up, shields/spears/banners, non-graphic |
| center_finale_vault_architecture | `finale/center_finale_vault_architecture.glb` | 4612 | 2308 | 11.25x15.18x6.53 | abstract rib/vault only, NO body; RIFT_CORE portal |
| center_state_corruption_receded | `states/center_state_corruption_receded.glb` | 1650 | 828 | 9.22x6.8x3.81 | absorption aftermath, faded shards + shoots |
| center_state_epilogue_memorial_garden | `states/center_state_epilogue_memorial_garden.glb` | 3264 | - | 9.4x6.72x3.56 | memorial garden, tended paths, not restored empire |
| center_state_epilogue_quiet_meal | `states/center_state_epilogue_quiet_meal.glb` | 1886 | - | 7.85x6.38x3.72 | quiet-meal table reuse |
| center_ground_ash_marble_tile | `ground/center_ground_ash_marble_tile.glb` | 24 | - | 4.04x4.05x0.2 | ground: ash-white marble |
| center_ground_crater_ash_tile | `ground/center_ground_crater_ash_tile.glb` | 24 | - | 4.04x4.05x0.2 | ground: crater ash |
| center_ground_dead_forest_tile | `ground/center_ground_dead_forest_tile.glb` | 24 | - | 4.04x4.05x0.2 | ground: dead-forest floor |
| center_ground_rift_scorched_tile | `ground/center_ground_rift_scorched_tile.glb` | 24 | - | 4.04x4.05x0.2 | ground: rift-scorched |
| center_ground_garden_soil_tile | `ground/center_ground_garden_soil_tile.glb` | 24 | - | 4.04x4.05x0.2 | ground: garden soil |
| center_ground_memorial_grass_tile | `ground/center_ground_memorial_grass_tile.glb` | 24 | - | 4.04x4.05x0.2 | ground: memorial grass/flowers |

All entries status `candidate` in `manifest.json` (id/path/tris/status + LOD1/dims/specials).
