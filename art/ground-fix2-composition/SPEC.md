# Ground fix round 2 — settlement field composition spec (help agent 2/7)

Status: **candidate analysis only.** Read-only on the live project;
integrator implements. Sources: `Docs/GROUND-OVERHAUL-REVIEW.md`
(re-review R2), `BENCHMARK-SPEC.md` §5, `metrics/rendered-metrics-after.json`,
`metrics/rendered-field.json` (16,384 cells), `Assets/Data/VisualKeyMap.cs`
`TileKeyFor`, `Assets/Data/GroundField.cs`. Skills: `eclipsia_game_dev`,
`level_design/ground-terrain-design.md` (dominant 60–75 / support 20–30 /
accent ≤10 per camera view; straight edges only where built).

## 1. Diagnosis — three separate causes, only one is "bad layout"

### 1a. The dominant gate measures taxonomy, not composition
Fixture windows are 16.8×16.8 cells centred on junctions/plazas by
design (`fixtures.json`), and the material list splits one visual
family into many names: `dirt`/`road_local`/`road_desire`/`road_service`
are all worn earth; `marble`/`marble_cracked`/`cobble`/`road_regional`
are all paving; `grass`/`field` are both vegetation. Re-grouping the
**unchanged** after-field into families:

| fixture | dominant material | dominant family |
|---|---|---|
| briarford-market | grass 23.8% | worn-earth 39.5% |
| millow-yard | dirt 19.9% | worn-earth 56.2% |
| millow-fields | field 23.8% | worn-earth 48.4% / vegetation 44.9% |
| veywatch-parade | marble 22.8% | paved 49.6% (incl. regional) |
| sanctuary-court | grass 43.0% | paved 40.6% |
| aldenmere-shelf | marble 46.5% | paved 70.3% ✅ |
| graves-pocket | grass 33.5% | vegetation/graves/road ≈ 33/32/26 — true 3-way split |

So 2/15 is partly a labelling artefact. **But not only**: even by
family, Briarford/Millow-fields/graves/crater windows are genuine
equal mixtures (no family ≥50%), which is exactly what
ground-terrain-design forbids. Both must be fixed: gate definition
(§4) *and* recipes (§3).

### 1b. Every district recipe authors 3–4 materials at similar shares
`TileKeyFor` zone recipes use patch-noise thresholds that split each
district near-evenly, e.g. Briarford default `n>0.62 stone / else
plaza` + `m>0.74 grass`; Millow field blocks `field + furrow dirt
every 4th row + headland + grass`; Veywatch parade `n>0.62 plaza /
else stone` + dirt. Noise thresholds near the median guarantee
~50/50 splits inside every ellipse, then road ribbons (counted as
separate materials) and junction aprons add a 4th/5th material.
Result: boundary density 0.60–0.75/cell in settlement windows vs
0.136 wilds, 0.327 whole map. Patches ≥9 cells only 65–78% in
Briarford/Millow vs ≥92% banner/marsh.

### 1c. Transition share <8% is arithmetically unreachable as written
Whole map: boundary density 0.327 edges/cell, 43.1% of cells touch a
different material, transition-rendered 23.77%. Reverse-tongue
ownership (the R4 fix) *raised* it 19.7→23.77% — correctly, per
review. To render <8% transitions, boundary density would need to
fall below ~0.11/cell, i.e. a near-monoculture map with no roads,
stream, or district edges. The gate was written for the legacy
fringe-tile share (18.3% before) and no longer measures the same
thing. This needs the explicit spec revision the reviewer asked for
(§4), not silent redefinition and not chasing 8% by deleting edges.

### 1d. Straight runs are mostly water/road/zone-rect edges, not warp failure
Longest same-pair collinear runs in the after-field (measured):
silt/water 24 + grass/silt 23 (Briar stream x≈49–50, y −58..−35),
grass/road_regional 16+15 (Aldenmere avenue y≈42/46), grass/marble
14 (shelf south rim y=47), corrupted/grass 13 (zone rect x=−53),
cobble/grass 12 (Veywatch east edge x=56), grass/marble 11
(sanctuary east rim x=18). Settlement warp amp 1.3 at scale 8
(±0.65 cell) cannot break these: stream/road edges use true coords
(by design), and zone-rect/ellipse rims move <1 cell. Boundary pair
share: dirt/grass 21.8%, cobble/grass 13.4%, grass/regional 8.9%,
grass/local 7.3% — grass-vs-everything is the boundary budget.

## 2. Warp parameter changes (integrator, `VisualKeyMap.TileKeyFor`)

Current: one octave, scale 8, amp 1.3 settlement / 2.6 elsewhere
(±0.65 / ±1.3 cells), applied to zone recipes only.

Spec:
- **Two octaves**: `warp = (PatchNoise(gx,gy,11,101)-0.5)*amp*1.4
  + (PatchNoise(gx,gy,4.5,105)-0.5)*amp*0.6` (same for y, seeds
  103/107→use 103/109; check seed collisions with bank/fringe use).
  Large octave makes bays/tongues, small octave breaks collinearity.
- **Amp**: settlement 1.3 → **2.2**, elsewhere 2.6 → **3.2**, but
  multiply by a **core falloff**: inside authored core ellipses
  (plaza/yard/parade) amp ×0.25, ramping to ×1 at ellipse value 1.3.
  Cores keep floors; rims and inter-district ground get real tongues.
- **Do not warp**: road ribbons, stream channel, ford/bridge,
  collision — unchanged. Straight water/road runs are handled by
  declaring built/water edges (§4) + bank-width wobble already
  present, not by moving the channel.
- Acceptance: no non-built same-pair run >12; runs≥10 share <8%
  excluding declared edges (stream banks, regional road edges,
  terrace lips, precinct/plaza kerbs — listed per fixture in §3).

## 3. Per-fixture material-field changes (exact, integrator-ready)

Rule for all: **one dominant family ≥55% of window, support ≤30%,
accent ≤10%, ≤4 materials ≥3%**. Achieved by consolidating recipes,
not by moving fixtures/roads/props. Predicted metrics in §5 are from
applying these consolidations to the rendered grid
(`predicted-metrics.json`); treat ±3pts as noise.

### briarford-market (dom 23.8% → dirt 41.0%, family worn-earth ~51%)
- Default recipe (outside cores): `tile_village_plaza` → `tile_dirt_path`
  (marble only inside market ellipse 42,−33 r5.5×2.8). Kills isolated
  marble slabs in grass (review R2) — marble 21.9→10.9%.
- Green/hearth ellipses: drop `tile_field` branch → grass variants
  (field 8.6→0 in window; orchard rows east keep field).
- Settlement lanes: desire/service/local render as dirt family
  (keep ribbon geometry/hierarchy read via width + wear decals, not
  separate material names in settlements).
- South housing `py<-38.5`: stone branch `n>0.60` → dirt; stone only
  as threshold aprons at doors.

### briarford-ford-stream (39.1 → grass 41.2%, worn-earth support 32%)
- Same Briarford consolidations; marble outside market → cobble.
- Ford approach: cobble apron only within 2 cells of crossing;
  silt bank width wobble amp 0.9 → 1.4 (breaks silt straight runs
  visually; channel edge unchanged). Declared edge: stream banks.

### millow-yard (19.9 → dirt 48.1%, field support 39.8%, bdens 0.65→0.29)
- West-of-yard default `tile_village_plaza` → dirt (marble 12.9→0).
- Yard/mill-yard ellipses: stone branch `m>0.76/0.72` → keep but
  raise to `m>0.88` (accent ≤10%, threshold wear only).
- Furrow modulo dirt stripes: delete `Mod(floor,4)==0` dirt return;
  furrows become field-variant rows (art/decal), not material.
  This alone removes the zigzag dirt/grass stripes (review R2).
- Headland cross: keep, width 0.6→0.45, `m>0.30`→`m>0.45`.

### millow-millrace (44.5 → grass 46.7%, dirt 32.0%)
- Millow consolidations above; leat revetment cobble only on
  mill-side bank, far bank silt/grass. Declared edge: leat banks.
- `px<-48` margin: field → grass (one vegetation material).

### millow-fields (23.8 → field 49.6%, bdens 0.75→0.41, runs10 5.8→0)
- Furrow-stripe deletion + headland narrowing as millow-yard.
- Desire line through fields: dirt, but suppress where it crosses
  field blocks (headland carries it) — road_desire 10.6→≤4%.

### veywatch-parade (22.8 → cobble/dirt ~35/36, paved family ~47%)
- Parade ellipse: one material — cobble; plaza branch `n>0.62`
  deleted. Marble only in precinct ellipse (50,35.8).
- Scout yard + `px<38` margin: stone → dirt/grass (grass margin
  only, no stone field). East cobble/grass run x=56: precinct rim
  warp (core falloff §2) + grass tongue threshold `m>0.45`→`m>0.35`
  on precinct outer band.
- Target after warp: cobble ≥40% (parade is the place), dirt ≤30%.

### battlefield-crater-approach (33.2 → dirt 46.1%, ash accent 15.6→≤12%)
- Approach lane + crater rim: cobble → dirt everywhere except
  causeway slabs; ash only inside crater ellipse e<0.55 and scar
  core. Grass reclaim gradient east stays (hope read).

### battlefield-clearing (47.7 → grass 49.2%, ash 27.3% — combat window)
- Arena ellipse: ash dominant inside, grass outside; delete
  `m>0.72 grass_dirt_edge` ring band (transition art does the edge).
- Combat gate: quiet family (ash+dirt) ≥70% of arena ellipse —
  measure arena-only, not whole window (window includes entry grass).

### sanctuary-court (43.0 → marble 35.6% + grass 43.8%; target marble ≥50% of court)
- Court recipe: `n>0.66 stone` → sanctuary floor (one paving
  material); grass reclaim rim `rim>0.82 && m>0.68` → `rim>0.95 &&
  m>0.75` (corners only, no grass insets in marble).
- East rim grass/marble run x=18 (11): declared built edge (court
  kerb) **or** rim warp; spec: declare it, kerbs are built straight.
- Fixture window includes grass outside court — dominant gate for
  this fixture should be court-ellipse-scoped (see §4).

### graves-pocket (33.5/32.4/25.7 three-way → graves ≥50% of pocket)
- Regional road through pocket: worn dirt surface inside pocket
  ellipse (remains road, not fresh regional cobble): road_regional
  25.7→0 in window, dirt support.
- Pocket rim bands: collapse 0.8/1.05/1.35 three-band grading to
  core + one ecotone band (transition art carries the rest).

### aldenmere-shelf (46.5 → marble 46.5%, paved family 70.3% ✅)
- Composition already passes by family. Fix is visual: grass
  reclaim tongues only at south/east rim (already), remove
  black-bordered grass rectangles = frame-line art fix (other agent)
  + raise reclaim threshold 0.74→0.80 so tongues are fewer/larger.
- South rim grass/marble run y=47 (14): terrace lip = declared
  built edge; add cracked-marble intermediate band 1 cell at rim.

### banner-road (60.9 ✅ dominant; runs10 19.3% fail)
- Declared edges: regional road both edges + stream banks account
  for most runs≥10. Remaining: scar ellipse rim — warp amp §2
  breaks it. Silt beside road → dirt except within bankDist 1.6.

### corruption-front (56.6 → 57.0%; target corrupted ≥60%)
- Zone-rect rim grading already; west rect edge x=−53 run 13:
  tendril ecotone must cross the rect boundary — extend
  TendrilDistance grading into corruption_front zone recipe
  (currently wilds/approach only).
- Ash inside front → corrupted (ash is battlefield, not front).

### wilds-spire-rocky (89.0% — over-dominant, runs10 54%)
- Dominant >75% also fails the written gate; rocky/scree accent is
  missing in window (desire+dirt only). Add scree patches at spire
  foot (n>0.72 → scree in wilds recipe near band-1 shoulder) to
  bring grass to ~75% and break the single long desire-line runs.
  Declared edge: desire line edges.

### briar-marsh (64.0 ✅; transR 43.4% highest, runs10 44.2%)
- Marsh ellipse recipe: dirt branch `m>0.62` → silt (one wet-earth
  material); cobble slab rectangle in grass (review R12) → remove
  stone branch from marsh/wilds default `m>0.88` within marsh
  ellipse. Declared edges: pool shoreline.

## 4. Spec revision proposal (needs recorded decision, not silent pass)

Replace BENCHMARK-SPEC §5 rows with:
- **Dominant family** (worn-earth / paved / vegetation / water /
  corruption / scorched / graves-soil) **55–80% per fixture window**;
  combat arena ellipse quiet family ≥70%; sanctuary/shelf scoped to
  court/shelf ellipse. Single-material share reported, not gated.
- **Transition-rendered**: gate on **boundary density ≤0.40/cell
  whole map, ≤0.55 settlement windows** and transition-rendered
  **≤28% whole map** (regression guard), instead of <8%. Rationale:
  §1c arithmetic; reverse tongues are a feature (R4).
- **Straight runs**: runs≥10 <8% and max ≤12 **excluding declared
  built/water edges**, declared per fixture: stream/leat banks,
  regional-road edges, terrace lips, plaza/court kerbs, desire-line
  edges in wilds. Exclusions listed in review, per original spec.
- Keep checkerboard <1.5%, singleton <6%, patches≥9 ≥70% as-is
  (all pass or near-pass already; consolidation improves them).

## 5. Predicted metrics (grid simulation of §3 consolidations)

| fixture | dominant before→after | bdens | maxrun | runs≥10% |
|---|---|---|---|---|
| briarford-market | grass 23.8 → dirt 41.0 | .71→.56 | 9→8 | 0→0 |
| briarford-ford-stream | grass 39.1 → 41.2 | .63→.56 | 7→7 | 0→0 |
| millow-yard | dirt 19.9 → 48.1 | .65→.29 | 16→12 | 19.2→16.4* |
| millow-millrace | grass 44.5 → 46.7 | .48→.37 | 14→12 | 45.8→36.0* |
| millow-fields | field 23.8 → 49.6 | .75→.41 | 11→8 | 5.8→0 |
| veywatch-parade | marble 22.8 → dirt 35.7/cobble 34.2 | .60→.47 | 9→8 | 0→0 |
| crater-approach | grass 33.2 → dirt 46.1 | .47→.42 | 15→11 | 23.3→10.2 |
| battlefield-clearing | grass 47.7 → 49.2 | .46→.43 | 7→7 | 0→0 |
| sanctuary-court | grass 43.0 → 43.8 (marble 35.6) | .56→.47 | 13→13* | 24.7→29.4* |
| graves-pocket | grass 33.5 → 33.1 (graves 32.4) | .54→.50 | 7→7 | 0→0 |
| aldenmere-shelf | marble 46.5 → 46.5 (paved 70.3) | .48→.47 | 13→10 | 18.9→8.3 |
| banner-road | grass 60.9 → 62.1 | .32→.29 | 16→16* | 19.3→21.6* |
| corruption-front | corrupted 56.6 → 57.0 | .38→.37 | 10→10 | 20.6→21.3* |
| wilds-spire-rocky | grass 89.0 → 89.0 (scree owed) | .14→.14 | 10→10 | 54.1→54.1* |
| briar-marsh | grass 64.0 → 65.1 | .47→.45 | 16→16* | 44.2→47.1* |
| **whole map** | grass 61.4 → 62.2 | .327→.291 | 32→32* | 17.5→18.4* |

\* runs≥10/maxrun do not improve from consolidation alone because the
long runs are stream/road/rect edges (§1d) — they close via §2 warp
+ §4 declared-edge exclusion, which the grid sim cannot model.
Honest limit: dominant-material 60% is still not reached in
settlement windows even after consolidation (41–50%); family
dominant reaches 47–57%. Anyone promising 60–75% single-material in
a market-junction window is promising to delete the market, the
roads, or the green. §4 is therefore required, with §3 as the real
composition improvement underneath it.

## 6. Integrator checklist
1. §2 warp (two-octave, amp, core falloff) in `TileKeyFor`.
2. §3 recipe consolidations per zone; no road/stream/prop/collision moves.
3. Re-dump rendered field + metrics; compare vs §5 predictions;
   report family shares + declared-edge-excluded run metrics.
4. Recapture fixtures same-camera; independent reviewer re-judges R2.
5. Record §4 spec revision decision in BENCHMARK-SPEC + review doc.
