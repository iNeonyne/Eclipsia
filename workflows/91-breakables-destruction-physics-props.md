# 91 — Breakables, Destruction & Physics Props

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

> Owner (BOUNDARIES): breakable/destructible props + loose physics
> props. 03 prop craft/reuse, 60 physics/collision, 41 budgets,
> 71 rewards, 79 restoration state. Scout gap 2026-12-27:
> breakable/destruction in 6 files, no owner. [Canon] [Proposal].

## 0. Verdict
[Proposal] Destruction is authored and small: pre-fractured swaps,
not runtime fracturing. Breaking things should feel good and mean
something (clearing corruption, opening a path) — not loot confetti
in people's homes.

## 1. Rules
- Tiers: smashable dressing (crates/pots, pooled debris), structural
  (cracked wall/bridge — authored state change, saved), physics
  props (barrels/logs, ≤12 awake, sleep fast — 53 floater budget kin).
- No breaking NPC property without consequence (81); town props
  respawn on rest, structural breaks persist (79/20).
- Rewards: materials/paths/secrets, never gear [Canon]; no farm
  loop — respawned breakables drop nothing.
- Shard forms break by job (70): Sword cracks, Scythe sweeps
  dressing, Dual Blades fastest — same result, different feel.
- Perf: debris pooled, no per-piece rigid bodies beyond budget,
  worst-view capture (08/52); collision swaps with visual (60).

## 2. Chapter 1 slice
Battlefield crates + one cracked ruin wall (secret, 80). Briarford:
only corruption-clearing breakables, none in plaza [Canon].

## 3. Ticket checklist
Tier table · pre-fracture assets · save/reset rule · reward audit ·
debris pool · perf capture.

## 4. Gates (NOT RUN)
BR1 state persists/resets right · BR2 no farm loop · BR3 perf ·
BR4 collision matches visual · BR5 town consequence · BR6 feel.
