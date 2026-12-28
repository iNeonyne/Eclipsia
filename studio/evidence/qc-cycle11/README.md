# Independent QC — cycle 11 (2026-12-28)

QC lane wrote none of the cycle11 code/art. No git add/commit/push;
`workflows/` untouched; no game/art edits (evidence only here).
Blue allowed (D21) — not counted as FAIL. Device/playtest/
listening/Neonyne look: **NOT RUN**.

Tree: HEAD `6dff073`, 569 dirty entries at QC start
(`logs/00-env.txt`, file hashes `logs/00-hashes-before.txt`),
576 by end — **moving tree, not frozen**. Blazium 0.9.149.release.
**Drift during QC:** at ~12:48Z a parallel cycle12 residency-adapter
lane landed (`cast_residency_adapter.gd`, `validate_encounter` in
`cast_residency.gd`, wiring in enemy/npc/elyra layers, `main_3d.gd`
edit). That wiring currently **breaks compilation** (below), so
verdicts 1–2 are for the tree as at QC start (logs 01/03), with the
broken current-tree rerun recorded, not hidden.

## 1. Gate1a cycle11 — fast-travel guard: PASS (targeted, QC-start tree)

Code trace: `sanctuary_ledger.gd:139 can_travel` refuses
`boss_room` then `in_combat` before sanctuary/discovery checks;
`travel()` returns refusal without moving `_respawn_id`.
`world_systems.gd:91 fast_travel` checks `can_travel` before chunk
pin/load. `main_3d.gd _on_fast_travel` builds ctx from live state
(`_world_ctx().in_combat` = enemy within aggro radius, OR any aggroed
enemy; `boss_room` = aggroed boss), records
`last_fast_travel_refusal`, denied cue, returns before
teleport/persist. `_screen_data` sets `travel_blocked`;
map `can_fast_travel` honours it. No other teleporting fast-travel
caller found (grep: only mobile_hud signal → main).

Rerun: `test_gate1a_g5_g11_cycle11` **PASS 10 tests / 323 asserts /
0 failing / 0 SCRIPT ERROR, exit 0** (`logs/01-…`), matching maker
exactly. Corpus manifest SHA-256 verified
`a61f479a…` = maker claim; 12 Q14_CASE lines as claimed
(09 newer-schema `ok=false source=default`, 08 backup).

Coverage/interpretation gaps (non-blocking, recommend maker asserts):
- `_on_fast_travel` itself has **no direct assert** — test covers
  ledger + map predicate only; main ctx-building/refusal recording
  is code-trace only.
- `boss_room` means *aggroed* boss; standing in a boss room with
  boss unaggroed and outside aggro radius is not refused, and
  origin is the respawn anchor (`sanctuary_id`), not player
  proximity to a sanctuary. If spec means literal room/origin
  presence, S-13 needs a ruling + guard; as defined by maker
  (aggro = combat/boss room) it is correct.
- Success with a `place_id` absent from `SANCTUARY_POS` would move
  the ledger anchor with no teleport/persist (unreachable from the
  2-place map today).

## 2. Gate1a cycle11 — Signature (Q-9): PASS (targeted scope only)

Same suite log 01: Q9_MEASURE 8 rows, 0 mismatches each, Signature
ring r=3.8, telegraph 1.05 s, area 31.64 m², token 3, recovery 1.2 s;
rim luminance 1.0 vs 0.45. `test_enemy01_remnant_boss` rerun
**PASS 10 / 5,810 / 0, exit 0** (`logs/03-…`), matching maker
incl. phase-3 token pin 3. Sheet contract traced in
`remnant_dummy.gd:26-35,401-406,442-461,539,577` (arm on P3 entry,
consume on windup, clear on recovery/revive).

Not closed: unique pose **FAIL leg**, unique sound cue **FAIL leg**,
phone/grayscale readability NOT RUN — maker stated all three.
**G5 NOT PASS, G11 NOT PASS, Gate 1A still 0/2** (S-10/S-12,
D4 ruling, corpus 12≠44, frozen rerun owed). This PASS is the
fix, not the gate.

## 3. Residency `cast_residency.gd` probe/planner: PASS; residency: FAIL

- Autowork test (maker ran only a /tmp probe; QC ran the real test):
  `test_cast_residency_cycle11` **PASS 6 tests / 29 asserts / 0
  failing, exit 0**, twice — QC-start tree (`logs/02-…`) and after
  drift (`logs/09-…`). Covers group costs, lossless deferral
  (78.00 ≤80, husk_runner idle/walk deferred), ASTC4 fit
  (49.50 ≤64), pinned overflow flagged, LRU+release, configure
  clamps — matching maker probe claims.
- Model rerun: `cast_residency_model.py` **18/18 PASS, exit 0**
  (`logs/04-…`); S0 914.23, S1 town 274.47 / combat 358.47 /
  boss 184.47, S2 163.47 lossless / 40.87 ASTC4, mixed 56.59 —
  all match maker table. Planner code traced: pinned never
  evicted, overflow flagged `over_budget`, unpinned LRU
  (tick, then id), deferrals named, never silently dropped.
  Minor: pinned id absent from `wanted` is silently ignored
  (documented subset precondition); same-tick LRU ties break by
  id, not caller priority. Non-blocking for a prototype.
- **Residency itself still FAIL** (914.23 vs 80 hard / 64 target;
  audit not rerun by QC, model reproduces S0). **G6 stays FAIL.**
  Planner is unwired in cycle11 scope; ASTC4/device gates NOT RUN.

## 4. Validator blue update (D21): PASS

- Tests rerun: studio **13 tests OK**, game **17 tests OK**, exit 0
  (`logs/05-…`), matching maker. Navy/blue/blue-core mass assert
  allowed with metric >0; purple still not navy.
- Code: both validators count navy/blue as metrics only; no
  FAIL/WARN path references them (grep trace). Other checks
  unchanged in the tests above.
- Candidate reruns, both tools, `--tier elyra --no-directions`
  (`logs/06-…`): cycle10 A composite+body **PASS** both tools
  (was FAIL pre-D21 on blue core alone); B **PASS** (feet-centre
  WARN x155 studio / game composite only); C **PASS** clean.
- Validator does not verify chest-core presence/ear/palette —
  Neonyne look verdict NOT RUN, still owed.

## 5. Elyra B/C metrics: PASS (1 px discrepancy noted)

Independent PIL/scipy recomputation from PNGs only
(`logs/07-qc-elyra-bc-metrics.py/.txt`), all claim checks OK
except one:

| | B ready | C gentle |
|---|---|---|
| cell / bbox / feet | 256×384 / [4,31,250,368] / 368 ✓ | 256×384 / [11,30,244,368] / 368 ✓ |
| opaque px / colours / semi | 31,045 / 44 / 0 ✓ | 28,221 / 45 / 0 ✓ |
| purple / white | 6.65% / 9.07% ✓ | 7.62% / 9.82% ✓ |
| navy / blue / core+glow | 48 / 107 / 116 ✓ | 48 / 115 / 124 ✓ |
| core bbox (incl.) | x103–116 y122–134 (chest) | x112–126 y118–130 (chest) |
| layers body/halo/crystals | 29,756/340/949 ✓ | 26,768/308/1,145 ✓ |
| crystals (8-conn) | 12, sizes 31–179 ✓ | 12, sizes 59–179 ✓ |
| dress gold after | 349 ✓ | **279 measured vs 278 claimed** |

Layers pairwise disjoint, union = composite alpha, RGBA
reconstruction diff 0 px both poses. Blue is a single
8-connected component both poses (navy 48 ⊂ blue).
Discrepancies, immaterial: C dress-gold-after is 279 in the final
PNG (1 gold px at (110,89) on the dress boundary, counted
pre-shift by the build script; 744→279 is still ≈−63%).
Crystal count 12 holds at 8-connectivity / ≥5 px; at
4-connectivity B has a 1 px diagonal fragment (13) and C two
(14) — maker sizes are the 8-conn list. B feet-centre WARN
stands (ready stance). PASS = metrics/candidate production only;
placeholder palette, ear pending, hand-authored final and
Neonyne look verdict NOT RUN.

## Current-tree breakage (cycle12 drift, NOT cycle11 scope): FAIL

Rerunning gate1a suite after the 12:48Z adapter landing:
**exit 1, 323 passing / 20 failing asserts, 29 SCRIPT ERROR**
(`logs/08-…`, reproduced `logs/11-…`). Cause is the new adapter
wiring, not the guard/Signature: `Parse Error: Could not find
type "CastResidency"` (`cast_residency_adapter.gd:50`
`var planner: CastResidency = Planner.new()`; no `.uid` beside
either new file) cascading to `Nonexistent function 'shared'`
in `enemy_sprite_layer.gd:382`. Fast-travel code in `main_3d.gd`
is unchanged by the drift (re-traced). Until the cycle12 lane
fixes compilation, **the tree is not green and no gate claim can
be rerun**; residency planner test still passes because it does
not load the adapter.

## Verdicts

1. Fast-travel guard (cycle11 fix): **PASS** targeted, QC-start
   tree; main-path assert + boss-room/origin interpretation owed.
2. Signature (cycle11): **PASS** targeted; pose/sound FAIL legs,
   device readability NOT RUN; G11/Gate 1A NOT PASS.
3. Residency planner/probe: **PASS** (6/29, model 18/18);
   residency/G6 **FAIL** (914.23 vs 80/64).
4. Validator D21 blue update: **PASS** (13+17 tests, A/B/C reruns).
5. Elyra B/C metrics: **PASS** (C dress-gold 279≠278, 1 px).
6. Current tree after cycle12 adapter drift: **FAIL** compile —
   integrator/cycle12 lane to fix, then frozen rerun owed.
