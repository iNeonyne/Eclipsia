# Q8 POI / borders / crossings audit vs open world §30 — Cycle 7 (GROUND maker D)

**Status: CANDIDATE report, audit only. Live map NOT edited. Maker ≠ checker; independent QC owns verdict promotion.**
**Verdict: FAIL vs §30 as built — unchanged since Q-8/Q-8a. The Q-8a implementation pack exists but is NOT integrated.**
Gate 1A not passed. No playtest/device proof claimed.

Skills used: eclipsia_game_dev, level_design, game_making_workflow.
Authority: gdd-canon §30 (one connected world; diegetic gating, never invisible walls / "come back later" UI; soft gating; dense compact; sanctuary network; streaming core).
Sources measured read-only: `Eclipsia/Assets/Data/WestMapLevel.cs`, prior Q-8 spec + Q-8a pack (`your_files/q8-west-opening-20261227/`, `q8a-border-20261227/`).
Ran: `python3 Tools/validate_west_map.py` → **ALL PASS** (walkable cells fresh=13731 pre-boss=13945 post-boss=14046, props=495, zones=13, pois=17, stairs=11). [ran]

## 1. POI cadence

17 POIs live, ids/coords unchanged from Q-8: 11 meaningful (non-road) + 6 road micros
(`banner_road_east/south`, `veywatch_road`, `millow_road`, `south_graves_road`, `aldenmere_road`).
Recomputed Euclidean dead-time to nearest meaningful POI ÷ run 5.2 u/s, 2u grid: **p50 3.0s, p90 5.0s, max 7.3s** [ran] — identical to Q-8.
Reading unchanged: cadence passes vacuously at 128×128u (24.6s run crossing); the discriminating metric is content on legs, which still fails:
Millow→Corruption Front north road empty; Sanctuary→Millow, Sanctuary→Veywatch, Briarford→Millow west half carry only road micros.
Q-8a pocket upgrades (`millow_road` herb-cart, `south_graves_road` memorial, `veywatch_road` scout camp; meaningful 11→14, total stays 17) are **not in live data** — POI kinds still `road`.
Anchor+major share remains field-thin for a completed region; correct fix is authored field cells in C2–C3, never stretching this map (dense compact, §30.6).

## 2. Borders / crossings

All 16 perimeter segments live as plain 3.5u marble `wall`, no gaps (`west_edge_n/s/w/e_0..3`, WestMapLevel.cs ll.261–276).
**Zero crossings exist in the built world**: no S1/S2 (South), E1/E2 (Center-ward), A2 (Aldenmere aqueduct) mouths or closure props (`crossing_*` absent from live data).
Only diegetic gates present: `gate_resonance` (Dawnbrand), `gate_aldenmere_checkpoint` (14,48, keyed `remnant_broken`), `gate_aldenmere_vista` (12,54) + vista walls.
This is an enclosed slice in effect — §30.1/§30.3 FAIL. Q-8a register (16 segments → cliff/marsh/cordon/corruption spine, 6 mouths with named closure props, Phase A greybox kinds → Phase B 256PPU art) remains the correct, ready-to-integrate fix; its geometry corrections (S1 on `west_edge_s_3`, E1 on `west_edge_e_3`, E2 orchard-fence gap) still apply to live coords.

## 3. Invisible-wall check

Literal invisible colliders: **none found in data.** 453 props parsed [ran]: every blocking prop has a visible kind
(wall 121, bush 56, tree 48, signpost 44, grave 35, banner 28, rubble 23, column 20, house 14, stall 10, crystal 10, wagon 9, pool 8, shrine 3, well 3, gate 2);
non-blocking are only pool 13 + marker 6. No blocking prop with height <0.5u except water pools. No "come back later" UI text in code.
Camera clamp is view-clamp in `CameraRigMath.cs` (correct form); corner/void behaviour NOT RUN in-engine.

Diegetic / affordance failures (which §30 counts as invisible-wall failures):
1. **Perimeter (FAIL):** visible but reasonless enclosure, §2 above.
2. **Pool affordance lies (FAIL, sharpened this cycle):** same `pool` kind/sprite is blocking water in 8 places (streams/marsh/millrace) and non-blocking corruption/shallow in 13 — identical read, opposite behaviour. Player cannot learn the rule; clean-water visual key still owed (file header admits pool renders corruption sprite). Fix before any border marsh ships.
3. **Corruption danger gate is walk-through (FAIL):** non-blocking pools, no hazard rule (header: "no hazard-damage rule yet") — §30.3 danger gating cannot teach routes; NW front/A2 cannot rely on it. Q-8c still owed; Q-8a's blocking-spine-first rule stands.
4. **Vista lure-without-payoff (FAIL):** `aldenmere_gate_vista` landmark sealed in precinct pre-`remnant_broken`; approach explorable, payoff walled. Q-8b (open vista shelf, lock only city gate) not integrated.
5. **Banner-shrine respawn hold (FAIL honesty):** rest holds respawn until `remnant_broken` (QC-03, header l.103) with no in-world reason — silent invisible rule vs §30.5 sanctuary network.
6. **Small-prop blocking (RISK, walk-test owed):** signposts/banners/graves/bushes block on 0.3–0.9u footprints; if sprite overhang ≠ footprint, hug routes read as invisible walls/clipping. Data cannot prove this; hug walk-test NOT RUN.
7. **Height-band edges (UNVERIFIABLE):** band ascent impassable without stairs; every terrace edge needs readable cliff face at foot. NOT RUN.

PASS (design/data): stream crossings (Briarford ford y-35..-28, Millow footbridge y-32..-28, signposted), resonance + checkpoint gates diegetic, settlement palisades with authored gate gaps, validator BFS soft-lock/reachability ALL PASS, settlements reachable pre-Dawnbrand with no early story flags (soft-gating consistent).

## 4. What integration must do (unchanged queue, in order)

Q-8a perimeter conversion + 3 pockets (pack ready, validator exact-16 check → coverage check) → Q-8b vista open + A1 cordon reason →
Q-8c corruption hazard + clean-water key (unblocks pool affordance + marsh borders) → Q-8d patrols → Q-8e walkable-graph heatmap, border hug walk-test, camera corners, uncoached probe (marker-off, n≥3, zero "invisible wall" reports).
Each independent QC, maker ≠ checker. NOT RUN ≠ PASS: hug test, probe, device, in-engine camera all owed.
Do not claim §30 compliance, open-world readiness, or Gate 1A from this audit or the validator pass.
