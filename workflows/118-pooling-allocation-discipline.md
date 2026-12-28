# 118 — Pooling & Allocation Discipline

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

> Owner (BOUNDARIES): object-pool contract — warm-up, reset,
> caps, zero-alloc hot loops. 15 VFX, 100 projectiles,
> 106 feedback, 113 stutter, 40 coding. Scout gap
> 2026-12-28: "pooled" in 27 files, no owner.
> [Canon] [Proposal].

## 0. Verdict
[Proposal] Anything spawned in combat is pooled: acquired,
reset, returned — never instantiated or freed mid-fight.
One pool owner per kind; caps are budgets, not suggestions.

## 1. Rules
- Pooled kinds (closed list): projectiles (100), VFX
  bursts/telegraphs (15), floating text (106), drops (101),
  encounter enemies (103), audio voices (14). New pooled
  kind = catalogue entry here first.
- Reset contract per kind: every field restored on return,
  verified by dirty-state test; a pooled object leaking
  prior state (status 76, target 77) is a defect, not a
  tuning issue. Reset on acquire AND return (belt+braces
  for the fields that hurt).
- Warm-up behind transitions (105/113): pools pre-filled
  to cap for the incoming area; no first-cast allocation.
- Caps from worst-view budgets (08): pool exhausted =
  oldest/lowest-priority recycled per kind rule, logged in
  dev (84) — never silent growth, never crash (104).
- Zero allocation in hot loops: no per-frame arrays/strings/
  closures in combat/VFX/feedback paths (40/113); queries
  (117) and events (116) obey the same rule.
- Ownership: pool owns lifetime; borrowers never free,
  never hold references past return (stale-ref = 104 log).

## 2. Chapter 1 slice
Pools for shards/projectiles/telegraphs/feedback in
Briarford combat pocket, warm-up list, exhaustion drill.

## 3. Ticket checklist
Kind catalogue + caps · reset contracts + dirty tests ·
warm-up manifest · exhaustion policy per kind · alloc
audit of hot paths · stale-reference guard.

## 4. Gates (NOT RUN)
PO1 no instantiate/free in combat · PO2 reset verified
dirty-state · PO3 warm-up covers first use · PO4 exhaustion
recycles, never grows · PO5 zero-alloc hot loops measured ·
PO6 device soak no leak growth (52).
