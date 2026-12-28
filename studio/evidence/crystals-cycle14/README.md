# Crystals cycle 14 — companion ditched/paused (D24)

Date: 2026-12-28. Maker lane only; **independent code QC owed**
(maker never self-QCs). No `git add`/commit/push, no `workflows/`
edits (sync flagged owed), no asset integration.

## Decision recorded (LEDGER D24)

- **Crystal companion/shards DITCHED/PAUSED for now** (Neonyne).
- **No floating crystals in Elyra idle design** — idle crystal
  expectation **0**.
- **6 faceted white variant-B** recorded as **ditched/paused,
  not a lock** (supersedes the brief 12→6 direction; an interim
  6-crystal combat redesign made under that direction was fully
  reverted in this lane before delivery).
- **Candidates non-conforming for idle:** Elyra A/B/C + master +
  halo composites and baked/per-crystal shard sets carry floating
  idle crystals — rebuild owed, none final/integrated.
- **Weapon-form implications OPEN user decision:** Dual/Sword/
  Scythe shard assembly (keep / redesign / replace, incl.
  lore/story crystal-body canon) undecided. **Combat NOT
  redesigned:** existing 12-pool code/metadata stands as-is
  pending that decision, not endorsed final design. Flagged in
  `game/scripts/shard_forms.gd` header + `docs/docs/03_GAMEPLAY_SPEC.md`.

## Updated

- `studio/LEDGER.md` (D24 row + cycle-14 metrics row + D3 note),
  `studio/03-ROADMAP-P0-P1.md`, `studio/CURRENT.md`,
  `studio/STATUS.md`, `studio/GATE-MAP.md` (banner + lock lines).
- Model sheet/spec/checklist + candidate banners:
  `elyra-model-sheet-cycle10/`, `elyra-pixel-master-cycle10/`
  (PRODUCTION_SPEC, MODEL_SHEET_CHECKLIST, README),
  `elyra-pixel-bc-cycle11/`, `elyra-pixel-candidate-cycle10/`,
  `elyra-candidates-cycle9/`, `elyra-halo-cycle13/` (README +
  8DIR_TURNAROUND_SPEC).
- Validators (both): `EXPECTED_IDLE_CRYSTALS = 0`; idle
  crystal/shard layer files FAIL; game validator manifest idle
  entries must be 0, non-idle count unchanged (weapon OPEN).
  Tests updated in both validator test files.

## Proof (honest PASS/FAIL)

- Validator tests **PASS**: tools/studio 18/18, game/tools 20/20
  (`validator-tests.log`).
- Shipped manifest validator **FAIL (expected, non-conforming)**:
  `elyra_shard_forms.json` idle entries carry 12 != 0
  (`shipped-manifest-validator.log`, exit 1, 32 idle entries).
- Combat untouched proof **PASS** headless: `test_shard_forms`
  15 tests / 1,685 asserts / 0 failing; `test_combat3d` 17 /
  186 / 0 failing (`test_*.log`). Full suite NOT RUN by this lane.
- Look/device/playtest **NOT RUN**. Gate verdicts unchanged
  (Gate 1A 0/2, G6 FAIL — see GATE-MAP).

## Owed

Independent code QC; Neonyne weapon-form decision + look verdict
on rebuilt idle candidates (D3); idle rebuild without crystals;
`workflows/` Playbook sync (flagged, not edited here).
