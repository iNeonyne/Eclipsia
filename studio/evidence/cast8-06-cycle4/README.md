# CAST8-06 sorting/telegraph/roof wiring — cycle4 (maker lane)

Date: 2026-12-28. Maker only; **independent QC owed** (maker ≠ checker).
No git add/commit/push, no `workflows/` edits, no asset edits. Dirty
diffs in `main_3d.gd` / `remnant_dummy.gd` / `briarford_models.gd`
(other lanes) were checked first; this lane's hunks are additive and
disjoint. Capture/device/playtest/look verdict: **NOT RUN** (SC1/SC2
capture set from the ticket remains owed to QC/user).

## Audit correction (cycle3 README)

Cycle3 said OcclusionFade's only caller was the selftest. That grep
covered `game/scripts` only: `game/scenes/world/briarford_models.gd`
already registers every tall (≥2 m) town placement (unique
`<model>_<n>` ids) and fades them in `_process` (20 Hz) against the
viewport camera → ElyraProto sibling, with MultiMesh swap-out +
per-instance material alpha + shadow off/restore. `WorldSystems`
also ticks a decision-core copy (no visual nodes, nobody consumes
its alphas — redundant, left alone). So roof fade was wired in the
town/main path; this lane made it explicit + testable + aimed right
(below) rather than building a second system.

## Changes

1. **Telegraph band, both renderers** (`EnvFit.PRIORITY_TELEGRAPH=-10`,
   blob −5, body 0):
   - `game/scripts/combat3d/telegraph_decal.gd` (arena): outer disc
     priority −10, inner fill −9, `no_depth_test=false` kept.
     Material is reused on disc↔lane swap, so the band survives.
   - `game/scripts/vfx/telegraph_marker_3d.gd` (**main path**, via
     VfxManager): was priorities 1/2 (above cast bodies); now fill
     −10, rim −9, explicit `no_depth_test=false`.
2. **Enemy HP bar** (`remnant_dummy.gd:_build_hp_bar`): was
   `no_depth_test=true` (through roofs/walls); now depth-tested,
   bg `PRIORITY_PROMPT` (40), fill 41 — prompt band per ticket
   alternative, fill-over-bg guaranteed by priority not draw order.
3. **Roof fade explicit + aimed** :
   - `main_3d.gd:_load_world` now calls
     `models.set_occlusion_target(player)` (guarded) instead of
     relying only on the `ElyraProto` sibling-name fallback.
   - `briarford_models.gd`: fade logic extracted to public
     `tick_occlusion(camera_pos, target_feet, delta) -> Array[String]`
     (`_process` delegates, same 20 Hz throttle); aim point now
     `OcclusionFade.target_point(feet, 1.88)` (0.75H ≈ 1.41 m
     head/torso) instead of feet+1.0 m. 1.88 m is the provisional
     figure height (2.07 m cell); retune with EF9.

## Tests

New `game/tests/gdscript/test_cast8_06_sorting.gd` (4 tests):
decal band + depth + lane-swap survival; marker band + depth;
HP-bar depth/band/fill-over-bg; Briarford `tick_occlusion`
miss→pierce (alpha 0.22, material alpha, shadow off,
`occlusion_faded_count=1`)→exit (alpha/shadow/override restored).

Command: `bash game/tools/run_blazium.sh autowork` (full
`res://tests/gdscript` suite, log `/tmp/cast8-06-autowork.log`):
**exit 0, Passing Asserts: 38431, Failing Asserts: None** — includes
the 4 new tests (script ran, no failures). Pre-existing leak
warnings at exit unchanged in kind.

## Residuals / for QC

- **Band-order discrepancy to adjudicate**: env_fit puts telegraph
  (−10) *under* the contact blob (−5); contract 121 §6 says
  telegraph draws *after* ground+shadow and must never be hidden by
  shadow blobs. This lane applied the defined constant as ticketed
  and did not relitigate it; if QC reads 121 literally, the fix is
  swapping the two constants in `env_fit.gd` (blob −10, telegraph
  −5) — one-line, all consumers read the constants. Visual check
  (feet on telegraph) is part of the owed capture set either way.
- Roof fade covers Briarford model placements only; region-model /
  greybox roofs outside town have no occluder registration.
- `WorldSystems.occlusion` decision-core tick remains unconsumed
  (duplicate of town visual fade for 3 authored AABBs).
- Other transparent priorities untouched: `fake_halo_3d` 2,
  `authored_dressing` 1, enemy corruption ring 0 — above-body
  blended layers, outside CAST8-06 scope.
- HP bar now occludes behind geometry by design; boss-bar
  readability at arena distance is a capture/playtest question.
