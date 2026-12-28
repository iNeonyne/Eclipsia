# Gate soft-gating cycle 18 — no borders, open soft gating (2026-12-28, maker)

> **Decision D28 (Neonyne): NO BORDERS — open soft gating.**
> **Gate 1A: still 0/2. G2/G3/G9/G10 NOT PASS. Chapter 1 NOT READY.**
> Border FAIL legs removed as G2/G10 border legs by design decision;
> no criterion passes by this decision. Independent QC owed.
> Marker-off/any-order human, uncoached probe, device, look legs
> NOT RUN. No git/commit/push; `workflows/` untouched (sync owed);
> no asset/scene edits.

## Ruling applied (cycle18 border-prep option C)

- **Traversal open:** 1100×1100 m bridge plain, no enclosing
  border/wall ring; sealed Aldenmere (64,0) / Veywatch (48,−36)
  gates can be walked around by design.
- **Soft gating only:** `sealed_by_story` locks the gate
  interactable until its story flag (`flag_aldenmere_open` /
  `flag_veywatch_open`); quest machines refuse early/out-of-order
  beats (early arrival = exploration, sets no flag); danger /
  regional-band scaling teaches the route.
- **Border FAIL legs removed:**
  - `GAP-BRIDGE-PLAIN` — no longer a FAIL leg. Open plain is the
    design; its unauthored emptiness and finite fall-off edge are
    content-completion debt, not a pass and not a border leg.
  - `GAP-VISTA-FALLBACK` — removed as G2/G10 border leg,
    reclassified **G3 collision debt**: fallback box
    14.80×3.00×22.69 m (335.8 m²) vs rotated vista silhouette;
    authored COL/proxy still owed. Not passed, not silently kept.
- **Streaming scope:** proximity load 155 m / unload 225 m
  hysteresis, threaded load + per-frame build budget unchanged.
  Every non-dormant compass region (`ch2,east,north,center,south,
  ch3,ch9,crossgame`) is load-eligible regardless of chapter/story
  flags — `ModelStreaming.streaming_eligible()`; state flags swap
  authored variants only, never gate a load. ch2 preload trigger
  x=35 (29 m west of Aldenmere gate) is by design; resident cost
  accepted under D27 guide (WARN/optimization debt, device NOT
  RUN). Sole exclusion: PH-01 dormant `west_ch1` duplicate town
  scene (content disposition; ground open; not a border/story
  gate). Pin/force-load use the same eligibility.

## Code changed (contract, no behaviour change to traversal)

- `game/scripts/world/model_streaming.gd` — D28 contract,
  `SOFT_GATING_OPEN_WORLD`, `streaming_eligible()` used by
  `force_load()` (unknown/dormant refused as before).
- `game/scripts/world/interactable_registry.gd` —
  `SOFT_GATE_STORY_LOCKS` data contract + D28 comments.
- `game/scripts/world/region_authoring.gd` — PH-01 wording:
  dormant scene not instantiated/presented; ground open.
- Tests: new `game/tests/gdscript/test_gate_softgate_cycle18.gd`;
  cycle16/cycle18-prep test framing updated to D28 (geometry pins
  and assertions unchanged).

## Proof run (headless, `--aw-file`, Blazium 0.9.149)

| Proof | Verdict | Evidence |
|---|---|---|
| `test_gate_softgate_cycle18` (new) | **PASS** 4 tests / 45 asserts / 0 failing, exit 0 | `logs/test_gate_softgate_cycle18.log` |
| Regression `test_gate1a_cycle18_border_prep` | **PASS** 4/30, exit 0 | `logs/test_gate1a_cycle18_border_prep.log` |
| Regression `test_gate1a_cycle16` | **PASS** 5/33, exit 0 | `logs/test_gate1a_cycle16.log` |
| Full autowork suite | **NOT RUN** by this lane | — |
| Marker-off / any-order human, uncoached probe | **NOT RUN** | — |
| Device / look | **NOT RUN** | — |

New test pins: bridge ground adds exactly ground collision+mesh
(no border bodies), walk-around corridors >100 m past both gates;
sealed gates blocked pre-flag / open post-flag; streaming
eligibility = non-dormant only (8/9 regions), dormant/unknown
refused, hysteresis, ch2 preload by design; Ch2 beat refused in
Ch1 (`outside_play_window_ch2`) and out-of-order, no flag set;
band scale clamped [0.85,1.15] spot check.

## Gate docs updated

LEDGER D28; GATE-MAP (D28 banner, G2/G3/G10 rows, blockers);
CURRENT (headline, cycle16 bullet, next-list); CHANGELOG entry;
DECISION-PACK-CYCLE17 §3 marked resolved; doc06 §4.3/Q-8 detail/
checklist/open-world evidence row redefined to soft gating.
Historical cycle16/cycle18-prep evidence bannered superseded
(history preserved; cycle16 register generator must not be
re-run as current verdicts). STATUS/03-ROADMAP/`workflows/`
sync owed to the sync/Playbook loops (not edited by this lane).

## Still owed (honest)

Independent code QC; marker-off + any-order human legs;
uncoached probe; POI/content cadence at open scale (empty plain
is debt); vista authored COL/proxy (G3); frozen-tree rerun;
device streaming/residency proof under D27.
