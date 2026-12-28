# PERF-05 main draws ≤150 (Studio Production) — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker proof only; independent QC owed. Ch1 NOT ready, Gate 1A 0/2.
Budget: draws ≤120 design / >150 review / >300 ship-block incl.
shadow/UI. Device/FPS/touch NOT RUN (llvmpipe counts only).

## Diagnosis
MergedStatic plaza 25 = inn 13 + alba 11 + well 1: one surface
per distinct tex_briar_*_128 texture (merge-by-material cannot
fold distinct textures), + window/lantern emissive, + flat
roughness groups. All inn/alba/shrine UVs verified in [0,1]
(no tiling), so an atlas repack is exact.

## Changes (allowed files only)
- New atlas assets `assets/models/registry/shared/`:
  `briar_building_atlas_640.png` (+.import) — 14 briar 128px
  textures + white + white-lantern cells, 4x4 pitch 160, 16px
  wrap-replicated gutter (mip bleed = original repeat wrap);
  `briar_building_emission_640.png` (+.import) — black except
  window/lantern cells (emission energy baked /3).
  Generator: `tools/dedupe_atlas.py --briar-atlas` (extended).
  Cell pixels verified byte-exact vs source textures.
- `scenes/world/briarford_models.gd`: `_atlas_repack` folds a
  tall/swap placement's MergedStatic surfaces into the atlas,
  grouped only by material state that must differ (roughness/
  metallic/transparency/cull/shading/filter; non-baked emission
  keeps its own group, e.g. shrine crystal). Flat colours ->
  white cell, tint in vertex colours (albedo product exact).
  Window+lantern emission via emission atlas (white*tex*3).
  Aborts untouched on texture outside atlas / normal or
  emission texture / uv1 transform / UV outside [0,1].
  Per-placement node only, no cross-cell merge: exact AABB
  (same verts, custom_aabb = mesh AABB), visibility range
  (0..50 probed), shadow proxy, collision, occlusion identity
  preserved. Repacked: alba 11->2, inn 13->2, shrine 11->4,
  var_inn_sign 13->3, var_shrine_banner 11->4,
  west_battle_shrine_b1 LOD1 10->4 (same texture family,
  guard-passed). Well untouched (already 1).

## Proof (tools/perf_worst_view.gd, Xvfb/llvmpipe, 1280x720)
Before (my baseline; concurrent town-ground lane drifting):
plaza **160 = shadow 37 + UI 16 + main 107**, spawn 153,
alba_door 169, ford 113. Static plaza main 90, MergedStatic 25.
After: plaza **139 = shadow 36 + UI 16 + main 87**, spawn 126,
alba_door 142, ford 113. Main **-20** at plaza (inn -11,
alba -9; static main 90->70, MergedStatic 25->5, tris
identical 8632); spawn -27 (shrine -7 more). Shadow -1 is
concurrent-lane drift, not claimed. VRAM 87.3->90.4 MB
(atlas pair). Verdict: **PASS vs >150 review and 300
ship-block (worst 142); FAIL vs ≤120 design.**
Visual: plaza capture before/after inspected — inn/alba/
shrine textures, sign, windows, thatch/tile/slate correct;
ground colour diff in captures is the concurrent town-ground
lane (authored_dressing edited mid-run), not this lane.
Occlusion probe: inn/alba fade alpha 0.22 on both surfaces +
restore PASS. Playthrough_ch1_3d: all beats PASS incl.
walk_to_shrine/alba (collision unchanged). Full Autowork
NOT RUN.

CHANGELOG: 2026-12-28 · PERF-05 · briar atlas repack ·
plaza main 107->87, total 160->139, worst 169->142
(llvmpipe probe) · proof above · rollback: revert
briarford_models.gd atlas hunks (pre-edit sha256 541b40ad…,
copy was /tmp/perf05-before/, ephemeral), delete the two
atlas PNGs+.import, revert dedupe_atlas.py --briar-atlas.

QC owed: independent QC (maker ≠ QC), frozen-tree rerun
(town-ground lane was live), full Autowork, Neonyne look
verdict (window/lantern glow via emission atlas), device
FPS/touch/readability NOT RUN.
