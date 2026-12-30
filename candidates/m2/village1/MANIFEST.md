# m2village1 candidate
QC 46/60 = 76.7 maker-QC only (vs 75), style-fit blocker, look Neonyne.

- Bent lane west→square→east, well at square centre, 8 houses clustered facing lane/square
- 188 placements, 35 kit assets (kit/ copies + placement.json refs), ground village_ground.glb
- Organic ground: irregular meadow patches, cobble-fan square, wobbly lane ribbon; no grid/checker/slab
- 480x270 day+night + preview_2x; metres +Y, kit front -Z

Fails:
- reused kit geometry carries house/env/props fails (procedural, vertex-colour only)
- ground patches flat-shaded fans, no texture/AO/shadows in proof
- painter-sorted ortho render, no engine light; night glow composite
- placement collision/Y-sort not engine-tested; LOD/COL from kit untested in scene
- saturated green/teal kit tris tinted muted-olive in assembled scene only; kit GLB copies unchanged
- look Neonyne verdict, independent QC owed; candidate only
