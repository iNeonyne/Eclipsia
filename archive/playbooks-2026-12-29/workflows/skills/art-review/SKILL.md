---
name: art-review
description: Take an art candidate from maker-done to a Neonyne verdict packet; NOT an art-QC gate, NOT for deciding look/identity (Neonyne only).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: role 05 · source playbooks: 126 (31, 30, 120, 121, 67, 58 pointers)
---
# Art Review — maker conformance → agent review → verdict packet

Authority: `../../126-art-agent-review-protocol.md`. This pack only
sequences it; on conflict 126 wins. Look/identity = 31, cleanup =
120, cast contract = 121, portraits = 67, verdict system = 58 §11A.
Locks: BOUNDARIES PB-D1–PB-D15 (PB-D14: no independent art-QC gate).

Identity locks (PB-D2–D5 + LEDGER D24–D26, BOUNDARIES reconciled): idle 0
crystals; no ear units, no chest/side core; blue segmented spine core back-
only (upper-back→waist, gold-framed, 8 orbs as drawn, D25); purple scarf
wrap + long tail kept (<15% with lining); black cloth gloves with gold trim;
blue/navy allowed; Dual crystal daggers combat-only, white/pale-ice never
purple. Detail: BOUNDARIES/31 — this line is a pointer, not a second lock
table. Do not finalise identity from this pack.
100%-done rule (132 §9): a candidate is never listed/shown as a finished
asset; only 100% finished + checked + Neonyne look verdict on that exact
version counts, and any later change removes it until re-verdicted.
Strictly-final art: 0 (CURRENT cycle 20); Elyra direction approval ≠
candidate verdict, cycle-20 Elyra look/integration NOT RUN. Every cast
member needs their own verdict;
changed pixels are a new candidate (126 §9.4).

## Trigger / inputs
- Trigger: maker believes an art candidate is done and it must be
  prepared for Neonyne's look verdict.
- Inputs — freeze the brief first (126 §3): subject + version +
  date + maker + source route; exact owner-spec pointers (not
  "looks like the reference"); approved reference set (or state
  none exists — a bigger ask, label it); intended context (phone
  gameplay size, dialogue box, icon slot); known compromises.
- Brief contradicts a lock → stop: brief defect for
  coordinator/Neonyne, never averaged away in review.

## Steps
1. Maker runs the §4 conformance checklist on its own candidate
   (universal §4.1, identity locks §4.2/§6, depth by type §4.3),
   pass/fail per line with evidence; fix or declare every failure.
   Unrecorded = not checked.
2. Reviewing agent actually looks at the pictures (§5.1) in the
   §5.2 viewing-pass order; lists defects by class/severity (§5.3)
   in §5.4 format, citing the lock/spec — never taste as a block.
   LOCK defects return to maker before showing; TASTE notes travel
   labelled as agent opinion and never block (§2).
3. Build evidence per §7: script-built contact sheets (labelled
   panels, true size + labelled enlargement, checker/light/dark/
   real-context backgrounds, greyscale + black-fill rows, reference
   panel, defect pins) + in-context captures + validator output.
4. Present pictures-first (§8): pictures, what-this-is, the exact
   verdict ask as options, declared compromises/open defects,
   evidence pointers. One verdict ask per packet.
5. Record Neonyne's verdict verbatim with date/version/packet
   path; iterate per §9 (classify response, fix LOCK→READ→CRAFT,
   re-run the whole loop on the new version, show the delta).

## Checks
- Packet completeness = §7.2 contents; template §13. A packet
  without pictures is not shown; unlabelled pictures are not
  evidence. Missing states appear as labelled empty slots.
- Language audit (§2/§11 AR4): agents say `candidate`,
  `conformance-checked`, `shown <date>`, `verdict: <Neonyne's
  words>` — never `approved`/`final`/`production-ready` on look
  grounds without quoting a recorded verdict for that exact version.
- Known-bad test: seeded identity violations (126 §6
  gloves/core/crystals/heraldry) must be caught and classed LOCK
  (gate AR3). Gates AR1–AR5 NOT RUN 2026-12-28; claim honestly.
- Technical proof (§10): validators/scripts are code — independent
  QC, maker ≠ checker. Technical PASS never upgrades look status;
  a look verdict never waives a technical FAIL.

## Evidence
Packet under `studio/evidence/<slug>-<date>/` (version in slug):
brief header, maker checklist, contact sheets, captures, validator
output, defect list, verdict ask + recorded verdict. Handoff per
129 §2, pinning "ran art-review v0.1.1".

## Failure modes
- Review from filenames/metrics/maker description without seeing
  images → invalid review, redo §5.1. Cherry-picked directions or
  v1 sheets evidencing v2 → evidence defect (§7.3).
- Checklist-clean argued against a Neonyne rejection → stop;
  checklist-clean ≠ good, the verdict is final (§2).
- Three rounds on the same READ defect without closing it →
  escalate with options instead of a fourth polish pass (§9.6).
- Compromise the maker knew and omitted → process defect, record it.

## Boundaries
Reviewer may never issue an art PASS/FAIL or block on taste;
maker may never self-certify look/identity. Evidence storage is
not asset approval — pushing/publishing assets keeps its own
explicit Neonyne approval. "Fix cast art" authorisation is not
completion: done = evidence packet + Neonyne verdict on that version,
and 100%-done listing only per 132 §9 (above).

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 126 (129 §5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
