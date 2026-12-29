# Elyra head only — CC0 anime base mesh sculpt

Reference: `~/workspace/user/files/1000536375_7_lp0r.jpg`
Base: Mint "Anime Head Base Mesh", **CC0 1.0**, free/no account — see
`base-mesh/SOURCE-LICENSE.md` (source, SHA-256, license quotes).
Scope: head only (face, white bob, red eyes, gold halo, neck/purple scarf cowl). No body.

## Files
- `base-mesh/anime-head-base-mesh.glb` + `base-mesh/SOURCE-LICENSE.md`
- `build_head_basemesh.py` — import + sculpt deform (crop bust, compress cranium,
  taper jaw, flatten face/nose) + original hair/eyes/halo/scarf + ortho renders
- `elyra_head_basemesh_v8.blend` — final scene (66 objects)
- `renders-basemesh/v8/head_{front,right,left,back,threequarter}.png`, `contact_sheet.png`
- `checks-basemesh/check_v8.png` — reference (top) vs render (bottom)
- Iteration renders/checks v1–v7 kept (`renders-basemesh/`, `checks-basemesh/`)

## Iterations (check each time vs reference)
v1 overexposed/chibi eyes → v2 exposure/eyes/hair height → v3 eyelid/fringe/scarf fixes
→ v4 strands buried/faceted fringe → v5 strand radius/subdiv/skin → v6 eye rework
(iris fills, no lower lash), hair emission → v7 voxel remesh (broke skin material, rejected)
→ **v8 final** (v6 + denser hair cap, narrower strand range, no nose tick).

## Verdict: FAIL vs 1:1 (honest), better face than procedural head
Reads as Elyra front: pale pointed-chin face from base mesh, red anime eyes, silver bob
silhouette, gold halo, purple scarf. Not 1:1: hair strand clumps read as fins/icicles in
profile/back (reference = smooth painted strands), fringe edge wavy, base-mesh surface
speckle/dents on face, scarf is a cowl donut not draped cloth, halo is a line in side
view (true ring; reference drawing shows ellipse in all views), back neck skin shows
below hair hem.
Next step to close gap: hand-sculpt hair as merged strand mesh + face cleanup sculpt in
Blender GUI, or accept stylised head. User look verdict pending.
