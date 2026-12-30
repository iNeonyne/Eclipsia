---
name: 3d-pixel-ui
description: UI for 3D pixel games in Blazium — hi-res UI layer over low-res 3D, pixel fonts installed (Press Start 2P, Silkscreen OFL), integer scaling, HUD/dialogue/menus readable on POCO, touch targets. Use for HUD, dialogue, menus in pixel direction.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# 3D Pixel UI (Eclipsia, candidate)

## Layer rule
3D world renders low-res (640x360) in SubViewport; UI renders at native
resolution on top. Never put dialogue/menus inside the pixel viewport —
text becomes unreadable. Pixel look for UI comes from font + chunky
panels/icons at integer scale, not from downscaling text.

## Fonts installed
`~/workspace/tools/fonts/pixel/` (Google Fonts, SIL OFL 1.1, licence
files beside fonts):
- PressStart2P-Regular.ttf — display/title, 8px grid, use integer
  multiples, no anti-aliasing mush.
- Silkscreen-Regular.ttf — HUD/labels, cleaner small text.
Candidates not installed: m5x7/monogram (CC0, itch download), Pixeloid
(OFL, dialogue family). Arabic/EN localisation: pixel fonts rarely cover
Arabic — plan fallback font for AR, test shaping early (EN+AR decision owed).

## Rules
- Integer font sizes only; Nearest filter on UI textures/icons.
- Touch targets >= ~48dp regardless of pixel chunk; HUD safe areas for
  POCO punch-hole/rounded corners.
- Dialogue box, quest markers, damage numbers: native res, pixel font,
  high contrast outline/shadow. Telegraphs in world, not UI.
- Icons: flat colour pixel icons drawn/generated at final size, QC in situ.
- Accessibility: text scale option, colourblind-safe telegraph alternative
  shape/pattern, reduce flashing.
