# m2crater1 — crater/corruption biome (M2 candidate only, NOT sent, NOT final)

Maker QC **45/60 = 75.0 AT75** (variety 9 · silhouette/read 8 · palette/style 7 ·
density/scene 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look verdict Neonyne's,
independent QC owed, in-engine/Robert-K pipeline NOT RUN. No raw store art, no
spend/publish/push/integration. Python-authored GLBs (not Marmor/Blender).

## Contents — 22 GLBs, 4,850 tris, metres +Y base y=0 facing -Z, vertex colours flat
- Crystals: spire_big 198t (3.6m hero), crystal_cluster_a 180t, cluster_b 180t,
  shards_small 90t, shard_leaning 144t, shard_sprout 153t — hex prism + pyramid
  tip, faceted teal shades, pale tips, rock bases
- Rocks: rock_a 132t, rock_tall_b 132t, rock_flat_c 106t, rim_rock 166t,
  rubble 414t — jittered blobs, teal vein crystals
- Dead flora/fauna: dead_tree_a 463t (3.9m), dead_tree_b 463t, dead_bush 232t —
  recursive tapered branches; bone_ribs 344t rib arcs + spine
- Ground: ground_ash/dead 73t, ground_cracked/glowcrack 139t (branch crack
  lines, teal glow cracks), teal_pool 423t rocky-rim pool, spore_shrooms 336t,
  corrupted_roots 270t
- anchors.json: footprint/height, cylinder COL proposals (spire/cluster/rock/
  rim/tree/ribs/roots), walkthrough rest, LOD1 notes (no LOD meshes)
- stats.json per-mesh tris/size; scene_placements.json 79 placements incl.
  ground_y from proof crater height function (engine must terrain-snap)

## Proof
proof_scene_480x270_day/night.png: crater bowl ground (raised rim ring, scorched
centre, glow-crack streaks) fills frame, 79 clustered placements — hero spire
centre, clusters/pool/ribs/roots mid, rim rocks + dead trees on ring and back
row, dense foreground corners, contact shadows; night teal glow pools composite.
preview_sheet.png: all 22 numbered. Iterated 3x (ground normal winding/darkness,
back-row density, patch contrast, teal muting). All 22 GLBs re-parsed post-write
(magic/length/tri-count match).

## Fails / honest limits
- Procedural Python forms; crystals repeat hex-prism language, centre cluster
  reads busy/noisy at 480x270; teal still the most saturated element
- Ground variation cells still faintly rectangular at top of frame; crater bowl
  is proof-only height function, no terrain mesh in pack
- Vertex colour only, no textures/emissive (glow is colour + night composite)
- Dead-tree twigs thin at 480x270; bone ribs float-read in isolation preview
- Painter-sort proof, backdrop silhouettes/shadows/glow composite; COL/LOD
  untested; scale vs Elyra/house and beside-real Robert-K NOT RUN
