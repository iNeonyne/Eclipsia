# LMMS Playbook — Compose, Headless Render, Stems & Loops

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Eclipsia: 3D isometric, pixel-texture, **mobile-only Android**,
> Blazium/Godot + GDScript, agents headless. Design authority:
> [../14-audio-music.md](../14-audio-music.md) (state table, palette,
> loudness, naming, manifest). This file is *how to run LMMS*, never new
> canon. Siblings: [audacity.md](audacity.md) · [sox.md](sox.md) ·
> [jsfxr.md](jsfxr.md) · [ffmpeg.md](ffmpeg.md).
> **Listening verdict = Neonyne gate.** Agents render/measure/report
> PASS/FAIL/NOT RUN; only Neonyne says it sounds right.

## Version / path / licence

| Item | Value (local, `tools/APPS.md (machine-local record, wiped/not in repo)`) |
|---|---|
| Version | **1.2.2** (old stable; do not assume 1.3-alpha features) |
| Path | `tools/apps/LMMS.AppImage (machine-local, wiped)` (92 MB, portable, no sudo) |
| Licence | GPL-2.0-or-later (free; output/music is ours — check any sample/SoundFont licence separately, log provenance in manifest per playbook 14 §9.3) |
| Project files | `.mmp` = XML (agent-diffable), `.mmpz` = compressed XML |
| Verified | `--version` headless per APPS.md; render flags per upstream man page |

## Eclipsia use

- **Compose** all Chapter 1 music: Briarford day/explore beds, tension,
  combat, sanctuary, dialogue-thinned variants, boss, stingers
  (playbook 14 §3.2 state table — write the state table before notes).
- Pattern/piano-roll writing, built-in synths (TripleOscillator, ZynAddSubFX,
  Sf2 player), Beat+Bassline for frame-drum/heartbeat percussion.
- **Render stems/loops to WAV masters**, encode OGG Vorbis afterwards
  (ffmpeg, [ffmpeg.md](ffmpeg.md)). Adaptive playback is **in-engine**
  (Blazium `AudioStreamSynchronized` vertical layers +
  `AudioStreamInteractive` horizontal segments + buses), never in LMMS.
- One tonic/mode family per region set; Elyra motif clean at sanctuary,
  fragmented in explore, detuned under corruption (playbook 14 §2).

## When NOT to use LMMS

- **Recording/editing audio** — recording is not LMMS 1.2.2's strength;
  clean/loop-fix in [Audacity](audacity.md), batch in [SoX](sox.md).
- **Final OGG encode / loudness** — render WAV master, measure/encode
  with ffmpeg `loudnorm`/`ebur128` + `libvorbis`. LMMS OGG/MP3 export
  exists but bypasses loudness QC; **never MP3 for loops** (encoder
  padding breaks seamless loop, playbook 14 §7).
- **One-shot SFX synthesis** — crystal/UI ticks start in
  [jsfxr](jsfxr.md) or LMMS synths rendered as short WAV, then cleaned.
- **Adaptive logic** — no LMMS automation substitutes for the engine
  state machine, hysteresis, or bus ducking (playbook 14 §3/§5).
- Paid sample packs / generative-music services — spend+licence gate,
  explicit Neonyne approval only.

## Step workflow

1. **Spec first** (from playbook 14): state, BPM, bars, key/mode, layers
   (bed/pulse/perc/lead), loop length 32–64 s proposal, naming
   `mus_<region>_<state>[_<layer>]_<bpm>bpm_<bars>bar`.
2. **Author** the `.mmp` (GUI under Xvfb if a human/agent session needs
   it, or by editing/copying a known-good `.mmp` XML template — always
   render-test after any XML edit; never hand-write a project from zero
   blind). Keep one project per music set so stems share tempo/range.
3. **Render stems** with `rendertracks` (one file per track) or render
   layer groups by muting — same session range for every stem, **no
   per-stem trim**. Stems must be sample-identical length/start-aligned.
4. **Loop render** with `-l/--loop`: stops exactly at song end. Design
   reverb/delay tails to wrap (tail of last bar = head of first) or
   render 2 loops and crossfade-fix in Audacity/SoX; a cut tail clicks.
5. **Master**: WAV → ffmpeg loudness measure (target ≈ −18 LUFS ±2
   integrated over representative play, ≤ −1 dBTP; per-file stems are
   *not* each −18 LUFS — playbook 14 §5.1) → OGG 96–128 kbps stereo.
6. **Import to Blazium**: OGG loop on, loop offset 0 (whole-file loop),
   BPM/beat-count/bar-beats set for `AudioStreamInteractive` transitions
   (unset BPM silently degrades to immediate switching). Test loop
   **in-engine**, not only in LMMS.
7. **Manifest row** per shipped file (playbook 14 §9.3) + independent QC.

## Exact headless / agent commands

AppImage recipe (APPS.md — `/tmp` is only 512 MB, extraction fills it;
LMMS refuses root, hence `--allowroot`):

```bash
cd tools/apps (machine-local, wiped)
mkdir -p .tmp .home
run_lmms() {
  TMPDIR=$PWD/.tmp HOME=$PWD/.home QT_QPA_PLATFORM=offscreen \
  LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
    ./LMMS.AppImage --appimage-extract-and-run --allowroot "$@"
}
run_lmms --version
```

Render one mix / loop (WAV master, 48 kHz project rate proposal —
confirm Blazium project rate before locking, playbook 14 §7):

```bash
# -l = loop render (stop exactly at song end), -a = 32-bit float,
# -i sincbest = best interpolation, -s samplerate (44100–192000)
run_lmms render project.mmpz -l -a -i sincbest -s 48000 \
  -f wav -o (machine-local, wiped) .../mus_briarford_explore_bed_96bpm_16bar_master.wav
rm -rf .tmp .home   # extraction cache ~1.3 GB if left
```

Render stems (output must be an **existing directory**):

```bash
mkdir -p stems/
run_lmms rendertracks project.mmpz -l -a -i sincbest -s 48000 \
  -f wav -o stems/
```

Inspect / convert project XML (diff, review, template surgery):

```bash
run_lmms dump project.mmpz > project.xml   # MMPZ -> XML on stdout
run_lmms upgrade old.mmp new.mmp           # migrate old project format
```

Direct OGG only for quick internal preview (not shipped master route):
`run_lmms render p.mmpz -l -f ogg -b 128 -o preview.ogg`
(`-b` = OGG bitrate kbit/s, default 160). Never `-f mp3` for loops.

Verify stems are sample-identical before engine import:

```bash
for f in stems/*.wav; do ffprobe -v error -show_entries \
  stream=sample_rate,channels -show_entries format=duration \
  -of csv=p=0 "$f"; done
tools/bin/sox (machine-local, wiped) stems/bed.wav -n stat   # peak/RMS/DC check
```

## Gotchas

- **`--allowroot` is mandatory** on this VM (root user); without it LMMS
  refuses to start. Always the TMPDIR/HOME/offscreen recipe above;
  clean `.tmp .home` after, or disk fills.
- **1.2.2 is old**: no modern DAW conveniences, weak audio recording,
  some plugins (VST via VeSTige/Wine) are unreliable headless — prefer
  built-in synths + licence-clean SoundFonts; a project that only renders
  on one agent's plugin set is not reproducible. Record synth/preset/
  SoundFont + licence in the manifest.
- **`rendertracks` renders tracks, not mixer buses** — bus effects/
  sends may not be baked per stem as expected; verify stem content by
  stat/spectrogram, and design layers as tracks if stems must carry FX.
- **Loop tail truncation**: `-l` cuts at song end; long reverb tails
  click or vanish. Wrap tails in composition or crossfade in Audacity.
- **Sample-rate drift**: mixed stem rates invite resampling/loop drift.
  One project rate everywhere (48 kHz proposal, verify in Blazium).
- **XML editing**: `.mmp` is editable but schema-fragile; edit a copy,
  `dump`/render to prove it loads, keep the last rendering version.
- Headless render still needs the Qt offscreen platform; a hang usually
  means missing `QT_QPA_PLATFORM=offscreen` or stale `.tmp` extraction.

## QC checklist (PASS / FAIL / NOT RUN)

- [ ] Render exits 0, output WAV exists, duration = bars×beats×60/BPM (±1 frame)
- [ ] All stems identical sample count, rate, channels; start-aligned
- [ ] Peak ≤ −1 dBTP after master, no clipping (`sox stat` / ffmpeg `astats`)
- [ ] Loop point: no click/gap in-engine over ≥4 loop repeats — else FAIL
- [ ] OGG encode 96–128 kbps, loop+BPM import settings set in Blazium
- [ ] Manifest row complete (source/licence/tool/status); naming per §9.1
- [ ] Phone-speaker mono-ish check on POCO X6 Pro — **NOT RUN** until device
- [ ] **Listening verdict (music sounds right) — NOT RUN, Neonyne gate**
- [ ] Independent QC (maker ≠ checker) — required before "final"

## Verdict

~~**KEEP — compose + headless stem/loop render.** Only DAW in the free~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
pipeline; WAV-master → ffmpeg-OGG route keeps loudness/loop QC honest.
Adaptive behaviour lives in Blazium, not LMMS. Weaknesses (age,
recording, plugin reproducibility) are managed by built-in synths,
template projects, and render-proof after every change.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (version/path/recipe/`--allowroot`),
  `workflows/14-audio-music.md` §§2–3, 5, 7–9
- LMMS man page (render/rendertracks/dump, `-l/-a/-b/-f/-i/-s`,
  `--allowroot`): https://man.archlinux.org/man/lmms.1.en.txt
- LMMS CLI discussion (render/rendertracks usage):
  https://github.com/LMMS/lmms/issues/6735
- Godot/Blazium audio import (OGG loop, WAV QOA, MP3 padding):
  https://docs.godotengine.org/en/4.4/tutorials/assets_pipeline/importing_audio_samples.html
