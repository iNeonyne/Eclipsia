# Independent QC — 2026-12-29

QC lane (not maker). Gate 1A **0/18**, Chapter 1 **NOT READY**.
No push, no APK, no asset deletion.

## Freeze
HEAD `1feeca80`, dirty/moving tree (~1,728 porcelain). SHA-256 manifest
of 291 code files before/after QC: **unchanged during QC window**
(`manifest-before.json` sha256 `61b64616…`, after identical set).
Frozen-window proof, not Q-1 frozen-tree claim.

## Results
- **Route proof: PASS** — `run_blazium.sh gate1a` exit 0, `GATE1A PASS`,
  48 PASS lines, 0 SCRIPT ERROR / [FAIL]. Confirms maker 46/46.
  Log: `gate1a-route.log`.
- **Targeted residency/G5/leak: PASS** — 24 tests / 111 asserts /
  0 failing, exit 0 (LRU-bound, budget-enforced, residency guards,
  G5 checksum, leak-configure). Log: `targeted.log`.
- **Residency audit: PASS 15/15 hard**, guide 3/5, planner_budget=126.0
  budget_enforced=True, S2 163.47 MiB, static worst 947.98 MiB WARN.
  Log: `residency-audit.log`.
- **Full suite: NOT COMPLETED** — `autotest` hit script 600s timeout
  (exit 124) under parallel-lane load at script ~198/221, with
  **0 SCRIPT ERROR and 0 [FAIL] to timeout**. Maker 732/45,856 PASS
  neither confirmed nor refuted by this run. Log: `autotest-full.log`.
- **Leak ~800 estimate: NOT independently measured** — full suite did
  not finish, so no orphan total. Targeted leak regression PASS.
  Leak leg stays open.

## NOT RUN
Device/FPS/touch, listening, fresh-player playtest, look verdict,
Q-1 on committed frozen tree, full-suite orphan total.
