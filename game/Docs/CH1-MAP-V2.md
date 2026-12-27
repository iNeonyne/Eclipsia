# Chapter 1 West map — layout remake v2

**Status: candidate composition, not final.** Authored layout data only
(`Assets/Data/WestMapLevel.cs`, exported to `Maps/west.tmx` +
generated `Assets/Data/TiledWestMap.cs`). Props still render through
the existing candidate/placeholder visual kinds; this is **not** a
production-art or no-placeholders claim, not a device/playtest verdict,
and nothing was published. No APK, no GitHub upload.

Design basis: `level_design` skill +
`settlement-and-natural-world-design.md` +
`world-region-production-system.md` (canon → landform → anchors →
routes → districts → ecology → greybox) and
`ART_AND_LEVEL_DESIGN_BENCHMARK.md` (landmark hierarchy, route grammar,
quiet combat ground, story evidence, repetition budget).

## What was preserved (canon / story spine / stable IDs)

- 128×128 bounds `Rect2(-64,-64,128,128)`; Gate 1A opening geometry
  untouched (crater → approach → sanctuary → causeway → clearing).
- Anchors: `shrine`, `gate_resonance`, `gate_aldenmere_checkpoint`,
  `gate_aldenmere_vista`, `remnant_boss`, `marker_nia`, `marker_maren`,
  `marker_alba` (44.5,-27.5), `marker_tomas` (-39.5,-28.5),
  `marker_vey` (44.8,28.5), `shrine_banner_road` + its POI/respawn.
- All 13 zone ids/rects/intensities/beats/flags, all 43 graph edges,
  all 17 POI ids/coords/kinds, 3 stairs, 3 terraces.
- Gates: resonance gate is still the only crater → boss entry;
  clearing north gap is still a one-way band-2 drop requiring
  `remnant_broken` (boss-defeat grant only, no zone grants it);
  Aldenmere vista precinct still sealed pre-boss, city gate line still
  pylon-to-wall, Gate-Widow still Ch.2 (no boss added).
- Encounter placement unchanged; every home verified clear of blocking
  props by `validate_west_map.py`. Candidate placements
  (`CandidateIntegration.cs`) verified non-colliding by self-tests.
- Primary road centrelines unchanged (banner spine x=42, sanctuary
  east leg y=13, south road y=-38, north road x=-42, Aldenmere road
  y=44, Millow/Veywatch diagonals, shrine shortcut), so existing road
  ribbons in `PlaceholderVisualMap.cs` stay valid.


## Linear spine + branches (Neonyne, 2026-12-26; gdd §29)

Chapter 1 is wide-linear, not open world.

- **Mandatory spine:** crater wake → first fight → meet Nia/Maren →
  first sanctuary/Dawnbrand/Dual Blades → naming → resonance
  gate/causeway → Remnant boss → Briarford first meal → close.
- **Optional branches:** Millow, Veywatch Post, Banner Road Shrine,
  graves secret, corruption-front secret, Briarford ford/orchard and
  settlement loops. They may be explored before the boss where
  already reachable, and they loop back/rejoin the spine.
- **Branch rule:** no branch grants `remnant_broken`, opens
  Aldenmere, fires meal/close early, or skips a story beat.
  Aldenmere approach/vista is a forward look; the city is a later
  chapter gate.

## Landform first

High ground: NW corruption ridge + N Aldenmere marble shelf. Water
drains south on two lines; settlements sit where the water and the
tracks explain them.

- **Briar stream** (NE hills → Briarford east edge → SE marsh):
  `pool_briar_stream_north` (50,-15), `pool_briar_stream_a` (49.8,-28),
  ford gap y=-35..-28, `pool_briar_stream_b` (49.8,-44),
  `pool_briar_marsh` (49,-53). Briarford exists because the east–west
  track fords the stream there: market green/hearth west bank, orchard
  east bank.
- **West stream / Millow millrace**: `pool_millow_stream_north`
  (-52.8,-16), `pool_millrace_a/b` along Millow's west edge with a
  footbridge gap y=-32..-28, `pool_millow_stream_south` (-52.5,-50)
  feeding the south fields. Mill + mill tower on the east bank.
- **Watch shoulder** NE: Veywatch palisade above spine + Aldenmere
  road, tower in the high NE corner, windbreak grove west.
- **Corruption invasion** NW → SE: source pools/spire at the NW
  corner, crystal front line, tendril fingers reaching for the north
  road (`pool_corruption_f`) and Aldenmere junction
  (`pool_corruption_e`), broken defender marble line facing NW.
- **Battlefield scar** centre/south: crater, memorial graves south of
  the rim, fallen shield-line rubble + reclaiming growth in the south
  meadow, directional graves field (below).

Water is authored as long thin `pool` footprints (layout contract =
watercourse + ford/footbridge gaps). **Visual follow-up for the
PlaceholderVisualMap owner:** `pool` currently renders the corruption
pool sprite; `pool_briar_stream_*`, `pool_millrace_*`,
`pool_millow_stream_*` need a clean-water key. Until then the streams
read correctly in data/Tiled but not yet in sprite.

## Before → after, by area

### Battlefield spine (crater → sanctuary → causeway → clearing)
Before: opening dressed with banner pairs at every exit; surroundings
were wilds scatter. After: Gate 1A geometry unchanged, story evidence
authored around it — memorial graves south of the crater rim
(`grave_spine_a/b`), fallen shield line + reclaiming bush in the south
battlefield meadow, collapsed column north of the sanctuary east leg,
pilgrim camp (stall + wagon + grove) on the north verge as the rest
beat before the banner fork, stair foot read by growth instead of a
banner pair. Crater SW breach is now a collapsed corner: rubble fan
thrown outward, wrecked supply wagon north of the track, memorial
graves south. Clearing drop landing is a memorial threshold (graves
flanking the drop road); arena signposting unchanged.

### Banner road + shrine
Before: banner pairs every ~10u on both legs, rubble stamps at road
edges. After: edges are landform — field fence + pilgrim grove north
of the east leg, hedgerow south, field fence east of the spine, shrine
grove west. Banners only at the fork (diagonal pair), the required
spine pair (`banner_spine_m_a/b`) and the shortcut pair. Shrine is a
grove precinct: fence segments with west entry (shortcut line) and
east entry (spine), columns framing the west approach, pilgrim grave
south. Ambush bowl west of the spine is quiet negative space, cover
rubble at its west edge only.

### Briarford — ford + orchard + market green + Alba hearth
Before: rectangular fence box, 6 houses in two rows, stalls on a
street, tower in a corner. After, districts:
| District | Composition |
|---|---|
| Market green (POI 42,-30) | Open quiet green; well NW corner, market-cross tower west edge, 2 stalls on south edge facing the green |
| Alba hearth | `house_briar_d` NE of green, door to `marker_alba`; hearth-yard fence behind |
| Hearth row | `house_briar_a/b` west row facing the west lane |
| Cottages + gardens | `house_briar_c/e/f` south, kitchen-garden bush rows |
| Ford lane | Green → east lane y≈-31 → ford gap in the stream, stepping rubble at both banks, signpost |
| Orchard (east bank) | 6 trees in 2 rows (`tree_orchard_a..f`), connected fence N/E/S, centre lane + east lane loop back to the ford |

Fences are connected runs with gates: north (spine), west (south
road), south (meadow lane); east edge is the stream itself with hedge
segments north/south of the ford. Loops: green ↔ west lane ↔
south-road gate; green ↔ south gate ↔ meadow lane; green → ford →
orchard → ford.

### Millow — millrace / fields / grain
Before: rectangular fence box, houses west/north, stalls centre.
After, districts:
| District | Composition |
|---|---|
| Mill + race (west) | Millrace pools outside the west fence, footbridge gap, mill tower (`column_millow_tower`) + mill house on east bank, grain wagon |
| Grain yard (POI -42,-30) | Open threshing yard; 2 grain-shelter stalls flanking the south lane, well NE corner, Tomas house east with door to `marker_tomas` |
| Housing | `house_millow_a/b` north row facing the yard |
| Gardens | Bush rows south/east inside the fence |
| Grain fields | Fenced south plot (connected W/S/E fences) with 6 crop bush rows; east plot hedgerows + field tree; road-field fence north |

Gates: north (north road, banner pair), east (crater road), SE (south
road), south (fields), west footbridge. Primary lane north gate →
yard → south field gate; east/SE lanes loop through the yard.

### Veywatch Post — watch hill / palisade / scout yard
Before: rectangular fence, houses N/E, shrine + tower NE, rubble in
the yard. After: connected palisade (taller fence, hu 1.8) with
stepped NE corner; south gate (spine banner pair), west postern
(Aldenmere road banner pair), **east postern → ridge lane → banner
fork loop** (post is no longer a dead-end spur). Districts: scout
muster yard centre-south (quiet, POI, `marker_vey`), barracks row east
(`house_vey_a/c`), command house north (`house_vey_b`), chapel +
watch graves NW (`shrine_veywatch`, garden fence), tower in the high
NE corner, scout shelter stall + wagon SW, well by the south gate,
windbreak grove outside the west palisade.

### Graves — directional battlefield
Before: fence box, grave rows in a grid. After: broken marble battle
line north (`wall_graves_line_w/e`) with memorial entry gap + banner
pair, defender graves in an arc behind it around `shrine_graves`,
fallen shield-line rubble inside the line, retreat rubble toward the
west road gate, supply wagon centre-south, family-plot grave rows
south (paired plots), hedge/fence edges with west/east road gaps and
south memorial entry. Secret crystal/marker preserved; east guard
pocket kept as quiet negative space.

### Corruption front — invasion wedge
Before: 4 pools + 3 crystals scattered in the NW box. After: source
pools + spire NW, crystal front line, SE tendril fingers, broken
defender line (`wall_corruption_line_a/b`) + single fallen standard
facing NW, dead-tree habitat at the edges, combat bowl centre quiet.

### Aldenmere approach + vista
Before: banner pairs along the road, rubble stamps, vista interior
banner pair. After: processional avenue — junction banner pair west,
fallen columns thrown outward from the avenue, scavenger camp (stall
+ wagon) on the south verge as present-day reuse of the ruined
capital's edge, reclaiming growth on marble, avenue column pair before
the checkpoint, avenue centre quiet combat ground. Vista interior is
a quiet processional court: memorial grave on axis, fallen columns
flanking, reclaiming bushes at the walls. Cordon/gates/pylons/spires
unchanged.

### Wilds
Before: 16 scattered single trees + rubble stamps. After: authored
pockets — ruin-spire precinct (colonnade arc, memorial graves,
reclaiming bush), three habitat groves (NW foothill, south meadow
copse, east ridge), south battlefield meadow, ponds on drainage
lines, east/south ruin micro-pockets (east ruin gains
`marker_wilds_east_secret` payoff). Scattered singles removed.

## Route graph

Primary (centrelines unchanged): crater → approach → sanctuary →
causeway →(resonance gate) clearing →(one-way drop, remnant_broken)
Aldenmere road → checkpoint → vista; sanctuary → banner fork → spine
→ Briarford / Veywatch; crater SW breach → Millow road → Millow;
Millow ↔ south road ↔ graves ↔ Briarford; Millow ↔ north road ↔
corruption ↔ Aldenmere road; Veywatch ↔ Aldenmere road; shrine
shortcut desire line (shrine → sanctuary east stairs).

Secondary loops added (lane centrelines for the road-ribbon owner;
not yet in `PlaceholderVisualMap.RoadSegments`):
- Briarford ford lane: (42,-31) → (50.5,-31.5) → (58,-31); orchard
  east lane (59,-31) → (59,-27)/(59,-36) rows.
- Briarford west lane: (37,-24) → (37,-38) → south-road gate (32,-38);
  south gate lane (42,-44) → (42,-47) → meadow.
- Millow primary lane: (-42,-19) → (-42,-30) → (-42,-41.5) → fields
  (-42,-50); east lane (-30,-24) → (-36,-28); SE lane (-30,-38) →
  (-38,-36); footbridge (-50,-30.5) → race bank (-52,-30.5).
- Veywatch ridge lane: east postern (52.5,35.5) → (56,24) → (52,14)
  → banner fork (45,16).
- Graves entries: north memorial (6,-28.5), south memorial (7,-47.5),
  west/east road gaps y=-38.

Validator route legs (Manhattan BFS, run 5.2u/s): crater→sanctuary
34 steps, sanctuary→boss 31, sanctuary→Briarford 68, sanctuary→
Veywatch 46, crater→Millow 71, Briarford→Millow 98, Briarford→
Veywatch 62; longest nearest-POI leg 48 steps, dead-time p90 34 steps
(meaningful-POI p90 37) — all inside budgets.

## Landmark hierarchy

- Regional: Aldenmere spires/pylons (N), corruption spire (NW), ruin
  spire (W wilds), first sanctuary shrine (opening).
- Settlement: Briarford market-cross tower, Millow mill tower,
  Veywatch watch tower — one tall silhouette each, distinct districts
  around them.
- Local: banner-road shrine grove, graves shrine behind the battle
  line, pilgrim camp, scavenger camp, orchard rows, millrace.

## Repetition audit (exact counts)

West-authored props (`WestMapLevel.cs` only): **280 → 353**.
Total map props (Gate 1A 52 − 4 removed opening walls + West):
**328 → 401**. Zones 13, edges 43, POIs 17, stairs 3, terraces 3 —
unchanged. Removed 79 ids, added 152, moved/resized 82, unchanged 119
(of 280 v1 West props).

| Kind (West) | v1 | v2 | Note |
|---|---:|---:|---|
| banner | 67 | 28 | Decision-point pairs only; 44 removed |
| rubble | 24 | 21 | Directional evidence only (fan, shield line, fallen columns, ford steps) |
| tree | 40 | 47 | Scattered singles removed (11); count rises from orchard rows (6), groves, shrine/ridge habitat clusters |
| wall | 55 | 82 | Connected fence/palisade/field/battle-line systems replacing banner lines; structural repeat broken by gates/corners/gaps |
| bush | 3 | 44 | New hedgerow/garden/crop-row system — **repetition risk**: one bush silhouette; needs variant family or density review at art pass |
| grave | 11 | 26 | Memorial/family-plot/defender-arc story evidence |
| pool | 7 | 17 | Watercourses (stream/millrace) + corruption tendrils |
| signpost | 21 | 25 | New junctions only (ford, south gate, spine south, east postern) |
| stall | 4 | 7 | Pilgrim camp, scout shelter, scavenger camp |
| wagon | 1 | 6 | Supply/grain/scout/scavenger/pilgrim/breach wreck |
| well | 1 | 3 | One per settlement civic node |
| house / column / crystal / shrine / gate | 13/19/5/3/2 | same | Repositioned into districts, no new silhouettes |
| marker | 4 | 5 | East-ruin secret payoff |

Honest read: banner/rubble stamping is down and every remaining
repeat belongs to a named system (fence run, orchard row, crop row,
hedgerow, grave plot). Total prop count rises (+73) because districts,
fields, watercourses and connected fences are authored geometry, not
scatter — but bush (44× one silhouette) and fence runs will need the
benchmark's silhouette-family treatment before any final-art claim.
Streaming residency is validator-proved (owner cell within load ring
1); frame/perf on device was **not** measured in this pass.

## Validation (exact results, 2026-12-26)

- `Tools/tiled_pipeline.py export` → `Maps/west.tmx` (401 props,
  13 zones, 43 edges, 17 POIs, 3 terraces, 3 stairs);
  `import` → generated `Assets/Data/TiledWestMap.cs`.
- `validate_tiled_map.py` — **PASS** (authored == TMX == generated).
- `validate_west_map.py` — **ALL PASS** (walkable cells fresh 14065 /
  pre-boss 14261 / post-boss 14362; gates, vista seal, POI cadence,
  encounter homes/zones/separation, seam residency).
- `validate_level_walk.py` — **ALL PASS (10/10)** (sorting probe,
  HD footprint/height, boss arena free floor 93%).
- `run_validators.py --all` — 19/21 pass. Two failures are
  **pre-existing on v1** (verified by re-running against the v1 file)
  and outside this task's files: `validate_shrine.py`
  (SPEC E-04 doc state) and `validate_west_placeholder.py`
  (missing `Assets/Gameplay/PlaceholderArt.cs` / west sheet).
- `Tools/run_self_tests.sh` — **ALL GREEN, 26/26 suites**
  (incl. `WestMapSelfTests`, `PlaceholderVisualSelfTests`,
  `CandidateIntegrationSelfTests`; compile of all assemblies OK).
- Not run: Unity editor capture/screenshot, uncoached playtest,
  device (POCO) perf — candidate status stands until those happen.

## Follow-ups for other owners

1. PlaceholderVisualMap: clean-water key for stream/millrace pool ids;
   road ribbons for the secondary lane centrelines above.
2. Docs owner: `Docs/WEST-MAP.md` header updated to v2 counts
   (2026-12-26 LEVEL walk-test); planning tables remain proposals.
   Branch/settlement walk-test + findings F1–F5 (fresh-state access,
   non-blocking water, ridge-loop payoff, causeway pinch):
   `Docs/CH1-BRANCH-WALKTEST.md`.
3. Art pass: bush/fence silhouette families (repetition audit above);
   orchard/field/garden dressing variants.
4. Playtest: uncoached route-choice check at banner fork, ford,
   east postern ridge lane, graves north entry; fixed-camera
   before/after captures per benchmark.

## Environmental layout directive pass (2026-12-27, candidate)

Applied Neonyne's Advanced Environmental Layout & World-Building
Directive after three independent audits (settlement, terrain/routes,
gameplay/composition). Ground-terrain skill created:
`custom-skills/level_design/ground-terrain-design.md`.

- Roads/ground (`VisualKeyMap.cs`): bent centrelines between fixed
  gates/POIs, new service-road class, desire narrowed, settlement
  ribbon graph closed (Briarford commercial/west/south/service,
  Millow grain/east/SE/mill-service, Veywatch internal primary/
  chapel/postern/barracks-service), subdivided district ground,
  junction aprons, patch-noise grass, corruption tendril bleed,
  battlefield scar + SE marsh fields. Axis-aligned centreline share
  68.2% → 16.6% (regional 100% → 0.9%).
- Settlements (`WestMapLevel.cs`, 454 → 495 props): staggered house
  clusters with yards/alleys, market/hearth/threshing/muster spaces
  subdivided, orchard/crop de-gridded, Veywatch chapel gate +
  bastions, Aldenmere reuse cluster + junction node, sanctuary/
  shrine forecourts, hazard pools moved to combat rims, candidate/
  city overlays re-anchored onto their buildings, Millow wagon
  collision fixed.
- Scale authority (`ProductionArt.cs`, `GreyboxLevelBuilder.cs`):
  authored HeightUnits now render (towers/spires/palisade/rim/boundary
  at authored height), landmarks never hash-broken, crop/garden
  bushes non-blocking, graves 0.3u footbox, clean-water pools no
  longer render purple corruption diamond, N/E terrace coping trim.
- Textures: audit + needed list + 54 P0 candidates (clean water,
  bank chain, grass/dirt/cobble transitions + three-material
  junctions, packed/silt/mud/shallow/marsh/ford) in
  `your_files/ch1-ground-textures-needed/` — candidate, not
  integrated, 0 final. Next P0: road-hierarchy surfaces, slope
  skirt/cliff trim, packed-earth transition pairs.
- Independent reviewer verdict: FAIL as first landed (lanes painted
  through props, pool overlays mis-anchored, no camera proof).
  Fix round: all centrelines rerouted around props + new validator
  check (no centreline sample inside blocking footprint, declared
  termini only), EnvVfx water rects re-anchored + cross-check
  self-test, house_briar_f overlay added, duplicate gate banners
  removed, escort regression fixed (stall_sanct_pilgrim x10.6→10.0).
- Proof after fix round: self-tests 29/29 ALL GREEN, west-map ALL
  PASS (incl. lane check, axis share 15.4%), Tiled round-trip PASS
  (495/13/43/17/12/11), level-walk 10/10. Still owed before the
  directive can be called applied: fixed-camera Unity captures
  (licence-blocked last attempt), texture integration, repetition
  families (bush/grave/tree), signpost/banner dedupe. Gate 1A not
  passed, Chapter 1 not done.
