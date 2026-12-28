# 111 — Navmesh & Pathfinding Authoring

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
