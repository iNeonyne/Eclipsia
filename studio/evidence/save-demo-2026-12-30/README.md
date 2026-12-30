# Save system demo — evidence (2026-12-30)

Candidate only, not integrated into `main.tscn`, no characters, not published.
Maker lane self-report; independent QC + user verdict still owed.

## What

- `game3d/scripts/save/save_system.gd` — `SaveSystem` (RefCounted):
  3 slots, schema v1 JSON at `user://saves/slot_<0-2>.json`
  (`version, scene_id, player_position[3], player_yaw, flags{},
  playtime_seconds, saved_at_unix`). Atomic write (`.tmp` → rotate `.bak`
  → rename); load falls back to `.bak` on missing/corrupt/invalid main;
  `reset_slot` deletes main+`.bak`+`.tmp`; invalid state/slot/version
  rejected fail-closed without touching the existing file; v0 (no version,
  `pos{x,y,z}`) migrates to v1. API: `save_slot/load_slot/reset_slot/
  has_save/slot_info/list_slots`, `make_state/state_position/default_state`.
- `game3d/scenes/save_demo.tscn` + `game3d/scripts/save/save_demo.gd` —
  marker-box demo (no character), flag pillars, HUD. Interactive:
  WASD move, 1/2/3 slot, F5 save, F9 load, Delete reset, F/G/H flags.
  Demo saves use `user://saves_demo`, never real `user://saves`.
- `game3d/tests/test_save_system.gd` — headless tests, isolated
  `user://test_saves_save_lane`, cleaned before/after.

## Results

- Headless tests: **PASS 31/31, exit 0**
  `blazium --headless --path game3d --script res://tests/test_save_system.gd`
  Covers empty slot, position/yaw/flags(bool/int/string)/scene/playtime
  roundtrip, slot isolation, overwrite `.bak`, corrupt-main recovery,
  main+bak corrupt fail-closed, invalid flag/position/future-version
  rejection with existing file untouched, invalid slot index, v0 migration,
  reset (incl. reset-empty, other slots untouched).
  Note: after adding the new `class_name`, one
  `blazium --headless --path game3d --import` was needed to refresh the
  global script class cache.
- Engine 640 proof: **PASS** (`save-demo-640.png`, 640x360, Xvfb llvmpipe,
  Compatibility renderer — NOT POCO/device proof)
  `xvfb-run -a blazium --path game3d res://scenes/save_demo.tscn -- --out=<abs>/save-demo-640.png`
  Sequence in still + log: reset slot 2 → save pos (2.6,0,-1.4)
  gate_open+shrine_lit → scramble pos (-3.4,0,2.2) bridge-only →
  load restored=true (pos/yaw/flags) → capture 640x360 → reset, slot empty.
- `gdlint` on the three new scripts: **PASS** (no problems).

## NOT RUN / owed

- Independent QC (maker never self-QC) — owed.
- POCO/device, Android `user://` persistence across app restart — NOT RUN.
- Integration into main scene / boot flow / slot-picker UI — not done
  (demo lane only; main.gd untouched).
- Autosave, settings save, cloud — out of scope.
