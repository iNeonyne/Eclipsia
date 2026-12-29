---
name: eclipsia-audio-tools
description: >
  Eclipsia audio file toolchain: ffmpeg/ffprobe loudness, trim, convert and loop checks;
  rfxgen retro SFX presets; LMMS and Audacity status and when to install them. Use when
  making, cleaning, measuring or encoding game audio files. Not for mix/bus design
  (audio-design) or in-engine playback (blazium-audio).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Eclipsia audio tools (ffmpeg, rfxgen, LMMS, Audacity)

> Eclipsia locks win: CLI/headless first, free only, candidate never final without
> independent QC + listening check + user verdict. Verified 2026-12-30 (see SOURCE.md).

## Installed truth
- **ffmpeg/ffprobe 9.1** `/usr/bin/ffmpeg`, symlinked `~/workspace/tools/bin/ffmpeg`. Smoke PASS: `loudnorm` measured a 440Hz sine at -21.75 LUFS.
- **rfxgen 5.0** `~/workspace/tools/bin/rfxgen` (source tree `~/workspace/tools/rfxgen/rfxgen_v5.0_linux_x64/`). Smoke PASS: coin preset → 44100Hz mono WAV.
- **LMMS 1.2.2 installed** 2026-12-30 (`~/workspace/tools/bin/lmms`, extracted AppImage; app operation: `lmms-app` skill). Headless render smoke PASS.
- **Audacity 4.0.2 installed** 2026-12-30 (`~/workspace/tools/bin/audacity`, extracted AppImage; app operation: `audacity-app` skill). Version + headless WAV-import smoke PASS.

## ffmpeg — measure first, then process
```bash
ffprobe -v error -show_entries stream=codec_name,sample_rate,channels -show_entries format=duration -of default=nw=1 in.wav
ffmpeg -hide_banner -nostats -i in.wav -af loudnorm=print_format=json -f null -   # integrated LUFS + true peak
ffmpeg -hide_banner -nostats -i in.wav -af ebur128=peak=true:framelog=quiet -f null -
```
- Targets (from `audio-design`, do not re-decide here): mobile integrated ≈ -18 LUFS ±2, true peak ≤ -1 dBTP. Two-pass `loudnorm` (measure, then apply with measured_* values) for final files; single-pass only for drafts.
- Trim silence: `-af silenceremove=start_periods=1:start_threshold=-50dB` — check attack transients survive; never trim loop heads/tails (silence is timing).
- Encode music OGG: `ffmpeg -i in.wav -c:a libvorbis -q:a 6 out.ogg`, then re-probe duration — Vorbis padding can break exact loop length; verify seam by looping the encoded file, not the WAV.
- SFX: keep WAV (short, mono unless spatial), 44100Hz/16-bit default; variations via pitch/volume pools in-engine (`audio-design`), not baked duplicates.
- Loop check: duration must equal bars×beats×60/BPM exactly; listen to seam at 1x. Numbers never replace listening.

## rfxgen — retro SFX only
```bash
~/workspace/tools/bin/rfxgen --generate coin --output coin.wav   # presets: coin laser explosion powerup hit jump blip
~/workspace/tools/bin/rfxgen --input tuned.rfx --output hit.wav --format 44100,16,1
```
- Output `.wav/.qoa/.raw/.h`; input `.rfx/.wav/.qoa/.ogg/.flac/.mp3`. Formats: rate 22050|44100, size 8|16|32, channels 1|2.
- Presets are starting points: generate several, loudness-match with ffmpeg, audition repeated/overlapping in-engine. Chiptune timbre must fit Cainos-era scene — if it reads arcade against the art, reject, don't layer over it.
- Keep the `.rfx` source beside the WAV so the sound is reproducible.

## LMMS / Audacity — installed 2026-12-30 (user "Install them")
- App operation lives in `lmms-app` / `audacity-app` skills. Pipeline rule unchanged:
  LMMS renders full mix + stems, exact-bar loops, then ffmpeg loudness, OGG encode + seam
  re-check here; Audacity only for waveform surgery ffmpeg filters can't express.
- No paid DAW/plugins, no paid VO/music services without explicit approval + exact price.

## QC gate
Probe → loudness numbers → in-engine audition (repeated, overlapping, on POCO speaker) → independent QC. Report NOT RUN for any step not done; a WAV existing is not a PASS.
