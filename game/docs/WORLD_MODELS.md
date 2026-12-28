# World models integration (WORLD/LEVEL lane, 2026-12-28)

Candidate only — no model here is final; independent QC still gates.

## Pipeline
- Source of truth: `~/workspace/studio/MODEL-REGISTRY.md` (554 rows).
- `tools/sync_model_catalog.py` copies registered non-character GLBs to
  `assets/models/registry/` and writes `data/model_catalog.json`
  (region, LOD pair, footprint, disposition). Re-run after registry
  changes; never hand-edit the catalog.
- Dispositions: 324 placed, 194 LOD1 (visibility-range pair, collision
  stripped), 17 state alternates (cleansed/opened/flowing/variant
  skins — catalogued for quest-state swap, not placed side by side),
  15 ground textures, 4 excluded duplicates (`house_hero` untextured
  superseded, `tree_*_src` duplicates of tree LOD0s).

## Playable layout
Briarford at origin, widened 64x56 -> 140x110 (`briarford_models.gd`:
outskirts ring, variant cottages/stalls/trees, battlefield approach W,
Aldenmere sealed gate + vista E, Veywatch post NE; plaza stays
corruption-free). Nine region scenes stream around it
(`scripts/world/model_streaming.gd`, instanced by main): west_ch1 W,
ch2 E, east far E, north far N, center NE, south far S, ch3 SW,
ch9 SE, crossgame NW; 190 m spacing, load 155 m / unload 225 m
hysteresis, threaded scene load + 6 models/frame build budget,
walkable bridge ground between chunks. Each
`scenes/world/regions/<id>.tscn` also runs standalone (own Sun/Camera).
Placement (`region_models.gd: plan_region`, deterministic): plaza +
cross streets clear, buildings ring facing plaza, props/veg seeded
scatter, ground tiles pave plaza; every placed catalog model appears
exactly once per region (test-enforced).

## Known limits
- Region layout is algorithmic candidate dressing, not authored level
  design; authored Ch1/Ch2 quest zones, enemy spawns and service
  points now overlay it (`scripts/world/region_authoring.gd`, wired
  in main; NPC bodies still cast/world lane).
- State alternates need quest-state swapping before use.
- Device FPS/residency, visual QC, playtest: NOT RUN.
- `tools/asset_validator.py` FAILs on importer-extracted GLB atlas PNGs
  (mipmaps/snake_case/duplicate atlas): 1156 FAILs, 118 of them on
  pre-existing model paths — validator predates 3D models and needs a
  scope update by its owner; not weakened here.
- `run_blazium.sh autotest` hangs headless (verified identical with
  this lane's hooks disabled: timeout, no checks printed).
