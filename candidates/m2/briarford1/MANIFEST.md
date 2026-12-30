# m2briarford1 candidate
QC 46/60 = 76.7 maker-QC only (vs 75), style-fit blocker, look Neonyne.

- Briarford town: bent lane west gate → market green (well + market cross) → ford crossing + foot bridge on east river, watermill NE, south branch
- 10 clustered houses (inn/smithy/elder/cottages/mill) facing lane/square, stalls/carts/lamps/gardens/fences
- 231 placements, 45 assets (reused GLBs verbatim sha256-checked + new mill/cross/ground)
- Organic ground: irregular meadow patches, cobble-fan square, wobbly lane ribbons, stream+millpond; no grid/checker/slab
- proof_scene_480x270 day+night + preview_sheet/preview_2x; metres +Y base y=0, front -Z
- anchors.json collision/walk/mill-wheel proposals; stats.json tris/verify

Fails:
- procedural Python (not Marmor/Blender); reused kit geometry carries house/env/props fails, vertex-colour only
- mill roof stepped shingle rows, wheel rims/paddles boxy and small in proof; square/well partly obscured by stalls/props at 480x270; no wheel animation anchor tested
- ground/stream patches flat-shaded fans/ribbons, water opaque no anim/reflection; no texture/AO/shadows in proof
- painter-sorted ortho render, no engine light; night glow composite
- placement collision/Y-sort not engine-tested; kit LOD/COL untested in scene, new meshes no LOD
- saturated green/teal kit tris tinted muted-olive in assembled scene only; kit GLB copies unchanged (sha256-verified)
- scale vs Elyra, beside-real Robert-K, in-engine NOT RUN; look Neonyne verdict, independent QC owed; candidate only
