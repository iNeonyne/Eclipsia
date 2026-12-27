# Chapter 1 level placement — 13 clean unplaced 256 candidates (LEVEL team)

2026-12-26. Skills: `level_design`, `eclipsia_game_dev`,
`game_making_workflow`. Scope: level data/Tiled/docs only — no art
PNGs, gameplay/presentation code or audio touched; no placeholders
added; no APK/publish/GitHub/delete. Gate 1A still not passed.
Everything below is **candidate**, not final (independent QC decides
final; maker ≠ checker).

## Which 13, and what "placed" means here

`Assets/Presentation/Production256/` holds 16 candidates
(`Docs/CH1-ART-256.md`, validator-clean: semi-alpha/magenta/vivid
purple/bright red all 0). Two are placed (`ENV_BriarfordHouse_256`,
`ENV_AlbaHouse_256` via `CityWorld256.cs`); `ENV_MarketStall_256`
was rejected as a duplicate/oversized stall (`CH1-CITY-WORLD-QC.md`).
The remaining **13** are the clean unplaced set. Their placement
code lives in gameplay/presentation files owned by other teams, so
this pass does the level half properly instead of guessing in their
files: every asset gets a level-verified anchor (authored prop
footprint/band/blocking to overlay, or the exact swap-in slot),
foot centre, scale to authored height, sorting rule and route role —
or an explicit hold with the reason. Anchors are asserted in
`Tools/validate_west_map.py` so they cannot silently drift.

Signal colours (canon): white crystals = Elyra/sanctuary language,
purple = corruption only, red = danger/telegraph, navy = church/
route. None of the 13 may be recoloured into another signal.

## Place / swap-in ready (10)

| Asset (canvas, world u) | Anchor | Foot centre | Band / footprint | Scale | Route / legibility role |
|---|---|---|---|---|---|
| `ENV_VillageWell_256` (768×896, 3.0×3.5) | overlay `well_briarford` | (40.1, −27.7) | band 0, existing 1.6×1.2 blocking+tall | 0.80 (authored height 2.8u) | Briarford market-green landmark; splash ambient already at (39.5,−29.6) |
| `ENV_VillageShrine_256` (768×640, 3.0×2.5) | swap for `village_shrine_hd` (`cand_briar_village_shrine`) | (52.6, −38.6) | band 0, east-bank orchard, clear of blocking stream; visual-only today — integrator either registers a 1.8×1.0 blocker or keeps the visual-only precedent, never both sprites | 1.0 | Ford-crossing payoff on the orchard loop. White crystal reads safe/rest but it is **not** a sanctuary: no respawn/rest wiring, do not gold-light it |
| `ENV_AncientTree_256` (832×960, 3.25×3.75) | overlay `tree_wilds_e` (south meadow copse) | (−19.6, −27.6) | band 0, existing 0.8×0.8 blocking+tall trunk; canopy overhang is visual only, foot-Y sorting | 1.0 | Branch landmark between Millow and the graves south road — one ancient tree, not a stamp; open ground so the canopy hides no lane/telegraph |
| `ENV_MarbleWallBroken_256` (832×640, 3.25×2.5) | overlay west segment of `vista_gate_wall_west` | (6.2, 54.3) | **band 1** (new Aldenmere marble shelf), existing 6.2×0.6 blocking+tall run | 0.64 (authored wall 1.6u) | Ruined-capital material language on the post-boss gate reveal. Broken segment on the flank only — the locked gate itself stays intact so it never reads as a breach or climb route |
| `ENV_AlbaHearth_256` (832×768, 3.25×3.0) | swap for `cand_int_hearth` alcove slot | (42.15, −25.65) | interior alcove, visual-only precedent | match HD slot | Meal/night staging; night variant missing (below) |
| `ENV_AlbaTable_256` (832×640, 3.25×2.5) | swap for `cand_int_table` | (44.75, −27.15) | interior alcove centre | match HD slot | The first-meal table; one table per room (city-world duplicate already rejected) |
| `ENV_AlbaBed_256` (832×640, 3.25×2.5) | swap for `cand_int_bed` | (41.65, −27.65) | interior alcove west side | match HD slot | Night-close rest read |
| `ENV_AlbaShelves_256` (640×896, 2.5×3.5) | swap for `cand_int_shelves` | (44.15, −25.35) | interior alcove back row | match HD slot | Back-row dressing; check against city-world pantry/wardrobe already staged — swap, never double furniture |
| `TIL_MarblePlaza_256` (512×256, 2×1 diamond) | Aldenmere vista shelf processional strip | axis cells around POI (16, 53), south of gate line | band 1 ground, ground sorting band, centre pivot | 1.0 | Climb → marble axis → locked gate reveal. Limited strip only: tile lattice/repetition is maker-flagged, so no field-stamping until a/b/c variants + 3×3 seam QC pass |
| `TIL_Floorboards_256` (512×256, 2×1 diamond) | swap for `tile_hd_floorboards` in `CandidateIntegration.InteriorTile` | Alba alcove grid around (44.75, −27.25) | interior ground | 1.0 | Alcove floor; rug diamonds stay HD until a 256 rug exists |

Interior caveat (all four Alba swaps + floorboards): no night
variants exist in the 256 set, while the alcove has a night-close
state. Integrator must either keep the HD night sprites for the
night state (mixed density, declared) or wait for 256 night
variants — silently reusing day sprites at night breaks the
chapter-close read.

## Conditional / hold (3) — do not place yet

| Asset | Hold reason | Anchor when cleared |
|---|---|---|
| `ENV_NavyBanner_256` (512×1024, 2.0×4.0) | Cross is antique gold; canon church banner is navy with muted **red** cross (`CH1-ART-256.md` QC finding 2). Gold is the sanctuary/safe signal — placing it on the route would lie about meaning | Recolour cross, then overlay a decision-point pair only (e.g. `banner_briar_gate_a/b` at (39.55,−20.85)/(44.55,−20.85), band 0, 0.3×0.3 blocking+tall, scale 0.70 to authored 2.8u). Banners are decision-point pairs, never road stamping |
| `TIL_Grass_256` (512×256) | Visible lattice seams/repetition in 3×3 (maker-flagged, QC-confirmed); city terrain tiles won the ground | After a/b/c variants + seam QC: Briarford green / meadow ground, ground sorting band |
| `TIL_DirtRoad_256` (512×256) | Same seam failure; wheel bands repeat obviously | After variants: banner spine (x=42) / south road ribbons, replacing — not underlaying — the current road read |

## Walk-test / proof (headless BFS only)

- `Tools/validate_west_map.py` — ALL PASS, including new anchor
  checks (well/tree/wall/banner authored band+blocking+tall,
  shrine spot walkable clear of the blocking stream, alcove centre
  reachable pre-boss) and the Aldenmere shelf checks below.
- Tiled round-trip PASS: authored == `Maps/west.tmx` == generated
  `TiledWestMap.cs` (425 props, 8 terraces, 7 stairs).
- Not proven: in-engine sorting behind well/tree/wall at phone
  size, canopy occlusion, tile seams in scene, night alcove,
  uncoached playtest, POCO. Candidate status stands; integrator
  captures at fixed cameras before any final claim.

## Verticality shipped with this pass

Aldenmere vista marble shelf (VERTICALITY-CH1 deferred #2,
geometry corrected — see that doc): court band 0 → authored stairs
(14, 48.6, 4×4) → band-1 shelf (4, 52.6, 24×10.4) carrying the
locked city gate; POI `aldenmere_gate_vista` moved onto the shelf
(16, 53); memorial grave moved out of the stair lane to its east
flank; signposts at stair foot and shelf drop edge; south-edge
one-way drop loops back through the court. Totals: **425 props,
8 terraces, 7 stairs**, 17 POIs, 13 zones. Pre-boss vista sealing
and locked-city-gate unbypassability re-proved by BFS in both
states.

## Resolution (LEVEL team, 2026-12-26 — 10 integrated + Ch1Next256)

The 10 ready placements are wired in `Assets/Gameplay/CityWorld256.cs`
(level-builder placement data; view/blocker registration already
generic in `CityWorld256View`) at exactly the anchors above: well /
ancient tree / broken marble wall overlays, village-shrine swap-in
with registered 1.8×1.0 blocker, Alba hearth/table/bed/shelves +
floorboards day swap-ins (HD night set kept at night), marble plaza
strip on the band-1 shelf. `CityWorld256.Validate` asserts all 10
placed, held sprites absent, band-1 placements on a terrace;
`WalkTest` BFS-proves Briarford routes, shrine/tree blocking,
orchard loop, shelf plaza + locked-gate/broken-wall unbypassability
and foot-Y sorting around well/shrine/tree/wall/table. The 3 held
assets (navy banner gold cross, grass, dirt road) plus market stall
stay unplaced.

Remaining clean unplaced set — `Ch1Next256` (18 candidates,
`Docs/CH1-NEXT-BATCH-256.md`): **17 placed** at level-verified
anchors in the same placement data, footprints/blocking from
`manifest_ch1next256.json`, new blockers asserted clear of authored
blocking footprints: ancient milestones A/B at decision points
(banner fork shoulder 45.5,15; south-road edge −18,−36.8),
flowering-cream shrubs A/B in Briarford gardens + dry shrub on the
battlefield, mossy boulders on the east ridge / south wilds, vine
ruin walls A/B on the band-1 east/south ruin overlooks, war remains
west of the banner road, corruption spikes A/B in the front (clear
of guard homes) vs cleansed sprout east of the sanctuary stairs,
ash tile pair west of the graves battle line and cracked-marble
pair on the Aldenmere shelf west flank (limited patches only —
repetition maker-flagged, no field-stamping).
`ENV_FootbridgeDamaged_256` held: missing plank reads impassable
over the intact integrated footbridge; repair-state swap is an
integrator/art call. Candidate only throughout; independent QC
decides final. Gate 1A not passed.

Proof (2026-12-26): `validate_west_map.py` ALL PASS (452 props,
12 terraces, 11 stairs; cadence/dead-time in VERTICALITY-CH1
resolution), Tiled round-trip authored == TMX == generated,
`validate_level_walk.py` 10/10, `run_self_tests.sh` 27/27 ALL GREEN,
`run_validators.py --all` 21/22 (only `validate_asset_naming.py`
fails on parallel art-team cast256 sheets not yet registered —
not level files). Real Unity captures (xvfb batchmode, 2400×1080,
candidate art, maker capture not independent QC):
`Docs/level-placement-256-unity-well.png` (Briarford well/market),
`Docs/level-placement-256-unity-interior.png` (Alba meal alcove),
`Docs/level-placement-256-unity-wall.png` (Aldenmere shelf/plaza;
shelf ground still reads grass-checkerboard with the broken wall at
frame edge — ground-tile/art follow-up, geometry proof is BFS).
Each capture asserts CityWorld256 validate + walk-test PASS
(104 placements), HD swap-in suppression and live shrine blocker.
