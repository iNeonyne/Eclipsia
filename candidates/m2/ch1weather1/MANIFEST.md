# m2ch1weather1 — Briarford weather mesh kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Scaffold/house backdrop adapted from m2_signkit1.py. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors (see anchors.json). weather_spec.json
carries spawn/fall/wind/alpha-suggestion numbers for engine implementation.

## Contents
- 15 new GLBs, 21,986 tris: rain streak volume (slanted, droplets), rain sheet /
  roof drip edge w/ splash row, snow drift large + small (wind-tail mounds, buried stones,
  grass tips), snow roof cap overlay, low fog bank, tall fog wisp, mist ring around crystal
  shrine stone, puddle large + small (ripple rings, edge stones), splash rings w/ crowns +
  droplets, leaf pile w/ swirling airborne leaves, leaf scatter lane w/ gust leaves,
  icicle row under snow eave, wet organic street ground (dark wet cobble lane, sheen discs —
  no slab/checker).
- anchors.json / stats.json / scene_placements.json / weather_spec.json (31
  placements: Briarford street proof, rain over lane, fog bank + wisp, puddles/splashes,
  drifts, leaves, icicles, roof cap; backdrop houses/lamps/trees are scene dressing only,
  not pack GLBs).
- Proof: proof_scene_480x270_day.png + _night.png, preview_sheet.png. Source m2_ch1weather1.py.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; GLB materials are OPAQUE —
  rain/fog/mist need engine alpha/fade (suggested values in weather_spec.json), not made here.
- All weather is static mesh: falling rain/snow, fog drift, ripple, leaf swirl animation NOT
  made (anchors + spec numbers only). Rain streaks read as pale sticks at 480x270.
- Fog banks are solid flattened blobs; without alpha they occlude like cotton, proof included.
- Puddles are opaque discs, no reflection/refraction; ripple rings are segmented boxes.
- Icicle tips use up-cones under tapered cylinders, taper read is approximate.
- Painter-sort software proof, composite glow, night is a grade + lit windows, not engine light.
- COL single box per prop (weather volumes should be non-colliding in engine; drift/shrine
  excepted), LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
