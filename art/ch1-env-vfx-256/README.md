# Eclipsia Ch1 environment / VFX — 256 PPU candidates

**Status: 122 CANDIDATES, 0 final.** Independent QC (consistency + measured
rubric + in-engine playtest, device where applicable) decides final; this is
maker-side evidence only. No placeholders, no APK/publish/push/delete, no
.cs/map/docs edits. Skills used: eclipsia_game_dev, game_making_workflow,
level_design + PIXEL_ART_PRODUCTION_BIBLE.

Registry first: `asset_pipeline.py check` on existing city terrain showed the
only grass↔cobble transition and clean water are single non-directional
tiles; directional transitions, animated water, 256 VFX, night/interior
states and ambient loops were genuinely missing. Representative new files
re-checked after generation: all "new asset, proceed" (nearest dhash ≥42/256).

## Contents (122 files in manifest.json; 109 copied to Unity)

- `terrain/` 56: 8 base materials × a/b (grass, dirt, cobble, water,
  cleansed meadow, corrupted, marble, marble-cracked) + 5 transition pairs
  (grass-dirt, dirt-cobble, grass-stream bank, cleansed-corrupted,
  marble-cracked-marble) × 4 directions (ne/nw/se/sw = side material B
  enters from) × a/b. All exact 512×256 diamonds, centre pivot, 2×1 units.
  Periodic noise in diamond-lattice (u,v) coords + shared base seeds, so
  seams continue across neighbours.
- `water/` 22: clean water loop 8f, stream segment (grass banks + mud +
  foam) 6f, bank-foam overlay 4f, ripple ring 4f (256×128).
- `vfx/` 11 sheets, hard-alpha dither fills (no semi-alpha), 4px clusters:
  Dawnbrand arc 8f 384² (white/gold), dual-blade ribbons 8f 384² (white),
  heal ring 8f 512×256 (gold/white), telegraphs light/standard/heavy 6f
  512×256 (red danger; tier = radius + dither density + ticks + double
  boundary, inner ring shrinks to impact), boss sweep 8f 768×384 and boss
  slam 8f 768×384 (red edge, purple-black corruption fill), sanctuary
  cleanse 8f 512×256 (white/gold, purple fragments dull and fall), hit
  spark 6f 256², dash trail 6f 384×192 (low white streaks).
- `variants/` 15 states of existing Production256 assets (same canvas, no
  upscale): banner navy with muted-red cross (canon fix; gold finial/pole
  kept, 11,003 cross px recoloured), night states for Alba house/hearth/
  table/bed/shelves, Briarford house, market stall, well, shrine, ancient
  tree; interior-warm states for Alba hearth/table/bed/shelves.
- `ambient/` 5 sheets: smoke 8f, lantern flicker+glow 6f, laundry wave 6f,
  sign swing 6f, grass sway 6f.
- `proofs/` 13: 3×3 lattice proofs per transition family (A | transition-NE
  | B) and per base material, contact sheets terrain/VFX on dark+white,
  ambient+water, variants.
- Copies: `Assets/Resources/Production/env256_*.png` (109, proofs excluded)
  + `env256_manifest.json`. Import meta corrected to 256 PPU / point filter /
  no mipmaps / no compression (Unity had default-imported at 100 PPU).
- Source: `tools/generate_env_vfx_256.py`, `tools/validate_env_vfx_256.py`.

## Maker QC (`qc-report.json`)

122 assets, **0 fails, 0 warns**: semi-alpha 0, magenta 0, exact diamond
mask on every tile, no exact duplicates, palette-role ratios inside limits
(purple only corruption/boss/cleanse, bright red only telegraph/boss/banner,
navy only banner/night). 3×3 lattice hole count 0 for all checked bases.
Water loop first↔last mean abs diff 7.77 (8f phase loop, wraps by
construction), stream 4.01.

## Honest limits / blockers for integrator + independent QC

1. Procedurally authored pixel clusters, not hand-painted in LibreSprite:
   terrain/water read well at tile scale; ambient props (smoke/laundry/sign/
   grass) and VFX arcs are simpler/flatter than the painterly Production256
   props — expect QC to send some back for hand polish.
2. Not placed in the authored level; no sorting/collision walk-test, no
   in-engine screenshot, no device/telegraph-perf proof. Integrator: place
   via manifest pivots/frame sizes, slice sheets at declared frame_size,
   walk-test, capture at phone size.
3. Night/interior states are palette grades of existing assets (warm
   windows preserved), not re-lit paintings; Alba bed blanket reads blue at
   night (inherited from source asset — flag for canon/palette QC).
4. Corner/junction transition pieces (convex/concave) not included — only
   4 directional edges per pair; junctions still owed if map needs them.
5. VFX timing/FSE fill budgets are declared fps only; registry rows and
   POCO perf proof owed by code/QA teams.
