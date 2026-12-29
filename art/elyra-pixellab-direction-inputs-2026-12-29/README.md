# Elyra 8-direction PixelLab inputs (candidate, not final)

User direction 2026-12-29: art like reference
`workspace/user/files/1000536793_35_sc5o.png` for all directions PixelLab
needs, **each direction in 1 separate image**.

## Files (transparent RGBA, 128x128, feet pivot (64,122), whole sprite, no layers)

| # | Dir | File | Provenance |
|---|-----|------|------------|
| 1 | S | `south.png` | authored (16dir sheet) |
| 2 | SE | `south-east.png` | authored |
| 3 | E | `east.png` | authored |
| 4 | NE | `north-east.png` | authored |
| 5 | N | `north.png` | authored |
| 6 | NW | `north-west.png` | mirror of NE |
| 7 | W | `west.png` | mirror of E |
| 8 | SW | `south-west.png` | mirror of SE |

- `numbered_proof_8dir.png` — numbered 1-8 proof, dark bg + S/E/N/W light-bg
  transparency strip, red feet-pivot tick.
- `manifest.json` — size/pivot/bbox/provenance/SHA-256 per direction.
- `make_direction_inputs.py` — regenerable, no PixelLab spend.

## How made / fixes

- Primary source: `../elyra-chibi-16dir-whole-sprite-2026-12-29/`
  standing sheet rows S/SE/E/NE/N/NW/W/SW (authored + mirrors), which matches
  the reference: white bob, crimson eyes, purple scarf, black dress, split
  cape panels with purple flame lining, bare upper arms/long gloves, thigh
  boots, arms visible, no weapon/VFX.
- PixelLab 8dir set (`../elyra-pixellab-8dir-2026-12-29/fixed/`) used as
  128x128 canvas/pivot cross-check only; its pixels were not used because its
  cape was a solid bell and proportions were weaker than the reference.
- Halo: old halo erased and redrawn every direction — complete thin gold
  ellipse (slight tilt on diagonals/sides, mirrored consistently) with a
  diamond at top centre, gold border + purple centre as in the reference.
- Cape: split panels preserved; purple flame lining brightened so it reads
  at 128px. No solid-bell cape.
- Downscale 108x166 cell -> 81x125 (BOX), alpha binarized (0 semi-transparent),
  feet aligned to pivot baseline y=122 in every direction, halo top y=2
  (no clipping), transparent RGB cleared.

## PixelLab use (not run, no spend)

PixelLab `create_character` v3 + reference: `south.png` as
`reference_image_url` (must face straight-on), the other 7 as
`direction_images` keyed `south-east/east/north-east/north/north-west/west/
south-west`, same 128x128 canvas, `view="high top-down"`, `n_directions=8`.
Per PixelLab docs each supplied direction is an import charge (0.25 gen) —
confirm exact cost and get user approval before any call. Native PixelLab is
4/8 directions only; 16 would be derived in-betweens.

## Honest flaws / NOT RUN

Candidate only, not final: Gate 1A 0/18, strictly-final art 0, user look
verdict owed. NW/W/SW are mirrors (alpha pixel-identical flipped; halo diamond redrawn symmetric) (scarf tail/halo tilt flip).
~3-head proportions (reference is taller); gold trim/waist gem small at
128px; NE/NW/N back cape centre split reads weaker than front panels;
scarf tail is a straight purple stripe front/diagonal. PixelLab import,
Unity/device/FPS/touch/playtest NOT RUN. No weapon/VFX. No push.
