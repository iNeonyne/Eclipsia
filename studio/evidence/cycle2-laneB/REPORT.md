# Cycle 2 Lane B — combat playable surface (candidate)

Context: final 2D Cainos direction; A-114 one crystal blade, shards on
attack only, forms later; RED telegraph = shape + colour. Ownership
kept: `arena-blazium/combat_candidate/**` + this evidence dir only.
No town/story/UI-art/main edits, no publish/push/spend/delete.

## Fixed
1. Touch draws nothing -> joystick base/knob + DODGE/USE + ATK (crystal
   glyph, cooldown sweep, pressed states) drawn via full-rect Control
   overlay children (`touch_overlay_draw.gd`); CanvasLayer cannot draw.
2. Hardcoded 1280x720 -> live viewport sync (`size_changed`) + clamped
   layout scale min(w/1280,h/720); centres/radii scale, no overlaps at
   800x480..2400x1080 (tested); 1280x720 geometry unchanged.
3. No live Area2D -> hurtbox metadata (target/health), `area_entered`
   + overlap polling while active, deferred in-tree activation, dummy
   hurtbox layer 32 + own health (i-frames 0). Live physics tested
   both directions in `combat_arena.tscn`.
4. Delta remainder -> enemy + blade `advance()` consume full delta
   across transitions; token release timestamp exact; blade cooldown
   tracker + combo window synced under overshoot (was: idle with
   0.45 cooldown still owed / combo window never spent).
5. Blade/enemy `try_hit` -> swing consumed only on applied damage
   (i-frames/null health no longer eat it); physics-confirmed edge
   overlaps bypass centre-point test.

## Playable surface
`arena-blazium/combat_candidate/combat_arena.tscn` — Elyra placeholder
+ crystal blade vs dummy, RED wedge/ring/centre-line, HP bars, touch
joystick/ATK/DODGE/USE + WASD/J/Space/E. `--demo` scripted touch proof.

## Proof (this dir)
- `combat-proof.png` 1280x720: shards dispersing, dummy HP 72, touch UI.
- `combat-demo.gif`: joystick move -> combo -> RED telegraph hits.
- `combat-proof-960x540.png`: responsive layout at 960x540.

## Results
- PASS cycle1 combat 38/38, blade 61/61 (regression, unchanged counts)
- PASS cycle2 `test_cycle2_laneB.gd` 39/39 incl. LIVE Area2D both ways
  (blade->dummy hp 90, telegraph->player hp 88 in headless physics)
- PASS gdlint all combat_candidate scripts/tests
- PASS in-engine screenshot/GIF (xvfb, scripted touch via parse_input_event)
- NOT RUN device/POCO touch feel, FPS/thermal, fresh-player playtest,
  user look verdict, independent QC (maker != QC)
- Candidate only: not integrated into main/town, not final art.
