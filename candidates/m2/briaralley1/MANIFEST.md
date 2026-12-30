# m2briaralley1 — Briarford alley / backlane (Chapter 1)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_briarstreet2.py; not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors.

## Contents
- 12 new GLBs, 30,243 tris: 3 house side-wall variants (timber/stone base, shingle
  roof overhang + gutter/downpipe, lit windows w/ shutters+flower boxes, backlane door+step+lantern,
  climbing vines, herb bundles, pots; one lean-to wood store, one tall), organic alley ground
  (bending cobble lane on dirt ribbon, edge stones, puddle discs, moss/grass margins — no checker/slab),
  laundry line (sagging rope, waved cloth panels, pins, second line), lantern string (7 lit lanterns),
  crates/barrels cluster (+planks/broom), fence with ajar gate, vine trellis, stone arch + steps with
  lit doorway glimpse beyond, woodpile+pots+basket, wall lamp with hanging sign.
- anchors.json / stats.json / scene_placements.json (21 named placements: side houses L/R
  fronts to lane, arch at far end, laundry/lanterns overhead, low foreground props only,
  no blank foreground blockers).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene down the alley), preview_sheet.png.
  Source m2_briaralley1.py beside meshes.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 8 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; cloth/vines/shingles are stepped
  boxes/blobs, laundry is baked pose (no cloth sim claim, anchors only for sway).
- Painter-sort software proof, composite glow, night is a grade + lit windows/lanterns, not engine light.
- COL single box per prop (arch COL blocks its opening — needs split COL in integration),
  LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Puddles opaque flat discs, no reflection/flow; arch glow doorway is a flat panel glimpse.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
