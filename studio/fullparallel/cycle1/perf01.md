# PERF-01 visibility/draws (lane 2/6) — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks: 52 §17 trick stack, 08 §5, 41 LOD/MultiMesh rows (via
find_playbook.py). Budget (BOUNDARIES authoritative, one only):
**draws ≤120 design target, >150 review, >300 ship-block** incl.
shadow/UI/VFX worst view. (Task's ≤180 and probe's 150 are
superseded; probe file not in touch map — owner: perf-budget/Scout.)

## State found
Visibility rebase + spatial chunking already in tree at lane start
(SysPerfBudget camera truth: 30 m offset, LOD0_END 42, PROP_END 50,
ACTOR_END 48, PLAYER_LOD0_END 38; 20 m chunk cells; fade OFF).
Verified, not redone. Elyra HQ in band at gameplay: range 0–38 m,
camera dist 29.4–30.0 m, `in_band=true` (probe) — PASS.

## Changes (allowed files only)
- `scripts/world/region_models.gd`: `merge_visuals` gains
  `cell_size` param (default SysPerfBudget.CHUNK_CELL, callers
  unchanged); chunk `custom_aabb` now exact (instance transform ×
  mesh AABB merged, grow 0.25) instead of origins grown by unscaled
  mesh radius +0.5 — scaled/offset instances could pop early, small
  ones over-grew and defeated frustum culling. Region sign label
  gets PROP_END visibility range.
- `scripts/world/authored_dressing.gd`: dressing MultiMesh + ground
  patches use 40 m cells (was 20 m: 35 static draws at plaza for
  ~7k tris — culling bought with draws); patch AABB exact instead
  of grow(7.0).
- `scripts/world/npc_staging.gd`: 8 contact-shadow discs → one
  MultiMesh draw, exact AABB, ACTOR_END range.
- `player_proto.gd`: no change needed (LOD bands already rebased).

## Proof (tools/perf_worst_view.gd, Xvfb/llvmpipe — submission
counts only, NOT device/FPS; POCO NOT RUN)
Before → after (renderer): worst 529 (alba_door) → 327 (plaza);
plaza 510 → 327 draws, primitives 366,620 → 167,405; spawn
474 → 304; ford 284 → 199; alba_door 529 → 320.
Plaza decompose after: main3d 149 + shadow 113 + UI 65 = 327.
Static plaza: dressing 35 → 32, NpcStaging 15+8shadow → 10+0.
Attribution caveat: a parallel lane edited region_models.gd /
briarford_models.gd / main_3d.gd concurrently (shadow-LOD,
texture-fold) during the after runs — totals are combined, my
subtree deltas above are the attributable part. Tree still moving
at last run; frozen-tree rerun owed.

## Verdict
FAIL vs budget: worst 327 > 300 ship-block. Remaining owners are
outside touch map — stopped, named: `scenes/world/briarford_models.gd`
(tall unique placements merge-by-material per instance; static
Merged_ 63 + MergedStatic 25 main at plaza) and `scripts/main_3d.gd`
(shadow settings; UI 65 draws; also a SCRIPT ERROR
`directional_shadow_orthogonal_size` seen in one run, not mine).

CHANGELOG: 2026-12-28 · PERF-01 · worst-view draws 529→327,
plaza prims 366,620→167,405 (llvmpipe probe, combined lanes) ·
proof tools/perf_worst_view.gd before/after above · rollback:
revert the three files' hunks listed under Changes (pre-edit copies
were in /tmp/perf01-before/, ephemeral — use VCS/diff of hunks).

QC owed: independent QC (maker ≠ QC), frozen-tree probe rerun,
Autowork, visual pop check at chunk edges, device/FPS NOT RUN.
