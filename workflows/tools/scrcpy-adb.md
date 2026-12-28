# Playbook: scrcpy + adb — POCO device proof for Eclipsia

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: Eclipsia is 3D isometric, pixel-texture, **mobile-only Android**,
> Blazium/Godot, agents headless on the VM. Device proof means a real phone
> (POCO X6 Pro 5G, Neonyne's test target), never an emulator claim dressed
> up as device proof.

## Version / path / licence

| Item | Value |
|---|---|
| scrcpy | **5.2** (verified `--version` 2026-12-27), Apache-2.0 |
| Binary | `tools/bin/scrcpy/scrcpy (machine-local, wiped)` (+ `scrcpy-server`, `LICENSE`) |
| Bundled adb | `tools/bin/scrcpy/adb (machine-local, wiped)` — Android Debug Bridge 1.0.41, Version 37.0.4-17106620 |
| SDK adb (alternative) | `android-toolchain/sdk/platform-tools/adb (machine-local, wiped)` (Pkg.Revision 37.0.4) |
| Source of truth | `tools/APPS.md (machine-local record, wiped/not in repo)` (SHA-256 verified at install) |

Use the **bundled** adb with scrcpy so client/server protocol versions match.
Do not mix a random system adb (none is installed system-wide anyway).

```bash
export SCRCPY=$HOME/workspace/tools/bin/scrcpy/scrcpy
export ADB=$HOME/workspace/tools/bin/scrcpy/adb
$SCRCPY --version; $ADB --version
```

## Eclipsia use

- Mirror/record the POCO running an Eclipsia APK for playtest capture:
  touch feel, isometric readability at phone size, pixel-texture sharpness,
  HUD legibility, thermal/FPS behaviour over a session.
- Headless recording from the VM (`--no-window`) while Neonyne plays on the
  phone — agents get a video file to inspect frame-by-frame with ffmpeg.
- `adb` side: install APK, launch, logcat crash capture, pull screenshots,
  `dumpsys`/`getprop` device facts for the proof record.

## When NOT to use

- **Not a substitute for on-device verdicts.** FPS numbers from a mirrored
  stream are stream fps, not game fps. Listening/device verdicts are a
  Neonyne gate; scrcpy evidence supports, never replaces, that verdict.
- Not for visual-quality sign-off of pixel textures: the stream is H.264
  compressed; judge texture quality from in-engine captures / device
  screenshots (`adb exec-out screencap`), use video for motion/flow.
- Not to control Neonyne's phone without the task asking for it. Default
  agent mode is `--no-control` recording; input injection (`adb shell input`,
  scrcpy control) only when the ticket explicitly says so.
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
4. **Install + launch** via adb, clear logcat, start recording, Neonyne plays
   the scripted route (or agent drives only if ticketed).
5. **Stop recording** (Ctrl-C / `--time-limit`), pull logcat, grab 2–3
   `screencap` stills at key moments.
6. **Inspect:** ffmpeg extract frames, check for crashes/black frames;
   write proof note with PASS/FAIL/NOT RUN per check. Video is internal
   evidence — sent to Neonyne only on ask (screenshot rule).

## Exact agent commands

```bash
ADB=$HOME/workspace/tools/bin/scrcpy/adb
SCRCPY=$HOME/workspace/tools/bin/scrcpy/scrcpy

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

# 3a. Headless record, no control (default agent mode), 3 min cap
$SCRCPY --no-window --no-control --stay-awake \
  --record=$HOME/workspace/.qc/device/poco-session.mp4 --time-limit=180

# 3b. Mirror with control (only when ticketed; needs a display/Xvfb on VM)
$SCRCPY --max-size=1280 --video-bit-rate=8M --record=session.mp4

# 3c. Video-only / smaller file for long sessions
$SCRCPY --no-window --no-control --no-audio --max-size=1024 \
  --video-bit-rate=4M --record=long-session.mp4

# 4. Stills (lossless PNG — use these for pixel-texture judgement)
$ADB exec-out screencap -p > /tmp/poco-shot.png

# 5. Frame grabs from the recording for inspection
ffmpeg -i poco-session.mp4 -vf fps=1 /tmp/frames/f%04d.png
ffprobe -v error -show_entries format=duration -of csv=p=0 poco-session.mp4
```

### Wi-Fi / TCP-IP route

```bash
# Phone + VM on same LAN. First time, USB attached:
$SCRCPY --tcpip                 # finds IP, enables adb TCP/IP, connects; then unplug
# Already listening on 5555:
$SCRCPY --tcpip=192.168.1.42    # IP is an example — read the real one from the phone
# Android 11+ wireless debugging: pair once in Developer options, then:
$ADB pair <ip>:<pairing-port>    # code shown on phone — Neonyne reads it
$ADB connect <ip>:<port>
$SCRCPY -e                       # select TCP/IP device
# Multiple devices: always pin the serial
$SCRCPY -s <serial> --no-window --no-control --record=out.mp4
$ADB disconnect <ip>:<port>      # tidy up after
```

Wi-Fi notes: lower `--video-bit-rate` (2–4M) and `--max-size` on weak Wi-Fi;
drops are normal — reconnect, don't debug the game for a stream drop.
USB is the proof-grade route (stable, charges phone, no LAN dependency).

## Gotchas

- `unauthorized` = RSA prompt not accepted on phone; `offline` = replug /
  `$ADB kill-server && $ADB start-server`. Both are BLOCKED-on-Neonyne if
  the phone isn't in hand — say so, mark device checks NOT RUN.
- Recording format follows extension (`mp4`/`mkv`); interrupt with Ctrl-C so
  the file finalises — killing -9 corrupts the MP4 moov atom. Prefer
  `--time-limit` for unattended runs.
- Audio forwarding needs Android 11+ and (on 11) an unlocked screen at
  start; use `--no-audio` when audio isn't under test, `--require-audio`
  when a silent fallback would invalidate the test.
- `--turn-screen-off` saves battery/heat but Neonyne can't play blind —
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
- [ ] PASS/FAIL/NOT RUN — recording file exists, duration sane, frames inspectable
- [ ] PASS/FAIL/NOT RUN — screencap stills captured for texture/HUD judgement
- [ ] PASS/FAIL/NOT RUN — logcat reviewed (crashes, Vulkan/GL errors, ANRs)
- [ ] PASS/FAIL/NOT RUN — Neonyne device verdict recorded separately (gate, not agent's)

## Verdict

~~**KEEP — the device-proof route.** scrcpy 5.2 + bundled adb is how agents~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
capture POCO evidence headlessly; USB first, Wi-Fi for convenience,
`--no-control` by default. It produces evidence, not verdicts.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)`; `--version`/`--help` of the pinned binaries (2026-12-27).
- scrcpy project: https://github.com/Genymobile/scrcpy
- Android adb docs: https://developer.android.com/tools/adb
