# UI/TOUCH lane evidence — 2026-12-28 (Gate 1A G8)

Scope: `game/scripts/ui/`, `game/scripts/hud.gd`,
`game/scripts/touch_controls.gd`, related tests. Playbooks:
16 (UI/UX), 29 (mobile-only Android) via
`workflows/find_playbook.py "touch UI HUD"`. HEAD `ead539c` +
other lanes' uncommitted work (untouched). No assets, no
commit/push/APK.

**Device touch verdict: NOT RUN.** Everything below is headless
code metrics. G8 stays NOT RUN until a POCO-class device run
(two-thumb, both rotations, gesture + 3-button nav).

## Core finding: design units ≠ dp

Viewport 1280×720, stretch `canvas_items` + aspect `expand`.
POCO-class (2712×1220 @446dpi, view 1600×720): **1dp ≈ 1.645
units**. So fixed sizes that look fine in units fail PB16/29
floors (targets ≥48dp, gaps ≥8dp, text ≥11dp, choices ≥56dp):

| Fixed size | POCO dp | Floor | Was |
|---|---|---|---|
| 56u button row (map/service) | 34.0 | 48 | FAIL |
| 56u × 0.92 ui_scale row | 31.3 | 48 | FAIL |
| 64u choice row (polish) | 38.9 | 56 | FAIL |
| 8u separation | 4.9 | 8 | FAIL |
| 11u shard font (CompactHud) | 6.7 | 11 | FAIL |
| 13–16u HUD fonts | 7.9–9.7 | 11–14 | FAIL |
| 12u HUD margin | 7.3 | 12 | FAIL |

Already correct before this lane: MobileTouchCluster dp-sized
buttons (FORM 56dp→48dp at min scale, gaps ≥8dp), CompactHud
48dp pause/journal/chip, FrontEndFlow + PauseSettingsPanel
48dp rows, DialogueBox 64dp skip/choices + 10dp separation
(read-only), TouchControls 64dp floor.

## Fixes by file

- `ui/safe_area_layout.gd` — density-aware helpers
  (`target_units`, `gap_units`, `current_per_dp`); `targets_ok`
  and `font_size` accept `per_dp` and floor in dp (48dp / 12dp);
  `panel_rect` never exceeds the safe rect (margin shrinks on
  tiny safe areas; previously returned panels larger than safe).
- `ui/compact_hud.gd` — fonts floored in dp (hp 13, form/cooldown
  12, shard 11, chip/top/message 14dp); plate/strip/chip grow to
  fit; margins ≥12dp, pause/journal + chip gaps ≥8dp; batch draw
  uses layout font sizes (was hardcoded 13–20u).
- `ui/map_objective_journal_screen.gd` — all rows/tabs/close/zoom
  `button_height()` = max(56u·scale, 48dp); separations ≥8dp;
  panel margin 12dp; fonts floored. Marker modes verified:
  Full = pin, Direction = compass text, Off = no pin.
- `ui/service_screen.gd` — same 48dp row floor, 8dp gaps, fonts.
- `ui/dialogue_choice_polish.gd` — choice floor 56dp (was 64u);
  `targets_ok(heights, per_dp)`; hint touch-first ("Tap an
  answer", was keys), font floored, hint inside safe area.
- `ui/pause_settings_panel.gd` — safe-area panel layout on
  resize/open (was centre-preset on full view, fixed 420 scroll
  could clip Back under gesture inset); settings scroll adapts
  to safe height; **left-handed toggle added** (`left_handed`
  setting, default off); row gaps ≥8dp; fonts floored.
- `ui/mobile_touch_cluster.gd` — same-button multi-touch
  refcount (press once, release on last finger; release path
  fixed to erase before refcount check); `canceled` touch =
  release; attack/dash edge margins ≥14dp (dash was 10dp from
  bottom gesture strip), skill1 slot moved to keep ≥8dp gap at
  hud_scale 0.92; `hud_scale` setter relayouts joystick home;
  joystick home margin 16dp; button label font ≥12dp.
- `ui/front_end_flow.gd` — menu gaps ≥8dp, panel margin 12dp,
  fonts floored (rows were already 48dp).
- `ui/npc_dialogue_trigger.gd` — prompt "USE — name" (was
  "USE / E", desktop key on mobile-only).
- `touch_controls.gd` (legacy) — same-button refcount,
  canceled-touch release, hit slop capped at 4dp (fixed +10u
  bridged neighbour gaps on dense screens), deduped release_all.
- `hud.gd` (legacy) — top-control gap ≥8dp, fonts floored in dp.

## Tests (headless, Blazium 0.9.149)

New: `game/tests/gdscript/test_ui_touch_lane_20261228.gd` —
**8 tests / 167 asserts PASS** (safe-area density floors,
CompactHud POCO metrics, cluster gaps/margins/mirror,
multi-touch + 200ms input-buffer interface, legacy refcount,
dialogue-choice wiring via duck-typed fake, quest-marker modes,
pause left-handed/marker settings).

Regression (all PASS): test_hud 6/68, test_slice_ui_lane6 5/28,
test_ui_front_end 5/24, test_ui_phone_audio 6/100,
test_portrait_overlay 13/94, test_cycle7_integrator 4/15,
test_audio02_emitters 6/65.
test_service_region_integrator: asset-import FAILs
(alba/nia/maren atlas `.ctex` missing) — outside UI scope,
not caused by this lane; not rerun to green.

## Remaining FAIL / NOT RUN

- **FAIL (integrator, out of scope): quest-marker toggle not
  wired.** Pause setting `marker_mode` exists and the map screen
  honours it, but `main_3d.gd` hardcodes `"marker_mode": "Full"`
  in screen data. Same for new `left_handed` (and pre-existing
  `joystick_opacity`/`haptics`/`text_speed`): `scenes/ui/
  mobile_hud.gd` only consumes `joystick_scale`. Wiring needed
  in main/mobile_hud (other lanes' files).
- **NOT RUN:** device touch (G8), both landscape rotations /
  cutout flip, gesture-nav occlusion, multi-touch feel,
  mis-tap rate, HUD readability visual verdict (Neonyne),
  text-scale 130% layout survival, opacity slider effect.
- Legacy `hud.gd`/`touch_controls.gd` are not the live path
  (MobileHud = CompactHud + MobileTouchCluster); fixed for
  consistency, not device-proven either.
