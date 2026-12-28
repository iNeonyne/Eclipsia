# APK cycle-3 — config fix + local debug export proof

Date: 2026-12-28. Repo HEAD 123a049 (cycle-2 changes uncommitted; not touched).
Local debug APK built for proof only — NOT sent/published. No git add/commit/push.
No repo config files changed: `game/export_presets.cfg` needed no fix.

## Verdicts

| Check | Result |
|---|---|
| build-tools 36.1.0 install (offline, SHA1-verified) | PASS |
| platforms/android-36 install (offline, SHA1-verified) | PASS |
| SDK licences dir (standard hash files) | PASS (offline method, see below) |
| Headless Android debug export (Blazium 0.9.149) | PASS (attempt 5, EXIT=0) |
| APK read-back: aapt2 badging | PASS |
| APK read-back: apksigner verify | PASS (v2+v3, debug cert) |
| APK read-back: zipalign -c 4 | PASS |
| Device install / on-device run | NOT RUN (no device; adb daemon blocked) |
| Release/signing with release keystore | NOT RUN (debug only) |

## APK produced

- `Eclipsia-debug.apk` in this directory (untracked, do not commit; + `.idsig` v4 sidecar)
- Size: 259,981,166 bytes (248 MiB), 3,600 zip entries
- SHA-256: `ec9b48f11acc0b36cc9c2f04462619ad19d43f2a61fdad2f7bba40658c0e6527`
- Package `com.eclipsia.game`, versionCode 1, versionName 0.1.0, label Eclipsia
- minSdk 24, targetSdk 36, compileSdk 36, arm64-v8a only (per preset)
- Signer: CN=Android Debug (existing debug keystore from editor settings)
- aapt2 warning: `mipmap/themed_icon` references missing `res/mipmap-anydpi-v26/themed_icon.xml`
  (preset has no adaptive monochrome icon) — cosmetic, export still verifies.

## What was installed (outside repo, ~/workspace/tools)

Java TCP is blocked, so sdkmanager cannot fetch; same method as the previous
installer: official archives via curl from dl.google.com, SHA1 checked against
Google's `repository2-1.xml`, laid out as sdkmanager would.

1. `curl -fL -o ~/workspace/tools/downloads/build-tools_r36.1_linux.zip https://dl.google.com/android/repository/build-tools_r36.1_linux.zip`
   - 64,195,204 bytes, SHA1 `936a0d6bd5ae3e2118a7567dddbc95ff67ed46e9` = manifest checksum, verified OK
   - unzipped, inner `android-16/` copied to `android-sdk/build-tools/36.1.0/`,
     `source.properties` written (`Pkg.Revision=36.1.0`), binaries chmod +x
   - verified: `aapt2 version` → 2.20-14042983; `apksigner version` → 0.9 (needs JAVA_HOME + JDK bin on PATH)
2. Export attempt 1 then failed: `Unable to find Android SDK package 'platforms/android-36'`
   - `curl -fsSL -o ~/workspace/tools/downloads/platform-36_r02.zip https://dl.google.com/android/repository/platform-36_r02.zip`
   - SHA1 `2c1a80dd4d9f7d0e6dd336ec603d9b5c55a6f576` = manifest checksum, verified OK
   - inner `android-36/` copied to `android-sdk/platforms/android-36/` (ships its own source.properties, ApiLevel 36 rev 2)
3. Licences: created `android-sdk/licenses/` with the standard published hash
   files (the accepted offline equivalent of accepting via `sdkmanager --licenses`):
   `android-sdk-license` (8933bad1…, d56f5187…, 24333f8a…),
   `android-sdk-preview-license` (84831b94…), `android-googletv-license` (601085b9…),
   `android-sdk-arm-dbt-license` (d975f751…), `google-gdk-license` (33b6a2b6…),
   `mips-android-sysimage-license` (859f3176…). Once Java networking works, re-run
   `sdkmanager --licenses` to replace these with first-party acceptance.
4. `~/workspace/tools/ENV.md` appended with the above + the /tmp gotcha.

## Export attempts (full log: export.log; verbose: export-verbose.log)

Env for all: `JAVA_HOME=~/workspace/tools/jdk-17`, `ANDROID_SDK_ROOT=~/workspace/tools/android-sdk`,
JDK bin + platform-tools on PATH. Command:
`timeout 1800 ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 --headless --path ~/workspace/Eclipsia/game --export-debug Android <this dir>/Eclipsia-debug.apk`

1. FAIL — missing `platforms/android-36` (fixed by install 2 above).
2. FAIL — packed, then `Could not unzip temporary unaligned APK`; 1,819
   `fseeko get_length` errors starting after ~465 files / ~99 MB written.
   Root cause: Blazium writes the temp unaligned APK to `/tmp` (512M tmpfs,
   only 127M free — my own SDK extracts were 285M of it; TMPDIR is ignored).
3. FAIL — same (TMPDIR alone does not move Godot's temp file).
   Diagnostic: `--export-pack Android Eclipsia.pck` PASS (220M PCK, 0 fseeko;
   log export-pack.log; PCK deleted after, intermediate only).
4. FAIL at signing — after freeing my /tmp extracts (411M free) the APK aligned,
   then apksigner died `java.io.IOException: No space left on device`
   (its temp copy also defaults to /tmp; 248M APK + copy > free space).
5. PASS — added `JAVA_TOOL_OPTIONS=-Djava.io.tmpdir=~/workspace/tools/tmp-export`
   (and TMPDIR same): `Signed`, `Verifying APK...`, EXIT=0, ~49 s.

For future exports: keep >~400M free in /tmp AND set JAVA_TOOL_OPTIONS as above.

## Read-back (readback.log, exact commands inside)

- `build-tools/36.1.0/aapt2 dump badging` → package/version/SDKs above (+ themed_icon warning)
- `build-tools/36.1.0/apksigner verify --verbose --print-certs` → Verifies, v2+v3 true, 1 signer, EXIT=0
- `build-tools/36.1.0/zipalign -c 4` → EXIT=0

## Files changed

- Repo: none tracked. New untracked: this evidence dir only (from this lane).
  Untracked `.import` sidecars: 63 before, 63 after (none added/staged/deleted by this lane).
- Outside repo: `~/workspace/tools/android-sdk/build-tools/36.1.0/`,
  `~/workspace/tools/android-sdk/platforms/android-36/`,
  `~/workspace/tools/android-sdk/licenses/*` (6 files),
  `~/workspace/tools/downloads/{build-tools_r36.1_linux.zip,platform-36_r02.zip}`,
  `~/workspace/tools/ENV.md` (appended section), `~/workspace/tools/tmp-export/` (scratch).
- Not touched: workflows/, .github/, tools/studio/, assets, export_presets.cfg.
