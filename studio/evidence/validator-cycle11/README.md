# Sprite validator D21 blue update — cycle 11 (maker only)

Date: 2026-12-28. **Independent code QC OWED** (maker never
self-QCs). No `git add`/commit/push by this lane, `workflows/`
not touched, no asset integration. Neonyne look verdict still
owed for the candidate; validator PASS is not a look verdict.

## Decision applied

LEDGER **D21**: no-blue rule REMOVED — blue allowed incl. navy,
stop navy purges, residual navy no longer FAIL. Elyra small
glowing **BLUE chest core** approved direction (supersedes
no-chest-core); dress gold reduced; ear disc/fin/none PENDING;
palette PENDING. D14 heraldry stands, not reverted.
`workflows/` PB-D4 sync owed to Playbook loop (not edited here).

## Changes

- `tools/studio/sprite_validator.py` (AGENTS.md sprite
  conformance path) **and** `game/tools/sprite_validator.py`
  (batch gate): navy/blue FAIL/WARN removed on every tier.
  Navy/blue counts (and studio max-component) still reported
  as metrics only — inventory / chest-core size. Other checks
  unchanged (cell, alpha, feet, identity presence, shard
  white-dominance, directions). Validator does NOT verify
  chest-core presence/size/glow, ear choice, or palette.
- Tests synced: `tools/studio/tests/test_sprite_validator.py`,
  `game/tools/tests/test_sprite_validator.py` — navy mass,
  blue mass, and Elyra blue-core mass now assert allowed
  (metric > 0, no navy/blue FAIL/WARN); purple still not navy.
- `studio/evidence/elyra-pixel-master-cycle10/MODEL_SHEET_CHECKLIST.md`:
  no-chest-core → small glowing blue chest core; no-navy/blue →
  blue/navy allowed (D21); dress gold reduced; ear pending.
- `studio/tickets/P0-P1-TICKETS.md`: **C2-NAVY-01 RETIRED**
  (purge obsolete per D21; historical fields preserved).

## Rerun on cycle-10 candidate

Subject (same as cycle-10 report): composite + body,
`--tier elyra --no-directions`. Halo/crystal partial layers
are not elyra-tier subjects; crystal count 12 was verified
by components in cycle 10, not re-claimed here.

Before (cycle 10, superseded PB-D4): VERDICT **FAIL** —
`NAVY/BLUE mass 125px > 5px (navy=48 blue=125)` on both files,
the approved blue chest core alone.

After (this dir):
- `validator-candidate-cycle10.{txt,json}` — tools/studio:
  **PASS** both files, exit 0; metrics navy=48, blue=125,
  navy_blue_max_component=125 (reported, not a violation).
- `validator-game-candidate-cycle10.{txt,json}` — game/tools:
  **PASS** both files, exit 0; metrics navy=48, blue=125.

## Maker tests (not QC)

- `python3 -m unittest discover -s tools/studio/tests -p 'test_sprite*.py'`
  — 13 tests, OK.
- `python3 game/tools/tests/test_sprite_validator.py`
  — 17 tests, OK.

## Owed / NOT RUN

- Independent code QC of both validators + tests: **OWED**.
- Neonyne look verdict (core/gold/ear/palette): **NOT RUN**.
- `workflows/` PB-D4 wording sync: owed to Playbook loop.
- Device/playtest: NOT RUN (not in scope).
