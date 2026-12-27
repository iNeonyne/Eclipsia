# Eclipsia Ch1 world-nature palette QC fix — 2026-12-26

Skills: `eclipsia_game_dev`, `game_making_workflow`. Choice: fix the 15
`asset_pipeline.py qc` warnings before integrating more assets — 2 warned
assets were already integrated in Briarford Ch1, so integrating further
would propagate the defect. **Status: 15 fixed CANDIDATES, 0 final**
(maker does not self-promote; independent QC/playtest decides final).
No level data, combat/story/audio code, APK, publish, GitHub, deletes,
or placeholders. 256 PPU pure 2D; no new assets made (registry checked
first: `asset_pipeline.py qc` = 141 assets, 0 fails, 15 warnings).

## Diagnosis

- 14 non-corruption assets, vivid purple 0.16–0.56%: magenta-key fringe,
  not authored shadow. Mean RGB ≈ (100,30,100), green channel crushed,
  ~96% of flagged pixels within 2 px of transparency; visible as a
  purple silhouette edge on dark backgrounds.
- `14_corruption_spikes_variant_b`: vivid navy 13.12% — church/route
  colour on a corruption asset (base `07` is 2.19% navy, 2.90% purple).

## Fix (`Tools/fix_world_nature_palette.py`, pilot first)

Pilot on shrub + stream + corruption variant (before/after on white and
dark) passed visually before batch. Single pass only: fringe/residue
edge pixels replaced by nearest clean opaque colour; corruption navy
pixels shifted purple (R = max(R, 0.85·B)). Alpha, silhouette and
dimensions untouched (asserted in script, re-verified 16/16 vs backup).
Iterating the despill erodes dark outlines — tested, restored from
backup, guarded: despill skips when vivid purple is already 0, second
run changes 0 px. Pre-fix originals:
`~/workspace/your_files/city-world-assets-pre-qcfix-2026-12-26/world-nature/`
(outside the scanned registry root). `07_corruption_spikes_cluster`
untouched — purple is correct there.

## Assets fixed (15; Ch1 map use, varied sizes, states as variants)

| Asset | px | world u | Ch1 use | changed px |
|---|---|---|---|---|
| 01_clean_stream_segment | 640×498 | 2.50×1.95 | Briar stream — **integrated** `ENV_CleanStreamSegment_256` | 2961 |
| 02_wooden_footbridge | 600×490 | 2.34×1.91 | ford footbridge — **integrated** `ENV_WoodenFootbridge_256` | 4347 |
| 03_mossy_boulder_cluster | 448×374 | 1.75×1.46 | ridge/habitat boulders | 2822 |
| 04_vine_ruin_wall_chunk | 576×499 | 2.25×1.95 | battle-line ruin wall | 3150 |
| 05_shrub_flowering_cream | 384×363 | 1.50×1.42 | Briarford hedgerow/garden | 2910 |
| 06_shrub_dry | 355×384 | 1.39×1.50 | dry battlefield shrub (state variant) | 3507 |
| 08_cleansed_sprout_cluster | 320×313 | 1.25×1.22 | cleansed-ground state (vs corruption) | 912 |
| 09_war_remains_armour_stakes | 448×343 | 1.75×1.34 | Western battlefield remains | 1670 |
| 10_ancient_milestone_marker | 398×416 | 1.56×1.63 | route milestone | 1944 |
| 11_shrub_flowering_cream_variant_b | 257×384 | 1.00×1.50 | tall-oval shrub variant | 2148 |
| 12_mossy_boulder_variant_b | 400×398 | 1.56×1.56 | upright boulder variant | 1782 |
| 13_vine_ruin_wall_variant_b | 508×512 | 1.98×2.00 | damaged/ivy ruin variant | 3186 |
| 14_corruption_spikes_variant_b | 448×339 | 1.75×1.32 | low-wide corruption variant, navy→purple | 10109 |
| 15_ancient_milestone_variant_b | 330×368 | 1.29×1.44 | leaning/cracked milestone variant | 1703 |
| 16_wooden_footbridge_variant_b | 544×361 | 2.13×1.41 | damaged footbridge variant (missing plank) | 3072 |

Total 46,223 px changed. Integrated copies updated byte-identically in
both `Assets/Presentation/CityWorld256/` and
`Assets/Resources/CityWorld256/` (md5-verified vs fixed sources).
Set manifest refreshed with measured purple/navy fields; status stays
candidate. Optimized copies + registry/report regenerated via
`asset_pipeline.py all` (lossless-verified).

## Proof

- `asset_pipeline.py qc` before: 141 assets, **0 fails, 15 warnings** →
  after `all`: **0 fails, 0 warnings**, 0 exact duplicates, 40
  near-duplicate/variant pairs (expected variants), 47.3→46.9 MB.
- Vivid purple now 0 px on all 14 non-corruption assets; corruption
  variant navy 13.12% → 0%, purple 0.93% → 2.14% (matches base family).
- Alpha + dimensions unchanged 16/16 vs pre-fix backup; semi-alpha 0.
- Before/after contact sheets (6 representative assets, white + dark):
  `Docs/world-nature-qcfix-dark.png`, `Docs/world-nature-qcfix-white.png`.
- `Tools/validate_candidate_integration.py` → PASS (53 sprites).

## Honest limits / next

- Still candidates: city-world props are not palette-controlled pixel
  art (see `CH1-CITY-WORLD-QC.md`); no in-engine re-capture or device
  proof in this ticket — independent QC + playtest still decides final.
- Residual blue-grey stone reads as "navy" below threshold on
  12 (6.96%), 15 (4.11%), 10 (2.24%), 13 (2.00%) — visually stone, not
  church navy; left alone rather than recolouring authored stone.
- 13 of the 15 are not yet placed in Ch1 (only stream + footbridge
  integrated); placement is level-team work. Recommended next Ch1
  dressing batch: 09 war remains + 14/07 corruption + 08 cleansed
  (battlefield state pair), 05/11/06 shrubs, 03/12 boulders,
  04/13 ruin walls, 10/15 milestones, 16 damaged footbridge.
