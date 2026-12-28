# Cycle6 ground maker report (addendum to README.md in this pack)

Note: `README.md` + `evidence/freeze-sha256.txt` in this folder were
landed by a parallel ground pass (Q0 freeze stamp) during this cycle;
this maker verified them consistent and added the files below rather
than overwriting. One correction to README §1: cycle5 mutations were
re-run by this maker — **37/37 CAUGHT**, baseline PASS
(`evidence/cycle5-mutation-rerun.log`); validator rerun 61/0
(`evidence/cycle5-validator-rerun.log`).

Added by this maker:
- `INTEGRATION-SEQUENCE.md` — exact commands, stop rules, blockers
  B1–B5 with evidence (cliff/Q8/cycle5 all not integrated, anchors
  absent live; Q-0 stamp exists, no current tree-free confirmation;
  rebase-point decision owed; licence exit 198; Q-1 RED).
- `validate_cycle6_ground.py` — template-compliant adapted validator
  (parse source, `--mutations`, read-only): 13/13 PASS, mutations
  6/6 CAUGHT, incl. temp sequence rehearsal cliff→Q8→cycle5 rc=0/0/0.
- `evidence/validation.log`, `evidence/mutation.log`,
  `evidence/cycle5-validator-rerun.log`,
  `evidence/cycle5-mutation-rerun.log`.

Template audit agrees with README §3: cycle5 validator read-only
PASS, mutation functionally PASS (separate harness, no `--mutations`
flag), parse-source CONDITIONAL (hardcoded freeze pins/counts —
deliberate fail-closed, literally non-compliant, forces reviewed
rebase). Adapted validator above follows the template literally for
gate-state; it complements, not replaces, the cycle5 validator.

No live tree edits. No self-QC verdict. NOT RUN: integration,
compile, in-engine self-tests, walk/phone/grayscale, probe, device.
Gate 1A 0/2, Q-1 RED, strictly-final 10 unchanged.
