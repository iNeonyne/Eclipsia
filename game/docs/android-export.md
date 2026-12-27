# Eclipsia — Android export readiness (Blazium; Godot-era detail below is history)

> **Superseded (canon §34, Neonyne 2026-12-27): production engine
> is Blazium Engine 0.9.149 + GDScript** (MIT Godot fork, Godot 4.8
> line, latest stable 2026-12-26), superseding same-day Godot 4.8
> (§33) and Unity. No account/royalty; `--headless` automation.
> Android export requires **matching Blazium templates — never
> Godot templates**. `project.godot` opens unchanged; no
> `project.blazium` on disk yet (conversion is a toolchain step).
> Blazium 0.9.149 editor + matching templates are now installed
> (`~/workspace/tools/blazium/`, verified on disk 2026-12-27;
> import/Autowork/capture PASS per `BLAZIUM-FEATURES.md`), but
> Android **export (BUILT) proof and device proof are NOT RUN**
> until a ticket records them; Gate 1A 0/2, Chapter 1 not ready,
> device/visual `NOT RUN`. Art production is paused (Neonyne,
> 2026-12-27) until the style is fixed; the former strictly-final
> 10 HD props are demoted for style mismatch — strictly-final is
> **0 pending independent re-QC** (see `KNOWN_ISSUES.md` KI-09/KI-11). The Godot 4.8 readiness detail below is retained
> as labelled history/provenance only — do not follow its Godot
> editor/template commands for production.

Checked 2026-12-26 (Asia/Damascus). Scope: readiness only. No APK was built,
published, or sent. No scripts/scenes/assets/project settings were touched.

Official source: Godot docs, *Exporting for Android* (stable / 4.x):
<https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html>
Gradle builds: <https://docs.godotengine.org/en/4.2/tutorials/export/android_gradle_build.html>
(versioned page; the workflow is the same in 4.x — re-check against the 4.8
page once the editor is installed.)

## Verdict

**Feasible now for a debug APK via the prebuilt export template**, once two
things that do not exist yet on this VM are in place:

1. The Godot **4.8 editor binary** (not found on PATH or in `~/workspace`).
2. The matching **4.8 export templates** (no `~/.local/share/godot/export_templates/`,
   no `~/.config/godot/` yet). Templates must match the editor version exactly.

Everything else needed for a debug export is already on disk (below).
A Gradle build / AAB is **not** ready yet and is not needed for the demo
(see "Gradle vs prebuilt template").

## What the official docs require (Godot 4.8)

- **OpenJDK 17** recommended ("Higher versions of the JDK are also supported,
  but we recommend using JDK 17 for optimal compatibility and stability").
- **Android SDK** with, per the 4.8 docs' install command:
  `platform-tools`, `build-tools/36.1.0`, `platforms/android-36`,
  `cmdline-tools/latest`, `ndk/29.0.14206865`, `cmake/3.22.1`.
  (NDK/CMake are only exercised by Gradle/native builds, not by signing a
  prebuilt-template APK, but the docs list them as the full setup.)
- Editor Settings (per-user, not per-project): **Java SDK Path** and
  **Android SDK Path** (the SDK dir must contain `platform-tools/adb`).
- Starting with 4.8 the editor can also auto-install the Android/Java SDKs via
  **Project → Setup Android Build…** — not needed here, and it would duplicate
  the existing SDK; prefer the manual paths below.
- A **debug keystore** to sign/install non-release APKs. Keystore password and
  key password must be the same.
- Play Store uploads must be **AAB** (since Aug 2021) and signed with a
  non-debug keystore — out of scope for the demo; see Gradle section.

## Toolchain found on this VM (read-only inspection)

| Piece | Found | vs 4.8 docs |
|---|---|---|
| Android SDK | `~/workspace/android-toolchain/sdk` | — |
| Platforms | `android-34`, `android-35`, `android-36` | ✅ 36 present |
| Build-tools | `34.0.0`, `35.0.0`, `36.0.0` (has `apksigner`, `zipalign`, `aapt2`) | ⚠️ docs list `36.1.0`; 36.0.0 expected to work for template signing, unproven until first export |
| Platform-tools | `adb` 37.0.4 | ✅ |
| Cmdline-tools | `cmdline-tools/latest` (sdkmanager is a local wrapper: offline `--list_installed`/licenses; real downloads go through a proxy that has crashed Java fetches before) | ⚠️ downloading `build-tools;36.1.0` or NDK 29 may fail; try, don't assume |
| CMake | `sdk/cmake` → symlink into Unity's SDK, version **3.22.1** | ✅ exact match (Gradle only) |
| NDK | **none** under `sdk/ndk*`; Unity bundles r27c (`27.2.12479018`) inside its editor tree | ❌ docs want 29.0.14206865 (Gradle/native only) |
| Licenses | `sdk/licenses/` hashes present | ✅ |
| JDK 17 | Temurin **17.0.21.1** at `~/workspace/unity-toolchain/editors/6000.3.31f1/Editor/Data/PlaybackEngines/AndroidPlayer/OpenJDK` | ✅ recommended version, but borrowed from Unity — breaks if that editor is removed |
| JDK 21 | Microsoft OpenJDK **21.0.13.1** at `~/workspace/unreal-toolchain/jdk21` | ⚠️ supported per docs, not recommended; fallback only |
| System Java | none (`java` not on PATH, `JAVA_HOME`/`ANDROID_HOME` unset) | use absolute paths / editor settings |
| Godot editor + templates | **not installed** | ❌ main blocker |
| Debug keystore | generated for this task, see below | ✅ |

Recommendation (later, not done here): install a standalone Temurin 17 under
`~/workspace/godot-toolchain/` so Godot export does not depend on the Unity
or Unreal trees.

## Debug keystore (generated, outside the project)

Created 2026-12-26 with the JDK 17 `keytool`, standard Android debug identity
(alias `androiddebugkey`, store/key password `android` — the public debug
convention, not a secret):

```
~/workspace/godot-toolchain/debug.keystore   (chmod 600, PKCS12, RSA 2048, 10000 days)
```

Regenerate if ever lost (a new key means uninstalling the old app from the
phone first — Android refuses same-package/different-key installs):

```bash
mkdir -p ~/workspace/godot-toolchain
~/workspace/unity-toolchain/editors/6000.3.31f1/Editor/Data/PlaybackEngines/AndroidPlayer/OpenJDK/bin/keytool \
  -genkeypair -v \
  -keystore ~/workspace/godot-toolchain/debug.keystore \
  -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 10000 \
  -storepass android -keypass android \
  -dname "CN=Android Debug,O=Android,C=US"
chmod 600 ~/workspace/godot-toolchain/debug.keystore
```

**Never commit any keystore** (debug or release) to the Ruinlight repo, and
never put a release keystore path/password in `export_presets.cfg` — that file
is committed. Release signing, when it exists, goes through environment
variables (below) or local-only editor settings.

## Editor settings (exact values to set)

In the editor: **Editor → Editor Settings → Export → Android**, or by hand in
`~/.config/godot/editor_settings-4.8.tres` (created by the editor on first run;
do not hand-create the whole file — let the editor generate it, then set):

```ini
export/android/android_sdk_path = "/home/hatch/workspace/android-toolchain/sdk"
export/android/java_sdk_path = "/home/hatch/workspace/unity-toolchain/editors/6000.3.31f1/Editor/Data/PlaybackEngines/AndroidPlayer/OpenJDK"
export/android/debug_keystore = "/home/hatch/workspace/godot-toolchain/debug.keystore"
export/android/debug_keystore_user = "androiddebugkey"
export/android/debug_keystore_pass = "android"
```

Notes:

- `java_sdk_path` is the JDK **root** (contains `bin/java`), not `bin/`.
- All three `debug_keystore*` values must be set together.
- The preset's `keystore/*` fields are intentionally left empty in
  `export_presets.cfg`, so they fall back to these editor settings.
- Headless/CI alternative for signing only (official env vars; they override
  the preset): `GODOT_ANDROID_KEYSTORE_DEBUG_PATH`,
  `GODOT_ANDROID_KEYSTORE_DEBUG_USER`, `GODOT_ANDROID_KEYSTORE_DEBUG_PASSWORD`
  (and `..._RELEASE_...` equivalents later). There is no env var for the
  SDK/JDK paths — those still come from editor settings.

## The preset (`export_presets.cfg`, this task)

One preset, `Android`, prebuilt-template debug APK:

- `package/unique_name="com.neonyne.ruinlight"` — deliberately **different**
  from the Unity demo's `com.neonyne.ruinlightdemo`
  (`~/workspace/ruinlight-demo/ProjectSettings/ProjectSettings.asset`), so the
  Godot build installs side-by-side with the Unity build on the POCO X6 Pro
  instead of colliding with its signing key. Package names are effectively
  permanent once published; this one is lowercase reverse-DNS, valid.
- `architectures/arm64-v8a=true`, all others false. arm64-only is the right
  demo choice (POCO X6 Pro is arm64; halves APK size vs adding armeabi-v7a;
  Play requires 64-bit anyway). Add `armeabi-v7a` only if old 32-bit devices
  ever matter.
- `gradle_build/use_gradle_build=false`, `export_format=0` (APK).
- `gradle_build/min_sdk=""`, `target_sdk=""` = template defaults. For recent
  Godot 4.x templates that is minSdk **24** (Android 7.0) and targetSdk **36**
  (Android 16) — verify in the exported APK (commands below) rather than
  trusting this note, because the defaults live in the template, not the
  preset. (Unity demo for comparison: min 25, target 36.) Min/target can only
  be overridden in a Gradle build.
- `version/code=1`, `version/name="0.1.0"` — fresh package, fresh numbering.
  Bump `version/code` on every build handed to the phone.
- `package/name="Ruinlight"`, `package/signed=true`, `app_category=2` (game).
- `screen/immersive_mode=true`; `screen/edge_to_edge=false` for now (safer for
  HUD/cutout layout; revisit when testing on-device — Android 15+ pushes
  edge-to-edge for targetSdk 35+ apps, so check the status/nav bar behaviour
  on the phone).
- All `permissions/*` false, including `internet` — offline single-player
  demo needs none. Add `vibrate` only if haptics are actually implemented.
  (Debug exports may still add debug-only permissions; check the manifest.)
- Launcher icons left empty → Godot falls back to the project icon, then its
  default. Before any wider distribution provide main 192×192 and adaptive
  foreground/background 432×432 (critical art inside the 66dp safe-zone circle).
- `export_path="../your_files/ruinlight-godot/Ruinlight-Godot-debug.apk"` —
  relative to the project root, i.e.
  `~/workspace/your_files/ruinlight-godot/Ruinlight-Godot-debug.apk`. Chosen
  over an in-repo `build/` path so the APK lands with the other deliverables
  and can never be committed by accident. The directory must exist before
  exporting (`mkdir -p`), Godot will not create parent dirs reliably headless.

### Landscape is NOT a preset field

Orientation lives in **project settings**, owned by whoever writes
`project.godot` (not touched here). Required there:

```ini
[display]
window/handheld/orientation="landscape"
```

(`"sensor_landscape"` if flipping to reverse-landscape should be allowed.)
Godot defaults to landscape, but set it explicitly so it can't drift.
Base window size should be landscape too (e.g. 1280×720 or 1920×1080 with
stretch), per the official multiple-resolutions guidance.

### Project-setting prerequisite owned elsewhere

Android export requires ETC2/ASTC texture import enabled, or the export fails
with a configuration error:

```ini
[rendering]
textures/vram_compression/import_etc2_astc=true
```

Flagging only — `project.godot` is outside this task's files.

## Gradle vs prebuilt template

- **Prebuilt template (chosen):** Godot repacks/signs a ready-made APK
  template. Needs editor + templates + SDK build-tools + JDK + keystore.
  Fast, no `android/` folder in the repo, no NDK/CMake/Gradle downloads.
  Limits: APK only (no AAB), no Android plugins/GDExtension native code,
  min/target SDK fixed by the template.
- **Gradle build:** Project → *Install Android Build Template…* creates
  `res://android/build`; set `gradle_build/use_gradle_build=true`. Required
  for AAB/Play, plugins, custom manifest/Java. Costs: first build downloads
  Gradle + Maven deps (proxy risk on this VM), needs NDK 29 + build-tools
  36.1.0 per 4.8 docs (both currently missing — see table), slower builds,
  and assets in folders starting with `_` are excluded from the APK.
- Plan: demo on prebuilt template; switch to Gradle only when Play/AAB or a
  plugin is actually needed, and budget time for the SDK downloads then.

## Exact commands (once Godot 4.8 + templates exist)

Assumes the editor binary ends up at `~/workspace/godot-toolchain/godot`
(adjust to the real path; `GODOT` below). Do not run the export until the
project itself is ready, and do not send/publish the APK without Neonyne's go.

```bash
export GODOT=~/workspace/godot-toolchain/godot
$GODOT --version   # must report 4.8.stable (templates must match exactly)

# Export templates: Editor -> Manage Export Templates -> Download and Install
# (or place the 4.8 template .tpz contents under
#  ~/.local/share/godot/export_templates/4.8.stable/)

mkdir -p ~/workspace/your_files/ruinlight-godot

# Debug APK export (preset name must match export_presets.cfg exactly):
$GODOT --headless --path ~/workspace/ruinlight-godot \
  --export-debug "Android" \
  ~/workspace/your_files/ruinlight-godot/Ruinlight-Godot-debug.apk

# Verify what was actually produced (package, min/target SDK, ABIs, signing):
~/workspace/android-toolchain/sdk/build-tools/36.0.0/aapt2 dump badging \
  ~/workspace/your_files/ruinlight-godot/Ruinlight-Godot-debug.apk | head -20
~/workspace/android-toolchain/sdk/build-tools/36.0.0/apksigner verify --print-certs \
  ~/workspace/your_files/ruinlight-godot/Ruinlight-Godot-debug.apk
unzip -l ~/workspace/your_files/ruinlight-godot/Ruinlight-Godot-debug.apk | grep 'lib/'
# expect only lib/arm64-v8a/...

# Install on the phone (USB debugging on; different package from the Unity
# demo, so no uninstall needed):
~/workspace/android-toolchain/sdk/platform-tools/adb install -r \
  ~/workspace/your_files/ruinlight-godot/Ruinlight-Godot-debug.apk
```

If SDK pieces ever need topping up (only for Gradle), the docs' set is:

```bash
~/workspace/android-toolchain/sdk/cmdline-tools/latest/bin/sdkmanager \
  --sdk_root=$HOME/workspace/android-toolchain/sdk \
  "platform-tools" "build-tools;36.1.0" "platforms;android-36" \
  "cmdline-tools;latest" "ndk;29.0.14206865" "cmake;3.22.1"
```

(Warning: the local sdkmanager wrapper/proxy may make downloads fail; the
prebuilt-template path avoids needing this.)

## 120 Hz display notes

- Nothing in the export preset controls refresh rate. With V-Sync enabled
  (Godot default, `display/window/vsync/vsync_mode=1`), rendering follows the
  display refresh — up to 120 FPS on the POCO X6 Pro's 120 Hz panel, which
  matches Ruinlight's 120 FPS render target with 60 Hz combat simulation.
- That also means an uncapped build will happily render 120 FPS in menus/idle
  and burn battery/heat. The cap belongs in game code/settings, e.g.
  `application/run/max_fps` / `Engine.max_fps` (quality/thermal ladder), not
  in the preset. V-Sync enabled/adaptive caps at refresh rate regardless of
  `max_fps`.
- Android may still run the panel at 60 Hz for an app depending on device
  refresh-rate settings/per-app behaviour — verify on-device (FPS counter +
  `adb shell dumpsys display | grep -i refresh`) before claiming 120 FPS.
- Physics/combat at 60 ticks/s with render interpolation is a project/code
  setting (`physics/common/physics_ticks_per_second=60` default), unaffected
  by export.

## Gaps / blockers checklist

1. ❌ Godot 4.8 editor binary not installed (other task's scope).
2. ❌ 4.8 export templates not installed; must match editor exactly.
3. ✅ `project.godot` prerequisites landed from parallel work during this
   check: `window/handheld/orientation="landscape"`, 1280×720 viewport, and
   `textures/vram_compression/import_etc2_astc=true` are already set.
   Project/launcher icon still to confirm.
4. ⚠️ Build-tools 36.0.0 present vs 36.1.0 in 4.8 docs — likely fine for
   prebuilt-template signing; prove it on first export, else sdkmanager
   download (proxy risk).
5. ⚠️ JDK 17 borrowed from Unity tree; install standalone Temurin 17 under
   `~/workspace/godot-toolchain/` for durability. JDK 21 (Unreal tree) is a
   docs-supported fallback, not the recommendation.
6. ❌ NDK 29 missing (only Unity r27c, outside the SDK) — blocks Gradle/AAB
   path only, not the debug APK.
7. ⚠️ No launcher icons yet — fallback icon will be used.
8. ✅ Debug keystore generated outside repo; release keystore intentionally
   does not exist yet — create it only when distribution is approved, store
   it outside the repo, inject via env vars.
9. ⚠️ First-export unknowns to verify on the phone: immersive/edge-to-edge
   behaviour at targetSdk 36, actual panel refresh rate, debug-permission
   additions in the manifest, APK size with arm64-only.
