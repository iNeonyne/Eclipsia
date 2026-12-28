# CAST8-04 — NPC walk + detailed NPC completeness (maker lane, cycle5)

Date: 2026-12-28. **Maker only — independent QC owed; no self-QC
verdict is claimed.** No git add/commit/push, no `workflows/`
touched (contract 121 read read-only), no asset created or edited —
existing art wired only. Ticket source:
`studio/evidence/cast8dir-cycle3/README.md` CAST8-04.

## Inventory proof (measured this lane, .tres anim names/frames)

All 6 detailed NPCs (shrine_keeper, guard_captain, innkeeper,
scout_cartographer, smith, messenger_boy;
`game/assets/npc_detailed_ch1/spriteframes_y368/npc_<id>_spriteframes.tres`,
25 anims each) carry the identical shape:

- **Walk authored 5 dirs only**: `walk_s/se/e/ne/n`, 4 frames each.
  `walk_sw/w/nw` do not exist in any of the 6 sets.
- Idle 8 dirs, but `idle_s` 2 frames and `idle_se/e/ne/n/nw/w/sw`
  1 frame each — below contract 121 §3 background idle 2/dir.
- Talk front-only (plain `talk`), portrait/portrait_talk, dir_*.
- West idle PNGs are near-mirrors of east (pixel diff vs flipped
  east idle: 319–824 of 98,304 px, ~0.3–0.8%, all 6 ids) — small
  authored corrections exist, so a flipped walk loses them.

Named NPCs (alba/nia/maren cast8dir sets): idle 8×4 + talk 8×6,
**zero walk anims** — none invented. T3 ambient route villagers
(villager_woman/man/child): no SpriteFrames set at all (`path: ""`),
kit bodies only; no villager walk set exists in `game/assets`.
No asymmetry log / `mirror_of` record / Neonyne flip acceptance
was found in `game/assets/npc_detailed_ch1/`, `art/npc-detailed-ch1/`,
`docs/`, or CAST8-02 evidence (grep this lane).

**Completeness verdict: FAIL (authored 8-dir walk).** Playback now
covers all 8 sectors (below), but sw/w/nw are mirror-derived, which
contract 121 §2 allows only if asymmetry is preserved on separate
layers or Neonyne accepts the flip — neither is evidenced. Mirrored
playback must not be counted as authored completeness; art/audit
ticket still owed (author walk_sw/w/nw 4f × 6, or asymmetry audit +
acceptance; idle dirs to 2f).

## What changed (2 code files + 1 test + this evidence)

### `game/scripts/world/npc_sprite_layer.gd`
- Walk state machine: `set_movement(id, velocity)` (unknown id
  refused), `movement_speed()`, `is_moving()`. Speed gate with
  hysteresis — enter walk > 0.20 m/s, exit ≤ 0.10 m/s (ambient
  route speeds are 0.85–1.15) — so dwell/leg transitions never
  flicker walk↔idle. Facing follows velocity sector (normalised,
  so velocity magnitude never reads as sector deadzone distance);
  zero/tiny velocity keeps the last sector.
- `anim_for(frames, mode, sector, talking, moving=false)` (new
  optional arg, existing callers unchanged): talk wins over walk,
  walk wins over idle only while moving and a walk anim resolves
  for the sector. Resolution: authored `walk_<dir>`, else mirror
  source per 121 §2 pairs (sw←se, w←e, nw←ne) with `flip_h` via
  new `anim_flip_for()`; else sector idle — a moving named NPC
  idles, never a fabricated or wrong-direction walk.
- `_refresh_anim` sets `flip_h` only for mirror-derived walk in
  sector8 and clears it for authored walk/idle/talk (a westward
  leg cannot leave the next idle mirrored). Flip-mode ids keep
  `_apply_flip` ownership unchanged. Bind now refreshes anim after
  face-home (preset talk/walk state honoured); lazy release and
  `unbind_all` clear movement state (no stale walk on rebind).
- `walk_coverage(frames)` → `{authored, mirrored, missing}` dir
  lists, so completeness is queryable in code, not just prose.
- `tick()`: a moving sprite faces velocity and keeps walk (player
  proximity cannot snap it to face-player idle). A bound ROUTES id
  syncs sprite + contact blob position (`_place_sprite`, feet
  offset preserved) and speed from `NpcStaging.ambient_pose()`,
  idling facing the plaza on dwell. **Today no ROUTES id has a
  sprite set and no detailed id has a route**, so in the shipped
  town detailed NPCs remain stationary vignettes and T3 villagers
  remain kit bodies with staging walk bob; walk playback engages
  the moment a route/movement drive or a villager set lands, with
  no further code. No route was invented for detailed NPCs
  (authored POI loops are a design/placement decision).

### `game/scripts/world/npc_staging.gd`
- New `ambient_pose(id)`: `route_pose` at the staging clock plus
  flat `velocity`/`speed` (authored `WALK_SPEED` along the leg,
  zero on dwell and talk-freeze; non-route ids hold staged/detailed
  home at speed 0). Kit-body behaviour unchanged.

### `game/tests/gdscript/test_cast8_04_npc_walk.gd` (new, 5 tests)
- Inventory: all 6 detailed sets authored [s,se,e,ne,n] 4f,
  mirrored [nw,w,sw], missing []; idle frame gap asserted.
- Named: walk coverage all-missing; moving selects idle_<dir>,
  never flips, all 8 sectors × 3 ids.
- Sector table: walk anim + flip per sector; stopped idles;
  talk beats walk; flip mode never selects walk.
- Live bind: smith driven through all 8 sectors at ambient speed
  (walk anim + flip_h each), tick() cannot snap a traveller,
  stop → last-sector idle + flip cleared, speed-gate hysteresis
  (0.15 rest idle / 0.9 walk / 0.15 held / 0.05 exit), talk
  override + walk resume, named moving idles, unknown id refused,
  feet-planted placement offset.
- Ambient seam: dwell speed 0, leg speed = authored walk speed
  and clears the gate, velocity along the leg, talk-freeze
  speed 0, detailed non-route speed 0.

## Test run (headless, maker-run)

Command: `bash game/tools/run_blazium.sh autowork`
(full `res://tests/gdscript` suite).

- Run 1: exit 1, 3 failing asserts — 1 in this lane (slow-drift
  facing, fixed) + 2 in `test_npc_lazybind_cycle4.gd` residency
  (smith frames/page not freed after unbind).
- Run 2: exit 1, 1 failing assert (this lane, sector deadzone vs
  velocity magnitude, fixed by normalising facing vector). The
  lazybind asserts passed this run — that failure did not recur.
- **Run 3: exit 0, full suite PASS — 39,242 passing asserts, 0
  failing**, including all 5 CAST8-04 tests and CAST8-02/lazybind/
  cycle9 NPC tests. Logs `/tmp/cast8-04-autowork{,2,3}.log`
  (ephemeral).
- NOT RUN: engine capture/visual look (mirror-flip look, feet
  planting in motion, west-leg asymmetry), device, playtest,
  listening, sprite validator batch.

## Open items for QC / integrator / art

- Independent code QC owed (maker ≠ checker).
- **Authored 8-dir walk still FAIL**: author walk_sw/w/nw (4f × 6
  detailed) or record asymmetry audit + Neonyne flip acceptance
  per 121 §2; idle dirs 1f → 2f vs §3. Until then `walk_coverage`
  mirrored list is the honest state.
- Named NPC walk art absent (idle/talk only); T3 villager sprite
  sets absent — both need art before their walk can play; code
  paths above already handle them.
- Detailed NPCs have no ambient routes, so walk does not yet play
  in the shipped town; giving e.g. messenger_boy a POI loop is a
  placement/design decision for the integrator (lazy-bind ground
  is the staged home; route POIs must stay inside bind radius or
  proximity must follow the pose).
- New test file has no `.uid` sidecar (autowork ran it without
  one; engine import may generate it later).
