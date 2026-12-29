# Cycle 2 Lane A — Briarford town/districts integration (CANDIDATE)

Ownership: `arena-blazium/maps/briarford_cainos_proof.gd` (town proof scene)
+ this evidence dir only. Raw store PNGs copied into
`arena-blazium/local_assets/` (gitignored `*`, verified) — never commit.
No publish/push/APK/spend/credit/delete/paid. Pixel Snapper not used.
Elyra = existing sprite only; variant-3 triangle NOT locked; A-114 one
blade, no weapon shown. Candidate only — user look verdict owed,
independent QC owed (maker ≠ QC), Chapter 1 NOT READY, Gate 1A unchanged.

## Conflict resolution (proposal implemented as candidate)

**A layout vs Lane D 8 districts:** Lane D wins as structure. Cycle-1 A
plaza/inn/shop/cottages were a style proof, not a layout; D gives every
district a gameplay job, shops/inn/homes on walked routes, 3 loops.
A anchors reused where they fit (shop+well on green, thatch/log houses).
Inn merged into Alba's Hearth Quarter per D proposal (canon has Alba's
meal/home, no separate commercial inn) — verdict still owed.

**Shrine/graves west-road (Lane C) vs town-east (Lane D): BOTH, distinct.**
- West road (Lane C): Banner Shrine + leaning roadside graves are
  discovery branches off the crater→Briarford spine with choice flags +
  Alba/Maren reader lines at the meal. Moving them into town would break
  that beat order (found before arrival, read back at table).
- Town east (Lane D district 7): Shrine & Graves Rise = quiet vista,
  tended upright graves, future plot unmarked in Ch.1. No Lane C trigger
  duplicated here; different place, different job (rest/lore vs choice).
- Working labels disambiguate: "Banner Shrine (west road)" vs
  "Shrine & Graves Rise (east)". Both implemented + BFS-reachable.

## Implemented in proof scene (3840×2176, zoom 1.0 game-size)

Districts 1 West Entry/Ford Gate, 2 Market Green (shop/well/stalls/
banner pole), 3 Hearth Quarter (Alba warm-lit thatch + cottage + herb
garden), 4 Craft Row (smith + storehouse), 5 North Homes Lane (3 homes
+ briar landmark), 6 Orchard & Ford (rows, hut, muted ford + stepping
stones), 7 Shrine Rise east (Cainos arch/statue/tended graves/bench),
8 East Road/Vista (soft gate barrier + sign + broken cart + briar hedge
+ pale Aldenmere silhouette). 10 houses.
Golden path 1→2→3 (west road → green → dirt lane → Hearth forecourt).
Loop A ring, Loop B hearth/orchard/craft, Loop C shrine steps, north
back alley, west branches rejoin. East soft gate blocks onward travel
diegetically; vista anchor reachable, no trap.

## Defect fixes (existing Cainos/Modular assets first, no new downloads)

- **Checker paving:** cause = grass-sheet cobble rows (grass gaps).
  Plaza now Cainos Stone Ground flat tile (#878579, style-sheet base)
  + sparse speckle; lanes = same tile warm-tinted dirt. Checker gone.
- **Cyan windows:** Modular cyan pane rows never used. Shuttered windows
  by day, warm-lit at Hearth/Ford hut (zero-cyan tiles, census-checked),
  pale frame behind. Doors muted, brown variants only (red/green gone).
- **Flat roofs:** ridge beam + highlight, north/south value-stepped
  slopes, gable ends, eave contact shadow (#38170D 20%), chimney+smoke;
  wood roof rotated so source ridge runs horizontal.
- **Shadows:** warm #39160A 30% ellipses under houses/trees/props/
  player/gate (97 in scene) + Cainos plant/props-with-shadow sheets.
- Ford water: Modular water stripes replaced with muted flat + dashes.

## Proof

- `01_numbered_game_size.png` — 1280×720, camera zoom 1.0, numbered.
- `02_numbered_districts_overview.png` — districts 1–8 + W numbered
  (overview zoom, explicitly NOT game-size).
- `test_log.txt` — headless self-test, RESULT PASS (14 checks):
  assets local, ground 2040 cells, 8 districts/10 houses, shadows,
  window kinds, golden BFS, all-districts loop/soft-lock BFS, west
  branches BFS, east gate blocks BFS, golden-path physics walk
  (west road→green→Hearth), collision house/tree/east gate,
  camera zoom 1, Y-sort walk-behind structure.
- Run: `blazium --headless --path arena-blazium
  res://maps/briarford_cainos_proof.tscn -- --selftest`
  Shots: `xvfb-run blazium --path arena-blazium --resolution 1280x720
  res://maps/briarford_cainos_proof.tscn -- --shot=game|overview --out=…`

## PASS / FAIL / NOT RUN

- Districts/golden/loops implemented + BFS + physics walk: **PASS**
- Walk/collision/Y-sort/camera headless: **PASS**
- Checker paving / cyan windows / missing shadows: **PASS (fixed)**
- Flat roofs: **PARTIAL** — ridge/gable/eave/chimney read, but roof
  planes still large/flat at game size; needs authored roof tiles or
  Modular roof recolour pass. Candidate, not final.
- Windows: **PARTIAL** — no cyan, but shuttered windows read weak/
  shelf-like on log walls at game size.
- Plaza: **PARTIAL** — Cainos-flat is authentic but bare; stalls are
  benches/rugs/crates, no true market-stall canopy yet.
- Interiors, NPC anchors/schedules/pathing, quest triggers/flags:
  **NOT RUN** (not in this scene; Lane C/D specs only)
- Device/FPS/touch/listening/fresh-player playtest: **NOT RUN**
- Independent QC: **NOT RUN** (owed) · User look verdict: **OWED**
- Strictly-final art: **0** — everything here is candidate.

## Verdicts owed (via parent, user sleeping — no spam)

1. Both-shrines resolution (west Banner/graves + east Rise) OK?
2. Inn merged into Hearth vs separate inn building?
3. District working labels as internal labels OK?
4. Roof/window/plaza candidate look at game size (image 01)?
