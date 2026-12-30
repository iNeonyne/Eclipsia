# m2market1 — market biome (M2 candidate only)

Dense calm market square, low-poly Robert-K direction, muted Cainos palette.
Candidate only. Look verdict Neonyne's, independent QC owed, in-engine /
Robert-K pipeline NOT RUN (local software raster 480x270, pixelated 2x),
no raw store art / spend / publish / push. No Blender; Python construction
(m2_market1.py, metres +Y base y=0 front -Z, vertex colours flat).

## Kit (15 GLBs + ground)
- 4 stalls, striped scalloped awnings (cream/rose produce, cream/ochre
  bread, cream/sage pottery, cream/lilac cloth), plank counters, goods:
  fruit baskets/cabbages, loaves/jars/flour barrel, lathe-look pots/bowls,
  cloth bolts + hanging drapes/folded stacks.
- Fountain (octagon basin, water discs, crystal finial), bunting poles with
  sagging flag string, 4 lamp posts in scene (glow cores), crate stacks,
  barrel clusters (iron bands), sack cart, benches, signpost, apple trees,
  2 backdrop houses (stone base, timber frame, shingle-row roofs, lit
  windows with flower boxes, chimneys).
- Each GLB: visual node + COL_ proxy box node; anchors.json (awning/counter/
  lantern/finial/door/chimney_smoke) + COL radius/height proposals.
- market_ground_square.glb: jittered-facet grass (no checker), worn dirt
  plaza underlay, 171 individual jittered cobble stones in organic
  ellipse (fountain clearing), curved dirt entry ribbons, rim pebbles/tufts,
  170 grass-tuft clusters with muted flower dots.
- scene_placements.json: 29 placements — stalls arc around
  fountain facing centre, side stalls, houses back row, trees corners,
  lamps/bunting/crates/barrels/cart/benches dressing the square.
- Proof: proof_scene_480x270_day/night.png (night grade + lamp/stall glow
  pools, composite), preview_sheet.png (15 kit items numbered by name).

Verified: GLB parse all 16 (magic/nodes/tri counts in stats.json),
visual check day/night 480x270 + preview — awning stripes, fountain, lamps,
bunting, cobble plaza and house row all read; dense but calm, no checker/
slab ground.
Maker QC 46/60 = 76.7 ABOVE75: variety 8, silhouette/read 8, palette 8,
density/calm 8, pack/proof 8, Cainos/Robert-K exact 6.
Fails: procedural box/cyl/sphere construction, no textures/UV, awning
stripes flat quads (no cloth sag except valance), goods read as coloured
blobs at 480x270, COL single box, no LOD meshes, cart wheels flat discs,
signpost boards blank, houses backdrop-grade (no side detail), cobbles are
flat cylinders, shadows/glow/water flat composite not engine, painter-sorted
proof not Robert-K pipeline, scale beside real Elyra/house NOT RUN.
Style-fit blocker: none maker-side; final look Neonyne's.
