# 111 — Navmesh & Pathfinding Authoring

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: navmesh bake contract (bake parameters §2, clearance/links/stuck/validation). Neighbours: 17 steering + enemy body radius (input to §2), 60 collision, 53 ground truth, 06 layout, 47 NPC routines. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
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

## 2. Bake-parameter contract (owner: this file)

Bake parameters describe the body the mesh is legal for (S).
This table is the single source; 17 §6.2 is a pointer to it and
supplies only the enemy body-radius input. All values are (T)
starting points until bake/device proof.

| Parameter | Meaning | Eclipsia starting point (T) |
|---|---|---|
| `agent_radius` | Clearance eroded from walls/ledges at bake | Enemy: bake profile picks inside **17 §6.2's 0.45–0.55 m** range (current profile 0.5 m, §1); NPC 0.35 m (§1). Capsule + margin already inside the radius — no second margin is added |
| `agent_height` | Minimum vertical clearance | ~1.8 m; must be a multiple of `cell_height` or it rounds up |
| `agent_max_climb` | Step height joined across surfaces | Match authored step/terrace risers (measure, 17 §7) |
| `agent_max_slope` | Steepest walkable incline | Just above steepest authored ramp; not the 45° default if ramps are gentler |
| `cell_size` / `cell_height` | Bake voxel resolution; must match the navigation map | 0.25 m default; finer only where doorways demand it (bake cost + mesh size) |

Rules:

- **One bake profile per body class.** A body larger than the
  class a mesh was baked for (enemy radius classes are 17 §6.2's
  input) will path through gaps it cannot physically fit and
  wedge. Either bake for the largest body that uses the area,
  use separate navigation layers/regions per class, or keep
  large bodies in authored arenas with hand-checked routes.
- The avoidance radius (17 §6.3, steering-owned) is **not** the
  bake radius: bake radius is legality (doorways), avoidance
  radius is preferred spacing and may be slightly wider (S).
- Bake from collision that matches visuals; decorative geometry
  with no collision must not carve the mesh, and invisible
  blockers must carve it. Re-bake is part of level change
  checklists (workflow 06); a stale navmesh after moving a wall
  is a silent AI regression.
- Debug with visible navigation + path lines in editor runs;
  verify connectivity between every spawn, patrol point,
  LKP-search area, and Elyra's likely positions **before** art
  polish. Unreachable patrol points are found by the
  connectivity test (17 §13), not by players.
- Runtime re-baking (destructibles, opened gates) is allowed
  but budgeted: bake on a thread, swap regions, and never
  during a telegraph. Prefer authored region enable/disable
  toggles for doors and bridges — cheaper and deterministic.

## 3. Chapter 1 slice
Battlefield (sole Ch1 sanctuary, 95) → Briarford
street/plaza/orchard/ford nav; one enemy pocket,
NPC routine paths, ford link.

## 4. Ticket checklist
Bake settings record (§2 parameters + profile per body class) · clearance/width audit · link registry ·
stuck-injection test · chunk-border path test · capture overlay.

## 5. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
NV1 clearance/width audit passes (agent_radius 0.35 m NPC / 0.5 m enemy, margin inside radius) incl. door/bridge/ford links named+stateful · NV2 stuck-injection recovers (repath→reset) with no sanctuary aggro path · NV3 chunk-border paths valid, worst-view path cost inside 08 budget — the numeric threshold must be named from 08 in the ticket before NV3 can PASS (no ms budget is stated in §1/§2 here). Owner: 111 maker, independent code QC. NOT RUN.
