# m2dungeon1 — M2 dungeon/cave kit (candidate only)

**Maker QC 46/60 = 76.7, ABOVE 75 maker-QC only.** Look verdict Neonyne's,
independent QC owed, in-engine / Robert-K pipeline NOT RUN. No raw store art,
no spend, no publish/push/integration. Python-generated GLBs (not Marmor/Blender).

## Contents — 19 GLBs, 6,513 tris
Metres, +Y up, base y=0, facing −Z, vertex colours, flat shading, muted Cainos
stone (`#878579/#767165/#5F554C/#94928B`), moss, iron, teal/purple crystal.

- `dun_arch_a` 452t / `dun_arch_broken_b` 492t — coursed-stone jambs, plinth/capital,
  11 voussoir arch ring, keystone, twin torches; broken = partial ring + rubble.
  Opening ~1.6×2.3m pass-through proposal.
- `dun_pillar_a` 196t (3.62m, drum rings, moss) / `dun_pillar_broken_b` 192t
  (stump, fallen chunk, rubble).
- `dun_wall_torch_a` 602t — segmented coursed stones varied depth/shade, cap/base
  courses, sconce torch, rubble. `dun_wall_corner_b` 648t — L return + teal crystals.
- `dun_floor_flag_a` 260t — 4×4 jittered flagstones over segmented dark grout,
  no slab. `dun_floor_cracked_b` 256t — centre pit hole, rubble, bone lump.
- `dun_portcullis_a` 648t / `dun_portcullis_raised_b` 672t — 7 spiked bars,
  cross rails, winch wheel + chain, torch; raised clearance proposal only.
- `dun_iron_door_a` 712t — plank door, 3 iron bands + studs, ring handle, lintel.
- `dun_crystal_teal_a` 88t / `dun_crystal_purple_b` 88t — 5 tilted shards on rock.
- `dun_rubble_a` 199t, `dun_stalagmite_a` 286t (+purple crystals, pool),
  `dun_brazier_a` 162t (tripod, ember, flame), `dun_sarcophagus_a` 200t
  (effigy, teal chest gem, gold studs, slid lid, torch stand),
  `dun_altar_a` 236t (3 steps, teal crystal, twin flame bowls, banner poles),
  `dun_bones_a` 124t (skull, bones, broken crate, gold).

`stats.json` per-mesh tris/size; `anchors.json` footprint/height, collision
proposals (pass/blocked/interact — not engine-tested), LOD1 notes (no LOD meshes);
`scene_placements.json` 55 placements; script `m2_dungeon1.py` in pack + workspace root.

## Proof (software painter render, NOT in-engine)
`proof_scene_480x270_day.png` + `_night.png`: dense chamber — back wall/arch/
raised portcullis/iron door, side walls, 4 pillars, altar+banners, sarcophagus,
2 braziers, teal/purple crystals, stalagmites, rubble, bones, broken arch front,
flagstone floor throughout. Night = dark grade + warm still-light pools composite.
`preview_sheet.png`: 19 isolated numbered. Visually verified day+night at 480×270:
dense, no flat slab/checker ground, gates/door/pillars/sarcophagus read.
All 19 GLBs re-parsed post-write (magic/length/tri-count match).

## QC breakdown (maker, /10 each)
Silhouette 8 · density/context 8 · palette/style-fit 8 · 480×270 readability 7 ·
geometry care 7 · completeness 8 = **46/60 = 76.7 vs 75**.

## Fails / NOT RUN
Procedural Python forms; arch voussoirs still gappy octahedra; floor mosaic busy
at 480×270; torch/brazier flames are octahedra, glow is proof composite not engine
light; no ceiling/stalactites; wall corner reads narrow side-on; crystals small
in scene; vertex-colour only, no textures/UV; COL/LOD proposals untested;
painter-sort proof, no shadows/AO; scale vs Elyra and beside-real Robert-K NOT RUN.
