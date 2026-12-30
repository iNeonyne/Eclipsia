# m2watch1 — watchtower biome candidate

**Maker QC 45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 7 · scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
pipeline NOT RUN. No raw store art, no spend/publish/push/integration.

## Contents
42 GLBs, 10,672 tris, metres +Y base y=0 facing −Z, vertex colours flat,
muted Cainos palette. 30 envkit2 GLBs reused verbatim (sha256 byte-identical
verified) + 12 new (6,712 tris):

- `watch_tower_main_a` 1,389t — tapered octagonal stone shaft, stone course
  bands, arrow slits, arched door + steps + door lantern, timber gallery deck
  with posts/rails/braces, lit cabin windows, steep shingle pyramid roof with
  rows, finial + pennant, hanging banner with gold crest, base barrels/crate
- `watch_fence_wood_b` 292t — 2.4m palisade fence run, pointed stakes
- `watch_gate_wood_c` 368t — timber gate, lintel banner, open plank leaves,
  hanging lanterns
- `watch_crates_barrels_d` 367t — stacked crates, banded barrels, sack
- `watch_weapon_rack_e` 240t — spears, round + kite shields
- `watch_training_dummy_f` 287t — straw dummy, hat, banner target
- `watch_woodpile_g` 1,212t — log stack, chopping block + axe
- `watch_lantern_post_h` 159t — arm lantern post
- `watch_signpost_i` 153t — two-arm signpost
- `watch_campfire_j` 582t — stone ring, flame, log benches, pot
- `watch_tent_k` 182t — canvas prism tent, door flap, guy stakes
- `watch_cart_l` 481t — hay/sack cart, spoked wheels, shafts

91 placements (`scene_placements.json`): tower hero back-left, gate foreground
on S-curve stone path, palisade fence yard, tent/campfire right, cart/dummy/
woodpile left, weapon rack + crates by tower, lantern posts along path,
dense pine backdrop + side walls, undergrowth/ground-variation clusters —
no checker, no slab path. Faceted ground variation + worn yard/path.

`stats.json` per-mesh tris/size; `anchors.json` collision cylinders
(tower/gate/fence/trees/rocks/props), walkthrough rest, LOD1 notes, and
door/door-lantern/banner/gallery/pennant, gate lantern/crest, lantern-post
and campfire-flame anchors. Script `m2_watch1.py` in pack + workspace root.

## Proof
`proof_scene_480x270_day.png` / `proof_scene_480x270_night.png` visually
verified — tower/gallery/roof/banner read as hero, gate/fence/lanterns/
crates/pines read, dense calm; night lantern + campfire glow pools.
`preview_sheet.png` all 42 meshes. Iterated once (zoom-out, lighter roof,
stronger ground variation, gate pulled into frame, woodpile tri cut).
All 42 GLBs re-parsed post-write (magic/length/tri-count asserted).

## Fails
Procedural Python forms (not Marmor/Blender); tower roof reads broad/dark
from above, shingle rows coarse; ground sides still flat olive at frame
edges; yard centre busy at 480×270, small props (rack/dummy/signpost) merge
into clutter; cart wheels/woodpile logs blob-built, woodpile still 1,212t;
vertex-colour only, no texture; banner/pennant stiff; painter-sort proof
composite backdrop/shadows/night pools. COL/LOD untested; scale vs
Elyra/house, beside-real Robert-K, in-engine NOT RUN.
