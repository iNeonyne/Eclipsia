# Frozen-tree gate checklist (R11, R1)

Round-0/1 gates were snapshots on unfrozen trees (416 files changed
mid-run in QA-16). Round 2 verdict requires a stamped frozen run.

## 1. Freeze

- [ ] Coordinator announces freeze window; all 7 help agents +
      integrator stop writing `~/workspace/Eclipsia`.
- [ ] Record freeze stamp: date/time (Asia/Damascus), file count +
      hash manifest of `Assets/`, `Maps/`, `Tools/` (or git-style
      listing) saved with the evidence pack.
- [ ] Confirm no Unity editor/batch process holding the project;
      licence active before captures (verify, don't assume).
- [ ] Known external breaks listed up front (e.g. other-team
      validator fails) with owner — ground entries must be 0, and
      external fails are reported, not hidden or "fixed" by ground.

## 2. Gate run (single frozen revision, in order)

- [ ] Compile all assemblies clean (editor + player scripts).
- [ ] `Tools/run_self_tests.sh` — expect 30/30; record exact count.
- [ ] `Tools/run_gate.py` stamped run; save full log + exit code.
      RED/UNFROZEN stamp = verdict cannot pass, whatever captures show.
- [ ] Validators: west-map, Tiled round-trip, level-walk,
      collision/sorting, gate1a geometry, naming, art256
      (0 ground entries), benchmark validator.
- [ ] Rendered-field metrics re-dumped from the actual sampler on
      this revision: dominant/support/accent per fixture window,
      transition-rendered %, checkerboard %, singleton %,
      boundary runs ≥10, max straight run — vs spec §5 gates
      (dominant 60–75%, transition <8%, checkerboard <1.5%,
      singleton <6%). If a gate is to be redefined (e.g. transition
      % after reverse tongues), spec revision recorded with
      reasoning **before** scoring — never silent pass.
- [ ] Mutation check: forcing checkerboard variants fails the suite.
- [ ] Atlas: page count/sizes recorded (was 2 pages 8192+4096);
      Android ASTC pack attempted in build or explicitly owed
      (no APK without Neonyne go — owed is honest, claimed is not).
- [ ] Per-view renderer/ground-group counts in capture sidecars
      (not session-cumulative).

## 3. Evidence integrity

- [ ] All captures from the frozen revision only; any post-freeze
      edit invalidates captures after it — re-freeze and recapture.
- [ ] Contact sheets generated after captures; mtimes verified
      newer than every contained capture.
- [ ] Sidecars + grayscale/50% derivatives complete per capture
      (count check: derivatives = 2 × captures).
- [ ] Magenta px = 0 in every sidecar; palette spot-check
      (purple = corruption only, no bright red ground, navy =
      church/route only).
- [ ] Before/after labelling per recapture spec (fix1 → fix2;
      Briarford original pair only).

## 4. Handoff to reviewer

- [ ] Pack path + freeze stamp + gate log + metrics JSON +
      scoring sheet (05) sent to independent reviewer (made none
      of round-2 art/code).
- [ ] "Still owed" list written by integrator and checked against
      captures (device FPS/thermal, ASTC, animated water, etc.).
- [ ] No Final Assets Space promotion, no APK/publish/push
      without Neonyne's explicit go.
