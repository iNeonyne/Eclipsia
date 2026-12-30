# isotiles3 — seamless iso ground autotile set (candidate only)
Look verdict Neonyne's, independent QC owed, beside-real Cainos NOT RUN, in-engine NOT RUN. Do not integrate.
Method honest: art source = isodecals5 seamless textures (image-gen) + isotiles2 water tile crop;
Pillow/numpy construction only (iso-foreshorten squash, period seamlessize, phase sampling,
vertex-bit autotile mask blending with periodic wobble noise, grade). No hand pixel,
no Pixel Snapper/Unfaker, no raw Cainos/store PNGs, no spend/push/publish.
Dirt texture graded browner (source reads grassy, mean close to grass); water desaturated grey-teal.

## Set
- 244 tiles 128x64 true 2:1 diamonds, NO outline, NO slabs/sides, binary alpha, 4096px/diamond exact partition (0 holes/0 overlap in lattice test).
- Full: grass/grass2/dirt/cobble/water. Transitions (14 vertex combos each): grass-dirt, grass-cobble, dirt-cobble, grass-water (sandy bank + foam line).
- Every tile in 4 phases p00/p10/p01/p11. Placement rule in autotile.json: phase=(col%2,row%2),
  bits NESW = material at diamond vertices. Texture period 256x128 (textures/ included).
  Correct phase = texture + boundary wobble globally continuous across edges. Wrong phase breaks seams (control below).
- proof_numbered_1x.png (full x phases + each pair 14 at phase00), preview_2x.png (insitu centre 2x),
  insitu_1280x720.png day + insitu_night_1280x720.png night still-light: river west, cobble plaza,
  bent dirt paths, 328 isodecals4 decals off-grid dense overlay (hide grid),
  311 tiles placed, 81 transition,
  9 triple-junction fallback (majority full tile).

## Seam measurement (mean abs colour diff)
Texture period seam vs interior adjacent-pixel baseline: see stats.json.
Edge straddle (pixel pairs crossing shared edge, correct phase) vs wrong-phase control: see stats.json.
Correct-phase straddle should read at interior-baseline level, not as a seam line.

## QC 45/60 = 75.0 AT75 maker-QC only
seamless 8/10, hide-grid 7/10, autotile coverage 7/10, palette/style 7/10, geometry/iso 8/10, pack/proof 8/10.
Water texture flattened (low-frequency baked diamond shading removed, ripple detail kept on flat
grey-teal base) — construction disclosed, water reads flat/static.
Pass: true 2:1 no outline/slabs; all 4 edge directions + corners covered per pair (vertex-bit set);
phase system makes texture/mask continuous; grid does not read in insitu under dense overlay;
muted olive/brown/grey-teal direction; self-contained pack + placement JSON.
Honest fails: vertex-material semantics (material lives at vertices, not cells — engine must adopt
or convert); triple junctions (>2 materials at one tile) not covered, fallback used in proof;
no dirt-water / cobble-water / grass2 transitions; texture repeat period 256x128 may read on large
bare areas without overlay; cobble stones foreshortened ellipses; dirt/grass still close in value;
boundary blend is soft/Pillow-constructed, painterly-soft 1x, not hand-pixelled edge detail;
water static (no flow frames in this pack); scale vs 48px / in-engine NOT RUN; beside-real Cainos NOT RUN.
