# Compile / in-engine proof prep — ready the moment licence unblocks
Blocker: headless licence exit 198 (see README). Do NOT retry-loop; re-activate/rebind first (account holder), then ONE batched run on frozen tree, no APK:
1. `Unity -batchmode -nographics -quit -createProject /tmp/licence-probe -logFile probe.log` → expect exit 0 (licence proof).
2. Compile: `Unity -batchmode -nographics -quit -projectPath ~/workspace/Eclipsia -logFile compile.log` → 0 errors, record warnings.
3. EditMode tests: `-runTests -testPlatform EditMode -testResults editmode.xml` (Q-14 seeding leg here).
4. Q-12: apply q12-fix patch (PackSeparately+hardening) → generate 16 WestCells → Addressables Analyze → Android content build (content only, no APK publish) → per-cell listing re-derives cap.
5. Q-10: Unity-encoder ASTC q50 sRGB re-measure on registry sheets; Q-11: measured manifest replaces synthetic provenance.
6. Device/POCO/thermal/APK: NOT RUN, needs Neonyne APK go. NOT RUN≠PASS at every step.
csc/mcs exist in Editor MonoBleedingEdge (compile-only checks possible without licence; not in-engine proof).
