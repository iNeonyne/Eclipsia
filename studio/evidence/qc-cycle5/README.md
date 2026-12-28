# Cycle5 independent QC — CAST8-01 F1/F2 fix + CAST8-04 NPC walk

Date: 2026-12-28. QC made none of this. Repo read-only except this
evidence file; no git add/commit/push, no code/asset/workflow edits.
Maker evidence: `studio/evidence/cast8-01-fix-cycle5/README.md`,
`studio/evidence/cast8-04-cycle5/README.md`; source findings
`studio/evidence/qc-cast8-01/` F1/F2; contract
`workflows/121-hd2d-sprite-cast-contract.md` (read-only).
Multi-lane dirty tree; only the lanes below judged.

## Verdicts

- **CAST8-01 F1/F2 + lazybind test fix: PASS (headless logic).**
  F1 and F2 are correctly fixed; the lazybind weakref test is now
  order-robust without masking the production release claim.
  F3–F6 from qc-cast8-01 remain open (out of this lane, maker-honest).
- **CAST8-04 walk code/playback seam: PASS (headless logic)**, with
  P3 findings G1–G4 below, none blocking playback correctness today.
- **CAST8-04 authored completeness vs contract 121: FAIL** — exactly
  as the maker recorded. Mirror-derived sw/w/nw playback is not
  authored 8-dir completeness, detailed idle dirs are 1f vs §3 2f,
  named NPCs have zero walk art, T3 villagers have no sprite set.
  The FAIL is honest and must not be reported as completeness PASS.
- **Shipped-town walk: not engaged** (maker-honest): no detailed id
  has a route, no ROUTES id has a sprite set, so detailed NPCs stay
  stationary vignettes and villagers stay kit bodies today.
- Look/device/playtest/listening/capture/sprite-validator: **NOT
  RUN**; no visual PASS claimed. Full suite NOT RUN by QC (targeted
  re-runs below only; maker full-suite claims not re-verified).

## CAST8-01 F1 — blob counter-rotation: PASS

- `enemy_sprite_layer.gd:60` `BLOB_YAW_RAD = PI/4` is world-space;
  `_align_blob()` (`:397-405`) sets blob local yaw =
  `BLOB_YAW_RAD - parent_yaw`, parent yaw from layer
  `global_rotation.y` in-tree (ancestors included), dummy local yaw
  pre-tree. Called on `bind()` (`:323`) and at the top of every
  `update_visual()` (`:367`), before the frozen-sector branch
  (`:378`), so windup/active/recovery/dead keep the iso ellipse.
  Ancestor scale is uniform (dummy archetype × layer counter-scale
  `:295`, blob radii × archetype `:319`), so counter-yaw alone
  restores the exact world ellipse and radii still grow by scale.
- Test `test_contact_blob_iso_aligned_at_every_facing`
  (`test_cast8_01_enemy_sprite.gd:407-447`) is the right shape:
  real tree (off-tree globals do not propagate), rusher 0.9 + boss
  1.9, all 8 sectors, world yaw error ~0, world basis radii =
  EnvFit radii × archetype scale, iso through windup.
- Minor: pre-tree bind uses only the dummy's local yaw, so a
  yawed-ancestor bind would lag until the first `update_visual`
  tick; no such ancestor exists in main/arena today. External
  rotation between ticks likewise aligns on the next tick, same
  cadence as sector. Not a finding against F1.

## CAST8-01 F2 — stationary tracking + snapshot: PASS

- `main_3d.gd:2629-2640`: aggroed + player alive + `can_windup()`
  (IDLE/CHASE only, `remnant_dummy.gd:398-399`) → `face_toward()`
  every tick, before the closing-move (`:2641-2643`) and grant
  (`:2644-2648`) branches. Stationary in-range/cooldown/token-wait
  enemies therefore track a circling player; closing unchanged.
- `face_toward()` (`remnant_dummy.gd:296-301`): near-zero dir
  (≤0.01 m) keeps facing (no atan2(0,0) snap); otherwise sets
  `rotation.y` and `_refresh_sprite()` same tick, so sector/blob
  do not lag main's post-`tick()` rotation by a frame.
- Snapshot semantics untouched: grant still snapshots
  `dir`/`origin` from grant-time `to_player`
  (`main_3d.gd:2668-2676`); the windup branch (`:2573-2621`)
  returns before any re-face, and WINDUP/ACTIVE/RECOVERY/
  STAGGERED/RETURN all fail `can_windup()`, so facing, sector and
  strike freeze on the snapshot and the recovery punish window is
  preserved. Degenerate point-blank (dist ≤0.01) keeps the
  pre-existing `-Z` snapshot fallback; sector agreement there is
  undefined, unchanged from before.
- Test `test_main_stationary_enemy_tracks_circling_player`
  (`test_cast8_01_enemy_sprite.gd:455-527`) proves closing
  move+face, 8-step stationary tracking with zero movement/no
  grant under cooldown, grant sector `attack_w` agreeing with
  snapshot dir, and windup+recovery freeze while circling.

## Lazybind test robustness: PASS

- `test_npc_lazybind_cycle4.gd:86-87,169-170` flushes
  `queue_free`d holders with two `process_frame` awaits before
  binding and before the free check. The exact refcount delta
  (`:163`, bound − 1) is sound: no awaits between capture (`:128`)
  and assert, single-threaded ticks, so no other holder can change
  the count in between; it proves this layer dropped its ref
  whoever else holds the shared cached frames. Sole-holder branch
  (`:171-184`) still asserts weakref-free for frames and, when the
  local is the last page ref, the page; held-by-others prints
  instead of failing on other tests' refs. This does not mask a
  production leak: the delta is the invariant, and the free claim
  is checked whenever checkable. Caveat, honestly printed in-test:
  on a held-by-others full-suite run the actual free is not
  directly proven that run. QC targeted run: no held-by-others
  print, so the sole-holder free branch ran.

## CAST8-04 walk state machine: PASS (code)

- Hysteresis: `npc_sprite_layer.gd:99-100,741-744` enter walk
  >0.20 m/s, exit ≤0.10 m/s (exact boundaries as documented);
  0.15 from rest idles, 0.15 while walking holds, 0.05 exits —
  test-proven (`test_cast8_04_npc_walk.gd:155-174`). Facing follows
  velocity above the exit gate even before walk starts (slow drift
  faces sector, idles); zero/tiny velocity keeps the last sector.
  Facing vector is normalised ×2 (`:749-752`) so velocity magnitude
  never reads as sector deadzone distance — the maker's run-2 bug
  is correctly fixed. Unknown id refused (`:736-737`).
- Mirror flip table: `WALK_MIRROR_SOURCE {7:1, 6:2, 5:3}`
  (`:105`) = sw←se, w←e, nw←ne, exactly contract 121 §2 pairs
  (`121:49`). `walk_anim_for` (`:306-321`) prefers authored
  `walk_<dir>` (frame count >0), else mirror source, else `""`.
  `anim_flip_for` (`:328-337`) is true only for mirror-derived
  walk; `_refresh_anim` (`:719-724`) clears `flip_h` for authored
  walk/idle/talk, so a westward leg cannot leave the next idle
  mirrored. Flip-mode ids keep `_apply_flip` ownership.
- Talk precedence: `anim_for` (`:284-300`) talk branch runs before
  the moving branch — `talk_<dir>` if present, plain `talk` in the
  front arc (s/se/sw), otherwise sector idle while talking; walk
  never plays under talk and flip clears. Live talk override +
  walk resume test-proven (`test_cast8_04_npc_walk.gd:175-183`).
- Named no-walk honesty: alba/nia/maren sets carry idle 8 + talk 8,
  zero walk (QC .tres parse, 16 anims each; SPECS comment
  `npc_sprite_layer.gd:138-150`). `walk_coverage` reports all 8
  missing, moving selects `idle_<dir>`, never flips — code
  (`:306-321` mirror source also absent) and test
  (`test_cast8_04_npc_walk.gd:63-80`, live `:185-193`) agree.
  Nothing invented.
- Ambient pose seam: `npc_staging.gd:418-433` `ambient_pose()`
  returns route pose + flat velocity (authored `WALK_SPEED`
  0.85–1.15 along the leg via yaw sin/cos matching `route_pose`
  yaw `:407,426`), zero on dwell and talk-freeze, non-route ids
  hold staged/detailed home at speed 0. `tick()`
  (`npc_sprite_layer.gd:847-871`) syncs a bound ROUTES sprite +
  blob to the pose (`_place_sprite` feet offset `:822-832`),
  drives walk/idle from pose speed, idles facing plaza on dwell,
  and a moving sprite cannot be snapped to face-player idle.
  Lazy release / `unbind_all` clear movement state
  (`:469-470,784-785`), so no stale walk on rebind.
  Honesty note: the tick() route branch itself has no live test —
  no bound ROUTES id can exist today (villager `path: ""`
  `:157-165`); pose, placement and movement are proven separately
  at the seam, as the maker stated.
- Completeness FAIL honesty vs 121: QC .tres parse confirms all 6
  detailed sets (25 anims each) author walk s/se/e/ne/n only, no
  walk_sw/w/nw; test asserts 4f each and idle_s 2f / other idle
  dirs 1f (`test_cast8_04_npc_walk.gd:30-60`). Contract §3
  background row is idle 2 / walk 4 / 8 dirs, mirrored pairs
  allowed (`121:65`), but §2 mirroring counts for completeness
  only if asymmetry is preserved on separate layers or Neonyne
  accepts the flip, with `mirror_of` recorded (`121:49-53`). QC
  grep of `game/assets/npc_detailed_ch1/`, `art/npc-detailed-ch1/`,
  `docs/` found only generic asymmetry-audit mentions, no log,
  `mirror_of` record, or flip acceptance for these sets.
  `walk_coverage()` (`:346-360`) reporting authored/mirrored/
  missing separately, and the header verdict (`:52-56`), are the
  honest state. Art/audit ticket still owed: author walk_sw/w/nw
  4f ×6 or asymmetry audit + acceptance; idle dirs to 2f; named
  walk art (121 §3 named walk 6) and villager sets absent.

## Findings (P3, non-blocking)

- **G1 empty-anim inconsistency.** `walk_anim_for` requires frame
  count >0 (`:312-320`), but `anim_flip_for` (`:335`) and
  `walk_coverage` (`:352-354`) check `has_animation` only. An
  empty placeholder `walk_w` would count as authored in coverage
  while playback uses mirrored `walk_e` with `flip_h` suppressed
  (wrong-direction walk). No such anim exists in current sets;
  align all three on frame count >0.
- **G2 preset talk/walk at bind overclaimed.** Maker README says
  bind honours preset talk/walk state. In code, `set_movement`
  before bind stores velocity/moving but not sector (`:745-753`
  facing only when bound), and `_bind_one` then `_face_home`
  (`:587`) before `_refresh_anim` (`:588`), so a preset walker
  plays walk in the home sector until the next tick/set_movement
  re-asserts velocity facing. `set_talking` before bind is dropped
  outright (`:706`, only when already in `_sprites`). One-frame /
  preset-only; live paths unaffected. Fix or correct the claim.
- **G3 villager seam is not quite "no further code".** Villager
  SPECS rows are `facing_mode: "flip"` (`:157-165`) and flip mode
  never selects walk (`:284,300`), so landing a villager set also
  needs the spec row switched to `sector8` (and validation to
  match), not just a path. Likewise proximity uses staged ground,
  not pose pos (`:418-419`), if a route id ever becomes lazy —
  maker already flagged the bind-radius half of this.
- **G4 stale header comments** in `npc_sprite_layer.gd`: `:3-5`
  "STAGED SNIPPET — not wired", `:24-31` disabled detailed rows,
  `:78` "Sector8 ids never write flip_h" (now false for
  mirror-derived walk). Documentation only; the CAST8-04 header
  block (`:45-61`) itself is accurate.

## Re-runs (QC-run, headless, targeted)

Command per file: `Blazium --headless --path game
--aw-file=res://tests/gdscript/<file>.gd` (per-run save-slot
prefix set). Logs `/tmp/qc5-<file>.log` (ephemeral).

- `test_cast8_01_enemy_sprite`: **exit 0, 15 tests, 457 passing
  asserts, 0 failing** (matches maker).
- `test_cast8_04_npc_walk`: **exit 0, 5 tests, 277 passing, 0
  failing** (maker's earlier 276 + slow-drift fix assert).
- `test_npc_lazybind_cycle4`: **exit 0, 4 tests, 73 passing, 0
  failing**; measured far 90.000 MiB/3 pages → plaza 168.750
  MiB/207 pages; sole-holder weakref-free branch ran (no
  held-by-others print).
- NOT RUN: full suite, engine capture/visual look (blob ellipse
  on screen, mirror-flip look, feet planting in motion, west-leg
  asymmetry), device, playtest, listening, sprite validator batch.
  Test file `test_cast8_04_npc_walk.gd` still has no `.uid`
  sidecar (ran without one; import may generate it later).
