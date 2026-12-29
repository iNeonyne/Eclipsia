# Cycle 3 Lane A — Town art redo (CANDIDATE ONLY)

Method (better way, per brief): final art = image generation
(`00_generated_source_1280x720.webp`) + hand pixel cleanup / real pixel
editing (`palette_cleanup.py` = palette/QC tool only, draws nothing):
downscale to native pixel grid 427×240, hue-classified remap onto exact
Cainos style-sheet ramps (`studio/evidence/cainos-style-sheet`), value
lift toward Cainos mid-values, hand region edits for banner purple/gold
emblem and canopy cream/olive, nearest-neighbour upscale to game size
1280×720. Declared extensions only: purple banner ramp
#3E2854–#8A6BA8, gold #C6A740 (Cainos rare accent), canopy cream
#B8A888–#E3D7B8. No publish/spend/delete. Candidate, not final;
user look verdict + independent QC owed. Chapter 1 NOT READY.

Private proof beside real Cainos at game size (store art, DO NOT COMMIT):
`~/workspace/your_files/cycle3-laneA-private/PRIVATE_proof_beside_real_cainos_DO_NOT_COMMIT.png`
— candidate 1280×720 over real Cainos Struct/Props/Plant crops at 1×.
Nothing with store art is in this evidence dir.

## Cycle-2 defect fixes (QC Lane A: roof/window/plaza/banner FAIL 62)

1. Roof reads as log wall → **fixed in candidate**: overlapping shingle
   rows, ridge beam, eave shadow, gable, stone chimney+smoke; material
   clearly distinct from wall.
2. Log wall → plaster + dark timber framing + stone foundation/door arch.
3. Shelf-like windows → recessed 4-pane windows, cross mullions,
   shutters, sill flower boxes.
4. Bare plaza → dressed market: 2 canopy stalls, well, crates/barrels/
   sacks/pots, rugs, bench, lanterns, cracks/tufts.
5. Flat purple banner → waving folded banner, gold diamond emblem,
   swallowtail, pole finial/base.

## QC census (`qc_census.txt`, maker conformance, not independent QC)

Native 427×240, 27 colours, all on Cainos ramps + declared extensions;
0 pure black, 0 pure white, 0 saturated red, 0 cyan. L mean 85,
p5 42, p95 128 (Cainos env mostly L47–146 — in range, still darker/
browner and denser than Cainos flat grounds; angle reads more
isometric than Cainos high top-down).

## PASS / FAIL / NOT RUN

- Roof/wall/window/plaza/banner defects vs cycle 2: **PASS (candidate)**
- Palette exactness to style sheet: **PASS** (27 colours, census above)
- Cainos angle/flat-ground match: **PARTIAL** — denser, darker, more
  isometric; needs user verdict before tiling/integration work
- In-engine integration, tiling/autotile, collision/Y-sort: **NOT RUN**
- Independent QC: **NOT RUN** (owed, maker ≠ QC)
- Device/FPS/touch/playtest, user look verdict: **NOT RUN / OWED**
- Strictly-final art: **0**
