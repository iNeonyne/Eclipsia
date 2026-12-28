# Q-2 + Q-8 INDEPENDENT QC — 2026-12-27

Reviewer: independent QC lead, maker of none of Q-2/Q-8/fix2.
Skills read first: eclipsia-autonomous-studio, eclipsia_game_dev,
level_design (+ ground-terrain-design, poi-placement-merge,
open-world-streaming), game_making_workflow.
Authority: doc 06 Q-2/Q-8 exit rows + Q-8 detail; canon §30;
`Eclipsia/Docs/GROUND-OVERHAUL-REVIEW.md` (both FAIL reviews).
Read-only except this report. No live edits, no screenshots to Neonyne.
NOT RUN ≠ PASS. Candidate ≠ final. Gate 1A not passed.

## Overall verdicts

- **Q-2: FAIL (send back) / proof NOT RUN.** Spec+manifest are honest
  and internally exact, but exit requires fix2 fully integrated or
  reverted per pack + independent re-review PASS + walk-test +
  telegraphs readable on every material. None of the last three
  exists; integration is partial (see below); 0 ground sets final.
- **Q-8: FAIL as built; spec package PASS as design/data only.**
  Register, heatmap and probe plan satisfy the *paper* exit items;
  the built West still fails §30 (enclosed in effect), probe and
  border hug-test are NOT RUN, so Q-8 exit is not met.

## Q-2 item verdicts

| Exit item | Verdict | Evidence (independently re-checked) |
|---|---|---|
| Manifest integrity | PASS | 226 integrate / 129 superseded; 226/226 source hashes match, 0 duplicate destinations; owners water-families 82, s5 66, pool-frame 32, slopes 22, pools 7, repetition 7, q2-ground 6, families 4. Superseded labelled do-not-delete. |
| Fix2 integrated/reverted per pack | **FAIL (partial)** | Live tree at QC time: 217/226 destinations hash-exact, 9 present-but-different, 0 absent. The 9 are exactly Q-2's repairs (3 cobble frame-breakers + 6 corrupted skirt/trim) — live files are pre-repair versions. So adjudication set landed (doc 06 "0/349 landed" is now stale), Q-2 repairs did not. Spec's own warning to re-verify at freeze was correct; its snapshot is superseded. |
| Integrator hooks (pool quad + delete flat wash, AO suppression, transition regen incl. all marble/dirt/rock stems, composition warp/recipes, water anim/foam or explicit static fallback, piece placement, shrine append decision, TuftHabitat deny-list, slopes sorting/collision, atlas repack, compile) | **NOT RUN / unverified** | Listed as owed in spec §3; no evidence in pack. `ground-fix2-integration/captures/` empty; `unity-atlas.log` ends at "cannot open display" (batchmode X failure) — atlas/compile proof BLOCKED, not passed. Art files on disk ≠ hooks done. |
| Q-2 repairs (9 tiles) | PASS as files, **FAIL as visual promotion** | repair-qc.json verified: hashes match, 512×256, magenta 0; frame-breakers outside-diamond 1889/3859/2632→0; skirt/trim purple mean lum ~63–66→38–39. But purple share unchanged (skirt ~29–32%, trim ~51–52%) and saturation rose (0.27→0.34). Contact sheets (white+dark, viewed): dark purple fringe still reads as a saturated purple frame/halo around pale slabs — the exact frame defect class from the review, recoloured darker. Frame-breakers read as sparse pebbles, unproven on cobble boundaries. Sheets are unlabelled PIL, not Unity captures. Accept-or-cliff-mesh-fallback decision still owed; do not promote. |
| Pools no longer flat purple rectangles | NOT RUN | Offline numbers credible (core purple 9.9–11.3% vs 77%, footprint lum down) but builder quad + wash deletion + in-engine recapture owed. Review P0 #1 cannot close on PIL sim. |
| Composition / repetition / water / slopes vs review P0–P1 | NOT RUN (predicted only) | Spec §4 is explicitly prediction: dominant 41–50% single-material still below 60–75% gate; spec-revision decision unrecorded — silent pass forbidden. Water: no t-axis flow set (correctly flagged, do not flip), anim hook owed. Repetition transform completeness (7 samples ≠ all stems) owed. |
| Walk-test W1–W10 | NOT RUN | Plan complete and correct (foot-Y, collision=readable edge, Elyra out of channel); executes only after freeze. |
| Telegraphs T1–T10, all ground, phone+grayscale | NOT RUN | Plan correct; known telegraph shape≠strike P0 explicitly not fixed by ground pack — capture as-is, reviewer scores. |
| Device/POCO proof | NOT RUN | Correctly scoped to scene/Gate level, not per-tile. |

## Q-8 item verdicts

| Exit item | Verdict | Evidence |
|---|---|---|
| Border/crossing register | PASS (paper) / FAIL (built) | 16 segments, each current=3.5u marble wall FAIL, required treatment, crossing S1/S2/E1/E2/A1/A2 (≥2 per future border: main + dangerous/secret), C1 closure reason, walk-test per segment. Spot-checked vs `WestMapLevel.cs` ll.261–276: 16 `west_edge_*` wall props, no gaps — register truthful. Built state still generic enclosure = §30 FAIL. |
| Cadence heatmap, micros excluded, p90 | PASS (method) with caveat | Recomputed from `heatmap-grid.csv`: 3,969 samples, run p50 3.0s / p90 5.0s / max 7.3s, walk p90 8.2s — matches spec. Honestly labelled Euclidean lower bound, props/water/gates ignored; walkable-graph re-run still owed. Correct finding: passes vacuously at 128u; discriminating metric is leg content, which fails (Millow→Corruption Front 14.2s empty, spine ambush off-route, etc.). Heatmap SVG has fixed legend + optimistic caveat. |
| POI tiers / caps | PASS (plan) | 17 POIs, meaningful 11, anchor+major 47% vs 25–35% target named; fix upgrades 3 micros→minor inside caps, no new anchor/major, no map stretch. poi-cadence.csv consistent. |
| Zero invisible walls | **FAIL** | Audit honest: perimeter diegetic FAIL, Aldenmere vista lure-without-payoff FAIL, corruption non-blocking flimsy gate FAIL, banner-shrine respawn hold FAIL if silent; height-band/camera/literal-collider UNVERIFIABLE/NOT RUN. No literal invisible collider found in data — failure is diegetic honesty, which §30 counts. |
| §30 diegetic gating | FAIL as built, PASS as design | Every closure gets in-world reason, zero "come back later" UI, soft-lock/one-way-return re-proof required after edits. Resonance/checkpoint gates PASS diegetic (design). |
| Uncoached probe | NOT RUN (plan PASS) | Marker-off, n≥3, falsifiable thresholds, diary fields, fix-space-not-markers, 3-round cap. No diary exists; exit not met until run. |

## Exact repair list (in order)

Q-2:
1. Integrator: land the 9 Q-2 repaired tiles (or record revert per
   pack) so live tree is 226/226 hash-exact; update doc 06 Q-2 row
   (0/349 stale) from frozen hash audit, not prose.
2. Decide corrupted skirt/trim accept vs cliff-mesh fallback on
   in-engine evidence — current purple-fringe read is not promotable.
3. Execute spec §3 hooks 2–6: pool quad + delete flat wash diamonds,
   AO suppression + self-test, regenerate all transitions (corrupted,
   water/marsh/silt/field/graves/ford/cleansed, every marble/dirt/rock
   stem), composition warp+recipes with recorded gate-revision
   decision, water anim/foam hook or explicit static fallback,
   t-axis flow ticket if t-running reaches exist, piece placement,
   shrine append-only decision, TuftHabitat deny-list, slopes
   sorting/collision.
4. Fix batchmode display/atlas route; atlas repack with page/renderer
   counts; compile; freeze.
5. Run §5 proof: W1–W10 walk, T1–T10 telegraph (50% grayscale <1s,
   drawn==strike), 23 recaptures with sidecars, fresh contact sheets
   (mtime-checked), then independent re-review vs R1–R12. Any NOT RUN
   downgrades. Scene-level POCO proof at Gate 1A-Production.

Q-8 (tickets Q-8a–e as specced, sequence with Q-2 integrator):
6. Q-8a perimeter conversion per register (greybox landform first);
   no segment remains plain wall.
7. Q-8b open Aldenmere vista shelf pre-boss (teaser+payoff), lock
   only A1 gate with cordon reason; resolve banner-shrine respawn
   hold (demote or in-world reason).
8. Q-8c corruption hazard rule (damage/slow + density gradient, or
   blocking-deep with cleansable shallows) — required for A2/NW.
9. Q-8d 3 micro→minor upgrades + north-road patrol crossing.
10. Q-8e walkable-graph heatmap re-run, border hug walk-test (all
    16 segments + corners + dash), camera-clamp and height-band
    edge tests, then uncoached probe n≥3 with diary; re-probe after
    fixes. Zero "invisible wall" tester reports is the pass bar.

## Promotion statement

0 ground sets final; no Final Assets additions from Q-2. Q-8 design
package may proceed to implementation tickets; Q-8 exit and Gate 1A
remain not passed until items 6–10 run with evidence.
