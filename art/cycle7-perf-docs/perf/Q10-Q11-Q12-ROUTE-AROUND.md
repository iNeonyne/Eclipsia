# Q-10/Q-11/Q-12 — licence-blocked route-around (Cycle 7, executed static work + next steps)
Truth unchanged: Q-10/Q-11 CONDITIONAL prep NOT locked, Q-12 FAIL 4 of 16,
licence BLOCKED exit 198 (probe NOT retried), device/POCO/Android NOT RUN ≠ PASS.
No live-tree edits, no APK/publish/push. Numbers: `../measurements.json`
(live parse, `../measure_cycle7.py`), registry: `q10-registry.csv` (1,098 rows).

## Done this cycle (no licence/device needed)
- **Q-10 registry pre-registered for the one-batch encoder run:**
  `q10-registry.csv` = every Production256 PNG (1,098) with class, dims,
  Android meta format (48=ASTC4 ×34, 50=ASTC6 ×1,064), maxTextureSize,
  ASTC4/meta-format/after-downscale MiB, downscale-risk flag (19 of 1,098),
  sorted by after-downscale MiB desc. Per class (after-downscale MiB):
  CHAR 14 sheets 90.0 (11 downscale-risk, all ASTC4-meta), VFX 7 sheets 47.25
  (7 risk, ASTC4), Ground 1,038 tiles 57.7128 (ASTC6), ENV 12 props 7.0976
  (ASTC4), CRY 1 sheet 4.5 (risk), Pieces 22 = 1.7772, TIL 4 = 0.2224.
  Cast is NOT ASTC6 in meta (D3 holds in live tree).
- **Q-11 denominators separated** (status card): planned enemies
  21.9532 MiB vs 26 cap, boss+FX 12.0547 vs 13 cap (synthetic/conditional);
  all-resident FAIL at 149.1 MiB (38-sheet historical) / 640.8477 MiB
  (1,098 PNG native ASTC4-equiv) / 208.5143 MiB (meta formats after
  downscale), all vs 80 MiB texture-hard. Illustrative bound: even
  largest-first greedy packing fits only 13 sheets in 80 MiB after
  downscale (79.9844 MiB) — residency-by-need is mandatory, compression
  alone cannot lock Q-11. CHAR+VFX alone after downscale = 137.25 MiB.
- **Q-12 fix-pack drift check:** `git apply --check` of
  `studio-prep/cycle3-perf/q12-fix/patch/q12-addressables-westcells-d1d2.patch`
  against live tree = CLEAN (forward; reverse fails as expected = not yet
  applied). Live still: 4 of 16 WestCells entries (`west/cell/0,0 -1,-1
  -1,0 0,-1`), 4 scene files, `m_BundleMode 0` both schemas,
  Resources 149,160,793 B = 142.2508 MiB / 3,355 files.
  Eviction ranking (top 25 by bytes + static stem-reference count) in
  measurements.json `q12.top25ResourcesEvictionCandidates` — top item
  Elyra sheet 4,677,011 B; Nia P0/P1 split sheets show 0 stem refs in
  text assets (candidate eviction/Addressables-move, verify GUID refs
  before any move — stem count is a heuristic, not proof of unreferenced).

## Next executable steps (in order; owner in brackets)
1. [Coordinator→Neonyne, one batched message] Licence Route A/B (Cycle 6
   `LICENCE-UNBLOCK-AND-BATCHED-COMPILE.md` unchanged) + Q-10 ASTC4
   adoption decision: adopt ASTC4 for CHAR/VFX/CRY/ENV pixel pages
   (overturns uncompressed-pixel rule; ASTC6-cast FAIL, ASTC6 stays
   Ground/Pieces/TIL) or reject and pay residency/content cuts.
   Decision can be made on headless evidence; LOCK still needs step 3.
2. [Studio, now, no licence] Q-11 per-class rebalance on paper using
   registry: propose resident set per state (explore/combat/boss) whose
   after-downscale sum ≤64 MiB target (≤80 hard), naming which of the
   19 downscale-risk sheets split first (CHAR 11 + VFX 7 + CRY 1) —
   splitting raises true-256 residency, so pair each split with a
   residency-by-need rule, never split-and-keep-all-resident.
3. [Agents, licence-active only, frozen tree, one batch, stop-on-first-fail]
   Scratch licence proof (one run) → compile → EditMode → apply Q-12 patch
   (already apply-clean) → GenerateAll 16 → PackSeparately verify
   (`m_BundleMode` readback) → Analyze duplicates → Android content build
   → per-cell listing → re-derive per-cell cap from listing (divide-by-4
   cap must NOT gate) → Q-10 Unity-encoder re-measure of registry top-34
   ASTC4 sheets vs headless trial → Q-11 measured manifest replaces
   synthetic provenance. APK/device/thermal still NOT RUN, separate go.
4. [QC, independent] Rerun `../validate_cycle7.py --mutations`; after
   step 3, QC re-derives Q-11 sums from the measured manifest (maker
   numbers never self-certify) and checks Analyze output verbatim.
Blocked legs (named, not worked around): Unity compile/EditMode/editor
generate-16/Analyze/Android build/Unity ASTC encoder (licence);
POCO residency/PSS/thermal/streaming (device + APK go); Q-13 lower-tier.
