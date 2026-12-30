# m2mine1 — M2 mine/cave biome candidate

**QC46/60 = 76.7 ABOVE75 maker-QC only**, candidate only, **not sent shared**.
Look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No raw store art, no spend/publish/push/integration. Python-authored GLBs
(not Marmor/Blender — disclosed), vertex colours flat, metres +Y base y=0 facing -Z,
muted Cainos palette (stone #878579/#767165/#5F554C, dirt/wood browns, teal/amber crystals).

## Contents — 22 GLBs, 6,802 tris
- Tunnel: mine_mouth_a 1176t (rock face, dark throat, timber frame+braces, sign board,
  torch posts, crystal), mine_support_a 254t (timber frame, lagging planks, iron bands, torch),
  mine_rockwall_vein_a 540t (coursed boulders + teal crystal vein), mine_rockwall_b 460t
- Rails/carts: mine_rails_straight_a 380t, mine_rails_curve_b 380t (gravel bed, sleepers,
  segmented iron rails, gauge 0.76m centres), mine_cart_loaded_a 416t (ore + teal shards),
  mine_cart_empty_b 268t
- Crystals/ore: mine_crystal_teal_a 96t, mine_crystal_amber_b 96t, mine_ore_pile_a 196t (+shovel),
  mine_stalagmite_a 256t, mine_pool_a 278t (rim rocks, water, glow mushrooms)
- Props: mine_torch_stand_a 144t, mine_lantern_a 77t, mine_scaffold_a 381t (deck, ladder, bucket),
  mine_winch_a 191t (drum, rope, bucket, crank), mine_barrels_a 316t, mine_powder_a 290t (+pick),
  mine_toolrack_a 221t, mine_shaft_a 266t (A-frame shaft, hanging bucket), mine_gravel_a 120t floor tile
- stats.json, anchors.json (collision proposals: mouth blocked/interact, support pass-through,
  rails/gravel walkable, cart blocked, pool/shaft pit centre; LOD1 notes), scene_placements.json
  (63 placements), script m2_mine1.py in pack + workspace root

## Proof
proof_scene_480x270_day.png + _night.png, preview_sheet.png (22 numbered).
Dense calm mine yard: mouth back-centre, rails+loaded cart centre, timber supports flanking,
scaffold left, shaft right, rock walls framing, crystals/ore/barrels/powder/toolrack,
torch/lantern still-light pools at night. Iterated 3x: gravel checker-noise calmed
(segmented base + large close-tone patches), spiky octa rock replaced with coursed boulders,
moss saturation reduced. All 22 GLBs re-parsed post-write (magic/length/tri-count asserted).

## QC breakdown /60
Silhouette+readability 8/10 · density/calm 8/10 · palette/style-fit 7/10 ·
variety/coverage 8/10 · proof day+night 7/10 · technical (GLB/anchors/LOD notes) 8/10 = 46/60

## Fails
Procedural Python forms; rock walls coursed-box regular at zoom; gravel ground flat
brown, patch edges visible; cart wheels cylinder lumps, no rolling anim; sign board blank
(no text); pool water opaque flat, no anim/reflection; crystals octa, no emissive material;
torch/lantern glow is proof composite, not engine light; painter-sort proof, no shadows/AO;
COL/LOD untested; scale vs Elyra/house + beside-real Robert-K NOT RUN.
