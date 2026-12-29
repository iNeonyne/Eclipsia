---
name: eclipsia-music-composition
description: >
  Compose Eclipsia music and signature sound: Elyra leitmotif and its variations, Briarford warm
  town vs corruption wind/echo ambience layering, crystal-blade VFX audio, cue/loop/stinger design,
  LMMS composition workflow, and per-sound licence gating. Use when writing a theme, cue list,
  ambience bed, or signature SFX identity. Not bus routing/mixing (audio-design, blazium-audio),
  not tool conversion/normalization pipelines (eclipsia-audio-tools), not general licence audit
  (game-license-auditor).
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: composition
  domain: game-audio
---

# Eclipsia Music Composition & Signature Sound

> **Eclipsia locks win over this skill.** Candidate ≠ done: a cue/SFX is done only with licence
> PASS + independent QC + in-game integration + the user's **listening verdict** (owed until given;
> never claim a mix/cue "sounds good" from meters alone). Chapter 1 first. One crystal blade in
> Chapter 1, shards on attack only, no idle floating crystals — audio must not imply otherwise.

## Division of labour (do not duplicate)

| Need | Owner |
|---|---|
| Buses, sliders, ducking, adaptive layers/segments, loudness targets, SFX variation pools | `audio-design` |
| Blazium players/buses/dB routing | `blazium-audio` |
| Tool pipelines: ffmpeg/rfxgen conversion, trim, loudnorm execution, formats | `eclipsia-audio-tools` (sibling lane) |
| Traffic-light licence audit + THIRD_PARTY_NOTICES | `game-license-auditor` |
| **What the music/signature sound IS: motif, harmony, timbre, ambience recipe, blade identity** | **this skill** |

## 1. Elyra leitmotif first, cues second

1. **Lock one motif before writing tracks.** 3–6 notes, singable, recognisable in 2 seconds,
   rhythm as distinctive as pitch (rhythm survives re-orchestration; pitch alone does not).
   Write it as scale degrees + rhythm (e.g. `1 – ♭6 – 5 (held) – 3`) so it transposes cleanly,
   plus one canonical recording/MIDI and its key/tempo. User listening verdict locks it;
   until then every cue using it is a candidate.
2. **Vary by transformation, not replacement:** fragmentation (first 2–3 notes only, tension),
   inversion/retrograde (corruption/echo), augmentation (slow, town/safety), diminution +
   percussion (combat), reharmonisation (same melody, major↔minor/modal chords = hope↔dread),
   timbre swap (solo instrument = Elyra alone; ensemble = belonging), silence of the motif
   (absence after it is established is the loudest cue — use once, deliberately).
3. **One motif family per chapter.** Town, crater, combat and stingers derive from Elyra's motif
   or answer it; unrelated pretty tracks are rejected however good alone. A second motif
   (corruption) may *distort* Elyra's — detuned, echoed, rhythmically displaced — rather than
   introduce a competing theme.
4. **Cue list before composition:** cue, trigger, loop/stinger/one-shot, bars, BPM, key, layers
   (explore/tension/combat share tempo+key+motif so they crossfade mid-bar), motif form used,
   licence source. No cue without a trigger; no trigger without a cue or deliberate silence.

## 2. Harmony / palette defaults (starting points, verdict decides)

- **Briarford warm:** major/lydian-leaning, slow harmonic rhythm, warm mid instruments
  (felt piano, nylon/plucked strings, soft woodwind, gentle hand percussion), motif augmented.
  Warmth = midrange + slow attack + consonance, not volume.
- **Corruption / crater / west route:** minor/phrygian colour, motif fragmented/inverted,
  sparse high harmonics, detuned doubles (±5–15 cents), long echo tails. Dread = space +
  wrongness, not loudness or jump stingers.
- **Combat:** same key/tempo family as explore for that area, motif diminished, add pulse/
  percussion layer; intensity by layering (vertical) before tempo change.
- Keep a **music bible**: motif notation, keys/tempi per area, instrument palette (and banned
  sounds), loop lengths. Every new cue cites the bible line it follows or proposes amending it.

## 3. Ambience layering recipe

Build every bed from named layers, each separately loopable and separately gain-controlled
(routing/ducking mechanics: `audio-design`):

1. **Bed:** continuous base (town murmur/air, crater wind) — long loop (≥30–60 s), no
   recognisable repeat point, lowpassed so it never fights dialogue/UI.
2. **Texture:** mid detail (leaves, distant tools, cloth, water) — 2+ offset loops of
   different lengths (coprime-ish durations) so the combination rarely repeats.
3. **Events:** sparse one-shots on randomised timers (bird, bell, gust, creak) with pitch/
   volume variation and no-immediate-repeat; density is the mood dial.
4. **Signature:** the place's identity sound, used sparingly (town bell in motif pitch family;
   corruption echo that answers a sound a beat late and detuned).

- **Town warm vs corruption contrast is a layer swap, not a volume knob:** town = bed+texture+
  warm events, short natural reverb; corruption = wind bed rises, warm events thin out and
  stop, echo/detune layer fades in, motif fragments replace full statements. Crossfade layers
  over seconds at thresholds; never hard-cut ambience except as a scripted shock.
- Loop hygiene: cut at zero crossings on bar/beat boundaries, bake reverb tail into the loop
  head (wrap tail) or keep tails on a separate layer, same chord at loop start/end, test
  10 consecutive loops for clicks/pattern recognition. A noticed loop is a failed loop.
- Phone reality (POCO, small speaker): check beds in mono and at low volume; sub-bass-only
  dread and stereo-only detail disappear — put identity in the midrange.

## 4. Crystal blade — one unique sound (VFX audio identity)

The blade is Elyra's signature; it must be identifiable blind, distinct from generic sword
whoosh/metal clang, and consistent every swing (variation small, identity fixed):

1. **Layers:** (a) transient — short crystal/glass tick or shard-chime attack (the identifier,
   same pitch family as motif notes); (b) body — airy whoosh, bandpassed noise following swing
   speed; (c) tail — brief resonant ring/shimmer, decaying fast, echo only in corruption areas.
   Shards appear on attack only, so shard-chime layers fire on attack only — no idle crystal
   tinkling loop.
2. **Pitch discipline:** ring/tick pitched to motif scale degrees (e.g. tonic/fifth) so combat
   harmonises with music instead of clashing; combo steps may climb scale degrees.
3. **Variation without identity loss:** ±1 semitone / ±2 dB pool variation (mechanics in
   `audio-design`), never randomise the transient's character. Hit, miss, block, and shard-hit
   are siblings (shared transient, different body/tail), not unrelated samples.
4. **Synthesis route:** rfxgen presets (`laser/blip/hit/powerup`) are raw material only —
   layer, pitch, EQ and shorten; a raw preset shipped as-is reads as retro-arcade, wrong for
   Eclipsia. Prefer layered synthesis/recorded glass-crystal sources with clean licences (§6).
5. Sync transient to the visual contact frame; a late/early blade sound feels broken even if
   the sample is beautiful. Verify in-game, then user listening verdict.

## 5. LMMS composition workflow (free DAW route)

- **Status 2026-12-30: LMMS 1.2.2 installed** (`~/workspace/tools/bin/lmms`, headless
  render smoke PASS; app operation: `lmms-app` skill). rfxgen v5.0 and ffmpeg 9.1 also
  installed — tool execution detail lives in `eclipsia-audio-tools`.
- LMMS is the composition/arrangement home: `.mmp` (XML, diffable — prefer for
  repo) over `.mmpz`; one project per cue family with shared tempo/key; export stems
  (`lmms rendertracks project.mmp -o outdir/`) for adaptive layers and full mix
  (`lmms render project.mmp -o cue.wav -f wav -s 44100 -l` — `-l/--loop` stops exactly at
  song end without tail, which is what seamless loops need; verify flags with `lmms -h` on the
  installed version, manpages drift). MIDI import: `lmms --import file.mid`.
- **Sample/preset licence trap:** LMMS itself is free, but bundled samples, presets, SoundFonts
  and any VST/sample pack loaded into it carry their own licences — every instrument/sample in
  a shipped cue needs a §6 licence line. "It came with the DAW" is not a licence.
- Keep source projects + MIDI + stem list in repo (small); rendered WAV masters are candidates
  until verdict; shipped format/bitrate decisions belong to `eclipsia-audio-tools`/`audio-design`.

## 6. Licence gate — every sound, no exceptions

No sound ships (music, ambience, SFX, sample, preset, AI output) without a recorded line:
`file | source | author | licence | commercial+redistribution allowed? | attribution text | date checked`.
Classify with `game-license-auditor`; this skill adds the audio-specific traps:

- **Suno / AI music: caution, default NO for shipped tracks.** Free-plan output is
  non-commercial (Suno-owned under older terms; personal/non-commercial use only under current
  terms) and subscribing later does not retroactively license free-plan songs; paid tiers
  assign rights only for permitted downloads within allowance, with no warranty copyright
  vests. Rule: **no AI-generated track ships without a clear, recorded licence covering
  commercial game redistribution, checked against the provider's current terms at ship time**
  (terms change — re-check, don't cite memory). AI output may be used as a private reference/
  temp sketch to compose against, labelled TEMP, never in a release build.
- CC-BY needs exact attribution shipped; CC-BY-NC / "free for personal use" / no licence =
  blocked for a shipped game, however free the download. Freesound/itch packs: licence is
  per-file/per-pack, check each, keep the licence text/screenshot with the asset.
- Self-synthesised (rfxgen/LMMS synth, own recordings): record tool + preset/parameters so
  provenance is provable; that line is the licence record.
- Unknown provenance = blocked. Replace or re-make; never "probably fine".

## 7. Loudness intent (targets here, execution in eclipsia-audio-tools)

- Follow `audio-design` targets: handheld/mobile integrated ≈ −18 LUFS (±2), true peak ≤ −1 dBTP.
  Streaming targets (−14 LUFS) are not game targets.
- **Music/ambience beds:** two-pass ffmpeg `loudnorm` (measure `print_format=json`, feed
  `measured_*` + `offset` back with `linear=true`, pin `-ar 44100` — loudnorm upsamples to
  192 kHz internally; check `normalization_type` didn't silently fall back to dynamic).
  Single-pass loudnorm pumps; never ship it.
- **Short SFX one-shots: do NOT loudnorm.** Integrated loudness is meaningless/gated out on
  sub-second sounds (verified locally: 0.07 s rfxgen blip measures `input_i: -inf`).
  Peak-normalise to a per-category ceiling instead and balance by ear in-game.
- Meters are QC evidence, not a verdict: report measured LUFS/TP plus listening status
  honestly as PASS / FAIL / NOT RUN. Listening verdict owed until the user hears it in-game.

## Workflow checklist

1. Cue list + motif form + palette from music bible → 2. licence line per source before use →
3. compose/arrange (LMMS; MIDI/synth as needed) → 4. stems + loop render →
5. ambience/blade layering per §3–4 → 6. loudness per §7 via `eclipsia-audio-tools` →
7. integrate via `blazium-audio` buses → 8. independent QC (loop test, mono/phone check,
licence table) → 9. user listening verdict. Skip no step silently; mark NOT RUN.

## Sources / provenance

Original Eclipsia skill (MIT), written 2026-12-30 from local coverage audit. Method informed by
standard interactive-audio practice (leitmotif transformation, vertical layering/horizontal
resequencing — see `audio-design`) and checked against: LMMS manpage render/rendertracks/loop
flags, ffmpeg loudnorm two-pass behaviour (verified on local ffmpeg 9.1 + rfxgen v5.0 smoke
test), and Suno terms summaries (free = non-commercial, paid = permitted-download condition,
no copyright warranty — re-verify current terms before any AI-music decision). External
candidate skills reviewed and rejected as duplicates/AI-prompt-centric are recorded in the
audit report, not copied here.
