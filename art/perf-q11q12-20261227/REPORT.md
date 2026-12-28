# Eclipsia Q-11/Q-12 — Residency budget + Addressables Android proof plan (2026-12-27)

Maker pack. Skills: eclipsia-autonomous-studio, eclipsia_game_dev (`performance-and-packages.md`), unity_android_game_builds, game_making_workflow. Input: `q10-perf-20261227/REPORT.md` + `budget.json`.
Scope honoured: **read-only inspection of `~/workspace/Eclipsia`; writes only in this folder; no live edits, no APK, nothing published.** Unity was not invoked (it mutates `Library/`).
Verdicts: **Q-11 budget DERIVED + validator RUN (device NOT RUN) · Q-12 static audit RUN, current state FAIL 4/16 (Android content build + device NOT RUN).** NOT RUN ≠ PASS. Gate 1A-Production does not pass on this pack. Independent QC still owed (maker ≠ checker).

## 0. Corrections to Q-10 (measured today, read-only)

1. **Linux WestCells bundle is 4,167,799 B (3.97 MiB) for 4 cells, not 592 KB** (`Library/com.unity.addressables/aa/Linux/StandaloneLinux64/westcells_scenes_all_*.bundle`, 2026-12-26; builtin bundle 160,750 B; catalog.bin 2,674 B). That is **0.99 MiB/cell average including dependencies**, and the bundle is larger than the 2,869,054 B of scene YAML it packs — dependencies are inside it. Q-10's "≤250 KB/cell greybox" target is already breached ~4× and is **retired**; re-baselined caps in §2.
2. **WestCells schema is PackTogether (BundleMode 0) + LZ4 (Compression 1)**, not Pack Separately. One bundle for all cells means per-cell unload frees scene objects but the bundle (and any textures only it references) stays resident until the last cell unloads — residency granularity does not exist yet. PackSeparately is a required change, not a plan nicety.
3. Everything else in Q-10 stands: 4/16 cells addressable (`west/cell/0,0 -1,-1 -1,0 0,-1`, label `west-cells`), Addressables 2.7.4, remote catalog off (correct, local-first), `m_BuildAddressablesWithPlayerBuild: 0`, content-state only for Linux, **no Android Addressables output on disk**, `Assets/Resources` = 143,504,799 source bytes (Production256 93.6 MB, Production 41.7 MB, CityWorld256 5.4 MB, Ch1Next256 2.8 MB) shipping whether loaded or not.

## 1. Q-11 numeric residency budget (per class)

Page arithmetic (2048²): RGBA32 16.00 MiB · ASTC4 4.00 · ASTC6 1.78 · ASTC8 1.00. ASTC policy per Q-10 proposal (4×4 identity/UI/telegraph, 6×6 world/props/soft-VFX, 8×8 rejected for pixel/alpha pages) — still pending independent QC + device, not locked here.

**Totals (hard = gate FAIL on breach, fix by residency/cuts, never silent raise): resident textures ≤80 MiB hard / 64 target; render targets ≤32/24; transient load overlap ≤16/8; sum ≤128/96. Resident pages ≤18 2048-eq. PSS ≤900/750 MiB provisional (allowance breakdown in `residency-budget.json`, sum at hard caps 748 — every allowance must hold; device meminfo pairs required, Q-13 lower-tier may force down).**

| Class | Group (proposed) | Format | Pages | Target | Hard | Residency rule |
|---|---|---|---:|---:|---:|---|
| Hero body+shards/forms | Hero | ASTC4 | 3 | 10 | 12 | always in gameplay; form pages swap |
| Enemies (region encounter) | EnemiesWest | ASTC4 | 3 | 10 | 12 | encounter co-use only (≤6 live), evict at encounter/sanctuary boundary |
| Boss + boss VFX | BossWest | ASTC4 | 2 | 6 | 8 | boss arena only; enemy overlap only inside swap transient |
| World shared region | WorldWestShared | ASTC6 | 4 | 6 | 8 | one copy; cells reference, never duplicate per bundle |
| **Cell-unique pool (aggregate)** | WestCells | ASTC6 pref. | — | **8** | **12** | **binding cap across all resident cells; active ring only** |
| Combat VFX + telegraphs | CombatVfx | ASTC4/6 | 2 | 6 | 8 | telegraphs never shed |
| UI/HUD/portraits | UiCore | ASTC4 | 3 | 10 | 12 | portraits one page, swap per speaker |
| Landmark proxies | WorldWestShared | ASTC6 | 1 | 2 | 4 | first shed on low memory |
| Misc fonts/icons | UiCore | ASTC4/tiny RGBA | 1 | 2 | 4 | RGBA32 whitelist only |
| **Sum of class caps** | | | | **60** | **80** | target sum 60 ≤ 64 leaves 4 MiB headroom |

Per-cell (the Q-10 gap this closes — a per-cell cap alone is unenforceable: 13 cells × 8 MiB = 104 MiB):
- Single cell unique texture **≤8 MiB hard / 4 target**; **aggregate pool ≤12/8** ⇒ active-ring average **≤1.33/0.89 MiB per cell**. A cell at 8 MiB eats ⅔ of the whole pool — that is a settlement/boss cell, and neighbours must then be near-zero.
- **Hysteresis (resident-inactive) cells: 0 unique texture.** Scene nodes + shared references only; unique textures release on deactivate, reload on re-activate inside the transient allowance. Without this rule the 13-cell residency and the texture cap contradict each other.
- Props ≤48/cell, ground renderers ≤2/cell (existing `PerformanceBudgets`), active cells ≤9, resident built ≤13, ≤2 loads in flight, load+activate p95 ≤500 ms target / 1,500 assumed worst, activation toggle ≤1.0 ms, streaming slice ≤0.5 ms/frame, pop-in 0, fallback activations 0 at full-16, seam-sweep memory return to baseline ±32 MiB after eviction + `UnloadUnusedAssets` at sanctuary/loading boundary only.
- Current state vs budget: all-`Production256`-resident = 149.1 MiB effective ASTC (Q-10, already downscaled) → **FAIL** vs 80 textures / 128 total. Sheet-per-character residency cannot meet this; co-use page splitting + encounter loading + moving sheets out of `Resources/` are prerequisites, not optimisations.

Validator-enforceable thresholds V01–V12 are in `residency-budget.json` (metric, warn, fail, stage, current verdict). `residency_validator.py` enforces the manifest subset today: current-state manifest → **FAIL (exit 1, 7 breaches + 4 NOT RUN)**; synthetic target manifest → PASS (proves the pass path only, not measured). Missing manifest fields report NOT RUN, never PASS. Integrator ticket: emit the manifest from the Addressables Analyze/build report + a QA-build residency trace so V05/V06 stop being hand-fed.

## 2. West streaming seam sweep — model results (RUN, headless model)

`seam_sweep_model.py` mirrors the shipped rules read from source (`StreamingConfig`: 32 u cells, LoadRadius 1, UnloadRadius 2, Predict 2.0 s × cap 8.32 u/s = 16.64 u reach, MinResidency 5 s; loader: ≤2 concurrent, resident cap 13; run 5.2 u/s, dash 3.6 u/0.32 s + 0.55 s cooldown, camera half-width 13.02 u). Grid modelled 4×4 (offset-invariant). Latency scenarios 0.5 s / 1.5 s. Pop-in proxy = camera-rect cell not yet Active. Full output: `seam-sweep-results.json`.

Analytic lead: a new far column becomes desired at seam crossing and visible 18.98 u later ⇒ **3.65 s at run, 2.56 s dash-chaining (avg 7.43 u/s)** — both > 1.5 s assumed-worst latency, margin ≥1.06 s *if the load starts immediately and is not queued behind others*. The queue is where it breaks:

| Route | Latency | Max resident | Loads/reloads | Max queue | Pop-in after warm-up |
|---|---:|---:|---:|---:|---:|
| S1 cardinal E-W / N-S | 0.5 s | 12 | 12 / 0 | 6 | 0 s |
| S1 cardinal E-W | 1.5 s | 12 | 12 / 0 | 6 | **0.98 s** |
| S3 dash chain E-W | 1.5 s | 12 | 12 / 0 | 6 | **1.03 s** |
| S2 diagonal NW-SE | 0.5 / 1.5 s | **13 (cap)** | 13 / 0 | 5 | 0 s |
| S2 diagonal SW-NE | 0.5 s | **13 (cap)** | 14 / 0 | 5 | **2.17 s** |
| S2 diagonal SW-NE | 1.5 s | **13 (cap)** | 14 / 0 | 5 | **3.17 s** |
| S4 border pacing 60 s | 0.5 / 1.5 s | 12 | 12 / 0 | 9 | 0 s post-warm-up; ViewReady 2.05 / 6.07 s cold |
| S6 fast travel cold (centre) | 0.5 / 1.5 s | 9 | 9 / 0 | 9 | ViewReady 0.52 / 1.52 s |

Findings (model hypotheses — engine/device must confirm, NOT RUN there):
1. **Diagonal traversal saturates the 13-cell cap** and desired loads wait on hysteresis eviction (evict only beyond UnloadRadius 2 + 5 s min-residency). In a 4×4 region the far corner is barely evictable. Fix to ticket: **cap-pressure eviction** — when a desired load is blocked by the cap, evict the farthest inactive hysteresis cell immediately (delta-flush permitting), instead of queueing the desired cell behind it.
2. **Load priority is Chebyshev-distance + coordinate order, not camera visibility.** Crossing a seam requests 3 cells; the one the camera needs can be third in a 2-wide queue ⇒ 2× latency before it starts (S1/S3 pop-in at 1.5 s; S4 cold ViewReady 2.05 s at 0.5 s latency because 8 ring cells sort ahead of the visible neighbour). Fix: **ViewReady/camera-rect cells priority 0**, current cell next, then ring nearest-first.
3. Border pacing does **not** thrash (0 reloads/60 s — hysteresis + min-residency work in model). Fast travel to a cell centre is fine (camera rect = 1 cell); a sanctuary near a seam/corner makes ViewReady wait on up to 4 cells through the same queue — pin/preload sanctuary cells.
4. Model limits, stated plainly: scene deserialization (~1,100 nodes/cell claimed in Q-10), activation toggle, bundle IO, GPU upload, GC and frame cost are **not modelled**. S5 settlement+combat and S7 death/respawn from Q-10 §4 remain device/engine routes, NOT RUN.

## 3. Q-12 Addressables — current state (static audit RUN) + Android proof plan

`addressables_audit.py` → `addressables-audit.json` (read-only YAML/output parsing; enum maps noted in the script, verify against package 2.7.4 before gating):

| Check | Verdict | Evidence |
|---|---|---|
| WestCells entries 16/16 | **FAIL** | 4/16: `west/cell/0,0 -1,-1 -1,0 0,-1` |
| Cell scene files 16/16 | **FAIL** | 4 files, 2,869,054 B YAML total |
| PackSeparately | **FAIL** | PackTogether (single 3.97 MiB Linux bundle) |
| LZ4 compression | PASS | Compression=1 |
| Remote catalog off | PASS | `m_BuildRemoteCatalog: 0` |
| Default Local Group empty | PASS | 0 entries |
| Resources near-empty | **FAIL** | 143,504,799 source bytes |
| Android bundle present | **NOT RUN** | no Android output on disk |
| Android content-state | **NOT RUN** | Linux only (1,793 B) |
| Duplicated dependencies (Analyze) | **NOT RUN** | needs editor |
| Bundle-from-player load (POCO) | **NOT RUN** | prior proof was editor FastMode 283/11 ms (Q-10) |

Bundle caps (re-baselined): per-cell scene bundle **≤1.25 MiB hard / 0.75 target at greybox density** (measured 0.99 avg incl. deps — warn today), shared-dependency bundle counted once, catalog **≤128 KiB hard / 64 target** at 16 cells (2,674 B at 4). Re-baseline both at production density after the Analyze duplicate check; a production cell bundle that grows because it duplicated a shared atlas is a FAIL regardless of size.

Proof plan (each step gated, disjoint ownership, integrator merges; steps 1–5 editor/headless in a worktree — they mutate the project, so not run here):
1. **Generate all 16** via existing menu `Eclipsia/Addressables/Generate West Cell Scenes (All 16)` (`AddressablesWestCells.GenerateAll`; note: no batchmode entry for all-16 exists — integrator adds `BatchGenerateAllAndBuild` mirroring `BatchGenerateProofSubsetAndBuild`, exit-code honest). Acceptance: 16/16 addresses resolve, visuals-only scenes, collision stays global, fallback then fires only on genuine failure with a logged warning (0 silent).
2. **Schema change**: WestCells → PackSeparately, LZ4 kept; shared atlases into `WorldWestShared` (static, PackTogether) so cells reference one copy. Run **Addressables Analyze**: duplicated-dependencies = 0 duplicated textures (V03). Record per-cell bundle + catalog sizes vs caps above.
3. **Move production sheets out of `Resources/`** into the §1 groups (Hero/EnemiesWest/BossWest/WorldWestShared/CombatVfx/UiCore), split >2048 sheets into ≤2048 co-use pages at authored 256 PPU, Android max-size ≥ page size (kills the silent downscale, V07). `Resources/` boot-only. This is the step that makes residency enforceable.
4. **Android-target content build** (switch active build target to Android first — content builds follow the active target; the Linux outputs on disk prove nothing about Android/ASTC). Archive `addressables_content_state.bin` tagged version/versionCode. Verify catalog + all 16 bundles present, sizes recorded, no remote dependency. Headless check that *can* run read-only afterwards: re-run `addressables_audit.py` (expect entries/scenes/pack-mode PASS, Android bundle present) + `residency_validator.py` on the build-report manifest.
5. **Editor bundle-load proof**: existing `BatchVerifyRuntimeLoad` (Use Existing Build playmode script, catalog label check, load/activate/unload `west/cell/-1,-1`) extended to all 16 + handle-ledger balance = 0 after eviction (V11) + stable-ID delta survival across unload/reload/fast-travel through the real Addressables path. Editor proof never substitutes for device.
6. **Device proof (POCO X6 Pro 5G) — only with Neonyne's explicit APK go**: Q-10 §5 checklist unchanged (cold start, S1–S7 seam sweep with frame split, 15–20 min thermal soak, residency/PSS trace vs §1 caps, low-memory shed order, background/resume, ASTC visual QC, artefact/signer/content-state verification). Until then POCO FPS/thermal/residency/streaming = **NOT RUN** and most-mobiles remains UNVERIFIABLE (Q-13).

Risks carried: activation hitch from scene deserialization unmeasured (budget ≤1.0 ms toggle); cap-pressure + queue-priority defects from §2 must land before device sweep or the sweep measures known-broken queueing; bundle duplication silently doubling texture residency (Analyze gate V03); `m_BuildAddressablesWithPlayerBuild: 0` means a player build can ship stale/missing content unless the build pipeline builds content first and fails closed — integrator to confirm `AndroidBuild.cs` ordering.

## Files in this pack
- `REPORT.md` (this file) · `residency-budget.json` (per-class/per-cell caps + V01–V12 thresholds)
- `addressables_audit.py` + `addressables-audit.json` (static audit, RUN)
- `seam_sweep_model.py` + `seam-sweep-results.json` (seam model, RUN)
- `residency_validator.py` + `manifest-current-state.json` (FAIL, exit 1) + `manifest-target-example.json` (synthetic PASS path)
