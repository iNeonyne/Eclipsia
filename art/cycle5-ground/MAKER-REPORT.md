# Cycle 5 Ground/Level — maker report (candidate, NOT final, NOT integrated)

Skills: level_design, eclipsia_game_dev, eclipsia-autonomous-studio.
Scope: Q-2/Q-8 ground validator hardening only. No design/art/code
change: copy/, patched/, patch and BENCHMARK.md are byte-identical
to Cycle4 (verified cmp), so no new benchmark was owed; Cycle4
benchmark (CrossCode/Eastward/Hyper Light Drifter/Death's Door)
carries unchanged. No live-tree integration (coordinator does).
Compile/walk/device: NOT RUN.

## Why: Cycle4 validator false passes (maker probes, empirical)
15 of 16 semantic mutations applied to a temp Cycle4 pack with a
regenerated patch still PASSed 33/0: wrap assignments in if(false)
dead code; wrap assignments as a string literal only; IsMarshPool
||->&&; negated predicate return; marsh u/v UV repeats swapped;
degenerate FootprintQuad triangles; sortingOrder buried
(order-30000); GroundField marsh branch band==0->band==99; silt
apron comment-only; duplicate rect row (set equality); 
BorderMarshDistance sign flip; VisualKey dead return; marsh
self-test neutered; variant pinned to 'a'; fallback Diamond order
buried. (16th probe anchor missing, not counted.) Root cause:
presence-substring checks without logic/order/dead-code/scope
control, set-based rect compare, unchecked self-tests, no
base-drift or external-input pinning, texture check that a blank
tile would pass, meta values recorded not asserted.

## Hardening in validate_cycle5_ground.py (61 checks)
- Canonical exact bodies (whitespace-normalised, comment-stripped)
  for IsMarshPool, IsCleanWaterPool, FootprintQuad, marsh branch,
  MarshDecalTexture, BorderMarshDistance, GroundField band==0
  marsh block, VisualKey pool case. Any logic edit fails closed;
  updating canon is a reviewed-cycle act, never a red-run fix.
- String-blanked code view for code checks; brace matching
  ignores braces inside strings; if(false) banned in patched files.
- Pack shape: copy/ == patched/ == 5-file allowlist, per-file
  diff line budgets (GF +82/-0, ST +18/-0, VK +18/-1, GB +134/-56,
  PA +40/-0), LF/no-BOM/final-newline, brace balance.
- Base drift fail-closed: copy/ must equal live tree (currently
  does, all 5); external inputs sha256-pinned (Q-8 WestMapLevel,
  marsh png a/b + meta a/b, BENCHMARK.md) so Q-8/cliff integration
  or texture re-export forces re-QC instead of silently changing
  the verdict.
- Q-8 parse completeness: 549/549 Prop(level, calls matched;
  pool partition marsh/clean/corruption = 26/7/16 of 49, blocking
  flags asserted; marsh/clean overlap pinned to
  [crossing_s2_deep_marsh, crossing_e2_deep_marsh,
  pool_briar_marsh] (marsh-first order is load-bearing because
  IsCleanWaterPool matches "_marsh").
- Rect table: 25 rows, no duplicates, raw initializer rows == 25.
- Self-tests: Expect(failures, count == 83 + 4 marsh expects named.
- Textures: meta wrapU/V=1, filterMode=0, sRGB=1, PPU=256 exact;
  512x256, opaque fraction 0.500 (diamond-alpha tile — repeated
  over a rect quad, half the quad is transparent over the
  GroundField MarshPool underlay; visual read still NOT RUN),
  distinct RGB 11, purple 0.000, mean G>R and G>B.
- Patch byte-exact vs in-memory diff, applies to pristine copy,
  full-tree equality both directions; validator read-only over
  the whole pack tree (hash snapshot before/after).
- Pack freeze (added after QC probe): sha256 pins for all 10
  pack .cs files. QC showed a same-line-count edit inside
  already-added lines outside canonical regions (marsh self-test
  coordinate) passed budget+canon; frozen candidate means any
  edit, even comment/formatting, is a new reviewed cycle.
  Semantic checks remain as rebase diagnosis, not the only gate.

## Evidence
- Validator: PASS 61 / FAIL 0 (evidence/validation.log).
- Mutations: 37/37 caught, baseline PASS, crash != caught
  (rc==1 + FAIL line + no traceback required)
  (evidence/mutation.log). Set = Cycle4 14 + 15 false-pass
  probes + 7 pack-shape attacks (extra/deleted file, copy drift,
  CRLF, benchmark edit, unrelated edit, malformed rect row)
  + 1 QC-found freeze probe.
  One harness-found validator crash (deleted patched file) was
  fixed to fail gracefully before the final run.
- NOT RUN: Unity compile, in-engine self-tests, border hug/dash
  walk-test, phone/grayscale captures, uncoached probe, device.
  NOT RUN != PASS. Gate 1A unchanged (0/2), strictly-final 10.

## Integration (coordinator, dependency-first; see INTEGRATION.md)
Ground before combat/cast. Order: Q-0 freeze -> Q-2 cliff-mesh ->
Q-8 geometry -> this pack -> compile + GroundField self-tests ->
independent QC walk/phone/grayscale/device. Any base drift,
external-pin mismatch or canon mismatch at integration = stop,
rebase, re-run validator + mutations, fresh QC. Do not update
pins/canon to make a red run green.
