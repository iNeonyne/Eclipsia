# CAST8-02 — Named NPC 8-direction wiring (maker lane, cycle3)

Date: 2026-12-28. HEAD `123a049`, cycle-2/Playbook wave uncommitted
in working tree. **Maker only — independent QC owed; no self-QC
verdict is claimed.** No git add/commit/push, no `workflows/`
touched, no asset created or edited. Ticket source:
`studio/evidence/cast8dir-cycle3/README.md` CAST8-02.

## What changed (2 code files + this evidence)

### `game/scripts/world/npc_sprite_layer.gd`
- Alba/Nia/Maren `SPECS` now point at the existing orphaned sets
  `game/assets/characters/cast_ch1/<id>_cast8dir_spriteframes.tres`
  with `facing_mode: "sector8"` (was `"flip"` on the no-dir
  `<id>_spriteframes.tres`, now unreferenced by this layer).
  Verified set shape before wiring: `idle_<dir>` 8×4 frames +
  `talk_<dir>` 8×6 frames, 256×384 regions, **no plain
  idle/talk, no walk anims** — walk was not invented (named NPCs
  are stationary staged bodies; walk playback is CAST8-04).
- New `static func anim_for(frames, facing_mode, sector, talking)`:
  sector8 prefers `idle_<dir>`/`talk_<dir>` resolved against what
  the bound set actually carries, so named NPCs talk in all 8
  sectors (including facing away, `talk_n`) with no snap-around;
  a sector8 set with only plain talk (6 detailed NPCs) keeps the
  previous front-arc (s/se/sw) talk + sector idle elsewhere;
  flip keeps plain idle/talk. `_refresh_anim` now delegates here.
- `_validate_frames` extended: flip still requires plain
  idle+talk; sector8 requires all 8 `idle_<dir>` plus a complete
  talk route — either all 8 `talk_<dir>` (named sets, which have
  no plain idle/talk and would previously have been rejected) or
  plain `talk` (detailed lane). A partial `talk_<dir>` set is
  rejected whole (`missing_anim:talk_<dir>`) even if plain talk
  exists, preserving the whole-fallback-to-kit contract.
- `_bind_one` initial play now goes through `anim_for(... sector
  0 ...)` instead of hardcoded `&"idle"` (absent in cast8dir
  sets); desync frame/progress uses that anim's frame count.
  `_face_home` then applies the home sector as before.
- Flip fallback retained unchanged for ids without an 8-dir set
  (millow_repairer, ford_trader, villager_woman/man/child:
  `path: ""`, `facing_mode: "flip"`, `_apply_flip` untouched).
  Sector8 ids never write `flip_h`.

### `game/tests/gdscript/test_cast8_02_named_npc.gd` (new, 6 tests)
- SPECS: named ids sector8 + cast8dir paths exist; no-set ids
  keep flip fallback.
- Set shape: each named set validates as sector8, is rejected as
  flip (`missing_anim:idle`), idle 4f / talk 6f per dir, 256×384
  cells, no `walk_<dir>`.
- Dir selection: `sector_for` centre vectors for all 8 sectors
  (s,se,e,ne,n,nw,w,sw); `anim_for` idle+talk per sector per
  named id (48 selections).
- Partial set: Alba frames minus `talk_n` →
  `missing_anim:talk_n`.
- Detailed regression: smith set validates sector8, talks
  front-arc only, `idle_n` facing away; flip pair unchanged.
- Live bind + tick: real `NpcStaging.build()` + `bind(staging,
  2.07)` → alba/nia/maren `bound`, sprites start on `idle_<dir>`,
  `flip_h` false; smith `bound`, millow_repairer
  `kit_fallback:no_detailed_sprite`; Alba driven through all 8
  sector centres via `tick()` asserting `idle_<dir>` and
  `flip_h == false` each step; `set_talking("alba")` →
  `talk_sw`, tick to n sector → `talk_n`, talk end → `idle_n`.

## Test run (headless, maker-run)

Command: `bash game/tools/run_blazium.sh autowork`
(full `res://tests/gdscript` suite; log `/tmp/cast8-02-autowork.log`,
ephemeral).

- **CAST8-02 tests: PASS** — all 6 tests in
  `test_cast8_02_named_npc.gd` ran with zero `[FAIL]` asserts.
  Suite log also shows a main-integration bind printing
  `alba/nia/maren: "bound"` (all 6 detailed ids bound, 5 no-set
  ids kit fallback) with the new wiring.
- **Full suite: FAIL (exit 1)** — 526 tests, 38,074 passing
  asserts, 24 failing asserts, all outside this lane's files:
  `test_save01_slots.gd` (17), `test_save_corpus.gd` (3),
  `test_narrative_objectives_save_slots.gd` (2),
  `test_ui_touch_lane_20261228.gd` (2). No failing assert in any
  NPC/HD-2D/cast test. Baseline (pre-change) suite was NOT RUN by
  this lane, so these are reported as observed-in-tree, not
  proven pre-existing; they sit in save/UI areas with other
  lanes' uncommitted changes.
- One comment-only wording edit to `npc_sprite_layer.gd` was made
  after the run (anim_for walk comment); no code changed after
  the run.
- NOT RUN: engine capture/visual look, device, playtest,
  listening, sprite validator batch, feet-baseline check of the
  cast8dir atlases (ground_y=368 assumed from the frozen rule,
  same as the previous no-dir sets; audit flagged cast_ch1
  baselines unverified).

## Open items for QC / integrator

- Independent code QC owed (maker ≠ checker).
- Visual: authored dir convention is screen-relative per the
  existing sector8 design (s = toward viewer); if capture shows
  the cast8dir art is world-compass or mirrored, the one-place
  fix is the index offset in `sector_for()` — NOT RUN here.
- `figure_px`/nameplate heights for named ids unchanged from the
  flip era; verify against cast8dir figure bboxes at capture.
- No-dir `<id>_spriteframes.tres` sets are now orphaned (asset
  deletion is not this lane's call).
- New test file has no `.uid` sidecar (autowork ran it without
  one; engine import may generate it later).
- Untracked `*_cast8dir_atlas.png.import` files pre-existed in
  the tree (present before this lane ran anything); untouched.
