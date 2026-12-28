# Q-8 West-opening — borders, crossings, POI cadence, invisible-wall audit, uncoached probe

**Status:** design spec + measured data only. Live map NOT edited. **Verdict on built West vs canon §30: FAIL (enclosed in effect), fixable inside C1 caps.** Gate 1A not passed; this is the Q-8 exit package design, not proof of implementation.
**Authority:** gdd-canon §30 (open world, soft gating, dense compact, diegetic gating, never invisible walls / "come back later" UI); doc 06 §4, §4.9, §6.1, Q-8 detail; skills eclipsia-autonomous-studio, eclipsia_game_dev, level_design (+ poi-placement-merge, open-world-streaming), game_making_workflow.
**Sources read (read-only):** `Eclipsia/Assets/Data/WestMapLevel.cs` (POI coords ll.240–256, perimeter ll.262–277, zones/edges), `Eclipsia/Assets/Core/ElyraMetrics.cs` (walk 3.2, run 5.2 u/s, dash 3.6u/0.32s, foot 0.60×0.36, camera half-height 6.0), `WestEncounterPlacement.cs` (5 packs), open-world brief benchmarks.

## 1. Metrics block (measured, not eyeballed)

| Metric | Value | Consequence |
|---|---|---|
| Built bounds | 128×128 u = 16,384 u², ground −64..64 | Opening **subregion**, not completed West (doc 06 §4.9) |
| Crossing | 24.6 s run / 40.0 s walk; diagonal 34.8 s run | Whole map is <1 cadence interval wide |
| Camera | ortho half-height 6 u (≈12 u tall view) | Landmarks must read within ~1 screen; vista teasers need height/silhouette, not distance |
| POIs | 17 = 4 anchor + 4 major + 3 minor + 6 micro; meaningful (minor+) = **11** | Anchor+major 8/17 = 47% vs completed-region target 25–35% (§6.1): field-thin, anchor-clustered |
| Encounters | 5 packs (spine teach, banner ambush, graves guard, corruption guard, Aldenmere guard); ≤6 live/pack in data | Combat-labelled west_wilds (0.25, full-bounds fallback) has no pack of its own |

## 2. POI cadence heatmap — data + honest reading

Files: `heatmap.svg` (fixed legend), `heatmap-grid.csv` (3,969 samples, 2 u grid), `poi-cadence.csv` (17 POIs, nearest meaningful neighbour).
Method: Euclidean distance to nearest of 11 meaningful POIs (6 road micros excluded, per Q-8), ÷ run 5.2 / walk 3.2. **Optimistic lower bound** — props, water, gates, height bands ignored; true path time ≥ these numbers. Re-run on walkable graph (validator BFS) before G1A-G; do not quote these as path-proven.

| Stat | Run | Walk | Target |
|---|---|---|---|
| p50 dead time | **3.0 s** | 4.9 s | pull ~30 s |
| p90 | **5.0 s** | 8.2 s | ≤45 s |
| max (corners ±62,±62) | **7.3 s** | 11.8 s | — |
| Cold cells >15 s run | 0 / 3,969 | — | 0 unjustified |

**Finding: cadence passes vacuously.** At 128 u wide, no point *can* be 30 s from a POI. The metric that discriminates is **content cadence on legs** (doc 06 Q-8), and there the map fails:

| Leg (road-proxy Manhattan) | Run | Content en route as built |
|---|---|---|
| First Sanctuary → Briarford (spine x=42) | 13.1 s | Banner shrine (major) mid-leg; ambush pack is on shortcut desire line, **not** on spine — spine walk is empty |
| First Sanctuary → Millow | 19.2 s | Millow Road micro only; no pack, no minor |
| Briarford → Millow (south road) | 16.2 s | Graves minor + guard east half; west half (South Graves Road micro) empty |
| Millow → Corruption Front (north road) | 14.2 s | **Nothing** — no micro even; longest empty authored leg |
| Veywatch → Aldenmere Gate Vista | 9.8 s | Aldenmere guard pack near vista; vista itself sealed pre-boss (see §4) |
| First Sanctuary → Veywatch | 8.8 s | Veywatch Road micro only |

**Fix inside caps (no new anchor/major, total stays 17):** upgrade 3 road micros to minor encounter/lore pockets with payoff, reusing existing enemy families/roles (≤6 live, ≤3 telegraphs each): `millow_road` → wrecked herb-cart ambush + lore (Nia's Millow run evidence); `south_graves_road` → memorial pocket + graves-guard spillover patrol crossing the road; `veywatch_road` → scout camp (church presence, guard-line dialogue, no new speaking cast). Meaningful 11→14, micro 6→3, anchor+major share 8/17 unchanged but field density rises; north road gets a patrol crossing from corruption pack (leash extension, no new POI) or the spire desire line is signposted as its pull. Completed West (C2–C3) still adds field per §6.1 (+15–30 POIs, anchor +0–1); **do not stretch this map** — dense compact means completion adds authored field cells, not spacing.

Benchmark application: BotW triangle guidance → Aldenmere shelf / spire / Veywatch shoulder as occlusion triangles revealing next pull (already band-1 overlooks; make each arrival show ≥1 next silhouette — visibility-graph check in probe). Genshin → sanctuary waypoint network + regional-band scaling; reject checklist micros (hence micro→minor upgrades with payoff, not more signposts). Elden Ring → corruption front as Caelid-style danger gate + map-fragment/journal guidance; reject wiki-opacity (every closure readable in-world, §3).

## 3. Border / crossing register

Full register: `border-crossing-register.csv` (16 perimeter segments). Summary: **every edge is currently a 3.5 u marble `wall` prop segment (`west_edge_*`, no gaps)** — visible, so not literally invisible, but a generic enclosure with no diegetic reason: exactly "wide-linear slice with the walls renamed" (doc 06 Q-8). FAIL vs §30.3.

Required crossings (≥2 per future border, main + dangerous/secret; C1 = present + diegetically closed with readable reason, or open in scope):

| Border | Main | Dangerous/secret | C1 closure read |
|---|---|---|---|
| South (→ South region) | S1 Exodus ring causeway south of Briarford meadow lane | S2 Millow millrace marsh ford | Flooded causeway + church barrier (S1); broken footbridge stub + corruption tendril (S2) |
| Center-ward / East | E1 Veywatch east-postern ridge lane | E2 Briarford orchard → marsh causeway | Church cordon at postern (E1); broken planks over deep marsh (E2) |
| Aldenmere interior | A1 city gate checkpoint (existing `gate_aldenmere_checkpoint`) | A2 west aqueduct/breach via corruption ridge | Sealed gate + cordon guard reason post-Remnant (A1); lethal corruption + resonance seal (A2) |

Remaining perimeter converts to terrain/danger terminus per register (NW corruption ridge, N marble-shelf cliff, E stream/ridge, S/SE marsh, W ridge/headwaters). Rules: no segment may remain plain wall; every closure states its reason in-world (guard, flood, breakage, corruption, cliff) with **zero "come back later" UI**; gating any one crossing never soft-locks (route graph already two-way except clearing drop + gated edges — re-prove after edits); one-way drops (clearing band-2, overlook drops) each prove return to sanctuary/exit.

## 4. Zero-invisible-walls audit (vs §30 soft gating)

| # | Item | Verdict | Evidence / fix |
|---|---|---|---|
| 1 | Perimeter 16 wall segments | **FAIL diegetic** (visible, reasonless) | §3 register conversion |
| 2 | Aldenmere vista precinct sealed pre-boss | **FAIL lure-without-payoff**: anchor POI unreachable until `remnant_broken`; approach road explorable but vista walled | Open vista shelf as teaser (view + lore) pre-boss; lock only city gate (A1). Or remove anchor status until C2. Preferred: open vista |
| 3 | Corruption pools/front non-blocking, no hazard rule | **FAIL flimsy danger gate**: §30 danger gating cannot teach route if walk-through | Hazard damage/slow + readable density gradient, or pools become blocking-deep with cleansable shallows. Needed for A2/NW terminus |
| 4 | Streams blocking, ford + footbridge crossings | PASS (design) | Continuous water, authored crossings signposted both banks; clean-water visual key still owed (pool sprite reads corruption) |
| 5 | Resonance gate (crater→clearing), checkpoint gate | PASS diegetic | In-world resonance/story locks; guard-line dialogue must tolerate early arrival, no early reveal |
| 6 | Height-band impassability without stairs | UNVERIFIABLE | Every band edge needs readable cliff face at foot; walk-test hug all terrace edges |
| 7 | Settlement palisades/fences with authored gates | PASS (design) | Connected runs + gaps; hug-test for invisible gaps/overlaps |
| 8 | Camera clamp at bounds | UNVERIFIABLE | Clamp must never show void or stop Elyra invisibly; test corners + dash into border |
| 9 | Banner shrine respawn hold until `remnant_broken` (QC-03) | **FAIL soft-gating honesty** if silent | Either demote to shrine POI (§6.2 default) or grandfather with in-world reason; silent respawn regression = invisible rule |
| 10 | Literal invisible colliders | None found in data read | All blockers are visible prop kinds; **walk-test NOT RUN** — hug every border/prop type before claiming zero |

**Overall: NOT zero-invisible-walls as built** (items 1,2,3,9 fail; 6,8,10 unproven). No literal invisible collider found — the failure is diegetic honesty, which §30 counts.

## 5. Uncoached probe plan (falsifiable, marker-off)

**Setup:** fresh save, tutorial beats completed by tester unaided (wake→first fight→Nia/Maren→sanctuary/Dawnbrand→naming), marker/compass OFF (default), journal available. Observer silent; "where do I go?" is a finding, never answered. n≥3 fresh testers (or screen-blind agents + 1 human/device run for G1A-G diary; device FPS verdict is G1A-P, not this probe).
**Tasks in order:** (1) "Go wherever looks interesting" — 10 min free roam. (2) State where main quest waits and why, without opening marker settings. (3) Return to a sanctuary and fast-travel to another discovered sanctuary. (4) Deliberate border hug: pick any edge, try to leave West; narrate why you can't. (5) Wrong-turn recovery: observer teleports/starts tester at Millow, ask to reach Briarford unaided.
**Pass thresholds (all):** meaningful POI reached ≤45 s travel from naming (p90 across testers; expect ≪ given §2 — failure here = guidance bug, not density); ≥2 distinct POIs found unprompted in 10 min; main-quest place+person stated correctly by ≥2/3; fast travel completed unaided; every border attempt yields correct in-world reason from tester (zero "invisible wall / game won't let me" reports); zero soft-locks, zero early story flags, death returns to last sanctuary.
**Diary per tester:** first confusing fork, hesitations >5 s (location), wrong turns, deaths by location, skipped branches, cold zones never entered, lure-without-payoff hits, time-without-decision stretches. **Fail response:** fix space/light/landmark/reward or shrink/relabel — never add markers (doc 06). Re-probe after fix; 3 fix rounds max then re-scope (game_making_workflow).

## 6. Implementation tickets implied (not done here)

Q-8a perimeter conversion per register (greybox landform first, art last; disjoint from Q-2 ground files — sequence with integrator). Q-8b vista open + A1 cordon reason. Q-8c corruption hazard rule. Q-8d 3 micro→minor upgrades + north-road patrol. Q-8e walkable-graph heatmap re-run + border hug walk-test + probe diary. Each: independent QC, maker ≠ checker; NOT RUN ≠ PASS.

## Files
- `Q8-WEST-OPENING-SPEC.md` (this file)
- `border-crossing-register.csv` — 16 segments, crossings S1/S2/E1/E2/A1/A2
- `poi-cadence.csv` — 17 POIs, tiers, nearest meaningful neighbour
- `heatmap-grid.csv` — 3,969 samples · `heatmap.svg` — visual, fixed legend
