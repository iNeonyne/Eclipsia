# Independent QC — Q-8 West-opening + Q-5 VFX (2026-12-27)
Skills: eclipsia-autonomous-studio, eclipsia_game_dev, level_design, game_making_workflow. Maker≠QC. NOT RUN≠PASS.

## Q-8: SPEC PASS (as design/data), BUILT WEST FAIL — confirmed
Recomputed independently: heatmap 3,969 cells p50 run 3.01s / p90 5.01s / max 7.26s (walk 4.89/8.15/11.79) — matches report (3.0/5.0/7.3). Crossing 128/5.2=24.6s, walk 40.0s, diag 34.8s ✓. All 6 leg Manhattan times recomputed from poi-cadence.csv coords match to 0.1s (13.1/19.2/16.2/14.2/9.8/8.8). POI tiers 4+4+3+6=17, meaningful 11, anchor+major 47% ✓. Source check WestMapLevel.cs: GroundBounds 128×128, exactly 16 `west_edge_*` 3.5u wall props, no gaps ✓ — diegetic FAIL verdict is correct, not overstated.
Strengths: honest vacuous-cadence finding; leg-content metric is right discriminator; crossings ≥2/border with readable closures; probe falsifiable, marker-off, fix-space-not-markers.
Caveats / NOT RUN: Euclidean heatmap is lower bound (report admits); walkable-graph BFS, border hug, height-band cliff readability, camera clamp, uncoached probe all NOT RUN. Items 6/8/10 UNVERIFIABLE stands. Micro→minor upgrades + vista-open + corruption hazard are proposals, not implemented — Gate 1A not passed, no implementation claim allowed.
Minor: register A2 mapped to NW segment while text says west aqueduct — integrator must pin exact geometry before Q-8a.

## Q-5: AUDIT PASS, REWORK PACK FAIL (do not integrate as-is) — confirmed
Re-measured frame-measurements.json vs source sheets: 7 sheets, 116 frames, 0 empty, hard alpha {0,255} all sheets ✓. Dawnbrand peak f5 23,204 (manifest claims f4) ✓; hit rows peak f3 (claims f2) ✓; combo peaks 17,072/17,120/17,072 near-identical ✓; cleanse f0 max 94,868 ✓; hurt f0 max 8,544 ✓; boss telegraph cols0–3 @12fps = 333ms ✓ (<500/700ms floor). Centre pivot (0.5,0.5) on all 7 manifest rows ✓. Registry proposal = 15 rows ✓.
Correction to audit: slam opaque identical cols0–4 (109,332×5, incl. first impact frame), not just 0–3 — lock/impact distinction even weaker than stated. Sweep identical 38,752×4 ✓.
Identity/sorting/reduced-effects findings stand: gold ellipse/ring collapse, single-sprite telegraph cannot band fill/edge, no reduced variant, V-04 mostly missing. Benchmarks ≥3 present.
NOT RUN: in-engine, hitbox-overlay drawn=true, greyscale naming test with testers, FSE at real zoom, POCO thermal/120FPS. FSE numbers conditional as stated.

## Overall verdict
Both reports are honest, metric-accurate (one minor understatement above), and correctly self-FAIL the built work. **Accept both as exit/audit packages; neither closes its gate.** Next: Q-8a–e implementation tickets + Q-5 P0 maker fix round, each re-QC'd independently. Nothing final, nothing integrated by this QC.
