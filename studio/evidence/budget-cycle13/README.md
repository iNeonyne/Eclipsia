# Budget decision update — cycle13 — 2026-12-28 (LEDGER D23)

Lane scope: record + apply Neonyne's budget decision. No git
add/commit/push, `workflows/` untouched (**sync owed to Playbook
loop** — budget/master-size locks + decision-pack item 1 numbers),
no asset/`.import`/export-preset change, nothing integrated/final.

## Decision (Neonyne, cycle13)

- Sprite residency budget **256 MiB max-safe**, superseding
  80 MiB hard / 64 MiB target (target retired; code keeps
  `TARGET`/`HARD` names = 256 for check-name/JSON compat).
- Master sprites **512×768 authored in a 256×384 runtime cell**
  (2× authoring). Runtime/atlas cells stay 256×384.

Recorded as LEDGER **D23**; D8 reframed, D13 default updated;
roadmap (`03-ROADMAP-P0-P1.md` locks, Phase A/C exits, decision
table, R1, cycle update), `CURRENT.md`, `STATUS.md`, `GATE-MAP.md`
(Phase A, G6, blockers) updated. Historical cycle sections keep
their as-measured 80/64 numbers; D23 sections supersede them.
`DECISION-PACK-CYCLE13-2026-12-28.md` item 1 numbers are
superseded (pack not edited by this lane; sync owed).

## Verdict: residency still FAIL, G6 FAIL

Audit rerun on the moving tree (logs 01 before / 03 after):
static worst resident **914.23 MiB** (always 907.60 + Briarford
registry 4.19 + west_ch1 2.44; shipped 570 tex / 934.78 MiB)
**FAIL vs 256** — 658.23 MiB over, 3.57× budget. Audit
**14/20 → 15/20 FAIL**: the only flip is
`runtime_bound_lossless_le_hard` (S2 163.47 ≤ 256). Remaining
5 FAILs: `worst_resident_le_hard`, `worst_resident_le_target`
(target retired; duplicate of hard, name kept),
`shipped_page_le_2048` (36 pages), `duplicate_shipped_waste`
(48.54 MiB RGBA / 8.70 MiB bytes), `runtime_credit_active`
(flag default-off, no split pages, no integrator adoption,
tree not frozen). Mutations PASS (log 04). **The budget raise
passes no gate by itself; Gate 1A 0/2, Chapter 1 NOT READY.**

## Scenario table vs 256 (model log 02, 18/18 PASS)

RGBA MiB, overhead 37.47 incl. **Arithmetic bounds, not
residency proof** (S1 = code-reading bound, S2 = planner caps;
loader-cache/VRAM return NOT RUN).

| Scenario | Lossless | ASTC4 ÷4 | vs 256 |
|---|---:|---:|---|
| S0 audit static | 914.23 FAIL | 228.56 PASS | static FAIL |
| S1 current code, town | 274.47 FAIL (+18.47) | 68.62 PASS | town FAIL |
| S1 current code, combat 4 arch. | 358.47 FAIL (+102.47) | 89.62 PASS | combat FAIL |
| S1 current code, boss only | 184.47 PASS | 46.12 PASS | PASS bound |
| **S2 per-state caps 54+72+37.47** | **163.47 PASS** (92.53 headroom) | 40.87 PASS | **PASS bound** |
| S2 mixed ASTC4 (UI lossless) | — | 56.59 PASS | PASS bound |
| S2 cast-only ASTC4 | — | 68.97 PASS | PASS bound |
| S2 if 512 masters resident | 541.47 FAIL | — | FAIL (guard) |

Verified as tasked: S1 town ~274 FAIL, combat ~358 FAIL,
**S2 ~163 PASS lossless vs 256**. ASTC6/8 columns in the model
also read PASS vs 256 and remain **rejected for cast quality**
(cycle11) — not usable passes.

What still must happen, in order:

1. **Streaming / per-state split** — S1 (current whole-page
   loaders) fails town and combat even at 256; only the S2
   per-state bound passes, and its split pages do not exist,
   the adapter flag is default-off, and `main_3d` call sites
   are owed. Credit stays inactive until flag flip + split
   pages + integrator adoption + frozen rerun.
2. **Dedupe / page split** — 36 shipped pages >2048 and
   48.54 MiB duplicate waste fail independently of budget.
3. **ASTC (D8) still pending** — no longer arithmetic-required
   for S2, but S1 town/combat only pass with ASTC4-class
   compression (or S2 streaming), and headroom/device/look
   legs are unproven. No `.import` flipped; allowlist empty.
4. **Resident-master guard** — author at 512×768, ship 256×384
   cells. Resident 512 masters quadruple Elyra+cast caps
   (S2 541.47 FAIL). World-streaming 64 MiB byte budget is a
   conservative sub-budget, deliberately not raised.

## Code applied (maker only, independent QC owed)

- `game/tools/residency_audit.py`: `MAX_SAFE_MIB=256`,
  TARGET/HARD = 256, details/JSON `max_safe_mib`, credit
  reason updated (ASTC not arithmetic-required for S2).
- `game/tools/cast_residency_model.py`: verdicts vs 256,
  resident-master guard line, JSON verdicts.
- `game/scripts/world/cast_residency.gd`: `MAX_SAFE_MIB=256`,
  TARGET/HARD = max-safe, clamp note. Caps unchanged
  (54/72/37.47 — raising caps to fill 256 was not decided).
- `game/tests/gdscript/test_cast_residency_cycle12.gd`:
  bound test now asserts S2 fits D23 max-safe (was: fails
  hard); cycle11 explicit-cap mechanics comments relabelled.
- Both sprite validators (`game/tools/sprite_validator.py`,
  `tools/studio/sprite_validator.py`): `--master` mode —
  512×768 loose PNGs for 256×384 tiers only, geometry
  thresholds ×2 (padding, feet baseline/centre, body height),
  metrics `master`/`runtime_cell`; 512×768 without `--master`
  still FAILs the runtime cell; game validator rejects
  `.tres`/JSON under `--master`; `--master`+`--size` and
  no-master tiers (small/boss/shard) are usage errors.
  Tests: game 20/20, studio 15/15 (log 06), incl. master
  accept/reject, ×2 threshold, CLI exit codes.

## PASS / FAIL / NOT RUN

- Residency audit: **FAIL 15/20**, 914.23 vs 256 (log 03);
  mutations **PASS** (log 04). Model **PASS 18/18** arithmetic
  (log 02). Validator tests **PASS 20 + 15** (log 06).
  Residency GDScript targeted **PASS 6/29 + 9/51**, exit 0
  (logs 05-*). Full Autowork suite: **NOT RUN** by this lane.
- **G6: FAIL. Gate 1A: 0/2. Chapter 1: NOT READY.**
- Device VRAM/FPS/thermal/touch, POCO ASTC A/B, flag-on
  shipped behaviour, APK, playthrough, listening, Neonyne
  look verdict: **NOT RUN**. Independent code QC: **owed**
  (maker lane; makers never self-QC).

## Logs

`logs/00-git-status-before-count.txt`, `01-audit-before.txt`
(14/20, 80/64), `02-model-after.txt`, `03-audit-after.txt`
(15/20, 256), `04-audit-mutations.txt`,
`05-test_cast_residency_cycle{11,12}.txt`,
`06-validator-tests.txt`, `07-git-status-after-count.txt`,
`08-validate-studio.txt` (FAIL 35 pre-existing `workflows/`
navy/blue sync debt, not introduced by this lane; D23 sync
adds to that owed list).
Nothing staged/committed/pushed by this lane.
