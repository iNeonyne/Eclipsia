---
name: sprite-cast
description: Produce/validate an HD-2D cast sprite batch against the 121 contract; NOT for cleanup route (120), sheet-making (127), or look verdicts (126/Neonyne).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: 121 maker · source playbooks: 121 (120, 127, 126 pointers)
---
# Sprite Cast — contract conformance for a cast batch

Authority: `../../121-hd2d-sprite-cast-contract.md` (cell, anchoring,
directions, state sets, damage variants, Dual-dagger layering (idle 0 crystals, D24/D26), sorting,
atlas/overdraw, validator). This pack only sequences it; on conflict
121 wins. Locks: BOUNDARIES PB-D1–PB-D15; tool status: BOUNDARIES.

Identity locks (PB-D2–D5 + LEDGER D24–D26, BOUNDARIES reconciled): idle 0
crystals; no ear units, no chest/side core; blue segmented spine core back-
only (upper-back→waist, gold-framed, 8 orbs as drawn, D25); purple scarf
wrap + long tail kept (<15% with lining); black cloth gloves with gold trim;
blue/navy allowed; Dual crystal daggers combat-only, white/pale-ice never
purple. Detail: BOUNDARIES/31 — this line is a pointer, not a second lock
table.
100%-done rule (132 §9): a candidate is never listed/shown as a finished
asset; only 100% finished + checked + Neonyne look verdict on that exact
version counts, and any later change removes it until re-verdicted.
Strictly-final art: 0 (CURRENT cycle 20); Elyra direction approval ≠
candidate verdict, cycle-20 Elyra look/integration NOT RUN. Validator PASS ≠
look approval or SC1 PASS.

## Trigger / inputs
- Trigger: a cast batch (Elyra / NPC / enemy / boss / Dual-dagger tier)
  is ready to produce or hand off and must be contract-checked.
- Inputs: ticket naming character + tier + state set; cleaned
  frames (cleanup route = 120, not this pack); owner-spec pointers
  (31 identity, 30 colour law); current body batch if anchors owed.
- Precondition: brief does not contradict a lock or the identity
  flag above — if it does, stop and escalate (126 §3).

## Steps
1. Fix tier parameters from 121 §1/§8 (cell, feet origin, body band)
   and direction set from §2 (8 guaranteed; 16 stretch only after
   the 8-dir set validates). Record them in the batch manifest.
2. Author/clean frames to §3 state sets for the tier (subset states
   per §3 exception); damage variants per §4 — DMG1–DMG3 unmirrored
   overlays over DMG0, **no DMG4 file** (pulse-only).
3. Keep Dual daggers a separate combat-only layer per §5 — never
   baked into the body cell, idle hidden (0 floating crystals).
   Dagger production itself is the weapon-layer skill (123);
   Sword/Scythe/12-shard orbit art is paused — do not produce it.
4. Check sorting behaviour against town/roofs/telegraphs (§6) in
   real-renderer captures, not editor zoom.
5. Pack atlas / check overdraw per §7 (sheet route: sprite-sheet
   skill, 127). Record pitch/occupancy actuals in the manifest.
6. Run the validator (§9, Checks below); fix FAILs, fix or record
   waivers for WARNs. Assemble evidence + handoff (129 §2).

## Checks
```sh
# from repo root; tier/directions per batch (121 §9)
python3 tools/studio/sprite_validator.py --tier elyra --json <png-or-dir>
# idle crystal/shard files FAIL by default (D24 idle-0); dagger layer checks
per 123 §12 — never --expect-shards 12
```
- Batch handoff runs **without** `--no-directions` (single-file /
  partial checks only). Exit 0 = no FAIL, 1 = FAIL, 2 = usage/IO.
- Known validator caveats — label, never silently drop: navy/blue is allowed
(PB-D4/D21, validator updated cycle 11); DMG overlay grouping is **not
  yet implemented** (121 §9 check 5), so DMG counts 10/28/33 and
  zero-DMG4 are a manifest/manual check until then.
- Known-bad test: a wrong-cell or copy-not-mirror fixture must
  FAIL; if it passes, the check setup is broken, not the fixture.
- Gates SC1–SC3 (121 §10) claimed honestly PASS/FAIL/NOT RUN;
  all NOT RUN 2026-12-28. Validator PASS ≠ look approval.

## Evidence
Manifest (tier params, file list + hashes per 129 §3, validator
JSON, waivers), contact sheet, anchors/sorting captures, gate rows,
handoff file (129 §2.2) pinning "ran sprite-cast v0.1.1".

## Failure modes
- Edge contact / padding FAIL → re-register frames (120), do not
  enlarge the cell. Feet-origin drift → fix pivot, not sorting.
- Identical bytes across direction tokens = copy, not mirror
  (121 §2/§9) → mirror body + unmirrored overlay, or author it.
- Blue/navy cited as a colour-law FAIL → stale: blue is allowed
  (PB-D4/D21) and never a validator FAIL/WARN (121 §9); reserved-
  colour FAILs are purple/red/white mass.
- Verdict inheritance: changed pixels = new candidate, prior
  PASS/verdict does not carry (126 §9.4, 129 §3.1).

## Boundaries
No independent art-QC gate (PB-D14): maker conformance + agent
review prepare the packet (art-review skill), Neonyne's look
verdict decides. Validator code changes need independent code QC.
No pushing/publishing 2D/3D assets without explicit Neonyne
approval; Pixel Snapper banned (PB-D13), Unfaker allowed.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 121 (129 §5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
