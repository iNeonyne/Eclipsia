# m2boss1 — boss arena biome (M2 candidate only, NOT sent, NOT final)

Maker QC **45/60 = 75.0 AT75** (variety 9 · silhouette/read 8 · palette/style 7 ·
density/scene 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look verdict Neonyne's,
independent QC owed, in-engine/Robert-K pipeline NOT RUN. No raw store art, no
spend/publish/push/integration. Python-authored GLBs (not Marmor/Blender).

## Contents — 27 GLBs, 7,110 tris, metres +Y base y=0 facing -Z, vertex colours flat
- Arena: arena_floor 769t (10.7m irregular ring-segment disc, radial teal glow
  cracks, worn ring stones, centre medallion — no slab/checker), stairs_broken 246t
- Pillars/gates/walls: pillar_tall 318t (4.4m fluted, capital, crystal finial),
  pillar_broken 442t, gate_arch 556t (arched voussoir lintel, portcullis,
  banners, keystone crystal), gate_broken 496t, wall_arc_a/b 276t curved
- Boss set: throne_ruin 162t, altar 153t (floating teal crystal, braziers),
  statue_warden 297t (horned, crystal blade), brazier_a 119t, banner_pole 63t,
  chain_post 147t
- Crystals: crystal_spire 180t, cluster_a/b 162t, shards_small 72t — hex prism
  + pyramid tip, faceted muted teal, pale tips
- Dressing: rock_a/tall 132t, rim_rock 166t, rubble 414t, dead_tree_a/b 463t,
  dead_bush 232t, ground_moss 73t, ground_cracked 139t (glow cracks)
- anchors.json: footprint/height, cylinder COL proposals (pillar/gate/wall/
  altar/throne/statue/crystal/rock/tree/chain), walkthrough rest, LOD1 notes
  (no LOD meshes); stats.json per-mesh; scene_placements.json 80 placements
  incl. ground_y from proof height function (engine must terrain-snap)

## Proof
proof_scene_480x270_day/night.png: 80 clustered placements — arena floor centre,
pillar ring (broken pair front), back gate arch + throne/stairs/altar axis,
statue pair, wall arcs + broken side gates, braziers/banners/chain posts,
crystal spires/clusters/shards, rubble/rocks/dead trees dense to frame edges,
contact shadows; night teal glow pools composite. preview_sheet.png: all 27
numbered. Iterated 3x (floor/ground contrast, side density, preview rows,
proof zoom). All 27 GLBs re-parsed post-write (magic/length/tri-count match).

## Fails / honest limits
- Procedural Python forms; centre reads busy/noisy at 480x270, gate portcullis
  bars dominate back axis; teal is most saturated element
- Surrounding proof ground still flat brown-grey at top/sides; arena floor
  partly covered by dressing, ring read is soft
- Vertex colour only, no textures/emissive (glow/flame = colour + night
  composite); banners stiff, statue/altar crude in isolation preview
- Painter-sort proof, backdrop silhouettes/shadows/glow composite; COL/LOD
  untested; scale vs Elyra/house, beside-real Robert-K, in-engine NOT RUN
