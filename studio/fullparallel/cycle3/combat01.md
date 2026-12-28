# COMBAT-01 — telegraph/form slice proof (maker, not QC)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Chapter 1 NOT READY; device/feel/listening/playtest **NOT RUN**.
Playbooks 07/25/70/76 via finder; studio CURRENT + 07 touch map read.

## Defects found & fixed (pre-fix probe: 8 tests, 3 failing asserts)
1. **Lane telegraph lied.** Drawn = scaled disc (ellipse, area π·0.45r²)
   vs strike `contains()` rectangle (1.8r²): strike **27.3% larger**
   than drawn; corner hits landed outside the marker (boss P2 r=2.8:
   drawn 11.08 m² vs strike 14.11 m²). Fix: lane outer+fill now
   BoxMesh rectangles, circle stays disc (segments 40→64, polygon
   99.84% of disc area). Added `drawn_area()/strike_area()/
   drawn_contains()` reading the live mesh type, so regression shows.
2. **Fire-frame float drift.** Summed 1/60 steps landed under duration,
   adding a frame. Fix: elapsed-seconds + 1 µs epsilon.
3. **Buffer eaten before legal frame.** Dash/ultimate presses during
   cooldown were consumed and dropped. Fix: `consume_buffered(now,dir)`
   (player) + `consume_buffered(now)` (arena attack/skill) only consume
   when legal (alive, off cooldown; ult hp>1); physics calls them.

## Measured (headless, deterministic)
- **Area:** circle r=1.7 and lane r=2.8 (+rotated lane r=1.4):
  drawn == strike exactly (analytic), grid 41×41, >1000 samples/shape
  outside 0.03 m boundary band: **0 mismatches**.
- **Time:** all 5 archetypes + boss phases 1/2/3: duration ≥0.45 s
  floor; fires in [duration, duration+1/60); sub-floor 0.1 s clamps
  to 0.45 s, fires frame 27/60.
- **Caps:** spawn stops at 6 alive (7th null); 900 ticks (15 s) with
  6 enemies in range: active telegraphs ≤3, tokens ≤3 throughout.
- **Forms:** allocations Dual [6,6] / Sword [10,2] / Scythe [9,3],
  sum 12, 3 skills/form; cycle Dual→Sword→Scythe→Dual keeps 12
  MultiMesh instances, assembled cluster splits match allocation.
- **Ultimate:** hp 5 → pays to exactly 1.0 HP floor; refused at 1 HP.
- **Buffer matrix:** attack/dash/form/ult valid at 199/200 ms, expired
  201 ms, consume-once, re-press refreshes, clear drops; dash/attack
  pressed in cooldown fire on first legal frame ≤200 ms, not after.
- **Cancel spot:** dash-cancel + form-switch legal in attack recovery,
  attack self-cancel refused; poise-break cancels windup (marker/token
  freed, 0 damage over following 1 s).

## Proof
New `tests/gdscript/test_combat01_telegraph.gd`: **8 tests / 1380
asserts PASS**. Combat subset (combat01, combat3d, enemy_lane,
combat_kit, combat_lead, combat_telegraph_vfx, combat_vfx,
shard_forms): **97 tests / 4438 asserts, 0 failing**.

## Files / rollback
Changed: `scripts/combat3d/telegraph_decal.gd`, `player_proto.gd`,
`arena.gd`; added test above + this report. Nothing else touched.
Rollback: revert those 3 files to pre-COMBAT-01 state and delete the
new test (no data/save/canon change; behaviour reverts with them).

## Owed
Independent code QC (maker ≠ QC); full Autowork suite on frozen tree;
device touch/feel/FPS, listening, Neonyne verdict — NOT RUN.
Note: no `.uid` yet for new test (generated on next editor import).

CHANGELOG: COMBAT-01 lane telegraph drawn=strike (box), fire-frame epsilon, buffered presses retained until legal; +8 tests/1380 asserts, combat subset 97/4438 PASS.
