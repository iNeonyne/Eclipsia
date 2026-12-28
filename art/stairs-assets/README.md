# Eclipsia stairs assets — candidate, not final

New dedicated stairs pack for vertical level design (terraces / height bands),
filling gaps beside the existing candidate stone straight/corner, interior
wooden, snow and moss stairs in `city-world-assets/`. Pure 2D isometric HD
pixel art, transparent PNG, hard alpha, **256 PPU**, bottom-centre pivot
(`[0.5, 0]`) for foot-Y sorting. Not integrated into Unity; no APK/publish.

## Height bands
Stairs are routes between height bands, not props. **1 band = one terrace
level** in greybox (nominal ~0.9 world-unit vertical rise — tune to the real
controller metrics before art-locking a map; sprite height includes isometric
depth projection and is not the literal rise). Each asset in `manifest.json`
declares `height_band_rise` (+0.5 doorstep, +1 terrace, +2 upper terrace,
+3 watchtower balcony, -1 cellar descent), purpose and a
footprint/collision note (walkable flight vs blocking parapets/plinths/rubble).

Greybox first: prove the band change, landing clearance, foot-box collision
and sorting walk-test with neutral blocks, then drop the matching stair in.
Entry is at the front-bottom of each sprite; flights ascend to the back/top
except the cellar stairs, which descend through the arch, and the switchback,
whose upper flight turns 180 degrees at the landing.

## Palette rules applied
White crystals only (sanctuary + cleansed sprouts). Purple = corruption only
(`stairs_corrupted_edge_purple.png`, edges/cracks; centre stays climbable).
Muted red = heraldic runner only (marble processional). Navy = church/route
banner only (bifurcated plaza centre landing).

## Assets (12)
| File | Size px | World w×h (u) | Rise |
|---|---|---|---|
| stairs_wooden_narrow_exterior.png | 384×512 | 1.50×2.00 | +2 |
| stairs_marble_processional_wide.png | 896×894 | 3.50×3.49 | +2 |
| stairs_ruined_broken_stone.png | 640×642 | 2.50×2.51 | +1 |
| stairs_grass_earth_terrace.png | 768×761 | 3.00×2.97 | +1 |
| stairs_sanctuary_shrine_crystal.png | 640×651 | 2.50×2.54 | +1 |
| stairs_shop_porch_small.png | 510×338 | 1.99×1.32 | +0.5 |
| stairs_watchtower_steep_balcony.png | 448×692 | 1.75×2.70 | +3 |
| stairs_cellar_stone_descending.png | 640×664 | 2.50×2.59 | -1 |
| stairs_switchback_landing_stone.png | 768×1107 | 3.00×4.32 | +2 |
| stairs_corrupted_edge_purple.png | 640×642 | 2.50×2.51 | +1 |
| stairs_cleansed_flower_white_crystal.png | 640×653 | 2.50×2.55 | +1 |
| stairs_bifurcated_plaza_navy_banner.png | 896×712 | 3.50×2.78 | +2 |

See `contact-sheet.png` (alternating dark/light panels) and `manifest.json`.

## QC (measured)
- Semi-transparent pixels: **0** in all 12 (hard alpha threshold after keying).
- Cyan key-colour leak: **0** px in all 12 after despill/cleanup.
- Purple pixels: only in the corrupted stairs (15,491 px); **0** in all others.
- Navy/blue: only the bifurcated banner by design (8,416 px); ≤65 px shadow
  noise elsewhere. The shop porch's floating generated awning was removed in
  extraction, leaving clean steps/threshold/pots.
- Visually inspected on dark and light panels; all read as climbable routes
  with a clear entry, flight and landing/top.

## Caveats
Candidate only — no in-engine sorting/collision/playtest proof yet, so not
final and not for the Final Assets Space. Bottom-centre pivot is the trimmed
sprite centre; for wide/asymmetric pieces (bifurcated, switchback, ruined)
verify entry alignment against the greybox footprint when integrating.
Watchtower/wooden flights are steep: treat as authored vertical routes
(slow/climb feel or gated shortcut), not normal walk slopes, until controller
metrics say otherwise.
