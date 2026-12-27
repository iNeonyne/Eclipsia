# Ground and terrain design — isometric 2D

Use for grass, dirt, roads, plazas, fields, water edges, marsh, rock,
snow, corruption spread, terrain tiles/transitions, ground decals and
vegetation habitat. Pair with `settlement-and-natural-world-design.md`
for why a place exists and `../eclipsia_game_dev/isometric-merge.md`
for Eclipsia tile geometry. This file owns the ground plane itself:
material fields, boundaries, variation, readability and validation.

## Rule zero

Terrain is a causal system, not a texture under props. Every material
patch answers: what formed it, what maintains it, where does water go,
who walks/works here, and what changes at its edge? If the answer is
only "variation", reshape or remove it. Do not decorate an unproven
blockout, and do not fix a rectangular layout with decals.

## Design order

1. **Landform:** ridge, slope, shoulder, hollow, terrace, floodplain,
   bank, shelf and drainage direction. Height bands and stairs derive
   from this, not from decoration needs.
2. **Water:** source → course → crossing → sink. Streams occupy low
   ground, bend around resistant material, widen/slow in marsh, narrow
   at fords/bridges, and leave wet banks, reeds, silt and erosion.
3. **Soil and habitat:** moisture, shade, exposure, disturbance and
   traffic decide grass, mud, sand, rock, scrub, flowers and trees.
4. **Human use:** desire lines become paths; repeated traffic compacts
   centres and frays edges; work yards, fields, markets, muster
   grounds and thresholds each wear differently.
5. **Material fields:** paint large causal regions first, then
   ecotones, then local wear, then micro-detail. Never start with
   single-tile noise.
6. **Circulation:** road hierarchy and junctions (below), then building
   thresholds, service routes and alleys.
7. **Vegetation and props:** habitat clusters and functional dressing
   last. Collision follows use, not sprite size.
8. **Camera proof:** fixed gameplay views at phone size before calling
   any terrain change done.

## Material fields, not rectangles

- A field boundary follows a cause: contour, moisture line, shade,
  fence, property edge, traffic limit, burn/corruption front, old wall,
  plough direction or maintenance limit. Straight edges are allowed
  only where people or construction made them straight.
- Break long boundaries with bays, tongues, islands and pinch points at
  a scale larger than one tile. Avoid equal scallops; vary wavelength
  and amplitude, and let one material invade the other where the cause
  is stronger (damp hollow, gate traffic, leaking trough).
- Nest scales: region wash → district/field patch → local wear →
  foot-scale grain. Detail at only one scale reads as noise or carpet.
- Keep a dominant material per camera view (roughly 60–75%), a
  supporting material (20–30%) and an accent (≤10%). Equal mixtures
  become checkerboard.
- Value before hue: ground stays darker/quieter than actors and
  telegraphs. Check grayscale; if route, hazard and safe ground do not
  separate by value/shape, recolouring will not save it.
- Quiet combat ground is a terrain contract: low contrast, no
  hazard-coloured decals without a hazard rule, no decorative blocking
  in dash/retreat lines, telegraphs readable over every material in
  the arena.

## Transitions and ecotones

- Every material pair needs a declared relationship: hard built edge
  (kerb, step, threshold), worn edge (path fraying into grass), wet
  edge (bank → silt → shallow → deep), ecological edge (meadow →
  scrub → forest), or violent edge (burn, corruption, collapse).
- Use an intermediate material when direct adjacency is implausible:
  cobble → packed dirt → grass; deep water → shallow → wet silt →
  bank grass; forest floor → leaf litter → scrub → meadow. Tiled
  terrain sets do this automatically only if the intermediate terrain
  exists in the same set — author the chain deliberately.
- Transition width varies with cause: narrow at a maintained plaza
  edge, wide and irregular at a marsh or abandoned field. Uniform
  one-tile borders read as picture frames.
- Corners are where autotiling lies. Audit convex, concave, diagonal
  pinch, T-junction and three-material junctions explicitly; a set
  that only proves straight edges is not done.
- Tile contract (Eclipsia): 2:1 diamond, 256 PPU for new world art,
  standard ground diamond 512×256 px, matching edge pixels on all
  four sides, no baked directional light that contradicts neighbours.
  Legacy tiles are migration inputs, never silently upscaled.
- Variation tiles must match edge pixels exactly and differ inside.
  Flip/rotate only when lighting, wear direction and material grain
  survive it; never flip directional wear (ruts, flow, plough lines).

## Roads, streets and paths

- Hierarchy by width, surface, edge treatment and furniture:
  regional road > commercial street > residential lane > pedestrian
  path > service route > desire line. A player should rank two routes
  correctly in grayscale without signs.
- Roads bend for landform, water, property, defence or an older
  destination. A curve needs a reason visible in frame or in the plan;
  random wiggle is as artificial as a grid.
- Width breathes: widen at junctions, markets, gates, watering and
  passing places; narrow at bridges, fords, alleys and thresholds.
  Constant-width ribbons read as rails.
- Junctions are places, not crossings of ribbons: flare the mouth,
  add a worn apron, a landmark or work activity, and make the
  lower-rank route visibly yield (surface change, pinch, step).
- Wheel ruts, centre wear, edge stones, drainage ditches and
  overhanging vegetation follow traffic and slope. Ditches run
  downhill to a culvert, ford or pond — never into a building.
- Dead ends need a destination or a cause: yard, shrine, grave,
  lookout, ruin, collapse, gate. Otherwise loop it or cut it.
- Service routes connect the backs of things: mill yard to race,
  stable to manure heap and water, kitchen to well and woodpile,
  market stalls to storage. If a building's work cannot be reached,
  the layout is wrong however pretty the front is.

## Water edges

- One water system per course: surface, bank, bed, foam/flow marks,
  collision and crossing must agree. No second decal system showing
  through underneath.
- Collision edge = readable edge. Players hug banks; if the sprite
  edge, the blocking edge and the footstep surface disagree, fix the
  data, not the player.
- Crossings are authored events: ford (shallow, gravel bar, worn
  approaches both sides), footbridge (abutments, approach wear),
  causeway (raised, drained, edged). Signage supports the read; it
  cannot be the read.
- Flow direction is consistent: foam, reeds bending, silt tails,
  millrace intake above wheel, outflow below. Still water (pond,
  marsh pool) reads differently from moving water.

## Vegetation as habitat

- Plants cluster by moisture, shade, shelter and disturbance: reeds
  and sedges at wet edges, scrub at forest margins and abandoned
  plots, flowers in unmown/untrampled grass, moss on shaded stone,
  crops in rows inside worked fields only.
- A hedgerow is a connected line with gaps at gates and animal runs,
  varied height and species mix — not identical bushes at equal
  spacing. Isolated identical shrubs in open ground are furniture.
- Trees form groves, orchards (worked grid is correct there, with
  pruning, props, fallen fruit, worn rows), road shade, windbreaks
  and lone landmarks. One tree species/size everywhere flattens
  districts into one place.
- Ground cover density follows traffic: worn bare at thresholds and
  path centres, lush where feet never go. Tufts/flowers are
  non-blocking, merged or instanced, and budgeted; they never carry
  navigation or hazard meaning.
- Repetition budget per camera view: distinctive silhouette ≤1, major
  silhouette ≤2, minor repeat only with size/tint/flip/state variation
  and habitat logic. Count repeats in the actual frame, not the map.

## Built ground: plazas, yards, fields

- Every open paved area has a job and a size matched to it: market
  (stalls + customer circulation + storage edge), muster (formation +
  training), churchyard, well apron, mill yard (cart turning circle),
  threshing floor. Oversized empty paving gets subdivided by level,
  planting, walls, stalls or a building — not by more decals.
- Paving pattern follows construction and repair history: main field,
  threshold slabs, patched areas, drainage fall toward a channel.
  Perfect uniform cobble to every wall reads as a texture, not a place.
- Fields show work: plough direction follows contour/drainage, headland
  turning strip at ends, fallow vs cropped vs grazed states, gate at
  the lane, hedge/ditch boundary maintained or breached with cause.
- Yards connect front and back: gate → work surface → storage →
  waste/water. A decorative yard with no route to the building's work
  is a diorama.

## Corruption and other violent terrain (Eclipsia)

- Corruption invades along causes: water, roots, old battle lines,
  relic sites, wounds in the land. It has a front (tendrils, stressed
  vegetation, cracked soil), a core (pools, crystals, dead ground) and
  a history (what it consumed). Scattered purple decals on unchanged
  grass is not an invasion.
- Purple is corruption/lining only; red is danger/Elyra/heraldic;
  white crystals are Elyra's. Terrain must not borrow these meanings
  for decoration. Hazard-looking ground either has a rule or changes
  colour/shape.
- Cleansed ground keeps scars: graves remain, soil stays pale, new
  growth is young. Recovery is a terrain state, not a palette swap.

## Authoring and data discipline

- Authored data is the source of truth; generated maps (TMX import,
  baked cells) are regenerated, never hand-edited. Terrain changes
  re-run round-trip validation in the same ticket.
- Terrain, collision, footstep surface, encounter quiet-ground and
  streaming-cell ownership change together or not at all. A visual
  path that blocks, or a blocking bank that looks walkable, is a bug.
- Deterministic variation: seed by stable ID/position so reviews are
  reproducible; never hash-randomise landmark integrity (broken/torn
  variants are authored per instance).
- Performance: merge/instance ground detail, budget tufts/decals per
  cell, no per-tile GameObjects for static terrain, atlas by family.
  Prove renderer/draw counts after a terrain pass, not before.

## Validation

Static (every terrain ticket):
- [ ] No axis-aligned material rectangle without a built cause;
      measure straight-run lengths of field boundaries and roads.
- [ ] Road hierarchy rankable in grayscale; junction mouths flared;
      dead ends have destinations.
- [ ] Every material pair has a declared transition type and width;
      three-material junctions audited.
- [ ] Water: one system, collision edge = sprite edge, crossings
      readable without signs, flow consistent.
- [ ] Repetition counted per camera frame; habitat logic for every
      vegetation cluster; no decorative blocking in combat/dash lines.
- [ ] Route graph, BFS/soft-lock, encounter homes, gates/anchors and
      round-trip validators still pass on the exact revision.

Camera (fixed views, phone size, colour + grayscale + 50%):
- [ ] One focal landmark or explicit foreground frame per decision
      point; route readable without HUD.
- [ ] Ground dominant/support/accent ratio holds; no checkerboard.
- [ ] NPCs, interactables and telegraphs identifiable over terrain.
- [ ] Before/after pair from the same camera for every claimed fix.

Independent reviewer asks: does it feel believable, do streets connect
naturally, do buildings relate functionally, is open space justified,
does terrain shape the layout, is hierarchy recognisable, does lore
show in the ground, is navigation intuitive, does it look handcrafted
rather than grid-generated? Reject repetitive placement, excessive
empty space and meaningless decoration. Maker never grades own terrain.

## Anti-patterns

- Rectangular grass/dirt/plaza patches with one-tile borders.
- Constant-width straight road ribbons; junctions as ribbon crossings.
- Identical bushes/trees/signposts at equal spacing as "detail".
- Checkerboard material mixing; equal-ratio ground colours.
- Purple/hazard decals in combat centres with no rule.
- Two water systems fighting; purple showing through clean water.
- Decoration used to hide an unproven blockout.
- Upscaled legacy tiles presented as a 256 PPU port.
- Signposts compensating for unreadable routes.
