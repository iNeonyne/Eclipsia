---
name: lmms-app
description: >
  LMMS app operation for Eclipsia: installed 1.2.2 AppImage route, Song/Beat+Bassline/Piano
  Roll/FX Mixer/Automation editors, native instruments, .mmp/.mmpz projects, MIDI/Hydrogen
  import, headless render/rendertracks stems and exact-bar loops. Use when composing or
  rendering in LMMS itself. Not motif/cue design (eclipsia-music-composition), not
  loudness/encode pipelines (eclipsia-audio-tools), not bus design (audio-design).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# LMMS app (Eclipsia local)

> Candidate ≠ done: licence PASS + independent QC + integration + user listening verdict.
> Verified locally 2026-12-30; see SOURCE.md. Chapter 1 first, one crystal blade, shards
> on attack only — music must not imply idle crystals.

## Installed truth
- **LMMS 1.2.2** (GPL-2.0-or-later, free), official GitHub release AppImage
  `lmms-1.2.2-linux-x86_64.AppImage` (92 MB, sha256 `6cdc45a0…`), extracted at
  `~/workspace/tools/lmms/squashfs-root/`, wrapper `~/workspace/tools/bin/lmms`
  (xvfb when no DISPLAY; injects `--allowroot`, VM runs as root — without it LMMS refuses).
- Smoke PASS 2026-12-30: `lmms --version` = 1.2.2 (Qt 5.9.7); headless
  `lmms render <shorties/DirtyLove.mmpz> -o /tmp/lmms-smoke.wav -f wav` → 92.2 s
  44100 Hz stereo WAV. GUI composing/listening NOT RUN.
- Harmless noise: Carla-not-installed + libkmod/Jack warnings. Carla/VST rack plugins
  will NOT load (no Carla) — do not build cues on VST/Carla; native instruments only.
- This is the latest *stable* release (2020); do not silently swap to nightly/alpha.

## Editors (what each is for)
- **Song Editor**: arrangement timeline; tracks, patterns, tempo/time-sig, loop region.
  One project per cue family, shared tempo/key across explore/tension/combat layers.
- **Beat+Bassline Editor**: step-sequenced drums/bass patterns placed in Song Editor.
- **Piano Roll**: note editing per pattern — motif statements, velocity, pitch bend.
  Keep motif notes exact to the music bible (`eclipsia-music-composition`).
- **FX Mixer**: channel strips + LADSPA/native effects (EQ, delay, reverb, compressor).
  Route each adaptive layer to its own mixer channel so stems match in-game layers.
- **Automation Editor**: tempo, volume, filter, pan curves — bake swells into the layer,
  not into the full mix, so crossfades stay clean.
- **Controller Rack / LFO**: modulation only when it survives stem export; check rendered
  stem, not just GUI playback.

## Native instruments (prefer these, licence-clean route)
TripleOscillator (general synth), ZynAddSubFX (pads/strings, own UI), LB302 (acid bass),
Monstro/Watsyn/Organic/OpulenZ/Nescaline/SID/BitInvader (character/retro — use sparingly,
chiptune timbre can clash with Cainos-era art), Kicker (kick synth), AudioFileProcessor
(samples), SF2 Player (SoundFonts), Patman/GigPlayer. Presets/samples/SoundFonts carry
their own licences — every shipped sound needs a licence line; bundled ≠ licensed.
Record instrument + preset + tweaks per track so the cue is reproducible.

## Projects & interchange
- Prefer **`.mmp`** (plain XML, diffable, repo-friendly) over `.mmpz` (compressed).
  `lmms dump in.mmpz` prints XML; `lmms upgrade in [out]` migrates old projects.
- Import: `lmms --import file.mid` (MIDI; `-e` exits after import), Hydrogen files too.
  Export MIDI from Piano Roll tracks when a motif must move to another tool.
- Keep in repo: `.mmp`, MIDI, stem list, licence lines. Rendered WAV = candidate master.

## Headless render (agent path)
```bash
export PATH="$HOME/workspace/tools/bin:$PATH"
lmms render cue.mmp -o cue.wav -f wav -s 44100 -l        # -l loop: stop at song end, no tail
lmms rendertracks cue.mmp -o stems/ -f wav -s 44100       # one file per track = adaptive layers
lmms render cue.mmp -o cue.ogg -f ogg -b 192              # formats wav|flac|ogg|mp3
```
- Exact-bar loops: set song length to bars×beats, render with `-l`, then verify duration
  = bars×beats×60/BPM and loop the *encoded* file (OGG padding breaks seams) via
  `eclipsia-audio-tools`. Reverb tails: wrap tail into loop head or separate layer.
- Render full mix AND stems; stems at same start/length so Blazium layers sync.
- After render: ffprobe + two-pass loudnorm + seam test (`eclipsia-audio-tools`),
  integrate (`blazium-audio`), independent QC, user listening verdict. Mark NOT RUN honestly.
