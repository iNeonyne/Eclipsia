# Combat candidate — Lane B, resume cycle 1

**Candidate only.** Combat canon **A-114 still owed**; every number below is a
starting default to tune, not canon. Device/touch **NOT RUN**. Not integrated
into `main.gd`/`main.tscn`/`project.godot` (untouched). No Elyra weapon/VFX
(parked) — enemy telegraph only. Fresh code from skill patterns
(godot-combat-system LGPL reference/adapt — no upstream `.gd` copied,
ability-system, gamedev-craft-encounters, input-handling, hud-system).

## Read → decision → action → consequence
Player reads a **RED ellipse ring + wedge + centre line** (shape + colour,
never colour alone; no other red in the dummy), decides to leave the wedge,
acts during windup, and is safe if outside the wedge on the hit frame. The
wedge drawn is exactly the wedge hit-tested and used as the hitbox polygon.

## Numbers
| Thing | Value |
|---|---|
| Windup | 0.65 s (aim tracks target first 0.5, then commits) |
| Active (hitbox live) | 0.18 s |
| Recovery | 0.70 s |
| Cooldown | 1.20 s |
| Attack token | 1 attacker at a time + 0.30 s gap after release |
| Damage | 12, knockback 220, once per target per swing |
| Player i-frames | 0.60 s after a landed hit |
| Wedge | length 150 px, half-angle 35°, ground squash ry = 0.45·rx |
| Ellipse ring | rx 56 px around attacker |

Fill grows with windup progress and reaches the full wedge exactly on the
hit frame. Hitbox Area2D (layer 4, mask 8) monitors **only** in ACTIVE;
player hurtbox layer 8. Damage enters only as `DamageData` (typed flags,
no string types) into `HealthComponent.take_damage`; HUD listens to
`health_changed`/`died`, cooldown UI to cooldown signals.

## Touch candidate (`touch_controls.gd`, device NOT RUN)
Floating left virtual joystick (origin where thumb lands, radius 90,
deadzone 0.18), right **Dodge** + **Interact** round buttons (r 52) — no
attack button while Elyra's weapon is parked. Multi-touch by `event.index`
(move + dodge fingers together). Safe-area, thumb reach, and feel must be
proven on the POCO; desktop emulation does not count.

## Files
`damage_data.gd` · `health_component.gd` · `attack_token_pool.gd` ·
`cooldown_tracker.gd` · `telegraph_geometry.gd` · `combat_areas.gd` ·
`enemy_dummy.gd` · `touch_controls.gd` · `tests/test_combat_candidate.gd`

## Test
```
cd ~/workspace/Eclipsia/arena-blazium
~/workspace/tools/bin/blazium --headless --path . \
  --script res://combat_candidate/tests/test_combat_candidate.gd
# RESULT pass=38 fail=0, exit 0 (Blazium 0.9.149)
~/workspace/tools/bin/gdlint combat_candidate/*.gd combat_candidate/tests/*.gd
# Success: no problems found
```
Known noise: headless exit leaks RIDs for test-created nodes (not freed in
the SceneTree test script); no test failures. Physics overlap of the Area2D
pair in a live scene: **NOT RUN** (logic + layer/monitoring flags tested).
In-engine screenshot: **NOT RUN** — diagram proof only
(`studio/evidence/resume-cycle1-laneB/telegraph-diagram.png`).
Independent QC owed (maker ≠ QC); user look/play verdict owed.

## Cycle 2 Lane B fix (playable surface)
- Touch controls now DRAW (full-rect `touch_overlay_draw.gd` Control
  child; CanvasLayer cannot draw) and sync to the live viewport with
  clamped layout scaling — no hardcoded 1280x720 (reference geometry
  preserved at 1280x720). Same for the ATK button.
- Live Area2D both ways: hurtboxes tagged with target/health metadata,
  hitboxes connect `area_entered` + poll overlaps while active (edge
  overlaps and i-frame expiry mid-window land), activation deferred
  in-tree. Dummy owns health (i-frames 0) + enemy hurtbox (layer 32).
- `advance(delta)` consumes remainder across transitions (enemy +
  blade); blade cooldown tracker/combo window stay synced under
  overshoot. `try_hit` consumes a swing only on applied damage.
- Playable standalone scene `combat_arena.tscn` (Elyra placeholder +
  blade vs dummy, RED telegraph, touch/keyboard, USE resets).
  Proof: `studio/evidence/cycle2-laneB/` (PNG + GIF + 960x540 layout).
- Tests: cycle1 38/38 + blade 61/61 + `tests/test_cycle2_laneB.gd`
  39/39 (incl. live physics both directions). Device/touch/FPS/user
  verdict NOT RUN; independent QC owed. Candidate only.
