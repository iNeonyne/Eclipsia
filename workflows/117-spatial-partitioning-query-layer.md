# 117 — Spatial Partitioning & Query Layer

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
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
