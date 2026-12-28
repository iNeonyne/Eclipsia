# Border / vista design prep — cycle 18 (options + spec, NOT final)

> **SUPERSEDED by D28 (2026-12-28, Neonyne): no borders, open
> soft gating.** Border FAIL legs below are historical; see
> `studio/evidence/gate-softgate-cycle18/` + LEDGER D28.

> **Status: design prep for a Neonyne ruling. Nothing here is a final
> wall, border line, or placement.** No production code, asset, or
> scene was changed by this lane. `GAP-BRIDGE-PLAIN` and
> `GAP-VISTA-FALLBACK` remain **FAIL legs**; **G2/G10 NOT PASS;
> Gate 1A 0/2; Chapter 1 NOT READY.** Look/device/human legs NOT RUN.
> Independent QC owed (maker cannot QC own code).

Authority: canon §30 (open world; gating diegetic, never invisible;
soft gating by danger/terrain/story locks; Aldenmere gate is "a
diegetic story lock inside an explorable West, not a chapter wall";
dense compact continent). Decision pack cycle 17 §3 asks where the
diegetic edge sits. This spec gives measured options for that ruling;
it does not invent the ruling.

## 1. Measured facts (pinned by targeted test)

Source: `game/tests/gdscript/test_gate1a_cycle18_border_prep.gd`
(4 tests / 30 asserts PASS headless; log `logs/01-*.log`).
Regressions PASS: cycle16 border register 5/33, town cycle2 6/25
(`logs/02-*.log`). Full suite NOT RUN by this lane.

| Fact | Measured |
|---|---|
| Bridge plain (`ModelStreaming._bridge_ground`) | 1100×1100 m, centre (95,0), x∈[−455,645], z∈[−550,550], top y=−1.10, area 1,210,000 m² |
| Authored Briarford ground | 140×110 m, x∈[−70,70], z∈[−55,55], top y=0; plain is 78.6× its area; stepping off town edge drops 1.10 m onto plain |
| Sealed gates | Aldenmere (64,0) `flag_aldenmere_open`, Veywatch (48,−36) `flag_veywatch_open`, both `sealed_by_story`, both **inside** town ground; plain continues 581 m east / ±550 m N-S past Aldenmere gate |
| Ch1 POI envelope (cycle16 set) | x∈[−30,64], z∈[−36,22]; margins to town edge: W 40, **E 6**, N 19, S 33 m |
| Streaming | All 9 compass region centres lie on the plain (incl. dormant `west_ch1` −190,0). ch2 load trigger x=35 on z=0 (centre 190 − LOAD_RADIUS 155) — **29 m west of the sealed gate**, inside Briarford |
| Vista placement | `west_aldenmere_vista` at (58,−20), yaw −60°, AABB foot 18.50×28.37 m, h 9.54 m, 20.9 m from Aldenmere gate, centre 12 m from town east edge |
| Vista fallback box (actual) | **14.80 × 3.00 × 22.69 m**, foot 335.8 m² (0.8 AABB shrink, height capped 3.0). Correction to cycle16 shorthand: box height is 3.0, not 9.54; the upper ~6.5 m of mesh has no collision, and lower mesh voids are solid |

## 2. Problem decomposition (three distinct leaks)

1. **Story-lock bypass (east/north).** Sealed gates are
   interactable/story state with no enclosing geography; the player
   walks around either gate on the plain toward authored Ch2
   content (Millow/Aldenmere route x≈146–226). Quest-flag machines
   refuse out-of-order beats, but geography, enemies, and sights
   are reachable early — the lock reads as fake.
2. **Compass-plain wander (all directions).** 1.21 km² of empty
   walkable plain (POI cadence desert by construction), every
   streamed region centre reachable on foot, dormant west ring-town
   ground walkable though its scene is refused (PH-01), and a hard
   fall-off edge at the plain boundary. This also loads far regions
   by proximity, spending streaming budget on unauthored space.
3. **Vista invisible volume.** A 335.8 m² axis-aligned box stands
   in for a rotated ruin silhouette 20.9 m from the sealed gate —
   exactly where a player probing the lock will bump into
   collision that does not match what they see.

Any fix must close all three without an invisible wall and without
turning the West into a walled arena (canon §30).

## 3. Bridge-plain / border options

### Option A — Terrain chokepoint geography (authored edge)
Ring the authored West with readable terrain: escarpment/cliff,
river-and-ford, ash/corruption front, broken causeway — with the
sealed gates and ford as the only passes. Plain shrinks to sit
under authored terrain. Edge is geography, not a fence; later
chapters open passes (repair bridge, gate flag) rather than
deleting a wall.
- Pros: most canon-true; legible marker-off; vista/gate sightlines
  can be composed against it; permanent solution, no chapter hacks.
- Cons: highest authoring cost (terrain + dressing + collision +
  camera/occlusion re-check); east margin is only 6 m past the
  Aldenmere gate, so the east edge forces placement/ground growth;
  a uniform ring risks reading as an arena wall at iso ortho 9.

### Option B — Chapter/streaming-scoped plain (code-scoped edge)
Size/position the bridge ground per story state: in Ch1 it covers
the authored envelope plus a buffer; when the east opens, it
expands (same flag as the gate). Edge still needs diegetic
dressing (drop, water, ash waste, cordon segments) — scoping alone
only moves the fall-off edge closer.
- Pros: cheap, reversible, immediately closes compass wander and
  dormant-ground access; no asset edits; envelope is data, tunable.
- Cons: by itself the edge is still not diegetic (needs A/D
  dressing to pass G2 honestly); expansion must handle saves,
  fast-travel, enemy leashes, and any actor standing in the
  newly-covered/removed band; ch2 still loads by proximity (see §5).

### Option C — Soft-gate only (re-rule the lock)
Accept canon §30 soft gating literally: no hard border; gates are
shortcuts/story locks, and danger/corruption scaling teaches the
route. Requires Neonyne to re-rule `sealed_by_story` semantics and
the G2/G10 criterion text, plus early-exposure review of Ch2
content and scaling bands that do not exist yet in the West.
- Pros: truest to "most of the continent reachable early".
- Cons: contradicts current gate text and flags; largest design
  blast radius; not implementable as a border fix. Listed so the
  ruling is explicit, **not recommended under current criteria**.

### Option D — Diegetic cordon segments (built edge, existing kit)
Connect existing vocabulary into a segmented, visible, collidable
line: church cordon/banner posts (north, Veywatch road), fences
and orchard hedges (south), battlefield remains/graves and
corruption front (west), terrace walls/causeway rails (east).
Each segment has an in-world reason; openings only at gates/ford.
- Pros: uses existing props/kit, no terrain pipeline; segmentable
  and testable per side; cheaper than A.
- Cons: 500–740 m of perimeter (see §4) invites repetition and a
  "fence around town" read if uniform; gap discipline is a
  permanent maintenance cost (every new prop must not open a hole);
  fences alone are jump/climb-ambiguous — height/read must be
  authored per segment.

### Rejected — invisible wall ring / bare collision box
Canon §30 forbids it; it would also fail the spirit of G2/G10 even
if a probe passed. Not an option, listed only to close it.

### Recommended prep direction (for ruling, not final)
**B now + A/D dressing per side, phased:** (1) scope the plain to a
ruled Ch1 envelope+buffer so leaks 1–2 close in code; (2) dress
each side with its existing diegetic vocabulary (table §4) as
visible authored collision — terrain where cheap, cordon segments
where not; (3) east expansion + gate opening share one story flag.
This keeps every metre of edge explainable in-world while avoiding
a big-bang terrain rebuild before the ruling.

## 4. Candidate envelope + per-side vocabulary (prep numbers)

Envelope = authored ground 140×110 plus uniform buffer `b`.
Exact line is the ruling; these are the trade-off numbers.

| Buffer | Envelope | Area | Perimeter | East edge | West edge |
|---|---|---|---|---|---|
| 0 m | 140×110 | 15,400 m² | 500 m | x=70 | x=−70 |
| 10 m | 160×130 | 20,800 m² | 580 m | x=80 | x=−80 |
| 20 m | 180×150 | 27,000 m² | 660 m | x=90 | x=−90 |
| 30 m | 200×170 | 34,000 m² | 740 m | x=100 | x=−100 |

Notes: even b=30 keeps the west edge (x=−100) east of dormant
`west_ch1` ground (x∈[−272,−108], PH-01) — dormant ground stays
unreachable. East edge must clear the vista AABB and gate approach;
b=0 leaves only 6 m past the gate and cuts the vista footprint's
east reach — b≥10 is the practical floor if the vista stays put.
Buffer is walkable authored-feeling space, so it needs dressing/
POI thought, not just grass: at 5.2 m/s, b=20 adds ~4 s of empty
walk to every edge.

Per-side candidate vocabulary (existing canon/props only; no new
named places, no new canon):

| Side | Existing anchors | Candidate edge read |
|---|---|---|
| West | battle shrine (−58,−8), shrine banner (−54,34), graves, rusher pocket (−30,−14) | Ash/corruption front + battlefield remains; corruption stays off-plaza (canon) |
| East | Aldenmere gate (64,0), vista (58,−20), ford/cart (20.5–24.5,2.2) | River/ford water + sealed-gate causeway; gate is the pass |
| North | Veywatch post/gate (48,−36), banner road shrine (0,18) | Church cordon / banner-road checkpoint line |
| South | orchard shortcut (−9,6), market/stalls, fences | Orchard hedges + farm fences, shortcut stays barred pair |

## 5. Streaming rule (separate from the border line)

A border alone does not stop ch2 loading: any envelope containing
the gate (x=64) is within LOAD_RADIUS of ch2 centre (distance
126 m < 155 m), and the trigger (x=35) is inside Briarford today.
Spec for whichever option is ruled:
- Region load eligibility must be story-scoped, not pure proximity,
  for regions the current chapter cannot enter (same flag family as
  the gate), OR the resident-but-unreachable cost is explicitly
  accepted and budgeted. Dormant-region refusal (PH-01) is the
  existing precedent for a load gate.
- Unload/expansion transitions must never strand the player, NPCs,
  or leashed enemies outside walkable ground; test with a save
  made at the gate flank before/after the opening flag.

## 6. Vista fallback options

| Option | What | Pros | Cons |
|---|---|---|---|
| V1 Authored COL proxy in GLB | Asset lane adds collision matching silhouette; fallback path no longer used for vista | Final-quality, matches G3 every-prop standard | Asset edit — needs asset approval; import/registry re-check |
| V2 Code-side proxy set | Replace single AABB box with 3–5 hand-placed boxes/capsules approximating visible masses, data-registered, 4-dir tested | No asset edit; interim-honest; measurable coverage | Still invisible where proxy≠mesh; placement data to maintain; look check owed |
| V3 Backdrop reclassify + move beyond reach | Vista becomes non-collidable distant approach scenery outside the ruled border (east of gate/escarpment); no collision needed in Ch1 | Matches canon "Aldenmere approach is a forward vista"; deletes 335.8 m² block; composes gate sightline | Placement/look change (Neonyne verdict); must still read at ortho 9; Ch2 approach rework when east opens |
| V4 Keep fallback box | Accept FAIL leg | Zero work | Invisible-volume bump at the story lock; G2/G3 leg stays FAIL — rejected as final |

Prep recommendation: **V3 if the ruled border puts the vista
outside reachable Ch1 space; otherwise V1** (V2 only as a timed
interim with a named expiry). Do not silently keep V4.

## 7. Acceptance spec (for the ruled implementation)

Headless (maker + independent QC):
1. Plain extent/centre pin updated to ruled envelope; walk-around
   probe: capsule casts / grid flood-fill from spawn cannot reach
   east of gate line, dormant ground, or any non-Ch1 region centre
   without the opening flag; can reach every cycle16 POI.
2. Gate flank casts (N/S of both sealed gates) blocked by visible
   authored collision, not fallback/invisible shapes — assert shape
   owner is a placed prop/terrain segment.
3. Vista: no `FallbackCollision` on vista placement (V1/V3), or
   proxy coverage ratio + 4-dir matrix row updated (V2).
4. Streaming: ch2 not loaded (or budgeted-accepted) at gate flank
   pre-flag; loads post-flag; dormant refusal unchanged.
5. Regressions: route walk, POI cadence p90, every-prop matrix,
   second-bowl quest, town cycle2 — all re-run; full suite on
   frozen tree owed separately (C2-TRUTH-02).

Human/device (NOT RUN until done): marker-off legibility of the
edge (uncoached probe protocol, cycle16), Neonyne look verdict on
edge dressing + vista, device camera/occlusion at the gate/vista,
touch movement along cordon/terrain.

Perf guardrails: collision bodies and draws counted before/after
(town draws worst static 82 vs ≤120 design, cycle2); cordon
segments merged/instanced like existing dressing; no per-frame cost.

## 8. Decision needed from Neonyne

1. Border option: A / B+dressing (recommended prep) / C re-rule / D.
2. Envelope buffer: 10 / 20 / 30 m (or a non-uniform line per side).
3. Vista: V3 backdrop / V1 authored COL / V2 interim.
4. Streaming: story-scope region loads, or accept resident ch2 cost.

Until ruled: no walls implemented, gaps stay FAIL, G2/G10 NOT PASS.
