# Eclipsia Arena — Blazium

Arena moved from Unity SimpleArena proof to Blazium 0.9.149 (Godot 4.8 line)
2026-12-29 at user direction (Unity APK OOM; Blazium fast).

- Home screen -> START ARENA
- Whole-sprite chibi Elyra: 8-dir idle/walk (PixelLab), run east + west mirrored
- High top-down arena: ground, house, trees, PtDesigns CC0 props
  (stall/fountain/signpost/barrel, licence in assets/props/), dummy + RED telegraph
- Mobile: left-half dynamic joystick, ATK/DASH buttons, HOME button
- Keyboard: WASD/arrows, Shift run (E/W), Space/K dash, J attack, Esc home
- No weapon/VFX (parked by user). Quaternius 3D props not ported (2D scene).
- Package com.eclipsia.game.arena (side-by-side with Chapter 1 preview),
  debug-signed, ARM64.
- Updater (preview.2): GitHub tag arena-updates, small delta PCK patches
  (patch v1 = 12,544 B vs 36.4 MB APK), CHECK UPDATES on home,
  SHA-256 verified, restart to apply. Build: tools/build_arena_update.sh
  Proof: studio/evidence/arena-updater-2026-12-29/
- Candidate proof only: Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.
  Device/FPS/touch/playtest NOT RUN until user installs.

Proof: studio/evidence/arena-blazium-2026-12-29/
Screenshot mode: blazium --path . -- --shot=home|arena

## Blazium modules (checked 2026-12-29)
Autowork, SQLite and Tiled importer are built into Blazium 0.9.149 —
no download, no plugin enable step. Verified live: classes present
(AutoworkTest, SQLite/SQLiteDatabase, ResourceImporterTiled/TiledMap),
SQLite create/insert/select roundtrip, Tiled .tmx imports as PackedScene
(maps/arena_test.tmx), Autowork suite tests/test_modules.gd 3 tests /
22 asserts PASS (`blazium --headless --path . --aw-dir=res://tests`).
Tiled editor app 1.12.2 also installed at ~/workspace/tools/bin/tiled.
