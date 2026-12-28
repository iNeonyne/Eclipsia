# NPC routes cycle6 — detailed NPC ambient routes in Briarford (maker lane)

Date: 2026-12-28. **Maker only — independent QC owed; no self-QC
verdict is claimed. Look/device/playtest/listening NOT RUN.**
No git add/commit/push, no `workflows/` touched, no asset
created or edited — data/code only. Follows
`studio/evidence/cast8-04-cycle5/README.md`: walk playback was
wired but no detailed NPC had a route, so walk never played in
the shipped town. Now all 6 detailed NPCs walk role-local
loops via the existing `NpcStaging.ROUTES` system and
`NpcSpriteLayer` route sync.

## Routes (first POI = DETAILED_STAGED home, longest dwell)

| id | loop (POIs x,z / dwell s) | speed | period |
|---|---|---|---|
| shrine_keeper | (-10.8,-3.6)/9 → (-9.2,-2.2)/5 → (-8.2,-4.8)/6, shrine-lane mouth, never on the 1.8 m ramp corridor | 0.80 | 29.7 s |
| guard_captain | (11.0,5.2)/8 → (12.8,6.6)/6 → (14.0,4.6)/5, E road mouth patrol | 0.85 | 28.0 s |
| innkeeper | (5.2,2.2)/11 → (3.4,2.6)/4 → (2.6,5.2)/4 → (4.6,6.2)/5 → (3.0,4.6)/3, inn front → well → hearth side | 0.90 | 40.7 s |
| scout_cartographer | (10.8,7.8)/7 → (12.2,5.8)/4 → (13.6,8.8)/6 → (12.4,10.4)/5, SE junction/road verge survey | 0.85 | 34.7 s |
| smith | (-6.4,-1.6)/12 → (-5.0,-2.4)/3 → (-4.0,-3.4)/5 → (-3.8,-0.6)/4 → (-5.6,0.6)/5, bench → repairer vendor → plaza edge | 0.85 | 41.9 s |
| messenger_boy | (2.2,8.6)/6 → (0.0,7.4)/3 → (-0.2,5.0)/4 → (-1.8,9.2)/4 → (1.4,11.2)/5, well → shared table → S street verge | 1.10 | 36.5 s |

Design bounds (asserted in tests): every POI ≤4.3 m from home
(role-local, vignette stays findable), ≤15.2 m from plaza
(0,2) so plaza approach lazy-binds all 6 inside the 16 m bind
radius, dwell ≥3 s, leg ≥1.2 m, staggered first dwells
(6–12 s) so the town never starts walking in sync, speeds
0.80–1.10 m/s (clear the 0.20 walk gate, amble not commute).
POIs keep ≥1.0 m off named posts; inside 2.6 m of a service
prompt only for the intended smith/bench+repairer and
innkeeper/inn+hearth adjacencies (placement cycle3). Orphan
prompt audit now grades detailed route POIs automatically
(existing `orphan_prompt_audit` ROUTES handling).

## Collision proof (physics probe, maker-run)

Temporary probe (created, run, deleted; not in tree):
instantiated `briarford_models.tscn` + `AuthoredDressing`,
sampled every shipped leg at 41 points with a sphere r0.30 m
at y0.9 (body height) against live physics collision.
**22 of 24 legs: zero hits.** Exceptions, both
scout_cartographer home legs: exit leg 8/41 samples and
return leg 16/41 samples hit
`cottage_a_LOD0_7/cottage_main_collision` — his staged home
(10.8,7.8) already sits inside cottage_a (10.2,9.6) main
collision (pre-existing placement vs ROUTE-02 cottage; home
not moved in this lane, placement decision for
integrator/QC). All other POIs/legs clear stalls, crates,
table, lamps, banner poles, signpost, well, buildings and
the shrine ramp. Curated centre-clearance table in the new
test guards drift if POIs move.

## Code changes

### `game/scripts/world/npc_staging.gd`
- 6 detailed routes + walk speeds in `ROUTES`/`WALK_SPEED`
  (table above); kit villager routes unchanged.
- `route_pose` non-route home now falls back to
  `DETAILED_STAGED` (was STAGED-only).
- Talk-freeze covers detailed ids: `set_talk_freeze(id)` for
  a detailed id and `"all"` (main freezes everyone for
  dialogue) now hold detailed walkers mid-leg; previously
  only kit `staged_ids` froze, so detailed sprites would
  have strolled through conversations.
- `npc_world_pos` for detailed/route ids returns the live
  ambient pose (talk-freeze aware), never origin.

### `game/scripts/world/npc_sprite_layer.gd`
- Lazy-bind ground follows the live route pose
  (`_live_ground`): proximity bind/unbind and spawn placement
  measure to where the walker is, not the home post (CAST8-04
  open item). A mid-route rebind spawns at the pose, no
  home-pop frame.
- Route-sync dwell facing: player inside `FACE_RANGE` (kit
  parity — previously dwell always faced plaza, so a dwelling
  detailed NPC ignored Elyra), else vignette `home_target`
  at the home POI, else plaza.
- Route sprites get the kit sidestep yield (smoothed,
  ≤0.55 m, talk-frozen holds), so a walker never blocks or
  walks through Elyra. Cleared on release/unbind.
- Walk/idle/talk selection unchanged from CAST8-04 (authored
  s/se/e/ne/n, mirrored sw/w/nw — authored 8-dir completeness
  still FAIL, art/audit ticket still owed, unchanged here).

### Tests
- New `game/tests/gdscript/test_npc_routes_cycle6.gd`
  (5 tests): design invariants + POI/leg clearance table,
  poses move/dwell with authored leg speed, talk-freeze
  detailed + freeze-all, sprite sync for all 6 (leg = walk_*
  + sprite on pose, dwell = idle_* parked on POI) + sidestep,
  lazy-bind/unbind by live pose (binds 15 m from POI / 17.6 m
  from home; releases 21 m from POI / ~18 m from home).
- `test_npc_cycle9_lane.gd`: route-home lookup accepts
  `DETAILED_STAGED` homes (premise change, same assert).
- `test_cast8_04_npc_walk.gd`: smith tick assert now proves
  route-driven walk (manual `set_movement` seam unchanged);
  ambient assert now expects smith route dwell/leg speeds
  instead of "no route". No assert weakened.

## Test run (headless, maker-run)

- Physics collision probe above: exit 0, 22/24 legs clear,
  scout home legs excepted as documented.
- `bash game/tools/run_blazium.sh autowork` run 1: exit 1,
  3 failing asserts, all in the new test (guard_captain
  lazy-released by an earlier id's tick focus; test now
  re-approaches from plaza per id — production behaviour was
  correct).
- Run 2: **exit 0, full suite PASS — 42,590 passing asserts,
  0 failing**, including cycle6 routes, CAST8-04/02, lazybind,
  cycle9/10 NPC lanes. Log `/tmp/npcroutes/autowork2.log`
  (ephemeral).
- NOT RUN: engine capture/visual look (walk in town, dwell
  facing, sidestep, scout home vs cottage eave), device,
  playtest, listening.

## Open items for QC / integrator

- Independent code QC owed (maker ≠ checker).
- Scout home inside cottage_a main collision (probe above):
  move home or cottage, or accept (sprite has no collision;
  visual eave overlap is a look call). Route legs otherwise
  clear; shortening home dwell to 7 s already limits time
  spent there.
- Authored walk_sw/w/nw + idle 2f/dir still owed (CAST8-04);
  westward legs play mirrored until then.
- Detailed NPCs remain unnamed ambient (no nameplate/
  dialogue/prompt); routes do not change canon status.
- New test file has no `.uid` sidecar (autowork ran it
  without one; engine import may generate it later).
