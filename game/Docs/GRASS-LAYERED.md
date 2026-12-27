# Layered grass — Chapter 1 (candidate)

Neonyne: grass must look good, layered, not flat/neon. QC decides final.

## Layers
1. Base: HD grass variants a–d + field + dirt/road/corruption
   transitions, patch-noise rolling light, calmer desaturating tint
   in `GreyboxLevelBuilder.CalmGrassTint` (tiles were neon/noisy).
2. Tuft clusters: deterministic world-hash scatter on grass tiles
   only, merged into the ground mesh (one texture group per variant
   per chunk, no per-tuft renderers), sorted above ground / below
   actors, no collision, seam-stable.
3. Second smaller offset cluster, sparse flower variant, contact
   shade under main cluster. Density by zone: lush wilds/village,
   sparse clearing/crater/corruption (combat ground quiet).

## Assets (candidate, reworked from grass_tuft_hd family)
In `Assets/Resources/Production/` (+ Presentation copy):
grass_tuft_hd (existing), grass_tuft_tall_hd, grass_tuft_short_hd,
grass_tuft_lush_hd, grass_tuft_dry_hd (crater/graves/clearing),
grass_tuft_flower_hd (sparse cream flowers; no red/purple).
Loader: `ProductionArt.GrassTuft(file)`.

## Still needed for final (256 PPU re-author, not upscale)
- True 256 PPU grass tile set + directional transitions
  (grass→dirt/road/corruption edges/corners, see ISO-TILE-SYSTEM).
- Authored (not derived) tuft variants + sway frames per variant.
- Vine/moss/shrub variants (CH1-ART-SWEEP E-08), dead-grass scatter.
- Independent QC: 3×3 repeat, phone-size read, device perf.
