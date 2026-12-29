# Elyra chibi sprite sheet candidate

Candidate only, not final/rig-ready. Gate 1A 0/18, strictly-final art 0.

- Sheet: `elyra_chibi_sprite_sheet_4dir_512x768.png` 2048x768 transparent, 4 cells 512x768: 1 front S, 2 side W, 3 side E, 4 back N.
- Pivot per cell (256,744), baseline y=744, figure height 700px halo-to-feet.
- Individual cells in `cells/`, manifest.json with rects/pivots.
- Source: concept candidate front/sides/back image; dark background keyed by colour distance + hole fill.
- Flaws: keying fringe on black outfit/cape edges, no diagonals (SE/NE), no animation frames, proportions ~3 heads, halo diamond purple, manual alpha cleanup needed before production.
