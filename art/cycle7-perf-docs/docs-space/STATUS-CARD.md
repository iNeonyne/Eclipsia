# Eclipsia — Status card (2026-12-27, Cycle 7) — slug `status-2026-12-27`, Progress tab
Supersedes Cycle 6 STATUS-CARD. Denominator fixes vs Cycle 6 card (do not reintroduce):
(1) Q-11 planned figures are two separate cap comparisons, NOT a fraction —
Cycle 6 wrote "21.9532/12.0547", which reads as numerator/denominator and drops both caps.
(2) "149.1 MiB all-resident" is a labelled historical denominator, not the current tree.
(3) Docs seed "28" is a seed VERSION, not a doc count. (4) Resources bytes ≠ 149.1 MiB.
- Direction [Confirmed]: OPEN WORLD canon §30 (supersedes §29 linear-with-branches);
  ordered main-quest chain, diegetic soft gating, streaming core system;
  pure 2D isometric pixel art 256 PPU; Unity 6000.3.31f1 + C#; 120 FPS render / 60 Hz sim;
  POCO X6 Pro 5G = test target only; most-mobiles claim POCO-class-only (Q-13 BLOCKED).
- Gate 1A passed 0 of 2 sub-gates (1A-Greybox, 1A-Production); chapters closed 0 of 12;
  Chapter 1 not done/shippable; Q-1 RED; strictly-final 10 HD props;
  everything else candidate/FAIL-final/placeholder/missing. Elyra C hood-off approved identity (candidate, not final).
- Unity headless licence BLOCKED: batchmode exit 198, 0 entitlements, reverified 2026-12-27;
  account reactivation needed. Compile/EditMode/Q-12 editor/Q-10 Unity-encoder BLOCKED. GUI state unverified.
  Roadmap doc 06 + mirror now carry this truth (97,737 B, byte-identical, Cycle 7 verified);
  the one remaining "licence fixed/active" string in doc 06 is inside a "supersedes earlier…" quote.
- Q-10 ASTC CONDITIONAL prep, NOT locked: live Production256 = 1,098 PNGs, 671,977,472 px;
  Android meta formats ASTC 4×4 (id 48) ×34, ASTC 6×6 (id 50) ×1,064, cast sheets NOT ASTC6;
  19 of 1,098 sheets exceed maxTextureSize 3072 (downscale risk, ≈128 effective PPU until split).
  ASTC6-cast FAIL stands; ASTC4 adoption = Neonyne/skill-amendment gate; Unity-encoder + POCO NOT RUN.
- Q-11 residency CONDITIONAL, NOT READY TO LOCK. Planned/packed-sim (synthetic, conditional
  on ASTC4 + NPOT atlas): enemies 21.9532 MiB against a 26 MiB cap; boss+FX 12.0547 MiB
  against a 13 MiB cap (POT-forced boss 16.0 MiB exceeds the 13 MiB cap = FAIL).
  Budgets (doc 06): textures+RT+transient ≤128 MiB hard / 96 target; textures alone ≤80/64.
  All-resident FAIL, three labelled denominators, all exceeding the 80 MiB texture-hard cap:
  (a) historical doc-06 figure 149.1 MiB = Production256 38 sheets recursive, effective ASTC (S4);
  (b) current tree at native dims, ASTC4-equivalent = 640.8477 MiB over 1,098 PNGs;
  (c) current tree at meta formats after maxTextureSize downscale = 208.5143 MiB over 1,098 PNGs.
  Device PSS NOT RUN.
- Q-12 Addressables FAIL: 4 of 16 WestCells entries generated (central 2×2 only);
  m_BundleMode 0 (PackTogether) in both group schemas; fix pack applies cleanly to live tree
  (Cycle 7 `git apply --check` clean) but editor execution BLOCKED (licence);
  Resources/ = 149,160,793 B = 142.2508 MiB on disk (not 149.1 MiB — different quantity);
  Android content build / Analyze / device streaming NOT RUN.
- Q-13 BLOCKED (no Helio G99-class run; device NOT RUN).
  Q-14 CONDITIONAL prep: 44-case corpus v2; headless 38 pass / 4 FAIL pins / 2 NOT RUN of 44;
  D4 sanctuary-ID decision owed; seeding/EditMode/device NOT RUN.
- Device/POCO/thermal/APK NOT RUN ≠ PASS. No APK published/sent; publish/APK-send/spend/canon = Neonyne gates.
- GitHub local-first archive mirror only (871c712); no routine fetch/push/PR.
- This Docs refresh: seed version 28 → 29 (version bump, not a count); 26 docs in seed 28
  = 22 changed + 3 match-seed + 1 regenerate (skills-summary); plus this status card = 27 docs after apply.
