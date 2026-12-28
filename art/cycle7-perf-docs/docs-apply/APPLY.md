# Docs Space refresh — exact apply pack (Cycle 7, NOT applied)

Status: **NOT APPLIED.** This depth-2 maker verified artifact access is blocked:
the artifact namespace exposes only `artifact.restore` (no status/edit/invoke),
so the coordinator/parent must apply this pack with full artifact tools and
read back. Do not report the Space refreshed until that read-back exists.

## Snapshot (2026-12-27, manifest-cycle7.json, fresh rehash of live sources)
26 docs vs seed 28: **22 changed, 3 match-seed, 1 regenerate** (skills-summary).
Match-seed: chapter-outlines, dialogue-ch1, mechanics-proposal.
Only drift vs the Cycle 6 pack: `roadmap` — the licence-truth patch is already
integrated live (doc06 97,737 B, sha256
34b1e865d0bb9591fc2c854776f40d4cb1e257ae0cc53bd42f20400c5d37cbed;
doc06 = `~/workspace/ruinlight-design/roadmap.md` mirror, byte-identical,
verified this cycle). Cycle 6 manifest's roadmap entry (97,462 B) is stale;
use manifest-cycle7.json. File-backed total: 1,259,358 B (25 docs).

## Order of operations (coordinator, exact)
1. **Decide D-1 first** (SPEAKING-LEDGER-D1-PROPOSAL.md): doc06 speaking-cast
   row contradicts canon §31.2. Recommended: apply the proposal to doc06,
   re-mirror roadmap.md byte-identical, re-hash `roadmap` in the manifest,
   THEN embed. If D-1 is deferred, embed roadmap verbatim anyway but flag the
   known §31.2 contradiction in the digest — do not silently publish it as truth.
2. Re-hash all 25 file-backed sourcePaths in manifest-cycle7.json at apply
   time (parallel cycles editing). If any hash differs from cycle7Sha256,
   embed the then-current file verbatim (never summaries) and record the slug.
3. Regenerate skills-summary from `~/workspace/custom-skills/*/SKILL.md` +
   `skill.yaml` (5 skills: eclipsia-autonomous-studio, eclipsia_game_dev,
   game_making_workflow, level_design, unity_android_game_builds).
4. Regenerate seed verbatim; SEED_VERSION 28→29 (re-verify current live
   version first; if already ≥29, bump to next); keep slugs/tabs/titles/
   sortOrder from the manifest; keep REMOVED_SLUGS=["rework-proposal"].
5. Add STATUS-CARD.md (this pack, denominator-fixed) as `status-2026-12-27`
   (Progress tab, sortOrder 0). Do NOT use Cycle 6 STATUS-CARD or older
   CONTENT.md status claims.
6. Verify: byte round-trip per doc vs source; stale probes as current-truth
   must return 0: "not open world", "licence fixed/active" (except the dated
   supersession note in doc06), "licence currently fixed", "hourly
   auto-upload" (positive), "Sculta-first", "21.9532/12.0547" (the old
   ratio-looking denominator). Dated-history hits labelled as such are OK.
7. Append DATA-PLAN.md entry (seed version, byte total, changed slugs,
   verification result); read back the Space and report slug count
   (expected 27 = 26 + status card, minus removed) + seed version in digest.

## Also in this pack
- POINTERS-31-32.md — measured §31/§32 pointer coverage per manifest doc +
  exact one-line pointer insertions proposed (D-6/D-14); proposals only,
  not applied to live docs by this maker.
- SPEAKING-LEDGER-D1-PROPOSAL.md — exact doc06 row replacement aligning the
  speaking ledger to canon §31.2 (+ D-2 counting basis); proposal only.
- validate_cycle7.py — parses live sources; run plain and `--mutations`
  before applying (maker run recorded in README; independent QC reruns).
