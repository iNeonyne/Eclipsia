# Cycle6 validation — patch kept validated + capture protocol ready

Validated 2026-12-28 ~05:16 UTC against `Eclipsia-Godot/` as-is.
Nothing applied, no project file edited; patch apply-checked only
on a /tmp copy. Companion: `CAPTURE-PROTOCOL-CYCLE6.md`.

## Verdict: cycle5 patch still current; capture pack ready to run

No cycle6 patch needed. `merge-patch-cycle5.patch`
(sha256 ec8ead1a…) still applies + reverse-checks clean; its
targets unmoved since cycle4/5 (main_3d.gd mtime 04:52 UTC
sha256 fa1dc566…, npc_staging.gd 04:31). Provisional
`NPC_CELL_M=2.07` kit-parity default stands; expected bind
unchanged: 9 bound, 5 `kit_fallback:no_detailed_sprite`.

Proof this cycle (all PASS): `test_cycle6_capture.py` (44) +
`test_cycle5_ab.py` (39) + `test_cycle4_patch.py` (39) +
`test_placement_cycle3.py` + `test_npc_sprite_layer.py`.
Capture script additionally parse-checked headless in Blazium
0.9.149 (`--check-only`, /tmp stub project, project untouched):
PASS. Capture itself NOT RUN — it is post-apply by design.

## Drift since cycle5 (none blocks patch or protocol)

Tree writes after 05:15 UTC are Elyra lanes (`elyra_ch1` atlas
imports, `elyra_hd2d_16dir` parts), cast idle8dir atlas/tres
refresh (nia/maren), and `scripts/ui/ui_kit.gd` — no patch
target, staging, dialogue, manifest, or controller-canvas
change; cycle5 drift alarms all still pass. Idle8dir still has
no talk anim: do not repoint SPECS (cycle5 note stands). If the
256×384 Elyra lane replaces the 640×1024 controller before
capture, parity retune in the script must be re-derived (same
cell = automatic parity) — script warns/fails loudly if
`elyra_hd2d`/`ElyraBillboard` is absent rather than shooting a
contaminated A/B.

## Capture protocol ready (`CAPTURE-PROTOCOL-CYCLE6.md`)

One command post-apply shoots 3 cells (1.8/2.07/2.9) × 8
framings = 24 PNGs at ortho 9, HUD on, home facing forced,
Elyra parity-retuned per cell (1.687/1.940/2.717), via runtime
rebind — `NPC_CELL_M` never edited for capture, provisional
2.07 restored after. Script aborts if ortho ≠ 9 or patch not
applied; fails if any cell binds ≠ 9. Shot list covers all 9
bound NPCs (each ≤4.2 m from a rig point, machine-checked) +
kit neighbours + door + talk variant. Judge checklist + lock
procedure in protocol; screenshots to Neonyne only on ask.

## Keep-validated contract (next cycle / integrator)

Before apply re-run `test_cycle5_ab.py` + `test_cycle6_capture.py`;
if either fails, re-derive — do not edit asserts to pass.
Capture/device/touch/FPS/playtest/Neonyne verdict: NOT RUN.
