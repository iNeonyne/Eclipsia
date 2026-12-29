# Eclipsia home screen — candidate proof (2026-12-29)

![Home screen](home_screen.png)

- Unity 7000.0.0b2 in-engine render, 1280×720 (xvfb, batchmode; `-nographics` renders canvas grey — do not use for UI screenshots).
- Scene: `unity/EclipsiaProof/Assets/Eclipsia/HomeScreen/HomeScreen.unity`
- Runtime UI built in code: `Assets/Eclipsia/HomeScreen/HomeScreen.cs` — title ECLIPSIA, Chapter 1 • Briarford, buttons **START / CONTINUE / NEW GAME / OPTIONS / UPDATER**, status line, version `v0.1.0 • Chapter 1 proof • candidate`, updater line (GitHub unity-updates).
- Options and Updater open panels (music/sound/quality/language/touch; updater channel + CHECK UPDATES). Start/Continue/New Game set status text only — gameplay/save not wired.
- Pretty background: procedural dusk field/path/town/moon (`home_bg.png`, candidate). Chibi Elyra front sprite right side (candidate, ~3 heads, halo diamond purple).
- Candidate only: Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. No publish, no APK, no push. Device/touch/playtest NOT RUN. User look verdict owed.
- Rebuild: `HomeScreenBuilder.BuildAndRender` (menu Eclipsia/Build Home Screen).
