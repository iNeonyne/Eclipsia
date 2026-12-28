# Cycle5 validation — patch vs moving tree + A/B pack (read-only)

Validated 2026-12-28 ~08:14 +03 against `Eclipsia-Godot/` as-is.
Nothing applied, no project file edited; patch apply-checked only
on a /tmp copy. Companion: `AB-CELL-HEIGHT-CYCLE5.md`.

## Verdict: cycle4 patch still applies; cycle5 patch supersedes it

`merge-patch-cycle5.patch` = cycle4 hunks byte-identical except
`NPC_CELL_M 2.9 → 2.07` provisional kit-parity default + corrected
comment (2.9 was the Elyra controller's 640×1024-canvas,
ortho-12-era display height copied onto a 384 cell at ortho 9 —
+40% vs kit neighbours; see A/B pack). `git apply --check` +
apply + reverse-check PASS on current-tree copy.
Proof: `test_cycle5_ab.py` PASS (39) + `test_cycle4_patch.py`
PASS (39, cycle4 patch also still applies) +
`test_placement_cycle3.py` PASS + `test_npc_sprite_layer.py` PASS.

Tree state at validation (patch targets unmoved since cycle4):
main_3d.gd mtime 04:52 UTC sha256 fa1dc566…, npc_staging.gd
04:31 c4e31a24…, test_cycle8 04:37 e84110ac…, prep layer
9901d0f0…. Patch NOT in tree: no `NpcSpriteLayer` in main, no
`scripts/world/npc_sprite_layer.gd`, no `assets/npc_detailed_ch1/`.

## Moving-tree drift found (none blocks the patch)

1. **Cast idle8dir landed** (~05:09–05:12 UTC, during cycle5):
   `cast_ch1/{alba,nia,maren,…}_idle8dir_spriteframes.tres`,
   256×384 cells, `idle_<dir>`×8, **no talk anim**. Patch flip
   mode on the existing idle/talk tres is unaffected. Option for
   integrator later: cast sector8 needs idle+talk contract —
   idle8dir alone fails layer validation atomically (by design);
   merging talk into idle8dir tres is a cast-lane follow-up,
   not a patch change. Do not repoint SPECS paths at idle8dir.
2. **Elyra 256×384 lane in tree** (`assets/characters/elyra_ch1/`,
   cell 256×384 baseline 368, still rewriting 05:11–05:12):
   if it replaces the 640×1024 controller, NPC/Elyra parity =
   same cell const, no conversion. Until then parity table in
   A/B pack applies; controller still 2.9 @ cam-12 comment.
3. Re-verified unchanged: STAGED 8, CULL/kit/plate/disc
   contracts, dialogue speakers (alba 39/nia 29/maren 23 +
   elyra/stage/repairer/trader), cast manifest cell [256,384]
   ground 368 figure 308/262/336, detailed 6 tres / 198
   sprites_y368 / 12 portraits, no class_name collision,
   `RegionModels._apply_range` signature, ortho-9 lock,
   greybox door 1.7 m, kit heights 1.62–1.82 (child 1.08).

## Keep-validated contract (next cycle)

Re-run `test_cycle5_ab.py` before any apply: its anchor asserts
(ortho, door, kit heights, manifest, controller canvas/display,
detailed counts, not-applied checks) fail loudly if the tree
moves under the patch or the A/B arithmetic. If it fails,
re-derive — do not edit asserts to pass. Expected bind after
apply unchanged: 9 bound, 5 `kit_fallback:no_detailed_sprite`.
Capture/device/touch/FPS/playtest/Neonyne verdict: NOT RUN.
