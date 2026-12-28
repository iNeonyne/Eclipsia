# QC cycle4 — CAST8-06 sorting + NPC lazy-bind (independent)

Date: 2026-12-28. QC made none of this code. Read-only except this
evidence file; no git add/commit/push, no code/workflow edits.
Capture/device/playtest/listening/look: **NOT RUN**.

## Verdicts

- **CAST8-06 sorting: FAIL (narrow — band order vs 121 §6).**
  Everything else in the lane verified PASS below. Maker applied the
  ticketed constants and flagged the discrepancy honestly; the
  contract nonconformance is real and one constants-swap fixes it.
- **NPC lazy-bind: PASS** (residuals: weakref test is order-fragile,
  one README claim about talking rebind is false/dead code).

## CAST8-06

### Band-order ruling (the discrepancy is present)

- `workflows/121-hd2d-sprite-cast-contract.md:120-123`: telegraph
  "must never be hidden by cast shadow blobs… draws after ground +
  shadow, before cast bodies, depth-test against terrain only."
- `workflows/01-godot-3d-isometric.md:347-356` §12.4 bands are
  explicitly `[Proposal — start]`: telegraph −10, blob −5
  (higher = drawn later), i.e. blob draws **over** telegraph.
- Code follows 01: `game/scripts/hd2d/env_fit.gd:56-57`
  `PRIORITY_TELEGRAPH=-10`, `PRIORITY_BLOB=-5`; blob core alpha 0.38
  (`env_fit.gd:38`) darkens the red fill/rim wherever a cast blob
  overlaps it — exactly at the feet the player is judging.
- **Ruling: 121 reading is correct.** It is the normative
  must-never-hide rule (and D5/D11 danger readability); 01's numbers
  are a labelled proposal. BOUNDARIES gives 01 the sorting engine
  contract, so 01's table is the file to amend, not 121's rule.
- **Fix proposal (not applied):** swap the two constants in
  `env_fit.gd:56-57` (`PRIORITY_BLOB=-10`, `PRIORITY_TELEGRAPH=-5`;
  fill/rim at −4 stays under body 0, blob stays above water −20).
  Not literally one line total: `test_cast8_06_sorting.gd:25,46`
  assert `telegraph < blob` and must flip, plus stale comments
  (`telegraph_decal.gd:30-32`, `telegraph_marker_3d.gd:39-41`) and
  the 01 §12.4 table rows. All runtime consumers read the constants
  (grep: Elyra/NPC/enemy blobs, both telegraphs — no literals).

### Verified PASS

- Arena decal: outer −10 / fill −9, `no_depth_test=false`
  (`telegraph_decal.gd:33-36,51-52`); material reused on disc↔lane
  swap (`:60-74`), band survives.
- Main-path marker: fill −10 / rim −9, depth-tested
  (`telegraph_marker_3d.gd:42-43,57-58`) — was 1/2 above bodies.
  Out-of-scope flag: fill is still corruption purple
  (`:14`, pre-existing) vs BOUNDARIES D5 "never purple fill".
- HP bar: depth-tested, bg `PRIORITY_PROMPT` 40 / fill 41
  (`remnant_dummy.gd:314-318`) — fill-over-bg by priority, correct.
- Occlusion: `tick_occlusion(camera_pos, target_feet, delta)`
  extracted (`briarford_models.gd:1306-1318`), `_process` delegates
  at 0.05 s throttle (`:1285-1299`), explicit target wired from
  `main_3d.gd:465-466` with sibling fallback kept. Aim point
  `OcclusionFade.target_point(feet, 1.88)` = feet+1.41 m
  (`briarford_models.gd:1282,1309-1310`;
  `occlusion_fade.gd:65-67`, 0.75H) — head/torso, better than
  feet+1.0. Tall-only registration (≥2 m) unchanged.
- Sorting test rerun (isolated temp `--aw-dir` copy):
  **22 passing asserts, 1 failing** — the HP-bar test cannot
  instantiate `Combat3DRemnantDummy` (`test_cast8_06_sorting.gd:55`)
  because the current tree's `remnant_dummy.gd:79,267` references
  `EnemySpriteLayer`, whose untracked new file is not in the global
  class cache, so the script fails to compile. Other-lane/tree
  state, not this lane's hunk; HP band verified by inspection only.
  Telegraph + roof-fade tests (miss→pierce alpha 0.22/shadow
  off→restore) passed.

## NPC lazy-bind

### Verified PASS

- Radii/hysteresis: bind ≤16 m, unbind >20 m, flat distance,
  state held between (`npc_sprite_layer.gd:88-89,314-332`).
  16 m clears the ortho-9 ground corner (~11.2 m computed;
  ~12.9 m with sprite head, maker) — loads off-screen, plausible.
- Named-cast refusal: alba/nia/maren have no `residency` → default
  `"always"` (`:115-122,265-272`); only the 6 detailed ids are
  `"lazy"` (`:149-179`); `update_proximity` skips non-lazy
  (`:318-319`) and `_unbind_one` refuses non-lazy (`:337-341`).
  `unbind_all` releases all by design (`:628-640`) and resets
  lazy-failure records. `tick(null)` inert (`:676-678`);
  `_process` has no empty-set early-out (`:709-716`).
- Release: sprite_frames nulled, sprite+blob `free()`d immediately,
  kit/nameplate restored (`:348-371`).
- Arithmetic: named atlas 2048×3840×4 = 30.00 MiB exactly, ×3 =
  90.00; detailed 13.125 MiB/34 pages each, ×6 = 78.75/204;
  plaza 168.75 MiB/207 pages. Maker table counts re-derived from
  `NpcStaging.DETAILED_STAGED` positions: Millow 2, Ford 3,
  Alba 5, plaza 6 (max plaza distance 12.26 m) — all match.
  Note: table assumes fresh bind; arriving from plaza, hysteresis
  holds e.g. messenger_boy at Millow (16.26 m) — table is
  bind-from-unbound, not worst-case resident.
- Tests rerun: lazy file isolated **4 tests, 72 asserts, exit 0**,
  incl. weakref-dead asserts and the measured line
  `far 90.000 MiB/3 pages -> plaza 168.750 MiB/207 pages`.
  CAST8-02 non-regression isolated: **6 tests, 231 asserts,
  exit 0** (smith lazy:unbound → binds on approach, idle_s).

### Residuals (not lane-failing)

- **Weakref test order-fragile:** combined 3-file run
  (cast8_02 + lazy + sorting) failed both weakref asserts —
  smith frames/page still alive because another test's layer held
  them (34 orphans). Production release drops its own refs
  (residency delta returned fully); the assert only proves
  freeing when no other holder exists. In full-suite order this
  can flake; maker should not rely on it as-is.
- **Talking-rebind claim false:** README says "a talking id
  rebinds into its talk anim", but `_release_one` clears
  `_talking_id` (`npc_sprite_layer.gd:370-371`) and `set_talking`
  refuses unbound ids (`:606-607`), so the `_bind_one` talk
  refresh (`:489-490`) is unreachable via lazy unbind/rebind.
  Behaviour (talk ends when released) is defensible; claim/code
  comment should be corrected.
- In-town residency unchanged (compact town) and 90 MiB named
  always-resident: maker stated both honestly; not QC failures.

## Full suite

`bash game/tools/run_blazium.sh autowork`: **exit 124, 300 s
timeout** (406 MB log, deleted), stuck in
`test_combat01_telegraph` arena error spam from the same
`EnemySpriteLayer` compile chain (`arena.gd:95`); never reached
the sorting/lazy tests. Full-suite PASS is **NOT RUN** for either
lane in the current tree — maker CAST8-06 full-suite claim
(38431 asserts) predates the current tree state and could not be
reproduced; lazy maker's timeout report matches what QC observed.
