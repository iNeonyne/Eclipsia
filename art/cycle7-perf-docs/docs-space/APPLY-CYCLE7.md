# Docs Space apply — Cycle 7 exact payload (NOT applied by this lead)
Why not applied here: depth-2 lead lacks artifact status/edit/invoke access
(Cycle 5/6 finding stands). Coordinator/parent applies. Machine-readable
payload: `apply-payload-cycle7.json` + `manifest-cycle7.json` (this folder).
Status card: `STATUS-CARD.md` (denominators fixed — see its header).

## Verified at pack time (2026-12-27, re-hash at apply — parallel edits)
- Seed version assumed live 28 (a VERSION). Docs in seed 28: **26**
  = 22 changed + 3 match-seed + 1 regenerate (`skills-summary`).
  After apply: **27 docs** (26 + `status-2026-12-27`).
- File-backed byte total (25 docs): 1,259,358 B at pack snapshot.
- Drift vs Cycle 6 manifest: only `roadmap` — because the Cycle 6
  licence-truth patch is now INTEGRATED: doc 06 == mirror, 97,737 B,
  sha256 `34b1e865d0bb9591fc2c854776f40d4cb1e257ae0cc53bd42f20400c5d37cbed`.
  Cycle 6 APPLY step 2 is DONE. Do not re-apply the patch.
- `skills-summary` denominator: seed title says "(4 skills)"; **5** custom
  skills on disk now (studio skill added, no `skill.yaml`). Payload lists
  all 5 inputs with hashes; update title to "(5 skills)" or record exclusion.

## Apply steps (coordinator, exact)
1. Read live Space: record live `SEED_VERSION`, slug count, sort semantics.
   If live seed ≠ 28, a refresh may already have applied — compare live
   hashes against manifest `seedSha256`/`cycle7Sha256` before overwriting;
   proposed version = live+1 either way (29 only if live is 28).
2. Re-hash all 25 file-backed `sourcePath`s in `manifest-cycle7.json`.
   Hash ≠ `cycle7Sha256` ⇒ embed the then-current file **verbatim**
   (never summaries) and note the slug in the DATA-PLAN entry.
3. Regenerate `skills-summary` from the 5 inputs in the payload;
   settle the (4)/(5) title denominator explicitly.
4. Regenerate seed verbatim; keep slugs/tabs/titles/sortOrder;
   keep `REMOVED_SLUGS=["rework-proposal"]`; bump seed version (step 1).
5. Add `STATUS-CARD.md` as `status-2026-12-27` (Progress tab).
   Sort: `sortOrder 0` ONLY if sort is per-tab (progress docs are 24/25,
   so 0 = first-in-tab, no tie). If sort is global, 0 collides with
   `readme` — use 26. Record the choice. Do NOT use Cycle 6 card or
   prior CONTENT.md status claims (stale denominators/claims, listed in
   the Cycle 7 card header).
6. Verify: byte round-trip per doc vs source at apply time (25 file-backed
   + status card sha256 `06a83723…` at pack time, re-hash if edited);
   slug count 27; stale probes as current truth = 0: "not open world",
   "licence currently fixed", "hourly auto-upload" (positive), "Sculta-first",
   "21.9532/12.0547", "26 docs vs seed 28". Exceptions: "licence fixed/active"
   once in doc 06 inside a supersedes-quote; dated history embeds verbatim.
7. Append DATA-PLAN.md entry (template in payload: seed live→live+1,
   byte total at apply, changed slugs, sort choice, verification result);
   read back Space; report slug count + seed version in the one digest.
