# CAST8-08 facing/dead-path cleanup — cycle8 (maker lane)

Date: 2026-12-28. Maker only; **independent QC owed** (makers never
self-QC). No git add/commit/push, no `workflows/` edits (contract
121 read-only), no asset edits/deletions. Sources:
`studio/evidence/cast8dir-cycle3/README.md` CAST8-08 (P2 cleanup:
single facing implementation, hysteresis constants to contract,
legacy/pose-helper dead paths) narrowed by this lane's brief to
qc-cycle5 P3 findings G1–G4 + NPC hysteresis alignment.
Files touched: `game/scripts/world/npc_sprite_layer.gd`,
`game/tests/gdscript/test_cast8_08_facing_cleanup.gd` (new),
`game/tests/gdscript/test_cast8_02_named_npc.gd` (villager assert
split). Elyra `facing16.gd` 6° / legacy 2D paths / pose helpers
were **not** touched — outside this lane's narrowed scope, still
open under the original CAST8-08 wording.

## G1 — empty-anim consistency: fixed

New `NpcSpriteLayer._has_frames(frames, anim)` = exists **and**
frame count > 0. Routed through it: `walk_anim_for` (already
count-checked), `anim_flip_for` and `walk_coverage` (the two
qc-cycle5 offenders), plus `anim_for` talk/idle selection and
`_validate_frames` partial-`talk_<dir>` detection for the same
consistency class. An empty placeholder `walk_w` now reads as
absent everywhere: coverage reports w mirrored (not authored),
playback plays mirrored `walk_e` **with** `flip_h`. An empty
`talk_w` stub neither gets selected nor triggers whole-set
rejection when plain `talk` is real; a partial set with real
frames in some `talk_<dir>` still rejects whole (unchanged).
No current runtime set carries empty anims, so shipped behaviour
is unchanged; this closes the placeholder-export trap.

## G2 — preset talk/walk at bind: fixed (not just re-claimed)

- `set_talking(id)` stores any known SPECS id even before bind /
  while lazy-unbound (unknown id and `""` still clear); honoured
  at `_bind_one` via `_refresh_anim`. `_talking_id` now survives
  lazy `_release_one` (dialogue state owned by `set_talking("")`,
  cleared by `unbind_all()`), so release/rebind mid-dialogue
  keeps talking instead of silently dropping it.
- `set_movement(id, vel)` pre-bind / lazy-unbound stores velocity,
  moving gate **and sector** (sector8) above the exit gate.
  `_bind_one` faces the preset velocity sector instead of home
  when preset speed > exit gate (walk or slow-drift idle, same
  rule as bound `set_movement`); flip ids apply flip from preset
  velocity. All before `bind()` returns — no rendered frame shows
  the home-sector placeholder the qc-cycle5 finding described.
- Same class: a ROUTES id lazy-(re)binding mid-leg with no preset
  velocity adopts its ambient pose velocity/moving state at bind,
  so it plays route walk immediately instead of home idle until
  the first `tick()`.
- Preset stopped (velocity ≤ exit gate) still faces home at bind:
  that is the bind default for every id, unchanged.
- `_release_one` still erases velocity/moving (stale walk never
  resumes on rebind, unchanged); route ids re-derive from pose.

## G3 — villager `facing_mode` seam: fixed

`villager_woman/man/child` SPECS rows switched `"flip"` →
`"sector8"` (path still `""`, status still
`kit_fallback:no_detailed_sprite`, kit bodies unchanged today).
When a villager set lands, only row values change (`path`,
`figure_px`, `ground_y` if not 368) — validation, walk selection
and `tick()` route sync need no code. A flip-style plain
idle/talk set would be rejected whole to kit per contract 121
§2/§3, which is the intended contract behaviour, now documented
in the header. `millow_repairer`/`ford_trader` keep flip rows
(stationary, out of G3 scope; flagged here as the remaining
flip-mode rows). Residency unchanged (always); if villager sets
land large, lazy residency is a follow-up decision, not made here.

## G4 — stale header comments: fixed

`npc_sprite_layer.gd` header: "STAGED SNIPPET — not wired"
retired (main_3d binds the layer; dialogue/tick drive it);
cycle2 disabled-detailed-rows/378 paragraph replaced with the
current enabled sector8/lazy/368/routes state; villager
"no further code" claim made exact (row values still owed);
`ART_FACES_RIGHT` comment corrected (sector8 writes `flip_h`
only for mirror-derived walk); `_bind_one` disabled-row comment
de-staled. CAST8-04 walk header block otherwise untouched.

## NPC hysteresis 7.5° → 5.0°: aligned (judged safe)

`SECTOR_HYSTERESIS_DEG` 7.5 → 5.0, contract 121 §2 ("keep
current direction until facing crosses boundary +5°"), matching
`EnemySpriteLayer` which already uses 5.0. Safety basis: no test
or caller pinned 7.5 (grep over `game/scripts|tests`); sector
centres/deadzone unchanged; only the hold band narrows
(boundary+7.5° → boundary+5°), so NPCs switch sector slightly
earlier on boundary-hugging facing — the contract behaviour.
Elyra facing16 6° (16-sector logic, contract stretch wants +3°)
deliberately not changed in this lane.

## Tests (maker-run, headless, targeted)

Per file: `Blazium --headless --path game
--aw-file=res://tests/gdscript/<file>.gd`, per-run
`ECLIPSIA_SAVE_SLOT_PREFIX`. Logs `/tmp/<file>.log` (ephemeral).

- `test_cast8_08_facing_cleanup` (new): **exit 0, 6 tests,
  64 passing asserts, 0 failing** — hysteresis 5° band both
  sides + enemy parity; empty `walk_w`/`walk_e`/`talk_w` stubs;
  preset west walk (mirror `walk_e` + flip) and preset talk at
  bind with no tick; preset talk while lazy-unbound + release/
  rebind survival + explicit clear; route-pose walk at bind;
  villager sector8 seam with kit fallback intact.
- `test_cast8_04_npc_walk`: exit 0, 5 tests, 282 passing.
- `test_cast8_02_named_npc`: exit 0, 6 tests, 231 passing
  (villager assert updated for G3).
- `test_npc_lazybind_cycle4`: exit 0, 4 tests, 73 passing.
- `test_npc_routes_cycle6`: exit 0, 6 tests, 1065 passing.
- `test_cast8_01_enemy_sprite`: exit 0, 15 tests, 457 passing
  (NPC/enemy sector-centre parity still holds).

New test file has no `.uid` sidecar (ran without one; import may
generate it later — same state qc-cycle5 noted for cast8_04).

NOT RUN: full suite, engine capture/visual look (sector-switch
timing on screen, mirror-flip look), device, playtest, listening,
sprite validator. No visual PASS claimed. Independent QC owed
before any of this is reported as verified.
