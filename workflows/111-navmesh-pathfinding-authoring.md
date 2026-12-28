# 111 — Navmesh & Pathfinding Authoring

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: navmesh bake contract (clearance/links/stuck/validation). Neighbours: 17 steering, 60 collision, 53 ground truth, 06 layout, 47 NPC routines. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 111 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Navmesh is a third artefact beside visual and
collision (53): baked from authored walkable truth, validated
like code, never hand-waved after placement.

## 1. Rules
- Bake after placement (32): buildings/props/ford banks are
  obstacles eroded by agent_radius [Proposal: 0.35 m NPC /
  0.5 m enemy — capsule + margin already inside the radius,
  enemy inside 17 §6.2's 0.45–0.55 m range; no second margin
  is added. Larger bodies get their own bake profile/layer
  per 17, never this mesh]; doorways/bridges/stairs get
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
Battlefield (sole Ch1 sanctuary, 95) → Briarford
street/plaza/orchard/ford nav; one enemy pocket,
NPC routine paths, ford link.

## 3. Ticket checklist
Bake settings record · clearance/width audit · link registry ·
stuck-injection test · chunk-border path test · capture overlay.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
NV1 clearance/width audit passes (agent_radius 0.35 m NPC / 0.5 m enemy, margin inside radius) incl. door/bridge/ford links named+stateful · NV2 stuck-injection recovers (repath→reset) with no sanctuary aggro path · NV3 chunk-border paths valid, worst-view path cost inside 08 budget. Owner: 111 maker, independent code QC. NOT RUN.
