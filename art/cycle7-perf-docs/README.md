# Cycle 7 — Perf/Release/Docs lead pack (2026-12-27)
Skills: eclipsia_game_dev (perf) + unity_android_game_builds + eclipsia-autonomous-studio.
Gate 1A 0 of 2 sub-gates, chapters 0 of 12, Q-1 RED, strictly-final 10.
Licence BLOCKED exit 198 (probe NOT retried). No live edits/publish/APK/push.
Device/Android/POCO NOT RUN ≠ PASS. Maker ≠ QC: independent QC owed by coordinator.
## Headline fixes
1. **STATUS-CARD denominators fixed first** (`docs-space/STATUS-CARD.md`):
   Q-11 planned = enemies 21.9532 MiB vs 26 MiB cap AND boss+FX 12.0547 MiB
   vs 13 MiB cap (Cycle 6 "21.9532/12.0547" dropped both caps, read as a
   fraction); 149.1 MiB labelled as 38-sheet historical denominator vs
   current-tree 640.8477 MiB (1,098 PNG native ASTC4-equiv) / 208.5143 MiB
   (meta formats after downscale), all FAIL vs 80 MiB texture-hard;
   seed 28 = VERSION (26 docs = 22 changed + 3 match + 1 regenerate;
   27 after status card); Resources 149,160,793 B = 142.2508 MiB ≠ 149.1 MiB.
2. **Docs apply payload exact** (`docs-space/apply-payload-cycle7.json`,
   `manifest-cycle7.json`, `APPLY-CYCLE7.md`): fresh rehash, only `roadmap`
   drifted vs Cycle 6 because licence-truth patch is now integrated
   (doc 06 == mirror 97,737 B) — Cycle 6 APPLY step 2 DONE, do not re-apply.
   Sort-order collision flagged (per-tab 0 vs global 26); skills-summary
   title denominator 4→5 flagged. NOT applied (depth-2, no artifact access).
3. **Validator hardened** (`validate_cycle7.py`): parses live sources +
   checks STATUS-CARD headline denominators as claims (required tokens +
   context-aware stale probes); mutation self-test in logs/.
4. **Q-10/Q-11/Q-12 route-around executed** (`perf/Q10-Q11-Q12-ROUTE-AROUND.md`,
   `perf/q10-registry.csv` 1,098 rows, `measurements.json`): encoder registry
   pre-registered, residency bound measured, Q-12 fix patch apply-check
   CLEAN vs live, Resources eviction ranking. Q-12 FAIL 4 of 16 stands;
   Q-10/Q-11 CONDITIONAL prep NOT locked.
## Coordinator integration
Independent QC rerun validator+mutations → apply Docs Space per
APPLY-CYCLE7.md + read-back (27 slugs, seed live+1) → one batched Neonyne
message (licence route + ASTC4 adoption) → on licence-active, one frozen
batched compile/Q-12/Q-10 sequence (route-around doc step 3). No APK go implied.
