# Lane B combat/telegraph — resume cycle 1 evidence

Candidate only. Combat canon A-114 owed. Device NOT RUN. Nothing published,
pushed, spent, or deleted. `main.gd`/`main.tscn`/`project.godot` untouched.
No Elyra weapon/VFX. No Pixel Snapper / Blender MCP.

## PASS
- RED telegraph shape+colour: ellipse ring (rx 56, ry 0.45·rx) + wedge
  (150 px, ±35°) + centre line; wedge drawn == wedge hit-tested == hitbox
  polygon; fill full exactly on hit frame. `telegraph_geometry.gd`,
  `enemy_dummy.gd:_draw`
- Timing state machine: windup 0.65 s (track first half, then commit) /
  active 0.18 s / recovery 0.70 s / cooldown 1.20 s.
- Attack token: 1 attacker at a time + 0.30 s gap.
- Hitbox/hurtbox layers (4/8), hitbox monitoring only during ACTIVE;
  DamageData typed flags; health + 0.60 s i-frames; once per swing.
- Cooldown tracker with signals (HUD binds, no polling).
- Touch candidate code: floating joystick (deadzone 0.18), Dodge/Interact
  buttons, multi-touch by index. Logic helpers tested.
- Headless tests: 38 pass / 0 fail, exit 0. gdlint clean.
- Diagram proof: `telegraph-diagram.png` (diagram, not screenshot).

## FAIL
- None remaining. (First run 37/38: aim could bend late on a large delta
  crossing the commit point; fixed in `enemy_dummy.advance`, re-run 38/38.)

## NOT RUN
- Device/touch/FPS on POCO; in-engine screenshot; live-scene Area2D physics
  overlap; integration into main scene; independent QC; user look/play verdict.

## Exact commands
```
cd ~/workspace/Eclipsia/arena-blazium
~/workspace/tools/bin/blazium --headless --path . --script res://combat_candidate/tests/test_combat_candidate.gd
# Blazium 0.9.149 … RESULT pass=38 fail=0, EXIT=0
# (exit-noise: leaked RIDs from unfreed test nodes, no failures)
~/workspace/tools/bin/gdlint combat_candidate/*.gd combat_candidate/tests/*.gd
# Success: no problems found
python3 studio/evidence/resume-cycle1-laneB/make_diagram.py  # from repo root, paths absolute in script
```

Files: `arena-blazium/combat_candidate/` (8 .gd + README + tests/).
