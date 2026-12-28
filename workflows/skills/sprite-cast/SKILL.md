---
name: sprite-cast
description: Produce/validate an HD-2D cast sprite batch against the 121 contract; NOT for cleanup route (120), sheet-making (127), or look verdicts (126/Neonyne).
version: 0.1.0
status: candidate
date: 2026-12-28
owner: 121 maker · source playbooks: 121 (120, 127, 126 pointers)
---
# Sprite Cast — contract conformance for a cast batch

Authority: `../../121-hd2d-sprite-cast-contract.md` (cell, anchoring,
directions, state sets, damage variants, shard layering, sorting,
atlas/overdraw, validator). This pack only sequences it; on conflict
121 wins. Locks: BOUNDARIES PB-D1–PB-D15; tool status: BOUNDARIES.

⚠️ Identity conflict (121 header, 2026-12-28): LEDGER D24/D25 (idle
0 crystals, no ear units, no chest core) vs PB-D2/PB-D4/121. Do not
draw final identity from 121 alone until 123-Q1 reconciliation.
Elyra look verdict PASS (2026-12-28) covers Elyra as presented only;
it does not pass gate SC1 or fix transparent/shard defects.

## Trigger / inputs
- Trigger: a cast batch (Elyra / NPC / enemy / boss / shard tier)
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
3. Keep shards a separate layer per §5 — never baked into the body
   cell. Shard production itself is the weapon-layer skill (123).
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
python3 tools/studio/sprite_validator.py --tier shard --expect-shards 12 <dir>
```
- Batch handoff runs **without** `--no-directions` (single-file /
  partial checks only). Exit 0 = no FAIL, 1 = FAIL, 2 = usage/IO.
- Known validator caveats — label, never silently drop: old
  navy/blue FAIL is superseded by PB-D4 (blue core false-FAILs
  until the studio update lands); DMG overlay grouping is **not
  yet implemented** (121 §9 check 5), so DMG counts 10/28/33 and
  zero-DMG4 are a manifest/manual check until then.
- Known-bad test: a wrong-cell or copy-not-mirror fixture must
  FAIL; if it passes, the check setup is broken, not the fixture.
- Gates SC1–SC3 (121 §10) claimed honestly PASS/FAIL/NOT RUN;
  all NOT RUN 2026-12-28. Validator PASS ≠ look approval.

## Evidence
Manifest (tier params, file list + hashes per 129 §3, validator
JSON, waivers), contact sheet, anchors/sorting captures, gate rows,
handoff file (129 §2.2) pinning "ran sprite-cast v0.1.0".

## Failure modes
- Edge contact / padding FAIL → re-register frames (120), do not
  enlarge the cell. Feet-origin drift → fix pivot, not sorting.
- Identical bytes across direction tokens = copy, not mirror
  (121 §2/§9) → mirror body + unmirrored overlay, or author it.
- Blue false-FAIL cited as colour-law verdict → label per §9
  check 4; reserved-colour FAILs are purple/red/white mass.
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
