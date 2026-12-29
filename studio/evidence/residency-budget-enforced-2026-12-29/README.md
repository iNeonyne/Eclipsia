# Residency budget enforced — 2026-12-29 (Chapter 1 code, maker)

## Gap found
The S2 runtime bound (Elyra 54 + cast 72 + overhead 37.47 =
163.47 MiB) was arithmetic only: the shared
`CastResidencyAdapter` never called `configure()`, so its
planner defaulted to the 512 MiB D27 guide. Non-pinned
cast/Elyra groups could stay resident up to 512 MiB before
eviction/deferral. Caps existed as constants; nothing
enforced them.

## Change
- `game/scripts/world/cast_residency.gd`: new
  `PLANNER_BUDGET_RGBA_MIB := 126.0` (54+72; overhead
  reserved outside the planner). Streaming working-set
  budget, not a hard RAM cap (D27: 12 GB class first,
  don't use it all, ~512 MiB sprite guide, leave headroom).
- `game/scripts/world/cast_residency_adapter.gd`: `_init()`
  configures the planner to 126 MiB / divisor 1. Pinned
  displayed groups still load over budget, flagged
  `over_budget`; non-pinned prefetch evicts/defers at 126.
- `game/tools/residency_audit.py`: runtime credit now
  requires `budget_enforced=True` (planner budget ==
  Elyra+cast caps AND adapter `_init` configures it).
  Check count unchanged (15 hard).
- New test
  `game/tests/gdscript/test_residency_budget_enforced_20261229.gd`
  (4 tests): const = 54+72 and S2 = 163.47; adapter +
  shared default budget 126, not the guide; 210 MiB of
  non-pinned prefetch bounded at 126 with deferrals, Elyra
  shares the same budget; 168 MiB pinned displayed loads
  fully, flagged over_budget, none deferred.

Moving tree, HEAD `1feeca80` + uncommitted lanes.
No commit/push/APK, no asset deletion/LFS.

## Proof (maker, headless)
- Import first (exit 0), then targeted Autowork over copies
  in `/tmp/residency-budget-tests`: new test + cycle11/12/14
  + adopt-cycle18 + LRU-bound + npc-lazybind-cycle4.
  **PASS: 35 tests / 296 asserts / 0 failing, 0 SCRIPT
  ERROR, 0 [FAIL]** (`targeted-tests.log`). Orphaned
  Objects 4 (pre-existing baseline class, not triaged).
- Residency audit rerun (`residency-audit.log`):
  **15/15 hard PASS exit 0**, guide 3/5 within ~512 MiB;
  `planner_budget=126.0 budget_enforced=True`,
  runtime credit PASS; static worst still 947.98 MiB WARN
  vs D27 guide (all split pages priced resident by
  construction, not a hard gate), S2 163.47 MiB.

## Honest state
- Maker proof only; independent QC **NOT RUN** (owed).
- Full suite **NOT RUN** by this lane. Device/FPS/VRAM/
  touch/listening/playtest/look **NOT RUN**.
- **G6 still NOT PASS** (frozen Q-1 truth ladder +
  FPS-equivalence + device proof owed), Gate 1A still
  **0/18**, Chapter 1 **NOT READY**, strictly-final art 0.
- Static worst-resident over guide remains optimization
  debt (ASTC/device decision owed); whether dropping held
  refs returns loader-cache/VRAM memory is device NOT RUN.
  This change enforces the planner working-set bound; it
  does not reduce shipped texture size.
