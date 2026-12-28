# Independent QC — cycle13 suite test-pin fix + budget D23 + halo metrics — 2026-12-28

QC wrote no production/test code (only this evidence dir +
`check_halo_metrics.py` QC script). Hashes before/after logs
00/15: suite/residency/halo files identical; a parallel lane
edited `cast_residency_model.py` + both sprite validators +
their tests during the QC full-suite retry (mtimes
13:27-13:38Z) — QC reran those on current hashes (log 16). No git add/commit/push, `workflows/` untouched. HEAD
`6dff073a…`, tree dirty/moving under parallel lanes (porcelain
591 at QC start → 593 full-run start → 599 after; log 00/13/14)
— **not frozen**. Blazium 0.9.149. Maker claims checked:
`suite-cycle13/`, `budget-cycle13/`, `elyra-halo-cycle13/`
READMEs. Halo: metrics/conformance check only — no independent
art-QC gate; Neonyne look verdict remains the art gate.

## Verdict: QC PASS on cycle13 claims as stated

Residency/G6 still **FAIL**, Gate 1A 0/2, Chapter 1 NOT READY,
halo composites D22-non-conforming candidates — all exactly as
makers stated; QC confirms, does not upgrade.

## Reruns (independent, prefix-isolated slots)

| Suite | Result | Log |
|---|---|---|
| test_combat_enemy_lane | PASS 6 tests / 40 asserts, exit 0 | 01 |
| test_gameplay_cycle5_lane | PASS 6 / 601, exit 0 | 02 |
| test_cast_residency_cycle11 | PASS 6 / 29, exit 0 | 03 |
| test_cast_residency_cycle12 | PASS 9 / 51, exit 0 | 04 |
| residency_audit.py | **FAIL 15/20, exit 1** (expected), byte-identical to maker log 03 | 05 |
| residency_audit.py --mutations | MUTATIONS PASS, exit 0 | 06 |
| cast_residency_model.py | PASS 18/18, exit 0, identical to maker log 02 | 07 |
| sprite validator tests game+studio | PASS 20 + 15, exit 0 | 08 |
| validator --master CLI probes | usage errors exit 2, wrong-size exit 1, .tres/.json rejected | 09 |
| halo metrics recompute (88 checks) | PASS, 0 failures | 10 |
| halo validator sampled 7 + all 15 | VERDICT PASS, B feet WARN only | 11 |
| full Autowork attempt 1 (`run_blazium.sh autotest`) | **TIMEOUT 600s, exit 124**, 136 script starts, 0 SCRIPT ERROR, no summary | 13 |
| full Autowork retry (direct, timeout 1200) | **PASS 638 tests / 44,710 asserts / 0 failing, exit 0, 0 SCRIPT ERROR, orphans 60,439** (16m33s) | 14 |
| post-move model + validator tests | PASS 18/18; validator tests now 26+26 OK | 16 |

0 SCRIPT ERROR in every completed targeted run. Targeted counts
match maker logs exactly (cycle12 51 asserts incl. D23 bound
test; qc-cycle12 saw 49 pre-D23).

## Suite test-pin fix — PASS

- Current files are exactly fix.diff's post-images (blob ids
  `01695aa…` / `08172df…`, log 12). Diff removes no assert —
  only relocates `p = boss.attack_params()` after clearing
  Signature; +23 asserts total as claimed (2 + 11 new, rest
  invariant-loop executions).
- Root cause confirmed in production source: phase-3 entry arms
  `signature_pending`; `attack_params()` returns ring/3.8/1.05/
  cd2.6/dmg30/token3/range5.0 while pending/active, normal P3
  circle slam underneath (log 12). Pins match constants exactly;
  original P3 asserts unchanged after clearing pending/active.
- Maker full runs verified from logs: run 1 634 tests / 44,617
  passing / 12 failing; run 2 634 / 44,640 / 0 failing, 0 SCRIPT
  ERROR, orphans 60,439 both. QC targeted reruns green at maker
  counts. QC full rerun attempt 1 hit the runner's 600s cap
  under parallel-lane load (load avg ~15; maker run 2 took
  4m09s) with 0 SCRIPT ERROR and no failing summary before the
  kill — not a suite failure. Retry (log 14, direct Blazium
  timeout 1200, same --aw-dir): **638 tests / 44,710 passing /
  0 failing, exit 0, 0 SCRIPT ERROR**, orphans 60,439
  unchanged. +4 tests / +70 asserts vs maker run 2 = tree moved
  (porcelain 589→599) between maker and QC runs; no failing
  assert in either.

## Budget D23 audit/validator — PASS (residency still FAIL)

- Constants confirmed (log 12): audit/model/planner
  MAX_SAFE=256, TARGET=HARD=256 (target retired, names kept);
  caps unchanged 54/72/37.47; adapter flag default-off, no
  `cast_residency_enabled` in project.godot. LEDGER D23 +
  CURRENT/STATUS/GATE-MAP/roadmap carry D23.
- Audit reproduced identical: **15/20 FAIL**, static worst
  914.23 MiB vs 256 (658.23 over), only flip vs pre-D23 is
  `runtime_bound_lossless_le_hard` (S2 163.47 ≤ 256). Remaining
  FAILs as claimed: worst hard/target (duplicate), 36 pages
  >2048, duplicate waste 48.54 MiB, credit inactive.
- Model reproduced identical 18/18: S1 town 274.47 FAIL,
  combat 358.47 FAIL, boss 184.47 PASS, S2 163.47 PASS
  lossless bound, resident-512-master guard 541.47 FAIL.
  Arithmetic bounds only — no residency proof claimed or found.
- Mutations PASS (lossy/mips/budget each drop to 14/20).
  Observation (non-blocking): budget mutation only lowers the
  local `hard` to 1.0; `worst_resident_le_target` and ASTC
  arithmetic still compare vs TARGET=256, so that mutation
  proves the hard/S2 checks, not every 256 comparison. JSON in
  mutation output still reports 256.
- Validators: both `--master` accept only 512×768 for 256×384
  tiers, geometry thresholds ×2, metrics master/runtime_cell;
  512×768 without `--master` FAILs, 256 cell with `--master`
  FAILs, `--master`+`--size` and boss/small/shard tiers exit 2,
  game validator rejects explicit .tres/JSON exit 2 (studio
  validator has no .tres support: FAIL exit 1). Tests 20+15 green at maker hashes; parallel-lane edits
  during QC raised them to 26+26, rerun green (log 16), model
  still 18/18 with identical D23 numbers. Minor: game validator Elyra identity-colour WARN
  threshold (20px) is not ×2-scaled in master mode — WARN-only,
  no PASS/FAIL effect.
- `validate_studio.py` FAIL 35 (workflows/ navy/blue sync debt)
  not rerun by QC — workflows/ untouched by all three lanes,
  D23 sync owed to Playbook loop as makers stated.

## Halo candidates metrics — PASS (conformance only)

Independent recompute from PNGs (`check_halo_metrics.py`,
88 checks, log 10), all 3 poses × H0–H4:

- Every metrics.json value reproduced exactly: halo px
  A 340/340/333/268/0, B 340/340/334/256/0, C 308/308/301/243/0;
  removed/recoloured, bbox, composite opaque px/colours
  (43/44/45), semi-transparent 0.
- H0 halo == source halo layer pixel-exact; H0 composite ==
  source candidate pixel-exact; every composite ==
  body+crystals12+halo recomposited independently; alpha
  monotonic H0=H1>H2>H3>H4=∅; no halo px added vs H0; new halo
  colours ⊆ placeholder `#050508`/`#4A361C` only.
- Validator: maker sampled 7 reproduced exactly; QC extended
  to all 15 composites — VERDICT PASS, only B feet-centre WARN
  (x155 vs 128, inherited). Validator does not verify crack
  pattern/stage semantics.
- Candidates only: palette pending, D22-non-conforming
  composites (chest core/ear disc/purple scarf), 8-dir art
  NOT RUN, hand-authored final NOT RUN, Neonyne look verdict
  NOT RUN, integration NOT RUN — as maker stated.

## PASS / FAIL / NOT RUN

- Suite test-pin fix: **PASS** (targeted QC + maker full logs +
  QC full rerun 638/44,710/0, log 14).
- Budget D23 code/docs application: **PASS** as stated;
  residency audit **FAIL 15/20**, **G6 FAIL**, Gate 1A 0/2,
  Chapter 1 NOT READY.
- Halo H0–H4 metrics/validator conformance: **PASS**.
- Device VRAM/FPS/thermal/touch, POCO ASTC A/B, flag-on shipped
  behaviour, APK, playthrough/playtest, listening, Neonyne
  look/identity verdicts, frozen-tree rerun: **NOT RUN**.
- Nothing staged/committed/pushed by QC.
