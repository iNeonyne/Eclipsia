# Independent QC — Q-3/Q-9 telegraph spec (2026-12-27)

Checker ≠ maker. Skills: eclipsia-autonomous-studio, eclipsia_game_dev,
game_making_workflow, level_design. Read `q3-telegraph-20261227/SPEC.md`,
reran its prototype in this folder, re-derived strike truth independently
from live code (`EnemyStrikeVolume`, `BossTelegraph.Overlaps`,
`ArcHitTest.IsInArc`, `TelegraphVolume.WriteOutline`, `TelegraphView`)
read-only. **No live files edited.**

## Verdict

**CONDITIONAL PASS for integration (geometry + patch plan); FAIL for
final; telegraph VFX not final.** The shape-true design is correct and
the §8 patch plan anchors are current, but two small presentation defects
in the already-on-disk `TelegraphView` must be fixed in the same
integration, or the integrated result will break the spec's own
acceptance criteria. Q-9 Signature is **not** ready to author as proposed
without encounter sign-off + a safe-centre reachability check (below).
Strictly-final unchanged. Gate 1A not passed by this evidence.

## What I ran

- Maker prototype rerun in this folder: `measurements.json` and all 4
  boards **byte-identical** to maker's (`rerun-stdout.txt`). Deterministic.
- Independent measurements (`qc_measurements.py` → `qc-measurements.json`),
  strike truth re-derived from live C#, grid 0.02u (maker used 0.05u):
  IoU **0.999–1.000** all 10 shapes incl. Caster circle and Signature ring;
  false-safe ≤0.088% (polygon chords only; sagitta at r=7.4, 96 seg =
  0.004u, well inside the 0.02u band); false-danger ≤0.013%.
  Acceptance (IoU ≥0.98, false-safe 0 beyond 0.02u, false-danger ≤2%):
  **PASS** at prototype level.
- Cone rotation ×16: outline area identical, centroid axis error 0.0°.
  Tier footprint invariance holds by construction (`WriteOutline` takes
  no tier; `TelegraphTierStyle` coverage/edge/ticks strictly monotonic).
- Contrast recomputed: best edge tone vs grounds grass 3.25 / dirt 4.77 /
  marble 9.65 / corruption 8.84 — **≥3:1 everywhere**, and ≥3.26 even at
  pulse-dim ×0.85. Grayscale best-edge 3.65 / 4.73 / 10.19 / 8.64.
  Fill is hue-carried as spec admits (lock 1.18–2.44; early-windup alpha
  0.496 → 1.10–2.02; off-texels ≈1.0–1.18, i.e. footprint tint only).
- Grayscale boards viewed: cone/line/ring-hole/pool-filled/sweep/
  Signature double-edge/ticks all read without hue; grayscale files are
  exact `L(colour)` (max pixel diff 0). **PASS as synthetic evidence**
  (caveats below — not in-engine proof).
- Live-state spot-check confirms SPEC §7: bootstrap still legacy ellipse
  (`radius/0.625`, `TelegraphSprite`, boss sheet rows, `ClipTelegraph`
  centre-shift), no `ActiveVolume` in `EnemyBrain`, no boss `Volume`/
  Signature, `TelegraphSheetForRadius` + pinning self-test still present.
  Timing floors/caps in `TelegraphRules` as spec states; boss
  `TryBegin` caps its own list at 3 but is outside the shared pool, as
  spec warns.

## Findings (fix in integration, ranked)

### P1 — `TelegraphView.Show` shifts the drawn shape off the strike
`transform.position = (render.X, render.Y - 0.04f)` (legacy sprite-centre
offset carried into a mesh whose verts are already exact). That is a
ground shift of (−0.04,−0.04)u, magnitude 0.057u. Measured with the shift:
IoU drops to **0.938–0.976** (below the 0.98 acceptance), false-safe
**1.2–3.2%**, false-danger similar — a false-safe strip on the
north/east boundary, exactly what Q-3 exists to kill. Fix: remove the
offset (sorting, not position, separates decals). Add a regression probe:
view transform must equal `GroundToRender(origin,height)` exactly.

### P1 — Edge sorting is origin-relative, so "edge above every fill/actor" is false
`edge = SortingOrder(origin,height) + 4 + slot`, and `SortingOrder`
moves 50 per ground unit of depth. An actor/fill/prop only ~0.12u in
front of the telegraph origin out-sorts the edge; a second telegraph
originated further south covers the first one's edge with its fill.
SPEC §4's guarantee (actors never cover the player-side boundary, edges
above every fill) does not hold as coded. Fix: fixed high edge band
(below HUD/night-grade 9000, above world sorting range) + slot; fill
stays origin-relative. Verify against foreground occluders in-engine.

### P1 (roster gate) — Ranged volumes blow the ≤25% screen budget, quantified
Shape-true Caster disc (r=6.9 drawn) = **52% of a 1920×1080 screen**;
Support ring annulus = **59%**; Signature annulus 19.7%, slam 15%,
Swarm 4.8%. Spec names this honestly, but integration must not silently
ship it: if Caster/Support/Summoner telegraph in the Ch.1 slice, the
re-author decision (targeted circle r≈1.6–2.0 / lane) is a blocker for
those roles, not a follow-up. If they are roster-only, record the gate
in the roadmap so they cannot enter a slice un-decided.

### P2 — Q-9 Signature ring safe centre may be unreachable
Boss prop footprint is 2×2u (target radius 1.1); foot centre likely
cannot get closer than ~1.3–1.4u to boss centre, leaving a **0.1–0.2u
shell** inside the drawn safe hole (r=1.5). "Step in" would read as the
answer but not be one; the real answer is step out past 4.5u. Before
authoring: prove reachable safe centre in-engine, or widen inner radius
(e.g. authored 2.1 → safe 1.8) / take the spec's fallback (re-tier
phase-3 Slam to Signature 1.05s). Also still needs: encounter sign-off,
unique lock cue (does not exist), debut-alone staging, shared ≤3
enforcement. Proposal quality is good; it is a proposal, not ready.

### P2 — Spec/measurement wording that will mislead the integrator
- §1 "drawn = strike expanded by pr" is only loosely true. Live cone
  test is centre-angle + point-blank disc; a literal Minkowski expansion
  of the authored sector is **13.8% larger** than drawn (wedge along
  both cone edges), and the line's square corners are 1.23%
  false-danger vs rounded expansion. Drawn == **live strike code**
  exactly, which is the right contract — but §9 tests must assert
  against `Contains`/legacy formulas, never against a geometric
  expansion, or a future "fix" changes balance. Reword §1 to match §2.
- `measurements.json` `windup_s` is the tier floor, not the authored
  windup (Slam labelled 0.95s → 0.85; Pool 1.0s → 0.60). Rename or fix
  before anyone balances from it.
- Edge phone-px table quotes the iso **maximum** (×1.414). True range at
  1080p/85px-per-unit: Light **2.7–5.4px**, Standard 3.6–7.2, Heavy
  4.8–9.6, Signature 6.3–12.6. Still ≥2px at all tiers, but each
  two-tone half is only 1.35px (Light) at worst orientation — one tone
  may alias there; in-engine capture must check worst-case orientation,
  not average.
- Boards are illustrative, not proof: edge is drawn centred on the
  outline (straddles outside the footprint; in-engine strip is inside),
  ring panel silently substitutes reach 3.2 for roster 7.1, panels run
  at ~half phone scale, and the overlap board draws shape-by-shape —
  later fills cover earlier edges and the Signature hole is punched to
  background, erasing the pool danger inside it (false-safe read). It
  does **not** demonstrate edges-above-fills or safe-lane-under-overlap.
  In-engine 3-overlap capture remains owed (spec §9.5 already says so).
- Patch-plan amendment: `TelegraphView.Show` auto-exempts Ring from
  wall-clip but **not** the boss Pool (a Circle). §8-B5 must pass
  infinite clip distance for Pool/Signature explicitly, or pools will
  clip behind walls and contradict `IsWallClippable`.
- Wall-clip half-plane is still an approximation of `StrikeLine`
  occlusion at corners; §9.1 wall-clip probes must include corner cases,
  not only lane-centre.

## Integration readiness

Ready to integrate **after** the two P1 `TelegraphView` fixes land in the
same change (both presentation-only, minutes-scale, no balance/save
impact; rollback = revert view swap per spec). Order A→B→C→D in §8 is
sound; A/B disjoint after API freeze; one integrator. Signature (C)
should be split out until sign-off + safe-centre proof — A/B/D do not
depend on it. Ranged-role decision gates those roles only.

## NOT RUN (never PASS)

Unity compile + `TelegraphVolumeSelfTests.RunAll` (exists, covers
IoU/16-dir/tier/wall-clip on paper; no compiler/Unity run in this QC),
strike-regression suites, mutation check, in-engine fixed-camera
captures (colour+grayscale, 3-overlap, worst-orientation edge, actor/
prop occlusion), POCO 120 FPS/thermal/ASTC, uncoached read test
(grayscale + muted), Signature lock audio. Final promotion still owes
all of spec §9.5–9.7 plus independent in-engine QC.

## Files in this folder
- `QC.md` — this verdict
- `qc_measurements.py` / `qc-measurements.json` — independent measurements
- `prototype_telegraphs.py` / `measurements.json` / `rerun-stdout.txt` —
  maker prototype rerun (byte-identical outputs; board PNG copies deleted)
