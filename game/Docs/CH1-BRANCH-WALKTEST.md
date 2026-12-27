# Chapter 1 map v2 — branch/settlement walk-test (LEVEL team)

**Status: candidate layout evidence only.** Headless BFS walk-test of the
authored v2 layout (`Assets/Data/WestMapLevel.cs` + `Gate1ALevel.cs`,
exported `Maps/west.tmx`) using the same 1u-grid blocking-prop +
height-band model as `Tools/validate_west_map.py`. Not a Unity
screenshot, not production art, not an uncoached playtest, not a device
verdict. Nothing published; no APK/GitHub. Skills: `level_design`
(greybox/graph/soft-lock, settlement standard), `eclipsia_game_dev`
(story-linear branches, gdd §29), `game_making_workflow` (LEVEL team,
disjoint map/level docs only — no code/geometry edited in this pass).

Diagram (planning, top-down, from authored data):
`~/workspace/your_files/ch1-map-v2-walktest/ch1-map-v2-walktest.png`
(render: `render_walktest.py` beside it; gold = story spine, teal =
optional branches). Companion: `Docs/CH1-MAP-V2.md` (layout remake).

## Validators re-run (2026-12-26, this pass)

- `Tools/validate_west_map.py` — **ALL PASS** (401 props, 13 zones,
  17 POIs; walkable fresh 14065 / pre-boss 14261 / post-boss 14362;
  resonance gate seals clearing, vista sealed pre-boss, city gate
  unbypassable, drop return loop, POI cadence/dead-time in budget).
- `Tools/validate_tiled_map.py` — **PASS** (authored == TMX == generated,
  43 edges, 3 terraces, 3 stairs).
- `Tools/validate_level_walk.py` — **ALL PASS (10/10)** (sorting probe,
  boss arena free floor 93%).

## Branch walk-test (new probes, BFS steps at 1u; ~5.2u/s run)

All secondary lanes claimed in `CH1-MAP-V2.md` are walkable pre-boss:

| Branch leg | Steps | Read |
|---|---:|---|
| Briarford green → ford east bank → orchard east lane | 13 + 5 | ford/orchard loop reachable; return is the same crossing (see F2) |
| Briarford north↔west / north↔south / west↔south gates | 25 / 27 / 16 | settlement circulates gate-to-gate, no dead-end spur |
| Millow yard → millrace west bank (footbridge) | 13 | crossing walkable (see F2) |
| Millow yard → south fields; north↔east↔SE↔south gates | 20; 16/12/15 | fields + full gate loop |
| Veywatch yard → east postern → ridge lane → banner fork | 13 + 29 | loop exists; via south gate is 16 total (see F3) |
| Veywatch yard → west postern → Aldenmere road | 15 + 43 | post connects west without entering vista precinct |
| Graves shrine from N / S / W / E entries | 11 / 10 / 8 / 10 | four authored entries all land |
| Banner shrine → sanctuary (shortcut) vs via banner fork | 40 vs 56 | shortcut is honest (saves 16 steps) |
| Crater → Millow (SW breach) / sanctuary → Veywatch | 71 / 46 | branch spokes inside budget |

- **Markers/NPCs:** `marker_alba/tomas/vey/nia/maren` and
  `marker_wilds_east_secret` all have walkable cells ≤0.4u from centre,
  reachable pre-boss (spawn legs 76/61/80/33/36/101 steps).
- **Settlement doors:** every house/well/stall/shrine (27 props) has a
  walkable cell adjacent to its footprint — no sealed building, no
  door facing a fence with no standing room.
- **Dead-end census (post-boss):** only **4 degree-1 cells** in the
  whole 128×128 map — (13,7) sanctuary stair side, (37,40)/(39,40)
  Veywatch chapel-grave pocket, (51,39) watch-tower corner. All are
  ≤2-cell authored pockets with a prop payoff, not lost-player traps.
- **Signposting:** every tested junction (banner fork, ford, both
  Veywatch posterns, graves north entry, Millow/Briarford gates,
  banner shrine) has a signpost or banner pair within 4.0u.
- **Intensity sawtooth (zone data):** crater 0.15 teach → approach
  0.35 → sanctuary 0.10 rest → causeway 0.50 → clearing 0.90 climax;
  branches sit below the spine (banner 0.30, graves 0.45, corruption
  0.75 optional-hard, settlements 0.10–0.20 rest). Shape is correct;
  encounter fill is the QC team's evidence, not re-judged here.

## Findings (tickets for owners; no geometry changed here)

- **F1 — Fresh-state branch access (story gate, verify dialogue):**
  with no resonance held, BFS from spawn already reaches Briarford
  (76), Millow (66), Veywatch (80), banner shrine (56), graves (48)
  and corruption front (90); only clearing/vista are gated. This fits
  wide-linear exploration, and Alba's meal is safely flag-gated
  (`AlbaInteraction`: named + remnant defeated, read-only check).
  Still to verify by story/code owners: Tomas/Vey first-meet dialogue
  and banner-shrine rest/respawn behaviour before Dawnbrand/naming —
  neither may assume the sanctuary beat has happened.
- **F2 — Water does not block (ford/footbridge are visual only):**
  stream/millrace `pool` props are non-blocking, so the x=50 stream
  column and x=-52 millrace column are walkable at almost every row —
  the player can wade anywhere; the ford gap, footbridge gap and
  hedge lines currently teach a crossing the collision does not
  enforce. Combined with the known clean-water sprite follow-up
  (`CH1-MAP-V2.md`), decide before art pass: blocking water with
  authored crossings (preferred — settlement founding reasons depend
  on it) or explicitly shallow/wadeable with the ford as the dry
  route. Either way, re-run this walk-test after the change; orchard
  and millrace loops must keep exactly the authored crossings.
- **F3 — Veywatch ridge loop has no payoff:** east-postern loop is
  42 steps yard→fork vs 16 via the south gate, with no POI/marker/
  secret on the ridge lane. Per level_design (branch shows a promise,
  delivers a payoff), add a micro-payoff (scout cache/grave/vista
  marker) at the ridge bend ~(55,22) or accept it in writing as a
  quiet scenic return. Do not add a POI without checking the 17-POI
  cadence caps in `validate_west_map.py`.
- **F4 — Causeway pinch read:** 21 of 31 cells on the
  sanctuary→clearing BFS path have clearance ≤1u to a blocking prop
  (authored narrow causeway). Acceptable as a build/climax approach
  with no pack on it, but dash/telegraph feel there is unproven —
  include the causeway in the first uncoached playtest route and the
  fixed-camera capture set; widen only on playtest evidence.
- **F5 — `Docs/WEST-MAP.md` was stale** (v1 counts); header updated in
  this pass to v2 numbers with a pointer here. Its planning tables
  remain proposals; code wins on conflict, as that doc already states.

## Not proven here

Uncoached playtest (fork/ford/postern route choice), Unity editor
capture at phone size, camera follow/clamp in the new settlement
lanes, sorting walk-test behind palisade/fence runs in-engine, POCO
perf/thermal, clean-water visuals. Candidate status stands.

## Resolution (LEVEL team, 2026-12-26 — level data/docs/Tiled only)

Skills: `level_design`, `eclipsia_game_dev`, `game_making_workflow`.
Edited only `Assets/Data/WestMapLevel.cs`, `Maps/west.tmx` +
generated `Assets/Data/TiledWestMap.cs` (pipeline export/import),
`Tools/validate_west_map.py`, and level docs. No art/combat/dialogue/
audio touched; no APK/publish/GitHub/delete; no new placeholders
(existing prop kinds only). Gate 1A still not passed.

- **F1 resolved by review + validator, no sealing:** settlements
  reachable before Dawnbrand is intentional wide-linear design
  (gdd §29; QC-06 early Alba visit allowed). Verified in code
  (read-only): Alba's meal requires named + remnant defeated
  (`AlbaInteraction`), Tomas/Vey are markers with no interaction
  wired yet (nothing assumes the sanctuary beat — whoever wires them
  must keep it that way), banner-shrine rest holds respawn until
  `remnant_broken` (QC-03), branch zones grant no story flags.
  `validate_west_map.py` now asserts fresh-state settlement/marker
  reachability alongside clearing/vista staying gated.
- **F2 fixed:** clean watercourses block. The 8 stream/millrace/
  marsh `pool` props are `blocking=true` and continuous through
  their settlement reaches and out the south boundary (Briar marsh
  and Millow stream extended to y=-63; orchard fences extended west
  to meet the stream, closing the bank slit). Only crossings in the
  settlement reaches: Briarford ford (gap y -35..-28) and Millow
  footbridge (gap y -32..-28, new signposts both banks). Walking
  around a stream source in the north wilds reaches the far bank
  but never a settlement entry. Corruption pools/wilds ponds/
  crater+clearing pools stay non-blocking hazard/shallow reads (no
  hazard-damage rule exists yet — honest limit). Validator proves
  wade cells blocked, crossing cells walkable, and shortest
  green→orchard / yard→west-bank routes cross only at ford/
  footbridge rows. **Cross-team break (resolved by integrator,
  2026-12-26):** `CandidateIntegrationSelfTests` failed 3 placements
  whose centres were already inside the watercourse footprints —
  `cand_briar_village_shrine` + `cand_shadow_shrine` (50.6,-38.6, in
  the Briar stream) and `cand_millow_orchard` (-51.8,-38.2, in the
  millrace). Moved to the banks: shrine + shadow (+ night shrine
  point) east bank inside orchard fence at 52.6,-38.6 (1.0u clear of
  `pool_briar_stream_b`); orchard tree (+ ambient leaves) west bank
  at -53.6,-38.2 (0.8u clear of `pool_millrace_b`). Placements are
  visual-only (no blocker added), centres on walkable ground.
  Also `PlaceholderVisualMap` clean-water key +
  channel reaches for the extended footprints, and the spire desire-
  line ribbon shortening, remain visual-map follow-ups.
- **F3 fixed:** ridge bend (~55,22) holds a scout-cache glint marker
  + watch grave + signpost (`marker_ridge_scout_cache`,
  `grave_ridge_scout`, `signpost_ridge_bend`). No new POI (17-POI
  cadence unchanged); reward wiring is gameplay's, same as all
  secret glints today.
- **F4 fixed in geometry, feel still unproven:** causeway widened
  southward into a band-1 bay (`terrace_causeway_bay` 0,12,10,2;
  south wall moved to y=11.4; `cause_column` moved from the lane
  (5,15.6) to the bay corner (0.6,12.4)). Corridor 4u→6u deep;
  sanctuary→clearing path cells at ≤1u clearance 21/31 → 16/32
  (remaining pinch is gate/stairs/sanctuary interior). Gate, stairs
  and no-pack build beat unchanged. Dash/telegraph feel still needs
  the uncoached playtest + fixed-camera capture.
- **Verticality/branch payoff:** wilds spire precinct overlook
  implemented (VERTICALITY-CH1 deferred #1): `terrace_wilds_spire_
  overlook` (-36,3,10,11.5, band 1), `stairs_wilds_spire` climbing
  east from the north-road desire line, signposted south drop to
  the meadow looping back to the north road; 11 precinct props
  re-banded to 1, POI `west_wilds_spire` now on high ground.
  Totals: 423 props, 7 terraces, 6 stairs, 17 POIs, 13 zones.

Proof (headless/BFS only — no Unity screenshot, device or uncoached
playtest): `validate_west_map.py` ALL PASS (incl. new water/ridge/
causeway/fresh-gating/spire checks; walkable fresh 13801 / pre-boss
14015 / post-boss 14116); Tiled round-trip PASS (authored == TMX ==
generated, 423 props); `validate_level_walk.py` 10/10;
`run_validators.py --all` PASS 22/22 validators; `run_self_tests.sh`
25/26 suites (only the 3 candidate-in-water placements above).

## Follow-up (LEVEL team, 2026-12-26 — Aldenmere shelf + 256 anchors)

Aldenmere vista marble shelf implemented (VERTICALITY-CH1 deferred
#2, geometry corrected: terrace starts at the stair top y52.6, not
at the checkpoint) and the 13 clean unplaced Production256
candidates given level-verified placement anchors / explicit holds
in `Docs/CH1-LEVEL-PLACEMENT-256.md`. Totals: 425 props, 8 terraces,
7 stairs, 17 POIs, 13 zones. Proof: `validate_west_map.py` ALL PASS
(shelf sealed pre-boss / climbable post-boss / drop loop / city
gate sealed both states / 256 anchors), Tiled round-trip PASS
authored == TMX == generated. Headless BFS only — no Unity
screenshot, uncoached playtest or device claim; Gate 1A not passed.

## Independent level audit (LEVEL team, 2026-12-27)

Skills: `level_design`, `eclipsia_game_dev`, `game_making_workflow`.
Method beyond the validators: fine-grid (0.25u) directed walk with the
real foot box (0.60x0.36), HeightField no-climb rule and gate states
(fresh / resonance / post-boss); prop band vs height-under-centre;
blocking-footprint overlap census; cross-band sorting probe;
staging/escort waypoint + segment samples; interact standing spots.

Proven good (no change): **0 trapped cells** in all three states
(every reachable cell can return to spawn — no soft-lock); unreachable
cells are exactly the gated causeway/clearing (fresh), vista precinct
(pre-boss) and locked city interior; spine legs spawn->shrine ~6.2s,
->boss ~11.5s, ->Alba ~14.0s at run; every marker/secret/shrine has a
free standing spot within 1.4u; escort waypoints all free (segments
slide along `stairs_sanct_side_w`/`approach_banner` only); branch
overlooks all carry a secret/POI payoff; only 2 degree-1 cells
(Millow fence notches). Water blocks except ford/footbridge (F2
holds at foot-box scale).

Fixed in level data only (`WestMapLevel.cs` -> TMX -> generated,
454 props / 12 terraces / 11 stairs; tileset sheet byte-identical):
- `tree_orchard_e` band 0->1 (centre on orchard terrace; sank and
  sorted under it — only prop besides vista walls with band !=
  height under centre; now zero such props).
- `vista_wall_w/e` split at shelf edge y=52.6 into court (band 0) +
  `vista_wall_w/e_shelf` (band 1); the single band-0 run centred on
  the shelf sorted in front of Elyra on the shelf.
- Clipping overlaps removed: `tree_vey_a` was fully inside
  `house_vey_b` (moved east of command house); `bush_wilds_spire`
  shared `tree_north_road_b`'s footprint (moved); `signpost_graves_e`
  overlapped `banner_south_road_a` (moved); `wagon_millow_grain`
  corner in `house_millow_a` (shifted); `briar_fence_stream_n/s` ran
  through house_briar_d/c east edges (shifted to bank x=49.3, ford
  gap unchanged); `banner_alden_road_a` clipped
  `wall_corruption_line_b` (shifted). Remaining overlaps are
  wall-wall corners and pool-fence junctions only.

Owed (not level-data): retaining/stair-side walls (band 0, centre
below terrace) sort in front of Elyra standing on the terrace
against their inner face (`sanct_wall_n`, `cause_wall_n`,
`clear_wall_e/n_*`, stair side walls) — base band is correct in
data, so this is a builder/IsoMath sorting question needing a
fixed-camera screenshot verdict, not a data edit. Baked WestCells
Addressables scenes need a rebake for the 8 moved/split props
(integrator, Unity editor). Uncoached playtest + POCO still owed;
Gate 1A not passed.

Proof: `validate_west_map.py` ALL PASS (454 props; walkable fresh
13786 / pre-boss 14000 / post-boss 14096); `validate_tiled_map.py`
PASS authored == TMX == generated (454/12/11);
`validate_level_walk.py` ALL PASS 10/10. Headless only.
