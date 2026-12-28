# Playbook: Android toolchain — JDK 17 + SDK, Gradle AAB/APK for Eclipsia

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: Android toolchain — JDK 17 + SDK, Gradle AAB/APK for Eclipsia. Status (verified 2026-12-28): INSTALLED. JDK 17 (Temurin 17.0.21.1+2) + Android SDK/adb/build-tools 36.1.0 (+34.0.0)/platform android-36 (+android-34); licence-hash files present (offline equivalent); debug APK export PROVEN 2026-12-28, device/release NOT RUN. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: `../BOUNDARIES.md`.

⚠️ **Android truth (2026-12-28, `~/workspace/tools/ENV.md` update + disk + evidence):** build-tools **36.1.0** and platform **android-36** installed (official archives, SHA1-verified); `android-sdk/licenses/` holds the 6 standard published licence-hash files — the offline equivalent of `sdkmanager --licenses`, **not** first-party sdkmanager acceptance (Java TCP blocked; rerun once Java networking works). **Proven:** headless Blazium **debug APK export PASS** (attempt 5, EXIT=0; aapt2/apksigner/zipalign read-back PASS; repo-relative `studio/evidence/apk-cycle3/`). **NOT RUN:** device install/on-device run, release AAB/signing, Play upload. Publish/send/APK distribution still needs explicit Neonyne go. Export gotcha: keep >~400M free in /tmp; set `JAVA_TOOL_OPTIONS=-Djava.io.tmpdir=$HOME/workspace/tools/tmp-export`.

## Version / path / licence

| Item | Value |
|---|---|
| JDK | **Temurin 17.0.21.1+2** at `~/workspace/tools/jdk-17/` (`bin/java -version` verified 2026-12-27). No system Java. Licence: GPL-2.0 + Classpath Exception (OpenJDK). |
| Android SDK | `~/workspace/tools/android-sdk/` |
| Platforms | `platforms/android-36` rev 2 (SHA1-verified, required by Blazium targetSdk 36) + `platforms/android-34` (both verified present on disk 2026-12-28) |
| Build-Tools | `build-tools/36.1.0` (aapt2 2.20-14042983, SHA1-verified) + `build-tools/34.0.0` (both verified present on disk 2026-12-28) |
| Cmdline-tools | **22.0 (15859902)** at `cmdline-tools/latest/` (apkanalyzer, lint, sdkmanager, avdmanager, retrace) per `~/workspace/tools/ENV.md` |
| Platform-tools | `platform-tools/` adb 37.0.4, fastboot |
| Licence | Android SDK terms — 6 standard licence-hash files in `android-sdk/licenses/` (offline equivalent; first-party `sdkmanager --licenses` acceptance NOT proven, Java TCP block — rerun once Java networking is allowed) |

Blazium editor settings must point at exactly these: Java SDK Path =
`~/workspace/tools/jdk-17`, Android SDK Path = `~/workspace/tools/android-sdk`. JDK 17 is the Blazium/Godot-required
major — do not "upgrade" to 21+ or use a distro JDK.

```bash
export JAVA_HOME=$HOME/workspace/tools/jdk-17
export ANDROID_HOME=$HOME/workspace/tools/android-sdk
export PATH=$JAVA_HOME/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH
java -version; apkanalyzer --version; lint --version
```

## Eclipsia use

- Export debug APKs for POCO device proof (see `scrcpy-adb.md`) and,
  when ticketed + approved, release AABs via the Gradle build.
- Static proof on every artifact: package id, version, SDK levels,
  permissions, native libs/ABIs, signing cert, size breakdown,
  16 KB page alignment — before anyone installs or mirrors anything.

## When NOT to use

- Not to create/store a **release keystore** casually: keystore creation,
  passwords and custody are a Secure Vault gate (below). Debug keystore
  only for debug builds.
- Not to bump targetSdk/compileSdk, AGP or Gradle "because newer": engine
  template pins these; change only via a ticket that re-proves export.
- Not to install extra SDK components (NDK/CMake/emulator images) without a
  ticket — disk + licence surface. (No NDK is needed to *export*; Blazium
  templates ship prebuilt native libs. No NDK/CMake dirs are installed
  locally — build-tools 36.1.0/34.0.0 + platforms android-36/34.)
- Never mix Godot/Redot export templates with the Blazium editor, and
  never ship an APK from Blazium 0.9.83–0.9.142 (install-then-close bug;
  fixed in 0.9.149 — see APPS.md).

## Step workflow

1. **Pin check:** Blazium 0.9.149 editor + matching 0.9.149 templates;
   JDK/SDK paths above. Record versions in the build note.
2. **Android build template:** `--install-android-build-template` in-project
   before any Gradle/AAB build; reinstall after any engine change; delete
   stale `android/build` when templates change.
3. **Export** headless from Blazium (preset carries `com.eclipsia.game`):
   debug APK for device proof; release AAB only on an approved ticket.
4. **Inspect** the artifact with apkanalyzer/aapt2/apksigner/zipalign
   (commands below) — package, versions, ABIs, alignment, signature.
5. **Lint** the Gradle project (`android/build`) when the template is
   installed; triage errors, baseline only with a ticket.
6. **Hand off:** SHA-256 + inspection summary in the digest. Install/
   logcat/screencap via `scrcpy-adb.md` (adb installed; scrcpy NOT
   INSTALLED, mirroring NOT RUN). Publish/send = explicit Neonyne approval, always.

## Exact agent commands

```bash
# --- environment (every shell) ---
export JAVA_HOME=$HOME/workspace/tools/jdk-17
export ANDROID_HOME=$HOME/workspace/tools/android-sdk
BT=$ANDROID_HOME/build-tools/36.1.0
ADB=$HOME/workspace/tools/android-sdk/platform-tools/adb   # SDK platform-tools adb (installed)

# --- Blazium headless export (binary path per install record pin) ---
BLAZIUM=$HOME/workspace/tools/blazium/blazium   # verify exists; do not guess
# Gradle template install is an approved-ticket step ONLY (not needed
# for the proven non-Gradle debug export; creates game/android/build):
# $BLAZIUM --headless --path game --install-android-build-template
$BLAZIUM --headless --path game \
  --export-debug "Android" .qc/builds/eclipsia-debug.apk
# Release AAB (approved tickets only; preset must be Gradle + AAB):
# $BLAZIUM --headless --path game \
#   --export-release "Android" .qc/builds/eclipsia-release.aab

# --- Gradle direct: NOT PRESENT on disk 2026-12-28 ---
# No game/android/ template is installed in this checkout, so there is
# no gradlew to run. Only after an approved --install-android-build-template
# creates game/android/build/ do these become real (then re-verify paths):
#   (cd game/android/build && ./gradlew assembleDebug)
#   (cd game/android/build && ./gradlew bundleRelease)  # signing config required
#   (cd game/android/build && ./gradlew lint)

# --- artifact inspection (APK) ---
APK=.qc/builds/eclipsia-debug.apk
sha256sum $APK; ls -lh $APK
apkanalyzer manifest application-id $APK          # expect com.eclipsia.game
apkanalyzer manifest version-name $APK; apkanalyzer manifest version-code $APK
apkanalyzer manifest min-sdk $APK; apkanalyzer manifest target-sdk $APK
apkanalyzer manifest permissions $APK
apkanalyzer apk summary $APK
apkanalyzer apk file-size $APK; apkanalyzer apk download-size $APK
apkanalyzer files list $APK | grep -E '^lib/.*\.so$'   # native libs + ABIs
$BT/aapt2 dump badging $APK | head -20
$BT/apksigner verify --verbose --print-certs $APK
$BT/zipalign -c -v 4 $APK                          # zip alignment check

# --- 16 KB page size (mandatory for targetSdk 35+ on Play; Eclipsia has native .so) ---
# build-tools 36.1.0 is installed, so the check is runnable; it has NOT
# been run/recorded yet — run and record before any release claim:
# $BT/zipalign -c -P 16 -v 4 $APK
# ELF segment alignment per 64-bit lib (need llvm-objdump from NDK, or):
python3 - <<'PY'
import zipfile, struct, sys
apk = sys.argv[1] if len(sys.argv)>1 else "eclipsia-debug.apk"
# quick check via apkanalyzer alternative: list libs; full ELF check in ticket script
print([n for n in zipfile.ZipFile(apk).namelist() if n.startswith("lib/")])
PY
$ADB shell getconf PAGE_SIZE                       # device page size (4096/16384)

# --- AAB inspection (bundletool not installed — do not fetch without ticket) ---
apkanalyzer manifest application-id eclipsia-release.aab   # works on AAB too
unzip -l eclipsia-release.aab | grep -E 'base/lib/.*\.so$'
```

R8 note: R8 shrinking/obfuscation runs inside the Gradle build when the
release build type enables minify. For a GDScript game the Java/Kotlin
surface is thin (engine shell + plugins); enable R8 only via ticket, keep
`mapping.txt` with the build record, and re-prove launch on device —
R8 can strip classes the engine reaches reflectively. `retrace` (cmdline-
tools) de-obfuscates stack traces with that mapping file.

## 16 KB pages — what agents must know

- Android 15+ devices may use 16 KB memory pages; Play requires apps
  targeting API 35+ to support them on 64-bit (enforcement from
  2027-02-01 per current Android docs). Eclipsia ships native `.so`
  (engine), so this applies — it is **not** optional.
- Two alignments must hold: ELF `LOAD` segments 16 KB-aligned
  (`align 2**14` or more; NDK r28+ default, AGP 8.5.1+ packaging), and
  uncompressed `.so` zip-aligned (`zipalign -c -P 16 -v 4`).
- Agents verify on every release-candidate artifact and record result;
  if a `.so` is unaligned, the fix is upstream (Blazium template/AGP/NDK
  pin), never hand-patching binaries. POCO proof at 4 KB does not prove
  16 KB — mark 16 KB device run NOT RUN unless a 16 KB device/emulator
  image actually ran it.

## Keystore / Secure Vault gate

- Debug builds: standard debug keystore only
  (`~/workspace/tools/blazium/keystores/`). Fine for POCO proof, never distributable.
- Release keystore: **creating one, choosing its passwords, or using it
  requires explicit Neonyne approval**; passwords live in Secure Vault,
  never in chat, files, env, gradle.properties, or this repo. Agents
  reference the vault entry at signing time through the approved flow.
- Losing the upload key / Play signing mismatch bricks updates — custody
  is a Neonyne decision, recorded before first release build.
- `keytool` (in JDK) is the generator *when approved*:
  `keytool -genkeypair -v -keystore <vault-managed path> -alias eclipsia -keyalg RSA -keysize 2048 -validity 10000`
  — do not run this without the gate.

## Gotchas

- Wrong JDK major = Gradle/AGP failures that look like engine bugs. Check
  `java -version` first, every time.
- `android/build` is generated: hand edits vanish on template reinstall.
  Durable changes go in export preset / project settings / a ticketed patch
  step, never only in the generated tree.
- Export preset package id drift: assert `com.eclipsia.game` from the
  artifact (apkanalyzer), not from memory.
- AAB ≠ installable: device proof uses APK (or bundletool-generated APKs,
  not installed — ticket to adopt). Play upload needs AAB + release signing.
- Lint on the generated project flags engine-template issues agents don't
  own; report, don't baseline-silence without a ticket.
- First Gradle build downloads dependencies (network + cache in `~/.gradle`);
  offline reruns need `--offline` and a warm cache — plan for it.
- apksigner "v2/v3 scheme" warnings on debug builds are normal; a release
  artifact signed with the debug cert is a FAIL.

## QC checklist

- [ ] PASS/FAIL/NOT RUN — JDK 17.0.21.1+2 + SDK paths verified this session
- [ ] PASS/FAIL/NOT RUN — Blazium 0.9.149 editor/templates match (not 0.9.83–142)
- [ ] PASS/FAIL/NOT RUN — artifact SHA-256 recorded; package = `com.eclipsia.game`
- [ ] PASS/FAIL/NOT RUN — versionName/Code, min/target SDK as intended
- [ ] PASS/FAIL/NOT RUN — ABIs present (arm64-v8a required; note others)
- [ ] PASS/FAIL/NOT RUN — apksigner verify passes; cert is debug (debug) / release (release)
- [ ] PASS/FAIL/NOT RUN — zipalign `-c 4` check (PASS on debug APK 2026-12-28); 16 KB `-c -P 16 4` = NOT RUN yet (runnable with build-tools 36.1.0, not yet recorded)
- [ ] PASS/FAIL/NOT RUN — ELF 16 KB alignment of 64-bit `.so` verified or NOT RUN stated
- [ ] PASS/FAIL/NOT RUN — lint run / triaged (or NOT RUN with reason)
- [ ] PASS/FAIL/NOT RUN — no keystore/password material in repo, logs or chat

## Verdict

**Verdict (2026-12-28, installed):** **KEEP — pinned, with caveats.** Temurin 17 +
platforms android-36/34 + build-tools **36.1.0**/34.0.0 (no NDK/CMake);
licence-hash files present (offline equivalent, sdkmanager acceptance not
proven); **debug APK export PROVEN** (attempt 5 + read-back PASS, evidence
repo-relative `studio/evidence/apk-cycle3/`); device run, release AAB/signing and 16 KB
`zipalign -P` proof NOT RUN. Release signing stays behind the Secure Vault gate.

## Sources

- Local: `~/workspace/tools/ENV.md` (Blazium/Android sections); local `--version` checks 2026-12-27.
- Blazium Android export: https://docs.blazium.app/tutorials/export/exporting_for_android.html
- Android 16 KB pages: https://developer.android.google.cn/guide/practices/page-sizes?hl=en
- apkanalyzer: https://developer.android.com/tools/apkanalyzer
- Android Lint: https://developer.android.com/studio/write/lint
- R8: https://developer.android.com/build/shrink-code
