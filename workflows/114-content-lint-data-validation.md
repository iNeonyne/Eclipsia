# 114 — Content Lint & Data Validation

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).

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
