# Independent QC — Lane B2 Elyra crystal blade (Lane E2)

Scope: `arena-blazium/combat_candidate/elyra_blade/` +
`studio/evidence/resume-cycle1-laneB2/` only. No maker edits.
Candidate only — not integrated (grep: zero references outside its own
folder; main scene/project.godot untouched), not done.

## Verdict: PASS (candidate logic), 2 minor defects, gate delta NONE

## Re-run proof (Blazium 0.9.149 headless, this QC)
- Blade suite: `RESULT pass=61 fail=0`, exit 0 — maker claim reproduced.
- Lane B regression: `RESULT pass=38 fail=0`, exit 0.
- gdlint blade + tests: Success, no problems.
- Diagram `blade-timeline.png` viewed: readable, matches code numbers
  (idle no shards/blade, assemble 0.12, swing 0.14 hitbox live,
  recovery 0.18 disperse, cooldown 0.45, combo 10→12→18, never red).
  Minor: cooldown caption touches panel edge; assemble shards partly
  behind the Elyra disc. Diagram only, not in-engine proof.
- Headless exit RID/ObjectDB leak warnings present in both suites
  (test-created nodes, as maker noted) — noise, exit 0.

## A-114 / law checks
- PASS one crystal blade Ch.1; shards attack-only: idle/cooldown
  `shards_visible()=false`, positions empty (structural, not fade),
  alpha 0, `_draw` early-returns. Assemble/swing/recovery only.
- PASS forms disabled: dual/sword/scythe/unknown refused Ch.1;
  QC probe: still refused at chapter 3 (stubs `enabled:false`),
  crystal_blade switch accepted, current form unchanged.
- PASS RED enemy-only: violet/cyan/trail tested; QC probe confirms
  GOLD_ACCENT (1.0,0.82,0.35) does not read red (maker colour loop
  omits gold — coverage gap, value itself clean). No red literal.
- PASS DamageData compatibility: damage only via Lane B
  `DamageData.make(amount, &"elyra", swing_id, knockback)` →
  `HealthComponent.take_damage`; 10/12/18 land (100→90→78→60) with
  enemy `setup(hp, 0.0)`; documented 0.60 i-frame trap reproduced.
  Once-per-target-per-swing, arc rejects behind/beyond/outside-angle,
  aim commits at attack start (QC probe), hitbox layer 16/mask 32,
  monitoring only in swing (code + unit check).
- PASS touch button logic: Attack r64 at (w-250,h-230), no overlap
  Dodge/Interact at 1280×720, multi-touch by index, signal funnel.
  Caveats below.

## Defects (minor, non-blocking for candidate)
1. `advance()` overshoot: one `advance(10.0)` from attack start ends
   idle with combo_index=1 — combo window freshly open despite 10 s
   elapsed (window decrement runs before state transitions; leftover
   delta discarded). Real physics deltas won't show it; a hitch/pause
   delta could. Fix: carry leftover into combo-window countdown.
2. `try_hit()` consumes the target before damage applies: an
   i-frame-blocked (or null-health) first contact burns that target
   for the whole swing; retry same swing after i-frames expire still
   refused (QC probe). Documented enemy setup(…,0.0) avoids the main
   path, but mark hit only on successful `take_damage` (or document
   burn-on-contact as intended).

## Integration gaps (documented by maker, confirmed)
- No `area_entered` wiring; enemy hurtbox layer 32 doesn't exist on
  dummy — live physics overlap NOT RUN.
- Touch button draws nothing standalone (integrator Control child);
  `viewport_size` hardcoded 1280×720 in both lanes, never synced to
  real viewport — integrator must set it or placement/overlap maths
  is wrong on other resolutions. Device feel NOT RUN.
- InputMap `attack` action not added (guarded, by design).

## PASS / FAIL / NOT RUN
- PASS: 61/61 blade tests, 38/38 Lane B regression, gdlint, diagram,
  A-114 invariants, forms, colour law, DamageData path, touch logic,
  QC probes (forms ch.3, gold, arc edges, finisher overshoot, aim).
- FAIL: none blocking; 2 minor defects above.
- NOT RUN: device/touch feel, FPS, live physics overlap, in-engine
  screenshot, user look/play verdict, integration into main scene.

## Gate delta (strict)
NONE. Candidate logic only; Chapter 1 NOT READY, Gate 1A unchanged
(0/18), strictly-final art 0. Nothing here is 100% done.

Probe script: `qc_probe.gd` in this folder (gdlint clean).
