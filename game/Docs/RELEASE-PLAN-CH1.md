# Eclipsia Chapter 1 — release plan (prep only, 2026-12-26)

Companion to `RELEASE-READINESS-CH1.md` (verified state + blockers) and
`ASSET-STATUS-LEDGER-CH1.md`. **Nothing here was built, signed, published,
sent or pushed.** Publish/APK/spend/delete/canon = Neonyne gates, per
channel + version. GitHub hourly upload is stopped; no push made.

## 1. Package identity (needs Neonyne confirm)
- Current: `com.eclipsia.game`, company/product `Eclipsia`,
  bundleVersion `0.1.0`, versionCode `1`, minSdk 26 / targetSdk 36,
  ARM64, IL2CPP implicit (`scriptingBackend: {}` — pin explicitly).
- Confirm `com.eclipsia.game` as final **before** any public/store
  release: package id is permanent identity; changing it later breaks
  updates/installs-over. Alternatives only if Neonyne owns a domain to
  reverse (e.g. `com.<domain>.eclipsia`) — decision, not agent default.
- Version policy draft: `0.1.x` = Gate 1A greybox/proof builds (local
  only); `0.2.0` = first Gate 1A-Production candidate; `1.0.0` =
  Chapter 1 release candidate after POCO verdict. versionCode increments
  every distributed build, never reused; filename carries version.

## 2. Signing / keystore plan (prepare only — no secrets created)
- Today: `androidUseCustomKeystore: 0`, debug key only. Debug-signed
  builds cannot be updated by a release-signed build (uninstall first)
  and must never be presented as release.
- On Neonyne's go (one ticket, frozen tree): generate ONE release
  keystore (RSA 2048+, validity ≥25 years, alias e.g. `eclipsia-release`)
  via Unity Player Settings / keytool; passwords entered by Neonyne on
  the Secure Vault capture page — never chat, repo, logs or docs.
- Storage: keystore file + passwords in Secure Vault; second encrypted
  backup outside the repo (Neonyne-chosen location). `.gitignore`
  already covers `*.keystore/*.jks` (verify `*.jks` added at that ticket).
  Losing the keystore = losing update identity for that package id
  (outside Play App Signing), so backup proof is part of the ticket.
- Verify on the actual artefact: `apksigner verify --print-certs`,
  record cert SHA-256 fingerprint (public, safe to log) in release notes.
- If Play is ever chosen (separate go + spend gate): enrol Play App
  Signing, upload key ≠ app signing key; AAB required. Parked until then.

## 3. Dev debug console — remove-or-gate plan
- `com.yasirkula.ingamedebugconsole` (MIT, pinned git) is dev-only and
  still in `Packages/manifest.json`; no scene/prefab reference found, but
  its Android AAR/manifest still merges into any build.
- Release route (preferred): remove the package from the manifest for
  the release branch/freeze, re-resolve, fresh packaging proof after
  removal (package change = re-prove, per unity_android_game_builds).
- Gate route (only if playtest builds need it): keep solely behind a
  `DEVELOPMENT_BUILD`/custom scripting define + editor-only assembly
  reference, with a validator FAIL if the define/package is present in a
  release profile. Simpler removal wins unless a ticket proves need.
- EditorAttributes (Unlicense) stays editor-only; verify no runtime
  dependency before release. No custom AndroidManifest exists today;
  permissions surface is clean (no internet/SD forced, analytics/ads/
  purchasing off) — keep it that way; any new permission = release note.

## 4. Licence map for the public repo (`iNeonyne/Eclipsia`)
| Item | Licence | Public repo rule |
|---|---|---|
| Own code/art/audio/docs | Neonyne's (no OSS licence chosen — decision owed if reuse terms matter) | In repo |
| Unity 6000.3.31f1 Personal + UPM (2D, Addressables, Cinemachine, Input, UGUI, Test Framework) | Unity terms | Manifest/lock in repo; no Unity binaries/licence files |
| EditorAttributes (pinned git) | Unlicense | Referenced by URL+commit, not vendored |
| In-game Debug Console (pinned git) | MIT | Referenced; removed for release (above) |
| Ink runtime vendored | MIT, LICENSE.txt present | In repo with licence |
| Liberation Sans/Serif | OFL, licence present | In repo; add in-game credits |
| DOTween | Asset Store EULA (approved exception) | **Absent from tree today**; if ever imported: raw files gitignored, never redistributed; fresh clone re-obtains via account |
| 8–10 free Asset Store assets (My Assets, not downloaded) | Standard Asset Store EULA (+ per-listing extras, e.g. music pack no-AI-training) | Raw `.unitypackage`/files gitignored (`AssetStorePackages/`, `Assets/ThirdParty/AssetStore/`); embedded-in-build only; credits recorded before use. EULA acceptance = Neonyne call, not done |
| CC0/third-party art | Per-item | Only if theme-fit + recoloured/reworked, licence recorded in THIRD_PARTY |
Rule: secret/licence scan (gitleaks, values never printed) on the exact
tree before any push/release; store-bought raw files never enter repo.

## 5. Changelog draft (unreleased — do not publish as-is)
```
## [Unreleased] — Chapter 1 in production (Gate 1A not passed)
- Linear story with branches (gdd §29): authored spine crater →
  sanctuary/Dawnbrand → resonance gate → Remnant → Briarford; branches
  loop back, never skip beats. Not open world.
- Elyra C Battlefield Wanderer (hood off) identity; pure-2D 256 PPU
  production art; white crystal shards as separate layer.
- Tiled-authored West map (128×128 iso) generating level data.
- Candidate sets: 141 city-world registry, 16 Production256, 18
  Ch1Next256 dressing, 111 audio clips (98 wired), UI/VFX candidates.
- Strictly-final: 10 HD props (independent QC). VFX/cast FAIL-final.
- No public build: signing, icon, POCO verdict and packaging proof on a
  frozen tree still owed. Last APK is a stale packaging proof only.
```

## 6. Release sequence (when Neonyne says go, in order)
1. Freeze tree + stamp (run_gate hash); placeholder inventory = 0 for
   1A-Production claim. 2. Confirm package id; create keystore (above).
3. Remove debug console; pin IL2CPP; set icon/splash; bump version.
4. Fresh packaging proof on frozen tree; record artefact size/sha256.
5. POCO verdict: install-over path, touch, 120 FPS after 15–20 min
   thermal soak, save-acceptance suite on the candidate build.
6. gitleaks + licence scan on exact tree; credits/privacy inventory.
7. Neonyne explicit go per channel+version → publish/send. Updater
   two-version/measured-bytes test only if updater enters scope.

## 7. Improver — top 3 measured proposals
1. **Ledger drift validator** (`Tools/validate_asset_ledger.py`, QA-owned):
   diff `asset-status-ledger-ch1.json` counts/status vs disk + registry;
   FAIL on drift or on a doc claiming final for a candidate family.
   Measured need: one reconciliation pass found 3 discrepancies
   (brief "141+16+12" vs 18 on disk; UI 113 cited vs 114 PNGs;
   Production256 16 vs 18 PNGs incl. Elyra sheets). Cost: one script.
2. **Colour-count gate in `asset_pipeline.py qc`** (art-owned): FAIL any
   new candidate >160 unique colours before integration. Measured:
   city-world props arrived at 28k–154k colours and blocked final;
   quantization to 159–160 cost MAE only 1.83–4.25/255 with alpha/dims
   identical 18/18 — cheap at intake, expensive as re-QC later.
3. **Release-profile preflight, no build** (`Tools/release_preflight.py`,
   release-owned): assert debug-console absent, icon slots non-empty,
   custom keystore on, IL2CPP pinned, versionCode > 1, package id
   confirmed flag. Measured today: fails 5/6 in seconds — the same
   blockers packaging would otherwise reveal after a full build cycle.
