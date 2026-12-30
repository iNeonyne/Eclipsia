# m2briarslice1 — Briarford Chapter 1 slice composition kit

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Composition kit: GLBs reused VERBATIM from existing M2 kits (sha256-verified,
labelled below) except slice_ground.glb, newly authored in-lane as the directed
checker-ground/blank-foreground fix. Python composition/render
(disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Embedded LOD1/COL kept inside source GLBs;
separate _LOD1/COL_ siblings copied where the source kit shipped them that way.

## Contents
- 47 unique visual assets, 80 files copied verbatim, 63 placements,
  39,789 scene tris (visual mesh 0 per placement).
- Zones (placements): {'ground': 1, 'height': 5, 'houses': 6, 'well': 8, 'quest': 3, 'market': 7, 'street': 11, 'garden': 4, 'forest_edge': 18}. Houses/shopfront back row (tall house raised on
  height_foundation_b, y=0.95), well plaza centre, market stalls flanking, street
  foreground (lamps/bunting/cart/handcart/crates/barrels), height pieces
  (terrace/retaining/stone stairs/cliff), forest edge both sides (oak/pine/birch/
  round trees, shrine, Briarford signpost, bushes/rocks/flowers/log/fences),
  garden hedge/bed/apple tree by the houses. NEW organic slice_ground (jittered facet discs, bent cobble lane foreground->well->houses,
  market/forest branches, jittered well ring, dirt patches/tufts — directed fix, no checker
  ground, no blank foreground; open street camera, house fronts only).
- scene_placements.json: integration-ready (id/asset/source_pack/zone/x/y/z/ry/scale).
- anchors.json: world anchors (spawn, well, quest board/marker, markets, inn/raised
  doors, stairs bottom/top, forest gates, lamp glow points).
- stats.json: per-file source/sha256/tris/size/anchors. Proof day+night 480x270,
  preview_sheet.png (12 key assets). Source m2_briarslice1.py (also at workspace root).

## Reuse (verbatim, sha256 match verified)
- wellplaza1_briar_well.glb ← m2wellplaza1/briar_well.glb (visual, sha256 match)
- wellplaza1_plaza_bench.glb ← m2wellplaza1/plaza_bench.glb (visual, sha256 match)
- wellplaza1_plaza_planter.glb ← m2wellplaza1/plaza_planter.glb (visual, sha256 match)
- wellplaza1_plaza_notice_board.glb ← m2wellplaza1/plaza_notice_board.glb (visual, sha256 match)
- wellplaza1_plaza_bunting.glb ← m2wellplaza1/plaza_bunting.glb (visual, sha256 match)
- wellplaza1_plaza_buckets.glb ← m2wellplaza1/plaza_buckets.glb (visual, sha256 match)
- briarstreet1_briar_house_cottage.glb ← m2briarstreet1/briar_house_cottage.glb (visual, sha256 match)
- briarstreet1_briar_house_tall.glb ← m2briarstreet1/briar_house_tall.glb (visual, sha256 match)
- briarstreet1_briar_house_wide.glb ← m2briarstreet1/briar_house_wide.glb (visual, sha256 match)
- briarstreet1_briar_house_narrow.glb ← m2briarstreet1/briar_house_narrow.glb (visual, sha256 match)
- briarstreet1_briar_shopfront.glb ← m2briarstreet1/briar_shopfront.glb (visual, sha256 match)
- briarstreet1_briar_lamp.glb ← m2briarstreet1/briar_lamp.glb (visual, sha256 match)
- briarstreet1_briar_fence_run.glb ← m2briarstreet1/briar_fence_run.glb (visual, sha256 match)
- briarstreet1_briar_tree.glb ← m2briarstreet1/briar_tree.glb (visual, sha256 match)
- market1_market_stall_produce.glb ← m2market1/market_stall_produce.glb (visual, sha256 match)
- market1_market_stall_bread.glb ← m2market1/market_stall_bread.glb (visual, sha256 match)
- market1_market_stall_cloth.glb ← m2market1/market_stall_cloth.glb (visual, sha256 match)
- market1_market_stall_pottery.glb ← m2market1/market_stall_pottery.glb (visual, sha256 match)
- market1_market_crate_stack.glb ← m2market1/market_crate_stack.glb (visual, sha256 match)
- market1_market_barrels.glb ← m2market1/market_barrels.glb (visual, sha256 match)
- briarprops1_briar_cart.glb ← m2briarprops1/briar_cart.glb (visual, sha256 match)
- briarprops1_briar_handcart.glb ← m2briarprops1/briar_handcart.glb (visual, sha256 match)
- briarprops1_briar_crate_stack.glb ← m2briarprops1/briar_crate_stack.glb (visual, sha256 match)
- briarprops1_briar_barrel_cluster.glb ← m2briarprops1/briar_barrel_cluster.glb (visual, sha256 match)
- briarprops1_briar_sack_pile.glb ← m2briarprops1/briar_sack_pile.glb (visual, sha256 match)
- signkit1_sign_signpost_multi.glb ← m2signkit1/sign_signpost_multi.glb (visual, sha256 match)
- signkit1_sign_quest_marker_shard.glb ← m2signkit1/sign_quest_marker_shard.glb (visual, sha256 match)
- signkit1_sign_shop_inn.glb ← m2signkit1/sign_shop_inn.glb (visual, sha256 match)
- heightkit1_height_foundation_b.glb ← m2heightkit1/height_foundation_b.glb (visual, sha256 match)
- heightkit1_height_foundation_b_LOD1.glb ← m2heightkit1/height_foundation_b_LOD1.glb (lod1, sha256 match)
- heightkit1_COL_height_foundation_b.glb ← m2heightkit1/COL_height_foundation_b.glb (col, sha256 match)
- heightkit1_height_terrace_a.glb ← m2heightkit1/height_terrace_a.glb (visual, sha256 match)
- heightkit1_height_terrace_a_LOD1.glb ← m2heightkit1/height_terrace_a_LOD1.glb (lod1, sha256 match)
- heightkit1_COL_height_terrace_a.glb ← m2heightkit1/COL_height_terrace_a.glb (col, sha256 match)
- heightkit1_height_retaining_curve.glb ← m2heightkit1/height_retaining_curve.glb (visual, sha256 match)
- heightkit1_height_retaining_curve_LOD1.glb ← m2heightkit1/height_retaining_curve_LOD1.glb (lod1, sha256 match)
- heightkit1_COL_height_retaining_curve.glb ← m2heightkit1/COL_height_retaining_curve.glb (col, sha256 match)
- heightkit1_height_stairs_stone.glb ← m2heightkit1/height_stairs_stone.glb (visual, sha256 match)
- heightkit1_height_stairs_stone_LOD1.glb ← m2heightkit1/height_stairs_stone_LOD1.glb (lod1, sha256 match)
- heightkit1_COL_height_stairs_stone.glb ← m2heightkit1/COL_height_stairs_stone.glb (col, sha256 match)
- heightkit1_height_cliff_b.glb ← m2heightkit1/height_cliff_b.glb (visual, sha256 match)
- heightkit1_height_cliff_b_LOD1.glb ← m2heightkit1/height_cliff_b_LOD1.glb (lod1, sha256 match)
- heightkit1_COL_height_cliff_b.glb ← m2heightkit1/COL_height_cliff_b.glb (col, sha256 match)
- forestch1_forestch_oak_a.glb ← m2forestch1/forestch_oak_a.glb (visual, sha256 match)
- forestch1_forestch_oak_a_LOD1.glb ← m2forestch1/forestch_oak_a_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_oak_a.glb ← m2forestch1/COL_forestch_oak_a.glb (col, sha256 match)
- forestch1_forestch_pine_b.glb ← m2forestch1/forestch_pine_b.glb (visual, sha256 match)
- forestch1_forestch_pine_b_LOD1.glb ← m2forestch1/forestch_pine_b_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_pine_b.glb ← m2forestch1/COL_forestch_pine_b.glb (col, sha256 match)
- forestch1_forestch_birch_c.glb ← m2forestch1/forestch_birch_c.glb (visual, sha256 match)
- forestch1_forestch_birch_c_LOD1.glb ← m2forestch1/forestch_birch_c_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_birch_c.glb ← m2forestch1/COL_forestch_birch_c.glb (col, sha256 match)
- forestch1_forestch_round_d.glb ← m2forestch1/forestch_round_d.glb (visual, sha256 match)
- forestch1_forestch_round_d_LOD1.glb ← m2forestch1/forestch_round_d_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_round_d.glb ← m2forestch1/COL_forestch_round_d.glb (col, sha256 match)
- forestch1_forestch_bush_berry_b.glb ← m2forestch1/forestch_bush_berry_b.glb (visual, sha256 match)
- forestch1_forestch_bush_berry_b_LOD1.glb ← m2forestch1/forestch_bush_berry_b_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_bush_berry_b.glb ← m2forestch1/COL_forestch_bush_berry_b.glb (col, sha256 match)
- forestch1_forestch_rock_tall_b.glb ← m2forestch1/forestch_rock_tall_b.glb (visual, sha256 match)
- forestch1_forestch_rock_tall_b_LOD1.glb ← m2forestch1/forestch_rock_tall_b_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_rock_tall_b.glb ← m2forestch1/COL_forestch_rock_tall_b.glb (col, sha256 match)
- forestch1_forestch_flower_patch.glb ← m2forestch1/forestch_flower_patch.glb (visual, sha256 match)
- forestch1_forestch_flower_patch_LOD1.glb ← m2forestch1/forestch_flower_patch_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_flower_patch.glb ← m2forestch1/COL_forestch_flower_patch.glb (col, sha256 match)
- forestch1_forestch_shrine.glb ← m2forestch1/forestch_shrine.glb (visual, sha256 match)
- forestch1_forestch_shrine_LOD1.glb ← m2forestch1/forestch_shrine_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_shrine.glb ← m2forestch1/COL_forestch_shrine.glb (col, sha256 match)
- forestch1_forestch_signpost_briarford.glb ← m2forestch1/forestch_signpost_briarford.glb (visual, sha256 match)
- forestch1_forestch_signpost_briarford_LOD1.glb ← m2forestch1/forestch_signpost_briarford_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_signpost_briarford.glb ← m2forestch1/COL_forestch_signpost_briarford.glb (col, sha256 match)
- forestch1_forestch_fallen_log.glb ← m2forestch1/forestch_fallen_log.glb (visual, sha256 match)
- forestch1_forestch_fallen_log_LOD1.glb ← m2forestch1/forestch_fallen_log_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_fallen_log.glb ← m2forestch1/COL_forestch_fallen_log.glb (col, sha256 match)
- forestch1_forestch_fence_segment.glb ← m2forestch1/forestch_fence_segment.glb (visual, sha256 match)
- forestch1_forestch_fence_segment_LOD1.glb ← m2forestch1/forestch_fence_segment_LOD1.glb (lod1, sha256 match)
- forestch1_COL_forestch_fence_segment.glb ← m2forestch1/COL_forestch_fence_segment.glb (col, sha256 match)
- briargarden1_garden_hedge_run.glb ← m2briargarden1/garden_hedge_run.glb (visual, sha256 match)
- briargarden1_garden_bed_flower.glb ← m2briargarden1/garden_bed_flower.glb (visual, sha256 match)
- briargarden1_garden_apple_tree.glb ← m2briargarden1/garden_apple_tree.glb (visual, sha256 match)
- slice_ground.glb ← new_in_lane/slice_ground.glb (visual_new, sha256 match)

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Composition of procedural Python source kits; all source fails carry over
  (vertex-colour only, no textures/UV, stepped shingles/timber/cobbles).
- Ground is flat overlapping discs (no modelled terrain relief); lane/ring cobbles
  can read noisy at 480x270 and disc edges show at glancing angles.
- Raised-house/foundation and stairs/terrace alignment is by placement numbers,
  not walked/verified; collision/Y-sort/LOD switching untested.
- Painter-sort software proof, composite shadows/glow, night is a grade + glow
  pools, not engine light. No animation; bunting/notice text static.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
