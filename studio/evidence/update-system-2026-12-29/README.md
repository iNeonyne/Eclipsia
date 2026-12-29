# Update system — base APK + PCK patch packs (2026-12-29)

User approved 2026-12-29: build updater, put APK on GitHub.
Chapter 1 NOT READY, Gate 1A 0/18. Candidate/debug only.

## How it works
- Base APK installed once. `Updater` autoload
  (`game/scripts/update/updater.gd`) mounts any downloaded patch
  from `user://updates/` before the main scene loads
  (`load_resource_pack(path, true)`), so patched files override base.
- After boot (never in editor/tests) it fetches
  `https://github.com/iNeonyne/Eclipsia/releases/download/updates/update_manifest.json`,
  and if `patch_version` is newer for this `base_version`, prompts,
  downloads only the delta pack, verifies size + SHA-256, installs
  to `user://updates/`, prunes old packs, prompts restart
  (`OS.set_restart_on_exit`; manual reopen also applies).
- Build: `game/tools/build_update.sh [apk|base-pack|patch <N>]`,
  manifest via `game/tools/build_update_manifest.py`.
- Android preset now grants INTERNET + ACCESS_NETWORK_STATE
  (verified in APK manifest via aapt).

## Proof (maker; independent QC separate)
- Updater test PASS 4 tests / 18 asserts (`updater-test.log`):
  valid manifest, wrong-base/garbage/traversal/http refused,
  newer-only, hash+size verify.
- Import exit 0. Headless boot with patch_v1 installed:
  `Updater: mounted patch v1 (patch_v1.pck)`, exit 0
  (`mount-test.log`); test state cleaned after.
- Sizes: debug APK 162 MB, full base pack 130 MB,
  no-change delta patch_v1 287 KB (delta needs preset `patches=`
  set to baseline; build script does it temporarily and restores).
- Gitleaks on new updater files: no leaks.

## GitHub upload plan
- No source/asset push needed for Release assets; tag points at
  remote main, APK built from local tree (1773 dirty files incl.
  workflow file, excluded from any push — token lacks workflow
  scope). Release notes must state source/tag mismatch honestly.
- `v0.1.0-ch1-preview.1` prerelease: APK + SHA256SUMS.txt.
- `updates` prerelease (fixed tag the game polls):
  patch_v1.pck + update_manifest.json.
- Repo is PUBLIC: published prerelease assets are downloadable by
  anyone. User approved putting APK on GitHub 2026-12-29.

## Honest limits / NOT RUN
- Device install, in-game download from GitHub, restart-on-Android,
  FPS/touch/playtest: NOT RUN.
- Patch cannot change engine/native/permissions/updater boot code;
  those need a new APK. Debug-signed APK (not Play/release signed).
- First patch_v1 is a no-change delta proving the channel; real
  content patches start at v2 against the same base baseline.
  Keep `build/update/base_v0.1.0.pck` as the delta baseline.

## Independent QC + fix + upload (2026-12-29)
- Independent QC: all maker claims PASS, 1 blocker — boot mount
  did not verify hash/base_version. Fixed (base_version gate,
  hash+size re-verify every boot, filename validation, editor
  mount gate, HTTP timeouts/re-entrancy), rebuilt everything,
  test 4/18 PASS again, mount PASS again.
- Final sizes/hashes: APK 169,433,645 B sha256 c3a5aab9…,
  patch_v1 276,324 B sha256 974406b2…, manifest sha256 80733ac2…
  (full values in build/update/SHA256SUMS.txt).
- Uploaded (user approved APK on GitHub; no source/asset push,
  no force-push, workflow file untouched):
  - https://github.com/iNeonyne/Eclipsia/releases/tag/v0.1.0-ch1-preview.1
    (APK + SHA256SUMS.txt, prerelease)
  - https://github.com/iNeonyne/Eclipsia/releases/tag/updates
    (patch_v1.pck + update_manifest.json, prerelease)
  - Manifest URL verified live via curl after upload.
- Source changes remain uncommitted in the dirty local tree;
  committing/pushing source (excluding workflow file) still owed
  so repo matches the APK.
