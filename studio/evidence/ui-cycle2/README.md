# UI/UX cycle2 evidence — 2026-12-28

Scope: `game/scripts/ui/`, `game/scripts/dialogue.gd` (text-speed
interface only), `game/scripts/hud.gd`, `game/scenes/ui/mobile_hud.gd`,
tests, this folder. HEAD `123a049` + other lanes' uncommitted work
(untouched). No assets/commit/APK. **Device verdict: NOT RUN**
(mobile-only Android, touch-first; headless code metrics only).

## Cycle1 majors fixed

1. **Dialogue text_speed** (`dialogue.gd`): const `CHARS_PER_SECOND`
   → `BASE_CHARS_PER_SECOND` + `var text_speed` (clamped 0.5–2.0,
   setter derives `var chars_per_second`); `set_text_speed(v)` added.
   `_process` reveals at `chars_per_second`, applies mid-line.
   Wiring already existed both ends and now lands: main_3d
   `_apply_text_speed()` probes `set_text_speed` first (boot +
   setting_changed); `MobileHud.bind_dialogue()` also applies the
   live/persisted speed at bind and on every change. No main patch
   needed for this item.
2. **joystick_opacity stick-only** (`ui/mobile_touch_cluster.gd`,
   `mobile_hud.gd`): cluster gained `joystick_opacity` (0.3–1.0)
   scaling only the ghost/active stick alphas in
   `_joystick_batch()` (1.0 = designed alphas). MobileHud no longer
   dims the whole cluster via `self_modulate` (reset to white);
   buttons/labels/hit areas untouched.
3. **Abandon-quest initiation UI, Second Bowl**
   (`ui/map_objective_journal_screen.gd`, `mobile_hud.gd`):
   objectives tab shows one ≥48dp "Abandon quest: The Second Bowl"
   button when an active Second Bowl objective is listed
   (`quest_id == sq_west_second_bowl` or main's current
   `obj_sq_west_second_bowl_*` ids; done / `abandonable:false` /
   main quest excluded). Two-tap confirm ("Tap again to abandon…"
   + keep-quest copy + Cancel row); arm clears on tab switch, new
   data, close. Emits `quest_abandon_requested(quest_id)`, re-emitted
   by MobileHud. Initiation only — see integrator patch below.
4. **HUD volume persistence** (`hud.gd`, `ui/pause_settings_panel.gd`):
   legacy HUD volume panel now persists to `user://settings.cfg`
   section `settings`, keys `volume_<bus>` — the same keys
   PauseSettingsPanel owns. Persisted value wins at build and is
   applied to bus/manager; every `set_volume` writes through
   (load-modify-save, other keys survive). Pause panel save is now
   load-modify-save too and adopts disk volume values another panel
   wrote instead of stomping them with its stale in-memory copy
   (full reset still forces defaults). `settings_path` overridable
   for tests, matching the panel.

## Tests (headless, Blazium 0.9.149, `--aw-file`)

New `game/tests/gdscript/test_ui_cycle2_20261228.gd` —
**6 tests / 36 asserts PASS** (setter+clamp+reveal rate, MobileHud
bind/live text_speed + stick-only opacity, stick alpha scaling vs
button alpha, abandonable rules, two-tap initiation incl. dedupe
and 48dp floor, volume persist/read-back + cross-panel preservation).

Regression PASS: test_hud 6/68, test_ui_touch_lane_20261228 8/185,
test_ui_front_end 5/24, test_slice_ui_lane6 5/28,
test_dialogue_walk_ch1 6/459, test_quest_dialogue_lane 9/89,
test_ui_phone_audio 6/100; `mobile_hud_test.tscn` 34 checks,
0 failures.

## Integrator patch needed (main_3d.gd, read-only this lane)

Abandon initiation has no consumer yet. In `_ready` beside the
other MobileHud connects (~line 608) and a handler:

```gdscript
mobile_hud.connect("quest_abandon_requested", _on_quest_abandon)

func _on_quest_abandon(quest_id: String) -> void:
	if quest_id != "sq_west_second_bowl" or quest == null \
			or save == null:
		return
	var verdict: Dictionary = quest.call("abandon", save.get("state"))
	if bool(verdict.get("ok", false)):
		_persist()
		_refresh_objective()
```

(`SecondBowlQuest.abandon` already guards active/retired, returns
pot to kitchen, unlocks the abandon journal entry; Alba reaccept
flow already exists.) Optionally also feed `quest_id`/
`abandonable` in `_screen_data()` objectives — not required, the
screen recognises the current objective ids.

## FAIL / NOT RUN

- **FAIL (integrator, above):** abandon signal unconnected in
  main_3d — UI initiation done, quest state does not change yet.
- **NOT RUN:** device touch (G8), opacity/text-speed feel on
  device, abandon flow on device, both rotations, gesture nav.
- Objectives tab body is not scrollable (pre-existing); abandon
  rows add height — check on small landscape once device runs.
- Legacy `hud.gd` is not the live assembly (MobileHud is); its
  volume panel now persists correctly regardless.
