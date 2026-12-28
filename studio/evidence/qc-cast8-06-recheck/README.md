# QC recheck — CAST8-06 band fix (independent)

Date: 2026-12-28. QC made none of this code. Read-only except this
evidence file (isolated test copy created and removed); no git
add/commit/push, no code/workflow edits.
Capture/device/playtest/listening/look: **NOT RUN**.
Full suite: **NOT RUN** (sorting test isolated only, per scope).

## Verdict: PASS

The narrow FAIL in `studio/evidence/qc-cycle4-sort-lazy/README.md`
(band order vs 121 §6) is fixed as claimed in
`studio/evidence/cast8-06-fix-cycle4/README.md`, including the D5
purple-fill fix that QC had flagged out-of-scope.

## Verified

- **Constants:** `game/scripts/hd2d/env_fit.gd:59-60`
  `PRIORITY_BLOB=-10`, `PRIORITY_TELEGRAPH=-5` (body 0, prompt 40).
  Band comment (`:54-58`) states blob −10 / telegraph −5, fill/rim
  −4 under body, 121 §6 rationale, 01 §12.4 table stale.
  Order blob(−10) < telegraph(−5) < fill/rim(−4) < body(0):
  telegraph draws after cast shadow blobs, per
  `workflows/121-hd2d-sprite-cast-contract.md:120-123`.
- **All consumers read constants, no literals** (grep
  `PRIORITY_BLOB|PRIORITY_TELEGRAPH` + all `render_priority=`
  in `game/scripts`):
  - Blobs: Elyra `elyra_hd2d_controller.gd:155`, NPC
    `npc_sprite_layer.gd:506`, enemy `enemy_sprite_layer.gd:397`
    — all `EnvFit.PRIORITY_BLOB`.
  - Telegraphs: arena decal `telegraph_decal.gd:35,37`
    (`PRIORITY_TELEGRAPH`, `+1`), main-path marker
    `telegraph_marker_3d.gd:44-45` (same). The `_disc`/`_flat_mat`
    helpers assign the passed `priority` param only.
  - No negative-literal `render_priority` anywhere in scripts.
    Remaining literals are unrelated bands above body
    (`fake_halo_3d.gd:49` =2, `authored_dressing.gd:502` =1),
    not blob/telegraph.
- **Flipped asserts, both test files:**
  - `test_cast8_06_sorting.gd:25-27` decal and `:46-48` marker
    now assert `PRIORITY_BLOB < telegraph … < PRIORITY_BODY`
    ("blob < telegraph fill/rim < body (121 s6)"), plus new D5
    red-dominant assert `:49-51` (fill/rim r > b).
  - `test_hd2d_envfit_lane.gd:73-77` `test_sorting_bands_contract`
    asserts `PRIORITY_BLOB < PRIORITY_TELEGRAPH` and
    `PRIORITY_TELEGRAPH + 1 < PRIORITY_BODY`; blob labels updated
    to "-10 band" (`:160`, NPC blob `:194`).
- **D5 telegraph colour, alphas preserved:**
  `telegraph_marker_3d.gd:16-17`
  `COL_FILL=Color(0.85,0.10,0.20,0.38)`,
  `COL_EDGE=Color(1.0,0.30,0.32,0.95)` — RGB exactly matches
  `combat_vfx.gd:66-67` `COL_DANGER_FILL`/`COL_DANGER_RIM`;
  fill alpha 0.38 = old purple fill's alpha, edge alpha 0.95,
  white-gold player variant unchanged (`:18-19`, 0.30/0.95).
  Per `workflows/BOUNDARIES.md:21` D5 "Telegraphs are RED
  (shape+colour, never purple fill)".
- **No purple fill remains main-path:** grep of
  `telegraph_marker_3d.gd` + `telegraph_decal.gd` finds "purple"
  only in the D5 explanatory comment (`telegraph_marker_3d.gd:6-8`);
  no purple/violet colour values. Arena decal was already red
  (`telegraph_decal.gd:34,36`: (0.9,0.15,0.2,0.28) /
  (0.95,0.2,0.25,0.55)).
- **Stale comments updated** as claimed: `env_fit.gd:54-58`,
  `telegraph_decal.gd:31-34`, `telegraph_marker_3d.gd:41-43`
  all state telegraph −5 after blob −10.

## Test rerun (isolated)

Copy of `test_cast8_06_sorting.gd` in a temp `--aw-dir`
(removed after), Blazium headless, unique save-slot prefix:
**4 tests, 28 passing asserts, 0 failing, exit 0** — matches
maker claim, including the HP-bar test QC could not instantiate
in the earlier tree state. Maker's targeted 38-test/2411-assert
run was not independently rerun (out of recheck scope): NOT RUN.

## Residual (not lane-failing)

- `workflows/01-godot-3d-isometric.md` §12.4 table still lists
  telegraph −10 / blob −5 (labelled `[Proposal — start]`),
  contradicting code + 121 §6. Maker flagged it; wave owns
  `workflows/`. Amend table to blob −10 / telegraph −5 (fill/rim
  −4) so the next lane does not re-flip the constants.
- New red's on-device look/readability: NOT RUN, user verdict.
