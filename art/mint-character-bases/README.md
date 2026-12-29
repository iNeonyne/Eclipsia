# Mint character base meshes — candidate bases only

Downloaded 2026-12-29. No character modelling/customizing done. Not integrated, not final.

## Licence

All four models: **CC0 1.0 Universal** (Mint free library) — commercial use allowed, no account, no attribution required, modify/redistribute allowed. Verified on Mint model/collection pages 2026-12-29:
- Collection: https://mint.gg/free-3d-base-mesh-models ("All models in Mint's free 3D model library are released under CC0 1.0 public domain")
- Anime Boy page: https://mint.gg/free-3d-models/anime-boy-base-mesh ("Free under CC0 1.0: no account, no attribution, commercial use allowed")

Plain GLB download is static/unrigged (verified: no armature in any file). Mint's separate rigged/motion file was NOT taken (one free per visitor / paid pack — no spend).

## Files

| # | Model | Page slug | GLB bytes | Tris (page = measured) | Size in Blender (m) | SHA-256 |
|---|-------|-----------|-----------|------------------------|---------------------|---------|
| 1 | Anime Boy Base Mesh | anime-boy-base-mesh | 1,250,100 | 19,652 | 0.819 × 0.307 × 1.901 | 12013e4fb63a675fd7e5630a097cc8222aafc2767168981846c822b7640f2d01 |
| 2 | Child Base Body Mesh | child-base-body-mesh | 1,508,200 | 19,234 | 1.068 × 0.444 × 1.896 | b67736cdb75d17cc77274047a5c4edd0d612df31053dd8772bf60fe3b49bbc41 |
| 3 | Teen Boy Base Mesh | teen-boy-base-mesh | 1,414,228 | 19,940 | 0.947 × 0.366 × 1.902 | 85a03fc99eedf528b140b6c1ad5401d3feac8f7e0054fe48267126b62237ba2d |
| 4 | Girl Base Body Mesh | girl-base-body-mesh | 1,442,672 | 19,852 | 1.114 × 0.412 × 1.899 | 7453aa44b5b26bab7da0187d7ff0ec9fbe82f55d53b6b5189a822f4c83b76774 |

Download URL pattern: `https://mint.gg/free-3d-models/download/<slug>.glb`
Anime Girl base (Elyra's) already local at `../mint-anime-base/anime-girl-base-mesh.glb`, not re-downloaded.

## Notes / honest limits

- Each: 1 mesh, all-triangle, origin centre, feet z≈−0.95 in Blender, faces −Y.
- **All ~1.90 m tall as delivered, including Child and Girl** — proportions differ, height does not. Scale must be fixed per character before use.
- Fused tee/shorts shell like the Anime Girl base (visible in renders); bald, socket eyes.
- ~19k tris each is heavy for many NPCs; retopo/decimate owed before game use.
- Child/Teen/Girl are "realistic" style per Mint collection, Anime Boy is stylized — style match vs Elyra not yet judged.
- Grey-wire sheet: `mint_bases_grey_wire_numbered.png` (Blender CLI Cycles, same renderer/light as Elyra base; script `render_bases.py`, stats `stats.json`).
- NOT RUN: user look verdict, rig, retopo, UV/texture, in-engine, device.
