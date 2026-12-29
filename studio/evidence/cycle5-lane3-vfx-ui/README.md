# Cycle5 Lane3 — VFX/UI candidate (maker report, NO self-QC final)

Candidate only. Not integrated into main/combat/town, not published,
no store art used (all textures procedural), nothing deleted.
Independent QC + user look verdict owed.

## What was inspected
Existing `scripts/combat/combat_vfx.gd` (2D pooled, 300-particle cap,
white-core crystal / purple corruption / red-danger-only colour law),
`scripts/vfx/` + `scenes/vfx/` (3D manager, fake halos, no post glow),
`scripts/ui/compact_hud.gd` + `scenes/ui/mobile_hud.gd` (wired HUD/touch).
This lane adds a small additive 2D Cainos candidate beside them; it edits
none of them and no combat logic/music/town art.

## Added files
- `game/scripts/vfx/cainos_crystal_vfx_2d.gd` — `CainosCrystalVfx2D`
- `game/scripts/ui/cainos_hud_candidate.gd` — `CainosHudCandidate`
- `game/tools/capture_cycle5_lane3.gd` — proof capture (1280x720)
- `game/tests/gdscript/test_cycle5_lane3_vfx_ui.gd` — maker tests
- Captures in this folder: `01_crystal_hit_hud.png`,
  `02_corruption_rain_lowhp.png`, `03_hud_clean.png`
  (flat procedural ground/actor stand-ins only, NOT Cainos store art;
  shot 01 used Engine.time_scale=0.15 for capture timing on llvmpipe)

## Concept (simple first)
1. Crystal blade hit: 8-frame flipbook star flash (white core, violet
   edge, additive blend, pooled x6) + 18 fast sparks + 8 slower paired
   sub-layer motes (CPUParticles2D has no true sub-emitter; paired pooled
   emitter is the honest substitute). Reduced-flash option.
2. Corruption: dark irregular disc UNDER actors (normal blend, z=-2) +
   violet rim + 12 rising motes, fade in/out. Red never used.
3. Weather sparingly, OFF by default: one rain emitter (<=110, quality
   scaled) + 3 drifting soft cloud-shadow sprites. No lights/post glow.
4. HUD: flat parchment/ink Cainos palette, 4px corners, 2px ink borders,
   no glossy gradients/bevels. HP plate + ghost-bar lag + 12 shard pips,
   objective chip, >=52px interact prompt, toast. Responsive anchored
   layout (scale clamp 0.75-1.15 vs 1280x720), tween juice (ghost lag,
   chip slide/fade, prompt pop+pulse, toast fade).

## Integration hooks needed (NOT done by this lane)
- Integrator adds `CainosCrystalVfx2D` to the world actor band; calls
  `spawn_crystal_hit(pos, dir)` on confirmed hit, `spawn_corruption_pool
  (pos, radius, seconds)` on pool placement, `set_weather(0..1, cam_centre)`
  on weather change.
- Integrator chooses this HUD plate OR CompactHud's (both top-left; do not
  stack), wires `set_hp/set_shards/set_objective/show_interact/toast` and
  `objective_tapped/interact_tapped` signals. Layer 11 vs CompactHud 10.

## Results
- Import: PASS (`blazium --headless --path game --import`, exit 0)
- Maker tests: PASS (3 tests, 26 asserts, `--aw-file=...lane3...`)
- Lint/format: PASS (gdlint + gdformat on the 4 new files)
- Captures 1280x720: PASS (3/3 saved; maker visual check only)
- Independent QC: NOT RUN (maker never self-QC)
- Device FPS/touch, in-town integration, user look verdict: NOT RUN

## Perf (estimates from stats(), not device-measured)
- Hard cap 220 live particles; shot01 two hits = 52 est., ~4 draws;
  shot02 pool+rain(0.7)=77 rain + 12 motes = 89 est., ~7 draws.
- Pools preallocated: 6 flashes, 8 spark pairs, 4 corruption pools,
  1 rain emitter, 3 cloud sprites; idle emitters hidden (0 draws).
- HUD ~8 canvas draws, 0 textures. Quality tier cuts rain/sparks/motes
  first, never corruption rim.

## Defects / open questions for QC + user
- Sparks read small at game size next to the flash (shot 01); user may
  want larger/denser or a slash arc instead. Not tuned further blind.
- Cloud shadows are subtle (alpha 0.22 gradient); barely visible in
  shot 02 — deliberate "sparing", may be too sparing.
- Shot 03 still shows the corruption pool + toast from shot 02 (30s
  durations); HUD itself is the clean-read proof.
- HUD plate duplicates CompactHud's role; integrator must pick one.
- Bugs found+fixed during maker pass: CPUParticles2D has no
  `amount_ratio` (GPU-only) — rain scales `amount`; idle pooled emitters
  drew stacked particles at origin — now hidden until spawn; HUD layout
  now runs in `_build()` so sizes are correct before first tree frame.
