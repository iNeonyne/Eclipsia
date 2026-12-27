# Eclipsia — release identity decision brief (2026-12-27)

Prep only. **Package id DECIDED 2026-12-27: `com.eclipsia.game`
(Neonyne: "Sure") — S2 applied. No keystore created (not yet, studio
decision), nothing built,
published, sent or pushed.** Decisions below are Neonyne's; agents execute
after the go. Companion: `RELEASE-PLAN-CH1.md`.

## Verified current state (ProjectSettings.asset, 2026-12-27)

| Item | Current value |
|---|---|
| Company / product | `Eclipsia` / `Eclipsia` |
| Android package id | `com.eclipsia.game` |
| Version | bundleVersion `0.1.0`, versionCode `1` |
| SDK | min 26, target 36 |
| Signing | `androidUseCustomKeystore: 0`, no keystore/alias — debug key only |
| Splash | Unity splash on, logo list empty (`m_SplashScreenLogos: []`), no Android splash texture; background colour dark navy (0.08, 0.07, 0.10) |
| Icon | Icon B crystal-eclipse integrated in all 18 Android slots (2026-12-27) |
| Debug console | `com.yasirkula.ingamedebugconsole` still in `Packages/manifest.json`, now release-gated (below) |

## Decision 1 — package id (permanent identity)

- **Option A (recommended): confirm `com.eclipsia.game`.** Already set,
  readable, matches the game name. Confirm before any public/store
  release: once players install under an id, changing it breaks
  update-over-install (new id = new app, saves/progress stranded).
- **Option B: reverse-domain id** (e.g. `com.<your-domain>.eclipsia`) —
  only worth it if Neonyne owns/controls that domain long-term.
- Either way: decide once, before first public build. No agent changes
  it without Neonyne's explicit pick.

## Decision 2 — release keystore (create on Neonyne's go only)

- Today every build is debug-signed: fine for local proof, never a
  release, and a release-signed build cannot update over it
  (uninstall first).
- On go, one frozen-tree ticket: generate ONE release keystore
  (RSA 2048+, validity ≥25 years, alias e.g. `eclipsia-release`).
  Passwords are set by Neonyne through the Secure Vault capture page —
  never chat, repo, logs or docs. Agents never invent or store them.
- Storage: keystore + passwords in Secure Vault, plus a second
  encrypted backup in a Neonyne-chosen location. Losing the keystore
  (outside Play App Signing) means losing update identity for
  `com.eclipsia.game` forever — backup proof is part of the ticket.
- Release builds must fail closed if signing is absent, never fall
  back to the debug key. Verify on the artefact itself
  (`apksigner verify --print-certs`); record the public cert SHA-256
  fingerprint in release notes.
- If Play is ever chosen (separate go + spend decision): Play App
  Signing + AAB; upload key ≠ app signing key. Parked until then.

## Decision 3 — splash screen

Candidates made from Icon B (crystal eclipse), candidate only, not
integrated: `~/workspace/your_files/eclipsia-splash/`
(dark/light × landscape 2400×1080 / portrait 1080×2400, transparent
medallion logo 1024, contact sheet, generator script).

- **Recommended: dark landscape** — matches the game's landscape
  presentation and the existing dark splash background colour.
- Integration ticket (after Neonyne picks): set splash background +
  logo in Player Settings, verify Unity Personal splash terms/logo
  behaviour on the actual licence, capture on device, keep boot scene
  minimal so cold-start stays fast (splash/startup budget).
- Subtitle "Ashes of the West" is Chapter 1's title; drop it if the
  splash should stay chapter-neutral for later chapters.

## Debug console — gated out of release (done 2026-12-27)

- `Assets/Editor/ReleaseDebugConsoleGate.cs`
  (`IPreprocessBuildWithReport`, callbackOrder −1000): an Android
  release build — `ECLIPSIA_RELEASE_BUILD=1`, `-eclipsiaRelease`, or
  the strict `-requireFullWestCells` /
  `ECLIPSIA_REQUIRE_FULL_WEST_CELLS=1` — **fails before building**
  while `com.yasirkula.ingamedebugconsole` is in
  `Packages/manifest.json`. Development/proof builds only warn, so
  local packaging proofs keep working. This also covers manual
  editor builds, not just `AndroidBuild.cs` (which independently
  refuses strict builds while the package is present).
- The package itself was **not** deleted: removal is a deliberate
  release-freeze step followed by re-resolve + fresh packaging proof.
  No game code/scene/prefab references it (verified by search); only
  its auto-referenced runtime assembly + Android AAR would merge in.

## Version policy (draft, confirm with package id)

`0.1.x` Gate 1A proof builds (local) · `0.2.0` first Gate
1A-Production candidate · `1.0.0` Chapter 1 release candidate after
device verdict. versionCode increments every distributed build, never
reused.

## What Neonyne needs to decide

1. Package id: DECIDED `com.eclipsia.game` (Neonyne "Sure", 2026-12-27).
2. Keystore: go / not yet (creation + Secure Vault password capture).
3. Splash: dark landscape (recommended), another candidate, or redo.
4. Subtitle on splash: keep "Ashes of the West" or chapter-neutral.
