# 117 — Spatial Partitioning & Query Layer

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: spatial lookup contract (grid/hash/broadphase/query API). Neighbours: 08 perf, 60 collision, 77 targeting, 42 interaction, 103 spawning. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 117 maker; unblock = body evidence.

## 0. Verdict
[Proposal] "What's near X?" is answered by one spatial
index, never by scanning the scene tree or group lists.
Broadphase first, exact check second, budget always.

## 1. Rules
- One uniform grid/hash of **query cells** — not the streaming
  cell: streaming cell is **64 m locked** (PB-D8, 20 owns it);
  query cells subdivide it evenly so eviction aligns with the
  chunk ring (20/113). [Proposal: 8 m query cells, 8×8 per
  streaming cell, to validate against query radii (soft-lock
  77, interact 42, aggro 103) — largest common radius wins if
  measurement reopens it; the chosen size and rationale are
  recorded, and no text may call a query cell "the cell"
  without the qualifier.]
- Registered kinds only: enemies, NPCs, interactables,
  pickups (101), hazards (90). Static scenery never
  registers; physics bodies stay 60's collision layers —
  this index is for gameplay queries, not collision.
- Elyra is a **querier, not a registered target kind**: targeting/
  interact/aggro queries originate at her committed position and
  exact-query in combat (77); her Dual-dagger layer/idle state
  (0 crystals, D24/D26) never registers as pickup/hazard/enemy.
- Query API: radius + kind mask + cap; collect broadphase
  candidates, exact-filter, sort nearest-first (stable-id
  tie-break), *then* truncate to cap — truncating before the
  sort silently drops nearer entities. Uncapped queries are
  a lint error (114).
  Callers never iterate raw cells.
- Update discipline: insert/remove on spawn/despawn (103),
  cell move only on cell change; staggered movers (115)
  update on their slot, queries tolerate one-slot staleness
  except combat targeting (77), which queries exact.
- Determinism: tie-break by stable id, never hash order —
  replay (119) must see identical candidate lists.
- Memory: pooled query-cell lists (118), no per-query allocation;
  index rebuilt per chunk ring, evicted with the 64 m streaming cell.
  No hard RAM cap applies to the index (D27: guides in BOUNDARIES,
  not restated here; allocation-free is a hitch rule, not a cap).
- The index never gates traversal or loading (D28): streaming
  load/unload is proximity-only (155 m / 225 m, BOUNDARIES
  pointer), every non-dormant region eligible regardless of story
  flags or query results; "query-cell border" below is an index
  edge, never a world border.

## 2. Chapter 1 slice
Briarford grid over plaza/street, targeting + interact +
aggro migrated to query API, scan-based code deleted.

## 3. Ticket checklist
Query-cell-size rationale (≠ 64 m streaming cell) · kind registry · capped query API ·
spawn/despawn hooks · staleness rules · tie-break test.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
QP1 no scene-tree/group scans for proximity (code audit); queries capped + allocation-free · QP2 targeting exact, ambient ≤1-slot stale; tie-break by stable id (119) · QP3 streaming-cell (64 m) eviction clean, worst-view query cost inside the 08/115 budget — the numeric
threshold must be named from 08/115 in the ticket before QP3
can PASS (no ms budget is stated in §1 here). Owner: 117 maker, independent code QC. NOT RUN.

## 5. Worked examples (illustrative; §1/§4 win on conflict)

### 5.1 One query, end to end (QP1/QP2)
A caller asks "what is near X?" through the API only — radius +
kind mask + cap (§1), never by iterating raw query cells:
1. **Broadphase:** collect candidates from every query cell the
   radius overlaps, including neighbouring cells — an entity
   just across a query-cell border is in range exactly as often
   as one at a cell centre, and border cases are where
   hand-rolled scans usually go wrong.
2. **Exact-filter:** drop candidates outside the radius or
   outside the kind mask (enemies / NPCs / interactables /
   pickups 101 / hazards 90; static scenery is never registered,
   so it can never appear here).
3. **Sort** nearest-first with stable-id tie-break, **then**
   truncate to the cap. Truncating before the sort silently
   drops nearer entities (§1) and is a QP1 defect even when the
   returned list "looks reasonable" in a sparse test scene.
4. The caller receives the capped list; an uncapped query
   anywhere in the codebase is a lint error (114), not a style
   preference.

### 5.2 Query cell vs streaming cell (QP3)
The 64 m streaming cell is locked (PB-D8, owned by 20) and is
not this file's to resize. The [Proposal] 8 m query cell
subdivides it evenly (8×8 per streaming cell) so that when a
streaming cell leaves the chunk ring, its query cells evict with
it (20/113) — no orphaned registrations pointing at unloaded
content. If measurement against the real query radii (soft-lock
77, interact 42, aggro 103) reopens the query-cell size, the
largest common radius wins, the new size still subdivides 64 m
evenly, and the chosen size + rationale are recorded in the
ticket (§3). In all writing, "query cell" keeps its qualifier;
bare "the cell" is ambiguous and banned by §1.

### 5.3 Staleness: targeting vs ambient (QP2)
A staggered mover (115) updates its registration on its slot, so
an ambient query (e.g. interact prompt refresh, 42) may see it
one slot stale — tolerated by §1. Combat targeting (77) is the
exception: it queries exact positions, because a one-slot-stale
target is a wrong target. A worked check therefore runs the
same moving-entity scenario twice — ambient caller and targeting
caller — and expects stale-tolerant and exact results
respectively; one shared expectation for both is a QP2 failure
in the test, whatever the code does.

### 5.4 Tie-break determinism (QP2)
Place two registered entities at equal distance from the query
origin. Repeated queries — and a replay (119) of the same
scenario — must return them in stable-id order every time.
Order that varies between runs means hash order leaked into the
result (§1), and replay will diverge even if gameplay looks
identical.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Scene-tree/group scan survives migration | Proximity cost scales with scene size; QP1 audit finds a scan | Caller not migrated to the query API (§2: scan-based code deleted) | QP1 |
| Truncate before sort | Nearer entity missing from a capped result in a dense scene | Cap applied to broadphase order (§5.1 step 3) | QP1 |
| Uncapped query | Worst-case cost unbounded in a crowd | Cap omitted; should have been caught as a 114 lint error | QP1 |
| Border entity missed | Entity in range but never returned near a query-cell edge | Broadphase only checked the origin's own query cell | QP1 |
| Hash-order tie-break | Equal-distance results reorder between runs/replay | Tie-break not by stable id (119) | QP2 |
| Stale combat targeting | Soft-lock picks where the enemy was, not is | Targeting (77) given the ambient one-slot tolerance | QP2 |
| Exactness demanded everywhere | Ambient queries force per-frame updates, budget blown | Staleness tolerance (§1) not applied outside targeting | QP3 |
| Query/streaming cell conflated | "Cell" resized, streaming or eviction breaks | 64 m PB-D8 cell treated as this file's parameter (§5.2) | QP3 |
| Orphaned registrations | Queries return entities from unloaded chunks | Query cells not evicted with their streaming cell (20/113) | QP3 |
| Static scenery registered | Index bloated, results polluted with non-gameplay entries | Registration not limited to §1 kinds; physics stays 60 | QP1 |
| Per-query allocation | Hitch under query load despite correct results | Query-cell lists not pooled (118 owns pooling; 117 is allocation-free per §1) | QP1 |
| Caller iterates raw cells | API contract bypassed, ordering/cap guarantees lost | Raw cell access exposed instead of radius+mask+cap only | QP1 |

## 7. Evidence template (copy per ticket; gates stay NOT RUN until filled)

```text
117 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Area: <Briarford plaza/street or other>
Query-cell size: <chosen size + rationale vs 77/42/103 radii;
  subdivides 64 m streaming cell evenly Y/N>  Kind registry: <kinds>
QP1 code audit: <scan search method/result — no scene-tree/group
  proximity scans; all queries capped; allocation-free evidence
  (pooling per 118)>  Callers migrated: <targeting/interact/aggro>
QP2 correctness: <border-entity case; sort-then-cap case;
  targeting-exact vs ambient ≤1-slot-stale runs; stable-id
  tie-break repeated/replay (119) result>
QP3 eviction + cost: <streaming-cell (64 m) eviction run, no
  orphaned registrations; worst-view query cost <measured> vs
  08/115 threshold <named from 08/115> >
Verdicts: QP1 <PASS|FAIL|NOT RUN> QP2 < > QP3 < >
  (QP3 cannot PASS with the 08/115 threshold blank; a sparse-scene
  run does not close the worst-view cost line)
```
