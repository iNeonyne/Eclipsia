# 14 — Audio & Music: Design and Implementation

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> Researched workflow reference for Eclipsia (2026-12-27): story-driven
> dark-fantasy action RPG, 3D isometric (workflow-library direction),
> Godot/Blazium 0.9.149 (Godot 4.8 line) + GDScript, Android mobile-only (no desktop),
> Elyra's flying crystal shards, Briarford Chapter 1, text dialogue only
> (no voice acting). Canon (`story/gdd-canon.md`)
> and the master directive win on conflict. This file is *how to make and
> implement audio*, never new canon. Numbers marked **proposal** are
> Eclipsia budgets to validate by listening on device, not proven facts.
> **Listening verdict is a Neonyne gate:** agents measure, mix and report
> PASS/FAIL/NOT RUN; only Neonyne says the music/SFX *sound right*.
> Makers never self-QC a listening claim.

---

## 1. Principles

1. **Audio is information first, atmosphere second.** In an isometric
   action RPG the player often cannot see the threat (off-screen,
   behind a roof, inside a crowd). Every gameplay-critical event needs
   an audible signature that is distinct *before* it is pretty:
   telegraphs, Elyra hurt, shard-form change, sanctuary, corruption.
   Workflow 07 already requires telegraphs on multiple channels
   (pose, ground marker, audio cue); this file owns the audio channel.
2. **Silence is a layer.** A town that is quiet makes the first combat
   drum mean something. Budget rests into loops; do not fill every
   second. Dark fantasy reads as restraint + sudden violence, not
   constant epic.
3. **One sonic identity per material/faction.** Crystal (Elyra,
   sanctuary) = bright, glassy, pitched, clean. Corruption = detuned,
   reversed, inharmonic, wet. Briarford/West = wood, cloth, iron,
   hearth, market murmur. Church (later chapters) = bells, choir-like
   pads — but absent from Briarford plaza in Ch1 per canon asset rules,
   so no church bells as Ch1 ambience. If two factions share a sound,
   the player learns nothing from hearing it.
4. **Consistency is a hard rule** (same rule as art): one reverb family,
   one loudness discipline, one naming scheme, variations of a sound
   must sound like siblings. Random library sounds pasted together
   fail QC even if each is individually good.
5. **Mix for the worst speaker first.** Phone speaker at arm's length,
   mono-ish, no bass below ~200 Hz, in a noisy room. If a cue only
   works on headphones, it does not work. Headphones/desktop are the
   reward mix, phone speaker is the pass/fail mix.
6. **No voice acting means dialogue audio is UI audio.** Text boxes get
   soft, non-verbal ticks/blips per speaker family (optional, mutable,
   never a fake voice). Music must duck or thin under long dialogue so
   reading feels calm; there is no VO bus to protect, so protect
   *reading*.
7. **Adaptive, not looping wallpaper.** Music state follows gameplay
   state (explore / tension / combat / boss / sanctuary / dialogue)
   with hysteresis so it never flaps. See §3.
8. **Free tools, free assets only** unless Neonyne approves an
   exception. CC0 material only if it fits the theme and is reworked;
   record licence provenance in the manifest (§10). No paid APIs, no
   middleware licence spend without a gate decision (§11).

## 2. Sonic identity — Eclipsia palette (proposal, Neonyne listening gate)

| Layer | Palette proposal | Avoid |
|---|---|---|
| Elyra / shards | Glass/crystal pings, bowed metal, soft sine sub, airy whoosh; pitched to the current music key where practical | Laser/sci-fi zaps, solid sword "shing" (shards assemble, no hilt — canon §32) |
| Sanctuary | Warm low pad, single crystal chime motif, room tone drops, heartbeat-slow pulse | Generic "heal harp gliss" cliché every time |
| Briarford | Wood knock, cloth, distant market murmur (non-verbal), birds sparse, hearth crackle indoors, mill/water if placed | Church bells, crowd walla with recognisable words, modern traffic |
| Corruption | Detuned crystal (same motif, wrong), reversed swells, granular grit, sub pulse irregular | Jump-scare stingers for ordinary corruption |
| Enemies | Per-class signature: breath/armour/claw/bone, telegraph cue pitched by danger tier | Same growl for every enemy class |
| UI | Crystal tick (confirm), dull wood (cancel), paper (journal/quest), soft chime (quest complete) | Mobile-game coin sparkle, harsh clicks |
| Music | Sparse piano/harp-like plucks + low strings/pad + frame-drum/heartbeat percussion in combat; minor mode, one tonic per region set | Full orchestra loop at constant intensity, choir everywhere |

Motif discipline (**proposal**): one 3–5 note Elyra motif, heard clean
at sanctuary/Dawnbrand, fragmented in exploration, detuned under
corruption, full only at story beats. Motif = identity; spend it
rarely or it becomes wallpaper.

## 3. Adaptive music design

### 3.1 The three building blocks

- **Vertical layering:** stems of identical length/tempo/key play in
  sync; intensity fades layers in/out. Instant response, no phrase
  break; cannot change harmony/form by itself.
- **Horizontal resequencing:** different segments (explore, combat,
  boss, sanctuary) switch at musical boundaries (next beat/bar/clip
  end). Big emotional jumps; latency until the boundary.
- **Stingers:** short one-shot phrases over current music for events
  (discovery, quest complete, boss phase, Elyra near-death). Must sit
  in the current key or be deliberately dissonant; rarity preserves
  force; enforce a cooldown so two never overlap into mush.

Practical default for a small team: **vertical for moment-to-moment
intensity, horizontal for mode changes, stingers for punctuation.**
Write the state table before composing a note.

### 3.2 Eclipsia music state table (proposal — Ch1 scope)

| State | Trigger | Layers / segment | Entry | Exit hold (hysteresis) |
|---|---|---|---|---|
| `silence_amb` | Title, loading, death fade | Ambience only | Fade 1–2 s | — |
| `briarford_day` | In town, no hostiles | Bed (pluck+pad) ± market layer by district | Crossfade / next bar | 4 s |
| `explore_west` | Field, no aggro | Bed + sparse motif fragments | Next bar | 4 s |
| `tension` | Enemy aware / corruption near / telegraph chain | Bed + pulse + low string | Layer fade ≤0.5 s + soft stinger | 6 s |
| `combat` | Any enemy actively attacking Elyra | Bed + percussion + lead fragments | Percussion in ≤0.3 s, lead next bar | 6–8 s after last hostile |
| `boss` | Boss encounter flag | Dedicated segment, own tempo allowed | Stinger, switch next bar | Until encounter ends |
| `sanctuary` | Sanctuary radius / rest | Motif clean, layers stripped, ambience ducked | Crossfade 2 s | 3 s |
| `dialogue` | Dialogue box open (main story) | Current bed thinned −4 to −6 dB, percussion out | Fade 0.5 s | 1 s after close |
| `victory_resolve` | Last hostile removed / quest complete | Resolve tail → explore | Stinger on bar | 3 s tail |
| `death` | Elyra HP 0 | Layers cut, single detuned motif, silence | Immediate | Until respawn |

Rules that make it sound deliberate:

- **Hysteresis everywhere:** intensity rises fast, falls slow. Combat
  music must not drop because one enemy pathing paused for 2 s.
- **One tonic/mode family per region set** so segments and stingers
  interlock; change mode/colour, not key, between explore and combat.
- **Tempo/meter written at the top of the spec** per set. Arithmetic:
  at 120 BPM in 4/4 one bar = 2 s, four bars = 8 s. Quantise
  horizontal switches to next bar by default; phrase-length waits are
  too slow for combat entry; sub-second response = layer fade/stinger.
- **Loop length proposal:** 32–64 s per segment (16–32 bars at
  ~90–120 BPM), with internal variation (motif fragment in/out) so
  the loop point is not memorised in one town visit. Shorter loops
  only for tension/boss where repetition is pressure.
- **Stinger list (Ch1 proposal, keep ≤8):** quest accept, quest
  complete, Dawnbrand wake, sanctuary first-touch, boss intro, boss
  phase, Elyra low-HP warning (once, not looping), corruption reveal.
  Each: key, max duration ≤2 s, cooldown ≥4 s, bus = MusicStinger.
- **Never** restart a segment from bar 1 on re-entry if same-position
  resume is available; restarting reads as a bug.

### 3.3 Intensity input (proposal)

Compute one `music_intensity` 0.0–1.0 in gameplay code, smoothed:
hostiles aggro (count, capped — canon ≤6 enemies), nearest hostile
distance, Elyra HP fraction, boss flag, corruption proximity.
Map intensity → layer volumes with curves, not raw linear. Log the
value in debug overlay so a listening complaint ("combat music came
late") is reproducible, not vibes.

## 4. SFX taxonomy

Naming/taxonomy first (§10); every sound belongs to exactly one family
with a bus, a variation count, a polyphony cap and a priority.

### 4.1 Combat (highest priority — information)

| Family | Examples | Notes |
|---|---|---|
| `shard_form` | Assemble/disassemble per form (Dual Blades / Sword / Scythe), form switch | Crystal pieces converging; distinct rhythm per form; never a solid weapon draw |
| `shard_attack` | Light combo 1/2/3, heavy, skill 1–3 per form, ultimate charge/release | Whoosh pitch rises through combo; ultimate = motif + sub + self-damage cost cue (canon: ultimate also damages Elyra) |
| `hit_confirm` | Flesh, armour, crystal/corrupted, shield/block, crit | Player must hear *what* they hit and whether it worked; crit = pitched ping, not just louder |
| `elyra_hurt` | Light hurt, heavy hurt, low-HP heartbeat, death | Non-verbal (no VA): breath/cloth/crystal crack; low-HP cue throttled, mutable in accessibility |
| `dash` | Dash whoosh, perfect-dodge cue if designed | Short, dry, no reverb tail masking next telegraph |
| `enemy_telegraph` | Per class, per danger tier; off-screen variant | Must start with the visual telegraph (canon floor 0.45 s); distinct pitch contour per class; ≤3 telegraphs at once (canon) — audio cap matches |
| `enemy_action` | Attack swing, projectile, summon, phase change | Positional (§7); projectile loop only if long-lived |
| `enemy_death` | Per class + corruption dissolve | Dissolve = detuned crystal falling apart; reward cue without coin sparkle |
| `status` | Buff applied/expired, corruption stack, sanctuary heal tick | Expiry cue quieter than apply cue; no alarm fatigue |

### 4.2 UI / dialogue (dry, close, quiet)

Confirm / cancel / move-focus / tab / slider tick (throttled),
dialogue open/close, typewriter tick per speaker family (volume very
low, off in settings, never per-character at full rate on phone),
choice appear/select, quest accept/complete/update, journal page,
map open/close, inventory equip (crystal), error/denied (dull, not
buzzer), save/load. UI sounds are non-positional, short (<0.3 s
proposal), and must survive being heard 500 times.

### 4.3 World / ambience

- **Beds (looping, stereo):** Briarford day, Briarford interior
  (hearth), West field wind/grass, orchard, night variant if Ch1 uses
  it, corruption zone bed. Beds are *places*, crossfaded by zone.
- **Emitters (positional one-shots/loops):** well, market stall
  activity, workshop hammer, shrine chime in wind, gate, banner cloth,
  birds (sparse, randomised), water/mill if placed.
- **Foley:** footsteps per surface (dirt, stone, wood, grass, interior
  floor) × walk/run; cloth/cloak movement sparse; landing; door/gate;
  chest/loot; pickup by item family.
- **Weather/time** only if Ch1 design uses it — do not build rain
  systems speculatively.

### 4.4 Variation & fatigue rules (proposal)

- Repeated sounds (footsteps, hits, UI move): **≥4 variants** or
  3 variants + pitch/volume randomisation; no immediate repeats.
- Pitch jitter small: ±1–1.5 semitones with variants, up to ±2 for a
  single file. Volume jitter ±1.5–2 dB. Bigger reads as comedy.
- Per-family cooldown + max simultaneous voices (§6.3): the 6th
  simultaneous hit sound adds noise, not information — steal/skip
  lowest priority.
- Every loop checked for clicks, phasey chorus and audible loop
  point over ≥5 repeats at gameplay volume.


## 5. Loudness, mixing, buses, ducking, limiter

### 5.1 Loudness targets (sourced ranges, Eclipsia pick = proposal)

Games have no single binding loudness standard. Published guidance
commonly quoted: console/PC home ≈ **−24 LUFS integrated ±2**,
portable/mobile ≈ **−18 to −16 LUFS ±2**, true peak **≤ −1 dBTP**
(Sony ASWG-R001: −24 ±2 home / −18 ±2 portable, −1 dBTP max; GANG
IESD: −24 console / −16 mobile). Streaming-music targets (≈−14 LUFS)
are **not** game targets.

Eclipsia proposal (validate by listening, Neonyne gate):

- **One mix, phone-first:** integrated ≈ **−18 LUFS ±2** over a
  representative 10–30 min play capture; true peak ≤ **−1 dBTP**.
  Mobile-only Android: one phone-first mix, no desktop master (older desktop wording superseded).
- Measure the *whole mix in play*, not files in isolation. A music
  file at −18 LUFS plus combat SFX is not a −18 LUFS game.
- Relative starting points (proposal, adjust by ear): dialogue-period
  music −4 to −6 dB under explore level; ambience bed 8–14 dB under
  music bed; UI confirm peaks well under hit-confirm; telegraphs and
  Elyra-hurt are the loudest *informational* sounds, ultimates the
  loudest *event* — but nothing may rely on sheer volume alone.
- Loudness range: keep moment-to-moment swings intentional. A quiet
  sanctuary then a boss stinger is drama; random ±10 LU between two
  footsteps is a defect.
- Measure with ffmpeg `ebur128=peak=true` on captures, and/or a LUFS
  meter in the DAW. Record numbers in the QC report; numbers never
  replace the listening verdict.

### 5.2 Bus layout (proposal — build before placing players)

```
Master  [gentle compressor? → HardLimiter ceiling ≈ −1 dB]
├── Music
│   ├── MusicBed        (segments / synchronized layers)
│   └── MusicStinger
├── SFX
│   ├── Combat          (shards, hits, telegraphs, enemy actions)
│   ├── Foley           (footsteps, cloth, doors, pickups)
│   └── World           (positional emitters)
├── Ambience            (zone beds)
├── UI                  (menus, dialogue ticks, quest cues)
└── DialogueDuck        (control only: no audio, drives ducking logic)
```

- Every player routes to a named bus; **nothing plays direct to
  Master** except a deliberate test tone. Settings sliders map to
  Music / SFX / Ambience / UI (+ Master), stored as linear 0..1,
  converted with `linear_to_db()`, mute at 0. Slider curve squared
  (proposal) so the bottom half is usable.
- Effects order matters: bus effects process in chain order, then send
  upstream. Master chain: optional gentle glue compressor first,
  **HardLimiter last** as clip safeguard (Godot docs recommend
  HardLimiter over the old Limiter). Limiter is a seatbelt, not a
  mixing strategy: if it pumps constantly, the mix is too hot.
- Reverb: one shared reverb family per space type (town outdoor =
  very light/short; interior = small room; sanctuary = longer,
  crystal-bright; corruption = detuned/chorused tail if available).
  Prefer 2–3 reverb buses/sends over per-sound baked reverb, so
  dry/wet stays consistent and CPU stays bounded. Bake reverb only
  into stingers/ultimates where the tail *is* the sound.
- EQ by bus, sparingly: high-pass ambience/foley to protect phone
  speakers and headroom; keep crystal pings from stacking harshness
  in 3–6 kHz during combos (dynamic cut or lower variant level).

### 5.3 Ducking (proposal values, tune by ear)

No VO, so ducking protects reading and telegraphs:

| Trigger | Duck | Amount / timing proposal |
|---|---|---|
| Dialogue open | MusicBed, Ambience | −4 to −6 dB, attack 0.3–0.5 s, release 0.8–1.5 s |
| Telegraph / Elyra hurt | MusicBed briefly | −2 to −3 dB, fast attack, release ~0.4 s (or sidechain compressor) |
| Ultimate / boss stinger | Ambience, Foley | −3 dB for stinger duration |
| Pause menu | Music thinned, world muted | Music −6 dB or layers stripped; world SFX/ambience off |
| Death / sanctuary rest | Everything except motif/bed | Scripted fade, not sidechain |

Implement dialogue/pause ducking in code (tween bus volume) for
predictability; use a sidechained compressor on MusicBed keyed from
Combat only if code ducking proves too slow — sidechain in Godot is a
compressor property naming the trigger bus. Avoid both at once on the
same bus (double-duck pumping).

### 5.4 Voice budget & priority (proposal)

- Total simultaneous voices cap ≈ **24–32** on phone (music layers +
  ambience included); combat SFX sub-cap ≈ 12; telegraphs ≤3 (canon);
  footsteps 1 (Elyra) + nearest few NPCs/enemies only.
- Priority order when stealing: telegraph > Elyra hurt > hit-confirm
  > shard attack > enemy action > foley > world emitter > ambience
  detail. Music layers are never stolen by SFX.
- Same-sound stacking guard: identical family retrigger within
  ~30–50 ms collapses to one voice at capped level (prevents
  phase/comb and sudden +12 dB stacks).

## 6. Spatial audio for isometric camera

Isometric ≠ first-person: the camera is high, fixed-angle, offset from
Elyra. Spatial rules must serve readability on a phone, not realism.

1. **Listener placement:** default Godot hearing point is the camera.
   For iso, proposal: `AudioListener3D` at a point blended between
   Elyra and camera target (e.g. at Elyra, raised slightly), so
   left/right matches screen left/right and distance means "distance
   from Elyra", which is what gameplay cares about. Verify panning
   direction against screen movement in-engine; a mirrored pan is a
   ship-blocker defect.
2. **Panning strength restrained (proposal):** cap effective pan so
   off-screen-left telegraphs are clearly left but never hard-panned
   into one earbud. Mono/phone-speaker check must still convey the
   event (timbre/level), pan is bonus information.
3. **Attenuation:** `AudioStreamPlayer3D` with inverse-distance model
   as starting point; tune `unit_size`/`max_distance` per family
   (telegraphs audible beyond screen edge; market emitter only near
   the stall). Distant low-pass (`attenuation_filter_cutoff_hz`,
   default 5000 Hz) sells distance — but never muffle a telegraph
   below recognisability.
4. **Doppler off by default** (proposal) for iso speeds; enable only
   for a specific fast projectile if listening proves it helps.
   Emission-angle directionality only for placed emitters that face
   somewhere meaningful (workshop, shrine), not for enemies.
5. **Occlusion:** no middleware geometry occlusion in native route
   (§11). Fake it cheaply where it matters: interior/exterior bus
   swap + low-pass when Elyra enters a building; roof/awning zones
   via `Area3D` bus override if verified in Blazium build. Do not
   build a raycast occlusion system for Ch1 without a ticket proving
   need.
6. **Height:** iso screens compress verticality; do not encode
   critical info in "above/below" audio cues. Left/right + distance
   + timbre only.
7. **2D fallback:** if a scene is ever pure 2D, same rules with
   `AudioStreamPlayer2D`; bus/taxonomy/manifest unchanged.

## 7. Formats & compression for mobile

Godot/Blazium imports WAV, Ogg Vorbis and MP3. Sourced trade-offs:
WAV = cheapest CPU, largest; Ogg Vorbis = smallest, more decode CPU;
MP3 = middle size, less decode CPU than Ogg, but encoder padding
makes seamless loops unreliable — **no MP3 loops** (standing pipeline
rule in `tools/APPS.md`).

| Content | Format proposal | Settings proposal |
|---|---|---|
| Music segments/stems/stingers | Ogg Vorbis stereo | 96–128 kbps; loop points sample-accurate; BPM/beat-count/bar-beats set in import for interactive transitions |
| Ambience beds | Ogg Vorbis stereo | 64–96 kbps; long loops, crossfade-safe heads/tails |
| Short SFX (< ~2 s), UI, footsteps, hits | WAV mono (positional must be mono to pan correctly) | 44.1 or 48 kHz, 16-bit source; Godot import compression QOA (verify in Blazium 0.9.149) or IMA-ADPCM if QOA absent; trim silence, no baked normalise surprises |
| Long SFX / dissolves / ultimates | Ogg Vorbis mono or stereo if non-positional | 80–112 kbps |
| Dialogue ticks | WAV mono, tiny | As SFX |

- **Sample rate:** pick one project rate (48 kHz proposal — Android
  devices commonly run 48 kHz natively; avoiding resampling helps
  latency/CPU) and author/export everything at it. Mixed rates invite
  resample cost and loop drift between stems. Verify Blazium project
  audio settings before locking.
- **Stems must be sample-identical length** and start-aligned;
  export from the same session range, no per-stem trim. A 200-sample
  offset becomes flanging by minute two.
- **Loop hygiene:** zero-crossing or crossfaded loop points, DC offset
  removed, head/tail silence trimmed (except intentional pre-delay
  documented in manifest). Test loops in-engine, not only in DAW.
- **Size budget proposal (Ch1):** music+stingers ≤ 25 MB, ambience
  ≤ 8 MB, SFX ≤ 12 MB in the APK (compressed). At 128 kbps stereo,
  1 minute ≈ 0.96 MB, so 25 MB ≈ 26 minutes of music — generous for
  Ch1; if exceeded, cut loop length/variants before bitrate.
- **Latency:** Android low-latency path depends on engine/OS routing
  (AAudio/Oboe guidance: low-latency mode, native rate, game usage).
  Agents cannot rewire Blazium's audio backend in a workflow ticket;
  instead: keep SFX heads tight (transient at file start), preload
  combat/UI sounds, avoid first-play decode stalls by warming pools
  at scene load, and measure tap-to-sound on the POCO X6 Pro.
  Bluetooth headsets add unavoidable latency — design telegraphs so
  audio is redundant with visuals, never the sole channel.

## 8. Tools (free route)

Historical claim — NOT INSTALLED locally (local tools: Blazium + Blender + Git LFS only; record: `tools/APPS.md`):
**LMMS 1.2.2** (compose, headless render, `--allowroot`), **Audacity
4.0.2** (edit/clean/loop-fix), **SoX 14.4.2** (batch trim/convert/
level/stat), **ffmpeg 9.1** (encode, loudness measure, capture),
**jsfxr** (deterministic synth SFX → WAV, clean afterwards).

- **LMMS:** pattern/piano-roll composing, built-in synths/SoundFonts.
  Render stems/loops to WAV masters, then encode Ogg. Caveat: stable
  LMMS is old (1.2.2) and audio recording is not its strength —
  compose in LMMS, record/edit elsewhere.
- **Audacity:** waveform editing, noise cleanup, crossfades, loop
  repair. **No macros/scripting in Audacity 4.0.2** — batch via SoX/ffmpeg (tools/audacity.md). Not a DAW (no MIDI/virtual instruments) —
  do not try to compose the score in it.
- **Ardour** (optional, not currently the pipeline): full DAW,
  open-source; ready binaries are pay-what-you-want on some
  platforms, Linux distro builds free. Adopt only via a tools ticket
  if LMMS blocks a real composition need; spend gate applies to any
  paid binary.
- **Synthesis first for crystal/UI:** jsfxr/LMMS synths give original,
  licence-clean crystal pings; layer + pitch to key. Field-recorded
  or CC0 foley for wood/cloth/water, reworked, provenance logged.
- **No generative-music service / paid API** without explicit
  Neonyne approval (spend + licence + identity risk).

## 9. Pipeline: naming, folders, manifest

### 9.1 Naming (proposal, lowercase snake_case, no spaces)

```
mus_<region>_<state>[_<layer>]_<bpm>bpm_<bars>bar.ogg
  mus_briarford_explore_bed_96bpm_16bar.ogg
  mus_briarford_combat_perc_96bpm_16bar.ogg
stg_<event>.ogg            stg_quest_complete.ogg
amb_<place>_<variant>.ogg  amb_briarford_day_01.ogg
sfx_<family>_<action>_<variant>.wav
  sfx_shard_sword_light1_03.wav
  sfx_enemy_telegraph_brute_01.wav
  sfx_foot_dirt_run_02.wav
ui_<action>.wav            ui_confirm.wav
```

Variant numbers zero-padded; `_v2` only for a replacement generation,
old file deleted after replacement is verified (delete-don't-archive
rule; licence-provenance records kept).

### 9.2 Folders (proposal, inside project)

```
audio/
  music/<region>/  stingers/  ambience/  sfx/<family>/  ui/
  _source/         (DAW projects, WAV masters — not exported to APK)
  audio_manifest.csv
  default_bus_layout.tres (engine-managed location)
```

### 9.3 Manifest (one row per shipped file)

`file, family, bus, format, sample_rate, channels, duration_s,
loop (y/n + loop points), bpm/bars (music), loudness_lufs,
true_peak_dbtp, variants_of, polyphony_cap, priority, source
(original/CC0+URL), licence, author/tool, status
(candidate/usable/final-by-listening-gate), notes`

- Validator script (proposal, SoX/ffprobe + Python): every manifest
  row exists, every shipped audio file has a row, format/rate/channel
  rules per family, no clipped masters (peak > −0.3 dBFS flagged),
  loop files have loop metadata, music stems in a set share exact
  duration/sample count. Fail = ticket not done.
- Status honesty: `candidate` until heard in-engine; `usable` after
  maker checks; **final only after Neonyne listening verdict** for
  music/identity sounds. Never label placeholder beeps as final.


## 10. Implementation in Godot/Blazium (GDScript)

Verify every class/property in the actual Blazium 0.9.149 build
(headless class check / editor) before relying on it — Godot 4.8-line
docs are the reference, Blazium is the truth. Headless runs use a
dummy audio driver: code paths execute, nothing is heard; listening
proof needs a real run/device.

### 10.1 Node choices

| Need | Node / resource |
|---|---|
| Music, UI, stingers (non-positional) | `AudioStreamPlayer` on Music/UI bus |
| World emitters, enemies, footsteps (3D iso) | `AudioStreamPlayer3D` on World/Combat/Foley bus |
| Repeated one-shots with variants | `AudioStreamRandomizer` (no-repeat mode, small pitch/volume jitter) as the player's stream |
| Many overlapping one-shots from one player | `AudioStreamPolyphonic` + playback `play_stream()`, or player pool with `max_polyphony` raised (default 1 cuts the oldest) |
| Layered stems in sync | `AudioStreamSynchronized`, per-stream volume from intensity |
| Segment switching with beat/bar transitions | `AudioStreamInteractive` clips + transition table; switch by clip name via its playback |
| Sequential/shuffled town tracks | `AudioStreamPlaylist` (only if design wants track rotation, not state music) |

Combine: each `AudioStreamInteractive` clip can itself be an
`AudioStreamSynchronized` layered set (horizontal mode + vertical
intensity). That is the target architecture for Briarford/explore/
combat if verified working in Blazium; fallback = two
`AudioStreamPlayer`s crossfaded in code with beat-timed switches
computed from BPM — more code, same design table.

### 10.2 Architecture (proposal)

- `AudioManager` autoload: owns Music player, Stinger player, UI
  player pool, SFX pools; exposes `play_sfx(family, position?)`,
  `set_music_state(state)`, `set_intensity(x)`, `duck_dialogue(on)`.
  Gameplay code sends *events*, never file paths.
- Data-driven: family definitions (streams, bus, cap, cooldown,
  priority, jitter) in a `.tres`/JSON generated from the manifest —
  adding a variant is a data change, not a code change.
- Music state machine mirrors §3.2 table exactly, including exit
  holds; state changes logged in debug builds with timestamps.
- Settings: bus volumes persisted; mute-on-focus-loss behaviour
  decided and tested (Android interruptions: call, notification,
  Bluetooth disconnect, app background/foreground).
- Pause: music/UI players `process_mode = Always` if they must play
  in pause; world players pausable. Decide per bus, test it.

### 10.3 GDScript sketches (illustrative, verify API in build)

```gdscript
# Bus volume from a 0..1 settings slider
func set_bus_linear(bus_name: StringName, value: float) -> void:
    var idx := AudioServer.get_bus_index(bus_name)
    if idx < 0: return
    AudioServer.set_bus_mute(idx, value <= 0.001)
    AudioServer.set_bus_volume_db(idx, linear_to_db(maxf(value, 0.001)))

# Switch interactive music clip by name (state machine calls this)
func set_music_clip(clip_name: StringName) -> void:
    var playback := music_player.get_stream_playback() \
        as AudioStreamPlaybackInteractive
    if playback:
        playback.switch_to_clip_by_name(clip_name)

# Layer volumes from smoothed intensity (synchronized stems)
func set_intensity(x: float) -> void:  # x: 0..1, already smoothed
    var sync := music_player.stream as AudioStreamSynchronized
    if sync:
        sync.set_sync_stream_volume(1, linear_to_db(clampf(x * 1.4 - 0.2, 0.001, 1.0)))  # percussion
        sync.set_sync_stream_volume(2, linear_to_db(clampf(x * 1.6 - 0.6, 0.001, 1.0)))  # lead
```

Import settings are part of implementation: loop on/off + loop
points, BPM/beat count/bar beats for interactive clips (beat/bar
transitions silently degrade to immediate if BPM is unset), WAV
compression mode, force-mono for positional SFX. Review `.import`
files in diffs like code.

## 11. FMOD / Wwise vs native — decision

| | Native Blazium/Godot | FMOD Studio | Wwise |
|---|---|---|---|
| Cost | Free, no licence | Indie free under revenue/budget limits (commonly quoted: <US$200k/yr revenue, <US$600k budget; logo required), then per-game fees | Indie free under production-budget limit (commonly quoted <US$250k), then per-title/per-platform fees |
| Authoring | In-engine resources + code; composer works in DAW, agents implement | DAW-like event/timeline authoring, live connect | Deepest authoring, states/switches, spatial audio, profiling |
| Adaptive music | Interactive + Synchronized + Playlist covers §3 design | Mature transition regions/quantisation | Mature interactive music system |
| Spatial/occlusion | Pan/attenuation/filter, area bus override; no geometry occlusion | Good spatialiser, occlusion options | Best-in-class propagation/portals |
| Pipeline risk | None new; headless/agent friendly | Bank build step, plugin/binary integration with Blazium fork **unverified**, licence tracking | Same, heavier; steeper learning curve |
| Fit for agents-only studio | High: text resources, scriptable, diffable | Medium: GUI authoring agents cannot easily drive headlessly | Low–medium |

**Decision proposal: native for Chapter 1.** Reasons: free-assets/
no-spend rule, Blazium fork plugin compatibility is unproven,
agent-driven headless workflow, and the §3 design fits
Interactive+Synchronized. Revisit triggers (any one, with Neonyne
gate for licence/spend): a human sound designer joins and demands
middleware; occlusion/propagation becomes a core mechanic; native
voice/CPU profiling proves inadequate on device; console ports need
middleware certification paths. If revisited, FMOD first (flatter
licence, DAW-like) unless spatial propagation is the driver (Wwise).
Licence figures above are secondary-source summaries checked
2026-12-27 — re-verify on vendor pages before any decision.

## 12. Production workflow (ticket-sized)

1. **Spec:** state table / SFX family list + references (≥3 reference
   games for substantial work, per master directive) + budgets.
   No composing before the table exists.
2. **Sketch:** one region set (Briarford explore/combat/sanctuary) or
   one SFX family, rough mix, in-engine placeholder-free candidate.
3. **Implement:** buses, manager, state machine, manifest rows,
   import settings; debug overlay for state/intensity/voices.
4. **Maker checks:** validator script, loop test, loudness measure,
   phone-speaker pass, voice-cap stress (max enemies + ultimates).
5. **Independent review:** another agent checks spec vs build,
   manifest vs files, state table vs behaviour (makers never
   self-QC proof claims).
6. **Listening gate:** Neonyne hears it (in game or capture with
   audio, as Neonyne prefers) and gives verdict. Iterate on verdict,
   not on agent taste. Record verdict + date in manifest/status.
7. **Device proof:** POCO X6 Pro run — latency feel, speaker mix,
   interruption behaviour, thermal/CPU with max voices. NOT RUN
   until actually run; never claim from desktop.

Benchmark references to study (listen, do not copy): how sparse
town/explore music stays out of dialogue's way; how combat layers
enter without a hard cut; how crystal/glass identities stay pleasant
over hundreds of hits; how telegraph audio stays readable on phone
speakers. Name the three references in the ticket.

## 13. QC listening checklist

Record PASS / FAIL / NOT RUN / BLOCKED per item. Listening items are
NOT RUN until a human listened; meter items need the measured number.

**Music / adaptive**
- [ ] State table behaviour matches spec (entry, exit hold, no flap
      when aggro flickers)
- [ ] Transitions land on beat/bar; no clicks, gaps, double-starts
- [ ] Layers enter/leave smoothly; any layer combination sounds
      intentional alone and stacked
- [ ] Stingers in key, cooldown respected, never overlapping mush
- [ ] Loops inaudible over ≥5 repeats; town loop not memorised in
      one visit
- [ ] Dialogue ducking: reading feels calm, music returns gently
- [ ] Sanctuary/death/victory resolves feel like punctuation

**SFX / information**
- [ ] Each enemy class telegraph identifiable eyes-closed; off-screen
      direction (left/right) correct vs screen
- [ ] Shard forms distinguishable by ear; combo pitch arc clear;
      ultimate + self-damage cost audible
- [ ] Hit-confirm tells material + success/crit without looking
- [ ] Elyra hurt / low-HP clear but not fatiguing; no alarm loops
- [ ] Footsteps match surface; no machine-gun repetition (variants)
- [ ] UI set survives 100 repetitions; dialogue tick mutable/off

**Mix / loudness / device**
- [ ] Integrated loudness + true peak measured on play capture
      (target §5.1), numbers recorded
- [ ] Phone speaker pass (POCO X6 Pro): telegraphs, hits, UI, music
      bed all readable at arm's length
- [ ] Earbuds/headphones pass: no harsh crystal stacking, pan sane
- [ ] Mono check: nothing critical disappears
- [ ] Max-chaos stress: ≤6 enemies, ultimates, stingers — no
      clipping, pumping, voice-steal of telegraphs
- [ ] Interruption test: background/foreground, Bluetooth
      disconnect, notification, pause menu
- [ ] Settings sliders: full range usable, mute works, persists
- [ ] Latency feel: tap→hit sound tight on device; Bluetooth noted
      as known-delay, visuals still carry telegraphs

**Pipeline**
- [ ] Manifest validator green; licences/provenance complete
- [ ] Import settings reviewed (loop, BPM/beats, mono, compression)
- [ ] Size budget (§7) measured in APK, not estimated
- [ ] Status labels honest: candidate vs usable vs
      final-by-listening-gate

## 14. Budgets summary (all proposals until device/listening proof)

| Budget | Proposal |
|---|---|
| Integrated loudness (play capture) | −18 LUFS ±2, true peak ≤ −1 dBTP |
| Music loop length | 32–64 s/segment; stingers ≤2 s, ≤8 in Ch1 |
| Simultaneous voices | 24–32 total, combat ≤12, telegraphs ≤3 |
| Variants per repeated SFX | ≥4 (or 3 + jitter); pitch ±1–1.5 st, vol ±1.5–2 dB |
| Audio size in APK (Ch1) | Music ≤25 MB, ambience ≤8 MB, SFX ≤12 MB |
| Formats | Music/ambience Ogg 64–128 kbps; short SFX WAV mono QOA-import; no MP3 loops |
| Sample rate | One project rate, 48 kHz proposal |
| Ducking | Dialogue −4 to −6 dB; telegraph −2 to −3 dB |

## 15. Open decisions for Neonyne (listening/identity gate)

1. Elyra motif + Briarford palette (§2): approve direction from a
   short in-engine sketch before full production.
2. Dialogue ticks: on by default, off, or per-speaker only?
3. Music presence: near-constant adaptive score vs long silences
   with ambience-led exploration?
4. Low-HP cue style and whether it can be disabled (accessibility).
5. Any reference games whose *audio feel* (not assets) to benchmark.

## 16. Sources

- Godot docs — AudioStreamInteractive (clips, transition table):
  https://docs.godotengine.org/en/4.3/classes/class_audiostreaminteractive.html
- Godot docs — AudioStreamPlayer3D (attenuation, listener, doppler):
  https://docs.godotengine.org/en/4.6/classes/class_audiostreamplayer3d.html
- Godot docs — Audio effects (compressor sidechain, HardLimiter):
  https://docs.godotengine.org/en/4.4/tutorials/audio/audio_effects.html
- Godot docs — Importing audio samples (WAV/Ogg/MP3 trade-offs, loops):
  https://docs.godotengine.org/en/4.1/tutorials/assets_pipeline/importing_audio_samples.html
- Godot docs — AudioStreamRandomizer (variants, pitch/volume jitter):
  https://docs.godotengine.org/en/latest/classes/class_audiostreamrandomizer.html
- Android Developers — Low latency audio (Oboe/AAudio, native rate):
  https://developer.android.com/games/sdk/oboe/low-latency-audio
- Adaptive music techniques (vertical/horizontal/stingers):
  https://starchild.music/blog/how-video-game-music-adapts
  https://gamedesignerx.com/blog/three-layers-and-a-stinger-an-adaptive-music-plan-small-teams-can-ship
- Loudness guidance summary (ASWG-R001 / GANG figures):
  https://voxbooster.com/blog/game-loudness-lufs-compliance-statistics-2026/
  https://steelmanaudio.com/learn/loudness-for-game-music-levels
- Middleware licensing summaries (re-verify with vendors):
  https://goodlisticle.com/blog/audio-engine-software
  https://gamedevguide.top/guides/adaptive-game-audio-middleware-guide/
- Free tools comparison (LMMS/Audacity/Ardour):
  https://www.gappsy.com/compare/ardour-vs-audacity-vs-lmms/
- Local: `tools/APPS.md` (LMMS/Audacity/SoX/ffmpeg/jsfxr
  pipeline rules), workflows 07 (combat telegraphs) and 08 (mobile
  performance), master directive + canon (gates, shard identity).
