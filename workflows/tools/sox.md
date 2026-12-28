# SoX Playbook — Batch Trim / Convert / Level / Stat

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Eclipsia: 3D isometric, pixel-texture, **mobile-only Android**,
> Blazium/Godot + GDScript, agents headless. Design authority:
> [../14-audio-music.md](../14-audio-music.md). Siblings:
> [lmms.md](lmms.md) · [audacity.md](audacity.md) ·
> [jsfxr.md](jsfxr.md) · [ffmpeg.md](ffmpeg.md).
> **Listening verdict = Neonyne gate.** SoX proves numbers, never taste:
> PASS/FAIL on measurements, listening NOT RUN until Neonyne hears it.

## Version / path / licence

| Item | Value (local, `tools/APPS.md (machine-local record, wiped/not in repo)`) |
|---|---|
| Version | **14.4.2** (`14.4.2+git20190427-5build1`, Ubuntu noble debs extracted user-local; upstream last release 2015 — stable, frozen feature set) |
| Path | `tools/bin/sox (machine-local, wiped)` **wrapper** → `tools/sox/rootfs/ (machine-local, wiped)` (2.9 MB, no system install) |
| Licence | GPL-2.0 / LGPL-2.1 (per APPS.md); output is ours |
| Plugins | `sox/rootfs/usr/lib/x86_64-linux-gnu/sox/libsox_fmt_*.so`: vorbis, mp3, flac, opus, wavpack, amr, caf, sndfile, … |
| Verified | synth WAV → `stat`/OGG/MP3/FLAC conversions (APPS.md); `--help` format/effect list re-checked for this playbook |

## Eclipsia use

- **Batch audio workhorse**: trim silence, fades, peak-normalise to
  headroom, resample/rechannel, convert WAV↔OGG/FLAC, split/concat/mix.
- **Measurement**: `stat`/`stats` peak, RMS, DC offset (midline), rough
  frequency; `--i` header info. Feeds manifest + validator (playbook
  14 §9.3: rate/channels/duration/loop/stem-length checks).
- **Cleaning jsfxr/LMMS/CC0 renders** at scale: high-pass, DC shift,
  noise profile/reduction, splice crossfades for loop repair.
- **Test signals**: `synth` tones/noise for bus/latency/loop checks.
- Spectrograms (`spectrogram`) as QC evidence images when needed.

## When NOT to use SoX

- **Loudness (LUFS/EBU R128)** — SoX has no LUFS effect; `norm` is
  peak-only. Loudness measure/normalise = ffmpeg `ebur128`/`loudnorm`.
- **MP3 loops** — plugin exists, still forbidden: encoder padding
  breaks seamless loops (playbook 14 §7). Music/ambience → OGG Vorbis,
  short SFX → WAV (Blazium QOA import).
- **Opus encoding** — **Opus is read-only in SoX** (normal upstream);
  decode `.opus` → WAV here, encode Opus only via ffmpeg if ever needed
  (Blazium imports WAV/OGG/MP3, so shipped Opus is not a route anyway).
- **Composing/editing by ear** — LMMS composes, Audacity fixes one file.
- **Final OGG master encode** — prefer ffmpeg `libvorbis` with explicit
  bitrate after loudness QC; SoX OGG is fine for previews/batch SFX.
- Anything needing the system `sox` — always the wrapper (below).

## Step workflow

1. **Probe first**: `sox --i file` + `sox file -n stat` before touching
   a batch; record rate/channels/peak/RMS/DC in the ticket/manifest.
2. **Dry-run one file**, stat the output, then loop the folder. Never
   batch-overwrite masters: write to `out/` with final naming
   (playbook 14 §9.1), keep `_source/` masters untouched.
3. **Chain order**: trim/silence → clean (highpass/dcshift/noisered) →
   fade → gain/norm last. Effects apply left-to-right after the output
   filename; file options (`-r -b -c -e -t -v`) go **before** the file
   they modify.
4. **Levels**: `norm -1` (peak −1 dBFS headroom) max; do not normalise
   every SFX to 0 dB or mix relationships die. Relative levels are a
   mix decision (playbook 14 §5), verified by LUFS in ffmpeg.
5. **Convert**: WAV masters → OGG (music/ambience/long SFX) or keep WAV
   (short/positional SFX, mono). One project rate (48 kHz proposal).
6. **Validate batch**: stat every output, assert duration/rate/channels,
   stem sets sample-identical, loop files click-checked in-engine.

## Exact headless / agent commands

Always the wrapper — it recreates the `~/.soxfmt` plugin symlink and
sets `LD_LIBRARY_PATH` (see Gotchas):

```bash
SOX=tools/bin/sox (machine-local, wiped)
$SOX --version
$SOX --i in.wav                      # header info (soxi equivalent)
$SOX in.wav -n stat                  # peak/RMS/DC/duration to stderr
$SOX in.wav -n stats                 # per-channel stats incl. peak dB
```

Trim / silence / fades / loop repair:

```bash
$SOX in.wav out.wav trim 0.05 2.0            # start 0.05s, length 2.0s
$SOX in.wav out.wav trim 0 =48000s           # first 48000 samples exactly
$SOX in.wav out.wav silence 1 0.1 0.1% reverse silence 1 0.1 0.1% reverse
                                             # strip head+tail silence only
$SOX in.wav out.wav fade 0.005 -0 0.01       # 5ms in, 10ms out, no trim
$SOX a.wav b.wav loop.wav splice -q 31.5,0.25  # equal-power crossfade join
$SOX in.wav out.wav pad 0.1 0.1              # pad silence (stinger pre-delay)
```

Level / clean / convert / batch:

```bash
$SOX in.wav out.wav norm -1                  # peak to -1 dBFS
$SOX --norm in.wav out.wav                   # guard + normalise to 0 (avoid for masters)
$SOX in.wav out.wav highpass 40 dcshift 0    # rumble/DC clean
$SOX in.wav -n trim 0 0.5 noiseprof noise.prof   # profile BEFORE noisered
$SOX in.wav out.wav noisered noise.prof 0.21     # gentle; A/B vs master
$SOX in.wav -r 48000 -b 16 -c 1 out.wav rate -v  # mono 48k 16-bit SFX
$SOX in.wav out.ogg                          # OGG Vorbis (preview/batch)
$SOX in.opus out.wav                         # Opus decode (read-only format)
for f in raw/*.wav; do $SOX "$f" "out/$(basename "$f")" \
  silence 1 0.05 0.1% reverse silence 1 0.05 0.1% reverse \
  fade 0.003 -0 0.008 norm -3; done          # batch SFX tidy, -3 dB peak
```

Mix / concat / test tone / spectrogram:

```bash
$SOX -m bed.wav perc.wav mix.wav gain -n -1  # mix stems, then headroom
$SOX part1.wav part2.wav joined.wav          # concatenate (default)
$SOX -n -r 48000 -c 2 tone.wav synth 1 sine 440 gain -12
$SOX in.wav -n spectrogram -o spec.png       # QC evidence image
$SOX -R in.wav out.wav synth pinknoise       # -R = deterministic random
```

## Gotchas

- **Wrapper or nothing**: bare `rootfs/usr/bin/sox` misses plugins —
  libsox's compiled plugin path was patched to `~/.soxfmt`, and
  `tools/bin/sox` recreates that symlink + `LD_LIBRARY_PATH` each run.
  "Format not recognised" for ogg/mp3/flac/opus = wrapper bypassed or
  symlink stale; re-run via wrapper, don't reinstall.
- **Opus read-only**; **no MP3 loops** despite MP3 plugin present;
  MP3 decode is fine for salvaging a CC0 source to WAV master.
- **`silence` syntax is cryptic**: `silence 1 0.1 0.1% -1 0.5 1%` also
  removes *internal* silences — that destroys intentional rests/pauses
  in music/dialogue ticks. Default to the head/tail `reverse` trick;
  internal-silence removal needs a named reason.
- **`norm` is peak, not loudness**; `--norm`/`-G` guard uses temp files
  (disk). Batch-normalising to 0 dB = clipping risk after OGG encode
  and flat mix. Headroom −1 to −3 dB, LUFS via ffmpeg.
- **Dither**: SoX dithers on bit-depth reduction by default; `-D`
  disables. Dither once at final 16-bit export, not every intermediate.
- **Effect/file-option position matters** (options before their file,
  effects after output, left-to-right). `trim` before `noiseprof`, etc.
- **Frozen upstream (2015)**: no LUFS, no modern codecs beyond plugins,
  `loudness` effect is a perceptual EQ-ish filter, not R128. Don't
  invent flags; `$SOX --help-effect <name>` is ground truth locally.
- `compand`/`reverb`/`chorus` bake decisions into files — prefer
  in-engine buses (playbook 14 §5.2); bake only with a ticket reason.

## QC checklist (PASS / FAIL / NOT RUN)

- [ ] Wrapper used (`tools/bin/sox --version` = 14.4.2); plugins load
- [ ] Inputs probed (`--i` + `stat`) before batch; masters untouched
- [ ] Outputs: rate/channels/duration asserted for every file
- [ ] Peak ≤ −1 dBFS, DC ≈ 0, no clipped samples in `stats`
- [ ] Silence trim did not eat transients/rests (duration delta sane)
- [ ] No MP3 loops, no Opus encode attempted; OGG/WAV per §7 table
- [ ] Stem sets sample-identical length; loop joins checked in-engine
- [ ] **Listening verdict — NOT RUN, Neonyne gate**
- [ ] Independent QC (maker ≠ checker) before "final"

## Verdict

~~**KEEP — batch trim/convert/stat workhorse.** The only truly~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
agent-native audio tool in the set: scriptable, deterministic (`-R`),
fast. Limits are clear and routed: LUFS/final encode → ffmpeg,
surgical edits → Audacity, compose → LMMS, synth SFX → jsfxr.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (wrapper/plugin patch, Opus
  read-only, verified conversions), `workflows/14-audio-music.md` §§5, 7, 9
- SoX 14.4.2 manual (effects, silence/stat/norm/splice):
  https://shellcrate.app/commands/sox/sox/
- SoX changelog (Opus reading added, 14.4.2 2015):
  https://git.kaki87.net/sox_ng/sox_ng/raw/commit/119872ef0f59fe96c0683acc3846c2593bb88566/ChangeLog
- Local ground truth: `tools/bin/sox (machine-local, wiped) --help`,
  `--help-effect <name>`, `--help-format <name>`
