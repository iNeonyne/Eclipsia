# PERF lane — performance/truth failures — 2026-12-28

Bound commit: `ead539c` + uncommitted Gate1A code fixes (untouched by
this lane) + this lane's edits below. Engine: Blazium 0.9.149.
No asset edits, no `.import` staging, no commit/push, no APK.

## 1. Autowork sole failure: 127 vs 136 — TEST STALE, fixed

`test_cycle5_integrator.gd::test_plaza_draw_calls_within_budget`
pinned `merged_instances == 127` (cycle5 era). Evidence it is a
stale pin, not a placement regression:

- Truth log: `BRIARFORD_MODELS placed=136 col_converted=104
  merged=136->295 occluders=90` — every placement is folded.
- In `briarford_models.gd::_flush_merges` (read-only here),
  `merged_instances` increments once per placement in both the
  repeated-group branch (`+= group.size()`) and the unique branch
  (`+= 1`), so `merged == placed` by construction; a merge drop
  would show as merged < placed, which is not the case.
- The extra placements are authored content in `_outskirts()`:
  variant cottages/stalls/trees/fences, battlefield-approach
  dressing, lamps/route markers — added after cycle5.
- Budgets still pass with 136: plaza `total_est=69` (design tier
  ≤120), town probe route PASS 174 steps / 0 blocked / 0 visible
  placeholders (truth logs 07/08).

Fix (`game/tests/gdscript/test_cycle5_integrator.gd`): pin 136 and
add the `merged == _placed` no-drop invariant, so any future
placement change still fails loudly with a clear reason.

## 2. Residency FAIL — top offenders (audit model, RGBA MiB)

Worst resident 1,368.15 MiB pre-import / 2,063.85 post-import vs
80 hard. The audit's "always resident" bucket is every shipped
non-registry texture; the real problem is that multiple alternate
character sets ship together and nothing streams character pages.
By directory (shipped): `elyra_ch1` 622.45 (115 files),
`cast_ch1` 236.25, `elyra_hd2d_volume` 141.06,
`elyra_hd2d_8dir` 120.06, `elyra_hd2d_16dir` 105.12,
`npc_detailed_ch1/sprites_y368` 81.75, `elyra_lane3_256` 24.06.
Registry/town textures are small (briarford 4.19, worst region
2.44) — town streaming is not the offender.

Concrete offenders:

| Offender | Size | Fix (needs owner approval) |
|---|---|---|
| Preview/capture sheets shipped: `elyra_ch1_preview.png` 22.43, `preview_cycle4_run_dash.{jpg,png}` 20.06×2, `elyra_ch1_engine_capture.png` 12.00 | 74.55 MiB | `export_presets.cfg` exclude_filter += `*preview*`, `*engine_capture*` (config text) |
| 63 images with no `.import` (invisible pre-import, shipped post-import): 4× cast `*_core8dir_atlas.png` 72.00 (4096×4608), 7× cast8dir/core8dir 30.00, `atlas_cycle4.png` 25.02, combat_cycle5 odd pages, preview_cycle5 10.34×2 | 695.70 MiB RGBA | Decide per set: commit `.import` (asset-adjacent) for runtime-referenced `.tres` atlases, export-exclude candidate/preview sets; split >2048 pages |
| 49 mipmapped 2D pages, all `elyra_ch1` atlas/emissive/shadow/shards (audit previously showed only 3) | 564.01 MiB pages, ~188 MiB mip overhead est. | `.import` `mipmaps/generate=false` ×49 (text, asset-adjacent) |
| 3 unmipmapped model textures: `briar_building_atlas_640`, `briar_building_emission_640`, `ground_detail_grass_bright_512` | small | `.import` `mipmaps/generate=true` ×3 |
| 52 shipped pages >2048 (mostly 1024×3072 / 1536×3072 elyra_ch1 action pages ×4 layers) | — | Repack/split pages ≤2048 (asset work) |
| Duplicate waste 123.23 MiB RGBA / 10.32 MiB file bytes: 6 identical elyra shadow pages (60.00), 3 identical attack body pages (24.00), idle=talk shards (12.00) = 96.00 of it | 123.23 MiB | Dedupe to one canonical + repoint manifest/`.tres` refs (asset work) |
| Alternate Elyra sets co-shipped (elyra_ch1 + hd2d_8dir + hd2d_16dir + hd2d_volume + lane3) | ~1,012 MiB combined | Pick shipping set, export-exclude the rest (config + canon decision) |

None of the above was staged: `.import`/`export_presets.cfg`/asset
changes need Neonyne approval per lane scope.

Code-side fix landed instead (`game/tools/residency_audit.py`):
FAIL details now carry true counts (`mipmapped2d_count=49`,
`oversize_count=52` — previously `[:3]` samples read as totals),
plus two new checks `no_preview_capture_shipped` and
`no_missing_import_images`, and `top_always`/`missing_import_*`
in the JSON line. Result: 7/15 PASS (was 7/13) — same underlying
FAILs, no longer understated. Log: `logs/01-residency-after.txt`.

## 3. Cold import timeout — raised, justified

Truth rerun: cold import timed out at 600 s at ~94% reimport,
resume finished in ~16 s ⇒ cold ≈ 615 s on this machine.
`run_blazium.sh import` allowed 300 s (could never pass cold) →
1200 s. `proof_ladder.sh` allowed 600 s for every rung →
IMPORTED rung 1200 s, others unchanged. Warm imports still exit
in seconds; the timeout is a ceiling, not a wait.

## Verification

- `bash -n` both shell scripts: PASS.
- `residency_audit.py`: FAIL 7/15 (expected — offenders above are
  owner-gated), log `01`. `--mutations`: PASS (checks can fail),
  log `02`.
- Targeted cycle5 before import completed: FAIL on missing
  `.godot/imported/*.ctex` (parallel lanes' 300 s imports had
  been killed mid-cache), log `03` — cache state, not the test.
- `run_blazium.sh import` (new 1200 s ceiling): PASS, resume
  2m30s, log `04`. Side effect: the 63 missing `.import` files
  now exist untracked in the tree (generated by parallel lanes'
  imports + this resume). Not staged; owner decides commit vs
  delete + export-exclude.
- Targeted cycle5 after import: **PASS** — 5 tests, 44 passing
  asserts, 0 failing, `placed=136 merged=136->295`, log `05`.
  Note: parallel lanes were editing other scripts during this
  run, so this binds to the live tree, not frozen ead539c; the
  136 count matches the frozen truth log exactly.
- Full Autowork suite, device/FPS, APK: NOT RUN (out of lane
  scope / owner-gated).
