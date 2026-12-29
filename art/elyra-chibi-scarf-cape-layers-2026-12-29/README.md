# Elyra chibi — scarf + cape separate layers (2026-12-29)

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Source: `elyra-chibi-halo-layer-headfix-2026-12-29` (kept as variant).

## What was made
Scarf (purple wrap + tail) and cape (dark panels + purple flame lining)
cut out of the body in all 8 directions by per-direction polygon zones +
colour masks. Arms/legs/torso are protected polygons, so the cape keeps
arm/leg occlusion holes. Body is now **no halo / no scarf / no cape**,
with a painted-under band (nearest-colour extension 3px into cape, 4px
into scarf) plus a painted neck under the wrap, so spring shifts do not
open background gaps. Fresh 1px outline on cut boundaries.

Draw order: `0 shadow, 1 dash afterimage, 2 halo, 3 cape, 4 body,
5 scarf`. Weapon/VFX excluded (user: not yet).

## Files (cell 108x162, pivot (54,157), transparent RGBA)
- `elyra_chibi_body_8dir_108x162.png` + `cells_body/`
- `elyra_chibi_scarf_8dir_108x162.png` + `cells_scarf/`
- `elyra_chibi_cape_8dir_108x162.png` + `cells_cape/`
- `elyra_chibi_halo_8dir_108x162.png` + `cells_halo/`
- `elyra_chibi_composite_8dir_108x162.png`
- `layers/`: S stack 0–5 as above.
- `anim/`: idle 12f / walk 6f / run 8f, all 8 directions + S GIF
  previews. Cape lags most (run amp 3.6px), scarf less (2.4px), halo as
  before; per-frame offsets in `manifest.json`.
- `manifest.json` (anchors, spring params, pixel counts, offsets),
  regenerable `python3 make_scarf_cape_layers.py`.
- Proof `numbered_proof_scarf_cape_layers.png`: 1 body, 2 scarf alone,
  3 cape alone, 4 composite, 5 S run spring frames.

## Verification
- All sheets 864x162 RGBA, alpha 0–255, transparent corners.
- Rest composite vs headfix composite: mean abs diff 1.57, 3,261 of
  139,968 px differ >30 (cut-boundary outline + painted-under edges);
  visually the same character at game size.

## Honest flaws
- Cut is polygon/colour-mask procedural, not hand-painted: cape upper
  shoulders behind arms partly stay in body; back cape has leg-shaped
  occlusion holes and centre strips; one small detached shard remains
  beside NE body feet.
- Painted-under/neck are flat procedural fills, visible if scarf/cape
  shift beyond the baked spring amplitudes.
- Body animation still procedural whole-sprite transform, not limb or
  cloth redraw; spring is baked offsets, engine spring NOT RUN.
- Halo diamond still purple. NOT RUN: Unity import/play, arena,
  device/FPS/touch, user verdict.
