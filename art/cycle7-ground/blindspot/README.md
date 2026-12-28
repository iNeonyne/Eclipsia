# Cycle7 Ground/Level — validator blind-spot fix (candidate pack)

Skills: level_design + eclipsia_game_dev + game_making_workflow
(validator template) + eclipsia-autonomous-studio. Maker B, no live
edits, no self-QC verdict. Gate 1A 0/2, Q-1 RED, strictly-final 10
unchanged. Unity compile / in-engine self-tests / walk / phone /
grayscale / probe / device: **NOT RUN ≠ PASS** (licence exit 198).

## Blind spot found in cycle6-ground validator (proven, not asserted)

`evidence/blindspot-probe.log`: cycle6 `validate()` PASSes 12/12 after
(a) appending a false "Gate 1A PASS" claim to doc06 (board check is
substring-only) and (b) swapping baseline stamp + file_count (check
is truthy-only). By construction it also never lists the cycle5 /
cycle6 / cliff / Q8 pack roots (only cycle5 `copy/` vs `patched/`),
and never opens cycle6 README/MAKER-REPORT/INTEGRATION-SEQUENCE or
any cycle5/cliff/Q8 doc — a smuggled root file or edited verdict doc
is invisible. Same class as cycle5's BENCHMARK-only doc pin.

## Fix in `validate_cycle7_blindspot.py` (this `blindspot/` subpack;
parallel maker A owns cycle7 top-level, still in flight — coordinator
pins that root after both makers land, it is NOT pinned here)

- **Pack-root allowlist + hash pin:** exact recursive file set and
  sha256 of every file in cycle5-ground (20), cycle6-ground (10),
  q2-cliff-mesh (12), q8-geometry (42) — 84 files. Extra, deleted,
  renamed or edited file anywhere in those packs FAILs.
- **Doc pin:** doc06 roadmap and GATE1A frozen-baseline JSON pinned
  by full sha256 (substring/truthy checks kept only as diagnostics).
- **Own pack:** exact allowlist (6 files) + sha256 pin of README and
  MAKER-REPORT. Evidence logs are allowlisted by name, not hashed
  (they are this validator's own output; QC re-runs to verify).
  The validator cannot pin itself — coordinator/QC must record its
  sha256 externally; editing pins to go green is forbidden, any pin
  drift = STOP + reviewed rebase + fresh QC.
- **Template compliance:** parse-source semantic checks retained
  from cycle6 (anchors, crossings, order state, Q-8 pin parsed from
  cycle5 validator, patch dry-runs, temp sequence rehearsal
  cliff→Q8→cycle5); read-only (hash snapshot over all pinned trees,
  live targets, docs, own pack); `--mutations` self-test, crash ≠
  caught. Hardcoded values are freeze pins only (allowlist/hashes),
  the deliberate fail-closed exception documented in cycle6 README
  §3 — removing them reopens the false-pass class above.

## Evidence (maker run; independent QC still owed)

- `evidence/validation.log` — validator 21/21 PASS.
- `evidence/mutation.log` — `--mutations` 20/20 CAUGHT, baseline
  PASS: cycle6's 6 semantic mutations + 14 blind-spot mutations
  (extra root file ×4 packs, doc edits ×4 packs, doc06 appended
  claim, baseline swap, evidence-log edit, own-pack extra file,
  own README edit, deleted verdict doc).
- `evidence/blindspot-probe.log` — cycle6 blindness proof above.

Integration sequence, blockers B1–B5 and stop rules are unchanged
from cycle6 `INTEGRATION-SEQUENCE.md` (now hash-pinned by this
validator). This pack integrates nothing.
