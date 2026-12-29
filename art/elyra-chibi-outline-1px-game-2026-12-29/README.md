# Elyra chibi — 1px outline at game size, layers, walk/run (2026-12-29)

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Redo of `elyra-chibi-outline-layers-anim-2026-12-29` (6px master outline,
too thick) — old set kept as variant.

## Made
- **Outline: exactly 1px at game size.** Sheets are native game size:
  cell 108x162, figure 149px tall incl. outline, pivot (54,157),
  deep violet-black `(26,10,48)`, 1px external band (3x3 dilation minus mask).
  Sheet `elyra_chibi_8dir_outline1px_108x162.png` (864x162 transparent,
  S/SE/E/NE/N/NW/W/SW), cells in `cells_outline/`.
- **Layers** (`layers/`, draw order in `manifest.json`): 0 shadow,
  1 dash afterimage S, 2 body outline 8-dir, 3 weapon daggers separate
  (not in idle), 4 VFX slash arc separate. Never baked into body.
- **Animation:** S walk 6f @120ms, S run 8f @80ms + GIF previews at game
  size, then all 8 directions (`anim/elyra_chibi_walk_8dir_6frames_108x162.png`
  648x1296, `anim/elyra_chibi_run_8dir_8frames_108x162.png` 864x1296,
  direction-major rows). Transparent, pivot (54,157) every frame.
- Numbered proof `numbered_proof_outline1px_layers_anim.png`, single game
  scale, no size variants. Regenerable: `python3 make_outline_1px_game.py`.

## Honest flaws
- Animation is procedural whole-sprite transform (bob/sway/rotation/squash/
  lower-body shift) — NOT true limb redraw; legs/arms do not stride
  independently, cape/scarf do not lag as cloth.
- Game-size downscale softens detail (gold trim, halo diamond purple);
  source keying fringe may remain inside the 1px outline.
- Weapon/VFX are simple scaled layer candidates, not hand-matched per frame.
- NOT RUN: Unity import/play, arena, device/FPS/touch, user verdict.
