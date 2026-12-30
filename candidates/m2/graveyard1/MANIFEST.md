# m2graveyard1 — candidate only, NOT sent shared
Maker QC **45/60 = 75.0 AT75** (variety 9 · silhouette 8 · palette/style 7 ·
scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look Neonyne's,
independent QC owed, in-engine/Robert-K pipeline NOT RUN. No raw/spend/publish/push/integration.

## Contents
42 GLBs, 9,254 tris total. Metres, +Y, base y=0, facing -Z, vertex colours, flat shading.
- **30 reused envkit2 verbatim** (byte-identical copies, hash-checked): trees/bushes/rocks/
  grass/flowers/ground patches/path stones/pebbles/stump/log/fern/mushrooms.
- **12 new graveyard meshes**: grave_stone_round_a 174t, grave_stone_cross_b 150t,
  grave_stone_slab_c 132t (leaning), grave_obelisk_d 108t, grave_crypt_e 522t (gable roof,
  arched door, round+side lit windows, steps, urns), grave_fence_iron_f 330t (2.4m run),
  grave_gate_arch_g 514t (pillars, plaques, hanging lanterns, open leaves, crest),
  grave_wall_stone_h 216t (irregular top), grave_lantern_post_i 143t,
  grave_dead_tree_j 1018t (bare branches, hanging lantern), grave_statue_angel_k 534t,
  grave_mound_l 429t (flower mound + stone).
- `scene_placements.json` 123 placements: crypt hero back-centre, gate arch foreground on
  S path, angel + obelisk mid, jittered headstone clusters (irregular, off-path), iron fence
  runs, stone walls, 5 lantern posts, dead trees, pine/oak/birch frame, ground variation.
- `proof_scene_480x270_day.png` / `_night.png` (lantern pools + moon), `preview_sheet.png`
  (42 numbered, NEW marked), `anchors.json` (collision cylinders/walkthrough, crypt door/
  window + gate/lantern anchors, LOD1 notes — no LOD meshes), `stats.json`, `m2_graveyard1.py`.

## Verified
All 42 GLBs re-parsed post-write (magic/length/tri-count match). Visually checked day+night
480x270: crypt door/roof, gate, fence, stones, angel, lanterns read; dense calm, no checker/
slab ground (faceted variation + worn path/forecourt). Iterated 3x: lightened ground, shrank
crypt roof, rotated fronts to camera, fixed round-cap orientation, calmed night pools.

## Fails / NOT RUN
Procedural Python forms (not Marmor/Blender); dead-tree branches blob-chain, angel merges with
stones at 480, crypt roof still broad slab, ground top band flat olive, inscription lines
formulaic, vertex-colour only (no textures), painter-sort proof with composite backdrop/
shadows/night pools — not Robert-K pipeline. COL/LOD untested, scale vs Elyra/house and
beside-real Robert-K NOT RUN, rig/anim n/a static. Candidate only.
