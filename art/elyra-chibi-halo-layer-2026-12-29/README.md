# Elyra chibi — halo separate layer, 8-dir, spring bob (2026-12-29)

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Source: `elyra-chibi-outline-1px-game-2026-12-29` cells (108x162, pivot
(54,157), 1px outline). No size variants.

## Made
- **Body no halo** `elyra_chibi_body_no_halo_8dir_108x162.png` (864x162
  transparent, S/SE/E/NE/N/NW/W/SW), cells in `cells_body_no_halo/`.
  Baked halo + black keying disc removed, detached tips dropped,
  hair-top 1px outline repaired.
- **Halo layer** `elyra_chibi_halo_8dir_108x162.png` (864x162 transparent),
  cells in `cells_halo/`. Clean full ellipse ring per direction, gold with
  purple diamond, 1px dark outline. Redrawn, not extracted: source
  front/back lower arc was hidden behind hair/black disc, so extraction
  alone was incomplete.
- **Composite** `elyra_chibi_composite_8dir_108x162.png` — halo drawn
  **behind** body so lower arc stays occluded by hair, as in source.
- **Layers** (`layers/`): 0 shadow, 1 dash afterimage, 2 halo S,
  3 body no halo S, 4 weapon daggers separate (not idle), 5 VFX slash.
  Halo/weapon/VFX/shadow never baked into body.
- **Spring bob:** idle 12f @140ms, walk 6f @120ms, run 8f @80ms, all
  8 directions (`anim/elyra_chibi_{idle,walk,run}_8dir_*frames_108x162.png`)
  + S GIF previews. Halo offsets lag body bob (idle ±1px, walk 1.6px,
  run 2.8px); per-frame offsets + spring params (stiffness 90, damping 12,
  max 3px) in `manifest.json` with per-direction halo anchors/tilts.
- Numbered proof `numbered_proof_halo_layer.png`: 1 body no halo,
  2 halo alone, 3 composite, 4 S idle spring bob. Regenerable:
  `python3 make_halo_layer.py`.

## Honest flaws
- Halo is a procedural redraw — ring thinner/cleaner than source, diamond
  still purple (lock: gold halo, diamond top; colour verdict owed).
- Hair-top repair is approximate; tiny outline nubs may remain at hair
  corners in some directions.
- Body animation still procedural whole-sprite transform, not limb redraw;
  halo bob is baked offsets, engine spring NOT RUN.
- NOT RUN: Unity import/play, arena, device/FPS/touch, user verdict.
