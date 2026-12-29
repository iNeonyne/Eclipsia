# Cleanup list 2026-12-29 — audit only, nothing deleted

Scope: old hourly/evidence archive candidates, duplicate GLB variants (keep rule), stale CURRENT trim plan, duplicate truth block single-source plan. Banned-tools deletion is a separate already-approved lane, not done here.

## Evidence / hourly
- `studio/evidence/`: 2.0 GiB, 40,182 files, 169 top dirs. By mtime: 2026-12-28 1.6 GiB/25,142 files; 2026-12-29 481 MiB/15,040 files.
- No hourly-card files found in studio (0 hourly-named files); hourly cron definition is 1.3 KiB in goal workspace. Hourly cards live in chat/widgets, not files — nothing to archive there.
- Biggest categories: elyra-* cycles 45 dirs/37,383 files/1.1 GiB; apk-cycle3 251.6 MiB (incl. 247.9 MiB debug APK) + d13-apply-cycle9 140.4 MiB (139.2 MiB APK); ef9 look 126.2 MiB; cast 128.5 MiB; residency 82.6 MiB; unity-plugins cache 110.9 MiB (active lane, keep).
- By type approx: PNG 1.47 GiB, APK 387 MiB, TGZ 110 MiB, GIF 31 MiB, LOG 30 MiB.
Options (user choice, none executed):
1. Recommended: archive elyra cycle PNG sets + old debug APKs to compressed archive outside repo / GitHub release asset, keep README/contact sheets/logs in repo. Frees ~1.3-1.5 GiB, proof history preserved.
2. Keep latest cycle per topic only in repo, archive rest. Frees most, more sorting work, risk losing comparison history.
3. Do nothing until Unity proof verdict. Zero risk, tree stays heavy, dirty-tree checkpoint harder.
Never: blind delete evidence; it is proof history for Gate/QC claims.

## GLB duplicates / variants — keep rule
- game: 596 GLB/47.2 MiB. art: 510 GLB/375.4 MiB.
- Exact hash duplicates across game+art: 75 groups, 185 files, only 6.0 MiB redundant if one copy kept. Mostly M2 props copied game/assets/models/m2_ch1 + art/m2-ch1-meshes-35 + art/m2-ch1-rest24 (intentional provenance), and registry variants with identical mesh/different name (rose vs teal lantern etc. — variant rule: keep).
- Same-stem names: 332 stems/717 files — these are variants/versions (old vs M2, hair v1/v2/v3), keep per user rule "old different = variant".
Options: (1) do nothing, 6 MiB not worth risk; (2) later, after Unity proof, deduplicate exact copies in art staging only with manifest + hash proof, never game runtime, never variants. Recommendation: option 1 now.

## CURRENT.md trim plan
- 844 lines/61.9 KiB, title says "1 page, overwritten each cycle" but contains stacked truth blocks (lines 1-99) + cycle history 1-20 (lines 100-799) + current build/next/gates (800-844).
Plan (not executed): trim to ~120 lines: Unity truth pointer, headline Gate/tokens/lanes, next ranked, gates needing user. Move cycle history verbatim to `studio/history/CURRENT-2026-12-28-29.md` with date header. Keep evidence links. Validator + finder check after. Risk: low if verbatim move; do in a docs lane with independent QC.

## Duplicate truth block single-source plan
- Exact "UNITY WORKFLOW TRUTH 2026-12-29" block copied in 9 files: AGENTS, CURRENT, OPERATING-CONTRACT, TWO-MUSE-CLAIM-BOARD, 03-ROADMAP, GATE-MAP, STATUS, studio README, BOUNDARIES (+ short variant in ROUTER). Consistent now, drift risk on next edit.
Plan (not executed): single source = `studio/CURRENT.md` top block (or new `studio/TRUTH.md`); other 8 files replace block with 2-line pointer "Truth: studio/CURRENT.md §Unity truth 2026-12-29 — read before acting" + file-specific rule only. ROUTER keeps short routing variant (generated, regen-safe). Update validator to check pointer exists + no stale copies. Risk: agents reading one file may miss truth — mitigate pointer wording "must read", keep AGENTS full copy (entry point). Recommendation: AGENTS + CURRENT full, other 7 pointer.

## Verdict
Nothing deleted in this lane. Chapter 1 NOT READY, Gate 1A 0/18. Decisions owed: evidence archive option, CURRENT trim go/no, truth single-source go/no.
