# Lane 6/6 — dialogue/HUD/touch proof+fix (2026-12-28)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks: 16 UI, 29 mobile touch, 55 dialogue staging, 13 (sections).
No device/touch-feel/visual-verdict claim. Chapter 1 not ready.

## Verdicts
- (a) Title/front-end input gating: **PASS (code+tests) / device NOT RUN.**
  Defects found: hidden touch cluster still got `_input` (runs before GUI,
  ignores CanvasLayer visibility) so title taps could fire form-swap/
  interact/joystick behind the title; gameplay keys leaked to main's
  ungated `_unhandled_input` interact; Settings-from-title opened at
  layer 30 under FrontEndFlow 40 with its HUD layer hidden (invisible).
  Fixes: cluster + legacy touch_controls ignore `_input` when not
  `is_visible_in_tree()`; FrontEndFlow consumes gameplay actions in
  `_input`, explicit MOUSE_FILTER_STOP root/dim; PauseSettingsPanel
  `open_settings` unhides + layer 45 (restores 30 on close).
- (b) Corrupt slot: **PASS in allowed files / FAIL end-to-end (escalation).**
  Was: corrupt slot summarised with saved_at 0 → shown "Empty", New Game
  overwrote silently. Now `SaveGame.slot_status()` =
  empty|occupied|recovered|corrupt, summary carries `status`+`errors`;
  FrontEndFlow labels "⚠ Damaged save (cannot load)", Continue never
  targets it, load disabled, delete + overwrite both confirm, title
  warns. **ESCALATE integrator (main_3d.gd, forbidden):**
  `_slot_summaries()` still replaces any summary with saved_at<=0 by
  `{}`, discarding corrupt status before FrontEndFlow sees it; and
  `_on_front_load` must refuse `ok=false` instead of defaulting state.
  Until then the fix cannot surface in-game.
- (c) HUD/touch sizes vs PB29: **PASS (math) / device NOT RUN.**
  POCO-class per_dp ≈1.645 units (2712×1220, 446dpi, 1600×720 view).
  Was: compact-HUD pause/journal 51.5u≈31dp, objective chip 35u≈21dp,
  title/pause rows 55–60u≈34–36dp, settings rows 56u≈34dp, cluster
  hud_scale 0.75 → FORM 42dp — all under 48dp floor. Now: CompactHud
  layout takes real per_dp, targets/chip ≥48dp, plate unchanged ≤344u;
  FrontEndFlow/PauseSettingsPanel rows ≥48dp (body scrolls so Back
  stays reachable); cluster effective scale floored at 48/56 (FORM
  ≥48dp), slider floor 0.86. Combat cluster nominal dp unchanged
  (ATK 80, Dash/Ult 68, Skills 64, Interact 60, Form 56).
- (d) Dialogue staging: **PASS (code+tests) / device NOT RUN.**
  Was: any screen tap advanced (PB55: advance zone = box+margin);
  panel base 220u under-fit the 64dp Skip row (~105u POCO); choice
  separation 8u≈5dp. Now tap advances only in panel+24u (taps elsewhere
  consumed, never combat), panel_height grows with choice_h
  (220u design / ≥255u POCO), choice separation 10dp. Text 27u≈16dp,
  speaker plate + Skip 64dp retained. Panel >28% height on dense
  phones is forced by the 64dp Skip row — noted, not hidden.

## Proof
- New `tests/gdscript/test_slice_ui_lane6.gd` (5 tests). Subset run
  (lane6 + ui_front_end + ui_kit + hud + save_game): **34 tests,
  290 asserts, 0 failing, EXIT 0.**
- Full Autowork: **NOT RUN to completion** — hit 240s timeout at
  cycle5 integrator (suite slow / parallel lanes); no failures seen
  before timeout, not claimed as pass.
- Capture `slice-ui-capture.png` 1600×720 via tools/capture_ui.gd:
  UI-kit test scene only, NOT gameplay HUD/dialogue — internal only.

## Files changed (allowed only)
scripts/ui/front_end_flow.gd, compact_hud.gd, mobile_touch_cluster.gd,
pause_settings_panel.gd; scripts/dialogue.gd, touch_controls.gd,
save_game.gd (corrupt-slot summary only); tests/gdscript/
test_slice_ui_lane6.gd (new); this report + capture.

CHANGELOG: 2026-12-28 · lane6 slice-ui · title gating + corrupt-slot
honesty + 48dp floors + dialogue tap zone · before: leaks/silent-empty/
31dp targets/any-tap-advance → after: gated/damaged-labelled/≥48dp/
box-only · proof subset PASS, full NOT RUN · rollback below.

Rollback: restore the 7 scripts from pre-lane copies / revert this
lane's diff; delete test_slice_ui_lane6.gd. No save-format, quest-flag,
canon or scene change; slot_summary only gained keys.

QC owed: independent code QC (maker ≠ QC); integrator main_3d
corrupt-summary + load-refusal fix, then re-proof; full Autowork on
frozen tree; device touch/readability + Neonyne visual verdict NOT RUN.
