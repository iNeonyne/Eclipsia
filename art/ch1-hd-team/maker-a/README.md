# Maker A — Ch1 HD detailed pixel final-candidates

Extracted from approved concept sheet A (same sheet as approved shrine/house),
flood-fill background removal, NEAREST resize to 512 tall. No regeneration
needed — extraction quality matched the approved set.

- 04_marble_gate.png — 353x512, arch interior transparent, hanging navy banner w/ red cross
- 05_navy_banner_red_cross.png — 173x512, tattered hole transparent, gold finial
- 06_marble_column.png — 172x512, cracked white marble, ivy
- Briarford house: verified existing at ../ch1-final-10-v2/02_briarford_house.png
  (472x512 RGBA, transparent, no semi-alpha) — not copied.
- preview_maker_a_dark_light.png — dark + light rows, feet aligned
- metadata.json — size, pivot foot 0.5/0.02, PPU128 suggested, world height 4.0u
- extract_maker_a.py — reproducible extraction

Status: final-candidate pending Neonyne verdict. Not integrated into Unity,
not published, not in Final Assets Space yet.
Import: Point filter, no compression, pivot (0.5, 0.02), PPU 128.

## QC fix 2026-12-26
- All three: +16px transparent padding (was 0px L/R margin). Sizes/pivots in metadata.json (measured footprint centre).
- Gate: hanging centre banner removed — arch opening fully clear, gate reads passable. Heraldry via 05 banner prop.
- Declared heights (QC, pending coordinator scale table): gate 4.0u, banner 2.6u, column 3.0u. Art density unchanged.
- Do not re-run extract_maker_a.py without re-applying this fix (it would restore clipping/banner).
