# m2albadoor1 — Alba inn + elder house linked interior/exterior kit

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

## Contents
- 10 new GLBs (visual + `_LOD1` + `COL_` + anchors): Alba inn shell,
  elder house shell (cutaway front opening, stone base, timber, lit windows,
  shingle prism roof, chimney, flower boxes, beam lanterns), Alba/elder plank
  doors ajar with arched stone top, iron ring/hinges, threshold stone, worn
  step, mat, boot scraper; hanging signs (Alba mug / elder scroll+star) with
  bracket, chains, lantern; porches (awning, bench, barrels/crates, herbs);
  cobble lane link (jittered stones, fences with crossing gap, centre lamp,
  bench); threshold steps with side ramp.
- 12 reused verbatim from m2interior1 (sha256 in stats.json):
  int_hearth, int_dining_table, int_chair, int_counter, int_desk, int_bookshelf, int_rug, int_lamp_stand, int_barrels_crates, int_bed, int_chest, int_wardrobe — hearth/tables/chairs/counter furnish Alba interior;
  desk/bookshelves/bed/wardrobe furnish elder interior.
- Metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos.
  New tris: 8076.
- anchors.json / stats.json / scene_placements.json (35 placements).
- Proof: linked scene 480x270 day+night (both interiors visible through
  cutaway fronts, lane/signs/porches/thresholds linking the doors), preview
  sheet. All GLBs re-parsed; day+night visually checked.

## Fails / NOT RUN
- Procedural Python forms (disclosed; not Marmor/Blender), vertex-colour only,
  no textures/UV.
- Cutaway shell is a proof/integration convention: front wall is low facade +
  posts + beam, roof set back — not a closed playable building; door leaf
  ajar pose is baked, no hinge animation claim.
- Sign icons are simple geometry (mug/scroll), no text; faces/figures none.
- Roofs dominate the 480x270 proof and porches partly occlude interiors;
  hearth/tables/desk read as glimpses, not full interior proof.
- Painter-sort proof, night grade/glow composite, not engine lighting.
- COL single-box proxy, LOD1 omission-based; both untested in engine.
- Scale vs Elyra/house kit and beside-real Robert-K NOT RUN.
