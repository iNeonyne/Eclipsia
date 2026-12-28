# 114 — Content Lint & Data Validation

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: content-lint contract (schemas/reference checks). Neighbours: 56 authoring/data, 66 flags, 40 testing, 57 CI. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 114 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Content errors are build errors. A broken flag,
missing dialogue node, or dead objective fails lint in the
author's cycle — not in a player's save.

## 1. Rules
- Schema per content type (quest, dialogue, item, enemy,
  objective 98, sanctuary 95): required fields, ID law (56),
  enum closure; unknown field = error, not ignored.
- Reference integrity: every flag read has a writer, every
  dialogue choice target exists, every objective completable
  in order (main-chain law), every reward/item ID resolves
  (71/101); dead flags reported, never silently kept.
- Canon locks as lint [Canon]: colour-law tags, plaza
  corruption ban, reveal timing (no creator/entity leak
  before finale), Nia/Maren locked beats — violations fail.
  Identity-conflict items (LEDGER D24/D25 vs PB-D2/PB-D4,
  reconciliation 123-Q1) are flagged/routed, never hard-coded
  as lint locks for either side until reconciliation rules;
  lint must not settle identity (white crystals / RED
  telegraphs stand on both sides and still fail violations).
- Errors are agent-fixable: file, ID, field, expected, found,
  suggested fix (56); lint runs headless in CI (57) and
  pre-integrator, same command both places.
- Save-compat check: schema change ships migration or fails
  (20); golden saves lint clean.

## 2. Chapter 1 slice
Second Bowl chain + Ch1 dialogue + flags lint clean; seeded
broken reference must fail.

## 3. Ticket checklist
Schemas + ID registry · reference checker · canon-lock rules ·
CI wiring · seeded-error drill · migration check.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
CL1 schemas + reference integrity enforced; seeded broken ref/dead flag fails lint · CL2 canon locks fail violations (colour/plaza/reveal-timing/locked beats; blue/navy allowed PB-D4, purple crystals/RED-telegraph violations rejected) · CL3 same lint command headless in CI (57) + golden saves clean/migration present. Owner: 114 maker, independent code QC. NOT RUN.
