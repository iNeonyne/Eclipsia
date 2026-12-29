---
name: android-sdk-adb-jdk
description: Use the local Android SDK, adb, and JDK 17 for Eclipsia Android export, APK inspection/signing checks, device install, logcat, screenshots, and POCO proof. Use for sdkmanager, aapt2, apksigner, keytool, adb devices/install/logcat/screencap, or export failures involving Java, SDK paths, licences, or /tmp space.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: toolchain
  domain: android-export-device
---

# Android SDK / adb / JDK 17 (Eclipsia local toolchain)

Docs-only skill. No bundled scripts. Tool truth: `~/workspace/tools/ENV.md`
(re-read it if versions below may have drifted; verify with `--version`).

## Installed versions and paths (ENV.md, verified 2026-12-29/30)

| Tool | Version | Path |
|---|---|---|
| Temurin JDK | 17.0.21.1+2 | `~/workspace/tools/jdk-17/` (`bin/java`, `bin/keytool`) |
| Android SDK cmdline-tools | 22.0 (15859902) | `~/workspace/tools/android-sdk/cmdline-tools/latest/` |
| platform-tools / adb | 37.0.4 (adb 1.0.41) | `~/workspace/tools/android-sdk/platform-tools/` |
| Platforms | android-34 rev 3, android-36 rev 2 | `~/workspace/tools/android-sdk/platforms/` |
| build-tools | 34.0.0 and 36.1.0 | `~/workspace/tools/android-sdk/build-tools/` (`aapt2`, `apksigner` 0.9) |
| Blazium export templates | 0.9.149.release | `~/.local/share/blazium/export_templates/0.9.149.release/` |

```sh
export PATH="$HOME/workspace/tools/bin:$HOME/workspace/tools/android-sdk/platform-tools:$HOME/workspace/tools/android-sdk/cmdline-tools/latest/bin:$PATH"
export JAVA_HOME="$HOME/workspace/tools/jdk-17"
export ANDROID_SDK_ROOT="$HOME/workspace/tools/android-sdk"
export ANDROID_HOME="$HOME/workspace/tools/android-sdk"
java -version; adb version; sdkmanager --list_installed
```

## Rules that bite

1. **JDK 17, not newer.** cmdline-tools 22.0 pairs with JDK 17 / Godot 4.x;
   the 24.0 sdkmanager is a proxy-less shim that fails on this VM. Do not
   "upgrade" Java or cmdline-tools to fix an export without a recorded test.
2. **Blazium editor settings already point here:**
   `export/android/java_sdk_path` = `~/workspace/tools/jdk-17`,
   `export/android/android_sdk_path` = `~/workspace/tools/android-sdk`,
   debug keystore `~/workspace/tools/blazium/keystores/debug.keystore`.
   Check these before reinstalling anything.
3. **/tmp export gotcha (critical):** Godot/Blazium writes the temp unaligned
   APK to `/tmp` (TMPDIR ignored) and apksigner copies via `java.io.tmpdir`;
   `/tmp` is a 512M tmpfs. Keep >~400M free in `/tmp` and export with:
   `JAVA_TOOL_OPTIONS=-Djava.io.tmpdir=$HOME/workspace/tools/tmp-export`
   Symptoms otherwise: `fseeko get_length` errors, "Could not unzip temporary
   unaligned APK", apksigner "No space left on device". Check `df -h /tmp`
   first on any export failure.
4. **Licences / sdkmanager networking:** Java TCP is blocked on this VM, so
   sdkmanager cannot fetch the remote manifest; packages were curl-fetched
   from dl.google.com (SHA-verified) and licence hashes written offline under
   `android-sdk/licenses/`. `sdkmanager --list_installed` works; remote
   `--licenses`/install will fail until Java networking is allowed. Do not
   retry-loop it; report BLOCKED with that reason.
5. **targetSdk 36:** Blazium 0.9.149 export requires platform android-36 +
   build-tools 36.1.0 (installed). android-34/34.0.0 remain for older presets.

## adb workflow (device proof)

```sh
adb devices -l                       # POCO X6 Pro 5G must show as 'device', not unauthorized/offline
adb install -r <apk>                 # -r reinstall keeping data; add -d only to allow downgrade
adb shell am start -n <package>/<activity>
adb logcat -c && adb logcat --pid=$(adb shell pidof -s <package>)   # scoped logs, not a firehose
adb exec-out screencap -p > shot.png # binary-safe screenshot
adb shell dumpsys package <package> | grep -E 'version|firstInstall|lastUpdate'
adb shell getprop ro.product.model; adb shell getprop ro.build.version.sdk
adb uninstall <package>              # destructive to app data: only when the task says so
```

- Multiple devices: pin `-s <serial>` on every command; never guess.
- `unauthorized` = user must accept the RSA prompt on the phone; report and
  wait, do not restart-loop adb.
- Install success ≠ proof: launch, screenshot at game size, check logcat for
  crashes, and report FPS/touch/thermal only if actually measured.
  Device/FPS/touch proof for Eclipsia is still NOT RUN until done on the POCO.

## APK inspection / signing checks

```sh
~/workspace/tools/android-sdk/build-tools/36.1.0/aapt2 dump badging <apk> | head
JAVA_HOME=~/workspace/tools/jdk-17 ~/workspace/tools/android-sdk/build-tools/36.1.0/apksigner verify --verbose --print-certs <apk>
keytool -list -v -keystore <keystore>   # needs JAVA_HOME/PATH above; never print passwords
```

Record package, versionCode/Name, min/target SDK, signer cert fingerprint,
APK size and SHA-256 for every build handed over.

## Eclipsia overrides

- Chapter 1 first; Android only, POCO X6 Pro 5G (12 GB) class first without
  using it all. No Play/IAP/ads route; GitHub-only small updates.
- **No APK publish/send/release without explicit approval for that release;**
  no force-push. Debug-signed preview ≠ release.
- Signing-key/keystore changes are a user gate: back up and verify before
  first real build; a lost key breaks updates forever.
- Honest PASS / FAIL / NOT RUN. An export that produced a file is not device
  proof; a screenshot is not FPS/touch proof.
- Related skills: `blazium-export` (presets/templates), `mobile-development`,
  `input-handling` (touch), `blazium-performance`. This skill owns only the
  SDK/adb/JDK layer beneath them.
