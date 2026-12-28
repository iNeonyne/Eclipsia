# 117 — Spatial Partitioning & Query Layer

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: spatial lookup contract (grid/hash/broadphase/query API). Neighbours: 08 perf, 60 collision, 77 targeting, 42 interaction, 103 spawning. Precedence/tool status: BOUNDARIES.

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
QP1 no scene-tree/group scans for proximity (code audit); queries capped + allocation-free · QP2 targeting exact, ambient ≤1-slot stale; tie-break by stable id (119) · QP3 chunk eviction clean, worst-view query cost inside §1/08 budget. Owner: 117 maker, independent code QC. NOT RUN.
