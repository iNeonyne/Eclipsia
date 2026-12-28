# PERF-02 + ROUTE-02 (cycle2) — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks: 52 §17, 08 §3/§5, 06 §15 (via find_playbook.py).
Budget BOUNDARIES: draws ≤120 design, >150 review, >300
ship-block incl. shadow/UI worst view. Ch1 NOT READY, Gate 1A 0/2.
Only file edited: `scenes/world/briarford_models.gd`.

## PERF-02 verdict: FAIL vs ≤120/>150, PASS vs >300 ship-block

Found already done by concurrent lanes (verified, not redone):
tall-unique per-instance merge-by-material, 40 m repeated cells,
exact MultiMesh AABB, ranges rebased on 30 m camera offset
(LOD0 42/LOD1 58/PROP 50), fade OFF. Plaza baseline renderer
277 (main 154 + shadow 58 + UI 65), worst plaza 277.

Changes: cell grids offset half a cell so town centre is one
cell, not four quadrants meeting at plaza (cottage 9 surf × 4
cells → ×1); repeated 40 m cells via `_merge_repeated`
(transforms/chunk_origins/custom_aabb restored exactly —
occlusion swap-out + audit contracts intact), unique-static
20 m offset cells; no-LOD repeated + prop-band chunk casters
get collapsed 1-surface shadow copies (main cast off); exact
`custom_aabb` on MergedStatic/ShadowProxy/ChunkStatic/
ChunkShadow (101 missing → 0). Collision unchanged.

Proof (tools/perf_worst_view.gd, Xvfb/llvmpipe counts only,
device NOT RUN), before → PERF-02-only → final combined:
plaza 277 → 211 → 183; spawn 264 → 233 → 177; ford 158 → 142
→ 114; alba_door 272 → 201 → 170. Plaza decompose final:
main3d 154→109, shadow 58→36, UI 65→38 (UI drop is the
concurrent integrator lane in main_3d.gd, not mine — totals
combined, frozen-tree rerun owed). Static plaza main 149→92
(Briarford Merged_ 67→22, MergedLOD1 12→0, MergedStatic 25
inn13+alba11+well1 = distinct textures, atlas repack is
asset-pipeline scope). Remaining owners: UI, dressing 28,
MergedStatic surfaces, NPC 10.
Occlusion contract re-probed identical before/after: repeated
cottage swaps out + fades α0.22, inn/alba fade in place,
restore works; fade OFF audit 0 bad.

## ROUTE-02 addendum: PASS (walk + named clipping pairs)

Morphology (06 §15.1 streets→blocks→plots→frontages):
cottage_3 off shrine street/target (-9.2,-8.2) → north-side
plot (-6.4,-14.4,yaw38) fronting SE; cottage_11 out of west
block → SW fringe plot (-20.8,27.5); tree_25 → west-exit
verge (-23,-4), tree_27 → north-lane green (1.8,-20.5), pot
to cottage_10 yard; west stall tucked to cottage_5 eave
(-7.6,1.2), lamp to entry north verge (-5.8,-3.2), crates to
plaza market island (1.8,6.2); banner COL 1.343 m box →
0.403 m pole (body XZ ×0.3, visual/occlusion untouched);
ground contact spots updated. Shrine sightline/corridor clear.
Proof: playthrough_ch1_3d.gd walked no-teleport PASS all
beats incl. walk_to_shrine (was FAIL), max_step 0.397 m.
Clipping audit: named pairs cottage_11×tree_25,
cottage_5×cottage_11, shrine×cottage_3, cottage_3×crates all
gone; non-chunk pairs in top-40 31→23 (raw 44→48 is
ChunkStatic/ChunkShadow audit false positives — audit tool
should exclude chunk nodes, route01 escalation stands).
Remaining real pairs: orchard canopy×canopy, cottage_6/7/8/12
×trees/neighbours, veywatch×vista — not in this ticket.

CHANGELOG: 2026-12-28 · PERF-02/ROUTE-02 ·
briarford_models · plaza draws 277→183 combined (main3d
154→109 mine), shrine walk FAIL→PASS, banner COL 1.34→0.40 m
· proof probe/playthrough/audit above · rollback: revert
briarford_models.gd hunks (pre-edit sha256 4d2914a9…, copy
was /tmp/perf02-before/, ephemeral).

QC owed: independent QC (maker ≠ QC), frozen-tree probe
rerun, Autowork, visual check LOD swap at ford edge + new
plots (capture NOT RUN), device/FPS/touch NOT RUN.
