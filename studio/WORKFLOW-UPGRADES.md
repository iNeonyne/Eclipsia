# Workflow upgrades — all 12 staged (owner adopted 2026-12-30 13:56)

Source: `~/workspace/your_files/workflow-research-2026-12-30/README.md`.
Deduped against mr-pak adapts (`studio/WORKFLOW-ADAPTS.md`, adopted
13:54: stage-brief/report, paid-job receipts, routing, Space guard).
Quality > tokens; anti-sprawl; no publish/spend/delete; GLBs local
(LFS exceeded); `.github/workflows/` local-only (token scope).
Hourly lean upload carries these files; nothing pushed by this pass.
Chapter 1 NOT READY, Slice Proof NOT PASSED, final art 0 — workflow ≠ progress.

## Status table

| # | Upgrade | Stage | Status | Evidence / file | Blocker / next |
|---|---|---|---|---|---|
| 1 | Delegation contract READ/DECIDE/WRITE | A | PASS (trial) | `studio/DELEGATION-CONTRACT.md` | 1-week trial, measure rework |
| 2 | QC calibration eval set, 20 failures | A | PASS (seeded) | `studio/QC-CALIBRATION.md`, 20 cases grep-verified | Blind run + QC-vs-owner log owed |
| 3 | Mechanical GLB gate | B | PASS (selftest) | `studio/GLB-GATE.md`, `studio/tools/glb_gate/` — good PASS, known-bad FAIL×10, inverted-only FAIL; Elyra model2 FAIL (anchors external, 19 untextured warns) | Validator install outside repo (`~/workspace/tools/gltf-validator/`); no final asset to gate yet |
| 4 | Draw-call fix + POCO perf | C | PASS plan+logger / device NOT RUN | `studio/PERF-DRAWCALL-PLAN.md` (≤500 target, cap 800 @640), `studio/perf/perf_logger.gd` syntax+smoke PASS | POCO owner-gated; atlas `a3d4de24` artifact to verify before merge step |
| 5 | CI Blazium + zero-test guard | B | PASS local / Actions NOT RUN | `studio/CI-BLAZIUM.md`, `studio/github-workflows/ci-blazium.yml`, guard: 10 tests PASS, 0 tests FAIL (trap proven) | Workflow-scope token / owner paste via web UI; Blazium CDN URLs UNVERIFIED; lane3/lane4 merge, 640 golden re-baseline |
| 6 | Delta specs | A | PASS | `studio/DELTA-SPECS.md` | Use on next 3 changes |
| 7 | Lean AGENTS.md | A | PASS | `studio/AGENTS-LEAN.md` 100 lines; root AGENTS.md +2-line pointer, history kept | — |
| 8 | Seeded visual regression | B | PASS (reuse) | `studio/VISUAL-REGRESSION.md`, `studio/tools/visual_regression/golden_compare.py` identical 0.0000%, mutated FAIL | Owner-approved look baseline owed (lane1 golden = determinism only); pixelmatch/odiff not installed — existing diff already diff%-capable |
| 9 | Worktrees parallel WRITE | B | PASS (rule) | `studio/WORKTREES.md` cap 3–4 | Apply next parallel code lanes |
| 10 | Playtest protocol | A | PASS protocol / NOT RUN | `studio/PLAYTEST-PROTOCOL.md` | Run at playable slice, 5 fresh testers |
| 11 | Signed PCK updater | C | PASS spec+prototype / client+device NOT RUN | `studio/SIGNED-UPDATER.md`, `studio/updater/` tests 9/9 PASS (tamper/unsigned/downgrade/cross-channel/rollback) | OWNER: package id + release keystore before widening preview; GDScript client + POCO loop owed; Play code-download policy check |
| 12 | Atlas compression trial | C | PASS plan / NOT RUN | `studio/ATLAS-COMPRESSION-TRIAL.md` Lossless vs ASTC vs Basis @640 | POCO-gated; KTX2-in-GLB verify in Blazium first |

## Lane tokens (estimates, labelled)

Stage A docs ~16k · B GLB/visual ~35k · B CI/worktrees ~20k ·
C perf/atlas ~18k · C updater ~14k · coordinator integration ~10k.
Total ~113k est. Quality budgets respected, no refill lanes.

## Honest limits

- Mechanical gate ≠ art QC; diff% ≠ quality score; headless ≠ POCO.
- Elyra model2 owner-rejected 2026-12-30 regardless of gate result;
  next iteration embeds `anchor_*` nodes to pass character profile.
- Nothing here moves Slice Proof or final art.
