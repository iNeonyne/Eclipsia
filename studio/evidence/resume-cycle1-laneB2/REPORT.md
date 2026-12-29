# Lane B2 Elyra crystal blade — resume cycle 1 report

A-114 ruled 2026-12-29 implemented as candidate: ONE crystal blade in
Chapter 1, shards on attack only, no idle floating crystals, forms later.

## Files (new only, claimed scope)
- `arena-blazium/combat_candidate/elyra_blade/blade_data.gd` — combo
  numbers, colours (never red), disabled Dual/Sword/Scythe stubs.
- `arena-blazium/combat_candidate/elyra_blade/elyra_blade.gd` — state
  machine idle/assemble/swing/recovery/cooldown, shard layout, arc
  hitbox (layer 16/mask 32), Lane B DamageData out.
- `arena-blazium/combat_candidate/elyra_blade/touch_attack_button.gd` —
  Attack r64 sibling CanvasLayer + final-layout spec in README.
- `arena-blazium/combat_candidate/elyra_blade/tests/test_elyra_blade.gd`
- `arena-blazium/combat_candidate/elyra_blade/README.md` — integrator
  checklist included.
- `studio/evidence/resume-cycle1-laneB2/blade-timeline.png` (+ script)

Lane B originals, main scene, project.godot untouched (Lane B suite
re-run pass=38 fail=0 after this lane).

## Numbers
Combo 10/12/18 dmg; assemble 0.12/0.08/0.10, swing 0.14/0.14/0.18
(hitbox live only here), recovery 0.18/0.18/0.32 (shards disperse);
buffer 0.10 s, combo window 0.35 s, finisher cooldown 0.45 s; rooted
assemble/swing, 40% recovery; aim commits at attack start.

## Key finding for integrator
Enemy HealthComponent must be `setup(hp, 0.0)` — Lane B default 0.60 s
i-frames eat combo hits 2–3 (tested trap). Enemy hurtbox layer 32 does
not exist on dummy yet; live physics overlap NOT RUN.

## Proof
- Headless Blazium 0.9.149: `RESULT pass=61 fail=0`, exit 0. Covers
  idle no shards/blade (empty positions, alpha 0), assemble shards/no
  hit, swing blade+hit window/once-per-target/arc rejects, recovery
  disperses/no hit, buffered chain, combo window + drop, finisher
  cooldown blocks attack, form switching refused (dual/sword/scythe/
  unknown), blade colours not red, hitbox layers, touch button
  non-overlap vs Dodge/Interact.
- gdlint: Success, no problems.
- Diagram: blade-timeline.png (maker-viewed, readable).

## PASS / FAIL / NOT RUN
- PASS: logic tests 61/61, lint, Lane B regression 38/38, diagram.
- FAIL: none open (initial 12 test-timing fails fixed in tests +
  buffer window 0.18→0.10 so early-swing press truly doesn't buffer).
- NOT RUN: device/touch feel, in-engine screenshot, live physics
  overlap, user look/play verdict, independent QC (owed, maker ≠ QC).
Candidate only — not integrated, not done.
