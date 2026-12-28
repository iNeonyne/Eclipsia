# Cycle 6 Combat maker pack — 12-shard pool / Q-3 / Q-9 / Q-5

**Status: candidate-prep only. Q-3, Q-9, Q-5 FAIL-final. Gate 1A 0/2,
Q-1 RED, strictly-final = 10 — all unchanged.** Maker only, no
self-QC verdict; independent QC owed before integration. Nothing
integrated live, no publish/APK/spend, screenshots to Neonyne OFF
(evidence/ is internal headless proxy only). Skills read:
eclipsia_game_dev SKILL.md + design-specs.md +
encounters-balance-merge.md + vfx-deep-merge.md. Canon §27 + §32.

## What this pack does

1. **Unifies the shard pool to ONE 12-shard pool (4L/5M/3S)**,
   resolving Cycle-5 QC B1 (combat 6 vs cast 12): cast pool wins,
   combat echo-shard exception deleted. Exact allocation table for
   all 3 forms, all 9 skills (incl. Dawnbrand, Gate 1A = Dual +
   Dawnbrand only), idle orbit, morph, and all 3 ultimates — wings
   and phantom blades come from the same 12, orbit hits 0 in ult,
   self-damage never below 1 HP with health and/or repair debt.
   Machine truth `spec/shard-pool.json` == copy `ShardPool.cs`,
   validator cross-checked. Full spec: `spec/SPEC.md` (also closes
   QC B2 segmented smear, B4 skill rows, B5 orbit state machine,
   B6 metrics block, B7 palette ramp).
2. **Q-9 defect found + fixed on copy:** Signature magenta hue
   existed only in the Python model; the view always drew coral.
   Hue now in Core `TelegraphPalette.SignatureFill*`
   (0.80/0.22/0.45 candidate — retuned because the old hue's CVD
   fill-area measured 1.231 < 1.4; new 1.46 CVD / 1.80 area /
   1.74 grayscale vs coral), view selects by tier, C# self-test pin.
3. **Q-3/Q-5 carried + re-pinned:** checker parity, drawn=strike
   sampling, ≤3 telegraphs / ≤6 enemies / 0.45s floor, suppression
   order + FSE budgets. Readability evidence on copy in `evidence/`
   (grounds/grayscale/CVD/phone-shrink proxy renders).

Note: `SHARD-SPEC-DELTA.md` + `manifest.json` +
`validate_cycle6_combat.py` in this folder are a parallel narrower
delta pass (B1–B3 + sheet measurement: integrated shard layer =
3/cell, re-author required). This pack adopts that evidence;
`spec/SPEC.md` is the fuller allocation spec (B1–B7).

## Evidence (rerunnable)

- `python3 tests/test_cycle6.py` — **97/97 PASS** on copy
  (`logs/test-cycle6.txt`); FAIL on Cycle-5 copy
  (`logs/test-vs-cycle5-copy.txt`).
- `python3 tests/mutations.py` — **7/7 RED** (`logs/mutations.txt`).
- `python3 tests/make_evidence.py` — regenerates `evidence/*.png`.
- `patch/cycle6-combat.patch` (sha256 `82922532…`, vs Cycle-5 copy,
  4 files incl. new `ShardPool.cs`): apply-proofed on fresh copy,
  byte-identical.

## Benchmark sources (developer interviews via press)

- NieR:Automata / PlatinumGames — https://gameinformer.com/games/nier_automata/b/playstation4/archive/2016/06/16/platinum-games-nier%3A-automata-channels-the-action-of-bayonetta
- Hades / Supergiant (Greg Kasavin) — https://gamerant.com/hades-interview-early-access-release-dlc-covid/
- Final Fantasy XVI team — https://gameinformer.com/preview/2023/02/28/final-fantasy-16-how-square-enix-balances-so-many-different-combat-experiences?ref=astrolabe.aidanmoher.com
- Final Fantasy XIV accessibility (Yoshida) — https://www.pcgamesn.com/final-fantasy-xiv-a-realm-reborn/yoshida-interview-accessibility

## Integration-ready order (integrator-owned, after ground)

Cycle-3 palette → Cycle-4 → Cycle-5 parity patch → **this patch**
(Signature hue + ShardPool table). Integrator re-verifies Unity
compile, C# self-tests in-engine, ShardPool consumers, pool count
vs integrated C-hood-off orbit layer.

## NOT RUN (never PASS)

Unity compile, C# self-tests in-engine, in-engine
captures/readability/occlusion/wall-clip, device FPS/thermal/touch,
human phone/grayscale/CVD/muted read, checker moiré, dark-cell-as-
hole and magenta-vs-corruption misreads, 12-shard orbit clutter,
uncoached playtest, cue listening. FAIL-final stands.
