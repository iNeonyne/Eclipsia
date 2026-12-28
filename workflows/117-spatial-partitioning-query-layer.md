# 117 — Spatial Partitioning & Query Layer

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

> Owner (BOUNDARIES): spatial lookup contract — grid/hash,
> broadphase, query API. 08 performance, 60 collision,
> 77 targeting, 42 interaction, 103 spawning. Scout gap
> 2026-12-28: "spatial partition/broadphase" in 0 files.
> [Canon] [Proposal].

## 0. Verdict
[Proposal] "What's near X?" is answered by one spatial
index, never by scanning the scene tree or group lists.
Broadphase first, exact check second, budget always.

## 1. Rules
- One uniform grid/hash aligned to chunk size (20/113);
  cell size from query radii (soft-lock 77, interact 42,
  aggro 103) — largest common radius wins, documented.
- Registered kinds only: enemies, NPCs, interactables,
  pickups (101), hazards (90). Static scenery never
  registers; physics bodies stay 60's collision layers —
  this index is for gameplay queries, not collision.
- Query API: radius + kind mask + cap, returns nearest-first
  up to cap; uncapped queries are a lint error (114).
  Callers never iterate raw cells.
- Update discipline: insert/remove on spawn/despawn (103),
  cell move only on cell change; staggered movers (115)
  update on their slot, queries tolerate one-slot staleness
  except combat targeting (77), which queries exact.
- Determinism: tie-break by stable id, never hash order —
  replay (119) must see identical candidate lists.
- Memory: pooled cell lists (118), no per-query allocation;
  index rebuilt per chunk ring, evicted with the chunk.

## 2. Chapter 1 slice
Briarford grid over plaza/street, targeting + interact +
aggro migrated to query API, scan-based code deleted.

## 3. Ticket checklist
Cell-size rationale · kind registry · capped query API ·
spawn/despawn hooks · staleness rules · tie-break test.

## 4. Gates (NOT RUN)
QP1 no scene-tree scans for proximity · QP2 queries capped
+ allocation-free · QP3 targeting exact, ambient tolerant ·
QP4 tie-break deterministic · QP5 chunk eviction clean ·
QP6 worst-view query cost in budget (08).
