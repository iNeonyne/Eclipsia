# Q-12 Addressables — static re-audit (Cycle 7 maker B, 2026-12-27)

**Verdict unchanged: FAIL 4/16. Device NOT RUN. Android content NOT RUN.**
Prep only — no live tree edited, no editor/device/publish. Measured fresh
by `measure_cycle7.py` → `measurements.json` (source-parsed, not copied).

## 1. Drift check: q12-fix patch vs current tree — NO DRIFT

| Check | Result (live, parsed) |
|---|---|
| WestCells entries | **4** — `west/cell/-1,-1 -1,0 0,-1 0,0` (central 2×2) |
| Cell scenes on disk | 4 (`WestCell_-1_-1/-1_0/0_-1/0_0.unity`, 2,869,054 B total) |
| Schemas | WestCells + Default Local Group both `m_BundleMode: 0` (PackTogether), `m_Compression: 1` (LZ4) |
| Addressables package | 2.7.4 (`Packages/manifest.json`) |
| Settings | `m_BuildRemoteCatalog: 0` (local-first, correct); `m_BuildAddressablesWithPlayerBuild: 0` (pipeline must fail-close — AndroidBuild strict mode per cycle-1 plan) |
| Android content | **none** — `Library/com.unity.addressables` has Linux dirs only; sole `addressables_content_state.bin` is under `AddressableAssetsData/Linux/` |
| q12-fix patch (`studio-prep/perf-cycle1/q10q12/patch/q12-addressables-westcells.patch`) | **`git apply --check` clean (exit 0)** against current tree — zero drift since cycle 1 |
| Patch features live? | `BatchGenerateAllAndBuild` absent, `PackSeparately` absent, `WorldWestShared` absent in `Assets/Editor/AddressablesWestCells.cs` — patch still unapplied, as intended |

Conclusion: the cycle-1 remaining-12 plan
(`q10q12/02-Q12-remaining-12-cells-plan.md`) is still executable verbatim
after Q-0 stamp + queue fixes. Nothing to re-derive statically; the
blockers are licence/editor (generate-16, Analyze) and device, not drift.

## 2. Resources eviction list, ranked (static reference count)

`Assets/Resources` = **149,160,793 B (142.25 MiB)**, unchanged vs cycle 6 —
ships whether loaded or not; residency (Q-11) cannot be enforced until
production sheets exit. Ranked by bytes; reference counts are static C#
mentions (a floor, not proof of runtime reachability — dynamic
`Resources.Load("Production256/" + sheet)` paths undercount):

| Rank | Top dir | MiB | Files | C# mentions | `Resources.Load` literal-prefix | Eviction route |
|---|---|---|---|---|---|---|
| 1 | `Production256` | 93.04 | 2,202 | 39 | 6 | Residency groups (Q-11) + `WorldWestShared`/cell groups; biggest win, needs sheet split ≤2048 first |
| 2 | `Production` | 41.19 | 1,074 | 38 | 15 | Same; audio/UI subsets may stay boot-only if proven small — measure per subdir at integration |
| 3 | `CityWorld256` | 5.25 | 34 | 4 | 0 | No literal-prefix load found — audit dynamic paths first; likely cleanest early eviction candidate |
| 4 | `Ch1Next256` | 2.76 | 38 | 15 | 0 | Same audit; chapter-gated content is a natural Addressables group |
| 5 | `Dialogue` | 0.014 | 2 | 2 | 1 | Boot-only, keep in Resources |

Order of work at integration: audit ranks 3–4 dynamic references first
(cheap, proves the eviction mechanism), then rank 1–2 with Q-11 sheet
splitting. Never evict by deleting — move to a group, keep GUIDs/addresses
stable, re-run Analyze duplicated-deps = 0.

## 3. Per-cell cap re-derivation worksheet (ready for first Android listing)

Old cap ≤1.25/0.75 MiB (3.97 MiB PackTogether ÷ 4) stays **retired as a
gate** (QC1). Worksheet for the first PackSeparately Android build:

1. Input listing JSON: 16 cell bundles (addresses exactly `west/cell/x,y`,
   x,y ∈ [-2,1]), shared bundle(s), builtin bundle, `catalog_bytes`.
2. Run `studio-prep/perf-cycle1/q10q12/tools/cap_rederive.py` — re-verified
   this cycle: mutation suite **17/17 as specified** (refuses PackTogether,
   non-Android, ≠16, bool/float sizes, catalog >128 KiB hard).
3. Record per-cell bytes, median, p90, max, total, catalog bytes in the run
   report. Proposal = max×1.25 hard / p90×1.25 target, rounded up to
   0.05 MiB; coordinator adopts/amends **with numbers shown** — no silent
   adoption, no later raise without a density change on record.
4. Catalog cap unchanged: ≤128 KiB hard / 64 KiB target at 16 cells.
5. Re-derive at production density after Resources exit; greybox cap never
   gates production. Bundle size ≠ residency (Q-11 caps separate).

## NOT RUN (never PASS)
Generate-16, PackSeparately switch, Analyze, Android content build,
editor Use-Existing-Build proof, seam sweep, POCO streaming/thermal —
all licence/device-gated, unchanged by this re-audit.
