# Eclipsia Ch1 Ground G1–G20 — candidate report (internal)

Status: **candidate, pending independent QC** (makers never self-QC; not final).
No publish/push/APK. Contact sheet internal only, not sent to chat.

## Method
- 4 media.image_gen texture-atlas sheets (3×2 cells each, 1536×1024) in `raw/`:
  20 spec materials + 4 extra worn variants (grass_dry, plaza_mossy,
  stone_path_mossy, corruption_rim). Consistent prompt: high-detail clustered
  pixel, neutral midday upper-left (not sunset), blue-green shade lower-right,
  original colours (palette guide only).
- Each cell cropped, resized 512×256 (2:1 dimetric), per-cell vignette flattened
  (else it repeats as a checker when tiled), seamlessified by half-roll +
  feathered centre-seam patch heal, diamond alpha mask (binary, pivot 256,128).
- Per material: diamond tile, `_full` full-bleed texture, `_flip`, `_worn`
  (+`_worn_full`), normal `_n`/`_worn_n` (wrap-Sobel from luminance),
  emissive `_e`/`_worn_e` (mostly black; mean 0.32/255, max 3.63 — only
  corruption violet / sanctuary gold / stream sparkle emit).
- Transitions: 14 material pairs × edge + corner (+ edge flip), wobbly
  toroidal-noise boundaries: grass_dirt, grass_plaza, stone_grass, road_dirt,
  ash_corruption, corruption_deep, marble_grass, plaza_road, stream_ford,
  cliff_grass, sanctuary_marble, boss_ash, grass_stream, dirt_grass.
- Manifest `manifest_ground.json`: every file with variant:day,
  key_colour:none_full_bleed, cut_route:none_diamond_mask_seamless_wrap,
  pivot [256,128], seam scores, status, sha256, game copy path.

## Seam check (numeric, both axes)
PASS rule: seam mean abs diff ≤ max(14, 2× interior adjacent diff).
- **18/18 field tiles PASS both axes** (G1–G10, G11 field, G12 field,
  G13–G16, G19, G20 + grass_dry/stone_path_mossy/plaza_mossy).
  Seam ratios mostly 0.6–1.35× interior. G11 seam_y ratio 2.12 but absolute
  8.93 (smooth marble, interior diff tiny) — passes absolute bound.
- **Demoted from field tiling (by design):** G17/G18/corruption_rim and all
  14 edge transitions pass seam_y (tile along boundary) and fail seam_x
  (different materials each side) = transition tiles, not field tiles.
  Corner transitions fail both field axes = corner pieces only.
- **Feature tiles:** G11 gold-ring apron (`west_ground_sanctuary_apron*`) and
  G12 radial arena (`west_ground_boss_floor_arena*`) kept as non-tiling
  features; tileable field versions derived (rings removed / quiet crop).
  G8 centre-strip cell kept as `west_ground_stone_path_centre_strip`;
  field version cropped from cobble side.

## Counts / files
- 339 PNGs in this folder (all 512×256), 54 base sets
  (24 materials/features + 28 transitions + apron/arena), 21 flips,
  21 worn sets, 17 transition flips, normals+emissive throughout.
- Copied to `Eclipsia-Godot/assets/world/west/ground/`: **335 PNGs, all
  unique hashes**; 4 pure-black emissive duplicates hash-skipped
  (dirt_dark/boss_floor emissive identical black — manifest records this).
- Size: ~73 MB in game folder (noisy 512×256 PNGs). Recommend TileSet atlas
  packing + import compression review before milestone; .import files
  appeared during the run (concurrent import, lossless mode 0, mipmaps off —
  normal maps may want compress/normal_map=1, integrator to confirm).

## Known limits for independent QC
- Generation was atlas-sheet based (4 generations), so per-tile detail is
  ~512px-native, not 1024px-native; check pixel density vs Elyra at game scale.
- Centre-seam patch heal can cut slab joints (G1/G2/G10) — inspect in-engine
  tiled at phone size; `tiled_proof_2x2.png` is internal evidence only.
- G9 road_worn and G14 cliff repeat visibly as fields; better as shoulder/
  boundary bands. G19 stream flow direction is diagonal in-tile.
- No Blazium renderer capture or walk-test done by this team (integration/QC
  step); no final status claimed.

## FIX cycle C (2026-12-27, candidate, pending independent QC)
- Painterly/saturation fix (`../fix_cycle_c.py`, idempotent): 2x2 pixel
  clusters + hue-family saturation grade (green x~0.55, cyan x~0.60,
  purple x~0.62, warm x~0.74-0.82), soft saturation cap 0.62, HSV
  posterize, RGB step 6. Unique opaque colours per field tile fell from
  ~9.6k-55k to ~58-957; mean saturation e.g. grass 0.742->0.378,
  corruption_deep 0.756->0.442, stream 0.704->0.354, dirt_mid
  0.648->0.399, cliff 0.365->0.242, boss_floor 0.253->0.168.
  Normals/emissive regenerated from graded diffuse; alpha unchanged.
- Seam heal: wrap-blend edge bands (field both axes, edge transitions
  boundary axis only). Field tiles 21/21 + worn 21/21 PASS both axes
  (cliff seam 0.0/0.18, boss_floor 0.05/0.03, grass_edge 0.03/0.13);
  17/17 edge transitions PASS seam_y, seam_x crosses materials by
  design; 14 corners remain corner pieces only. Boss arena / sanctuary
  apron / centre-strip demoted to candidate_feature, tileable=false.
- Proof (internal only): `tiled_proof_3x3.png` (field+worn 3x3),
  `tiled_proof_3x3_edge.png` (transitions/features),
  `tiled_proof_diamond_iso.png` (cliff/boss/grass_edge/grass/plaza/
  corruption diamond tiling). Repetition of cliff ledge / boss cracks /
  grass flowers is visible in single-tile tiling; flip+worn variants
  exist to break it in level placement. No Blazium capture done here.
- Manifest verified: 339 files, full sha256 (was truncated), colour +
  seam + source_prompt (backfilled, provenance labelled) per file;
  all 339 copied to game ground folder (4 formerly hash-skipped black
  emissives restored), game copies hash-match. Game ground ~22 MB.
