# Lane 3 — Props/Veg (iso) candidate
Candidate only. Final art 0, Gate 1A 0/18, device/user verdict NOT RUN, no self-QC (independent QC owed).
No commit/push/spend. Art image-gen only (`raw/` 3 magenta sheets); scripts cleanup/proof only
(key/despill/split/component-trim/mute/resize/anchors/proof in `make.py`).
Locks: 2:1 iso, diamond footprints (64x32 native/tile), SE lit / SW dark, Cainos muted,
outline #4F2913 target, 48px family (Elyra scale ref in proofs, display 2x).

## Kept/verified v4
17 sprites copied unchanged from `iso-props-v4-iso-audit` (QC78 per lane brief; its README
records QC76 + graves/signpost fix, re-QC owed — discrepancy for QC lane to resolve).
Verified: all 17 present, sizes/anchors carried into `anchors.json`.

## Baked-slab blend fix
v4 trees/bushes/stall/well/graves/sacks carry baked diamond dirt/grass slabs that clash
with terrain. New image-gen `*_noslab` variants (8) have no ground slab and sit on any
terrain — proofs place them across grass/dirt/stone/corruption zones to show blend.
Originals kept as variants. `grave_noslab` still had a small grass diamond; foot trimmed
in cleanup, slight flat foot remains (defect). `tree_large_noslab` is a single-tree redo
(sheet cell cropped its canopy), shorter/wider than v4 (86x86 vs 82x110).

## New missing props (12, image-gen sheet1)
Market clutter: market_pots, market_rug_produce, market_hay_cart, market_stall_small
(bench prompt returned a small stall — kept as stall variant, bench still missing).
Corruption: corruption_crystal, corruption_crater (flat walkable decal, feathered edge),
corruption_dead_tree, corruption_thorn_bush.
Rocks/sanctuary/crystal: rocks_mossy, sanctuary_altar (candle), sanctuary_broken_pillar,
crystal_blue_mushroom.

## Per-role coverage (10 roles)
1. stall: stall, stall_noslab, market_stall_small
2. graves: grave_round, grave_broken, grave_noslab
3. trees: tree_large(+noslab), tree_orchard(+noslab), corruption_dead_tree
4. bushes: bush(+noslab), bush_flower(+noslab), corruption_thorn_bush
5. fences: fence_ne, fence_nw, fence_corner
6. barrels/crates: barrels, crates
7. well: well, well_noslab
8. signposts: signpost (single variant only)
9. lantern-posts: lantern (light_anchor in anchors.json; single variant)
10. market-clutter: sacks_basket(+noslab), woodpile, market_pots, market_rug_produce, market_hay_cart
Plus corruption/crater, rocks, sanctuary, crystal variants above. Total 37 sprites.

## Anchors / collision / Y-sort / occlusion (`anchors.json`, all 37)
- anchor = bottom-centre; ysort = anchor_y + elev*32 (footprint south corner).
- Collision polygons relative to anchor, native px: diamond for most; trunk_circle for
  trees (canopy walk-under), post_circle for lantern/signpost, flat_decal_walkable
  (no collision) for rug + crater.
- Fence edge collision FIX: fence_ne/fence_nw collide as a thin strip along the tile's
  NE/NW diamond edge (not the full diamond), so Elyra can walk the tile interior up to
  the fence line; a gate = omit that tile's fence. fence_corner = two edge strips.
- light_anchor: lantern, sanctuary_altar, corruption_crystal/crater, crystal_blue_mushroom,
  corruption_dead_tree (night pools in proof; engine: fake pools, ≤8 real lights).
- Occlusion (Elyra never disappears): when Elyra's anchor is behind/NW of a tall prop and
  overlaps it, fade prop to alpha 0.55 (or Elyra outline ghost); collision unchanged.
  Rule recorded per-sprite in anchors.json; engine implementation NOT RUN.

## Proofs
`proof_day_1280x720.png`, `proof_night_1280x720.png` — noslab variants on mixed terrain,
Elyra centre scale ref, night grade + lantern/altar warm pools + corruption/crystal glow.
Proof-grade only (flat checker terrain, ellipse contact shadows).

## Known defects (pre-QC)
- New sheets brighter/more saturated than Cainos anchor; muted 0.80 in cleanup, QC to judge.
- Trees/bushes still read partly front-on (canopy symmetry); trunks/roots ground them iso.
- Bench missing (became stall); signpost/lantern single variants; fence pickets tall vs Elyra (v4).
- Magenta fringe despilled; faint edge tint may remain on sanctuary/dead-tree at 2x.
- grave_noslab flat foot; crater decal edge hard vs terrain autotile (blend in engine).
- Occlusion fade, fence-edge collision, night pools: specified/proofed, NOT engine-tested.

## QC fix pass (2026-12-30, vs QC-lane3-4 lane3 74/style77 FAIL)
Candidate only. Final art 0, Gate 1A 0/18, user verdict/device/integration NOT RUN, no self-QC, no commit/push/spend.
Art image-gen only (`raw/fix1/` sheet); `fix_qc.py` cleanup/proof/anchors only. Pre-fix sprites/proofs in `sprites/variant-pre-fix/` (grave_round/broken restored from v4 audit copies; crater/dead-tree/crystal/mushroom/proof variants are first-fix-pass copies after a rerun overwrite — originals remain regenerable from earlier raw sheets via make.py).
- Anchors/collision re-derived, ONE convention: anchor = footprint SOUTH corner; collision diamond south vertex AT anchor (0,0), nothing south of anchor; rx = visual base half-width (stall 30, well 26, altar 24, hay-cart 30, pillar 20, small props 12-22, trunk 9-10, post 7) — old whole-tile/128px 2x2 invisible walls gone, hay-cart/pillar arithmetic fixed. Rug walkable + basket blockers noted; crater walkable.
- Fences: collision strip lies ON picket feet line (ne slope -1/2, nw +1/2, corner two strips to south post); placement offsets to tile edges in anchors.json.
- Regen image-gen: grave_round/broken/noslab (iso 3/4, side thickness visible, no slab; broken dirt foot trimmed in cleanup), corruption_dead_tree (bare gnarled, no purple canopy smear), bench NEW (64x51, was missing), corruption_crater soft feathered-alpha decal (112x64, muted), corruption_crystal muted violet, crystal_blue_mushroom muted slate (reads crystal cluster more than mushroom — defect for QC).
- Occlusion: fade 0.55 + Elyra ghost ONLY for tall props (stall/tree/well/lantern/signpost/pillar/hay-cart/dead-tree); flat/low = none. `proof_occlusion.png`: Elyra behind stall + tree faded/ghosted vs in-front opaque. Engine implementation NOT RUN.
- Proofs redone natural ground + bent path, warm-brown contact shadows (no checkerboard/black ellipses), Elyra 48px.
- Still owed: signpost/lantern single variants, fence picket density, independent re-QC + user verdict.
