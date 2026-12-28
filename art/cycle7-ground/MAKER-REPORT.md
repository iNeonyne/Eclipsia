# Cycle7 ground maker A addendum (integration-prep executable)

Skills: level_design + eclipsia_game_dev. Companion to `README.md`
(B3 ruling: apply-all in one frozen window, then pin-rebase + fresh
independent QC) and `blindspot/` subpack. No live edits, no self-QC.
Gate 1A 0/2, Q-1 RED, strictly-final 10 unchanged.

Added by this maker:
- `ground_integrate.py` — executable prep, fail-closed:
  `check` (cycle6 stamp 10/10 intact, anchors absent live, 3 patch
  dry-runs rc=0 → READY-FOR-FREEZE, `evidence/check.log`);
  `rehearse` (temp-only cliff→Q8→rebase-derive→apply-rebased,
  PASS-rehearsal, `evidence/rehearsal.log`);
  `rebase --root <cliff+Q8 tree> --out <new dir>` (derives copy/
  patched/rebased patch/REBASE-MANIFEST by parsing, refuses
  existing out / out-inside-root / cycle5-already-present);
  `apply-live` (coordinator only: refuses without
  `--coordinator-ack` + `--freeze-file` containing every cycle6
  stamp hash — verified REFUSE; default = ruled apply-all,
  `--stop-after-q8` = rebase-first alternative). All patch calls use
  `--no-backup-if-mismatch` (plain patch leaves 2 `.orig`).
- `evidence/rehearsal-rebase-manifest.json` — derived, not assumed:
  Prop 549/549 parsed, pool partition 26/7/16 of 49, rect rows 25,
  diff budgets identical to cycle5 originals, WestMapLevel
  `af8e9d11…`, and **Expect count 92** (79 live + 9 cliff + 4
  cycle5; cycle5 validator pin Expect 83 must be re-derived to 92
  in post-apply pin-rebase — a count change to review, never edit
  silently to go green). Route A apply-all byte-equal to Route B
  rebase on the 5 cycle5 files (validator proves all 13 union).
- Re-ran: `validate_cycle7_ground.py` 14/14 PASS, `--mutations`
  5/5 CAUGHT (`evidence/validation-makerA.log`,
  `mutation-makerA.log`); `apply_ground_sequence.sh` dry-run rc=0,
  nothing applied (`evidence/dry-run-sequence.log`).

NOT RUN ≠ PASS: live integration (no freeze declared — B2),
Unity compile / in-engine self-tests / `[Q2-CLIFFMESH]` trigger
(licence exit 198, B4), walk/dash, phone/grayscale, probe, device.
Next: coordinator declares freeze on
`evidence/freeze-scope-sha256.txt`, runs apply-all script, then
pin-rebase (Expect 92) + fresh independent QC before combat/cast.
