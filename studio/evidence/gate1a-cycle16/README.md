# Gate 1A cycle 16 — G2/G3/G9/G10 registers/heatmap/matrix (2026-12-28, maker)

> **SUPERSEDED by D28 (2026-12-28, Neonyne): no borders, open
> soft gating.** Border FAIL legs below are historical; see
> `studio/evidence/gate-softgate-cycle18/` + LEDGER D28.

> **Gate 1A: still 0/2. G2/G3/G9/G10 NOT PASS. Chapter 1 NOT READY.**
> This lane builds the missing maker artefacts (C2-PLACE-01 advance):
> Q-8 border register, POI cadence heatmap, every-prop 4-direction
> matrix, placeholder inventory, uncoached-probe protocol.
> Headless sub-legs PASS as labelled; human/device/Neonyne legs
> **NOT RUN**. No git/commit/push; `workflows/` untouched; no asset
> edits. **Independent QC owed** — maker cannot QC own code.

Tree not frozen (parallel lanes); Blazium 0.9.149.release.
`logs/00-env.txt`, pre-edit hashes `logs/00-pre-edit-sha256.txt`.
New code: `game/tests/gdscript/test_gate1a_cycle16.gd` only
(no `.uid` generated yet; import will create it).
Registers regenerate reproducibly:
`python3 generate_registers.py` (parses `C16` rows from the test
log, asserts counts, checks every inventory path exists).

## Proof run (headless, `--aw-file`)

| Proof | Verdict | Evidence |
|---|---|---|
| `test_gate1a_cycle16` (new) | **PASS** 5 tests / 33 asserts / 0 failing, exit 0 | `logs/01-test_gate1a_cycle16.log` |
| Register generator | **PASS** all count/path asserts | `logs/02-generate-registers.log` |
| Regression targeted (4 files) | **PASS** all exit 0: town_cycle2 6/25, authored_placement 3/37, second_bowl_quest 11/192, world_models 5/2450 | `logs/03-regress-*.log` |
| Full autowork suite | **NOT RUN** by this lane (frozen rerun + QC owed) | — |

## G2 open-region / G10 Q-8 West-opening

Artefacts: `q8-border-register.csv` (19 rows),
`poi-cadence.csv` (15 unique POIs), `poi-cadence-heatmap.csv/.md`.

- POI cadence geometry proxy **PASS headless**: 15 unique POIs
  from live constants (3 coincident aliases deduped so zero-distance
  pairs cannot flatter it), nearest-neighbour p90 **6.20 s**,
  max **6.80 s** at authored 5.2 m/s — inside POI p90 ≤ 45 s with
  no cadence desert. Edges: Aldenmere gate (64,0) NN 6.80 s,
  Veywatch gate (48,-36) 6.20 s, battlefield rusher (-30,-14) west.
- Border register live state **PASS headless**: 14 registry entries;
  Veywatch/Aldenmere `sealed_by_story` with named story flags;
  barred orchard shortcut is a registered pair; dormant
  `west_ch1` ring town refused (`force_load`, loads_started=0,
  PH-01) with no authored content inside its ground
  (`RegionAuthoring.validate()` clean); `marker_mode=Off`
  selectable; West opens only on the meal flag
  (`flag_region_west_open`, regression second_bowl 11/192).
- **FAIL legs registered, not hidden:**
  1. `GAP-BRIDGE-PLAIN` — ModelStreaming bridge plain is walkable
     1100×1100 m (centre 95,0) with **no enclosing diegetic border
     body in Ch1**; sealed gates are story/interactable state and
     can be walked around on the plain. Closing this needs a
     border design ruling (where the diegetic edge sits), not
     invented invisible walls.
  2. `GAP-VISTA-FALLBACK` — `west_aldenmere_vista` fallback box
     foot 18.50×28.37 m, h=9.54: large invisible-wall volume east
     of town (town-cycle2 flag, still open; asset/placement call).
- Marker-off legibility + any-order human proof: **NOT RUN**
  (protocol in `uncoached-probe-protocol.md`).

**G2/G10 verdict: NOT PASS** (border gaps above + human legs).

## G3 collision/camera every-prop matrix

Artefacts: `g3-prop-matrix.csv` (136 rows),
`g3-dressing-matrix.csv` (12 ids), `g3-region-catalog.csv`.

- Briarford 136 placements, capsule (r=0.35) cast to AABB centre
  from **all four cardinal directions** (cycle2 proved W only):
  135 solid, **0 unblocked directions**; 2 gates
  (`briar_east_gate_b8`, `west_battle_chokepoint_gate_b7`) open
  W/E through the gate opening by design, blocked N/S (posts);
  1 walkable-low (crater h=0.68). Every row carries height,
  footprint, per-direction verdict, collision-shape count.
- Dressing: 42 solid placements = 42 bodies/shapes; 187 soft
  (grass 138, flowers 34, bush/reeds/wheat/herb) walk-through by
  design; 0 missing models.
- Region catalog classified: 324 placed / 194 lod1 /
  17 state_alternate / 15 texture / 4 excluded, none unclassified.
- Sorting/camera inputs: 90 occluders registered; camera contract
  pinned (pitch −35.264°, yaw 45°, ortho 9). Camera-look/seam
  judgement on device: **NOT RUN**. EF6 GLB door rescale still
  pending asset approval (town-cycle2).

**G3 verdict: NOT PASS** overall (device camera/seam leg NOT RUN,
frozen rerun + QC owed); headless every-prop matrix leg PASS.

## G9 placeholder inventory + uncoached diary

Artefacts: `placeholder-inventory.csv` (20 rows, PH-01…PH-20),
`uncoached-probe-protocol.md`.

- Inventory supersedes the code-only list in
  `game/docs/GATE1A-CODE-INVENTORY.md` (PH-CODE-01…10 carried in,
  plus cast/audio/VFX/dressing/town/UI/NPC/dialogue/catalog rows).
  13 rows on the main route, **strictly-final art 0**. Every
  `where` path is existence-checked by the generator; status pins
  asserted live (`CastCatalog=candidate_not_final`, audio/VFX
  `candidate`, skills 8 candidate-labelled / 1 real).
- Uncoached diary: **NOT RUN** — protocol + diary template filed,
  facilitator ≠ maker, interventions count as diary failures.

**G9 verdict: NOT PASS** (diary NOT RUN; inventory non-zero by
design until G1A-P placeholder-zero).

## Owed / next

- Independent QC of cycle16 test + registers (recount vs shipped
  sets per C2-PLACE-01 acceptance).
- Design ruling: Ch1 diegetic border (GAP-BRIDGE-PLAIN) and vista
  fallback disposition; then re-run matrix + border register.
- Human legs: uncoached marker-off probe + diary (G2/G9/G10),
  device camera/seam look (G3), frozen-tree full suite.
- Integrator: GATE-MAP/roadmap/CURRENT sync + promote inventory
  to its studio home (not edited here); ticket C2-PLACE-01 status.
