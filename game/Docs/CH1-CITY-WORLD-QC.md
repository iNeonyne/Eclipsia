# Eclipsia Ch1 city-world assets — independent QC + integration — 2026-12-26

Skills: `eclipsia_game_dev`, `level_design` +
`Docs/PIXEL-ART-UNITY-PIPELINE.md`. Scope: priority subset of the
141 city-world candidates (`your_files/city-world-assets/`) plus
the 16 art-team 256 candidates (`Assets/Presentation/Production256/`)
for Ch1: clean water/stream, Briarford buildings, Alba interior,
market stalls, terrain transitions. Story staging files and
validator files untouched (parallel teams). No APK/publish/GitHub.
**Status: integrated CANDIDATES, 0 new final.**

## Independent QC method

Maker ≠ checker. Measured (PIL/numpy, all 31 priority assets):
canvas/world size at 256 PPU, semi-alpha, magenta residue, purple,
bright red, unique colours, opaque bbox/margins. Visual:
contact sheets on white/dark + in-engine captures at phone
resolution. In-engine: placement vs authored West level,
foot-Y sorting, foot-box collision, BFS walk-test.

Measured summary: semi-alpha 0 and magenta 0 on all 31. Terrain
tiles exact 512×256 diamonds, 35–45 colours, opaque 65536 px =
exact diamond. Art-team 256 props palette-quantized (160 colours).
City-world props carry 34k–154k unique colours (smooth AI shading,
not a controlled pixel palette) — the main reason none is final.
City houses declare 2.45–3.23u height vs authored house 4u /
Elyra 1.5u, so integration scales 0.95–1.25×; stalls 2.25–2.5u vs
authored 3.2u, scaled 1.15–1.2×. Lit windows in daytime scenes.

## Integrated (18 assets, 44 placements)

Files: `Assets/Presentation/CityWorld256/` +
`Assets/Resources/CityWorld256/` (16 city-world, 256 PPU, point
filter, no mipmaps/compression, foot pivot props / centre tiles),
art-team houses reused from `Production256/`. Data/validation/
walk-test: `Assets/Gameplay/CityWorld256.cs`. View (self-install,
disjoint): `Assets/Presentation/CityWorld256View.cs`. Capture:
`Assets/Editor/CityWorld256Screenshot.cs`.

- Briarford buildings (overlay authored 3×1.7u blocking+tall
  house footprints, foot-centre sorting +2):
  `ENV_BriarfordHouse_256` (house A), `ENV_HouseTimberTwoStorey_256`
  (B), `ENV_HouseStoneSlate_256` (C), `ENV_AlbaHouse_256` (D, Alba
  hearth house), `ENV_HouseCottageThatch_256` (E).
- Market stalls: `ENV_MarketStallProduce_256` +
  `ENV_MarketStallCloth_256` overlay authored 2.2×1.2u blocking
  stall footprints; `ENV_MarketStallPottery_256` new on the green
  edge, 2.0×1.1u footprint registered as a live `Blocker` in
  `CollisionWorld` by the view.
- Clean water/stream: `ENV_CleanStreamSegment_256` ×2 over the
  authored stream pool footprints (non-blocking), `TIL_WaterClean_256`
  ground tiles beneath, `ENV_WoodenFootbridge_256` at the ford gap
  (walkable, foot-centre sorting), `TIL_MarshReedsEdge_256` at the
  SE marsh pool.
- Terrain transitions: `TIL_CobblePlaza_256` market-green grid,
  `TIL_GrassCobbleTransition_256` east-edge row (ground sorting
  band, 1×1 ground cells).
- Alba interior additions (alcove group, visible only while the
  existing alcove is staged; declared footprints, no live blockers
  by alcove visual-only precedent): `ENV_AlbaRugRound_256`,
  `ENV_AlbaKitchenCounter_256`, `ENV_AlbaPantryShelves_256`,
  `ENV_AlbaWardrobe_256`.

## Rejected / deferred in the priority subset (13)

- `tile_water_clean_b` — 98.9% pixel-identical to `tile_water_clean`
  (mean abs diff 0.35); not a usable variant.
- `tile_dirt_road_corner` — corner geometry illegible, pale patch
  reads as sand, palette clashes with the dirt-road tile family.
- `tile_meadow_cleansed_flowers` — sparse cream dots read as litter
  at phone size; cleansed-meadow beat is not Briarford Ch1.
- `house_miller_attached_shed` — Millow subject, long low
  silhouette; deferred to Millow, not a quality fail.
- `travelling-merchant-cart` — shafts extend beyond any honest
  footprint and would clip the lane; needs parked placement design.
- `dining-table-bowls`, `fireplace-mantel-variant` — duplicate
  subjects of the art-team `ENV_AlbaTable_256` / `ENV_AlbaHearth_256`
  and the staged HD alcove; one table/hearth per room.
- `ENV_MarketStall_256` (art-team) — duplicate subject, oversized
  3.5×3.0u canvas with 100px side padding vs 2.2×1.2u stall
  footprint; city stalls fit the authored stalls better.
- `ENV_AlbaHearth_256`, `ENV_AlbaTable_256`, `ENV_AlbaShelves_256`
  (art-team) — art passes, placement deferred: the staged HD alcove
  already occupies those exact slots (double furniture otherwise).
  Swap-in is a staging-team decision.
- `TIL_Grass_256`, `TIL_DirtRoad_256` (art-team) — visible lattice
  seams/repetition in 3×3 (maker-flagged, confirmed); city terrain
  tiles are periodic and seam-clean, so they win the ground.

Remaining 110 city-world + 8 art-team assets were outside the
priority subset and remain un-QC'd candidates, not integrated.

## Proof

- `bash Tools/run_self_tests.sh` — all assemblies compile
  (Gameplay/Presentation/Editor incl. new files), **26/26 suites
  PASS**. (New walk-test is not wired into the runner: validator
  files are parallel-team owned; it runs inside the capture tool.)
- Capture tool runs `CityWorld256.Validate` (unique ids, in
  bounds, new blocker clear of authored blocking footprints,
  overlays over authored props) + `WalkTest` (BFS 0.25u grid,
  foot-box expanded: north gate → green → ford, green → south
  gate, pottery footprint actually blocks, foot-Y sorting
  south-in-front / north-behind a house) and fails on any error.
- Real Unity screenshots (2400×1080, actual game scene):
  `Docs/city-world-256-unity-city.png`,
  `Docs/city-world-256-unity-interior.png`.

## Why candidate, not final / honest limits

1. City-world props are not palette-controlled pixel art
   (34k–154k colours) and needed 0.95–1.25× scale correction;
   point-filtered non-integer scale = uneven texels. Re-author or
   palette-quantize + re-QC before final.
2. House/stall overlays double-draw over the authored sprites
   beneath (precedent: candidate house variants); removing the
   underlay is a builder-team change.
3. New pottery blocker has movement collision but no LOS entry
   (LOS registry is builder-owned); interior footprints are
   declared, not live (alcove precedent).
4. Lit windows in daytime; no night variants in this subset.
5. No POCO/device proof; editor capture at phone resolution only.
   Static props do not owe per-asset device proof, but Gate
   1A-Production still does.
6. Authored purple pool decal still peeks around the clean-stream
   segment on the east edge (builder-owned ground); water tiles
   sit above it, segment banks do not fully cover it.
7. Observed, not touched: existing candidate house overlays sit
   at (49.5,-34.25)/(49.25,-27.5), which on the current West map
   is the stream/ford, not authored houses — staging team to check.
