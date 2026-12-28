# Playbook: scrcpy + adb — POCO device proof for Eclipsia

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: scrcpy + adb — POCO device proof. Status (verified 2026-12-28): PARTIAL. adb INSTALLED (SDK platform-tools 37.0.4); scrcpy NOT installed (role-12 ticket). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Version / path / licence

| Item | Value |
|---|---|
| scrcpy | **NOT INSTALLED** — no binary; mirroring route needs role-12 ticket |
| adb | **INSTALLED** — Android Debug Bridge 1.0.41, Version 37.0.4-17106620 (SDK platform-tools) |
| SDK adb path | `~/workspace/tools/android-sdk/platform-tools/adb` |
| Source of truth | `~/workspace/tools/ENV.md` (SHA-256 verified at install) |

adb is the SDK platform-tools binary below. **scrcpy is NOT INSTALLED** — there is no scrcpy binary, version, or mirroring route locally; do not set `SCRCPY` or run scrcpy commands until a role-12 ticket installs and re-verifies it.

```bash
# scrcpy NOT installed — do not set SCRCPY
export ADB=$HOME/workspace/tools/android-sdk/platform-tools/adb
$ADB --version  # scrcpy NOT INSTALLED — no scrcpy --version to run
```

## Eclipsia use

- Mirror/record the POCO running an Eclipsia APK for playtest capture — **NOT RUN / NOT RUNNABLE: scrcpy NOT INSTALLED** (historical/future route only, if a role-12 ticket installs it):
  touch feel, isometric readability at phone size, pixel-texture sharpness,
  HUD legibility, thermal/FPS behaviour over a session.
- Headless recording from the VM (historical scrcpy `--no-window` route, NOT RUNNABLE now) while Neonyne plays on the
  phone — agents get a video file to inspect frame-by-frame with ffmpeg.
- `adb` side: install APK, launch, logcat crash capture, pull screenshots,
  `dumpsys`/`getprop` device facts for the proof record.

## When NOT to use

- **Not a substitute for on-device verdicts.** FPS numbers from a mirrored
  stream are stream fps, not game fps. Listening/device verdicts are a
  Neonyne gate; scrcpy evidence (historical/future only — NOT INSTALLED now) would support, never replace, that verdict.
- Not for visual-quality sign-off of pixel textures: the stream is H.264
  compressed; judge texture quality from in-engine captures / device
  screenshots (`adb exec-out screencap`), use video for motion/flow.
- Not to control Neonyne's phone without the task asking for it. Default
  agent mode is `--no-control` recording; input injection (`adb shell input`,
  scrcpy control — scrcpy not installed) only when the ticket explicitly says so.
- Not over untrusted networks: adb TCP/IP has no auth beyond pairing; LAN
  only, and turn wireless debugging off after.

## Step workflow (device proof route)

1. **Preconditions (Neonyne, once):** Developer options + USB debugging on
   the POCO; accept the RSA prompt for this VM's adb key. Agents cannot do
   this step — if `adb devices` shows `unauthorized`/`offline`, report
   BLOCKED, do not retry-loop.
2. **Connect** (USB preferred for proof; Wi-Fi for convenience, see below).
3. **Record identity of the build under test:** APK SHA-256, package
   `com.eclipsia.game`, versionName/versionCode, Blazium version, git commit.
4. **Install + launch** via adb, clear logcat, start recording (**NOT RUN — scrcpy not installed**; adb logcat/screencap only), Neonyne plays
   the scripted route (or agent drives only if ticketed).
5. **Stop recording** (historical scrcpy step, NOT RUN), pull logcat, grab 2–3
   `screencap` stills at key moments.
6. **Inspect:** ffmpeg extract frames, check for crashes/black frames;
   write proof note with PASS/FAIL/NOT RUN per check. Video is internal
   evidence — sent to Neonyne only on ask (screenshot rule).

## Exact agent commands

```bash
ADB=$HOME/workspace/tools/android-sdk/platform-tools/adb
# scrcpy NOT INSTALLED — do not set SCRCPY; mirroring/recording commands removed (NOT RUN)

# 0. Who is connected? (expect: <serial>  device)
$ADB devices -l
$ADB shell getprop ro.product.model; $ADB shell getprop ro.build.version.release
$ADB shell getconf PAGE_SIZE            # 4096 or 16384 — record for 16KB-page proof

# 1. Install the build under test (keep data: -r; clean slate: uninstall first)
sha256sum build/eclipsia-debug.apk
$ADB install -r build/eclipsia-debug.apk
$ADB shell pm list packages | grep com.eclipsia.game
$ADB shell dumpsys package com.eclipsia.game | grep -E 'versionName|versionCode' | head

# 2. Launch + logcat (separate shells / background with log file)
$ADB logcat -c
$ADB shell monkey -p com.eclipsia.game -c android.intent.category.LAUNCHER 1
$ADB logcat -v time '*:W' > /tmp/eclipsia-logcat.txt &   # warnings+; kill after session

# 3. Recording/mirroring: NOT RUN — scrcpy NOT INSTALLED (role-12 ticket to install + re-verify before any scrcpy command is restored here)

# 4. Stills (lossless PNG — use these for pixel-texture judgement)
$ADB exec-out screencap -p > /tmp/poco-shot.png

# 5. Frame grabs from the recording for inspection
ffmpeg -i poco-session.mp4 -vf fps=1 /tmp/frames/f%04d.png
ffprobe -v error -show_entries format=duration -of csv=p=0 poco-session.mp4
```

### Wi-Fi / TCP-IP route

```bash
# Android 11+ wireless debugging: pair once in Developer options, then:
$ADB pair <ip>:<pairing-port>    # code shown on phone — Neonyne reads it
$ADB connect <ip>:<port>
# Multiple devices: always pin the serial with $ADB -s <serial> ...
# scrcpy TCP/IP mirroring: NOT RUN — scrcpy NOT INSTALLED
$ADB disconnect <ip>:<port>      # tidy up after
```

Wi-Fi notes: lower `--video-bit-rate` (2–4M) and `--max-size` on weak Wi-Fi;
drops are normal — reconnect, don't debug the game for a stream drop.
USB is the proof-grade route (stable, charges phone, no LAN dependency).

## Gotchas

- `unauthorized` = RSA prompt not accepted on phone; `offline` = replug /
  `$ADB kill-server && $ADB start-server`. Both are BLOCKED-on-Neonyne if
  the phone isn't in hand — say so, mark device checks NOT RUN.
- Historical scrcpy gotcha (NOT RUNNABLE now): recording format follows extension (`mp4`/`mkv`); interrupt with Ctrl-C so
  the file finalises — killing -9 corrupts the MP4 moov atom. Prefer
  `--time-limit` for unattended runs.
- Historical scrcpy gotcha: audio forwarding needs Android 11+ and (on 11) an unlocked screen at
  start; use `--no-audio` when audio isn't under test, `--require-audio`
  when a silent fallback would invalidate the test.
- Historical scrcpy gotcha: `--turn-screen-off` saves battery/heat but Neonyne can't play blind —
  only for agent-driven soak runs.
- Stream resolution/bitrate ≠ render resolution. Never report mirrored
  fps/resolution as game performance; use in-game counters + logcat.
- HyperOS/MIUI (POCO) may need extra toggles: "USB debugging (Security
  settings)" for input injection, and may kill background adb on lock.
  Keep screen awake (`--stay-awake`) during sessions.
- Same package + different signing key already installed → install fails
  with `INSTALL_FAILED_UPDATE_INCOMPATIBLE`; uninstall first (loses save
  data — warn in the ticket).

## QC checklist

- [ ] PASS/FAIL/NOT RUN — `adb devices` shows POCO as `device` (not unauthorized/offline)
- [ ] PASS/FAIL/NOT RUN — APK SHA-256 + version recorded before install
- [ ] PASS/FAIL/NOT RUN — install succeeded, package `com.eclipsia.game` present
- [ ] PASS/FAIL/NOT RUN — game launches to first interactive screen, no crash in logcat
- [ ] NOT RUN — recording file exists, duration sane, frames inspectable (scrcpy NOT INSTALLED)
- [ ] PASS/FAIL/NOT RUN — screencap stills captured for texture/HUD judgement
- [ ] PASS/FAIL/NOT RUN — logcat reviewed (crashes, Vulkan/GL errors, ANRs)
- [ ] PASS/FAIL/NOT RUN — Neonyne device verdict recorded separately (gate, not agent's)

## Verdict

**Verdict (2026-12-28, PARTIAL):** **adb KEEP — INSTALLED** at
`~/workspace/tools/android-sdk/platform-tools/adb` for install/launch/logcat/screencap evidence.
**scrcpy NOT INSTALLED — no KEEP verdict stands**; mirroring/recording is NOT RUN until a
role-12 ticket installs and re-verifies it. Evidence, not verdicts.

## Sources

- Local: `~/workspace/tools/ENV.md`; adb `--version` verified 2026-12-28. Historical scrcpy version/KEEP claims withdrawn (NOT INSTALLED).
- scrcpy project: https://github.com/Genymobile/scrcpy
- Android adb docs: https://developer.android.com/tools/adb
