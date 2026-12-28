# Audacity Playbook — Edit, Clean & Loop-Fix (Single Files)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Eclipsia: 3D isometric, pixel-texture, **mobile-only Android**,
> Blazium/Godot + GDScript, agents headless. Design authority:
> [../14-audio-music.md](../14-audio-music.md). Siblings:
> [lmms.md](lmms.md) · [sox.md](sox.md) · [jsfxr.md](jsfxr.md) ·
> [ffmpeg.md](ffmpeg.md).
> **Listening verdict = Neonyne gate.** Agents measure/report
> PASS/FAIL/NOT RUN; only Neonyne says it sounds right.
> ⚠️ **Correction to playbook 14 §8:** it says Audacity "batch macros" —
> **Audacity 4.0.x has no Macro Manager and no scripting pipe**
> (official 4.0.0 release notes). Batch work routes to SoX/ffmpeg.

## Version / path / licence

| Item | Value (local, `tools/APPS.md (machine-local record, wiped/not in repo)`) |
|---|---|
| Version | **4.0.2** (Qt rebuild; `.aup4` project format, one-way from `.aup3`) |
| Path | `tools/apps/Audacity.AppImage (machine-local, wiped)` (71 MB, portable) |
| Licence | GPL-3.0 (output is ours; plugin/sample licences logged separately) |
| Missing in 4.0.x | **Macro Manager, scripting pipe (`mod-script-pipe`), Mixer, Time Tracks, Note/MIDI tracks, VAMP/LADSPA hosting, Play-at-speed** |
| Verified | `--version` headless per APPS.md (needs `libs/` libEGL via `LD_LIBRARY_PATH`) |

## Eclipsia use

- **Surgical single-file editing**: trim heads/tails, remove clicks,
  crossfade loop points, repair LMMS/jsfxr/CC0 renders, fade ends.
- **Cleaning**: DC-offset removal, gentle high-pass, two-pass Noise
  Reduction (profile from noise-only stretch), de-click where needed.
- **Loop-fix**: make ambience/music loops seamless before OGG encode —
  crossfade tail into head, zero-crossing cuts, verify by looping.
- Waveform/spectrogram **inspection** of a suspect file (clipping,
  silence, DC, phase) when numbers alone don't explain it.
- Export **WAV master** only; final OGG/loudness via ffmpeg.

## When NOT to use Audacity

- **Batch processing** — no macros/scripting in 4.0.2. Folder-scale
  trim/convert/normalise/stat = [SoX](sox.md); loudness/encode =
  [ffmpeg](ffmpeg.md). Do not write macro instructions for 4.0.2, and do
  not enable any scripting pipe (absent here; in Audacity 3 it weakens
  security — anything that can write the pipe controls Audacity).
- **Composing / MIDI / virtual instruments** — not a DAW; use
  [LMMS](lmms.md).
- **Final encode** — no MP3 loops ever (encoder padding); OGG shipped
  files come from ffmpeg `libvorbis` after loudness QC.
- **Unattended agent pipelines** — Audacity 4.0.2 is GUI-first with no
  supported headless edit CLI; an agent step that "runs Audacity" must
  be a GUI session under Xvfb with screenshot proof, or it is NOT RUN.
  Prefer the equivalent SoX/ffmpeg command whenever one exists.
- Installing Audacity 3.x for macros — only via a tools ticket +
  Neonyne approval; current pipeline does not need it.

## Step workflow

1. **Copy, never edit the only master.** Work on
   `<name>_edit.wav`; keep LMMS/jsfxr/CC0 source + provenance.
2. **Inspect**: import, check sample rate (project rate, 48 kHz
   proposal), channels (positional SFX mono, music/ambience stereo),
   clipping, DC offset, head silence (transient must be at file start
   for combat/UI SFX — latency, playbook 14 §7).
3. **Clean in order**: trim → DC/high-pass → noise reduction (lightest
   settings that work; profile ≥ ~0.05 s noise-only) → de-click →
   fades. Creative FX last, corrective first.
4. **Loop-fix** (loops only): duplicate file end-to-end, crossfade the
   join (equal-power, 50–500 ms for beds, shorter for music), cut at
   zero crossings, then loop-play the join region repeatedly. Head and
   tail must match in level/spectrum or the loop pulses.
5. **Level**: leave headroom (peak ≤ −1 dBFS pre-master); do **not**
   peak-normalise every file to 0 dB — loudness is set at master/bus
   stage (playbook 14 §5), baked normalise destroys mix relationships.
6. **Export WAV** (16-bit, project rate; 32-bit float only as
   intermediate master), then SoX stat + ffmpeg loudness/OGG route.
7. **In-engine loop test** in Blazium (loop on, offset 0) + manifest row.

## Exact headless / agent commands

Launch / version (AppImage recipe from APPS.md; Audacity needs the
portable `libEGL` in `apps/libs/`):

```bash
cd tools/apps (machine-local, wiped)
mkdir -p .tmp .home
TMPDIR=$PWD/.tmp HOME=$PWD/.home QT_QPA_PLATFORM=offscreen \
LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  ./Audacity.AppImage --appimage-extract-and-run --version
rm -rf .tmp .home
```

GUI session for surgical edit (agent-driven, screenshot proof required;
offscreen cannot be screenshotted usefully — use Xvfb):

```bash
cd tools/apps (machine-local, wiped) && mkdir -p .tmp .home
TMPDIR=$PWD/.tmp HOME=$PWD/.home \
LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  xvfb-run -a ./Audacity.AppImage --appimage-extract-and-run input.wav
rm -rf .tmp .home   # after session ends
```

There is **no** supported `audacity --batch/--macro/--script` route in
4.0.2 — the agent equivalents for the same operations:

```bash
SOX=tools/bin/sox (machine-local, wiped)
$SOX in.wav out.wav trim 0.05 -0.02 fade 0.005 -0 0.01   # trim+fades
$SOX in.wav out.wav highpass 40 dcshift 0 norm -1        # clean+headroom
ffmpeg -i in.wav -af loudnorm=I=-18:TP=-1:LRA=11:print_format=json -f null -
```

## Gotchas

- **Macros/scripting absent in 4.0.2** (returning in a future release
  per upstream; 4.1 beta reports are not our pinned build). Any old
  Audacity-3 macro tutorial will fail here — route batch to SoX/ffmpeg.
- **`.aup4` is one-way**: converting an `.aup3` leaves the original
  intact but the converted project cannot go back. Ship WAV/OGG, never
  rely on `.aup4` as the only source; keep LMMS project + WAV master.
- **Noise Reduction damages**: heavy settings = watery/musical artefacts,
  worst on crystal/quiet ambience. Lowest effective settings, compare
  before/after, keep unprocessed master. Profile must be noise-only.
- **Normalize ≠ loudness**: peak-normalising SFX/music individually
  breaks relative mix and phone-speaker balance; measure LUFS in ffmpeg.
- **Export defaults**: check rate/bit-depth/channels on every export;
  dither only on final bit-depth reduction, never repeatedly.
- **AppImage hygiene**: TMPDIR/HOME in workspace, `LD_LIBRARY_PATH` for
  libEGL, delete `.tmp .home` after (≈1.3 GB extraction cache).
- GUI automation without screenshot proof = NOT RUN, not PASS.

## QC checklist (PASS / FAIL / NOT RUN)

- [ ] Source master preserved; edit is a copy; provenance in manifest
- [ ] Rate/channels match spec (mono positional SFX, stereo beds/music)
- [ ] Head transient tight, no unintended silence; tail fade click-free
- [ ] DC offset ≈ 0, peak ≤ −1 dBFS, no clipping (`sox stat`)
- [ ] Loop join seamless over ≥4 repeats in-engine — else FAIL
- [ ] Noise reduction artefacts checked vs master (numbers + spectrogram)
- [ ] Exported WAV re-probed with ffprobe; OGG via ffmpeg route only
- [ ] **Listening verdict — NOT RUN, Neonyne gate** (incl. phone speaker)
- [ ] Independent QC (maker ≠ checker) before "final"

## Verdict

~~**KEEP — surgical edit/clean/loop-fix only.** Valuable waveform editor,~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
but 4.0.2 is **not** a batch/headless tool: no macros, no scripting
pipe, no edit CLI. Pipeline rule: Audacity fixes one file by hand;
SoX/ffmpeg do everything repeatable. Revisit if a future pinned
Audacity restores macros — verify in that build, don't assume.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)`, `workflows/14-audio-music.md` §§5, 7–9
- Audacity 4.0.0 release notes (Macro Manager/scripting pipe not
  available, `.aup4`): https://www.audacityteam.org/changelog/4.0.0/
- Audacity manual, Macros (Audacity 3 feature, for contrast):
  https://manual.audacityteam.org/man/macros.html
- Audacity manual, Scripting (pipe security caveats):
  https://manual.audacityteam.org/man/scripting.html
