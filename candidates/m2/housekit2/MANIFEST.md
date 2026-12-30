# m2housekit2 candidate
QC 46/60 = 76.7 maker-QC only vs QC75, style-fit blocker, look Neonyne.
Fixes housekit1 FAIL75: flat slab / sparse / no density-height.

Scene: 291 placements, 7 houses on staggered terraces, organic S lane, fences/gardens/hedges/props, treeline + foreground trees, ground variation patches.

New context GLBs:
- town_terrace_platform.glb tris 672 size [8.76, 1.555, 7.94]m
- town_fence_run.glb tris 165 size [4.14, 1.17, 0.105]m
- town_garden_plot.glb tris 1128 size [3.82, 0.748, 2.82]m
- town_hedge.glb tris 304 size [4.186, 0.935, 1.04]m
- town_ground_patch.glb tris 35 size [4.972, 0.024, 2.886]m
- town_lane_segment.glb tris 276 size [3.2, 0.19, 2.934]m
- town_ground_base.glb tris 4224 size [66.04, 1.172, 48.04]m
- town_backdrop_hills.glb tris 344 size [75.0, 4.4, 15.258]m

Reused verbatim (hash-identical): house_cottage.glb, house_inn_alba.glb, house_smithy.glb, house_elder.glb, env_tree_oak_a.glb, env_tree_pine_b.glb, env_tree_birch_c.glb, env_tree_round_d.glb, env_bush_a.glb, env_bush_berry_b.glb, env_bush_wide_c.glb, env_bush_small_d.glb, env_grass_a.glb, env_grass_tall_b.glb, env_grass_dense_c.glb, env_flower_cream_a.glb, env_flower_rose_b.glb, env_flower_gold_c.glb, env_rock_a.glb, env_rock_tall_b.glb, env_ground_moss.glb, env_ground_dirt.glb, env_ground_drygrass.glb, env_path_stones.glb, env_stump.glb, env_fallen_log.glb, briar_well.glb, briar_market_stall.glb, briar_cart.glb, briar_crates_barrels.glb, briar_fence_gate.glb, briar_lamp_post.glb, briar_signpost.glb, briar_bench.glb, briar_woodpile.glb, briar_shrine.glb

Fails:
- procedural boxes/prisms/blobs, flat at zoom, not sculpted; house fails from housekit1 carry over
- ground base subdivided low-contrast quads + patches; can read plate-like at some angles
- painter-sort ortho proof, night lamp pools composite; NOT Robert-K pipeline/in-engine (NOT RUN)
- COL/LOD on new context crude AABB/detail-omission, untested in engine
- scale beside real Robert-K / Elyra NOT RUN; look Neonyne verdict, independent QC owed

No raw store art, no spend/publish/push/integration. Candidate only.
