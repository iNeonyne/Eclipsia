# Simple arena proof — 2026-12-29 (candidate only)

Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. No push/APK/publish.

## Made
- Unity scene `unity/EclipsiaProof/Assets/Eclipsia/Arena/SimpleArena.unity`
  (Unity 7000.0.0b2, builder `Assets/Eclipsia/Editor/ArenaBuilder.cs`,
  menu Eclipsia/Build Simple Arena, batchmode render exit 0, ARENA_OK).
- Pretty 2D ground: painted grass/flowers + dirt arena ellipse
  (`Arena/Sprites/arena_ground.png`), 2D house + tree cutouts, Y-sorting.
- Chibi Elyra layered (halo/cape/body/scarf separate, 8 directions,
  cell 108x162, feet pivot, scale 1.15) from
  `art/elyra-chibi-scarf-cape-layers-2026-12-29/`.
- Movement `Arena/ArenaPlayer.cs`: WASD/arrows + touch-drag, 8-dir swap,
  bob, halo lag, Y-sorting + z-depth, arena clamp. Code compile PASS;
  play-mode feel NOT RUN (screenshots are edit-mode renders at set poses).
- Dummy target + pulsing RED ellipse telegraph (`ArenaDummy`).
- M2 grey mesh variants where they fit (props only, no 3D buildings):
  lamp post, signpost, boulder, oak, banner pole, crate, barrel, stump —
  URP Lit grey, directional light. Signpost/boulder/stump GLBs copied from
  `game/assets/models/m2_ch1/` into `Assets/Eclipsia/Models/`.

## Proof
- `arena_main_1280x720.png` in-engine main shot (Elyra SE).
- `arena_numbered_proof.png` numbered: 1 arena, 2 Elyra, 3 dummy+RED,
  4 house 2D, 5 M2 grey, 6 S, 7 E, 8 NE, 9 N behind tree (sorting).
- `frame1_S.png` … `frame4_N_behind_tree.png` direction/sorting frames.

## Honest flaws / NOT RUN
- Ground/house/trees/dummy are procedural candidate art, not final;
  house front-on, trees lollipop, arena ellipse plain.
- M2 grey props are dark/flat, front-elevation in a top-down scene;
  crate/barrel read as grey blocks; oak/banner cropped at edge.
- Elyra ~130px in shot, black outfit merges; halo diamond purple;
  animation is direction swap + bob only, no limb stride frames in scene.
- Sorting: sprite Y-order + z-depth; frame 9 shows Elyra occluded by
  front tree. Roof/canopy fade, collision, combat, camera follow NOT RUN.
- Device/POCO/FPS/touch/playtest, APK: NOT RUN. User look verdict owed.
- Beta quirk found: reimporting sprites after creating renderers made
  every sprite sample the ground texture; builder preloads/imports all
  sprites first, per-renderer Sprites/Default material, warmup renders
  for URP Lit first-frame black.
