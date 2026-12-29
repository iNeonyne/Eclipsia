# 111 — Navmesh & Pathfinding Authoring

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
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
  explicit, locked-door links follow 97 state. **No borders
  (LEDGER D28):** a `sealed_by_story` gate locks its interactable/
  shortcut link only — NPC/enemy navmesh must keep the walk-around
  route open, and no nav tile, link state, or chunk border may
  seal a region or act as a story-flag load gate.
- Elyra never navmesh-bound (60 direct control); NPC/enemy
  paths never route through sanctuary safety radius as aggro
  path (95/103) or through plaza corruption (none [Canon]).
- Stuck recovery: progress watchdog → repath → teleport-to-
  last-good (NPC) / reset-to-post (enemy, 103); never push
  Elyra. Companion rules stay 47.
- Chunk streaming: nav tiles follow chunk contract (20),
  proximity load/unload only (D28 — every non-dormant region
  eligible regardless of story flags); chunk-edge links
  validated, no path into an unloaded chunk, and chunk edges
  are never authored as world borders/wall rings.

## 2. Bake-parameter contract (owner: this file)

Bake parameters describe the body the mesh is legal for (S).
This table is the single source; 17 §6.2 is a pointer to it and
supplies only the enemy body-radius input. All values are (T)
starting points until bake/device proof.

| Parameter | Meaning | Eclipsia starting point (T) |
|---|---|---|
| `agent_radius` | Clearance eroded from walls/ledges at bake | Enemy: bake profile picks inside **17 §6.2's 0.45–0.55 m** range (current profile 0.5 m, §1); NPC 0.35 m (§1). Capsule + margin already inside the radius — no second margin is added |
| `agent_height` | Minimum vertical clearance | 2.0 m starting point (= 8 × 0.25 m `cell_height` below; a non-multiple such as 1.8 m rounds up at bake, so state the rounded value, never the pre-rounding wish) |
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

## 6. Worked examples (illustrative; §1/§2/§5 win on conflict)

### 6.1 Doorway clearance audit (NV1)
1. Record the bake profile first: body class, `agent_radius`
   (NPC 0.35 m / enemy 0.5 m current profile, §1–§2), and the
   other §2 parameters as baked. No audit is readable without
   the profile it was baked for.
2. Measure the authored clear width of the doorway/bridge/ford
   approach in the placed level (32/06 own placement), not from
   the visual mesh alone: invisible blockers count, decorative
   geometry with no collision does not (§2).
3. Compare against the profile, remembering capsule + margin are
   already inside the radius — do not add a second margin, and
   do not substitute the 17 §6.3 avoidance radius for the bake
   radius. A gap legal for the NPC profile is not thereby legal
   for the enemy profile; each class is audited on its own mesh
   or layer.
4. Record pass/fail per opening in the evidence template (§8).
   A failing opening is fixed by widening the authored opening,
   re-profiling the bake, or routing that body class elsewhere —
   never by shrinking the radius on paper to make the audit pass.

### 6.2 Off-mesh link registry entry (NV1)
Every stair, ford crossing, door threshold, and sanctuary step
gets one registry row before it is relied on:

| Field | Entry (fill from owners) |
|---|---|
| Link name | `<area>_<crossing>_<from>_<to>` (stable, unique) |
| Kind | stair / ford / door threshold / sanctuary step |
| Direction | two-way, or one-way with the allowed direction stated |
| State source | authored always-open, or locked-door state owned by 97 |
| Body classes | which bake profiles may use it (NPC / enemy) |
| Sanctuary check | confirms no aggro path routes through the sanctuary safety radius (95/103) |

An unnamed link, a link with implicit direction, or a locked-door
link that ignores 97 state is an NV1 failure even if a path
happens to be found in one test run.

### 6.3 Stuck-injection drill (NV2)
1. Place an NPC on a routine path (47) and an enemy on a patrol
   path (17/103); block each route with a placed obstacle after
   the path is issued, without re-baking.
2. Observe the §1 sequence in order: progress watchdog fires →
   repath is attempted → NPC teleports to last-good / enemy
   resets to post. Elyra is never pushed by recovery (60).
3. Repeat with the only repath leading through the sanctuary
   safety radius: the enemy must not take it as an aggro path
   (95/103); reset-to-post is the acceptable outcome.
4. Any agent left wedged, oscillating, or recovered by hand
   during the drill is NV2 FAIL, recorded with the capture
   overlay (§4), not re-run quietly until it passes.

### 6.4 Chunk-border path (NV3)
Issue a path whose start and goal sit in neighbouring chunks
(20 owns the chunk contract). The path may use validated border
links only and must never route into an unloaded chunk. Record
the worst-view path cost against the threshold named from 08 in
the ticket (§5); if no 08 threshold is named, NV3 stays NOT RUN
regardless of how fast the path looked.

## 7. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Stale navmesh | AI paths through a moved wall / avoids open ground | Level changed without re-bake in the 06 checklist (§2) | NV1 |
| Decorative carving | Mesh has holes where visuals have no collision | Bake sourced from visual geometry, not collision truth (53) | NV1 |
| Invisible blocker ignored | Path crosses a blocker the player cannot pass | Blocker excluded from bake sources | NV1 |
| Oversized body on small-class mesh | Enemy wedges in a doorway its path claimed was legal | Body larger than the bake profile class (§2); needs own profile/layer or authored arena | NV1 |
| Avoidance/bake radius conflated | Doorways audited against preferred spacing, or spacing tuned to fix legality | 17 §6.3 radius used where §2 bake radius belongs (or vice versa) | NV1 |
| Unregistered / stateless link | Path uses a locked door, or a one-way drop in reverse | Link missing name, direction, or 97 state (§6.2) | NV1 |
| Sanctuary aggro route | Enemy chases through the safety radius | Aggro path not excluded from sanctuary radius (95/103) | NV2 |
| Recovery pushes Elyra / no recovery | Agent wedged indefinitely, or Elyra displaced | Watchdog → repath → reset sequence missing or out of order (§1) | NV2 |
| Path into unloaded chunk | Agent heads for a goal across an unstreamed border | Border links unvalidated against the 20 chunk contract | NV3 |
| Re-bake during telegraph | Hitch or path swap mid-telegraph | Runtime re-bake not budgeted/threaded, or used where an authored region toggle belongs (§2) | NV3 |
| Unreachable patrol/spawn | Patrol point never reached in play | Connectivity not tested before art polish (17 §13) | NV1 |

## 8. Evidence template (copy per ticket; gates stay NOT RUN until filled)

```text
111 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Area/chunks: <names>   Capture overlay: <path>
Bake profile(s): body class <NPC|enemy> agent_radius <§1/§2 value>
  agent_height < > agent_max_climb <measured riser, 17 §7>
  agent_max_slope <authored ramp basis> cell_size/cell_height < >
  Bake sources: <collision sets included; decorative excluded; blockers included>
NV1 clearance/width audit: <per-opening table: opening, measured clear
  width, profile, PASS/FAIL>  Link registry: <rows per §6.2>
  Connectivity (spawn/patrol/LKP/Elyra positions): <result>
NV2 stuck-injection: <scenario, watchdog→repath→reset observed,
  sanctuary aggro check, capture path>
NV3 chunk-border: <border links tested, no unloaded-chunk route,
  worst-view path cost <measured> vs 08 threshold <named from 08> >
Verdicts: NV1 <PASS|FAIL|NOT RUN> NV2 < > NV3 < >
  (NV3 cannot PASS with the 08 threshold blank; any FAIL keeps its
  failing capture/log attached, not replaced by a later pass alone)
```
