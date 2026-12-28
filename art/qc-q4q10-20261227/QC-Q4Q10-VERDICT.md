# INDEPENDENT QC — Q-4 cast + Q-10 perf jointly (residency)
Date: 2026-12-27 · Checker ≠ makers · Live project read-only, NOT edited
Skills: eclipsia-autonomous-studio, eclipsia_game_dev (+performance-and-packages), unity_android_game_builds, game_making_workflow
Evidence: `audit.py` + `audit-output.txt` + `production256-audit.json` + `elyra-astc-zoom-qc.jpg` in this folder. Contact/zoom sheets are not in-game screenshots.

## Verdicts (split / ASTC / budget readiness)
| Item | Verdict |
|---|---|
| Q-4 measured audit + rubric + Tomas plan | **PASS** (numbers verified; 2 minor understates below) |
| Q-10 ASTC trial numbers | **PASS** (recomputed exact, all 15 rows) |
| Q-10 zoom-contact evidence | **FAIL** — `elyra-zoom-contact.jpg` is blank uniform grey (mean 239.95); replaced with own zoom here |
| Blind 3072 untrimmed split rollout (Q-4 §3 as written) | **FAIL jointly** — busts Q-10 budget by 2.4× in encounter (below) |
| Trimmed co-use atlas ≤2048 pages, ASTC 4×4 cast | **CONDITIONAL PASS** — only joint path that fits; prototype + device owed |
| ASTC 4×4 hero/cast/enemy/boss/UI/telegraph | **CONDITIONAL PASS** (visual+metrics), **NOT LOCKED** — overturns skill pixel-uncompressed rule = Neonyne/skill-amendment gate + Unity-encoder + POCO owed |
| ASTC 6×6 cast | **FAIL** (alpha leak, max-err 171–239). 6×6 ground/props/soft-VFX: conditional pass |
| ASTC 8×8 pixel/alpha pages | **FAIL / reject** — agree Q-10 |
| Q-11 budget 128 hard / 96 target MiB | **NOT READY TO LOCK** — arithmetic sound, per-class allocations wrong vs cast reality, PSS/device NOT RUN |
| Cast final promotion | **FAIL / 0 final** — all candidate; Tomas/Vey density fail; Elyra scale/style exception undecided |
| Gate 1A-Production | **NOT PASS** (device, playtest, unload, Addressables all NOT RUN) |

## Verified numbers
- Metas (live tree, today): ASTC6/max2048 =1,158 ✓; ASTC4/max2048 =351 ✓; ASTC4/max3072 =22 ✓. Total PNGs 1,997 / 3,112.7 MiB RGBA vs Q-10's 1,998 / 3,120.8; no-override 466 vs 462 — minor drift (tree moving under parallel agents), conclusions unchanged.
- `Resources/Production256`: 38 sheets, 2,028.4 MiB RGBA, **149.1 MiB effective Android ASTC, 19/38 downscaled** — exact ✓. Elyra 3072×6144→1536×3072 =4.50 MiB ✓ (~128 eff. PPU); Nia source 5.25, split parts 9+9+4.5=22.5 ✓; enemy/boss/FX 6.75 capped ✓.
- Code: only Nia `Split=true`; `CharacterFxFrame` never passes split ✓ (bug); `ElyraSprite.TryBuildFrames` not split-aware ✓; `DontUnloadUnusedAsset` pins every touched texture+sprite in both paths ✓; self-test asserts 512×768@256 for Nia only ✓. WestCells = 4 scene files ✓, `MaxResidentBuiltCells=13` ✓.
- Q-4 cast arithmetic: 288 MiB cast +189 FX =477 ✓ **but split-with-padding =481.5** (NPC parts 22.5 vs sheet 21.0 ×3; Q-4 §4 understates all-resident by 4.5, capped ~119 vs true 120.4). Resident-now split 103.5 ✓. Opaque % recomputed: Elyra 9.9, Nia 8.6, Maren 13.5, Alba 10.7, shards 0.5 ✓.
- ASTC recompute from decoded PNGs: PSNR/MAE/max-err/exact-%/alpha-leak match `results.json` on **all 15 rows** ✓. Own 2× zoom: 4×4 indistinguishable from source, 6×6 slight softening, 8×8 visible degradation. Note 4×4 exact-opaque is only 13.3% (Elyra) / 6.7% (Nia) — pixel-exactness is lost even where eye can't tell; that is the skill-rule conflict, not a visual fail.

## The joint residency conflict (core finding)
Q-4 and Q-10 are each internally sound and **mutually incompatible as written**:
- Q-10 budget: 18×2048eq pages ASTC4 =72 MiB textures +32 RT +16 transient =120 ≤128 hard. Hero allocation =3 pages/12 MiB.
- Q-4 split-as-is: Elyra+shards alone =36 MiB (9 pages-eq, 3× hero alloc). Resident-now cast (Elyra+shards+Nia+Maren+Alba parts) =**103.5 MiB > 72 texture subtotal**; +RT/transient =151.5 >128 hard — before any enemy, world, or UI. +3 enemy families & their FX (162) =265.5 cast, **313.5 total =2.4× hard cap**. Q-4's own per-encounter cap (108–162 transient) already exceeds Q-10's whole texture budget.
- Page size is not the lever: 3072 part =9 MiB granularity (also >skill page ≤2048, >Q-11 per-cell-unique ≤8), 2048 page =4 MiB — same total area either way. **Area is the lever: cells are mostly transparent.**

## Trim + dedupe: the feasible joint path (new measurement, both reports missed scale)
Per-cell alpha-bbox area sum (ASTC4 MiB, lower bound before atlas packing/padding):
Elyra 3.34 (vs 18), shards 1.57 (vs 18), Nia 3.01, Maren 4.61, Alba 3.60 (vs 21–22.5); enemies 3.21–8.60, boss 11.60 (vs 27); FX 1.08–1.25 each (vs 27).
- **FX dedupe: 7 FX sheets are only 3 unique files** (md5: Frontline=Rusher=Swarm; Caster=Shield; Boss=Bruiser) — neither report caught this. Unique FX trimmed ≈3.6 MiB total vs 189 sheet MiB.
- Trimmed resident-now cast ≈**16.1 MiB**; +3 worst families (Bruiser/Shield/Caster) + unique FX ≈**42.6 MiB**; all cast + unique FX ≈70.7 MiB. With +20% packing allowance: ~19 / ~51 / ~85 MiB. That fits inside 72 MiB texture subtotal for resident+encounter, leaving world/UI/VFX headroom only if ASTC6 world pages and Q-10's world/UI allocations (16+12) hold — tight, must be prototyped, not assumed.
- Uncompressed trimmed still busts (resident+encounter ≈171 MiB) — so ASTC4-or-lower-density is unavoidable at 256 PPU; there is no uncompressed path. Neonyne gate must choose: ASTC4 pixel pages (skill amendment) vs accept ~128 PPU (canon change) vs cut cast/animation scope.
- Per-class Q-11 allocations must be rebalanced to trimmed reality (hero 12→~6 suffices; enemies 12→~26 needed for 3 families; boss+FX 8→~13). Total cap can stand; class rows cannot.

## Conditions before integration (integrator ticket, revised)
1. Prototype trimmed co-use atlas for Elyra+shards first (pivot/offset per frame preserved, padding ≥4, no rotation/tight-pack), ≤2048 pages, byte/pixel verify vs source cells; measure real packing waste vs 16.1 lower bound. Only then roll to NPC/enemies; FX = 3 unique sheets, trimmed, shared.
2. Fix unload: remove/replace `DontUnloadUnusedAsset` pinning with explicit residency ledger + eviction; prove unload on zone exit. Move sources+parts out of `Resources/` into Addressables co-use groups (double-ship today: Nia source+parts both in Resources).
3. Extend `Cast256SelfTests` to every key incl. Elyra/shards/FX (rect/PPU/part-canvas); fix `CharacterFxFrame` split/atlas path.
4. ASTC lock owed: Unity-encoder (quality 50) re-measure, in-engine light/dark phone-size captures, POCO residency/FPS — under Neonyne APK go. Skill pixel-exemption amendment recorded if ASTC4 adopted.
5. Tomas/Vey 256 re-author + wiring per Q-4 §6 (born trimmed/atlas, not born sheet); Elyra WorldH 1.375 vs ~1.45 + head-ratio exception = explicit integrator/QC decision, not silent.
6. Q-11 budget: keep 128/96 caps provisional, rebalance class rows, add caps to `PerformanceBudgets` + CI effective-format/size audit; PSS 900/750 stays provisional until device-measured.
NOT RUN by this QC: Unity compile/self-tests, Android import in-engine, playtest, POCO device, packing prototype. NOT RUN ≠ PASS.
