# Lane F — Elyra Cainos variant 3 (elegant) clean, resume cycle 1

Candidate keyframe only. User look verdict owed before any 8-direction set.
No credit/PixelLab spend, no generation, existing frame only, no publish/push/delete.

Source: `~/workspace/your_files/elyra-cainos-style/elyra_cainos_variant3.png` (531x1182)
Script: `clean_variant3.py` (this folder). Palette/holes data: `palette_and_holes.json`.

## Outputs (~/workspace/your_files/elyra-cainos-style/)
- `numbered_elyra_cainos_variant3_cleaned.png` — numbered proof sheet, visually read/verified
- `elyra_cainos_variant3_cleaned_native.png` — 531x1182, 32 colours, binary alpha
- `elyra_cainos_variant3_cleaned_48px.png` (23x48), `_64px` (30x64), `_96px` (44x96), `_150px` (68x150)

## Method
- Holes: 120 enclosed white-keying components (480px, each <=150px) in hair/eye
  highlights filled by nearest-opaque inpaint. 4 legit enclosed gaps kept
  transparent: halo interior 5242px, between legs 2791px, arm/dress gaps 728+437px.
  Post-check: native enclosed transparent components = exactly those 4.
- Palette-lock: Cainos Basic sampled (TX Player/Props/Struct/Grass/Stone):
  dominant outline/shadow #311512, browns #4F2913, warm greys #878379/#665F58,
  muted saturation, no pure white/black. Locked 32-colour palette = outline/browns
  exact Cainos + hue-family ramps sampled from source identity regions, softened to
  Cainos range. (First median-cut attempt washed gold/crimson out — rejected, redone.)
- Game sizes: premultiplied downscale, alpha threshold (binary 0/255), palette snap,
  true 1px #311512 outline ring inside target height.

## Checks
- Holes: PASS (0 small enclosed holes remain; legit gaps preserved)
- Outline: PASS (1px ring at 48/64/96/150, binary alpha, verified on sheet panel 3 x3)
- Palette: PASS (32 colours native, 26-32 at game sizes, all from locked palette)
- Identity: PASS at native/96/150 (white bob, crimson eyes, gold halo+diamond, purple
  scarf, black dress, split cape purple flame lining, arms visible, thigh boots, one
  waist gem, no weapon/VFX, ~3.5 heads unchanged). At 48px eyes/gem barely read —
  inherent to size, noted not hidden.
- User look verdict: NOT RUN (owed). 8-direction set: NOT RUN (gated on verdict).
  In-engine/device: NOT RUN.
