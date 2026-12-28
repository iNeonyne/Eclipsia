# Transitions regeneration plan (candidate; run only on stamped tree)

Ground rules (level_design/ground-terrain-design): every material pair
has a declared relationship (hard built / worn / wet / ecological /
violent edge), intermediate material where direct adjacency is
implausible (cobble→packed→grass; deep→shallow→silt→bank), width varies
with cause, corners audited (convex/concave/diagonal pinch/T/three-
material), 512×256 diamond at 256 PPU, edge pixels match neighbours,
never flip directional wear/flow/plough.

## Already landed by Q-0 (Docs/GROUND-FIX2-MANIFEST.json, verify at freeze)

- `transitions_regenerated_from_new_bases`: 154
- `transitions_value_transformed`: 139
- `transitions_generated_new_pairs`: 208
Integrator re-verifies these lists against files on disk at freeze —
counts in a manifest are not proof the PNGs match new bases.

## Regen order (deterministic script, idempotent, regen = winners)

1. **Corrupted** from new `ground_corrupted_{a,b,c}` core (pools):
   all `trans_corrupted_*` + reverse pairs; pool edge/corner pack files
   stay superseded (incomplete kinds, baked neighbour) — never integrate.
2. **Water/marsh/silt** from water-families bases: deep/shallow/marsh/
   silt pairs both directions; foam ~1%; no t-axis flow set exists —
   flag t-running reaches, do not flip directional flow; new art ticket.
3. **Field/graves/ford/cleansed/shrine** pairs (owed families now have
   bases); shrine material append-only (never renumber material ids).
4. **All marble/dirt/rock `trans_*` stems**: masked transform over the
   full stem set (7 samples ≠ completeness — enumerate stems from disk,
   assert coverage = 100% in script output, list any stem skipped).
5. **AO suppression rule** in builder/integrate script + self-test:
   AO alpha max ≤62, opaque AO px = 0 (frame cause; s5 AO×8 superseded
   at alpha 205 must never return).
6. Port frame/repetition transforms into
   `Tools/ground_overhaul_integrate.py` so regeneration reproduces the
   winners byte-for-byte; run twice, assert identical hashes (idempotent).

## Completeness checks (script-asserted, logged)

- Every ordered pair the sampler can emit has edge×4 + convex×4 +
  concave×4 (+ opposite/peninsula/island where sampler emits them);
  missing kind = FAIL line naming pair+kind, not silent fallback.
- Edge-pixel continuity vs both neighbour bases; magenta px = 0;
  outside-diamond px = 0 except skirt overlays (by design, hang over
  drop edge) — whitelist skirt/trim explicitly.
- Value law: ground darker/quieter than actors/telegraphs; marble
  bright px 0% target, water variant ΔL ≤3.4 (offline sim values from
  spec §4 are predictions — in-engine recapture decides).
- Composition metrics re-dumped from actual sampler after warp/recipes:
  dominant/support/accent per fixture window, transition %, checkerboard
  %, singleton %, boundary runs ≥10; spec-revision decision recorded
  BEFORE scoring if gates change (never silent pass).
- Mutation check: force checkerboard variants → suite must FAIL.

## Then

Atlas repack (measure pages/renderer groups vs 921 packable baseline;
pool decals + Pieces excluded from ground atlas with reasons recorded),
compile ComposeMaterial, freeze, proof plan. Any regen after freeze
invalidates captures — re-freeze and recapture.
