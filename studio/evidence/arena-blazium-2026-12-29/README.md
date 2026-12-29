# Arena moved to Blazium — 2026-12-29

User: "Move the arena there and make apk" (Blazium), publish GitHub approved earlier
("Build APK GitHub release").

- Project: `arena-blazium/` (Blazium 0.9.149 / Godot 4.8 line, GDScript, code-built scene)
- Home -> START ARENA; whole-sprite chibi Elyra 8-dir idle/walk, run E/W mirrored
- Arena ground/house/trees/dummy/RED telegraph from Unity SimpleArena sprites;
  PtDesigns CC0 stall/fountain/signpost/barrel (licence in project assets/props/)
- Mobile joystick (left half) + ATK/DASH/HOME; WASD/Shift/Space/J/Esc on keyboard
- No weapon/VFX (parked). Quaternius 3D props not ported (2D scene) — honest gap.
- APK: `Eclipsia-v0.1.0-arena-preview.1-android-debug.apk`, 36,406,334 B (~35 MiB),
  package `com.eclipsia.game.arena` (side-by-side with Chapter 1 preview),
  versionCode 1, ARM64 only, debug-signed, no INTERNET permission, no updater polling.
- SHA-256 in `SHA256SUMS.txt`. Export took ~20 s (vs Unity IL2CPP OOM twice).
- Screenshots: `home_blazium_1280x720.png`, `arena_blazium_1280x720.png`,
  `numbered_home_arena.png` (in-engine, xvfb, 1280x720).
- Candidate proof only: Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.
  Device install/FPS/touch/playtest NOT RUN — user install is the test.
