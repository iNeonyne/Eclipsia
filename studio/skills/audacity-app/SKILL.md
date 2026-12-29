---
name: audacity-app
description: >
  Audacity app operation for Eclipsia: installed 4.0.2 AppImage route, waveform editing,
  selection/trim/fade, noise reduction, EQ/compression/reverb effects, macros/batch,
  labels and export for game SFX/ambience cleanup. Use when editing audio in Audacity
  itself. Not loudness/encode pipelines (eclipsia-audio-tools, ffmpeg first), not
  composition (lmms-app / eclipsia-music-composition), not bus design (audio-design).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Audacity app (Eclipsia local)

> Candidate ≠ done: licence PASS + independent QC + integration + user listening verdict.
> ffmpeg CLI first for anything scriptable; Audacity is for waveform surgery filters
> can't express. Verified locally 2026-12-30; see SOURCE.md.

## Installed truth
- **Audacity 4.0.2** (GPL, free), official GitHub release AppImage
  `audacity-linux-4.0.2-x86_64.AppImage` (71 MB, sha256 `a5f8787a…` verified vs official
  CHECKSUMS.txt), extracted at `~/workspace/tools/audacity/squashfs-root/`, wrapper
  `~/workspace/tools/bin/audacity` (xvfb when no DISPLAY; LD_LIBRARY_PATH to
  `~/workspace/tools/audacity/libs/` mesa libEGL/libgbm copied from Tiled bundle —
  VM has no system libEGL, without it the binary fails to load).
- Smoke PASS 2026-12-30: `audacity --version` = Audacity4 4.0.2; `--help` lists options;
  headless GUI launch imported a WAV successfully (libsndfile) and stayed running.
  Human GUI editing/listening NOT RUN. Config: `~/.config/audacity4/`.
- AppImage portable options (`install/update/remove/check-depends`) — do NOT use
  `install`/`update`: keep the pinned extracted copy under `~/workspace/tools/`.

## When to use it (and when not)
- Use: visual trim to zero crossings, click/pop repair, fade shaping, spectral cleanup,
  noise-profile reduction on recordings, aligning layered SFX (blade transient/body/tail),
  checking loop seams zoomed-in, label tracks for cue points.
- Don't use for: batch convert/trim/normalise/loudness (ffmpeg, `eclipsia-audio-tools`),
  composing music (`lmms-app`), mixing buses in-engine (`audio-design`/`blazium-audio`).
  If a macro would do it, a script probably should — reproducible beats manual.

## Editing discipline
- Work on a copy; keep original + licence line. Project format `.aup4` (4.x) — save
  project beside exported WAV when edits are non-trivial, so they are reproducible.
- Select at zero crossings (Select > At Zero Crossings) before cut/trim; short fades
  (5–20 ms) on every cut edge to kill clicks; never fade loop heads/tails that carry timing.
- Effects are destructive in Audacity: duplicate track before Noise Reduction / EQ /
  Compressor / Reverb / Change Pitch-Tempo, compare A/B, keep the better, note settings.
  Noise Reduction: get profile from true silence only; over-reduction = underwater artefacts.
- Amplify/Normalize here is peak-only — final loudness is two-pass ffmpeg loudnorm
  (music/ambience) or peak ceiling + ear (short SFX, never loudnorm one-shots).
- Labels (Ctrl+B) for loop points/cue markers; export labels with the asset notes.
- Macros (Tools > Macros) for repeated cleanup chains on a set; record macro name +
  parameters in the asset notes, or prefer ffmpeg for full reproducibility.

## Export for game
- SFX: WAV 44100 Hz 16-bit mono (stereo only if spatial identity needs it).
- Music/ambience masters: WAV stereo, then OGG encode + seam re-check via ffmpeg.
- Export range/selection explicitly; re-probe exported file (duration/rate/channels),
  loop-test seams 10x, mono + low-volume phone check, then integrate + QC + verdict.
  Report NOT RUN for any step not done; an exported file is not a PASS.
