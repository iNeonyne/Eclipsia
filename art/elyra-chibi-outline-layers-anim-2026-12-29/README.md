# Elyra chibi — outline, layers, walk/run start (2026-12-29)

Candidate only, not final, Gate 1A 0/18, user look verdict owed.

## Made
- **Outline:** 6px master external silhouette band, deep violet-black
  `(26,10,48)`, alpha <40 fringe cleaned, on all 8 directions.
  Sheet `elyra_chibi_8dir_outline_512x768.png` (4096x768 transparent,
  cells 512x768, pivot (256,744) per cell), cells in `cells_outline/`.
- **Layers** (`layers/`, draw order in `manifest.json`):
  0 shadow ellipse at pivot, 1 dash afterimage (S silhouette tint),
  2 body outline 8-dir, 3 weapon crystal daggers separate (not in idle),
  4 VFX slash arc separate. Weapon/VFX/shadow never baked into body.
- **Animation start:** S walk 6 frames @120ms and S run 8 frames @80ms
  first (`anim/S_walk_*`, `anim/S_run_*`, GIF previews), then same rows
  for all 8 directions (`anim/elyra_chibi_walk_8dir_6frames_512x768.png`,
  `anim/elyra_chibi_run_8dir_8frames_512x768.png`, direction-major rows
  S/SE/E/NE/N/NW/W/SW). Transparent, pivot (256,744) every frame.
- Numbered proof `numbered_proof_outline_layers_anim.png`, single scale,
  no size variants. Regenerable: `python3 make_outline_layers_anim.py`.

## Honest flaws
- Animation is procedural whole-sprite transform (bob, sway, rotation,
  squash, lower-body shift) — NOT true limb redraw. Legs/arms do not
  stride independently; cape/scarf do not lag as separate cloth.
  It is a timing/motion start to judge in arena, not production animation.
- Outline is a uniform silhouette band; internal detail lines unchanged,
  narrow gaps (legs/cape) may partially fill.
- Weapon daggers and slash arc are simple drawn layer candidates,
  not matched to hand positions per direction/frame.
- Source fringe from keying may remain inside the outline; halo diamond
  still purple; proportions ~3 heads.
- NOT RUN: Unity import/play, arena, device/FPS/touch, user verdict.

## Next
Judge S walk/run GIFs; if motion direction is right, redraw true limb
frames (or rig parts) per direction, hand-match weapon layer, then
idle/dash/attack rows.
