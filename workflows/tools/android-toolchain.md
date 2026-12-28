# Playbook: Android toolchain — JDK 17 + SDK, Gradle AAB/APK for Eclipsia

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: Eclipsia, 3D isometric pixel-texture, **mobile-only Android**,
> Blazium 0.9.149/GDScript, agents headless. Package id **`com.eclipsia.game`**
> (confirmed; present in `export_presets.cfg`). No Play publish, no signing
> with a release key, and no APK distribution without explicit Neonyne go.

## Version / path / licence

| Item | Value |
|---|---|
| JDK | **Temurin 17.0.21.1+2** at `android-toolchain/jdk/ (machine-local, wiped)` (`bin/java -version` verified 2026-12-27). No system Java. Licence: GPL-2.0 + Classpath Exception (OpenJDK). |
| Android SDK | `android-toolchain/sdk/ (machine-local, wiped)` |
| Platforms | `platforms/android-34`, `android-35`, `android-36` |
| Build-Tools | `build-tools/34.0.0`, `35.0.0`, `36.0.0`, `36.1.0` (aapt/aapt2, apksigner, zipalign, d8, dexdump) |
| Cmdline-tools | `cmdline-tools/16.0` + `latest` (apkanalyzer, lint, sdkmanager, avdmanager, retrace) |
| Platform-tools | `platform-tools/` adb 37.0.4, fastboot |
| Licence | Android SDK terms (accept via sdkmanager; already accepted locally) |

Blazium editor settings must point at exactly these: Java SDK Path =
`android-toolchain/jdk (machine-local, wiped)`, Android SDK Path =
`android-toolchain/sdk (machine-local, wiped)`. JDK 17 is the Blazium/Godot-required
major — do not "upgrade" to 21+ or use a distro JDK.

```bash
export JAVA_HOME=$HOME/workspace/android-toolchain/jdk
export ANDROID_HOME=$HOME/workspace/android-toolchain/sdk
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
  templates ship prebuilt native libs. NDK/CMake dirs exist but are not
  part of the routine export route.)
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
6. **Hand off:** SHA-256 + inspection summary in the digest. Install/mirror
   via `scrcpy-adb.md`. Publish/send = explicit Neonyne approval, always.

## Exact agent commands

```bash
# --- environment (every shell) ---
export JAVA_HOME=$HOME/workspace/android-toolchain/jdk
export ANDROID_HOME=$HOME/workspace/android-toolchain/sdk
BT=$ANDROID_HOME/build-tools/36.1.0
ADB=$HOME/workspace/tools/bin/scrcpy/adb   # bundled adb for device work

# --- Blazium headless export (binary path per APPS.md pin) ---
BLAZIUM=$HOME/workspace/tools/blazium/blazium   # verify exists; do not guess
$BLAZIUM --headless --path game (historical name Eclipsia-Godot; machine-local, not a current repo path) --install-android-build-template
$BLAZIUM --headless --path game (historical name Eclipsia-Godot; machine-local, not a current repo path) \
  --export-debug "Android" .qc (machine-local, wiped)/builds/eclipsia-debug.apk
# Release AAB (approved tickets only; preset must be Gradle + AAB):
# $BLAZIUM --headless --path game (historical name Eclipsia-Godot; machine-local, not a current repo path) \
#   --export-release "Android" .qc (machine-local, wiped)/builds/eclipsia-release.aab

# --- Gradle direct (inside generated android/build, when debugging export) ---
cd game (historical name Eclipsia-Godot; machine-local, not a current repo path)/android/build
./gradlew assembleDebug            # APK
./gradlew bundleRelease            # AAB (signing config must already exist)
./gradlew lint                     # Android Lint on the generated project
./gradlew :app:dependencies --configuration releaseRuntimeClasspath | head -50

# --- artifact inspection (APK) ---
APK=.qc (machine-local, wiped)/builds/eclipsia-debug.apk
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
$BT/zipalign -c -P 16 -v 4 $APK                    # uncompressed .so placement (BT >= 35)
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

- Debug builds: standard debug keystore only (APPS.md:
  `tools/blazium/keystores/`). Fine for POCO proof, never distributable.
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
- [ ] PASS/FAIL/NOT RUN — zipalign `-c 4` and 16 KB `-c -P 16 4` checks
- [ ] PASS/FAIL/NOT RUN — ELF 16 KB alignment of 64-bit `.so` verified or NOT RUN stated
- [ ] PASS/FAIL/NOT RUN — lint run / triaged (or NOT RUN with reason)
- [ ] PASS/FAIL/NOT RUN — no keystore/password material in repo, logs or chat

## Verdict

~~**KEEP — pinned and sufficient.** Temurin 17 + SDK 34/35/36 + build-tools~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
to 36.1.0 cover Blazium export, Gradle AAB/APK, inspection and 16 KB
checks headlessly. Release signing stays behind the Secure Vault gate.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (Blazium/Android sections); local `--version` checks 2026-12-27.
- Blazium Android export: https://docs.blazium.app/tutorials/export/exporting_for_android.html
- Android 16 KB pages: https://developer.android.google.cn/guide/practices/page-sizes?hl=en
- apkanalyzer: https://developer.android.com/tools/apkanalyzer
- Android Lint: https://developer.android.com/studio/write/lint
- R8: https://developer.android.com/build/shrink-code
