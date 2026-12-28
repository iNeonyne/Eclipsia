# Town/perf cycle3 — env apply (town files only)

Candidate, NOT final. No quest/Elyra/UI/main edits. Checklist steps
3 (exposure, main.tscn/main_3d) and region_models linear filter NOT
done — outside town-only scope, still open for integrator.

## Applied
1. Ford props 9 (#5 removed) into `_props()` in
   `scenes/world/briarford_models.gd`, exact cycle4 paste lines.
   placed 127->136, col_converted 95->104.
2. Atlas swap: dry-run 28/28 change, 14/14 diverge, errors [];
   `--apply` backup `~/workspace/backups/env-fit-atlas-swap-20261228-052450`,
   verify_fails []; both shared dirs now hash-equal to source set;
   atlas 640 rebuilt (sha 97945215...), emission unchanged.
   ATLAS_CELLS untouched.
3. Linear filter: `_nearest_filter` -> `_linear_filter`,
   LINEAR_WITH_MIPMAPS (probe cottage_surf filter=3).
4. Ground UV detail: `_authored_ground_mesh` UV = world/4 m;
   `_ground` albedo_texture + linear filter. DEVIATION: source
   detail centred ~131 grey (sd 5.4) would multiply ground to
   ~0.21 linear, so project copy is brightened/remapped
   `assets/models/registry/shared/ground_detail_grass_bright_512.png`
   (mean 237.7, sd 15.6, contrast x3.5). Vertex colour stays hue
   authority. Ford water desat (0.32,0.42,0.45) also applied.
   Note: `TEXTURE_REPEAT_ENABLED` enum does not exist in this
   Blazium build (parse error, town missing in first capture);
   line dropped, tiling works in captures.

## Proof (real Blazium, town_perf_probe, 960x540, ortho 9)
- Before: plaza draws 68, ford 61, worst 81, route PASS.
- After: plaza 71, ford 72, spawn 83, shrine 57, alba 66,
  worst 83 (tier design, <=150), route PASS blocked=0,
  visible placeholders none. Ford +11 draws = 9 new props
  (unique signpost/haystack/pot surfaces + shadow); plaza +3.
- Lum: plaza 0.520->0.521, ford 0.443->0.456; magenta 0%.
- Captures before_*/after_* in this folder; ford props read on
  both banks, none in water, ground detail subtle mottling.
- Import: town textures/atlas/ground reimported; full --import
  hit 300 s timeout at 67% on other lanes' sprite reimports
  (not town files) — full import NOT RUN to completion.
- Device/FPS/touch/playtest/Neonyne verdict: NOT RUN.
