# Cycle 4 — INTEGRATION: visual packet recapture, tween juice,
# visible story consequences, combat in town, tests rerun

Candidate only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final
art 0, nothing 100% done. Device/FPS/touch feel/fresh-player
playtest/listening/user look+story verdict: **NOT RUN**.
Independent QC: **NOT RUN** (maker lane; QC owed).
No publish/push/APK/spend. Packet contains local store art —
**DO NOT PUSH to public repo** (same containment as cycle 2/3).

## Visual packet (recaptured, 1280x720 game-size)

`~/workspace/your_files/cycle4-integration/`:

1. `01_town_game_1280x720.png` — town game-size (`--shot=game`)
2. `02_banner_raised_1280x720.png` — banner raised: gold pennant +
   "Banner raised" world marker + consequence toast (`--shot=banner`)
3. `03_graves_pocket_marked_1280x720.png` — markers tended +
   flowers, pocket marked gold crystals + markers (`--shot=west`)
4. `04_combat_in_town_pocket_1280x720.png` — combat in town:
   RED telegraph active, one crystal blade mid-swing (shards
   attack-only, A-114), damage number "10", toast+marker
   (`--shot=combat`, timed on physics clock: swing at phys 28,
   capture phys 40 — render fps under xvfb != physics rate)
5. `05_gate_quiet_remnant_1280x720.png` — gate opened by crank,
   "Gate open — quiet" marker, Remnant objective/HP (`--shot=story`)
6. `06_shared_table_1280x720.png` — meal readers -> Second Bowl ->
   shared table swap + marker + toast (`--shot=table`; boss-outro
   flag seeded for the proof frame only, labelled in code)

Reproduce: `xvfb-run blazium --path arena-blazium --resolution
1280x720 res://maps/briarford_cainos_proof.tscn --
--shot=<mode> --out=/abs.png`

## Tween juice (integrator-owned, `maps/story_world.gd`)

- Consequence toast: slide+fade in (TRANS_BACK), hold 2.2s, fade
  out — fires on every landed choice/beat (banner, graves, pocket
  mark/engage/cleanse/loss, gate resonance-vs-crank wording, boss
  alerted-vs-quiet, meal/Second Bowl/table, rest, Briarford entry).
- Objective pulse + prompt pop on change; HP pulse on hurt.
- Combat: blade `hit_landed` -> hitstop (Engine.time_scale 0.10
  for the step's hitstop, ignore-time-scale tween always restores
  1.0), camera shake, dummy pop, rising/fading damage number.
  Player hurt -> shake + red flash tween. Dash -> squash tween.
- World swaps pop in (scale 0.6 -> 1.08 -> 1, TRANS_BACK).
- `juice_events` log makes juice headless-assertable.

## Story consequences visible (persist after toast fades)

World markers + swaps: banner pennant/marker (raised vs left
resting), grave flowers + marker (tended vs witnessed), pocket
crystal colour + marker (marked/engaged/cleansed), gate barrier
removed + marker naming quiet/alerted, shared table + marker.
Canon dialogue text still NOT duplicated here (game/ owns text).

## Defect found + fixed by recapture

Corruption pocket (760,1408) sat inside HearthCottage's roof rect:
Y-sort hid the dummy, crystals and RED telegraph behind the roof —
combat was unreadable in town. Moved pocket trigger/dummy/
crystals/marker to open west ground (420,1650, south of graves);
cycle3/cycle4 test positions updated. Also: toast no longer
overlaps HUD title; cycle2 legend panel no longer covers story
shot modes; gate marker text shortened so it is not clipped.

## Proof (maker, headless) — logs/ (gitignored *.log)

- `01_cycle4_integration_test.log` — **PASS 16/16**
  (`arena-blazium/tests/test_cycle4_integration.gd`, new): toast/
  pennant/markers, prompt pop, pocket engage marker, blade hit ->
  hitstop+shake+damage number, time_scale restored, player-hurt
  juice, dash squash + scale restored, gate marker + objective
  pulse, boss live in town, meal readers, table consequence.
- `02_cycle3_integration_test.log` — **PASS 34/34** (unchanged).
- `03_town_selftest.log` — **PASS 15/15**.
- `04_blade_test.log` — **pass=61 fail=0**.
- Town proof test (`test_briarford_cainos_proof.gd`) PASS.
- `05_game_full_autotest.log` — `game/tools/run_blazium.sh
  autotest`: **746 tests / 46,220 passing / 0 failing**, exit 0.
  Orphaned Objects 499 (unchanged, still open).
- gdlint: **NOT RUN** (not installed on this box).

## NOT RUN / owed

Independent QC, user look/story verdict, POCO device/FPS/touch/
thermal, fresh-player playtest, listening, canon dialogue text
playback in the 2D town, save persistence for candidate flags,
cast art for staging markers (placeholders), game/ main gate
trigger + 2D town landing in game/, Gate 1A criteria (0/18).
