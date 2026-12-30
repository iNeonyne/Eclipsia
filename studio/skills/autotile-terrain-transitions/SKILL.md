---
name: autotile-terrain-transitions
description: Autotile terrain transition math and QC for Eclipsia Chapter 1 — Wang/blob corner masks, Tiled terrain sets, LDtk AutoLayer rules, Cainos iso 64×32 tiles, cuts/seams/repeat-lock, and 4x4/3x3/10x10 proof grids. Use whenever grass/dirt/path/stone/water/sand edges meet, a transition set is authored or checked, or hand-placed edge tiles are proposed. Owns transition math/QC; level-map-editors owns editor authoring/export, blazium-tilemap owns native TileMapLayer painting, art-qc owns scoring.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30", type: docs-only, domain: tile-transitions}
---

> **ISO LOCK 2026-12-30:** isometric true 2:1 Cainos-style, tile 64×32, day/night+static lights; bible `Eclipsia/studio/evidence/iso-lock-2026-12-30/`. Top-down wording below superseded where it conflicts.

# Autotile Terrain Transitions

> **Eclipsia locks win:** Chapter 1 / Briarford first, simple layout,
> Cainos Basic style anchor adapted iso, 64×32 px diamond tiles,
> true 2:1. Candidate ≠ done. QC ≥80 = move on (do not polish
> forever below the gate; do not ship below it either). Maker never
> self-QCs — independent QC scores, user look verdict is final.
> Device / FPS / touch / playtest proof is **NOT RUN** until run on
> the POCO X6 Pro 5G; editor screenshots are not device proof.
> Raw Cainos store PNGs stay out of the public repo.

## User rule (non-negotiable)

**Use autotile. Don't hand-make transitions.**

- Never hand-place edge/corner tiles cell-by-cell to fake a border,
  and never hand-draw a one-off transition strip for one map spot.
- Author the *rule set* once (mask → tile), let Tiled terrain sets,
  LDtk AutoLayer rules, or Blazium terrains pick every cell. If the
  result looks wrong, fix the mask table / rule / source tile —
  not individual cells.
- Hand placement is allowed only for: deliberate props/decoration
  over a correct autotiled base, and a documented exception cell
  (e.g. a quest-scarred crater lip) logged with reason in the map
  README. An undocumented hand-placed edge = QC FAIL.
- Corollary: a transition that only works in the one screenshot it
  was arranged for is not a transition set. It must survive the
  proof grids below with zero manual fixes.

## Purpose

Make every terrain boundary in Chapter 1 (grass↔dirt, grass↔path,
path↔stone, land↔water, dirt↔sand, crater↔grass) correct by
construction: complete mask coverage, seamless cuts, no visible
repetition lock, and proof at game size before integration.

## When to use / when not

Use when: designing or auditing a terrain set; adding a terrain
pair; edges show wrong corners, notches, seams, or checkerboard
artifacts; converting a hand-painted map to autotile; checking a
tileset (downloaded or custom-fit) for transition completeness.

Not this skill:
- `level-map-editors` — choosing/authoring/exporting in Tiled or
  LDtk, layer conventions, file formats. This skill supplies the
  mask/rule *content* those editors execute.
- `blazium-tilemap` — native `TileMapLayer`/`TileSet` painting,
  `set_cells_terrain_connect`, cell asserts in Blazium.
- `blazium-tiled` — TMX/Tileson import into Blazium.
- `cainos-style-copy` — Cainos palette/geometry/detail bible the
  transition tiles must match; `tileset-style-matching` — general
  fit-to-anchor method; `pixel-art` — pixel craft.
- `art-qc` — scoring rubric and PASS/FAIL verdict process. This
  skill defines *what to check*; art-qc scores it.
- `map-collision-y-sort` — collision/Y-sort of the finished map.
  A pretty edge the player can walk through wrongly is that
  skill's FAIL, not a reason to break the mask here.
- `level-design` / `settlement-design` — where paths/towns go.

## Mask math (the core)

### Neighbourhood and bits

For terrain A on background B, each cell's tile is chosen from its
8 neighbours (N, NE, E, SE, S, SW, W, NW). Fix one bit order per
project and write it in the tileset README, e.g.
`N=1, NE=2, E=4, SE=8, S=16, SW=32, W=64, NW=128` (bit set =
neighbour is also A). Never mix bit orders between Tiled, LDtk,
and Blazium exports — translate at export, document the mapping.

### Wang vs corner (blob) masks

- **Edge/Wang (4-bit, 16 tiles):** only N/E/S/W. Corners are
  implied. Enough for blocky, orthogonal borders (stone slabs,
  interior floors). Fails on diagonal runs: inner/outer corners
  notch or overhang.
- **Corner/blob (8-bit reduced to 47 tiles):** edges + corners,
  with the reduction rule: *a diagonal bit only matters if both
  adjacent edge bits are set* (NE counts only when N and E are
  set). 256 raw masks collapse to 47 distinct tiles. This is the
  default for organic Chapter 1 borders (grass, dirt, water).
- **Full 256:** only if art genuinely differs per diagonal
  regardless of edges (rare; authoring cost explodes, QC cost
  worse). Needs a recorded reason.
- **Dual-grid / marching squares (16 corner tiles):** tile chosen
  by the 4 corners of the cell on a half-tile-offset grid. Very
  smooth organic edges from few tiles, but the visual grid is
  offset from the collision/logic grid — only adopt if the whole
  map pipeline (collision, Y-sort, props) accounts for the offset.
  Do not mix dual-grid terrain with same-grid terrain on one layer.

Pick per terrain pair, record it: `pair, scheme, tile count,
bit order, source sheet, atlas coords`. Default Chapter 1:
47-tile blob for organic, 16-tile Wang for built/stone.

### Mask completeness checks

1. Every reachable mask maps to exactly one tile; no mask falls
   back to the full/centre tile silently (log fallbacks; a
   fallback in a proof grid = FAIL).
2. Rotation/reflection reuse is declared, not assumed: a flipped
   corner tile must still match Cainos light direction and
   outline weight. If light is directional, author all four
   corners; flipping shadows = seam.
3. Inner corners (concave, 270°) and outer corners (convex, 90°)
   are different tiles — the classic missing pair. Check both.
4. Single-cell peninsulas, 1-wide corridors, and isolated single
   cells (mask 0) have explicit tiles or are banned by map rule
   (state which; "designers just won't" is not a rule).
5. Three-terrain junctions (grass/dirt/path meeting at a point):
   priority order declared (e.g. path over dirt over grass) and
   the losing pair's corner must not bleed through. Test the
   T-junction explicitly; pairwise-correct sets still fail here.

## Tiled terrain sets

- One terrain set per scheme; terrain types named by pair role
  (`grass_on_dirt`), not by atlas position.
- Peering bits / corner+edge assignments in the tileset editor
  must encode the same reduction rule as the mask table above —
  Tiled will happily accept assignments that contradict it and
  then pick wrong tiles only on diagonal runs.
- Terrain brush behaviour verified on the proof grids *in Tiled*,
  then again after import in Blazium (`blazium-tiled` /
  `blazium-tilemap`): import can drop or remap terrain data.
  Editor-correct ≠ in-game-correct.
- Wang sets in Tiled (`.tsx` wangsets) are the exportable form of
  the mask table; keep the `.tsx` beside the map, paths relative,
  no raw store PNGs committed.

## LDtk AutoLayer rules

- IntGrid is gameplay truth (grass=1, dirt=2, path=3, water=4…);
  AutoLayer rules paint visuals from it. Fix rules, not pixels.
- Rule order = priority order: most specific (corners/junctions)
  before general fills; a fill rule above a corner rule silently
  eats corners. One rule group per terrain pair, named as such.
- Rule patterns encode the same 8-neighbour masks: pattern cells
  are *required / forbidden / don't-care* — the don't-cares are
  exactly the blob reduction rule. If a pattern pins a diagonal
  that should be don't-care, diagonal runs break.
- Chance/random variants only within a mask class (see
  repeat-lock), never across classes; seed behaviour noted so
  proofs are reproducible.
- After any rule edit, re-run all proof grids; AutoLayer changes
  are global by design — that is the point, and the risk.

## Cainos iso 64×32 specifics

- Tile 64×32 diamond, authored at native size, displayed integer 2×/3×.
  Transition detail (grass blades overhanging dirt, pebble
  scatter) must read at game size, not only zoomed 8× in editor.
- Match the Basic value tier (muted olive grass, warm-grey stone)
  per `cainos-style-copy`; a transition tile brighter than both
  parents reads as a third terrain. Outline weight and light
  direction identical to parent tiles.
- Edge overhang (grass lip over dirt) is drawn *inside* the
  64×32 diamond cell unless the pipeline supports overlap tiles — spill
  into the neighbour cell breaks masks, Y-sort, and repainting.
- Iso scope: transitions mostly custom; downloaded edit-use only if role-check proven, custom-fit
  transition art custom by default iso; downloaded only proven edit-use
  (source rule in `cainos-style-copy`). Name pack + licence per
  set; never commit raw store PNGs.

## Cuts, seams, repeat-lock

- **Cuts:** where the border line crosses the cell edge, pixel
  columns/rows must continue into the neighbour tile with no
  1px step, gap, or double outline. Check at 100% and game size,
  all four sides, including straight runs (not only corners).
- **Seams:** colour/value steps along a straight border, outline
  appearing/disappearing mid-run, or shadow direction flipping
  between mirrored tiles. A seam visible in the 10×10 proof at
  game size = FAIL even if each tile is fine alone.
- **Repeat-lock:** one centre/edge tile repeated makes a visible
  grid rhythm (same pebble, same grass tuft every tile).
  Mitigate with 2–4 variants per mask class (weighted, seeded),
  scatter that crosses cell boundaries in design but is baked
  per-variant, and value noise matched to Cainos density.
  Variants must share identical border cuts — variety inside the
  cell, identity on the edges. Repeat-lock judged on the 10×10,
  never on a 2×2.

## Proof contract (required, in order)

Render/export each terrain pair, at game size, integer scale,
no manual cell fixes between grids:

1. **3×3** — all corner cases: full centre, 4 outer corners,
   4 inner corners, isolated cell, plus shapes: plus/cross,
   T-junction, 1-wide corridor, diagonal staircase. Catches
   missing inner/outer corners and mask fallbacks.
2. **4×4** — a blob with one concave and one convex corner and a
   straight run ≥3: cuts/seams along runs, corner-to-edge
   continuity.
3. **10×10** — large fill with an organic boundary and a
   three-terrain junction: repeat-lock, variant distribution,
   seam rhythm, readability at game size.

Plus: same grids re-checked after Blazium import/integration
(screenshot in scene, player-scale reference), and the mask
table (pair, scheme, bit order, tile count, fallbacks = none).

Report PASS / FAIL / NOT RUN per grid. Independent QC scores via
`art-qc`; ≥80 moves on, <80 iterates on the rule set (not on
hand-fixes). Maker never self-QCs. Candidate until QC PASS +
integration + user look verdict. Device proof NOT RUN until run.

## Workflow

1. List terrain pairs for the map; assign scheme per pair.
2. Audit existing/downloaded set against mask completeness;
   list missing tiles before drawing anything.
3. Build mask table; encode in Tiled terrain set / LDtk
   AutoLayer / Blazium terrain (per `level-map-editors` pipeline
   choice — one pipeline per layer).
4. Paint proof grids with the autotile tool only. Log fallbacks.
5. Fix cuts/seams/repeat-lock in source tiles or rules; re-run
   all grids after every change.
6. Integrate, re-proof in scene, hand to independent QC with
   grids + mask table. Record exceptions (hand-placed cells)
   with reasons, or state "none".

## Elevation / cliff autotile (2026-12-30, user: "Add some hight to the world")

Full spec: `~/workspace/your_files/briarford-height/CH1-ELEVATION-SPEC.md`
(candidate; Gate 1A 0/18, device NOT RUN). Height does not create
an exception to the autotile-only rule — cliff edges are autotile
sets, and hand-placed terrace edges are the same QC FAIL as
hand-placed grass edges. `map-collision-y-sort` owns elevation
collision/Y-sort truth; this skill owns the cliff mask set.

- **Cliff set = terrain pair:** (high ground `E+1`) on (low ground
  `E`), chosen by mask from the authoritative elevation IntGrid —
  top lip, SW/SE faces (ΔE 32px per level),
  inner corner, outer corner, end cap, plus stair-mouth and
  ramp-mouth variants where a connector breaks the lip. A gap in
  the lip line *is* a connector mouth and must be one in the grid.
- **Scheme:** 47-tile blob logic for organic earth/grass cliffs
  (diagonal bit only counts with both adjacent edges), 16-tile
  Wang acceptable for built retaining walls (Briarford terraces,
  sanctuary platform) where corners are truly orthogonal. Record
  pair/scheme/bit order/tile count like any terrain pair; bit order
  identical across Tiled/LDtk/Blazium, translated only at export.
- **Transitions stay within a level:** grass↔dirt↔path↔stone↔water
  autotile on each plateau separately and never cross a level
  boundary — the cliff set owns the boundary. Path surface
  continues through ramp/stair connectors by rule (connector
  surface tiles), not by hand-painting the slope.
- **Stacked levels:** ΔE=2 = two face rows from the same set
  (upper face on lower face), mask-composed, not a special
  hand-drawn double cliff. ΔE=3 adjacent is banned in walkable
  space — insert a terrace shelf (spec §2).
- **Value/light discipline:** plateau top lightest, face one band
  darker, base AO strip darkest (warm Cainos browns, never pure
  black); lip highlight 2–4px on SE/SW faces; outline `#4F2913`
  family 1px native; mirrored corner tiles must not flip light/
  shadow direction. Height must read in greyscale at game size.
- **Art source (iso scope):** role-check first, mostly custom; downloaded edit-use only if proven,
  small palette-lock edits next; cliff/stair/ramp/bridge sets are
  the named **terrain-transition custom exception** only when the
  downloaded set lacks complete masks — then authored to Cainos
  exact style and held to identical mask/proof/QC bars. Raw store
  PNGs never in public repo; Pixel Snapper free CLI only (ban lifted 2026-12-30).
- **Proof (in addition to standard grids):** cliff 3×3 (inner/
  outer corners, isolated plateau cell, 1-wide terrace, end caps),
  4×4 (straight face run ≥3 + concave/convex), 10×10 (organic
  terrace + stair mouth + ramp mouth + bridge abutment), game
  size, zero manual fixes, fallback count 0, re-checked in scene
  after Blazium import. Documented exception cells (quest-scarred
  crater lip) logged in map README or FAIL.

## Pitfalls

- Hand-placing edges "just for this screenshot" — violates the
  user rule; the next repaint destroys it anyway.
- 16-tile Wang used for organic grass/water → notched diagonals.
- Diagonal bits pinned where blob reduction needs don't-care.
- Mirrored tiles with flipped light/shadow → seams on two sides.
- Variants that differ on border pixels → cuts break randomly.
- Three-terrain junction never tested; priority order undeclared.
- Proof only at editor zoom; repeat-lock invisible until 10×10
  at game size.
- Terrain data correct in Tiled/LDtk but lost/remapped on
  Blazium import — proof must include the in-engine check.
- Transition brighter/more saturated than both parents (tier
  clash, see `cainos-style-copy`).
- Calling it done on editor proof: no integration, no QC, no
  user verdict, device NOT RUN = candidate, always.

## Output contract

- Terrain pairs + scheme + bit order + tile/variant counts
- Mask table location; fallback count (must be 0 in proofs)
- 3×3 / 4×4 / 10×10 proof images at game size + in-scene shot
- Hand-placed exception list with reasons, or "none"
- PASS/FAIL/NOT RUN per grid; independent QC score (art-qc);
  device/playtest status stated honestly

## ISO autotile (user 2026-12-30, supersedes square tiles)

Diamond tile 64×32 true 2:1, edges slope ±2:1. Autotile terrain
only, no hand transitions: grass/path/cobble/water/corruption +
cliff lip/SE/SW faces/retaining/stairs both axes. Flat base ≥85%
+ sparse speckle, edge motif broken clusters, SE lit/SW 1–2 steps
darker, mirrored tiles re-shaded. Proof 4×4 repeat, 3×3 transition,
10×10 field, cliff corners/end-caps, in-engine day/night; no seam/
pattern-lock/graph-paper diamond. Independent QC ≥80; terrain
style-fit <80 blocker (see cainos-style-copy/art-qc).
