# Cycle7 validation — patch kept validated vs Elyra integration (no apply)

Validated 2026-12-28 ~05:25 UTC against `Eclipsia-Godot/` as-is,
while the Elyra lane was actively writing. Nothing applied, no
project file edited; patch apply-checked only on a /tmp copy.
Companion: `CAPTURE-PROTOCOL-CYCLE7.md`.

## Verdict: cycle7 patch supersedes cycle5; capture pack updated

`merge-patch-cycle7.patch` (sha256 8ec16514…) applies +
reverse-checks clean. Only change vs cycle5: `NPC_CELL_M` now
**aliases** main's `ELYRA_DISPLAY_CELL_M` (staging/layer/cycle8
hunks byte-identical, machine-checked). Expected bind unchanged:
9 bound, 5 `kit_fallback:no_detailed_sprite`. Provisional 2.07
kit-parity value unchanged; A/B lock now flips one const.

## Drift since cycle6 (the moving tree, in order)

1. **Elyra hooked in main** (main_3d.gd 05:19 UTC, sha256
   454ced73…): `_load_world()` → `_hook_elyra_hd2d()`,
   `ELYRA_DISPLAY_CELL_M := 2.07` set before add_child/bind,
   `hd2d_status` bound/missing/load_failed/no_bind_player/
   bad_crystal_count/no_player, 12-crystal enforcement with 3D
   fallback. NPC patch bind sits in `_load_world` before the
   hook — independent, no ordering change needed.
2. **Controller retargeted mid-prep** (elyra_hd2d_controller.gd
   05:21 UTC, sha256 d3f241ea…): 640×1024 Skeleton2D rig
   replaced by baked 256×384 cell, feet pivot (128,368),
   figure 349px, `ElyraBillboard`+`ElyraShards`
   AnimatedSprite3D, display default 2.07 live-rescale setter,
   `pixel_size = display/384`. Same scale/pivot contract as
   the NPC layer → aliasing the pins is now correct (it would
   have been wrong on the 1024 canvas; first cycle7 draft kept
   separate pins and was re-derived when the retarget landed).
   As-shipped Elyra figure 1.88 m = 20.9% ortho-9; cycle5
   "2.81 m / 31.3%" and cycle6 parity-as-default are dead.
3. **Cast idle8dir refreshed** alba/maren/nia (05:17–05:19):
   8 idle dirs, still no talk — SPECS not repointed.
4. **dialogue.gd rewritten** (05:21 UTC): `line_shown` signal
   and speaker counts unchanged (alba 39 / nia 29 / maren 23);
   talk forward in patch unaffected.
5. Unmoved: npc_staging.gd (c4e31a24…, since cycle4), ortho 9,
   STAGED/kit/plate/disc contracts, detailed 6 tres/198/12,
   cast manifest 256×384/y368 figure 308/262/336.

## Proof this cycle (all PASS, re-run at close)

`test_cycle7_elyra.py` (new; Elyra anchors, alias, canvas-
adaptive capture, speakers, disjoint) + `test_cycle6_capture.py`
+ `test_cycle5_ab.py` + `test_cycle4_patch.py` +
`test_placement_cycle3.py` + `test_npc_sprite_layer.py`.
Cycle5/6 suites' controller-canvas asserts fired on the
retarget (drift alarms working) and were re-derived to the
384 cell with cycle7 notes — A/B arithmetic untouched.
Capture script + const-alias additionally parse/run-checked
headless in Blazium 0.9.149 (/tmp stub, project untouched):
PASS. Capture itself NOT RUN — post-apply by design.

## Capture pack cycle7 (`CAPTURE-PROTOCOL-CYCLE7.md`)

25 PNGs (3 cells × 8 framings + as-shipped plaza regression).
Aborts unless `hd2d_status == "bound"` and ortho 9; Elyra
parity canvas-adaptive (384: display=cell, pivot untouched,
shards follow via setter; 1024: revert-guard formula; else
abort). Restores provisional bind + Elyra pin before quit.

## Keep-validated contract (next cycle / integrator)

Before apply re-run `test_cycle7_elyra.py` + `test_cycle5_ab.py`;
if either fails, re-derive — do not edit asserts to pass.
Tree was still moving at validation (dialogue/ui writes
05:21–05:24 UTC, none a patch target). Capture/device/touch/
FPS/playtest/Neonyne verdict: NOT RUN.
