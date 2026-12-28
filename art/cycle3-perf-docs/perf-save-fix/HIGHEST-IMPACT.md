# Highest-impact perf/save fix pack — integrator index (Cycle 3)

One pack, four slices, all prep in `~/workspace/studio-prep/cycle3-perf/`
(live tree untouched). Ranked by gate impact: Q-12 unblocks streaming
proof, Q-10/Q-11 unblock residency lock, Q-14 unblocks seeding.
Independent QC owed on every slice (maker ≠ checker).
**NOT RUN never PASS; no ticket closes on this pack.**

## 1. Q-12 Addressables (FAIL 4/16 → fix ready to integrate)
- Root cause: proof-subset hardcoded (4/16), PackTogether untouched
  default, Linux-only content build. Not a bundling bug.
- Fix: `q12-fix/patch/q12-addressables-westcells-d1d2.patch`
  (PackSeparately + `UseDefaultSchemaSettings=false` hardening +
  assignment-level static audit closing QC Q12-D1/D2).
- Rerun by lead: static-audit test **22/22**.
- Still NOT RUN: Android bundle/catalog/content-state, Analyze
  duplicates, POCO seam streaming, editor execution (licence BLOCKED).
  Integrate → generate 16 → Android build → device proof (APK go).

## 2. Q-10 ASTC telegraph registration (CONDITIONAL prep)
- `q10q11-fix/q10/`: 5th sheet `telegraph-boss` registered
  (1536×192, SHA `6e9f8e93…`), gate 23 rows, meta-patches raise
  Android maxTextureSize 2048→4096 on copies for 3072-wide sheets.
- Rerun: gate mutation tests **66/66**, registry↔live match 5/5.
- Still NOT RUN: Unity-encoder q50 rows, visual QC, POCO.
  ASTC adoption = Neonyne gate, NOT locked.

## 3. Q-11 residency (CONDITIONAL prep, 149.1 FAIL stands)
- `q10q11-fix/q11/`: FX ASTC6 reserve corrected 0.3021→**0.3027 MiB**;
  planned enemies 21.9532≤26, boss+FX 12.0547≤13.
- Rerun: mutations **8/8**, reserve test **5/5**.
- Still NOT RUN: Unity atlas prototype (NPOT last page is hard
  requirement; POT pages → boss 16.0>13 FAIL), device PSS, emitter.

## 4. Q-14 save D4 (44-case candidate, seeding blocked on decision)
- `q14-fix/`: sanctuary-ID evidence + `SanctuaryIdPolicy` patch
  (preserve unknown IDs, fallback chain, never alias millow_shrine,
  never soft-lock) + 5 D4 fixtures (candidate corpusVersion 3,
  manifest unchanged).
- Rerun: validator test **16/16**.
- Decision owed: implement #13 (deregister banner) or reverse it,
  recorded at seeding with corpusVersion bump. Seeding/C#/device
  NOT RUN.

## Integration order for coordinator
Q-12 patch → Q-10 registry/gate + trial-import meta → Q-11 quote
0.3027 → Q-14 policy + D4 decision → frozen Q-1 rerun → Docs Space.
Each step: independent QC, then integrate; breach = cut/amendment
proposal, never silent cap raise.
