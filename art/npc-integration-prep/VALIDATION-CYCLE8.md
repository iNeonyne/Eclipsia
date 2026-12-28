# Cycle8 validation — patch kept validated, char-scale cross-check (no apply)

Validated 2026-12-28 ~05:28 UTC against `Eclipsia-Godot/` as-is.
Nothing applied, no project file edited; patch apply-checked only
on a /tmp copy. No cycle8 patch: cycle7 patch is still current.

## Verdict: cycle7 patch stands; 1.8 m recorded as A/B input only

`merge-patch-cycle7.patch` (sha256 8ec16514…) applies +
reverse-checks clean. All patch targets hash-identical to cycle7
validation (main_3d.gd 454ced73…, npc_staging.gd c4e31a24…,
test_cycle8_integrator.gd e84110ac…). Expected bind unchanged:
9 bound, 5 `kit_fallback:no_detailed_sprite`. Provisional pin
unchanged: `NPC_CELL_M := ELYRA_DISPLAY_CELL_M` = 2.07.

## Drift since cycle7 (~05:25 UTC)

1. **Char-scale lane settled snapshot** (`char-scale-256x384/`,
   05:25–05:26 UTC): same 256×384/y368 contract, but proposes a
   **1.8 m cell standard** (pixel_size 0.0046875, cell = 20.0%
   ortho-9, Elyra 350px → 1.64 m = 18.2%, playbook 18–22% band
   floor). This conflicts with the provisional 2.07 kit-parity
   pin: at 1.8 bound cast stand 13–15% below remaining kit
   bodies (alba 1.44 vs kit 1.66, nia 1.23 vs 1.45, maren 1.58
   vs 1.82 — cycle5 finding, re-derived in test). **Not adopted
   silently**: 1.8 was already A/B candidate #1; the cycle7
   capture pack (3 cells × 8 framings + as-shipped, 25 PNGs)
   is exactly the evidence needed. Lock = capture + Neonyne
   verdict, then flip the one aliased const.
2. **Figure cross-check**: char-scale manifest body_h_px agrees
   with SPECS for shrine_keeper 338 / guard_captain 352 /
   innkeeper 330 / scout_cartographer 322 / messenger_boy 258 /
   alba 308 / nia 262; maren 338 pre-squash → 336 in-patch.
   Two 1px deltas, plate-height only, no patch change: smith
   manifest 325 vs SPECS 326 (5.4 mm @2.07), Elyra manifest 350
   vs controller 349.
3. **Townsfolk normalized frames exist** (millow_repairer 325 /
   ford_trader 313 / villager_woman 322 / villager_man 328 /
   villager_child 215, single frames in char-scale lane) — no
   idle/talk SpriteFrames, nothing in tree, SPECS paths stay
   empty: 5 kit_fallback unchanged by design. If that lane
   later ships SpriteFrames, enabling them is a SPECS-only
   change (paths + figure_px above), no layer redesign.
4. Tree writes since cycle7 were imports/combat/ui/town lanes;
   no patch target moved. Boss/brute hierarchy exception in
   char-scale lane does not touch NPC rows.

## Proof this cycle (all PASS, re-run at close)

`test_cycle8_scale.py` (new; target hashes, apply/reverse,
pin-not-moved, manifest cross-check, 1.8-vs-2.07 arithmetic,
townsfolk fallback, disjoint) + `test_cycle7_elyra.py` +
`test_cycle6_capture.py` + `test_cycle5_ab.py` +
`test_cycle4_patch.py` + `test_placement_cycle3.py` +
`test_npc_sprite_layer.py`. No asserts re-derived this cycle.

## Keep-validated contract (next cycle / integrator)

Before apply re-run `test_cycle8_scale.py` + `test_cycle7_elyra.py`;
if either fails, re-derive — do not edit asserts to pass. Apply
prerequisites unchanged (patch header: copy layer + detailed
assets, no sed). Capture/device/touch/FPS/playtest/Neonyne
verdict: NOT RUN.
