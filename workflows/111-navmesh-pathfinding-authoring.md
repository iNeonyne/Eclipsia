# 111 — Navmesh & Pathfinding Authoring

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

> Owner (BOUNDARIES): navmesh bake contract — clearance,
> off-mesh links, stuck recovery, validation. 17 AI steering,
> 60 controller/collision, 53 ground truth, 06 map layout,
> 47 NPC routines. Scout gap 2026-12-28: navmesh scattered
> in 19 files, no owner. [Canon] [Proposal].

## 0. Verdict
[Proposal] Navmesh is a third artefact beside visual and
collision (53): baked from authored walkable truth, validated
like code, never hand-waved after placement.

## 1. Rules
- Bake after placement (32): buildings/props/ford banks are
  obstacles with clearance ≥ agent radius + margin [Proposal
  0.35 m NPC / 0.5 m enemy]; doorways/bridges/stairs get
  explicit width checks (97/85 crossings).
- Off-mesh links only authored: stairs, ford crossing, door
  thresholds, sanctuary steps; each link named, one-way state
  explicit, locked-door links follow 97 state.
- Elyra never navmesh-bound (60 direct control); NPC/enemy
  paths never route through sanctuary safety radius as aggro
  path (95/103) or through plaza corruption (none [Canon]).
- Stuck recovery: progress watchdog → repath → teleport-to-
  last-good (NPC) / reset-to-post (enemy, 103); never push
  Elyra. Companion rules stay 47.
- Chunk streaming: nav tiles follow chunk contract (20);
  border links validated, no path into unloaded chunk.

## 2. Chapter 1 slice
Briarford street/plaza/orchard/ford nav; one enemy pocket,
NPC routine paths, ford link.

## 3. Ticket checklist
Bake settings record · clearance/width audit · link registry ·
stuck-injection test · chunk-border path test · capture overlay.

## 4. Gates (NOT RUN)
NV1 clearance audit · NV2 links named/stateful · NV3 stuck
recovery · NV4 sanctuary/plaza law · NV5 chunk borders ·
NV6 worst-view path cost budget (08).
