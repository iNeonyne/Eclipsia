# Elyra chibi — halo layer, head-top fix (2026-12-29)

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Fixes `elyra-chibi-halo-layer-2026-12-29` (kept as variant).

## Defect
Removing the baked halo disc sliced the hair dome flat at y=24 across
~20px in every direction and left small dark outline nubs at the top
corners (SE/E/SW) — the head looked like a piece was missing from the top.

## Fix
- Rounded hair dome cap rebuilt per direction: parabola peak hair y=22
  (1px outline y=21), merging into existing side hair tops.
- Cap fill sampled from the hair column below so strands continue upward;
  dark nubs and the old flat outline row cleared; fresh 1px outline on
  the cap only.
- Halo layer, spring bob offsets and walk/run transforms unchanged.

## Files (cell 108x162, pivot (54,157), transparent RGBA)
- `elyra_chibi_body_no_halo_8dir_108x162.png` (864x162) + `cells_body_no_halo/`
- `elyra_chibi_halo_8dir_108x162.png` + `cells_halo/` (halo behind body)
- `elyra_chibi_composite_8dir_108x162.png`
- `layers/`: 0 shadow, 1 dash afterimage, 2 halo S, 3 body no halo S.
  Weapon/VFX not included yet (user).
- `anim/`: idle 12f / walk 6f / run 8f, all 8 directions + S GIF previews.
- `manifest.json`, regenerable `python3 make_headfix.py`.
- Proof `numbered_proof_headfix.png`: 1 body, 2 composite, 3 S idle bob,
  4 head zoom before/fixed (S/SE/E/N).

## Honest flaws
- Cap fill is strand-sampled procedural repair, smoother than hand-drawn
  hair; E/W top curve has a slight step at game size.
- Body animation still procedural whole-sprite transform, not limb redraw;
  halo bob is baked offsets, engine spring NOT RUN.
- Halo diamond still purple (lock colour verdict owed).
- NOT RUN: Unity import/play, arena, device/FPS/touch, user verdict.
