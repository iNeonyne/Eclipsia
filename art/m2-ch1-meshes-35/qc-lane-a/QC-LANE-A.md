# M2 Chapter 1 meshes — Lane A independent QC (2026-12-29)

Candidate only. No integration, no push, user look verdict pending.

## Package
- Zip contained 35 `west_prop_*` GLBs + 1 extra `test_crate.glb` (36 total), 36 grey + 36 wire previews, 36 `.marmor` scripts, `preview_first10.png`, README.
- **No manifest in zip** (no tris/dims/COL/QC% table). Only 9 maker QC jsons (nature/farm batch). Lane A generated `manifest-lane-a.csv/.json` from the GLBs.
- The 9 maker QC jsons match GLBs exactly (tris + dims), WT ok, NM=0.

## Independent GLB checks (all 35)
- Visual tris 140–870: all inside 100–900 budget. PASS
- COL node present in all 35 (12–164 tris). PASS, except window_frame COL 164 tris is wasteful vs 218 visual; door COL 70.
- Base origin: visual minY = 0.000 for all 35 (glTF Y-up). PASS
- Mesh only: 0 textures, 0 images in all 35. PASS. 8 furniture GLBs have no material at all (default white); rest single `grey` material.
- Floating: bbox-contact check found 0 detached floating components. PASS at bbox level; exact contact not proven.
- Grey+wire previews present for all 35. PASS. Note shelf/door front previews show the back/solid side — orientation in preview is misleading, mesh itself has shelves.

## Visual / game-size (128px thumbs + quad sheets)
- Town/market (7): PASS silhouette. Barrel leaning plank contact unclear in side view.
- Furniture (8): PASS except door is a plain slab (weak detail) and window COL waste. Shelf reads solid in preview (back view).
- Nature/farm (9): bush reads as rock at game size (FAIL identity), hay_bale reads as smooth barrel/drum (FAIL identity), tree canopy faceted blobs (weak). Rest PASS.
- Shrine/ruin (6): PASS. Broken arch black band segment visible.
- Village (5): PASS. Well accessories bucket hangs on rope, contact reads ok.

## Verdict
- Technical: PASS (budget/COL/base/mesh-only/previews).
- Package: FAIL manifest missing; M2 "35/35 >=90% QC" claim not verifiable from zip alone.
- Visual identity: 32/35 PASS, bush + hay_bale FAIL, door weak. Below a clean 90% visual bar if door counted (32/35 = 91% identity, but manifest leg fails).
- NOT RUN: in-engine import, COL behaviour in Blazium, LOD, texture/UV, device, user look verdict.
