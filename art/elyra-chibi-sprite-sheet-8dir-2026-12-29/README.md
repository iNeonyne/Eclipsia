# Elyra chibi 8-dir sprite sheet candidate

Candidate only, not final/rig-ready. Gate 1A 0/18, strictly-final art 0. No animation frames yet.

- Sheet: `elyra_chibi_sprite_sheet_8dir_512x768.png` 4096x768 transparent RGBA, 8 cells 512x768.
- Order: 1 S, 2 SE, 3 E, 4 NE, 5 N, 6 NW (mirror NE), 7 W (mirror E), 8 SW (mirror SE).
- Pivot per cell (256,744), baseline y=744, figure height 700px halo-to-feet.
- Individual cells in `cells/`, `manifest.json` with rects/pivots/mirror source.
- Source: user-supplied 5-view pixel chibi sheet; dark background keyed by colour distance + hole fill.
- Flaws: keying fringe on black outfit/cape edges, halo diamond purple, proportions ~3 heads, mirrored directions flip asymmetric details, manual alpha cleanup needed before production.
