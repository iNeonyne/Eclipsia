# Cycle7 ground maker B report

Task: validator blind-spot fix (pack-root allowlist / doc pin),
template compliance `--mutations`, candidate pack + mutation proof.
Read: cycle6-ground (README, MAKER-REPORT, INTEGRATION-SEQUENCE,
validator, evidence), cycle5-ground QC verdict, validator template.

Done: proved cycle6 validator blind to doc06 appended false gate
claim and baseline stamp/file_count swap (both PASS 12/12,
`evidence/blindspot-probe.log`), and by construction to smuggled
pack-root files and edits to any pack doc. Built
`validate_cycle7_blindspot.py` in `blindspot/` subpack (parallel maker A owns cycle7 top-level; not pinned here, coordinator pins after landing): exact recursive allowlist + sha256 for
all 84 files across cycle5/cycle6/cliff/Q8 packs, full sha256 doc
pins for doc06 + frozen baseline, own-pack allowlist + doc pins,
cycle6 parse-source semantic checks retained, read-only snapshot,
`--mutations` with crash ≠ caught. Maker evidence: 21/21 PASS,
mutations 20/20 CAUGHT (see README + evidence logs).

Not done / NOT RUN: live integration, compile, in-engine
self-tests, walk/phone/grayscale, uncoached probe, device proof.
No live tree edits. No self-QC verdict — fresh independent QC owed
(validator + ≥3 mutations + validator sha256 recorded externally,
since a validator cannot pin itself). Gate 1A 0/2, Q-1 RED,
strictly-final 10 unchanged.
