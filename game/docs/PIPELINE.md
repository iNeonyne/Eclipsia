# Eclipsia — Blazium pipeline (engine swap, 2026-12-27; canon §34)

**Engine: Blazium Engine 0.9.149 + GDScript, used fully** — MIT Godot
fork on the Godot 4.8 line (latest stable 2026-12-26), superseding
the same-day Godot 4.8 decision (canon §33, history) and Unity. No
account, no licence seat/activation, no royalty, no Hub sign-in, no
Asset Store session. `--headless` automation is the production
route. Unity/Godot project/docs/proof are reference/history only; do
not queue Unity or Godot builds, licence fixes, or Hub steps.

> **Toolchain state (updated master-cycle docs audit, 2026-12-27):
> Blazium 0.9.149 editor is installed** at
> `~/workspace/tools/blazium/` (binary + `blazium` symlink verified
> on disk) **with matching 0.9.149 export templates present**
> (`export_templates/0.9.149.release/`, incl. android debug/release
> APK templates). Runner is `tools/run_blazium.sh`
> (import/autowork/autotest/run); `docs/BLAZIUM-FEATURES.md` records
> headless import + Autowork (8 tests/20 asserts) + internal capture
> PASS. Android **export (BUILT) and device proof remain NOT RUN**
> unless a later ticket records them — templates present ≠ export
> proven. `project.godot` still opens unchanged; no
> `project.blazium` on disk yet, conversion is a verified toolchain
> step. Android export requires the **matching Blazium templates
> for 0.9.149 — never Godot templates**. Gate 1A **0/2**, Chapter 1
> **not ready**, strictly-final **10**; Godot-era proof below is
> history, NOT inherited.

Agents-only: everything below is scripted/headless. No manual editor steps
for Neonyne. Publish/send/spend still need Neonyne's explicit go.

## Godot-era toolchain (historical — verified on this VM 2026-12-27, superseded by canon §34)

> Everything in this section and the APK section below describes
> the retired Godot 4.8 setup. Keep for provenance/reproducing the
> historical evidence only. None of it is Blazium proof, and the
> Godot editor/templates must not be used for production builds.

| Piece | Path / version | State |
|---|---|---|
| Editor | `~/workspace/godot-toolchain/4.8-stable/editor/Godot_v4.8-stable_linux.x86_64` → `4.8.stable.official.6b1d9928d` | ✅ runs headless |
| Export templates | `~/.local/share/godot/export_templates/4.8.stable/` (`version.txt` = `4.8.stable`, incl. `android_debug.apk` 116M) | ✅ installed, matches editor exactly |
| Template reinstall | `~/workspace/godot-toolchain/4.8-stable/install-templates.sh` | ⚠️ script exists but `downloads/` (editor zip + templates .tpz) is **gone** — script will fail at `cd downloads` until re-downloaded from the official 4.8-stable release (URLs + SHA-512 in `~/workspace/godot-toolchain/4.8-stable/README.md`). Installed templates above are unaffected. |
| Android SDK | `~/workspace/android-toolchain/sdk` — platforms 34/35/36, platform-tools `adb`, build-tools 34.0.0/35.0.0/36.0.0 **+ 36.1.0** | ✅ (36.1.0 added 2026-12-27, see below) |
| JDK | Temurin 17.0.21.1, borrowed: `~/workspace/unity-toolchain/editors/6000.3.31f1/Editor/Data/PlaybackEngines/AndroidPlayer/OpenJDK` | ⚠️ works; breaks if Unity tree is deleted — install standalone Temurin 17 under `~/workspace/godot-toolchain/` before removing Unity |
| Debug keystore | `~/workspace/godot-toolchain/debug.keystore` (alias `androiddebugkey`, public debug convention) | ✅ outside repo, never commit |
| Editor settings | `~/.config/godot/editor_settings-4.8.tres`: `android_sdk_path`, `java_sdk_path`, `debug_keystore(+user/pass)` pointed at the real paths above | ✅ patched 2026-12-27 (Godot defaults pointed at non-existent `~/.local/share/godot/{android-sdk,java-sdk-17,keystores/}`) |
| NDK / Gradle | none in SDK | ❌ only blocks Gradle/AAB/Play path, **not** debug APK |

### build-tools 36.1.0 (the one real blocker, now fixed)
First export failed exactly: `Unable to find Android SDK package
'build-tools/36.1.0'` — Godot 4.8 requires it; only 36.0.0 was installed.
`sdkmanager` cannot fetch it (Java/proxy manifest failure), so it was
installed directly from Google's official zip
`https://dl.google.com/android/repository/build-tools_r36.1_linux.zip`
(64,195,204 bytes) unpacked to `sdk/build-tools/36.1.0/`
(`source.properties` revision 36.1.0, `aapt2` 2.20-14042983). Re-do the same
way if the SDK is ever rebuilt; do not rely on sdkmanager downloads here.

## Headless runner — `tools/run_headless.sh` (Godot-era wiring; repoint to Blazium)

> The runner currently invokes the Godot binary (history). The
> toolchain ticket repoints it at the Blazium binary (env override
> renamed accordingly), then re-runs import/autotest/run/export
> with `--headless` and records fresh evidence. Until then Blazium
> headless proof is **NOT RUN**.

```sh
cd ~/workspace/Eclipsia-Godot
tools/run_headless.sh            # all: import + autotest + run --quit-after 180
tools/run_headless.sh import     # --headless --import
tools/run_headless.sh autotest   # --headless -- --autotest (AUTOTEST PASS/FAIL, exit 0/1)
tools/run_headless.sh run 600    # run main scene, quit after N iterations
tools/run_headless.sh export-debug
# Env overrides: GODOT=/path/to/godot  TIMEOUT=seconds (default 300)
```

Verified under Godot 2026-12-27 (history, not Blazium proof): **AUTOTEST PASS (17/17 checks)**: spawn, move,
facing16, attack_hits_enemy, dash, dash_iframes_block_damage,
skill_dawnbrand, sanctuary_heal, enemy_telegraph_windup,
enemy_telegraph_strike, project_name_eclipsia, dialogue_data_valid,
save_self_test, choice_sets_applied, touch_buttons_skill2_skill3_form_ult,
touch_disabled_during_dialogue, hud_form_follows_signal. (Earlier
10/10 wording superseded — 7 checks added.) Import OK; run
`--quit-after 180` clean, exit 0 (earlier run).

## Android export preset — `export_presets.cfg` (Godot-era checked + swapped; Blazium re-verify owed)

> Preset values below are the starting point for Blazium export,
> but export is only valid with matching Blazium 0.9.149 templates
> (never Godot templates) and must be re-proven; the Godot-era APK
> below is historical evidence, not a Blazium build.

One preset `Android`, prebuilt-template (no Gradle), arm64-v8a only,
immersive, all permissions off, `version/code=1`, `version/name="0.1.0"`.
Swapped to Eclipsia 2026-12-27:

- `package/unique_name="com.eclipsia.game"` (Neonyne-decided 2026-12-27;
  was `com.neonyne.ruinlight`)
- `package/name="Eclipsia"` (was `Ruinlight`)
- `export_path="../your_files/eclipsia-godot/Eclipsia-Godot-debug.apk"`
  (was `../your_files/ruinlight-godot/Ruinlight-Godot-debug.apk`)
- Keystore fields stay empty in the preset → editor settings / env vars
  (`GODOT_ANDROID_KEYSTORE_DEBUG_*`, set by `run_headless.sh export-debug`).
  Never put a release keystore/password in this committed file.
- Project prerequisites already set in `project.godot`:
  `window/handheld/orientation="landscape"`, 1280×720,
  `textures/vram_compression/import_etc2_astc=true`,
  `gl_compatibility` (incl. mobile), nearest texture filter, 120 FPS cap,
  60 Hz physics + interpolation.
- Launcher/splash: Icon B integrated 2026-12-27 (QC5-6) from Unity
  `Assets/AppIcon/` → `assets/ui/icon/` (192/432 adaptive+mono/512 splash),
  wired in preset + `project.godot` config/icon + boot_splash/image.
- Export filter (QC5-6): `exclude_filter="*assets/candidate256/*,
  *assets/qa/*"` — unintegrated candidate256 (portraits/dash/cast_hd/
  ground_props) and QA contact sheet stay on disk but out of the APK.
  Integrating a candidate requires moving it out of `candidate256/` or
  narrowing the filter in the same ticket.

## Debug APK — Godot-era proven, not published (history; Blazium export NOT RUN)

Built 2026-12-27 via `tools/run_headless.sh export-debug` (~10 s):

- `~/workspace/your_files/eclipsia-godot/Eclipsia-Godot-debug.apk`,
  29,922,213 bytes (QC5-6 rebuild 2026-12-27; was 31,977,625 before
  candidate256/qa exclusion + Icon B; 360 → 263 zip entries, zero
  candidate256/contact_sheet entries verified in the APK)
- SHA-256 `6a9b7ae840fcc481805b30d71921eaccd7d5aea8da3d885c7d1709b89e6a16f4`
  (supersedes prior `cd6bdf…`/`6a253a…` builds)
- `aapt2 dump badging`: `com.eclipsia.game` v1/0.1.0, minSdk 24, targetSdk 36,
  label `Eclipsia`; `lib/arm64-v8a` only
- `apksigner verify`: debug cert `CN=Android Debug, O=Android, C=US` ✅
- **Not sent/published/installed** — that needs Neonyne's go. On-device
  proof (POCO X6 Pro install, 120 Hz panel, immersive/edge-to-edge at
  targetSdk 36, touch) is NOT RUN yet; headless PASS ≠ device PASS.
- Bump `version/code` on every build handed to the phone.

Release/AAB later = Gradle build template + NDK 29 + release keystore
(outside repo, env-injected) — only when distribution is approved.

## Queue wording (use everywhere)

- Engine: **Blazium Engine 0.9.149 + GDScript** (canon §34) ·
  Project: `~/workspace/Eclipsia-Godot` (legacy folder name)
- Runner: `tools/run_blazium.sh [import|autowork|autotest|run|all]`
  (`--headless`, Blazium 0.9.149; the Godot-era `run_headless.sh`
  named in the historical sections no longer exists on disk).
  Godot-era PASS/APK below is history only; Blazium export/device
  proof is NOT RUN until recorded.
- Android export: matching Blazium templates only — **never Godot
  templates**.
- Retired, never queue: Unity licence/Hub sign-in, Unity/Godot APK
  builds, Asset Store downloads, `com.neonyne.ruinlight*` packages.
- Gates unchanged: publish/send/spend, canon/identity, listening/
  device verdicts, resume-after-stop and every GitHub push/PR/merge/
  release/APK upload need Neonyne's explicit go (no pre-agreed
  archive exception); verified non-needed material is deleted and
  reported, canon/unique source only if named; makers never
  self-QC; NOT RUN ≠ PASS.

See also `docs/android-export.md` (2026-12-26 Godot-era readiness
detail, now history under canon §34) and `docs/BLAZIUM-STRENGTHS.md`
(engine-strengths audit; Godot-era audit, tickets target Blazium).
