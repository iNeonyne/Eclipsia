# Tiled map pipeline (West / Chapter 1)

Neonyne decision 2026-12-26: use Tiled for map/level design.

## Files
- `Maps/west.tmx` — isometric 128x128 map, tile 96x48 (Tier A / PPU 48).
  Layers: `ground` (tile layer, editor reference by zone), `props`,
  `terraces`, `stairs`, `zones`, `edges`, `pois`, `spawn` (object layers).
- `Maps/eclipsia_ground.tsx` + `Maps/eclipsia_ground_tiles.png` — tileset
  regenerated from the 14 individual Tier-A production tiles in fixed
  order (the old environment sheet was stale: only 4/14 cells matched).
- `Tools/tiled_pipeline.py` — export / import / validate.
- `Assets/Data/TiledWestMap.cs` — GENERATED from the TMX. Do not hand-edit.
- `Tools/validate_tiled_map.py` — round-trip gate, in `run_validators.py --all`.

## Workflow
1. Edit `Maps/west.tmx` in Tiled (object rects = footprints; custom
   properties carry band/blocking/tall/heightUnits/kind, zone
   intensity/beat/grantsFlag, stair bands/axis, edge flags, POI name/kind/zone).
   Keep stable IDs (`name` field) and `order` properties; IDs are save keys.
2. `python3 Tools/tiled_pipeline.py import`
3. `python3 Tools/validate_tiled_map.py` and `python3 Tools/validate_west_map.py`
4. Headless Tiled check (xvfb required, see tools/APPS.md):
   `Tiled.AppImage --appimage-extract-and-run --export-map Maps/west.tmx /tmp/west.json`
   and `tmxrasterizer --no-smoothing --size 1600 Maps/west.tmx preview.png`.

Re-export from authored C# (overwrites TMX): `python3 Tools/tiled_pipeline.py export`.
Until the runtime switch ticket, authored C# (`Gate1ALevel`+`WestMapLevel`)
remains runtime source and TMX/generated must round-trip equal to it;
the validator fails on any drift, so edits must land in both or via import
+ authored update in the same change. `WestMapSelfTests` also asserts
generated == authored prop-for-prop.

## Coordinate contract
Game: x east, y north, Rect2 min corner + size, bounds (-64,-64,128,128).
Tiled tile col `tx = gx+64`, row `ty = 64-gy_top`. Object pixels are
48px per tile on BOTH axes (Tiled isometric object space; verified by
tmxrasterizer bbox test), so `x=tx*48, y=ty*48, width=w*48, height=h*48`.
Import inverts exactly; sub-unit footprints (0.3u banners) survive.
Rotated/polygon/ellipse objects are rejected — LevelDef is AABB+points only.

## Not in the TMX (do not assume preserved)
Encounters (`WestEncounterPlacement`), dialogue/chapter triggers,
sanctuary registration/respawn, road centrelines (`PlaceholderVisualMap`),
candidate placements, ground-tile recipes (runtime still zone/noise based;
TMX ground layer is editor reference), baked Addressables cells.
Moving geometry in Tiled requires re-validating those surfaces and
rebaking cells. Anchor IDs that must never be renamed: `shrine`,
`gate_resonance`, `gate_aldenmere_checkpoint`, `remnant_boss`,
`marker_nia/maren/alba`, zones `crater/sanctuary/clearing/briarford`.
Removed opening walls (`sanct_wall_e`, `clear_wall_n`, `crater_rim_s/w`)
must not be resurrected. Boundary walls stay segmented per 32u cell.

## Known gaps
Tier-A tiles have no transition/edge tiles and only 2 grass variants;
HD 256x128 tiles exist but mixing tiers in one Tiled map is not allowed.
256 PPU is the new-art standard (PR #3/#4); this pipeline uses the
existing Tier-A set as legacy migration input, never blindly upscaled.
