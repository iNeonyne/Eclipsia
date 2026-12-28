# 96 — Healing & Recovery Loop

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only).

> Owner (BOUNDARIES): healing sources, cadence and anti-softlock
> recovery between fights. 48 numbers, 71 consumable items, 78
> rest/meals, 82 healer services, 92 death. Scout gap 2026-12-27:
> healing in 20 files, "healing source" in 0; consumable model is
> still an open Neonyne decision — this file does not decide it.
> [Canon] [Proposal]. No new healing verb = no scope growth.

## 0. Verdict
[Proposal] Healing is a route-planning resource, not a button you
spam: recover fully at safety, partially and at risk in the field,
never for free inside a telegraph.

## 1. Rules
- Closed source list: sanctuary rest (95), meal/rest (78), field
  consumable (71, model undecided), authored healer service (82,
  Maren). A new source is a scope/balance decision (48).
- Ultimate self-damage [Canon] must not be trivially refunded by
  the next heal; cost/cadence maths stay in 48, this file owns
  which sources may repay it and when.
- Field healing has a cost beyond the item: time, position or
  interrupt risk [Proposal]; never usable to erase a telegraph
  already committed (07 floor 0.45 s).
- Anti-softlock: at 1 HP with no consumables, a survivable route
  back to a sanctuary always exists; death (92) is the floor,
  never a stuck save.
- Status cleanse is separate from HP (76); rest clearing one
  status is 78's call, not a general cure-all.
- Enemy/NPC healing is roster/AI design (61/17), not this loop;
  protect-objective NPC recovery is 98.

## 2. Chapter 1 slice
Sanctuary + Second Bowl meal teach recovery before any consumable;
first field heal (if adopted) is taught after first real damage.

## 3. Ticket checklist
Source matrix · ultimate-refund audit (48) · interrupt rule ·
1-HP route test · cleanse-vs-heal split · open-model decision log.

## 4. Gates (NOT RUN)
HL1 sources closed/authored · HL2 no free telegraph erase ·
HL3 ultimate cost not refunded · HL4 1-HP route survivable ·
HL5 consumable model decided or explicitly deferred · HL6 playtest.
