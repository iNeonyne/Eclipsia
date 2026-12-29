# Unity Addressables updater proof — 2026-12-29

Maker lane. **Nothing published, uploaded, pushed, or APK-built.** Local proof only.
Unity 7000.0.0b2, Addressables 4.2.0 (pinned local tarball), package `com.studio.eclipsia`,
channel `https://github.com/iNeonyne/Eclipsia/releases/download/unity-updates/`
(already the Remote.LoadPath in AddressableAssetSettings; unchanged).

## What was built

| File | Role |
|---|---|
| `unity/EclipsiaProof/Assets/Eclipsia/Scripts/Updater/UpdateManifest.cs` | Pure manifest model + decision logic (update / up-to-date / authorised rollback / downgrade-blocked / mandatory-APK / invalid), SHA-256, byte formatting, two-phase installed-state promotion. No Addressables dependency. |
| `unity/EclipsiaProof/Assets/Eclipsia/Scripts/Updater/AddressablesUpdater.cs` | Runtime MonoBehaviour state machine (below) + proof OnGUI overlay + events for real UI. |
| `unity/EclipsiaProof/Assets/Eclipsia/Editor/Updater/UpdateManifestBuilder.cs` | Menu + batchmode helper: scans a ServerData build folder, hashes catalog/bundles (SHA-256), writes `update-manifest.json` + `SHA256SUMS.txt` + staged copies locally. **Never uploads.** Warns if no remote group exists. |
| `unity/EclipsiaProof/Assets/Eclipsia/Editor/Updater/UpdaterProofTests.cs` | EditMode proof tests for the pure logic (batchmode entry). |
| `update-manifest.schema.json` / `update-manifest.example.json` | Schema v1 + example using the real local catalog hash/size. |
| `proof_manifest.py` | Offline validator: schema constraints + recomputes staged file hashes. |
| `out/` | Generated local manifest + SHA256SUMS + staged catalog/.hash (contentSeq 1, 800 B, 0 bundles). NOT published. |

Also: `AddressableAssetSettings.m_DisableCatalogUpdateOnStart` set 0→1 (and ProofBuilder
now sets `DisableCatalogUpdateOnStartup=true` and adds an `AddressablesUpdater` GameObject
when it rebuilds the scene). Without this, Addressables auto-applies catalog updates on
init and bypasses the consent prompt.

## Runtime flow

1. Offline check (`internetReachability`) → `Offline`, installed content keeps playing.
2. GET `update-manifest.json` from the channel (15 s timeout). 404/connection errors →
   `Error`/`Offline`, never blocks play. Decision gate: channel/package match,
   `minAppVersionCode`, contentSeq ordering, rollback authorisation.
3. `Addressables.InitializeAsync` → `CheckForCatalogUpdates` (catalog `.hash` compare).
   Rollback with a versioned `previousCatalogUrl` instead uses `LoadContentCatalogAsync`.
4. Catalog update applied (`UpdateCatalogs`) — required before pricing — then
   `GetDownloadSizeAsync(labels)` and the updater **stops in `AwaitingConsent`** with the
   real size. No bundle bytes move until `ConfirmDownload()`; `DeclineDownload()` keeps
   playing installed content. Size 0 (cached/local) promotes immediately.
5. `DownloadDependenciesAsync(labels, MergeMode.Union)` with `GetDownloadStatus()`
   progress events. Success promotes pending contentSeq → lastGood (persisted in
   `persistentDataPath/eclipsia_update_state.json`); failure/cancel/interrupted-run
   aborts pending, leaving lastGood authoritative (local rollback).

Rollback model: a manifest older than installed is refused (`DowngradeBlocked`) unless
`rollback.allowed=true` **and** `rollback.previousContentSeq == manifest.contentSeq`.
Actual content rollback then needs either the old catalog republished at the baked URL,
or a versioned `previousCatalogUrl` the client loads explicitly.

## Evidence (honest PASS / FAIL / NOT RUN)

- **PASS** Unity batchmode compile: exit 0, 0 `error CS` (`compile.log`). Note: the Unity
  Personal licence had lapsed again mid-task (exit 198); re-activated via Unity CLI
  `--personal` (same as earlier 2026-12-29, no password/purchase), then compile passed.
- **PASS** EditMode proof tests 15/15 (`proof-test.log`): update/up-to-date/downgrade-blocked/
  authorised-rollback/rollback-target-mismatch/min-app gate/wrong-package/bad-hash,
  JSON round-trip + garbage/empty rejection, SHA-256 vector, byte formatting,
  promote/abort state.
- **PASS** Manifest generation (`manifest-gen.log`): `ECLIPSIA_UPDATE_MANIFEST_OK
  contentSeq=1 files=1 totalBytes=800`, from `ServerData/StandaloneLinux64` (no Android
  ServerData build exists yet).
- **PASS** `proof_manifest.py` exit 0: example + generated manifest valid, staged catalog
  hash/size recompute matches.
- **NOT RUN** Any network download, catalog update, consent UI on device/player, APK build,
  publishing to `unity-updates`. The channel was not contacted.
- **NOT RUN** Independent QC (maker lane; makers never self-QC).

## Flaws / blockers (read before shipping)

1. **No remote group, no entries.** The only group is `Default Local Group` (local paths,
   0 entries). Builder logs this loudly. Until a group uses Remote.BuildPath/Remote.LoadPath
   and holds real content, the updater can update a catalog but will never download a bundle;
   download size will be 0. This is the main missing piece, not code.
2. **Manifest is unsigned** (`signature: ""` reserved). Anyone able to replace release assets
   can forge ordering/rollback. Addressables bundle CRC/hash still protects bundle integrity,
   but production should sign the manifest (e.g. Ed25519) and verify before trusting it.
   GitHub Releases is also a mutable, rate-limited host with redirecting download URLs —
   fine for phone testing, not a production CDN.
3. **Catalog is applied before consent** (small, but a state change). Unavoidable with
   Addressables: `GetDownloadSizeAsync` needs the new catalog. Declining leaves the new
   catalog active with old bundles cached; content must tolerate that, or gate asset loads
   on `State == Ready/UpToDate`.
4. **Updater not in the shipped scene yet.** `ProofTown.unity` was not rebuilt; ProofBuilder
   adds the component next time it runs. Runtime behaviour in a player is therefore NOT RUN.
5. **`currentAppVersionCode` is a serialized field** (default 1) because Android versionCode
   isn't exposed by `Application.*`; must be set per build or the min-app gate is wrong.
   0 disables the gate with a warning.
6. **Cancel is best-effort**: releasing the download handle may not stop in-flight web
   requests immediately; pending state is still aborted correctly.
7. **Download labels** default to `["default"]`; real content needs deliberate labels
   (e.g. per-chapter) so size/consent is per-pack, and `addressables_content_state.bin`
   must be preserved per player build for content-update builds (already noted in
   `addressables_catalog.txt`).
8. Catalog file is `catalog_0.1.0.bin` (tied to bundleVersion): a new APK version means a
   new catalog filename, so old/new app versions need separate channel assets or a
   per-version channel — decide before first publish.

## Next steps (need approval where noted)

1. Add a remote Addressables group + put one real test asset in it; build content for Android.
2. Rebuild ProofTown via ProofBuilder so the updater is in-scene; play-mode test against a
   local HTTP server first (no publish).
3. Only with explicit approval: publish `out/` files to the `unity-updates` release and test
   on the POCO X6 Pro (update, decline, offline, rollback manifest).
