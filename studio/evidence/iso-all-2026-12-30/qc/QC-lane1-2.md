# Independent QC — Lane 1 Tiles/Height + Lane 2 Houses/Landmarks

Reviewer: independent QC only (made none of this). Inspected visually:
`lane1-tiles/proof_insitu_day_1280x720.png`, `proof_insitu_night_1280x720.png`,
`lane2-houses/proof_day_1280x720.png`, `proof_night_1280x720.png`, plus
individual sprites (banner shrine, sanctuary, resonance gate, ford gate,
two-storey A, palisade NE, Millow terrace, Veywatch platform), both
`README.md` and both `anchors.json`. Dimension/pixel spot-checks only
(counts, sizes, near-black/magenta-ish scan); no art was made or edited.

**Status for both lanes: candidate only. Final art 0. Gate 1A 0/18.**
No commit/push/spend. User look verdict, device/FPS/touch and in-engine
integration NOT RUN for both. PASS bar: overall >=75 AND style-fit >=75;
style-fit <75 is a blocker regardless of completeness.

Locks judged against: Cainos Basic muted palette/detail (Village geometry
only), true 2:1 iso, 64x32 native diamond, outline `#4F2913` never black,
warm brown shadows, flat grounds + busy objects, fixed SE sun / SW darker,
world height (terraces/cliffs/stairs/bridges), Watabou-natural settlement
reference (never grid/arena/catalogue rows), day/night + static lights.

---

## Lane 1 — Tiles/Height (21 roles)

### Scores

| | Score | Verdict |
|---|---|---|
| Overall | **69/100** | **FAIL** (<75) |
| Style-fit (Cainos iso) | **67/100** | **FAIL — BLOCKER** (<75) |

Completeness is real (21/21 roles present, 52 tiles all native 64x32,
11 Wang-16 sheets 256x128, 36 decals, anchors per role) and the kept
village-terrace core (grass, retaining wall, stairs, plinth) is close to
the lock. It fails on what was newly made/remade and on the in-situ proof:
the crater half of the proof is a purple/grey/brown checkerboard of whole
diamonds, the new wood structures are saturated with red base fringe, and
the proof reads as a catalogue collage on flat empty grass — not a
Watabou-natural place with height. A lane whose headline redo (crater)
and headline new parts (palisade/Millow/Veywatch) fail style-fit cannot
pass on the strength of kept tiles.

### Per-role verdicts (21)

| # | Role | Verdict | Evidence / defect |
|---|---|---|---|
| 1 | grass | PASS-candidate | Flat muted olive, correct family; in proof too uniform/empty over large areas, decals too sparse to break it. |
| 2 | dirt | PASS-candidate | Present, muted; proof dirt reads as isolated brown blobs rather than worn ground. |
| 3 | path | CONDITIONAL | Stone-slab lane reads; dirt path itself barely proved, cobble decals sit as disjoint islands on grass. |
| 4 | cobble | CONDITIONAL | Known speckle confirmed; `stone_slab` correctly preferred in anchors, cobble not lane-ready. |
| 5 | water-moving | CONDITIONAL | 4f deep/shallow + shore/ford present, anchors give 6fps phase; proof water is a flat blue rectangle slab with hard straight shore, cyan brighter than Cainos muted, ford crossing not clearly proved. Animation itself NOT RUN in engine. |
| 6 | farmland | FAIL (proof) | Present as tile, effectively occluded/absent in proof (thin strip top-centre). Not proved in situ at game size — cannot pass on file existence. |
| 7 | wood | FAIL (proof) | Same: `wood_floor` not legibly shown in situ. Not proved. |
| 8 | sand | CONDITIONAL | New tile + flips + 2 Wang sheets present; proof shows a hard-edged sand rectangle, transition to grass/water not natural. |
| 9 | corruption | FAIL | Flat saturated purple whole-diamond tiles; no texture/detail gradient into scorch/ash, reads as coloured checker, not Cainos ground. |
| 10 | crater-scorch/rim | FAIL — blocker | The redo still fails: radial rings are legible as banded diamond checkerboard across the whole SE half, hard straight diagonal boundary against grass, ash tiles pale grey vs purple corruption contrast far too high, repeated root decals, no rim height read (flat colour change, not a crater). Decals do not solve it. |
| 11 | cliff | CONDITIONAL | Cliff block present; in proof (waterfall) it reads as a blocky grass-topped cube, faces flat. |
| 12 | retaining-wall | PASS-candidate | Stone terrace edge reads well, height legible, muted. |
| 13 | stairs-NE | PASS-candidate | Grey stone stairs + shrine steps read clearly, correct iso. |
| 14 | stairs-NW | PASS-candidate | As NE; both directions present. |
| 15 | bridge | CONDITIONAL | Timber deck/posts busy and readable; it bridges a tiny decorative pool, abutments/ford relationship not proved. |
| 16 | ramp | CONDITIONAL | Grass wedge top-right reads as a floating ramp block; edge/contact with terrace weak. |
| 17 | waterfall | PASS-candidate | Falls + pool read, 4f present; water cyan too bright/saturated vs muted lock. |
| 18 | palisade | FAIL | Oversized vs terrace/48px family, wood saturated orange-brown vs Cainos muted, visible red/pink fringe along the base (despill residue, confirmed on `palisade_ne.png`), gate section crowds the line. |
| 19 | plinth/shrine-steps | PASS-candidate | Stone plinth + steps read, muted, good busy detail. Slightly large but usable. |
| 20 | gate-threshold | CONDITIONAL | Cobble threshold slab good; posts small/crowded against palisade, opening does not read as a gate route. |
| 21 | Millow/Veywatch height parts | FAIL | Both are full bulky structures, not height parts: saturated wood, red/pink base fringe (confirmed on both sprites), Veywatch is a complete tower on a stone base floating isolated in proof, Millow wheel housing oversized vs terrace. Scale vs 48px family unproved and visibly large. |

Tally: 7 PASS-candidate, 8 CONDITIONAL, 6 FAIL (incl. 2 proof-fails).

### Cross-cutting defects — Lane 1

- **Grid/checkerboard:** crater + corruption + ash expose the diamond
  grid at full tile scale. This is the exact failure the no-grid/Wang/
  decal work was meant to kill; Wang quadrant-jitter corners (admitted
  in README) are not tuft-cluster transitions.
- **Flat grounds done wrong in proof:** grass is flat (good) but empty
  (bad) — large unbroken olive areas, sparse decals, no busy-object
  density; opposite error in crater (busy colour, no detail).
- **SE/SW light:** weak. Palisade faces are uniformly saturated, crater
  tiles have no directional shading, structures do not show a consistent
  SE-lit / SW-darker split.
- **Height:** retaining wall/stairs/plinth prove terraces; crater rim,
  ramp and cliff do not prove height — they prove colour blocks/wedges.
- **Watabou:** proof is not a settlement layout at all — collage bands
  (water strip, palisade row, crater quadrant) with straight boundaries.
  No bent lane, no plot logic, no ford entry sequence.
- **Night:** grade is suitably muted and water reflection is a nice
  touch, but the 5 fake light pools render as hard-edged translucent
  circles (visible discs on grass/crater), the palisade lantern is not
  visibly lit, and purple corruption gets louder at night. Simulation
  only; no real-light/Laigter proof.
- **Outline/fringe:** no near-black and no magenta pixels in proofs
  (scan clean), but red despill fringe survives at structure bases —
  the scan the maker ran does not catch it; eyes do.
- **Anchors:** complete per role (footprint/collision/Y-sort/anim phase),
  honest notes. Crater "rim blocked except stairs" is not supported by
  the art — there is no visible rim to block on.

### Redo list — Lane 1 (priority order)

1. Crater/corruption/ash: remake as textured, muted, irregular ground
   with real rim height (raised rim tiles/retaining edge + stairs in),
   broken boundary (no straight diagonal, no whole-diamond colour
   checker), ash value pulled toward scorch, corruption desaturated
   toward Cainos. Prove at game size in situ. This alone blocks the lane.
2. Palisade + Millow + Veywatch + gate posts: mute wood to Cainos family,
   remove red base fringe, rescale against 48px family + a house, prove
   palisade as a run with corner/gate in a lane (not isolated segments).
3. Re-proof farmland, wood, path, sand, ford in situ, unoccluded, with
   natural transitions; fix water shore/sand rectangle edges, tone cyan.
4. New proof composition: one Watabou-natural Briarford fragment (bent
   lane, ford entry, terrace + stairs, plots) instead of collage bands;
   denser off-grid decals crossing seams on grass.
5. Night: soften pool falloff (no disc edges), light the lanterns that
   justify the pools, re-check corruption value at night.

---

## Lane 2 — Houses/Landmarks (8 roles, 12 day + 12 night sprites)

### Scores

| | Score | Verdict |
|---|---|---|
| Overall | **78/100** | **PASS-candidate** (>=75) |
| Style-fit (Cainos iso) | **80/100** | **PASS-candidate** (>=75, no blocker) |

The sprites themselves are the strongest art in these two lanes: cohesive
muted cream plaster / timber / grey countable-shingle roofs (~55-65% of
silhouette), busy detail (flower boxes, vines, barrels, signs, lanterns),
warm brown outlines, consistent 2:1 iso, and a genuinely good night set
(warm lit windows, forge/candle glow, cool grade). Deductions are for
proof/integration honesty, not the core art: the proof ground is a
two-tone checkerboard catalogue strip, sanctuary/resonance still carry
their diorama ground slabs despite the claimed slab-cut, two-storey does
not read as its role, and the Elyra scale figure stands on a roof.

### Per-role verdicts (8)

| # | Role | Verdict | Evidence / defect |
|---|---|---|---|
| 1 | cottage (A/B) | PASS-candidate | Both ridge orientations, door SE/SW, muted, busy, night windows lit. The lane's baseline done right. |
| 2 | two-storey house (A/B) | CONDITIONAL | New sprites are good houses but read as tall cottages: plaster on both floors, stone only as plinth, no stone ground floor (maker admits). Weakly distinct from cottage B / inn B silhouette. Needs stone ground floor or role redefinition. |
| 3 | inn — Alba's Hearth (A/B) | PASS-candidate | Largest house, awning + blank sign + lantern, both orientations, sign to square; night is the best in the lane. Blank sign still owed a device/lettering decision. |
| 4 | smithy (A/B) | PASS-candidate | Forge arch, anvil/barrels/tools, distinct from houses; B's forge mouth is a near-black hole in day, forge glow only really reads at night. |
| 5 | sanctuary (Dawnbrand) | CONDITIONAL | Art is strong (QC78 kept) but the claimed slab-cut integration is **not true in the sprite**: `sanctuary.png` still contains the full dirt ground diamond, paving side walls and steps below the paving edge. It will stamp a diorama base onto terrain. Cut must actually be done and re-proved flush on a terrace. |
| 6 | resonance gate | CONDITIONAL | Same defect: `resonance_gate.png` still sits on its own ground diamond with rubble edge; crystal/pillars themselves are good, purple is a justified focal saturation. Path-through claim also contradicts anchors collision (below). |
| 7 | banner shrine | PASS-candidate | Slab-free remake succeeded: pillar feet, stone lanterns, candle altar, threshold stones, purple star banner. Banner pole stands oddly detached to the east with a visible gap; under-roof interior has near-black pixels (518 px <20 RGB — darkest in lane, outline lock says never black; reads as deep shade, still fix to warm brown). |
| 8 | ford gate | PASS-candidate | Stone piers/caps, timber lintel, 3 lanterns, open doors, wing walls stepping down, no water/slab. Threshold stones spill front-left beyond the stated 4x3 footprint; wing walls asymmetric in height/length. |

Tally: 5 PASS-candidate, 3 CONDITIONAL, 0 FAIL.

### Cross-cutting defects — Lane 2

- **Proof ground/layout:** two-tone green/grey diamond checkerboard —
  the grid the style lock forbids — with houses in two catalogue rows,
  touching/overlapping, straight grey lane band, no gardens, no paths
  to doors, no E1 terraces under inn/sanctuary/resonance (all flat),
  no ford/water relationship for the ford gate. This proves sprites,
  not a Watabou Briarford. It also hides contact-shadow weakness:
  several houses float on the checker with no warm ground shadow.
- **Elyra scale proof invalid:** the scale figure stands **on cottage
  B's roof**, unlit at night. Door-vs-figure scale looks plausible, but
  as placed it proves nothing and must be redone standing at a door/
  ford gate (README claims "at ford gate" — it is not).
- **SE/SW light:** subtle to absent on walls — both faces similar cream
  value; roof planes differentiate more than walls. Acceptable, not
  exemplary; SW faces should sit visibly darker.
- **Palette:** cream plaster is at the bright/warm edge (Village-ward)
  vs Cainos Basic muted; it stays cohesive across all 12 sprites, so
  this is a watch item for the user verdict, not a fail.
- **Near-black:** houses clean (0-8 px); banner shrine 518, sanctuary
  636, resonance 202 near-black px in day sprites (deep shade/interior).
  Warm-brown them to honour `#4F2913` never-black strictly.
- **Night:** strongest element — lit windows/lanterns/forge, static
  pools subtle. Ford gate and sanctuary go almost black (lanterns
  under-lit vs houses); Elyra figure ungraded. Night variants are
  palette grades, not real lights/Laigter — integration still owed.
- **Anchors:** thorough (footprint, door/sign/lantern/chimney/windows,
  plot, elevation, Y-sort bottom vertex, moving anchors reserved), but
  collision/occlusion text is copy-pasted identically for all 12,
  including gates whose whole point is a through-path: resonance gate
  and ford gate anchors say footprint blocked/inset while plots say
  path passes through. Per-sprite collision (piers blocked, opening
  walkable) must be authored before integration. Roof-layer split for
  occlusion fade is owed (admitted).

### Redo list — Lane 2 (priority order)

1. Actually slab-cut sanctuary + resonance gate (remove ground diamond/
   side walls/below-edge steps), re-prove flush on E1 terrace with
   terrain stairs; correct README claim either way.
2. Re-proof in a Watabou-natural Briarford fragment on real lane-1
   ground (bent lane, Market Green, ford west, E1 terraces, door paths,
   gardens, contact shadows) — no checkerboard, no catalogue rows;
   Elyra standing at a door for scale, graded at night.
3. Two-storey: stone ground floor (or user-approved role change) so it
   is distinct from cottage/inn at a glance.
4. Author per-sprite collision for ford/resonance gates (opening
   walkable), fix ford threshold spill vs footprint, banner pole gap.
5. Warm-brown the near-black shade in shrine/sanctuary/resonance;
   lift ford-gate/sanctuary night lanterns; deepen SW wall value.

---

## Summary

| Lane | Overall | Style-fit | Verdict |
|---|---|---|---|
| 1 Tiles/Height (21 roles) | 69/100 | 67/100 | **FAIL — style-fit blocker** (crater/corruption checkerboard, saturated fringed wood structures, collage proof, farmland/wood unproved) |
| 2 Houses/Landmarks (8 roles) | 78/100 | 80/100 | **PASS-candidate** (sprites + night strong; slab-cut, two-storey role, proof layout and gate collision owed) |

Both lanes remain **candidate only, final art 0, Gate 1A 0/18** — a
PASS-candidate here is not done: validator + this QC are only part of
the bar; integration and the user's look verdict are still owed, and
the user's verdict is final over these scores. Lane 1 should not be
shown as progress until the crater and wood-structure redos land;
Lane 2 can go to the user for look verdict with the defects above
stated up front.
