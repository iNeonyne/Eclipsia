# BUDGET-01 stale draw-budget constants — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Verdict: **PASS** (constants aligned; draws themselves still review
tier — Perf04 owns reduction). Ch1 NOT ready, Gate 1A 0/2 unchanged.

Canonical (BOUNDARIES perf table): worst view incl. shadow/UI/VFX
**≤120 design / >150 review / >300 ship-block**.

## Before → after

| Site | Before | After |
|---|---|---|
| `scripts/systems/perf_budget.gd` | no tier constants; `culled_audit.ok` vs balance 180 | `DRAW_DESIGN=120`, `DRAW_REVIEW=150`, `DRAW_SHIP_BLOCK=300` (single code source), `draw_tier()` → design/over-design(121–150)/review/ship-block; `evaluate`/`culled_audit` carry `draw_tier`, `ok`=design tier; report prints tiers |
| `scripts/systems/balance_tables.gd` | `PERF_BUDGETS.draw_calls=180` | `120` (=design, pinned by test; 180 labelled superseded) |
| `tools/perf_worst_view.gd` | `PLAYBOOK_DRAW_BUDGET=150`, PASS/FAIL vs 150 | references `SysPerfBudget.DRAW_*`; verdict PASS/OVER-DESIGN/FAIL + tier; exit 1 only >150 (review/ship-block), 121–150 exits 0 as OVER-DESIGN; static labelled excl.-UI lower bound, all-resident labelled not-worst-view |
| `tests/.../test_systems_perf_budget.gd` | no tier pins | `test_draw_budget_tiers_boundaries`: constants, balance==design, tier boundaries 120/121/150/151/300/301, 183=review |
| `tests/.../test_cycle5_integrator.gd` | "150 Playbook budget", plaza ≤180/≤260 as budget | tiers referenced; ≤180/≤260 relabelled historical regression ceilings (tighten-only), + tier consistency and ≤ship-block asserts |

Grep (scripts/tools/tests, draw/budget numbers): remaining
150/180/260 mentions are tier definitions, superseded-history
comments, or the labelled regression ceilings above. No other
draw-budget constants found. Out of scope, flagged: `triangles:
350000` in PERF_BUDGETS vs BOUNDARIES ≤250k visible/≤750k prims —
needs its own alignment ticket, not silently changed here.

## Proof

- Autowork subset exit 0, 0 failing: perf_budget 3 tests/26
  asserts, cycle5 5/33, cycle4 5/2737 (culled_audit consumer).
- Headless probe exit 1 as designed: static worst 151
  (alba_door; plaza 150, spawn 143, ford 89) = `draw_tier=review
  FAIL` excl. UI; all-resident 540>120 labelled not-worst-view.
  Tree moving under Perf04 — numbers point-in-time.
- Full Autowork, renderer/Xvfb, device/FPS, frozen-tree rerun:
  NOT RUN (QC owed).

## CHANGELOG

- BUDGET-01: draw budget single-sourced to BOUNDARIES tiers
  (120/150/300) in SysPerfBudget; balance 180→120, probe
  150-as-budget removed, tier verdicts + boundary tests.

## Rollback

Restore the 5 touched files from pre-change copies
(`/tmp/budget01-pre/`, ephemeral) or revert their hunks; pre
SHA-256: perf_budget `e239545c…`, balance_tables `9d3b8e6b…`,
perf_worst_view `4cb223a4…`, test_systems_perf_budget
`c518f5a6…`, test_cycle5 `017493bb…`. No other files touched;
no main_3d/world/ui/combat/audio/canon/MC/GitHub/APK.
