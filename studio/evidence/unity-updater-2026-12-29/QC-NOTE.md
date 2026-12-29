# Independent QC — Unity Addressables updater proof — 2026-12-29

QC lane (not maker). No code fixed. Verdict: **proof PASS as a local proof; NOT shippable / NOT an end-to-end updater yet.**

## Rerun by QC (logs in /tmp, maker evidence untouched)
- PASS `proof_manifest.py` exit 0 (16/16 checks).
- PASS real jsonschema validation of example + `out/update-manifest.json`
  (only after stripping schema `$id`, which python-jsonschema rejects as
  `unknown url type: 'eclipsia/eclipsia/update-manifest.schema.json'` — schema bug, cosmetic).
- PASS hashes recomputed independently: staged catalog sha256
  `9eae40c6…15e8a` (800 B) = manifest = example = ServerData/StandaloneLinux64 catalog;
  `catalogHashValue a0e2fc01…` = `catalog_0.1.0.hash` contents; SHA256SUMS.txt contents
  verified line-by-line (proof_manifest.py only checks the file exists).
- PASS Unity batchmode rerun `UpdaterProofTests.RunBatch`: exit 0, 15/15, 0 `error CS`
  (also proves compile). PASS manifest-gen rerun to /tmp: exit 0,
  `ECLIPSIA_UPDATE_MANIFEST_OK contentSeq=1 files=1 totalBytes=800`, output identical to
  maker `out/` except `generatedUtc`; `NO remote group … entries=0` warning reproduced.
- PASS settings: `m_DisableCatalogUpdateOnStart: 1`, `m_BuildRemoteCatalog: 1`,
  Remote.LoadPath + RemoteCatalogLoadPath both resolve to
  `https://github.com/iNeonyne/Eclipsia/releases/download/unity-updates/`;
  only group is Default Local Group, local paths, `m_SerializeEntries: []`.
- PASS no publish artifacts locally: 0 .apk/.aab under `unity/` + evidence,
  no upload/BuildPlayer calls in updater code, `unity/` + evidence untracked in git.
  Remote GitHub state NOT checked (no network contact by QC either).

## Logic audit
- Rollback gate: PASS in pure logic (older seq blocked unless `allowed` and
  `previousContentSeq == contentSeq`; mismatch blocked; tested).
- Consent: PASS for bundles (DownloadDependencies only via ConfirmDownload from
  AwaitingConsent; decline keeps lastGood). Catalog is applied BEFORE consent
  (maker-disclosed) — declining leaves new/old catalog active with lastGood unchanged.
- Offline: PASS non-blocking states (reachability pre-check, connection error →
  Offline, 404 → Error, 15 s timeout). BUT every early-exit path (offline, 404,
  invalid, mandatory, downgrade) returns before `Addressables.InitializeAsync`,
  and nothing else in Assets initializes Addressables — "playing installed content"
  assumes an initializer that does not exist yet.
- Hash: builder hashing PASS; runtime enforcement FAIL/absent — runtime never reads
  catalog/bundle `sha256` or `url`, never compares `catalogHashValue` to the real
  .hash; `Validate` only checks hex64 shape (uppercase allowed, schema says lowercase),
  not size>=0 for catalog, totalBytes consistency, URL host, or appVersion.
  Integrity rests entirely on Addressables catalog hash/CRC + unsigned manifest.
- Mandatory: `mandatory` flag is dead — never read in runtime/decision, builder always
  writes false; a mandatory content update is still declinable. Only minAppVersionCode
  gates (MandatoryAppUpdate), and that gate is off if `currentAppVersionCode<=0`
  (serialized field, default 1, must be set per build — maker-disclosed).

## Additional flaws found by QC (beyond maker README)
1. Equal-seq catalog drift bypasses ordering: decision UpToDate still checks catalog,
   and a changed catalog at the same contentSeq is applied + promoted. Same-seq
   republish = silent content swap. Conversely Update/Rollback with unchanged catalog
   hash ends UpToDate without promoting/demoting lastGood (stuck, repeats each launch).
2. Versioned rollback via `LoadContentCatalogAsync(previousCatalogUrl)` adds a second
   catalog locator; old catalog is never removed (`ClearResourceLocators` absent), so
   duplicate keys may still resolve to the newer catalog. URL is not validated to the
   channel host — unsigned manifest can point the client at any catalog URL.
3. JsonUtility defaults hole: missing `schemaVersion`/`channel`/`packageId` in JSON
   keep field-initializer values (1 / unity-updates / com.studio.eclipsia) and pass
   Validate; extra fields ignored (schema says additionalProperties:false).
   proof_manifest.py is a spot-checker, not a schema validator.
4. Decline does not clear pending: BeginPending is saved before consent, so a decline
   leaves pendingContentSeq set until next launch aborts it as "interrupted".
   Re-check while AwaitingConsent is also allowed (_busy=false in that state).
5. Empty/unknown download labels → GetDownloadSizeAsync ≈ 0 → auto-promote to Ready
   without downloading anything (current state: label `default`, 0 entries).
6. Cancel releases the download handle while the coroutine polls it; behaviour of
   IsDone/GetDownloadStatus on a released handle is untested — risk of stuck
   Downloading state with pending not aborted. NOT RUN.
7. State file is non-atomic, no checksum/backup: corruption resets lastGood to
   hardcoded 1, which would accept a seq-3 manifest as an "update" from seq 5
   (downgrade). Builder also: validates packageId against itself, can emit an
   inconsistent rollback manifest (previous != contentSeq), flattens bundle
   filenames (collision/overwrite), no mandatory arg.
8. Updater not in ProofTown.unity (only ProofBuilder adds it on rebuild — verified
   by grep); no remote group/entries; Android ServerData does not exist
   (manifest built from StandaloneLinux64). Runtime/player/device/network: NOT RUN.

## Blockers to real use (in order)
Remote group + real entries + Android content build; in-scene updater + Addressables
init ownership on all paths; signed manifest (or accept GitHub-asset trust) + runtime
hash/URL enforcement; mandatory semantics decided; rollback catalog replacement
proven in play mode vs local HTTP; then approved publish + device test.
