# Lane 1 — Tiles/Height, 21 roles (candidate only)

Candidate only. Final art 0. Gate 1A 0/18. Independent QC + user verdict owed.
Maker conformance only — no self-QC score. No commit/push/spend.
No raw Cainos fed to model or included.

## QC69/style67 fix (this pass)
Independent QC `../qc/QC-lane1-2.md` failed Lane 1 (69/67): crater checkerboard,
saturated red-fringed palisade/Millow/Veywatch, slab water/sand shores,
farmland/wood unproved, collage proof, hard night pool discs. Fixes, all
image-gen art + script cleanup/proof only (`make_lane1_fix.py`, 3 new sheets
in `raw/`; QC69-fail wood variants preserved in `raw/old_qc69/`):

1. **Crater/corruption/ash redo** — new textured tiles in one close-value
   dark brown-grey family (corruption desaturated dusty mauve, ash pulled
   toward scorch; no bright purple/pale grey, no whole-diamond checker):
   `scorch/ash/corruption/crater_floor` + curved-boundary transition tiles
   `grass_scorch/scorch_ash/ash_corruption/grass_corruption` (+flips, derived
   `scorch_ember/crater_rim/corruption_scorch/dry_cracked`). Real rim height:
   `height/crater_rim_cliff_se.png`, `crater_rim_cliff_sw.png` (curved arc
   cliff faces, SE lit/SW darker), `height/crater_stairs.png` down into the
   crater, `decals/scorch_boundary_patch.png` amoeba boundary decals
   straddling the edge (no straight diagonal). Wang-16 grass-scorch /
   scorch-ash / ash-corruption rebuilt from new tiles.
2. **Palisade/Millow/Veywatch/gate redo** — muted weathered grey-brown wood,
   magenta/red fringe keyed+eroded+despilled (fringe scan 0 files >20px),
   correct scale (palisade 128x76 native ≈1.6x 48px family, proved against
   Elyra scale figure at gate, read-only lane4 sprite in proof only).
   Millow = sluice/wheel part on low stone terrace, Veywatch = stilt platform
   + ladder part; no tower/building. New `lantern_post` (lit amber) +
   `wood_deck_steps`. Palisade proved as run + corner + gate on the lane.
3. **Water/sand/farmland/wood proof** — curved-boundary patches, no slabs:
   `decals/patch2_shore_curve`, `patch2_sand_water` (ford), `patch2_pond`,
   `patch2_farmland` (unoccluded NE plot), `patch2_wood_deck` (Market Green
   deck, unoccluded) + `patch2_bent_path/cobble_lane/clearing`. Water/waterfall/
   bridge/sand tiles muted toward Cainos (cyan toned down) in cleanup.
4. **Watabou-natural proof** — one Briarford fragment, not collage bands:
   west ford + bridge → bent dirt/cobble lane → Market Green wood deck →
   palisade gate NE; N terrace (retaining/stairs/plinth, kept pass core),
   farmland plot, pond + Millow, Veywatch overlooking crater SE with rim
   cliff arc + stairs. Dense off-grid decals crossing seams.
5. **Night** — soft gaussian-falloff pools (no disc edges) at gate/green/
   Veywatch/plinth/corruption, lit lantern cores at gate + lantern post
   justifying pools, muted corruption at night. Simulation only.

Kept pass core unchanged: grass/dirt/path/stone_slab, retaining wall,
stairs NE/NW, plinth/shrine steps, waterfall 4f, water 4f, cliff, bridge,
ramp, 24 no-grid decals + 8 patches, Wang-16 set.

## Files
- `tiles/` 56 PNG all native 64x32 · `height/` 25 · `autotile/` 11 Wang-16
  256x128 · `decals/` 45 (24 + 8 patches + 8 patch2 + scorch boundary)
- `anchors.json` footprint/collision/Y-sort per role (crater rim cliff
  blocked except crater_stairs; new parts noted)
- `proof_insitu_day_1280x720.png`, `proof_insitu_night_1280x720.png`
- `raw/` image-gen sheets (2 prior + 3 fix) + `old_qc69/` variants
- `make_lane1.py` (prior), `make_lane1_fix.py` (this fix) — cleanup/proof only

## Known defects for independent QC
Patch decals still slightly round/amoeba at edges; gate posts tall vs
palisade; ramp reads as grass wedge; crater centre mostly bottom-right of
proof (rim/boundary carry the read); Wang corners quadrant-jitter, not
tuft-cluster; cobble speckle (stone_slab preferred); night is grade+pools
simulation, no real-light/Laigter; device/FPS/touch, in-engine integration,
user verdict NOT RUN. Candidate only, final 0, Gate 0/18.
