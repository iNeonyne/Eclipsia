# Briarford Village — Batch 1 asset-production package

**Status: production groundwork only; runtime artwork is not included in this PR.**

This package records the approved 16-piece first batch and provides a deterministic extraction/validation workflow. The locally generated candidate PNGs and contact sheet have not been uploaded to this branch, so this PR must not be treated as adding playable assets.

## Batch 1 inventory

### Ground tiles
- `west_grass_tile`
- `west_plaza_tile`
- `west_dirt_path_tile`

### Props and structures
- `west_house_cottage_b`
- `west_house_workshop`
- `west_sanctuary_shrine`
- `west_fence_straight`
- `west_fence_gate`
- `west_lamp_post`
- `west_market_stall`
- `west_crates_barrels`
- `west_herb_garden`
- `west_orchard_tree`
- `west_bush_flowers`
- `west_banner_pole`
- `west_village_gate`

## Art direction lock

Detailed 2D isometric pixel art, detail level C: hand-painted pixel clusters, crisp edges, warm upper-left highlights, cool blue-green shadows, rich saturated natural colors, warm lived-in village materials. White is reserved for sanctuary/crystal language, navy for route banners, and purple for corruption only. Briarford's plaza remains welcoming and free of corruption.

## Production gates

Before these assets are merged into the game:
1. Add the individually authored transparent PNGs and source sheets.
2. Confirm all ground tiles tile cleanly in a 3×3 repeat test.
3. Measure bottom-front pivots and world footprints.
4. Configure lossless import, no mipmaps, collision footprints and Y-sort.
5. Verify in Blazium at gameplay camera scale.
6. Review with the art owner; keep status CANDIDATE until approved.

The second batch remains deferred until the first batch is reviewed.
