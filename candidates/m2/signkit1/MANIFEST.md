# m2signkit1 — Briarford signs / quest-marker kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Scaffold/house backdrop adapted from m2_briarstreet1.py. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors (see anchors.json).

## Contents
- 13 new GLBs, 18,318 tris: multi-arrow signpost (carved text-bars, lantern),
  3 hanging shop signs (inn mug / smith anvil+hammer / alchemist flask icons, bracket+chains),
  notice board (pinned papers, gold-bordered quest paper w/ shard mark + wax seal, shingle cap),
  banner pair (purple/teal swallowtail banners, shard emblems, bunting), bunting string w/ lanterns,
  quest marker crystal shard (floating shard + broken segmented gold ring, halo echo),
  quest marker exclaim (gold ! + broken gold ring), glowing-rune waystone, lamp+banner,
  milestone, organic street ground (jittered grass, curving cobble lane — no slab/checker).
- anchors.json / stats.json / scene_placements.json (22 placements: Briarford street
  proof, banner arch + bunting over lane, signs/notice/markers in context; backdrop houses are
  scene dressing only, not pack GLBs).
- Proof: proof_scene_480x270_day.png + _night.png, preview_sheet.png. Source m2_signkit1.py.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; sign text is carved bars, not readable text.
- Icons (mug/anvil/flask) are flat relief boxes/cones; small at 480x270, read as emblems only.
- Quest markers are static meshes: float/bob/spin/glow animation NOT made (anchors only).
- Banners/bunting stiff segmented geometry, no cloth sim; chains are plain cylinders.
- Painter-sort software proof, composite shadows/glow, night is a grade + lit windows, not engine light.
- COL single box per prop (banner/bunting arch COL blocks walk-under — needs split COL in engine),
  LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
