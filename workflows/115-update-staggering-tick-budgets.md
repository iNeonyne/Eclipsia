# 115 — Update Staggering & Tick Budgets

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

> Owner (BOUNDARIES): per-system update scheduling — tick
> rates, time-slicing, ms budgets. 08/52 performance,
> 17 enemy AI, 47 ambient NPC, 86 wildlife, 119 fixed tick.
> Scout gap 2026-12-28: "update staggering/time slicing/
> budgeted update" in 0 files. [Canon] [Proposal].

## 0. Verdict
[Proposal] Nothing ambient updates every frame by default.
Every system declares a tick rate and an ms budget; work is
spread across frames so no single frame pays for everything.

## 1. Rules
- Tiered rates [Proposal]: Elyra/combat/telegraphs every
  physics tick (never staggered — 0.45 s tell floor, 07);
  engaged enemies full rate; alerted/dormant (103), ambient
  NPCs (47), wildlife (86) at reduced Hz by distance ring.
- Stagger by stable slot: entity id mod N frames, assigned at
  spawn (103), never all-on-frame-0; slot survives save/load.
- Per-system ms budget table (AI, ambient, wildlife, VFX
  logic, streaming checks) measured in dev build (84);
  over-budget = shed rate first, never combat readability.
- Distance rings reuse chunk rings (20/113): full rate in
  current chunk, reduced in neighbours, frozen beyond —
  frozen ≠ deleted; state resumes without pop (47).
- No catch-up spiral: a missed slot runs once with clamped
  delta, never replays backlog; long hitches stay 113's log.
- Determinism boundary: staggered systems are presentation/
  ambient only; anything replay-checked (119) ticks fixed.

## 2. Chapter 1 slice
Briarford rate table (combat full, townsfolk/wildlife
staggered), slot assignment at spawn, budget overlay (84).

## 3. Ticket checklist
Rate/budget table · slot assignment + save stability ·
distance-ring freeze/resume · over-budget shed order ·
frame-spike comparison before/after (113 log).

## 4. Gates (NOT RUN)
TB1 no ambient system at full rate · TB2 slots spread, no
frame-0 pile-up · TB3 budgets held worst view · TB4 freeze/
resume no pop · TB5 combat/telegraphs never staggered ·
TB6 device frame-time proof (52).
