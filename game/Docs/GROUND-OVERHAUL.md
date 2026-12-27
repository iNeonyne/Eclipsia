# Eclipsia ground overhaul — integration record (2026-12-27)

Status: **candidate, not final, not phone/POCO proof.** Independent
QC (checker ≠ maker/integrator) + playtest + device decide final.
Gate 1A not passed. No APK/publish/GitHub in this ticket.

Inputs: art pack `~/workspace/your_files/ground-overhaul-art/`
(317 candidates, maker QC 0 fail / 0 warn), benchmark
`~/workspace/your_files/ground-overhaul-benchmark/`, audit
`Docs/GROUND-OVERHAUL-AUDIT.md`, code contract in
`Assets/Data/GroundField.cs` header.

## Audit causes (summary)

Three overlapping ground systems (HD128 base field, CityWorld256
overlay patches, EnvVfx256 shelf/water overlays) produced
checkerboard/speckle variant alternation, rectangular overlay
edges, bright teal water over the corruption-pool footprint, and
per-name renderer groups. Fix: one causal material field
(`GroundField`) + pack art + one atlas, superseded overlays
retired.

## Contract and orientation mapping

- Files: `Assets/Resources/Production256/Ground/<name>.png`,
  512×256 px = 2×1 world units, 256 PPU, centre pivot, point
  filter, no mipmaps, Android ASTC 6×6. Atlas:
  `Assets/Resources/Production256/GroundAtlas.spriteatlas`.
- Names: `ground_<material>_<a-d>`,
  `trans_<centre>_<foreign>_<kind>_<dirs>_<a|b>`,
  `decal_foam_edge/contact_ao/corruption_front/road_edge_*`,
  plus every remaining pack asset under its original name
  (showcase/placement set).
- Orientation was pixel-probed, not guessed. Ground x east,
  y north; render `(x-y, (x+y)/2)`. East neighbour shares the
  NE render edge, north NW, south SE, west SW. Art edge dir =
  render edge the foreign material occupies, so code
  `edge_e←art edge_ne`, `edge_n←edge_nw`, `edge_s←edge_se`,
  `edge_w←edge_sw`; code `convex_ne←art convex_n`,
  `convex_es←convex_e`, `convex_sw←convex_s`,
  `convex_nw←convex_w`. Code concave (foreign diagonal only)
  is served by the same art convex piece via
  `GroundField.ContractAliases` (also `_b→_a` and multi-dir
  decal → first-dir fallbacks, atlas-first in
  `ProductionArt.Ground256`).
- **Single-sided transitions only.** Pack pieces are half/half
  Wang tiles; integrating both ordered directions produced
  stripes/checkerboard in simulation. Only soft-centre ordered
  pairs are wired; reverse cells fall back to base by design.
  Pairs: grass→dirt/cobble/mud/marble/packed/water_deep/
  water_shallow/road_regional/road_local/road_service,
  dirt→cobble, packed→cobble, rock→marble, ford_gravel→dirt,
  water_shallow→water_deep (straight edges).
- Road ribbons are wide material fields, so road bases are
  cobblestone (regional), packed earth (local), worn grass
  (desire), mud (service); directional road pieces stay
  original-name placement/showcase art.
- Marble variants are a/b repeated as c/d: stone-paving c/d
  read as grey/white checker patches in S1/sanctuary captures.
  Paving remains the grass→marble kerb band + showcase tile.
- Field = lush grass, graves = moss ground: proxies, pack has
  no field/graves family (owed).
- Aldenmere shelf top (band 1, x 4..28, y 52.6..63) maps to
  marble / cracked west flank in `GroundField.MaterialAtCell`;
  without it the shelf fell back to grass/cobble after the
  EnvVfx cover retired (measured, then fixed + self-tested).

## Counts

- Pack: **317** candidates. Represented: **317/317**.
- Integrated files: **380** PNGs + metas in
  `Production256/Ground/` (contract-base 71,
  contract-transition 132, contract-decal 22, derived-flip 2,
  original-showcase 153). Provenance per file:
  `Docs/GROUND-OVERHAUL-MANIFEST.json`. Reproduce with
  `python3 Tools/ground_overhaul_integrate.py` (idempotent,
  deterministic GUIDs).
- Derived flips: contact-AO east/north are vertical flips of
  the pack west/south pieces (hard alpha preserved).
- Candidate only: **0 final**.

## Atlas and renderer groups

- `GroundAtlas.spriteatlas` (V1): folder packable, padding 8,
  no rotation, no tight packing, point/no-mip/sRGB, Default +
  Standalone RGBA32 8192, Android ASTC_6x6 8192,
  bindAsDefault. Packer mode AlwaysOn
  (`ProjectSettings/EditorSettings.asset` `m_SpritePackerMode: 2`).
- Measured: **380 sprites, 1 preview page 8192×8192**
  (`GroundOverhaulScreenshot.BuildAtlas`). PlayMode test
  `GroundAtlasRuntimeTests`: all sampled contract names share
  **1 distinct texture** (`sactx-0-8192x8192-…-GroundAtlas`),
  untrimmed 512×256 rects. Merged-ground groups in play/player
  therefore bound by page × sorting × chunk, not tile name.
- Edit-mode screenshot captures bind unpacked source textures
  (probe stays 512×256; Briarford merged ground renderers 313
  across loaded cells). That is an editor-capture artefact;
  do not quote it as runtime grouping.
- A V2 `.spriteatlasv2` authored the same way produced
  spriteCount 0 in editor and PlayMode; V1 is the integrated
  form. `PackAtlases(Android)` crashes this Linux batchmode
  editor (FPE, measured); Android ASTC packing happens in the
  Android build from the platform settings — unproven until a
  build, which this ticket did not run.

## Overlay retirements (integration gaps)

- CityWorld256: stream/water/marsh sprites, cobble 4×4 +
  transition column, marble plaza strip, ash/cracked pairs
  removed; props/houses/stalls/footbridge/interior kept.
- EnvVfx256: ShelfTile + WaterUnderlay/WaterCell/Foam/Ripple
  placements removed (Validate + self-tests assert zero);
  ambient/cleanse/telegraph kept. Animated water is owed —
  the pack has no animated water/foam set.
- GreyboxLevelBuilder: clean-water teal footprint diamond
  removed (field paints water + banks). Corruption pools keep
  purple diamond + HD sprite (drawn == footprint hazard read;
  its rectangular edge is pre-existing, noted owed).

## Proof captures (candidate, not final/phone)

`~/workspace/your_files/ground-overhaul-benchmark/after/`:
15 fixture captures (Briarford market same legacy camera as
true-before, ford, Millow yard/millrace/fields, Veywatch,
battlefield crater/clearing, sanctuary, banner road,
Aldenmere shelf, wilds rocky, Briar marsh, corruption front,
graves), showcase S1 material fields, S2 transitions/corners,
S3 road hierarchy, S4 water chain, S5 slope/foundations,
Briarford grayscale + 50% derivatives, before/after contact
sheet, diff overlay. Tool:
`Assets/Editor/GroundOverhaulScreenshot.cs`
(`BuildAtlas` / `CaptureFixtures` / `CaptureShowcase`).
S6 combat-quiet board not built (owed; battlefield/sanctuary
fixtures cover combat ground read).

Visually inspected: no magenta, no checkerboard field, bank/
road/plaza transitions oriented correctly, water in pack
palette, shelf marble. Known reads: straight authored channel/
zone edges remain (layout, not art), water flow streaks bright,
marble pale, dirt bands rectangular from zone thresholds,
purple blob shadows + corruption-pool diamond pre-existing.

Metrics: `metrics/briarford-compare-after.json` (mean abs
channel diff 29.94, 55.04% pixels changed >16 vs true-before),
`metrics/after-screenshot-metrics.json`. Tile-grid metrics
measure the legacy TileKeyFor field, not the rendered material
field; not re-dumped as an after claim.

## Tests and validators (2026-12-27, exact)

- Compile: Editor/Gameplay/Data/etc. via self-test runner.
  Note: another team's in-flight `Assets/Editor/AndroidBuild.cs`
  currently misses 3 methods and breaks Editor compile; Unity
  proof runs were done with that file temporarily moved aside
  and restored byte-identical (md5
  `e716ae39c7ebbed7c2d861beda05c424`). Fix is that team's.
- `Tools/run_self_tests.sh`: **30/30 suites PASS** (incl.
  GroundField, EnvVfx256, WestMap, VisualKey).
- PlayMode `GroundAtlasRuntimeTests`: **PASS** (380 sprites,
  1 texture).
- `Tools/run_validators.py`: **81/81 PASS**.
- validate_asset_naming **11/11** (380 ground files registered
  + 256 metas), west_map PASS, tiled_map PASS, level_walk
  10/10, iso_tiles PASS (4 pre-existing gaps), no_placeholders
  PASS, env_vfx_256 PASS, candidate_integration PASS,
  material_env 61/61, texture_import_android --check PASS
  (ASTC 6×6 n=473; total model 681.6→333.4 MiB).
- validate_ch1_art256 **FAIL 21**, all pre-existing cast/VFX
  canvas-cap + Elyra magenta/purple residue; 0 ground entries.

## Limits / owed

Peninsula/opposite/island pieces; skirt/trim hooks unfilled
(pack slope/cliff/steps are full-tile grass-top pieces, not
transparent overlays — cliff mesh/AO/coping fallback remains);
reverse transition pairs; field/graves families; animated
water/foam; ford/bridge/millrace pieces; cleansed↔corrupted
and grass↔ash corners; snow/marble light-ground device check;
S6 showcase; Android atlas pack + POCO FPS/thermal proof;
independent QC promotion to final (0 final today).

## Fix round (2026-12-27, after independent review FAIL)

Candidate only; **0 ground sets final**, no Final Assets Space
promotion, no APK/publish/delete/GitHub. Review:
`Docs/GROUND-OVERHAUL-REVIEW.md`. Benchmark evidence:
`~/workspace/your_files/ground-overhaul-benchmark/` (after/,
metrics/, tools/DumpRenderedField.cs + rendered_metrics.py).

### What changed

1. **Evidence/metrics.** Rendered-field dump from the actual
   builder sampler + `GroundField.Resolve` + sprite existence
   (not legacy TileKeyFor): `metrics/rendered-field.json`,
   `metrics/rendered-metrics-after.json`,
   `metrics/rendered-metrics-before-fix-round.json` (same tool,
   pre-fix code/art). Every capture (15 fixtures + S1–S6 +
   2 details) has a JSON sidecar: camera, Elyra staging,
   active/merged renderer counts, ground groups/quads, magenta
   pixels (0 everywhere). Renderer counts accumulate streamed
   cells across the fixture sequence in one editor session —
   they are capture-session counts, not per-view budgets.
   Contact sheets regenerated (`contact-showcase` S1–S6,
   `contact-sheet` fixtures, Briarford before/after + diff).
   Grayscale + 50% derivatives for all 23 after captures.
   Befores labelled honestly: only Briarford is a true
   same-camera pair; battlefield-clearing before-supplied is a
   true before at a different camera; transitional-race
   captures are not befores; other fixtures have no canonical
   before. None fabricated.
2. **Rectangular fields.** Domain warp (PatchNoise scale 8,
   amp 2.6 wilds / 1.3 settlements) on district/zone recipe
   coords only — roads, stream channel, ford/footbridge,
   aprons, collision, props, story gates use true coords;
   settlement cores block roads at true coords. Patch scales
   n 5→6.8, m 2.6→4.6. Road ribbon half-width breathing,
   junction apron radius wobble, stream bank/fringe wobble,
   road fringe wobble, Aldenmere approach + corruption-front
   rim grading, shelf cracked-flank wobble + grass reclaim
   tongues. Variant selection: patch scale 7.5, 0.90 patch
   weight, calibrated thresholds, anti-checker (c/d never
   adjacent to c/d same material). Tufts: moisture patch field
   + stream/road distance habitat density, cluster B follows
   moisture.
3. **Transitions.** `GroundField.OwnsBoundary`: exactly one
   side paints each boundary segment (soft side ~50–80% by
   softness rank, coherent noise at segment midpoint), so
   reverse pairs render as tongues without double-paint
   stripes; dominant-foreign single piece per boundary cell.
   274 generated pieces (reverse + new pairs: grass↔corrupted,
   grass↔silt, silt↔water, grass↔road_desire, marble↔cobble,
   marble↔marble_cracked, cleansed↔corrupted, grass↔ash,
   grass↔field/graves, dirt↔packed/ash, corrupted↔ash, …)
   composited from pack base textures with wavy Wang masks in
   `Tools/ground_overhaul_integrate.py`, copies in pack
   `transitions/generated-fix-round/` + Resources; 32 handmade
   pack concave quarters wired as reverse concave; convex
   aliases to the same Wang quarter; opposite/peninsula/island
   generated for 10 main pairs. Integrated files 380→686
   (317 pack represented, 153 original-showcase). Atlas packs
   contract sprites only: 569 sprites, **2 pages**
   (8192×8192 + 4096×4096) — page budget owed, see below.
   S2 rebuilt spec-true: grass-dirt straight/convex/concave/
   pinch/T, dirt-cobble, grass-packed-cobble chain, water bank
   chain, marble-cracked, corruption-cleansed, three-material
   junction (+ detail shot).
4. **S5/S6 + shadows/pool/staging.** S5: band-1 terrace with
   cliff faces (neutral strata), slope skirt foot, stair run
   with risers, house/stall/wall/shrine foundations +
   thresholds + neutral contact shadows, behind/in-front
   sorting lane silhouettes. S6: circle/cone/line/ring
   telegraphs over grass/ash/cobble/corruption-rim arenas with
   actor silhouettes + neutral shadows (+ corruption detail);
   telegraphs read in grayscale by rim value. Prop cast/contact
   shadows neutral warm (was blue-purple), contact inset;
   HD contact-shadow decals neutralised in integrate script
   (was purple 41,18,35 → neutral ~24,23,20); terrace/riser/
   zone tints de-blued; corruption pool = inset lobed wash
   alpha 0.42/0.26 (was exact footprint 0.85 rectangle),
   collision unchanged. Millow-yard Elyra staging override
   (-41.5,-32.5): default landed inside `wagon_millow_grain`
   footprint and read as standing on the wagon/stall roof.
5. **Repetition.** Deterministic derived-fix transforms in
   integrate script (pack unchanged): variant mean
   normalisation per material; ash centred blotch removed
   (shifted-copy fill, darkened — spot grid gone in S1);
   rock green cracks desaturated; marble quadrant checker
   pulled to tile mean + ×0.88 value, c/d are flip-derived
   distinct veins; cobble/road/marble transition frame line
   softened (still visible as inset frame in S1 — owed);
   dirt/packed internal contrast pulled; water bright streaks
   toned; marsh spots softened; corrupted desaturated;
   corruption-front decal desaturated + alpha halved (brown
   scallop border gone); ground rolling-light tint contrast
   reduced (0.68+0.34n → 0.84+0.18n).

### Rendered-field metrics before → after fix round

Whole map (16,384 cells): dominant grass 57.1→61.39%,
transition-kind 59.39→30.94% (ownership: one painter per
boundary), transition-rendered 19.7→23.77% (reverse/new pairs
now render instead of base fallback; base_a fallback
363→73 cells), checkerboard 0.136→0.062%, singleton
0.76→0.47%, boundary density 0.393→0.327/cell, adjacent-
identical rendered 44.14→51.47%, straight runs ≥10 share
16.72→17.5%, max run 36→32. Per-fixture dominant/transition/
checker/singleton/run≥10/max in
`metrics/rendered-metrics-after.json` vs
`rendered-metrics-before-fix-round.json` (e.g. Briarford
23.83/16.8/0/2.34/0/9; clearing 47.66/42.97/0/0.39/0/7;
sanctuary 42.97/31.64/0.444/1.17/24.65/13; corruption
56.64/26.17/0/0.78/20.62/10; shelf 46.48/34.38/0/0.39/
18.85/13). **Spec §5 gates still fail honestly:** dominant
60–75% only in banner/wilds/marsh windows; transition <8%
nowhere (built edges + reverse tongues); straight-run share
high where remaining boundaries are built (millrace leat,
road spine, terrace, sanctuary court, stream channel).
Missing transition pairs now small (top: field→dirt Edge 37,
silt→water_deep Convex 33, grass→graves Concave 31 cells).

### Tests (fix round, exact)

- `Tools/run_self_tests.sh`: **30/30 PASS** (incl. new
  boundary-ownership exclusivity/tongue/anti-checker checks).
- west_map PASS, tiled_map PASS (495 props round-trip),
  level_walk 10/10, collision_sorting 10/10, greybox 17/17,
  gate1a_geometry PASS, iso_tiles PASS (4 gaps),
  asset_naming ground-contract PASS (686 files) but 9/11
  overall — stale grandfather + missing Presentation256 ENV
  files are other-team in-flight, not ground.
- `Tools/run_validators.py` crashes in validate_audio
  (KeyError `sfx_sanctuary_hum_loop`, other team); extras run
  individually: dialogue/world_text/difficulty/shrine/
  west_placeholder/candidate_integration/material_env/
  architecture_kit/modular_walls/pixel_perfect/env_vfx_256/
  camera/combat PASS; no_placeholders FAIL 2 and
  ch1_art256 FAIL are cast/VFX Presentation256 pair-tree
  gaps, 0 ground entries.
- Unity batchmode: BuildAtlas + CaptureFixtures (15, magenta
  0) + CaptureShowcase (placed 3497, missing 0, magenta 0).
  `Assets/Editor/AndroidBuild.cs` md5
  `c5c23750c12d797d9319f3495767b1ad` — changed since review,
  compiled fine this round, **not moved aside, not edited**.
  (20 wrongly-named peninsula files generated by this round's
  first integrate run were removed by this round; no project
  assets deleted.)

### Still owed (honest)

Independent QC final = 0. Dominant/transition/straight-run
spec gates in settlements; cobble/marble inset frame line;
marble slab checker + value vs actors on device; dirt variant
checker reduced not gone; atlas 2 pages + Android ASTC pack
proof + POCO FPS/thermal; animated water/foam; field/graves
families (proxies); skirt/trim overlay hooks; ford/bridge/
millrace pieces; cleansed scar; snow/light-ground device
check; per-view renderer budget proof (sidecar counts are
session-cumulative); canonical befores for 13 fixtures
(unrecoverable without pre-overhaul revision capture).
