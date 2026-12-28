# UI lane cycle16 evidence — 2026-12-28

Scope: sanctuary service UI reachable from the live interact,
autosave/manual UI distinction (S-10), touch dp audit with
headless captures. Files: `game/scripts/ui/service_screen.gd`,
`front_end_flow.gd`, `pause_settings_panel.gd`,
`safe_area_layout.gd`, `game/scripts/main_3d.gd` (sanctuary
interact + service verdict text only), `game/scripts/sanctuary.gd`
(comment), `game/tools/capture_ui_cycle16.gd`, tests, this folder.
No git/commit/push/workflows, no assets, no APK.
**Device verdict: NOT RUN** (mobile-only Android, touch-first;
everything below is headless metrics + Xvfb renderer captures at
simulated POCO density). Independent code QC owed (maker lane).

## 1. Sanctuary service UI reachable interact

Before: the cycle12 S-12 menu (`open_sanctuary`, repair /
skill-reset) was a stub no live path opened; the sanctuary
interact rested and returned. Now (`main_3d.try_world_interact`):

- Rest semantics unchanged: registry execute → `rest_at` → heal →
  respawn anchor → flask refill → **manual** `_persist(true)` →
  story trigger. Return value still `rest:<id>`.
- Then the service menu opens (Repair / Reset skills / Leave
  sanctuary + header Close), HUD context gated like dialogue,
  tree paused by the screen as with vendor/cooking/crafting.
- Exception: if the one-shot Dawnbrand resonance dialogue starts
  (or any dialogue is already active — e.g. zone-triggered during
  the focus tick, caught by the cycle16 test), the menu does not
  cover it; it opens on the next interact. Rest still happens.
- `open_sanctuary(id, rested, manual_saved)`: status line is
  honest about the write — "Rested — manual save written here."
  only when `_persist(true)` actually landed, else "Rested. No
  manual save was written." Title now names the sanctuary
  ("Sanctuary — Briarford"); a thumb-reachable "Leave sanctuary"
  row joins the header Close.
- Still NOT PASS overall for S-12 (unchanged from cycle12): no
  allocatable skill state to refund, no crystal-integrity pool
  in the 3D main path; repair/reset verdicts say so via
  `last_sanctuary_service_result`. Reachability is what changed.

## 2. Autosave / manual UI distinction (S-10)

The files were already disjoint (cycle12); the UI never said
which was which. Now, in plain text (never colour alone):

- Slot rows: `Slot 1 · Autosave · Chapter 1 · …` /
  `Slot 2 · Manual save · …` / `Autosave (recovered)`, from
  `SaveGame.slot_summary`'s existing `save_kind`/`status`.
  The kind sits right after the slot number: the first capture
  showed a trailing label ellipsised away at POCO density.
  Unknown kind (older summaries) stays unlabelled, never guessed.
  The title Continue status line inherits the same label.
- Both slot screens carry the explainer: "Manual save: sanctuary
  rest / Save & Title. Autosave: latest automatic progress.
  Loading uses the newer of the two; autosaves never overwrite a
  manual save."
- Overwrite/delete confirms now say both the manual save and its
  autosave in the slot will be replaced/deleted (true in main:
  clear_autosave + manual claim / both-files delete).
- Sanctuary menu: "Resting at a sanctuary writes your manual
  save. Repair and skill reset autosave only — they never
  overwrite your manual save." Service verdicts end "(Autosaved.)"
- Pause menu: "Save & Title (manual save)".
- Not done: no in-HUD save indicator (last_persist_kind has no
  HUD surface); autosave throttle / never-mid-combat gating
  remain unimplemented (pre-existing, doc05).

## 3. Touch dp audit (headless, POCO profile)

Profile: 2712×1220 @446dpi, expand view 1600×720 →
1dp ≈ 1.645 units. New `per_dp_override` seams on ServiceScreen /
FrontEndFlow / PauseSettingsPanel let tests and captures simulate
that density headlessly (DisplayServer reports no real dpi under
Xvfb, so captures previously showed design geometry, not device
geometry). `SafeAreaLayout.current_safe_rect` and the three
`_layout()`s are now off-tree safe for the same reason.
FrontEndFlow `button_height()` now uses the shared `_per_dp()`.

Audit finding fixed: ServiceScreen status/title fonts were fixed
17/24 units (~10.3/14.6dp); now floored in `_layout()`
(20u = 12.2dp / 30u = 18.2dp at POCO).

| Element | Units @POCO | dp | Floor |
|---|---|---|---|
| Sanctuary rows (Repair/Reset/Leave/Close) | 79.0 | 48.0 | ≥48 ✓ |
| Close width | 120 | 72.9 | — |
| Row gap (service/front/pause) | 14 | 8.5 | ≥8 ✓ |
| Service row/label/status font | 20 | 12.2 | ≥12 ✓ |
| Service title font | 30 | 18.2 | ≥18 ✓ |
| Front-end slot rows | 79.0 | 48.0 | ≥48 ✓ |
| Front-end button/status font | 24 / 20 | 14.6 / 12.2 | ≥12 ✓ |
| Pause rows incl. settings options | 79.0 | 48.0 | ≥48 ✓ |

Captures (`game/tools/capture_ui_cycle16.gd`, Xvfb renderer,
1600×720, POCO density simulated; seeded slot summaries, persist
off — the sanctuary shot re-opens the menu with
`manual_saved=true` for the label, after the live interact proved
`rest:briarford open=true mode=sanctuary` in the same run):

- `ui_cycle16_save_slots.png` — Autosave/Manual labels visible
  before the ellipsis; explainer under the list. Note: with two
  occupied slots the list scrolls (Delete rows + Back below the
  fold) — panel is safe-area capped, scrollbar shown.
- `ui_cycle16_sanctuary.png`, `ui_cycle16_sanctuary_repair.png`
- `ui_cycle16_pause.png` — "Save & Title (manual save)".
- `ui_cycle16_hud.png` — context shot.
- Audit printout in `logs/capture_ui_cycle16.log`: save_slots
  6 buttons worst 48.0dp PASS, sanctuary 4 buttons worst 48.0dp
  PASS, pause 12 buttons worst 48.0dp PASS.

## Tests (headless, Blazium 0.9.149, `--aw-file`, slot prefix isolated)

- New `game/tests/gdscript/test_ui_cycle16_20261228.gd` —
  **6 tests / 73 asserts PASS** (interact rests then opens menu,
  repair/reset routing + "(Autosaved.)", Leave closes, resonance
  dialogue precedence, slot kind labels, slot-screen explainer +
  confirm-both-files, pause manual label, POCO dp audit of all
  three screens).
- Regression PASS: test_ui_front_end 5/24,
  test_ui_touch_lane_20261228 8/205, test_gate1a_g5_cycle12 7/62,
  test_service_region_integrator 5/68.
- test_main_integration initially **FAIL 2 asserts**: the test
  drove combat checks after a sanctuary rest, and the now-open
  menu correctly gates input (ult never fired). Test updated to
  assert the menu is open and close it before the combat checks;
  rerun **PASS 8/103**.
- test_d1_flask_cycle9 (sanctuary rest refills flask) rerun
  **PASS 8/148** with the menu opening after rest.

## FAIL / NOT RUN

- **NOT RUN:** device touch (G8), sanctuary menu on device,
  both rotations / cutout flip, gesture-nav occlusion, mis-tap
  rate, slot-list scroll feel with Delete rows, Neonyne look
  verdict on the new copy/layout.
- S-12 remains NOT PASS overall (no skill allocations / crystal
  integrity model; see §1).
- First capture attempt timed out (300s, renderer + shared CPU)
  and seeded summaries were swallowed by main's slot_provider;
  both fixed in the capture tool (fewer frames, summaries via
  main's `slot_summaries_override` seam). Final capture EXIT=0.
