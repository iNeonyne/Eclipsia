# Eclipsia Ch1 ART — 256 PPU pure-2D candidates — 2026-12-26

Skills: `eclipsia_game_dev`, `game_making_workflow`, `level_design` +
`PIXEL_ART_PRODUCTION_BIBLE.md` + `PIXEL-ART-UNITY-PIPELINE.md`.
Story-linear branches; no placeholders added; no APK/publish/GitHub.
**Status: 16 new CANDIDATES, 0 new final.** Final is decided by
independent QC (consistency + measured rubric + in-engine playtest,
device where applicable), maker ≠ checker — this pass is maker-side
evidence only. Legacy 48/128 PPU assets remain in place, untouched;
nothing here is an upscale of a legacy sprite.

## What was re-authored (conceptually, from legacy subjects)

Four newly authored 2×2 sheets (city / world / interior / tiles),
source kept in `ArtSource256/ch1_256_sheet_*.webp`, processed by
`Tools/author_ch1_art256.py`: magenta key, largest-component cleanup
(neighbour-quadrant fragments removed — caught on contact sheet),
hard alpha, 160-colour palette quantization (tiles 128), declared
canvas at **256 PPU**, foot pivot (0.5, 0.02), tiles exact
**512×256** 2:1 diamond with centre pivot. Import: Sprite, point
filter, no mipmaps, no compression (verified in `.meta` after a real
Unity import — Unity preserved PPU 256 / filterMode 0 on all 16).

| Asset | Canvas px | World u | Legacy subject |
|---|---|---|---|
| ENV_BriarfordHouse_256 | 896×896 | 3.5×3.5 | briarford_house_hd |
| ENV_AlbaHouse_256 | 832×768 | 3.25×3.0 | alba_house_hd |
| ENV_MarketStall_256 | 896×768 | 3.5×3.0 | briarford_market_stall_hd |
| ENV_VillageWell_256 | 768×896 | 3.0×3.5 | briarford_well_hd |
| ENV_AncientTree_256 | 832×960 | 3.25×3.75 | ancient_tree_hd |
| ENV_MarbleWallBroken_256 | 832×640 | 3.25×2.5 | marble_wall_hd |
| ENV_NavyBanner_256 | 512×1024 | 2.0×4.0 | navy_banner_hd |
| ENV_VillageShrine_256 | 768×640 | 3.0×2.5 | village_shrine_hd |
| ENV_AlbaHearth_256 | 832×768 | 3.25×3.0 | alba_hearth_hd |
| ENV_AlbaTable_256 | 832×640 | 3.25×2.5 | alba_table_hd |
| ENV_AlbaBed_256 | 832×640 | 3.25×2.5 | alba_bed_hd |
| ENV_AlbaShelves_256 | 640×896 | 2.5×3.5 | alba_shelves_hd |
| TIL_Grass_256 / TIL_DirtRoad_256 / TIL_MarblePlaza_256 / TIL_Floorboards_256 | 512×256 | 2.0×1.0 | tile_hd_* |

Files: `Assets/Presentation/Production256/*.png` (source-side) +
byte copies `Assets/Resources/Production256/*.png` (loadable as
`Production256/<name>`), `manifest_256.json` in both, capture tool
`Assets/Editor/Art256Screenshot.cs` (new disjoint file; no code/map
data owned by other teams was edited).

## Proof (maker-side)

- `python3 Tools/validate_ch1_art256.py` → **PASS 16 assets, 0 fails**
  (`Docs/ch1-256-qc.json`): semi-alpha 0 on all, magenta residue
  0.0%, vivid purple 0.0%, bright red 0.0%, ≤160 colours, canvas/PPU/
  filter/mipmap/compression meta checks, tiles exactly 512×256.
- Contact sheets on white/dark/marble/battlefield:
  `Docs/ch1-256-contact-{white,dark,marble,battlefield}.png` —
  silhouettes hold on white and dark; shrine crystal reads white,
  no purple corruption language anywhere.
- Tile 3×3 repeat: `Docs/ch1-256-tiles-3x3.png`.
- **Real Unity screenshots** (2400×1080, exit 0, xvfb batchmode,
  staged in-engine at declared world sizes, capture-only):
  `Docs/ch1-256-unity-city.png`, `Docs/ch1-256-unity-interior.png`.
  City/world/interior read as one style family at phone resolution;
  sorting by declared order holds in staging.

## Honest QC findings (why candidate, not final)

1. **Tile seams/repetition:** authored diamond edges leave a visible
   lattice grid in 3×3, dirt-road wheel bands and marble slab pattern
   repeat obviously. Needs edge-blend/transition variants + a/b/c
   variants before final; do not stamp one tile across a field.
2. **Banner cross is antique gold**, canon style reference is navy
   banner with muted **red** cross — recolour or accept as variant
   by independent QC/canon check.
3. **Not placed in the authored level** and no collision/sorting
   walk-test against Elyra yet (code/map owned by other teams);
   staging screenshot is not a playtest. Integrator: swap
   `ProductionArt`/`CandidateIntegration` keys to `Production256/*`
   at the manifest world sizes, then walk-test foot-Y sorting behind
   houses/well/tree and re-capture in the real scene.
4. Scale vs Elyra (still legacy density) unproven in-scene; table/bed
   now read proportionate to hearth/shelves in the interior shot.
5. No night variants, no sway/ambient frames, no NE wall/fence
   orientations in this set.

## Still needed at 256 PPU (next art tickets, priority order)

- City: Briarford house B variant, signpost, crates/barrels, fence +
  gate (both orientations), village shrine night point, Millow
  house/mill/silo, Veywatch house/palisade/tower (Ch1 settlements).
- World: marble column/gate/arch, broken column, grave + memorial,
  dead tree, corruption pool/crystal/spikes (purple-black, distinct
  from white crystal), war wagon/rubble/helmet, ford stones, mile
  shrine, grass tufts/herbs/bush, terrace stairs/balustrade/cliff,
  contact shadows, depth skyline/foreground.
- Interior: bench, register desk open/closed, door open/closed,
  rug tile, night variants (hearth/table/bed/door/house), light/
  window pools, steam/hearth-flame ambient frames.
- Tiles: stone, crater, graves, corruption, sanctuary, field +
  directional transitions (grass↔dirt/road/corruption) and a/b/c
  variants for the four tiles above.
- Cast/enemies/boss/Elyra at 256 PPU remain the largest density gap
  (outside this ticket's city/world/interior scope).

Strict-final count unchanged by this pass. No Final Assets entry,
no publish/APK/GitHub action taken.
