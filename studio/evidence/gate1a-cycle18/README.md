# Gate 1A cycle 18 — border/vista design prep (2026-12-28, maker)

> **SUPERSEDED by D28 (2026-12-28, Neonyne): no borders, open
> soft gating.** Border FAIL legs below are historical; see
> `studio/evidence/gate-softgate-cycle18/` + LEDGER D28.

> **Gate 1A: still 0/2. G2/G10 NOT PASS. Chapter 1 NOT READY.**
> Design prep only for decision-pack cycle17 §3 (border ruling):
> options/spec in `BORDER-VISTA-OPTIONS-SPEC.md`, matrix in
> `border-options.csv`. **No border, wall, plain resize, or vista
> change implemented; no invented walls final.** Both FAIL legs
> (`GAP-BRIDGE-PLAIN`, `GAP-VISTA-FALLBACK`) stand until Neonyne
> rules. No git/commit/push; `workflows/` untouched; no asset edits.
> Independent QC owed. Look/device/human legs NOT RUN.

## Proof run (headless, `--aw-file`, Blazium 0.9.149)

| Proof | Verdict | Evidence |
|---|---|---|
| `test_gate1a_cycle18_border_prep` (new, measurement pins) | **PASS** 4 tests / 30 asserts / 0 failing, exit 0 | `logs/01-*.log` |
| Regression `test_gate1a_cycle16` | **PASS** 5/33, exit 0 | `logs/02-regress-test_gate1a_cycle16.log` |
| Regression `test_town_cycle2_lane` | **PASS** 6/25, exit 0 | `logs/02-regress-test_town_cycle2_lane.log` |
| Full autowork suite | **NOT RUN** by this lane | — |

New code: `game/tests/gdscript/test_gate1a_cycle18_border_prep.gd`
only (pins live geometry; implements no border).

## Headline measurements

- Plain 1100×1100 m (x[−455,645], z[−550,550], top y=−1.10) vs
  authored town 140×110 m — 78.6× area, 1.10 m drop at town edge.
- Sealed Aldenmere/Veywatch gates inside town ground, walk-around
  corridors hundreds of metres wide; ch2 streaming trigger x=35 is
  29 m west of the Aldenmere gate (border ≠ streaming fix).
- Vista fallback box actually 14.80×3.00×22.69 m (335.8 m²) —
  height capped 3.0, correcting cycle16's 9.54 shorthand.
- Candidate envelopes (ground+buffer): b=10/20/30 m →
  160×130 / 180×150 / 200×170 m; b≥10 practical floor (east margin
  past gate is 6 m at b=0); b≤30 keeps dormant west ground out.

## Recommendation (prep, for ruling)

Border **B (scoped plain) + A/D diegetic dressing per side**;
vista **V3 backdrop if outside ruled border, else V1 authored COL**
(V2 interim only). Invisible walls rejected (canon §30). Decision
questions listed in spec §8.
