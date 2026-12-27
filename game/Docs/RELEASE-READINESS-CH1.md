# Eclipsia Chapter 1 — Release Readiness Checklist

Prepared 2026-12-26 by RELEASE team (prep only). **No publish / APK
send without Neonyne's explicit go per channel+version.** GitHub
hourly auto-upload is **stopped** (2026-12-26 instruction) — no push
was made for this refresh; any future sync is backup only, not a
release, and needs gitleaks first.

## Verified state (2026-12-26 ~13:40 Asia/Damascus)

| Item | State |
|---|---|
| Unity | 6000.3.31f1, Personal licence assigned, CLI signed in |
| Package id | `com.eclipsia.game` (override on) — needs Neonyne confirm before any store/public release; changing later breaks updates |
| Version | bundleVersion 0.1.0, AndroidBundleVersionCode 1 |
| SDK | minSdk 26, targetSdk 36 |
| Arch / backend | ARM64 only (`AndroidTargetArchitectures: 2`); proof APK contains `libil2cpp.so` arm64 — IL2CPP effective, though `scriptingBackend: {}` (implicit default; pin explicitly before release) |
| Signing | **No custom keystore** (`androidUseCustomKeystore: 0`, keystore/alias empty, no `.keystore`/`.jks` in project). Builds use Unity debug key — fine for local/POCO test, **not shippable/updatable as a release**. Release keystore creation + backup is a Neonyne-gated decision (password via Secure Vault, never chat/repo) |
| Scenes in build | Only `Assets/Scenes/GreyboxGate1A.unity` enabled |
| Icons | Android icon slots present but textures empty — default icon would ship |
| Custom AndroidManifest | None; no `.aar` in Assets. DebugConsole AAR comes via UPM package (dev-only, see below) |
| Last APK | `Builds/ticketc-proof/Eclipsia-0.1.0-ticketc-proof.apk` 26 MB, 2026-12-26 07:39 — **stale**, predates today's integration; packaging proof only, not a release candidate |
| Secret audit | gitleaks 8.30.1, all clean (no leaks): `eclipsia-upload` 24.7 MB; project `Assets` 30.7 MB (files >2 MB skipped via `--max-target-megabytes 2` — full scan times out on binaries), `ProjectSettings`, `Packages`, `Docs`. `.gitignore` covers `*.apk/*.aab/*.keystore/*.unitypackage`, `AssetStorePackages/`, `Assets/ThirdParty/AssetStore/`, Library/Builds/Logs/UserSettings |
| GitHub sync | `~/workspace/eclipsia-upload` = staging clone of `iNeonyne/Eclipsia`, clean tree, HEAD `661a253` (2026-12-26 10:33 UTC) = origin/main at last check. Live project `~/workspace/Eclipsia` has **no .git** — sync is snapshot-copy into eclipsia-upload; ~414 files in `Assets`/`Docs` changed after 10:33 UTC (parallel teams), so GitHub is behind the live project until the next hourly/milestone snapshot (gitleaks first) |
| Third-party | EditorAttributes + In-game Debug Console imported via pinned GitHub UPM (see `../THIRD_PARTY.md`). Debug Console is dev-only: remove/disable package + never in shipped scene for release (verified: no DebugConsole reference in scenes/prefabs) |

## Asset Store downloads — BLOCKED (8 of 10)

In My Assets, not downloaded: Simple Outline Shader 2D, Timbeaux's
2D Fantasy SFX, Music For Your RPG, Free Epic Fantasy Music Pack,
Pixel Art Top Down – Basic (Cainos), Pixel UI Kit – Free, Dev Notes,
Sprite FX Free. No `.unitypackage` exists anywhere on disk;
`AssetStorePackages/` is empty, so `Tools/import-asset-store-packages.sh`
exits with its "download first" message.

Headless route attempted 2026-12-26: Unity CLI `assets` only
inspect/export/imports local files — no My Assets download. The
`assetlibrary` CLI plugin (Asset Store search/download via Unity
sign-in) exists but install **fails pending acceptance of the Asset
Store Terms/EULA (2024-12-04)** via `--accept-eula`. Accepting legal
terms is Neonyne's call — not done. Once accepted (or packages are
downloaded via Package Manager > My Assets in a GUI Editor), run the
import script; Cainos stays skipped (project-settings risk,
empty-project import first) and Simple Outline needs Built-in RP
compatibility check on 6000.3.31f1 before use.

## Gate checklist before any Chapter 1 release candidate

- [ ] Neonyne explicit go (publish/APK, per channel+version)
- [ ] Gate 1A passed + Chapter 1 scope frozen (parked/removed absent, not hidden)
- [ ] Package id `com.eclipsia.game` confirmed final
- [ ] Release keystore created, backed up, passwords in Secure Vault; `androidUseCustomKeystore` on; signing verified on the actual APK/AAB
- [ ] Version bump policy: bundleVersion + versionCode incremented from 0.1.0/1
- [ ] Scripting backend pinned IL2CPP explicitly; ARM64 (add ARMv7 only if device reach requires)
- [ ] App icon + splash set (currently empty)
- [ ] Debug Console package removed/disabled for release; EditorAttributes editor-only confirmed
- [ ] Asset Store imports (if any used) licence-checked, raw files gitignored, credits recorded in THIRD_PARTY
- [ ] Fresh packaging proof on frozen tree (throwaway build after any package/Gradle/signing change); record commit/dirty-state built from
- [ ] POCO X6 Pro device verdict: install, FPS/thermal, touch — emulator/headless is not a verdict
- [ ] gitleaks clean on exact tree being pushed/released; no store-bought raw files in public repo
- [ ] Changelog/release notes + Docs Space updated; GitHub snapshot synced
- [ ] Updater two-version test with measured download bytes (only if updater is in scope for the release)

## Refresh 2026-12-26 16:20 Asia/Damascus (prep only, no build/publish/push)

Verdict: **NOT release-ready.** Blockers below are in addition to the
gate checklist above; nothing here was built, published, sent or pushed.

### Verified now
- Settings unchanged: Unity 6000.3.31f1, `com.eclipsia.game`,
  bundleVersion 0.1.0 / versionCode 1, minSdk 26 / targetSdk 36,
  ARM64 (`AndroidTargetArchitectures: 2`), `scriptingBackend: {}`
  (IL2CPP implicit, not pinned), `androidUseCustomKeystore: 0`,
  Android icon textures empty (`m_BuildTargetIcons: []`, platform
  icon slots `m_Textures: []`), single enabled scene
  `Assets/Scenes/GreyboxGate1A.unity`.
- Latest build attempt `Builds/ch1-20261226-1442/` (14:42 local)
  produced **no APK** — log stops after project-path change
  (53 lines, licensing access-token error noted, entitlement still
  resolved). Only APK on disk remains the stale ticketc-proof
  (26,610,951 bytes, sha256
  `f40721df64020057c50ebc7d3eb8a281ec813ae19bb2aea13aee3b667f7ff3cd`),
  packaging proof only, predates current integration.
- Secret audit re-run: gitleaks 8.30.1 `--redact`, no leaks in
  `Assets` (32.4 MB scanned, `--max-target-megabytes 2`),
  `ProjectSettings`, `Packages`, `Docs` (2 PNGs >2 MB skipped).
  No `.keystore/.jks/.pem/.p12/.unitypackage/.aar/AndroidManifest.xml`
  under Assets/Packages/ProjectSettings; `AssetStorePackages/` empty.
- Privacy/permissions surface is clean by construction:
  UnityConnect, Analytics, Ads, Purchasing and cloud diagnostics all
  `m_Enabled: 0`; `ForceInternetPermission: 0`,
  `ForceSDCardPermission: 0`; no custom manifest; no URLs in game C#.
  Still needs a written privacy/data inventory before any public
  channel (none exists in project yet — no privacy/credits/changelog
  file found).
- GitHub staging `~/workspace/eclipsia-upload` is **dirty: 1006
  modified files**, HEAD still `661a253` (10:33 UTC). Live project
  has no `.git`. With hourly sync stopped, GitHub ≠ live tree; a
  release identity (frozen tree + checksum) cannot be claimed from
  the repo until a deliberate, gitleaks-first snapshot is authorised.

### Licence inventory (current tree)
| Item | Licence / state |
|---|---|
| Unity 6000.3.31f1 Personal + UPM packages (2D, Addressables 2.7.4, Cinemachine 3.1.5, Input System 1.20.0, UGUI, Test Framework + transitives in packages-lock) | Unity terms; pinned in manifest/lock |
| EditorAttributes (pinned git commit) | Unlicense; editor-only, keep out of player dependency |
| In-game Debug Console (pinned git commit) | MIT; **dev-only — must remove/disable for release** (no scene/prefab reference found) |
| Ink runtime vendored `Assets/ThirdParty/InkRuntime/` | MIT, `LICENSE.txt` present |
| Liberation Sans/Serif fonts | OFL, `LICENSE.txt` + FONT-README present; add to in-game credits |
| Ch1 audio (111 files) | Original synth, registry in `Assets/Audio/audio_registry.json`; candidate, not final |
| DOTween | Listed in Docs/THIRD_PARTY as approved/gitignored, but **absent** from Assets/Packages and unreferenced — confirm unused or record properly before release |
| 8 Asset Store free assets | In My Assets, not downloaded (EULA acceptance is Neonyne's call); not used, raw files must never enter public repo |

### Release blockers (ranked)
1. **Gate 1A not passed** (Greybox and Production): strictly-final =
   10 HD props only; Elyra incomplete (48/109, density gap), cast/
   enemies/boss/tiles/forms candidates, VFX all FAIL, UI/audio owe
   device proof (roadmap doc 06, CH1-NO-PLACEHOLDERS/AUDIO-AUDIT).
2. **No POCO verdict**: install, touch, 120 FPS/thermal soak unproven;
   headless/editor evidence does not substitute.
3. **No shippable signing**: debug key only; release keystore +
   backup + Secure Vault passwords is a Neonyne gate. Package id
   `com.eclipsia.game` unconfirmed-final.
4. **No fresh packaging proof on a frozen tree** (last attempt made
   no APK; tree still moving under parallel teams, staging dirty).
5. **Missing release artefacts**: app icon/splash, credits screen/
   file, privacy inventory, changelog/release notes, age-rating
   answers and store listing (parked until a channel is chosen;
   GitHub is the storefront until then, separate go per channel).
6. **Debug Console package still in manifest** — remove/disable and
   re-prove packaging after removal; pin IL2CPP explicitly.
7. **Updater**: none present in game code, so the two-version/
   measured-bytes test is N/A unless updater enters release scope.
8. Save-acceptance suite (fresh/overwrite/interrupted/missing/old
   schema/unknown IDs/corrupt — roadmap doc 06) must pass on the
   release candidate build, not only headless.

Next prep steps (no build/publish without go): freeze + inventory
placeholder/candidate list for the candidate build, draft credits/
privacy/changelog, decide icon, confirm package id + keystore plan,
then — only on Neonyne's go — packaging proof on the frozen tree and
POCO verdict run.
