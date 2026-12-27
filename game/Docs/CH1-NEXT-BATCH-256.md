# Eclipsia Ch1 next dressing batch — palette-controlled candidates — 2026-12-26

Skills: `eclipsia_game_dev`, `game_making_workflow` +
`PIXEL_ART_PRODUCTION_BIBLE.md`. Choice: highest-value safe disjoint
work = fix the named final-blocker (city-world props at 28k–108k
colours, "re-author or palette-quantize + re-QC before final",
`CH1-CITY-WORLD-QC.md`) for the next Ch1 dressing batch recommended in
`CH1-WORLD-NATURE-QC-FIX.md`, instead of integrating more
uncontrolled-palette art. **Status: 18 CANDIDATES, 0 new final, 0
integrated.** Strictly-final stays 10 (HD props). No level data, code,
APK, publish, GitHub, deletes or placeholders touched. 256 PPU pure 2D.

## Batch (18 = 8 base + 10 variants/states, not new assets)

14 unplaced world-nature props palette-quantized to ≤160 colours
(same MEDIANCUT method as `author_ch1_art256.py`; pilot on
corruption/shrub/war-remains checked on white+dark before batch) +
4 terrain tiles staged unchanged (already 37–40 colours, exact
512×256 diamond, 65536 opaque px).

- Battlefield/ruin: `ENV_WarRemainsArmourStakes_256`,
  `ENV_VineRuinWallChunk_256` + B (damaged/ivy variant),
  `ENV_MossyBoulderCluster_256` + B, `TIL_AshBattlefield_256` + B,
  `TIL_MarblePlazaCracked_256` + B.
- Corruption state pair: `ENV_CorruptionSpikes_256` + B (low-wide)
  vs `ENV_CleansedSprout_256` (cleansed state).
- Briarford/route: `ENV_ShrubFloweringCream_256` + B + dry state
  variant, `ENV_AncientMilestone_256` + B (leaning/cracked),
  `ENV_FootbridgeDamaged_256` (missing-plank state of the integrated
  footbridge).

Files: `Assets/Presentation/Ch1Next256/` + byte-identical PNG copies
in `Assets/Resources/Ch1Next256/` (keys `Ch1Next256/<name>`),
`manifest_ch1next256.json` in both (world size, pivot, variant_of,
Ch1 use, proposed footprint/blocking, measured QC per asset).
Tool: `Tools/quantize_ch1_next_batch.py` (idempotent, asserts below).

## Measured proof

- `asset_pipeline.py qc` before: **141 assets, 0 fails, 0 warnings**.
- Colours: props 28,245–108,194 → **159–160**; tiles 37/40 unchanged.
  Quantization mean-abs-error 1.83–4.25 / 255 (corruption lowest).
- Alpha + dimensions **asserted identical to source, 18/18**
  (silhouette untouched); semi-alpha 0, magenta 0 on all 18.
- Palette semantics: vivid purple only on the 2 corruption assets
  (3.05% / 1.30% — purple = corruption, distinct from white crystal;
  no white-crystal subject in batch), 0.0% on all 16 others; bright
  red 0.0% everywhere (no danger-red misuse); vivid navy ≤7.61%
  (blue-grey stone on boulder B/milestones, below 10% threshold,
  visually stone not church navy — same finding as QC-fix doc).
- `.meta`: 256 PPU, point filter, no mipmaps/compression on 36/36
  copies; foot pivot (0.5,0) props, centre pivot tiles; 0 duplicate
  GUIDs. Unity import not run (no code/scene touched) — integrator
  verifies import as with Production256.
- `asset_pipeline.py check` on samples: nearest existing = own source
  at dhash 0–2 ("DUPLICATE - reuse") — confirms palette variants of
  registered assets, not accidental new assets.
- `validate_candidate_integration.py` → PASS (53 sprites; unchanged,
  this batch is not wired in).
- Visual: `Docs/ch1-next256-contact-{white,dark}.png` (silhouettes
  hold on both; corruption reads purple-black, cleansed reads
  green/cream — state pair is legible at a glance),
  `Docs/ch1-next256-tiles-tiled.png` (iso-tiled).

## Honest QC findings / integrator notes

1. **Marble cracked tiles repeat visibly**: lattice + identical crack
   every tile; variant B is near-identical, alternating won't hide it.
   Use sparingly (small ruin plaza patch) or author a C variant /
   crack-overlay decals before stamping a field. Ash tiles tile
   cleanly, mild repetition only.
2. **Damaged footbridge has a hole**: proposed non-blocking, but the
   missing plank reads impassable — integrator decides blocked
   crossing vs repair-state swap for the intact bridge.
3. Quantized ≠ hand-authored pixel clusters: smooth shading is now
   palette-controlled (≤160) and reads as one family with
   Production256 on the contact sheet, but independent QC +
   in-engine playtest (sorting/collision/readability vs Elyra) still
   decides final; maker does not self-promote. No device proof
   (static props/tiles owe none per-asset; Gate 1A-Production does).
4. Proposed footprints/blocking are in the manifest only — placement,
   collision, LOS and walk-test are level/integrator-team work.
   Suggested first placements: war remains + corruption/cleansed pair
   + ash tiles on the battlefield spine, ruin walls/boulders as
   branch dressing, shrubs/milestones on the Briarford route.
5. Remaining un-QC'd city-world pool after this batch: shops,
   city-architecture (Aldenmere = later gate), architecture-modules
   (incl. stairs), house-interiors remainder, settlement-props-2,
   variants folder — same quantize+QC recipe applies when their
   chapter/area is scheduled; do not integrate ahead of greybox.
