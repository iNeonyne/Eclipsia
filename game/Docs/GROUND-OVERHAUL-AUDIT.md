# Ground overhaul audit — summary (candidate/legacy)

Full measured audit, benchmark spec, fixtures, metrics tooling and
before captures: `~/workspace/your_files/ground-overhaul-benchmark/`
(`AUDIT.md`, `BENCHMARK-SPEC.md`, `fixtures.json`, `tools/`,
`metrics/`, `before/`). Status: candidate/legacy ground, 0 ground
tiles strictly final. No gameplay code/art edited by the audit.

Headline measured findings (2026-12-27, pre-overhaul revision):
- Three overlapping ground systems: HD128 base field (19 keys,
  256×128, sorting −1000, merged meshes), CityWorld256 overlay
  patches (identical 4×4 cobble, 4×1 transition column), EnvVfx256
  shelf/water overlays. Env256 256-PPU set registered but not
  field-stamped; 54 P0 candidates not in Resources.
- Palette clash in one plane: flat 11-colour saturated grass
  (sat ≈0.58) against 9,213-colour stone / 5,702-colour dirt;
  marble luminance 0.69–0.79 out-shines actors.
- Repetition (exact 16,384-cell grid): dominant family only
  29–35% per fixture window (rule: 60–75%), transition tiles 18.3%
  of map used as field material, checkerboard index up to 13.1%
  (sanctuary zone), singleton rate 15–28% in settlements, max
  straight boundary run 56 cells, 18% of boundary in runs ≥10.
- Causes: noise-band material choice with non-directional
  transitions (never neighbour-driven), per-cell `_b` hash speckle,
  equal-ratio mixing, rectangular zones/terraces/overlay patches,
  constant-width roads, one flat sorting plane with vertex tint
  only, no dynamic light/shadow receiving, no foundations/threshold
  wear, water as overlay over corruption-pool footprints, hash
  tuft scatter instead of habitat.
- Benchmark gates: dominant 60–75%, transition <8%, checkerboard
  <1.5%/fixture, singleton <6%, boundary runs ≥10 <8% excl. built
  edges, one 256 palette family, atlas (≤2 ground groups/chunk,
  ≤2,000 active renderers — transitional capture measured 2,800 /
  374 chunks), same-camera before/after at 2400×1080 + grayscale +
  50%, independent rubric R1–R12 in `BENCHMARK-SPEC.md`.

Race warning: overhaul code (`GroundField.cs`, builder) landed
during the audit captures; only supplied screenshots + the
byte-identical Briarford capture are true "before". Transitional
captures are labelled as such in the benchmark folder. Canonical
before captures for all 15 fixtures must come from the
pre-overhaul revision (Gate 0 in `BENCHMARK-SPEC.md`).
