# 114 — Content Lint & Data Validation

> Owner (BOUNDARIES): content-lint contract — quest/dialogue/
> item/flag schemas, broken-reference checks, authoring errors
> before runtime. 56 authoring/data design, 66 narrative
> flags, 40 testing, 57 CI. Scout gap 2026-12-28: "content
> lint" in 0 files. [Canon] [Proposal].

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
CL1 schemas enforced · CL2 no dead flags/refs · CL3 canon locks
fail violations · CL4 seeded error caught · CL5 CI=headless
same result · CL6 golden saves clean.
