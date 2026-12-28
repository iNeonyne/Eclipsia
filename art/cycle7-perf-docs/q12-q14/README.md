# Cycle 7 — PERF maker B: Q12 + Q13 + Q14 (2026-12-27)

Skills: unity_android_game_builds + eclipsia_game_dev (perf). Read:
cycle6-perf-docs (README/Q10-14-NEXT-UNBLOCKED/measurements), cycle-1
q10q12 + q14-merged packs, doc06 Q-12/Q-13/Q-14 rows.
**prep-only. No live edits/device/publish/APK/push. Device NOT RUN ≠ PASS.
Gate 1A 0/2, strictly-final 10 — nothing upgraded.**

## Truth (fresh-measured, source-parsed)
- **Q-12 Addressables FAIL 4/16**: WestCells 4 entries (central 2×2),
  both schemas `m_BundleMode 0` PackTogether/LZ4, Addressables 2.7.4,
  4 scenes 2,869,054 B, Android content absent (Linux only),
  Resources 149,160,793 B unchanged. q12-fix patch still applies clean
  (`git apply --check` exit 0), features absent live — zero drift.
- **Q-13 BLOCKED**: Helio G99-class floor decided in doc06, device
  NOT RUN, 0 unqualified most-mobiles claims in handoff docs.
  POCO-class only.
- **Q-14 CONDITIONAL prep**: corpus 44, corpusVersion 2, candidate/NOT
  gate evidence, seededFrom null, manifest sha `8f207365…`;
  `sanctuary_banner_road` live in 3 non-test files (D4 owed vs decision
  #13 demote-to-shrine), `millow_shrine` test-only (0 non-test).

## Deliverables
1. `Q12-STATIC-REAUDIT.md` — drift check, Resources eviction list ranked
   by bytes+static refs (Production256 93.04 MiB first), per-cell cap
   re-derivation worksheet (cap tool re-verified 17/17).
2. `Q13-BLOCKED-ROUTE.md` — wording audit + ready-to-run lower-tier
   route script; owner input = device availability only.
3. `Q14-D4-DECISION-BRIEF.md` — implement #13 (recommended, already
   decided; exact touch list incl. GreyboxBootstrap auto-registration)
   vs formally reverse; corpusVersion 2→3 bump plan; D1/D2/D3 prep.
4. `measure_cycle7.py` + `measurements.json`; `validate_cycle7.py`
   source-parsing, `--mutations` red-capable; copy in `qc/` for
   independent QC (maker ≠ checker).

## Integration
Independent QC rerun → coordinator: D4 option A at seeding (licence
unblock first), Q-12 patch after Q-0 + queue fixes, Q-13 only when a
G99-class device exists. Until then all three verdicts stand as above.
