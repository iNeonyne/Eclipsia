# Chapter 1 verticality — audit, implemented overlooks, deferred plan

2026-12-26. Scope: West map v2 (`Assets/Data/WestMapLevel.cs` +
`Gate1ALevel.cs`, 128×128, bounds −64..64), Tiled pipeline
(`Maps/west.tmx` ⇄ `Assets/Data/TiledWestMap.cs`). Story spine,
branches, gates, POIs, encounters unchanged. Gate 1A not passed; this
is greybox/candidate level geometry, no production-art, APK, publish
or device claim.

## How height works here (existing mechanics, unchanged)

- `HeightField` (`Assets/Core/CollisionWorld.cs`): height = stair
  interpolation inside a stair rect, else highest terrace band under
  the foot centre, else band 0. Bands in use: 0, 1, 2.
- No-climb: `ElyraController` rejects any move that gains >0.1u height
  unless the destination is on stairs (slides along the edge instead).
  Drops off a terrace edge are legal and one-way — there is no fall
  damage or fall animation; height (and render offset) snaps.
- Collision is foot-box + band: a prop blocks only on its own band
  unless `tall` (blocks every band). Props standing on a terrace must
  therefore be authored with `band` = terrace band, or they render
  sunk at band 0 and (if not tall) stop blocking on top.
- Rendering (`GreyboxLevelBuilder`): terraces get extruded cliff faces
  + base AO on the **south and west (front) edges only**, zone tiles
  on top at band height, lighter tint per band; stairs render as 5
  tread slices with risers; props/actors sort by foot position +
  height band. North/east terrace edges have no cliff face — a drop
  there reads from the top diamond edge + signposting only (art
  follow-up below).

## Audit: verticality before this change

All height lived in the opening spine; the other ~98% of the map was
flat band 0 (`WestMapLevel` header said so literally).

| Element | Rect (x, y, w, h) | Band |
|---|---|---|
| `terrace_sanctuary` | 10, 8, 12, 10 | 1 |
| `terrace_causeway` | 0, 14, 10, 4 | 1 |
| `terrace_clearing` | −8, 22, 16, 12 | 2 |
| `stairs_sanctuary` | 14, 4, 2, 4 (axis y) | 0→1 |
| `stairs_clearing` | 0, 18, 2.4, 4 (axis y) | 1→2 |
| `stairs_sanctuary_east` | 22.6, 11, 4, 4 (axis x) | 1→0 |

- Terrace area 352u² of 16384u² = **2.1%** of the map. 376 of 401
  props were band 0 (13 band 1, 11 band 2, 1 gate const).
- Cliffs/edges elsewhere are visual only: boundary walls (3.5u tall
  props), crater rim (2.2u), retaining walls (1.6u) around the three
  terraces. No other raised ground.
- Exactly one one-way drop: clearing north gap, band 2→0 to the
  Aldenmere road (signposted inside, memorial graves at the landing,
  return loop proved). Sanctuary/causeway edges are walled; no drop
  exits.
- Verdict: the spine teaches height well — crater (0) → sanctuary
  terrace (1, rest) → causeway (1) → clearing (2, boss) → drop
  payoff — but **branches were flat**: Briarford, Millow, Veywatch,
  graves, corruption front, Aldenmere approach and every secret sat
  on band 0. Lore high ground (Veywatch "watch shoulder / tower in
  the high NE corner", Aldenmere "marble shelf", NW corruption
  ridge, Briarford orchard bank) had no geometry. Height was never a
  route choice, overlook or branch payoff outside the spine; depth
  outside the opening came from tall props/shadows only
  (CH1-LEVEL-QC open item: "West outside the opening is flat band-0,
  Briarford terrace deferred").

## Implemented: two branch overlooks (band 1)

Chosen because each already had a secret/ruin payoff, no road ribbon,
enemy home, POI or respawn inside the rect, and ≤5 props to re-band.
Both follow the existing stair pattern: 4u run, tall side walls,
signpost at the stair foot and at the drop edge, landing kept clear
with a memorial grave flanking (not blocking) it.

### East ruin overlook (Veywatch ridge lane)

- `terrace_east_ruin_overlook` 53, 39, 9, 10, band 1 — the existing
  east-ruin secret pocket, now high ground above the east-postern
  ridge lane.
- `stairs_east_ruin` 57, 35, 2.4, 4, 0→1 axis y (climb north from the
  postern lane), side walls `stairs_east_ruin_side_w/e`,
  `signpost_east_ruin_stair` at the foot.
- Drops: west edge (lit cliff face) to open ground north of Veywatch,
  looping west to the Aldenmere road — `signpost_east_ruin_drop` on
  top, `grave_east_ruin_landing` flanking the landing; south edge
  drops back to the ridge lane.
- Payoff: existing `marker_wilds_east_secret` glint on top, visible
  from the lane below. `column_wilds_east_ruin`,
  `rubble_wilds_east_ruin`, `marker_wilds_east_secret` re-banded
  0→1 so they stand on the terrace.

### South ruin overlook (graves memorial lane)

- `terrace_south_ruin_overlook` 8, −56, 8, 8, band 1 — the south ruin
  micro-pocket above the graves south memorial lane.
- `stairs_south_ruin` 9, −60, 2.4, 4, 0→1 axis y (climb north from
  the south meadow; memorial lane jogs west then south around the
  terrace foot), side walls `stairs_south_ruin_side_w/e`,
  `signpost_south_ruin_stair` at the foot.
- Drop: north edge into the graves south fence gap (x 4..10 at
  y −47.5), looping through the graves to the south road —
  `signpost_south_ruin_drop` on top, `grave_south_ruin_landing`
  flanking inside the fence. (North edge has no cliff face in the
  current builder; signpost + top edge carry the read — see caveats.)
- Payoff: new `crystal_south_ruin_secret` glint (0.4×0.4, 0.7u, same
  secret key as the graves crystal) on top.
  `column_wilds_south_ruin`, `grave_wilds_south` re-banded 0→1.

Totals then: **5 terraces, 5 stairs, 412 props** (was 3/3/401);
raised area 497u² = 3.0%. (Superseded 2026-12-26 by the spire
 overlook + causeway bay: 7 terraces, 6 stairs, 423 props — see
CH1-BRANCH-WALKTEST.md resolution.) Still small — deliberately: this proves
the branch pattern without touching settlements, roads or encounters.

### Pipeline fix required by the above

Terraces could previously only be authored in `Gate1ALevel.cs`:
`Tools/tiled_pipeline.py` and `Tools/validate_west_map.py` parsed
`Terrace(...)` from the Gate 1A source only, so a WestMap terrace
would have silently vanished from the TMX/validator. Both now parse
`gate + west` (same as stairs already did), and `WestMapLevel` gained
the `Terrace(...)` helper. Authored C# → `tiled_pipeline.py export` →
`import` → generated C# round-trips equal.

### Proof (headless; no Unity screenshot or playtest)

- `Tools/validate_west_map.py` ALL PASS, including new checks per
  overlook: top band 1 and reachable pre-boss; stair foot→top
  10–11 BFS steps; drop top→landing 2 steps (drop, not the long way
  round); drop face unclimbable (band 0→1, no stair cell); landing
  loops back to sanctuary (68–69 steps, no soft-lock). All prior
  spine/gate/vista/cadence/seam checks still pass; walkable cells
  fresh 14044 / pre-boss 14240 / post-boss 14341 (was
  14065/14261/14362 — side walls/signposts/graves block cells,
  terrace tops stay walkable via stairs).
- `Tools/validate_tiled_map.py` PASS: 412 props, 13 zones, 43 edges,
  17 POIs, 5 terraces, 5 stairs, authored == TMX == generated.
- `Tools/run_self_tests.sh` ALL GREEN: Roslyn compile of every
  assembly + 26/26 self-test suites, incl. `WestMapSelfTests`
  (generated == authored) and `CellPartitionSelfTests` (both new
  terraces/stairs sit inside one 32u streaming cell each).
- `Tools/run_validators.py --all`: every map/level validator passes
  (west_map, tiled_map, level_walk, collision_sorting,
  gate1a_geometry, candidate_integration, modular_walls,
  architecture_kit, no_placeholders, …). Three failures are
  pre-existing and unrelated, verified against baseline:
  `validate_west_placeholder.py` (missing
  `Assets/Gameplay/PlaceholderArt.cs`), `validate_shrine.py` (SPEC
  E-04 text), `validate_asset_naming.py` (unregistered art assets).

## Deferred plan (exact locations, in recommended order)

Rules for any of these: 4u stair run, 2.4–4u width, tall side walls;
signpost at stair foot + drop edge; landing cell clear, telegraph
props flanking only; every prop inside the rect re-banded to the
terrace band; no road ribbon under a terrace (shorten the
`PlaceholderVisualMap.RoadSegments` centreline to the stair foot);
no enemy home / POI / respawn on a terrace without band-aware
aggro/LOS/respawn checks; keep each terrace+stair inside one 32u
streaming cell (seam residency); prefer drops on south/west edges
(the only cliff faces the builder draws) until N/E edge trim exists.

1. **Wilds spire precinct** — **IMPLEMENTED 2026-12-26** (LEVEL team; terrace -36,3,10,11.5 band 1, stair -40,6.8,4,2.4 axis x, south drop signposted, 11 props re-banded incl. tree_north_road_b; road-ribbon shortening still a PlaceholderVisualMap follow-up; proof in CH1-BRANCH-WALKTEST.md resolution). Original spec: terrace −36, 3, 10, 10,
   band 1; stair −40, 6.8, 4, 2.4, 0→1 axis x from the north-road
   desire line, shortened from (−42, 8)→(−30, 8) to end at (−40, 8);
   drop south edge back to the meadow. ~10 props re-band (spire,
   3 ruin columns, 2 rubble, 2 graves, bush, signpost); POI
   `west_wilds_spire` (−30, 8) ends up on top — POI cell stays
   walkable, cadence re-prove.
2. **Aldenmere vista marble shelf** — **IMPLEMENTED 2026-12-26**
   (LEVEL team; proof + placement anchors in
   `Docs/CH1-LEVEL-PLACEMENT-256.md`). Geometry corrected from the
   original spec: terrace is 4, 52.6, 24, 10.4, band 1 — starting
   exactly at the stair top (stair 14, 48.6, 4, 4, 0→1 axis y inside
   `gate_aldenmere_checkpoint`), not at y48. A terrace starting at
   the checkpoint would put a no-climb band rise between gate and
   stair foot and seal the shelf. Court (y48.6..52.6) stays band 0;
   gate line/pylons/spires/bushes re-banded to 1 (10 props; precinct
   cordon walls stay band 0 tall), `grave_vista_memorial` moved to
   the stair east flank (19, 50.5), `rubble_vista_b` to the cliff
   foot, POI `aldenmere_gate_vista` on the shelf (16, 53), signposts
   at stair foot + shelf drop edge. South edge is the front
   cliff-face edge: signposted one-way drop to the court, loop via
   stairs. BFS re-proved: sealed pre-boss, climbable post-boss,
   drop face unclimbable, city side unreachable in both states.
   Totals: 425 props, 8 terraces, 7 stairs. Original spec was:
   terrace 4, 48, 24, 15; stair 14, 48.6, 4, 4; 18 props re-band.
3. **Briarford orchard east bank** — **IMPLEMENTED 2026-12-26** (LEVEL team; safe SE-corner footprint, see resolution below). Original spec (QC-deferred "Briarford terrace"):
   terrace 52, −40, 8.5, 15.5, band 1; ford becomes a stair up the
   east bank — needs a 4u run, so the orchard fence/rows shift east
   or the stair cuts into the orchard; ford-lane ribbon ends at the
   stair foot, orchard lane needs band-aware tiles; `pool_wilds_b`
   inside the rect must move or become a terrace pond; 9 props
   re-band. Settlement/art team owns the call.
4. **Veywatch watch shoulder** — **IMPLEMENTED 2026-12-26** (LEVEL team; ridge shelf east of palisade, see resolution below). Original spec: terrace over the NE corner
   (≈44, 32, 8.5, 9.5, band 1) with tower/command house on top,
   stair from the muster yard, drop to the east postern. Fences and
   houses straddle any clean rect — this is a district redesign, not
   a rect drop-in. Settlement team.
5. **Millow mill bank**: terrace −50, −29.5, 6.5, 6, band 1 (mill
   tower + mill house above the millrace), stair from the grain yard
   descending east (axis x, 1→0 pattern like
   `stairs_sanctuary_east`); `wagon_millow_grain` straddles the east
   edge and must move. Settlement team.
6. **Corruption NW ridge** — **IMPLEMENTED 2026-12-26** (LEVEL team; empty source corner only, guard pack stays band 0, see resolution below). Original spec (highest risk, last): terrace
   −58, 42, 20, 16, band 1 (band 2 source corner optional), stair
   from the north road, drop east toward the Aldenmere junction.
   Caster home (−45, 46.5) and the whole guard pack would fight on
   height — needs encounter/LOS/telegraph proof on terraces first,
   plus pools/crystals/spire re-band and secret POI on top.
7. **Graves memorial platform**: small band-1 shrine terrace inside
   the graves; guard pack + secret crystal + 23 props in the wider
   rect make this an encounter redesign, not geometry-only.

Builder/art follow-ups (not done here): cliff faces or edge trim on
north/east terrace edges so back-edge drops read from below; a fall
tell (dust/landing pose) for one-way drops; band-aware secret
triggers when secret rewards get wired (today markers/crystals are
visual glints only — no reward system exists yet, so the new south
crystal promises a payoff that gameplay must later honour, same as
the existing graves/east secrets).

## Caveats

- No Unity screenshot, device or uncoached-playtest proof: readability
  of the two overlooks at phone size is inferred from the existing
  terrace/stair rendering, not observed. First capture pass should
  frame both stair feet, both drop edges and both landings.
- The south overlook's north drop has no cliff face (builder draws
  S/W only); if the capture reads flat, add N/E edge trim before
  adding more terraces.
- Counts in older docs (CH1-MAP-V2: 401 props / 3 terraces / 3
  stairs) are superseded by 412 / 5 / 5 as of this change.

## Resolution (LEVEL team, 2026-12-26 — orchard bank, Veywatch shoulder, corruption ridge)

Deferred #3/#4/#6 implemented with geometry corrected to safe
footprints (full original rects would sink band-0 candidate sprites
or put the corruption guard pack on height without band-aware
aggro/LOS/telegraph proof). Each: 4u stair run, tall side walls,
signpost at stair foot + drop edge, secret crystal glint on top,
landing clear with a flanking grave, no POI/respawn/enemy home/
candidate placement inside, road ribbon shortened/rerouted in
`VisualKeyMap` (orchard east-lane south leg removed, centre lane
ends at the stair foot; Veywatch ridge lane rerouted west of the
shoulder terrace, `VisualKeySelfTests` probe moved with it).

- **Orchard east bank** `terrace_orchard_east_bank` 56,−40,4,5
  band 1 (SE orchard corner); `stairs_orchard_bank` 56.8,−35,2.4,4
  climbs south from the orchard centre lane; `tree_orchard_f`
  re-banded 0→1; west-edge (cliff-face) drop to the shrine ground,
  looping north to the ford. Village-shrine/orchard candidate
  sprites stay band 0 west of it.
- **Veywatch watch shoulder** `terrace_veywatch_shoulder`
  54.5,28,5.5,6 band 1 (ridge shelf east of the palisade; houses/
  tower stay band 0); `stairs_veywatch_shoulder` 56,24,2.4,4 climbs
  north from the ridge lane; `tree_ridge_a` re-banded 0→1;
  west-edge drop to the east-postern lane.
- **Corruption NW ridge** `terrace_corruption_ridge` −62,52,10,10
  band 1 (empty source corner; nearest guard home >10u from the
  stair foot, pack stays band 0); `stairs_corruption_ridge`
  −58,48,2.4,4 climbs north; east-edge drop toward the Aldenmere
  junction side (N/E edges have no cliff face yet — signpost + top
  edge carry the read, builder follow-up above stands).

Totals: **495 props, 12 terraces, 11 stairs** (env-directive pass 2026-12-27), 17 POIs, 13 zones.
Proof: `validate_west_map.py` ALL PASS (per-overlook top/stair/
drop/unclimbable/landing-loop checks + candidate/enemy-home
exclusion; walkable fresh 13777 / pre-boss 13991 / post-boss
14087; POI cadence longest leg 48 steps, dead-time p90 35 steps,
meaningful p90 38); Tiled round-trip PASS authored == TMX ==
generated (495/12/11); `validate_level_walk.py` 10/10. Gate 1A
still not passed; candidate geometry, no device/uncoached claim.
Remaining deferred: #7 graves memorial platform (encounter
redesign, not geometry-only).
