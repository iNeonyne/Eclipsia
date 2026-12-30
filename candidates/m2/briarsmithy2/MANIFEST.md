# m2briarsmithy2 — Briarford smithy exterior + cutaway interior

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

## Contents
- 11 new GLBs (visual + `_LOD1` + `COL_` + anchors): smithy shell
  (wide open forge bay, stone base, timber framing, lit front/side/back
  windows, shingle prism roof set back, big stone chimney + cap, beam
  lanterns, horseshoe/tool hooks); forge (stone body, hood + flue stub,
  glowing coal bed, static flame mass, workpiece bars, tongs); anvil on stump
  (face/horn/heel, hot workpiece, hammer, horseshoes); bellows (stand, leather
  bag, raised board, nozzle, pump lever); quench trough (water, steam wisps,
  dipped blade, bucket); weapon rack (swords/spears, shields); workbench
  (vice + clamped blade, hammers/files, ingots, jars, candle); grindstone
  (wheel, trough, treadle); coal pile (shovel, sacks, barrel); hanging anvil
  sign (bracket, chains, lantern); organic yard (dirt/grass patches, worn
  cobble path to bay, side fences, woodpile, crates/barrels — centre open,
  no blank foreground blocker).
- 5 reused verbatim from m2interior1 (sha256 in stats.json):
  int_barrels_crates, int_lamp_stand, int_chest, int_chair, int_counter.
- Metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos.
  New tris: 7696.
- anchors.json / stats.json / scene_placements.json (18 placements).
- Proof: smithy scene 480x270 day+night (forge fire/anvil/quench/rack read
  through open bay, sign/grindstone/coal in yard), preview sheet.
  All GLBs re-parsed; day+night visually checked.

## Fails / NOT RUN
- Procedural Python forms (disclosed; scaffold adapted from m2_albadoor1.py /
  m2_interior1.py; not Marmor/Blender), vertex-colour only, no textures/UV.
- Cutaway shell is a proof/integration convention: front is low facade +
  posts + beam with roof set back — not a closed playable building; no door
  leaf/hinge claim, forge flame/steam are static geometry, no animation.
- Anvil horn and grindstone wheel are box/cylinder approximations; sign icon
  is simple geometry, no text; no figures.
- Roof/chimney dominate the 480x270 proof; bellows/workbench partly occluded
  behind anvil/quench, interior reads as dense glimpses.
- Painter-sort proof, night grade/glow composite, not engine lighting.
- COL single-box proxy, LOD1 omission-based; both untested in engine.
- Scale vs Elyra/house kit and beside-real Robert-K NOT RUN.
