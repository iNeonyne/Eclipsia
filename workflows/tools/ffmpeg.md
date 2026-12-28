# FFmpeg Playbook — Capture, Encode, Loudness, Trailer/GIF

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Eclipsia: 3D isometric, pixel-texture, **mobile-only Android**,
> Blazium/Godot + GDScript, agents headless. Design authority:
> [../14-audio-music.md](../14-audio-music.md) (loudness §5, formats §7).
> Siblings: [lmms.md](lmms.md) · [audacity.md](audacity.md) ·
> [sox.md](sox.md) · [jsfxr.md](jsfxr.md).
> **Listening/viewing verdict = Neonyne gate** for sound and look;
> agents measure/report PASS/FAIL/NOT RUN. Sending/publishing any
> capture, GIF, MP4 or trailer needs explicit Neonyne go — progress
> visuals are off unless Neonyne asks (real renderer only, never mock).

## Version / path / licence

| Item | Value (local, `tools/APPS.md (machine-local record, wiped/not in repo)`) |
|---|---|
| Version | **9.1** (`/usr/bin/ffmpeg` + `/usr/bin/ffprobe`, system present) |
| Licence | LGPL-2.1-or-later core; this build is `--enable-gpl` (libx264/libx265) — use freely, do not redistribute the binary as part of the game |
| Encoders verified | `libvorbis`, `libopus`, `aac`, `libx264`, `libvpx`, `libwebp` |
| Filters verified | `loudnorm`, `ebur128`, `astats`, `silenceremove`, `afade`, `acrossfade`, `palettegen/paletteuse` |

## Eclipsia use

- **Final audio encode**: WAV masters (LMMS/Audacity/SoX/jsfxr) →
  OGG Vorbis music/ambience/long SFX; WAV stays WAV for short SFX.
- **Loudness**: measure (`ebur128`) and normalise (`loudnorm`, two-pass)
  to playbook 14 §5.1 proposal ≈ −18 LUFS ±2 integrated, ≤ −1 dBTP,
  over representative play — not per-file −18 on every stem/SFX.
- **Capture/encode**: Blazium `--write-movie` frames/AVI, Xvfb screen
  capture, scrcpy device recordings → MP4 (H.264/AAC) for Neonyne
  review/trailer, GIF for short loops when asked.
- **Probe/QC**: `ffprobe` streams/duration/bitrate; `astats`/
  `volumedetect` peak/RMS; frame extraction for visual QC stills.
- **Trailer assembly**: concat/cut/fade/title-safe encodes at phone
  aspect, loudness-matched, faststart MP4.

## When NOT to use FFmpeg

- **Composing/editing/synthesis** — LMMS/Audacity/jsfxr create, SoX
  batches; ffmpeg encodes/measures/captures.
- **MP3 loops** — ffmpeg can encode MP3, still forbidden for loops
  (encoder padding, playbook 14 §7). OGG Vorbis is the loop format.
- **Single-pass `loudnorm` as final master** — dynamic mode pumps/
  compresses; final = two-pass measured + `linear=true` where possible.
- **Lossy-to-lossy chains** — never re-encode OGG→OGG or MP4→MP4 for
  masters; always from WAV/PNG/AVI source. Stream-copy (`-c copy`)
  only for remux/trim-on-keyframe, never as quality step.
- **Publishing** — no upload/send/spend without Neonyne gate, however
  good the encode. Internal QC files stay internal until asked.

## Step workflow

1. **Probe source** (`ffprobe`) — rate/channels/duration or
   resolution/fps/codec — before any encode; log in ticket/manifest.
2. **Audio master**: WAV → two-pass loudnorm (measure JSON → apply
   measured values) → OGG Vorbis explicit bitrate (music 96–128k,
   ambience 64–96k, long SFX 80–112k) → re-probe + `ebur128` verify.
   Stems: same gain decision for the set, never loudnorm each stem.
3. **Loop safety**: encode whole-file loops only (trim/crossfade done
   in Audacity/SoX first); Blazium import loop on, offset 0, BPM set.
   Verify duration unchanged (±1 frame) after encode.
4. **Capture**: prefer deterministic Blazium `--write-movie`
   (fixed-fps) for trailers/QC; scrcpy/Xvfb for real-device/perf proof.
   Label which — movie frames are not device FPS proof.
5. **Video encode**: H.264 `libx264`, CRF 18–20 review / 20–23 share,
   `yuv420p`, AAC 128–192k, `+faststart`. Pixel-texture look: integer
   scale with `neighbor` for crisp previews; `lanczos` only for
   non-integer trailer scales (check stills, don't assume).
6. **GIF only when asked** and short (≤ ~6 s): fps 12–15, width
   480–640, two-pass palette. Otherwise MP4 (far smaller, has audio).
7. **Verify output** with ffprobe + loudness + extracted stills;
   independent QC; Neonyne verdict gate before anything is "final".

## Exact headless / agent commands

Probe + loudness measure (no file written):

```bash
ffprobe -v error -show_entries stream=codec_name,sample_rate,channels,width,height,r_frame_rate \
  -show_entries format=duration,bit_rate -of default=noprint_wrappers=1 in.wav
ffmpeg -nostats -i capture.mp4 -filter_complex ebur128=peak=true -f null -
ffmpeg -i in.wav -af loudnorm=I=-18:TP=-1:LRA=11:print_format=json -f null -
# read measured_I / measured_TP / measured_LRA / measured_thresh / offset
```

Two-pass loudnorm → OGG master (music example, 112k stereo):

```bash
ffmpeg -i master.wav -af "loudnorm=I=-18:TP=-1:LRA=11:\
measured_I=-21.4:measured_TP=-3.2:measured_LRA=6.0:\
measured_thresh=-31.5:offset=0.12:linear=true" \
  -ar 48000 -c:a libvorbis -b:a 112k mus_briarford_explore_bed.ogg
ffmpeg -nostats -i mus_briarford_explore_bed.ogg \
  -filter_complex ebur128=peak=true -f null -   # verify, don't trust
```

Plain OGG encode (already levelled) / WAV tidy / loop crossfade:

```bash
ffmpeg -i amb_master.wav -c:a libvorbis -b:a 80k amb_briarford_day_01.ogg
ffmpeg -i in.wav -af "silenceremove=start_periods=1:start_threshold=-50dB,afade=t=out:st=1.9:d=0.1" out.wav
ffmpeg -i tail.wav -i head.wav -filter_complex acrossfade=d=0.25:c1=tri:c2=tri join.wav
```

Blazium movie frames → MP4 (deterministic capture route):

```bash
# --write-movie forces fixed-fps; --quit-after = frame count.
# Verify in pinned Blazium 0.9.149; check for .wav audio sidecar, never assume.
tools/blazium/blazium (machine-local, wiped) --headless --path game (historical name Eclipsia-Godot; machine-local, not a current repo path) \
  --write-movie /tmp/movie/frame.png --fixed-fps 60 --quit-after 600
ffmpeg -framerate 60 -i /tmp/movie/frame%08d.png -i /tmp/movie/audio.wav \
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 160k -movflags +faststart -shortest review.mp4
# No audio sidecar? Drop the second -i / -c:a; add music in trailer step.
```

Xvfb / device capture encode, stills, GIF for Neonyne (only when asked):

```bash
ffmpeg -i scrcpy_record.mp4 -c:v libx264 -crf 20 -preset medium \
  -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart share.mp4
ffmpeg -ss 5 -i review.mp4 -frames:v 1 -q:v 2 still_5s.png
ffmpeg -ss 2 -t 4 -i review.mp4 -filter_complex \
  "fps=12,scale=540:-1:flags=neighbor,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=sierra2_4a" \
  preview.gif
```

Trailer concat (same codec/resolution segments) + fade/loudness:

```bash
printf "file 'seg1.mp4'\nfile 'seg2.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy trailer_raw.mp4
ffmpeg -i trailer_raw.mp4 -af loudnorm=I=-16:TP=-1:LRA=11 \
  -c:v copy -c:a aac -b:a 192k -movflags +faststart trailer.mp4
```

## Gotchas

- **`loudnorm` upsamples to 192 kHz internally** — always set `-ar`
  on output (48000) or files balloon and rates drift from project rate.
- **Single-pass loudnorm = dynamic compression**; two-pass measured +
  `linear=true` is the master route. If linear falls back to dynamic
  (LRA/TP constraints), report it — don't silently ship pumped audio.
- **LUFS target is a mix target** (−18 ±2 proposal over play), not a
  per-file stamp; normalising every SFX/stem to −18 destroys balance
  and headroom. Trailer/share loudness (−16) ≠ in-game mix loudness.
- **OGG bitrate is approximate** (Vorbis VBR); verify duration/loop
  after encode. `-q:a` quality scale alternative: q2≈96k, q3≈112k,
  q4≈128k — pick one convention per project, record in manifest.
- **`--write-movie` ≠ device proof**: fixed-fps renderer frames prove
  look/content, not POCO FPS/touch/thermal. Device verdicts need
  scrcpy/device capture + Neonyne gate. Verify flag behaviour and any
  audio sidecar in pinned Blazium 0.9.149 before relying on it.
- **GIF bloat/banding** without palette pass; pixel art + dither can
  shimmer — check frames. MP4 preferred; GIF only on request.
- **Colour/scale**: `yuv420p` required for phone/browser playback;
  non-integer `neighbor` scaling makes pixel textures uneven, lanczos
  softens them — extract stills and compare, record choice.
- `-ss` before `-i` = fast keyframe seek; after `-i` = frame-accurate
  (re-encode). Wrong placement = wrong trailer cut, silently.

## QC checklist (PASS / FAIL / NOT RUN)

- [ ] Source probed; encode from master (WAV/PNG/AVI), no lossy chain
- [ ] OGG: bitrate/rate/channels/duration verified; loop intact in-engine
- [ ] Loudness verified on output (`ebur128`): ≈ target LUFS, ≤ −1 dBTP
- [ ] Two-pass linear loudnorm used or fallback explicitly reported
- [ ] MP4: H.264/yuv420p/AAC/faststart; stills checked; audio in sync
- [ ] GIF (if asked): palette pass, size sane, no shimmer/banding FAIL
- [ ] Capture labelled movie-frames vs device; no FPS claim from movie
- [ ] Nothing sent/published without Neonyne go
- [ ] **Listening/viewing verdict — NOT RUN, Neonyne gate**
- [ ] Independent QC (maker ≠ checker) before "final"

## Verdict

~~**KEEP — encode/loudness/capture/trailer backbone.** The only LUFS-~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
honest tool in the set and the route from masters/frames to shippable
OGG and reviewable MP4/GIF. Discipline required: two-pass loudnorm,
explicit `-ar`, whole-file loops, no MP3 loops, no publish without gate.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (9.1, capture/encode),
  `workflows/14-audio-music.md` §§5, 7–9;
  `ffmpeg -encoders/-filters` verified locally for this playbook
- Godot/Blazium command line (`--write-movie/--fixed-fps/--quit-after`):
  https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html
- Godot/Blazium audio import (OGG/WAV/MP3 trade-offs):
  https://docs.godotengine.org/en/4.4/tutorials/assets_pipeline/importing_audio_samples.html
- FFmpeg loudnorm two-pass practice:
  https://dev.to/javidjamae/ffmpeg-loudnorm-filter-ebu-r128-loudness-normalization-guide-15d4
