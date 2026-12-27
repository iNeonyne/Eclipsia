# Architecture benchmark — modular house set (CANDIDATE, not final)

Maker A. Independent QC pending; maker does not self-QC. Display scale 1.0,
2:1 dimetric, light top-left (SW lit / SE shaded), Elyra visible ~75px,
door opening 92px, iso tile 80x40. No baked ground/shadow plate.
Source (deterministic, palette-exact PIL): `tools/benchmark/make_arch_benchmark.py`
Proof composite (tools only, not a shipped asset):
`tools/benchmark/arch_benchmark_proof.png`

Richness target: art bible §2 + Neonyne-liked architecture benchmark
(layered tiled roof, dormer, stone chimney, deep openings, coursed stone
foundation, load-bearing timber frame, ivy, warm lit glass, banner,
barrels) as modular in-game sprites. Terracotta roof retained — bible §2.6
does not authorise the reference's navy roof. 37 opaque colours total
across the set (<48), binary alpha, deliberate clusters, no speckle.

## Files, canvases, pivots (pivot = sprite origin, centered=false offset=-pivot)

| file | canvas | pivot | notes |
|---|---|---|---|
| arch_house_base.png | 384x356 | (185,258) | same canvas/pivot as briarford_house.png; walls, gable, timber, stone foundation, deep recessed openings, ivy, lantern, step |
| arch_house_roof.png | 384x356 | (185,258) | overlay, stacks exactly on base at same node position; tiled main slope, ridge caps, dormer + lit window, stone chimney/twin pots, gable bargeboards, eave fascia/gutter/rafters/downpipe, door lean-to awning |
| arch_door.png | 72x124 | (29,110) | bottom-edge midpoint; arched plank door, iron straps/studs, ring handle |
| arch_window_lit.png | 84x96 | (42,68) | frame bottom-edge midpoint; SW-plane lit window, shutters, flower box |
| arch_banner.png | 76x112 | (38,12) | pole centre/hang point; navy, red cross, gold border/fringe |
| arch_barrels.png | 132x92 | (66,86) | bottom centre; 3 barrels (1 planted), crate, log ends |

Footprint/collision/Y-sort: inherit briarford_house spec
(`../BRIARFORD_HOUSE_TREE_SPEC.md`): footprint corners
S(205,338) W(25,248) E(345,268) N(165,178), collision diamond rel. pivot
(20,80) (-160,-10) (-20,-80) (160,10), separate contact shadow.

## Exact placements in house-canvas coordinates (top-left paste offsets)

- Roof: (0,0) over base.
- Door: paste (228,202); door bottom edge lands exactly on the base
  opening bottom edge (242,320)-(272,305), 92px tall.
- Window (SW openings, top-lefts (50,178) and (130,218) in base):
  paste (24,166) and (104,206) respectively; frame corners coincide
  with the recessed openings. SE window in base is shuttered (no module).
- Banner: pivot on base bracket end (356,162) -> paste (318,150);
  hangs past the SE corner. Canvas may extend past house canvas; place
  as its own node at bracket world position.
- Barrels: free prop, pivot = ground contact centre; proof places pivot
  at house-canvas (364,342), in front of SE foundation.

Layer order at one house node: base -> door/windows -> roof -> banner;
barrels Y-sorted by pivot. Import: lossless, mipmaps off (validator pattern).
