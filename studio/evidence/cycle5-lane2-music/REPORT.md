# Cycle5 Lane2 MUSIC/SFX — candidate report (2026-12-30)

Candidate only. **Listening verdict NOT RUN** (user ear owed), independent QC NOT RUN,
in-game integration NOT RUN, device/phone-speaker NOT RUN. Nothing published/spent/deleted.
No combat/VFX/town code touched. Skills read: lmms-app, audacity-app,
eclipsia-music-composition, eclipsia-audio-tools.

## Music bible proposed (candidate, verdict locks it)
- **Elyra leitmotif**: key D, degrees `5 – 1 – 3(held) – 2 | 1(held)`,
  notes A4–D5–F#5–E5 | D5, rhythm 0.5/0.5/2/1 | 2.5 beats. Singable, rhythm-distinct.
- **Briarford warm**: D major, 72 BPM 4/4, motif augmented, chords D–Bm–G–A ×2,
  felt piano + soft woodwind doubling + crystal-bell motif doubling (bar 1 only),
  plucked arp (octave-sparkle steps), warm pad, bass, frame drum + shaker.
- **Corruption**: same tempo/tonic/length (crossfade-compatible layer), D minor/phrygian
  (Dm–Dm7–Bb–Eb / Dm–Dm7–Bb–A), motif fragmented+inverted D5–Bb4–A4, detuned −9/−14 cents,
  dotted-eighth echo answering late, detuned drone fifths ±11 cents, wind bed, dread pulse.
- **Crystal blade**: shared crystal-tick transient + band-swept whoosh body + inharmonic
  ring tail (partials 1/2.76/5.40/8.90), ring pitched to motif degrees, combo climbs
  D6→F#6→A6. Shards on attack only; no idle crystal loop. Hit/block/shard-hit are siblings.
- **Ambience layering**: town bed 30 s (air + leaves texture + murmur hint, no fake voices;
  bird events pitch/pan-varied; bell signature on motif pitches D5/A4) vs corruption wind
  37 s (coprime length; gusting band noise + whistle edge; crystal tick answered a beat
  late at −32 cents). Placement: beds stereo-wide, events panned, identity in midrange.

## Files (all 44.1 kHz 16-bit; music/ambience stereo, SFX mono)
| File | Dur | LUFS-I | TP | Loop |
|---|---|---|---|---|
| elyra_leitmotif_solo.wav/.ogg | 9.00 s | −17.97 | −5.92 dBTP | non-loop statement |
| briarford_town_loop.wav/.ogg | 26.6667 s (1,176,000 samples = 8 bars @72) | −17.99 | −7.04 | exact-bar, seam jump 0.010 vs p99.9 jump 0.048 |
| briarford_stem_melody/harmony/rhythm.wav | 26.6667 s each | −20.82/−22.86/−26.18 | — | same gain as mix; stems sum to mix (max diff 2 LSB) |
| corruption_dread_layer_loop.wav/.ogg | 26.6667 s | −20.00 | −7.50 | exact-bar, seam 0.0056 |
| ambience_briarford_bed_loop.wav/.ogg | 30.00 s | −26.01 | −13.75 | seam 0.0079 |
| ambience_corruption_wind_loop.wav/.ogg | 37.00 s | −24.00 | −11.34 | seam 0.0043 |
| demo_town_to_corruption_crossfade.wav/.ogg | 46.6667 s | −18.00 | −5.33 | audition only: town → corruption (14–22 s) → town (36–44 s) |
| sfx_crystal_blade_swing1/2/3.wav | 0.45 s | peak −3.0 dBFS | | ring peaks verified 1173/1480/1760 Hz = D6/F#6/A6 |
| sfx_crystal_blade_hit.wav / shard_hit.wav | 0.60/0.70 s | peak −2.5 dBFS | | |
| sfx_crystal_blade_block.wav | 0.50 s | peak −3.0 dBFS | | |
| briarford_town_arrangement.mid | 8 bars | — | | SMF-1 melody/pad/bass, 72 BPM, for LMMS import |
| generate_cycle5_music.py / verify_cycle5_music.py | — | — | | deterministic source (fixed seeds) + technical verifier |

Loop construction: notes/reverb added circularly (tail wraps into head), noise beds are
FFT-shaped periodic signals, gust LFOs integer cycles/loop → seamless by construction;
seam jumps measured below ordinary in-file sample jumps. OGG (libvorbis q6) durations
match WAV exactly (0.0 ms diff all six) — still loop-test the encoded file in-engine.
Loop points for import: begin 0, end = full sample count above.
Loudness: two-pass ffmpeg loudnorm measure → single linear gain (loop-safe); SFX
peak-normalised only, never loudnorm. Mono fold: town −21.11 vs stereo RMS −20.47 dBFS
(no phase collapse). Motif pitches FFT-verified (440/587.5/740 Hz peaks).

## Licence record
Every file above | own-generated synthesis (`generate_cycle5_music.py`, numpy/scipy
sine/noise maths, fixed seeds) | Muse for Eclipsia | original work, no samples/presets/
SoundFonts/AI tracks (no Suno) | commercial + redistribution: yes (project-owned) |
attribution: none | checked 2026-12-30. Tools: ffmpeg (loudnorm/OGG encode) only as
processor. LMMS 1.2.2 `--import … -e` tested: imports and exits, saves no project
headlessly, so no `.mmp` produced — MIDI + generator script are the editable source.
Audacity not needed (no waveform surgery; scriptable route preferred per skill).

## Defects / honest limits
- **Cannot hear it**: balance/timbre judgements are from meters/spectra only. Three
  meter-driven fixes were made (accompaniment +brightness, corruption midrange lift,
  wind gust compression, piano sustain shortening, solo pad bug) — still candidate.
- Town spectrum remains dark-warm (1.3% energy >2 kHz): may read dull vs Cainos art;
  verdict decides, sparkle can be raised.
- Synth instruments are approximations (felt piano/pluck/woodwind), not sampled realism;
  if user wants richer timbre, LMMS native-instrument re-render from the MIDI is next step.
- Ambience birds/bell are sparse by design; repeat-recognition over minutes NOT RUN.
- Blade whoosh is band-swept noise; in-game sync to contact frame NOT RUN.
- Not integrated into game/registry (maker lane; integrator + independent QC owed).

User-facing copies: `~/workspace/your_files/cycle5-music/` (OGGs + blade WAVs + overview).
