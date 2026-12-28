# Chapter 1 repetition-variant pack — candidate, not integrated

33 candidate variants (8 bush/hedgerow, 9 grave, 8 tree, 8 market stall by goods)
to break the repetition the level reviewer flagged (56 identical bushes, 35
identical graves, 43 identical trees, 10 identical stalls). Pure 2D isometric
pixel art at **256 PPU**, hard alpha, varied sizes/silhouettes/weathering — not
recolours of one shape. **Candidate only, 0 final, not integrated**; the level
integrator owns placement after the ground overhaul lands. Strictly-final stays
10 HD props.

- `manifest.json` — per-asset dimensions, world size @256 PPU, foot pivot
  (Unity convention, `[0.5, y-from-bottom]`), blocking role, notes.
- `contact-sheet-white.png` / `contact-sheet-dark.png` — all 33, labelled.
- `qc.json` — measured maker QC. `tools/make_variants.py` — deterministic
  generator (seeded; rerun reproduces the pack).

## Maker QC (measured)
5,191,640 opaque pixels: magenta 0, vivid purple 0, bright red 0, vivid navy
0, semi-alpha 0. No duplicate files (SHA-256). Palette law kept: no crystals,
no purple, red muted/heraldic small accents only (berries, fruit, bread-stall
canopy, war-grave cross), navy only cloth stall + war-grave banner scrap.

## Placement guidance for the integrator
- **Repetition budget:** no single variant more than ~25% of its family in one
  camera view; distinctive variants (flower/berry briar, war-banner grave,
  dead tree, birch) at most 1–2 per view. Seed choice by stable placement ID,
  never pure random scatter; cluster by habitat, not uniform sprinkle.
- **Bush/hedgerow:** hedge segments form settlement/garden edges and lane
  pinch guidance (soft-blocking); round/lean/sprouts fill ecotones and ruin
  bases; dry scrub on battlefield/corruption-front margins; flower/berry near
  Briarford/orchard (safe/warm signal). Keep combat ground quiet — no tall
  hedge inside telegraph space.
- **Grave:** upright/leaning/cross mix in rows with varied spacing and facing
  jitter along the battle line; broken/mossy/overgrown toward the corruption
  wedge; ledger flat stones as path-edge markers; double grave as a named
  beat, once; war-banner grave only at the banner-road/graves secret. Small
  foot-box collision, never blocking the spine.
- **Tree:** oak/split as settlement shade landmarks; orchard rows only in the
  Briarford orchard; willow at stream/marsh banks; pine on the Veywatch ridge;
  dead twisted toward corruption/battlefield (silhouette storytelling);
  saplings as regrowth near sanctuaries/cleansed ground; birch sparingly as a
  pale accent. Trunk foot-box only; canopy must not hide telegraphs/HUD —
  check sorting walk-behind at phone size.
- **Stall by goods:** one stall per goods type per market; produce/bread/herbs
  face the market green, cloth/pottery on the commercial lane, tools near the
  mill/workshop yard, flowers by Alba's hearth row, grain at Millow. Counter
  foot-box blocking; leave customer space in front, service gap behind.

## Honest limits
Procedural candidate grade — flatter and cleaner than hand-authored HD props;
canopy clusters are blobby at close zoom; stalls share one construction with
goods/canopy variation rather than unique architecture. Independent QC,
in-engine sorting/collision walk-test, phone-size readability and device proof
are still owed before any final claim.
