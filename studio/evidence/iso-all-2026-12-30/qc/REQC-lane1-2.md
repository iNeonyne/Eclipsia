# Independent re-QC — Lane 1 Tiles/Height + Lane 2 Houses/Landmarks (after fix)

Reviewer: independent QC only (made none of this, edited no art). Inspected
visually: `lane1-tiles/proof_insitu_day_1280x720.png` +
`proof_insitu_night_1280x720.png`, `lane2-houses/proof_day_1280x720.png` +
`proof_night_1280x720.png`, individual sprites (palisade NE/corner, Millow,
Veywatch, crater rim SE/SW, crater stairs, gate threshold, sanctuary,
resonance gate, two-storey A/B, banner shrine, ford gate, cottage B, inn B,
smithy B, sanctuary/ford/resonance night), both `README.md`, both
`anchors.json`, compared against every blocker/redo item in
`qc/QC-lane1-2.md`. Dimension/pixel spot-checks only.

**Status for both lanes: candidate only. Final art 0. Gate 1A 0/18.**
No commit/push/spend. User look verdict, device/FPS/touch and in-engine
integration NOT RUN for both. PASS bar: overall >=75 AND style-fit >=75;
style-fit <75 is a blocker regardless of completeness. A PASS-candidate
here is not done and does not move the gate.

Locks judged against: Cainos Basic muted palette/detail (Village geometry
only), true 2:1 iso, 64x32 native diamond, outline `#4F2913` never black,
warm brown shadows, flat grounds + busy objects, fixed SE sun / SW darker,
world height, Watabou-natural settlement reference (never grid/arena/
catalogue rows), day/night + static lights.

Spot-checks: Lane 1 `tiles/` 56 PNG all native 64x32, `autotile/` 11
Wang-16 256x128, `decals/` 45, `height/` 25. Lane 2 `sprites/` 24
(12 day + 12 night). Near-black (<20 RGB) = 0 px in every sprite checked
above, day and night; magenta-ish and saturated-red fringe = 0 px in the
Lane 1 key structures checked (palisade, Millow, Veywatch, crater parts,
gate threshold).

---

## Lane 1 — Tiles/Height (21 roles)

### Scores (was 69 overall / 67 style, FAIL)

| | Score | Verdict |
|---|---|---|
| Overall | **77/100** | **PASS-candidate** (>=75) |
| Style-fit (Cainos iso) | **76/100** | **PASS-candidate** (>=75, no blocker) |

The fix is real and addresses the blockers that failed this lane: the
purple/grey whole-diamond crater checkerboard is gone, the wood structures
are muted grey-brown with no visible red base fringe, farmland and wood are
proved unoccluded, and the proof is now one Briarford fragment (west ford +
bridge -> bent lane -> Market Green deck -> palisade gate, N terrace,
farmland, pond/Millow, crater SE) instead of collage bands. It passes
narrowly, not comfortably: patch decals still read as smooth ovals/amoebas
stamped on flat grass, the proof frame is large empty olive, the crater
interior is mostly off-proof behind a very dark rim mass, and two new
cleanup defects (floating gate lantern, stray fragments on crater stairs)
show the fix was not eye-checked sprite by sprite.

### Prior blockers — disposition

| Prior blocker (QC-lane1-2) | Now |
|---|---|
| 1. Crater/corruption/ash checkerboard, straight diagonal, no rim height | **Fixed in substance.** Close-value dark brown-grey textured ground, curved boundary, real rim cliff arc (SE lit / SW darker) + crater stairs down; no checker, no straight diagonal. Residual: rim/interior very dark red-brown mass, crater centre/floor largely bottom-right/off-proof so ash/corruption gradient is barely proved; boundary still a smooth amoeba edge. |
| 2. Palisade/Millow/Veywatch saturated, red-fringed, oversized, full structures | **Fixed.** Weathered grey-brown wood, fringe scan + eyes clean, palisade proved as run + corner + gate against Elyra at the gate (tops just above her head — plausible defence height vs 48px family), Millow is now a sluice/wheel part on a low stone terrace, Veywatch a stilt platform + ladder part, no tower. |
| 3. Farmland/wood unproved; slab water/sand shores; cyan too bright | **Mostly fixed.** Farmland plot and wood deck unoccluded and legible; shores are curved patches with ford stones, no rectangles. Residual: farmland is a near-perfect oval, shore/sand patch edges are visible ovals, water cyan still the most saturated thing in the proof. |
| 4. Collage proof, empty grass, sparse decals | **Improved, not solved.** Bent lane/ford/deck/gate sequence and denser seam-crossing decals read as a place; but waterfall/cliff cube and ramp wedge still sit as isolated exhibits top-left/top-centre, and the outer grass frame is large, flat and empty. |
| 5. Night hard pool discs, unlit lantern, loud purple | **Fixed.** Soft falloff pools, lit lantern post + gate lantern justify them, corruption muted at night (faint purple glow bottom-right is acceptable focal). Still grade+pools simulation; no real-light/Laigter proof. |

### Per-role verdicts (21)

| # | Role | Verdict | Evidence / defect |
|---|---|---|---|
| 1 | grass | CONDITIONAL | Correct muted family, denser decals inside the fragment; outer frame still large unbroken empty olive. |
| 2 | dirt | PASS-candidate | Bent worn lane reads naturally, no blobs. |
| 3 | path | PASS-candidate | Dirt lane + cobble/slab stretches legible as a route ford->gate. |
| 4 | cobble | CONDITIONAL | Speckle remains; `stone_slab` correctly preferred in anchors. |
| 5 | water-moving | CONDITIONAL | Curved shore, ford stones, 4f present; cyan still bright vs Cainos muted, animation NOT RUN in engine. |
| 6 | farmland | CONDITIONAL | Now proved unoccluded with furrows/crops; near-perfect oval plot edge is not a natural field boundary. |
| 7 | wood | PASS-candidate | Market Green deck + deck steps legible in situ. |
| 8 | sand | CONDITIONAL | No slab rectangle; sand/shore patch edge still a visible oval stamp. |
| 9 | corruption | CONDITIONAL | Desaturated dusty mauve, close value to scorch/ash; only small patches proved — gradient at scale unproved. |
| 10 | crater-scorch/rim | CONDITIONAL | Checker/diagonal gone, rim cliff arc + stairs give real height and support the "rim blocked except stairs" anchor; interior/floor mostly off-proof, rim mass very dark, `crater_stairs.png` has stray fragments at both side edges. |
| 11 | cliff | CONDITIONAL | Still reads as a grass-topped cube at the waterfall; faces flat. |
| 12 | retaining-wall | PASS-candidate | Terrace edge + height legible, muted (kept core). |
| 13 | stairs-NE | PASS-candidate | Clear iso, correct family (kept core). |
| 14 | stairs-NW | PASS-candidate | As NE (kept core). |
| 15 | bridge | CONDITIONAL | Timber deck over ford water reads; abutment/ford route relationship still thin. |
| 16 | ramp | CONDITIONAL | Still a grass wedge exhibit; contact with terrace weak. |
| 17 | waterfall | PASS-candidate | Falls + pool read, 4f; cyan bright (see water). |
| 18 | palisade | PASS-candidate | Muted grey-brown, no fringe, run + corner + gate proved at Elyra scale. |
| 19 | plinth/shrine-steps | PASS-candidate | Muted, busy, height legible (kept core). |
| 20 | gate-threshold | CONDITIONAL | Opening on the bent lane now reads as a gate route; posts tall vs palisade and the lantern in `gate_threshold.png` floats detached between the posts (no beam/chain). |
| 21 | Millow/Veywatch height parts | PASS-candidate | Both now parts at plausible scale, muted, fringe-free; Veywatch deck is plain and its ladder is barely legible in proof. |

Tally: 10 PASS-candidate, 11 CONDITIONAL, 0 FAIL (was 7/8/6).

### Cross-cutting — Lane 1

- **Grid/checkerboard:** gone from crater and ground. Remaining grid risk
  is Wang quadrant-jitter corners (admitted) — not visible as checker in
  proof, still not tuft-cluster transitions.
- **SE/SW light:** rim cliff SE/SW split and palisade shading now read;
  ground patches remain flat-lit. Acceptable, not exemplary.
- **Height:** retaining wall/stairs/plinth + crater rim arc/stairs prove
  terraces and crater depth; ramp/cliff still prove wedges/cubes.
- **Watabou:** fragment logic (ford entry, bent lane, green, gate, farm,
  terrace) is right; exhibit placement of waterfall/ramp and the empty
  grass frame keep it from fully reading as a settlement.
- **Anchors:** per-role footprint/collision/Y-sort present and now
  supported by the art (crater rim blocked except stairs). Sloppy
  duplicate file entries in farmland/wood/corruption/crater roles —
  dedupe before integration.
- **New defects to fix before user verdict:** floating gate lantern,
  crater-stairs stray fragments, oval patch edges (farmland/shore/sand),
  water cyan, empty outer grass.

---

## Lane 2 — Houses/Landmarks (8 roles, 12 day + 12 night sprites)

### Scores (was 78 overall / 80 style, PASS-candidate)

| | Score | Verdict |
|---|---|---|
| Overall | **81/100** | **PASS-candidate** (>=75) |
| Style-fit (Cainos iso) | **82/100** | **PASS-candidate** (>=75, no blocker) |

Every conditional that held this lane back was addressed in the sprites:
sanctuary/resonance are genuinely slab-free now, two-storey has a coursed
stone ground floor and reads distinct at a glance, gate collision is
authored per-sprite with walkable through-paths, near-black is 0 px in all
checked sprites, and Elyra stands at cottage/inn doors and in the
resonance opening, graded at night. Deductions are now almost entirely
proof: the ground is a flat script backdrop (solid green, flat brown lane
polygons, a hard-edged pale terrace rectangle, flat blue ford water with
white dashes), and the proof shows only 8 of the 12 day sprites —
cottage B, inn B and smithy B are not proved in situ (inspected
individually here; they are consistent with their A partners). The sprites
pass; the Briarford they stand in does not yet.

### Prior blockers — disposition

| Prior blocker (QC-lane1-2) | Now |
|---|---|
| 1. Sanctuary/resonance slab-cut claimed but not done | **Fixed.** Regen sprites have no ground diamond, paving platform, side walls or below-edge steps; post footings + altar plinth + threshold stones only, resonance opening clear with Elyra standing in it. Residual: sanctuary is taller (320x351) and its altar plinth/statue dominate; scale vs houses to be confirmed by user verdict. |
| 2. Checkerboard catalogue proof, Elyra on a roof | **Half fixed.** No checkerboard, no catalogue rows, Elyra at doors/gate day + night, warm contact shadows. But backdrop is flat polygons, E1 terrace is a hard rectangle, ford water is a flat blue slab edge, no gardens/door paths beyond the lane shape, and 3 B-variant sprites are absent from proof. README honestly admits backdrop is not Lane 1 terrain integration. |
| 3. Two-storey reads as tall cottage, no stone ground floor | **Fixed.** Coursed stone ground floor + timber sill + plaster upper on both A/B; distinct from cottage/inn at a glance. |
| 4. Copy-pasted collision; gates blocked; ford threshold spill; banner pole gap | **Collision fixed, spill/gap remain.** Per-sprite `collision_polygons_rel_anchor_px`; ford/resonance piers blocked + centre through-path walkable; sanctuary altar/footings blocked, floor walkable; houses wall diamond, door threshold walkable. Ford threshold stones still spill front-left beyond the 4x3 footprint, banner pole still stands detached with a visible gap (both admitted), and ford gate collision text says through-path "S-N" while its plot/lane is W-E — fix the text. |
| 5. Near-black shade; ford/sanctuary night too dark; SW walls | **Near-black fixed; night lift not done.** 0 near-black px in all checked day/night sprites. Sanctuary/ford/resonance night still go near-silhouette vs the warm houses (lanterns under-lit), SW wall value still close to SE. Watch item, not a blocker. |

### Per-role verdicts (8)

| # | Role | Verdict | Evidence / defect |
|---|---|---|---|
| 1 | cottage (A/B) | PASS-candidate | Both orientations muted/busy, Elyra at A door proves scale; B not in proof (sprite inspected, consistent). |
| 2 | two-storey house (A/B) | PASS-candidate | Stone ground floor regen succeeds; both orientations in proof, distinct role read. |
| 3 | inn — Alba's Hearth (A/B) | PASS-candidate | Largest house, awning/sign/lantern, Elyra at A door, best night; B not in proof; blank sign still owed a device/lettering decision. |
| 4 | smithy (A/B) | PASS-candidate | Forge arch/anvil/barrels distinct; B not in proof (sprite inspected, consistent); forge glow mainly a night read. |
| 5 | sanctuary (Dawnbrand) | CONDITIONAL | True slab-cut, footings flush on terrace; taller roof (351px) + large altar plinth + featureless white statue need user scale/taste verdict; night near-silhouette. |
| 6 | resonance gate | PASS-candidate | Slab-free, opening clear and proved walkable with Elyra in it, purple crystal a justified focal; small centre threshold diamond remains by design. |
| 7 | banner shrine | CONDITIONAL | Slab-free, near-black fixed; banner pole gap remains, night candles dim. |
| 8 | ford gate | CONDITIONAL | Piers/lintel/lanterns/open doors read, through-path collision authored; threshold spill vs footprint remains, night lanterns under-lit, anchor direction text wrong (S-N vs W-E). |

Tally: 5 PASS-candidate, 3 CONDITIONAL, 0 FAIL (was 5/3/0, but the three
conditionals are now minor residuals, not false claims).

### Cross-cutting — Lane 2

- **Palette/style:** cohesive muted cream plaster / timber / grey countable
  shingles across all 12; cream still at the bright/warm (Village-ward)
  edge vs Cainos Basic — user verdict watch item, unchanged.
- **Night:** houses remain the strongest element (lit windows, forge,
  lanterns); gold speckle rim on night roofs is heavy and landmark
  lanterns (ford/sanctuary/resonance) need lifting to house level.
  Palette grades, not real lights/Laigter — integration owed.
- **Anchors:** thorough and now per-sprite (south-corner anchor, collision
  polygons, door/sign/lantern/chimney/windows, plot, elevation, Y-sort,
  moving anchors reserved). Roof-layer occlusion split still owed
  (admitted); fix ford gate S-N/W-E text.
- **Proof owed before this is shown as a place:** re-proof all 12 sprites
  on real Lane 1 ground in a Watabou Briarford fragment (bent lane, Market
  Green, ford west with real water/shore, E1 terraces with stairs, door
  paths, gardens) — the current flat backdrop proves sprites and scale,
  not settlement integration.

---

## Summary

| Lane | Overall | Style-fit | Verdict |
|---|---|---|---|
| 1 Tiles/Height (21 roles) | 77/100 (was 69) | 76/100 (was 67) | **PASS-candidate** — crater checker, fringed saturated wood, unproved farmland/wood and collage proof all fixed in substance; oval patch edges, empty grass frame, dark/off-proof crater interior, floating gate lantern and crater-stairs strays keep it narrow |
| 2 Houses/Landmarks (8 roles) | 81/100 (was 78) | 82/100 (was 80) | **PASS-candidate** — slab-cut, two-storey stone floor, gate collision, near-black and Elyra scale all fixed; flat backdrop proof showing only 8/12 sprites, banner pole gap, ford threshold spill and dark landmark nights remain |

Both lanes remain **candidate only, final art 0, Gate 1A 0/18** — these
PASS-candidates are not done: integration, device/FPS/touch and the user's
look verdict are still owed, and the user's verdict is final over these
scores. Both lanes can now go to the user for look verdict with the
residual defects above stated up front; Lane 1's floating lantern and
crater-stairs strays should be cleaned first as they are basic defects a
user would spot before taste.
