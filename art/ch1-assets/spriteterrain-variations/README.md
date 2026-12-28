# Eclipsia SpriteTerrain Tile Variations — candidate, pending independent QC

370 tile variations for 16 Chapter 1 ground materials, all 512×256 full-bleed
(same format/pivot [256,128] as the `../ground/west_ground_*_full.png` sources).
Not final, not published, no game code edited, no assets deleted, no PixelLab.

## Counts

| Material | Variants | Material | Variants |
|---|---|---|---|
| warm_cracked | 22 | sanctuary | 24 |
| cracked (cracked_marble) | 22 | boss_floor | 24 |
| dirt_a (dirt_dark) | 22 | corruption | 24 |
| dirt_b (dirt_mid) | 22 | cliff | 22 |
| dirt_c (dirt_light) | 22 | plaza | 26 |
| grass | 26 | corruption_deep | 22 |
| grass_edge | 22 | road_worn | 22 |
| stone_path | 26 | ash | 22 |

Total **370 PNGs** (364 field-tiling + 6 labelled feature/transition extras),
plus `contact_sheet.png`, `manifest.json`, and `generate_variations.py`.

## Naming

`<material>_vNN_<variant>.png`, e.g. `grass_v13_hybrid_patch.png`.
Every material has the same v01–v22 field set; v23+ are extra-source variants
where they exist (grass dry/dry-worn, stone_path mossy/mossy-worn,
plaza mossy/mossy-worn, sanctuary apron, boss_floor arena, corruption rim).

- v01 base (seamless source, seam-verified) · v02 flip_h · v03 rot180 · v04 flip_v
- v05–v08 toroidal offset crops (quiet-edge rolls: new tile edges land on calm
  rows/columns, continuity exact)
- v09 alternate/worn source · v10 alt_flip · v11 alt_rot180 · v12 alt_offset
- v13/v14 hybrid patch blends (periodic-noise mask mixing base + alternate)
- v15 grade_light · v16 grade_dark · v17 grade_rich · v18 grade_muted
  (hue-safe HSV value/saturation only, no hue shift — purple corruption and
  white sanctuary semantics preserved)
- v19 zoom_in (320×160 toroidal crop upscaled, half-shift cosine seamlessified)
- v20 fine_mosaic (half-size base tiled 2×2, finer repeat)
- v21/v22 periodic value mottling (±10% / ±12% patchiness)

## Method / SpriteTerrain note

SpriteTerrain (MIT, `~/workspace/tools/sprite-terrain`) documents half-shift
cosine seamless processing. Its CLI was **not executed**: the tool directory
was flagged by an execution-risk check, so the documented half-shift cosine
algorithm was reimplemented in `generate_variations.py` (blend of the four
half-shifted copies with cosine weights, used for the zoom crops) and combined
with seam-preserving toroidal rolls/flips, alternate worn/dry/mossy sources,
periodic-noise hybrid blends, and hue-safe grades. Re-run
`python3 generate_variations.py` to regenerate everything deterministically.

## Seam verification

`manifest.json` records per-file seam metrics, transform, sources, SHA-256,
mean-abs-diff vs base, and tiling class. PASS rule (same as
`../ground/REPORT_GROUND.md`): seam mean abs diff ≤ max(14, 2× interior
adjacent diff) on both axes.

- **364/364 field variants PASS** both axes; all 370 hashes unique.
- Non-field extras are labelled in the manifest: sanctuary apron and
  boss_floor arena are `feature_non_tiling`, corruption rim is `transition`
  (use as feature/edge pieces, not field repeats).

## Integration hint

Pick per-cell from v01–v22 (seeded by cell coords) to break repetition;
weight v01/v09 higher and grades/mottles as subtle seasoning. Diamond-mask
or normal/emissive derivation, if needed, is an integrator/QC step — these
are full-bleed diffuse only, candidate status until independent QC.
