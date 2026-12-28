# Cycle 5 Combat/VFX lead pack — checker parity / drawn=strike / re-QC

**Status: candidate-prep only. Q-3, Q-9, Q-5 all FAIL-final. Nothing
integrated live, nothing final.** Live `~/workspace/Eclipsia` read-only
(TelegraphView `a9ce09ea…`, TelegraphVolume `e4e1c221…` — unchanged
from cycle-3/4 record, re-hashed this cycle). Skills:
eclipsia_game_dev + game_making_workflow + eclipsia-autonomous-studio.
Roster note: this agent ran at depth 2/2 (can_spawn=no), so maker and
QC were sequential passes by the lead, **not** separate agents —
coordinator should route one truly independent QC before integration;
QC-REPORT.md is written adversarially to make that cheap. Gate 1A
0/2, Q1 RED, final=10 unchanged by this pack.

## Defect found + fixed: checker parity (Q-3 fill, Q-9 Signature)

Cycle-4's two-tone fill split on-texel tone by `(x + y)` parity, but
the Bayer on-set is parity-correlated (every low Bayer rank sits on
an even-parity cell). Measured on the cycle-4 tile: **Light dark
0/48, Standard 0/80, Heavy 32/160 (20%), Signature 64/192 (33%)**.
So Light/Standard fill was still single-tone (1.251:1 on grass,
under the 1.4 target) — cycle-4's 2.400 area metric assumed a dark
cell those tiers never drew.

Fix (this pack, on copy of cycle-4 copy): pattern logic moved to
Core `TelegraphFillPattern` (single source; view consumes it, C#
self-tests measure it — D1 lesson applied to pattern, not just
palette). Dark assignment `(x + (y >> 1)) & 1`, decorrelated from
the Bayer threshold. Coverage/footprint/alpha/tier density
unchanged. Measured dark share: **Light 16/48 (33%), Standard
48/80 (60%), Heavy 80/160 (50%), Signature 96/192 (50%)**; every
4×4-texel (0.25u) window at every phase offset holds both tones,
minor share ≥1/3 (C# self-test pinned per tier). Fill area metric
with tones each tier really draws: **2.400:1** standard hue,
**1.724:1** Signature hue, worst core ground, progress-0 alpha.

## Drawn = strike (verified, no change needed)

Replica sampling of `WriteOutline` polygon vs `Contains` (incl.
ArcHitTest point-blank disc), 16 rotations × 4000 pts × 7 cases
(circle ×2, ring ×2, cone 130°/120°, line): mismatch only inside
the chord band, max edge distance **0.0019u**, zero mismatches
>0.02u from an outline edge. Chord sagitta at largest drawn radius
(4.5u, 96 seg) = 0.00241u = 0.62px @256PPU false-safe band. Fill
triangulation (ring strip index pairing, cone fan, clipped-circle
fan) sampled exact: 0/60000 mismatch vs outline polygon
(`logs/qc-triangulation.txt`).

## Re-QC carry (unchanged scope, re-run this cycle)

- Q-9 sheet validator: PASS (robust 1.18–1.51, height 1.241,
  IoU 0.38–0.60) — `logs/q9-validate.txt`. Pose/band-warp visual
  and in-engine read still NOT RUN; FAIL-final stands.
- Q-5 cycle-2 wiring validator: PASS pack-consistency (14 wired,
  10 blocked call-free, 9 sheets, 24 rows) — `logs/q5-validate.txt`.
  FAIL-final stands.
- Ultimate self-damage model: 88/88 tests OK —
  `logs/ultimate.txt`. Canon proposal unchanged
  (`ULTIMATE-CANON-PROPOSAL.md`); writers/coordinator record, Ch.8,
  no Ch.1 queue jump.

## Evidence

- `tests/test_cycle5.py` **29/29 PASS** on copy; FAIL on cycle-4
  copy (parity/source pins) — `logs/test-cycle5.txt`,
  `logs/test-vs-cycle4-copy.txt`.
- Mutations **6/6 RED** (`tests/mutations.py`, `logs/mutations.txt`)
  after strengthening two pins that initially stayed GREEN
  (self-test-pin wording, Bayer threshold) — caught and re-run.
- `patch/cycle5-combat.patch` (sha256 `1ce9f64d…`, vs cycle-4
  copy, 3 files): apply-proofed on fresh copy, byte-identical.

## Integration-ready order (after ground, integrator-owned)

1. Q-3 bootstrap swap + cycle-3 palette patch (or cycle-4 copy as
   base) → cycle-4 patch → **this cycle-5 patch** (pattern parity).
2. Q-9 Signature palette must override fill hue via
   `TelegraphPalette`/alias, never a new literal; Signature tier
   inherits `TelegraphFillPattern` split under its hue.
3. Q-5 wiring/split/suppress per its pack; ultimate stays Ch.8.
4. Integrator re-verifies: Unity compile, C# self-tests in-engine
   (incl. new parity pins), no other `FillColor`/pattern consumers.

## NOT RUN (never PASS)

Unity compile, C# self-tests in-engine, in-engine
captures/readability/occlusion/wall-clip, device FPS/thermal/touch,
human phone/grayscale/CVD/muted read, checker busyness/moiré at
phone size, dark-cell-as-hole misread check, uncoached playtest,
cue listening. FAIL-final stands until independent QC + those pass.
