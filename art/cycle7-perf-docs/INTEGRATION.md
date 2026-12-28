# Integration — Cycle 7 perf/docs (coordinator)
1. Independent QC (maker≠checker): `validate_cycle7.py` + `--mutations`
   from pack root; verdict prep-only PASS/FAIL, no gate upgrade.
2. Docs Space: `docs-space/APPLY-CYCLE7.md` steps 1–7 with
   `apply-payload-cycle7.json`. Licence patch already integrated — skip
   Cycle 6 step 2. Resolve sortOrder (per-tab 0 vs global 26) and
   skills-summary (4)/(5) title at apply; record both in DATA-PLAN.
   Read back: 27 slugs, seed = live+1 (29 if live 28), status card present.
3. Neonyne one batched message: licence Route A/B + Q-10 ASTC4 adopt/reject.
4. Licence-active only: frozen batched sequence in
   `perf/Q10-Q11-Q12-ROUTE-AROUND.md` step 3. APK/device separate go.
Truth held: Gate 1A 0/2, Q-12 FAIL 4/16, Q-11 all-resident FAIL (all
denominators), Q-10/Q-11/Q-14 CONDITIONAL prep, Q-13 BLOCKED, NOT RUN≠PASS.
