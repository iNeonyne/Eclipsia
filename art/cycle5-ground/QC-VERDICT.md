# Cycle 5 Ground/Level — QC verdict (separate adversarial pass)

Roster honesty: depth 2/2, spawning disabled (can_spawn=no), so
maker and QC were separate sequential passes by the same agent,
not separate subagents (maker subagents spawned: 0; QC subagents
spawned: 0). QC used novel probes not in the maker harness first;
coordinator should treat independence as partial and may re-QC
with a fresh agent before integration.

## Verdict: PASS-prep (candidate pack only, after QC fix round)
Validator hardening goal met at prep/static level. This does not
pass Q-2/Q-8/Gate 1A (still 0/2, strictly-final 10) and claims no
compile, walk, visual, or device proof (all NOT RUN).

## QC evidence
- Cycle4 false passes reproduced by maker probes: 15/16 semantic
  mutations PASSed Cycle4 validator 33/0 (see MAKER-REPORT).
- Novel QC probes vs pre-freeze Cycle5 validator: corruption
  Diamond order buried FAIL (diff budget), pool variant flip FAIL
  (diff budget), canonical local rename FAIL (budget; canon is
  also exact, so formatting-only reindent/comment edits PASSed
  canon as designed), cwd=/tmp run PASS 51/0 with pack tree
  hash-identical before/after, git apply --check rc 0.
- QC-found residual false pass: marsh self-test coordinate edit
  inside already-added lines (same diff budget, expect names
  intact) PASSed 51/0. Class: same-line-count edits inside added
  lines outside canonical regions. Maker fix: sha256 pack-freeze
  pins for all 10 pack .cs; probe now FAILs on freeze pin and is
  mutation #37 in the harness. Tradeoff accepted: any edit to
  the frozen candidate, even comment/formatting, now requires a
  new reviewed cycle; semantic checks remain for rebase diagnosis.
- Final: validator PASS 61 / FAIL 0; mutations 37/37 caught,
  baseline PASS, crash != caught (rc==1 + FAIL line, no traceback).
- Base: copy/ == live for all 5 files at QC time; patched/copy/
  patch/BENCHMARK byte-identical to Cycle4 (no design change, no
  new benchmark owed). External pins match live Q-8/png/meta.
- Scope: pack-only, no live integration, Q-2/Q-8 only, no
  publish/APK/spend, screenshots to Neonyne off.

## Residual risks / NOT RUN
Unity compile, in-engine self-tests, border hug/dash walk-test,
marsh read at phone size + grayscale (diamond-alpha tile, 50%
opaque, repeated over rect quad — transparent half over
GroundField MarshPool underlay, seam/edge read unproven),
uncoached probe, device/thermal. Validator pins are brittle by
design: Q-8/cliff integration, texture re-export or any pack
edit turns it red and forces rebase + re-QC (intended).
Integration gated per INTEGRATION.md: Q-0 freeze -> cliff-mesh
-> Q-8 geometry -> this pack -> compile/self-tests -> fresh
independent QC walk/phone/device; ground before combat/cast.
