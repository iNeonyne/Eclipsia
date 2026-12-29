# Cycle2 Lane G — Audio search/make — 2026-12-29

Ownership honoured: `~/workspace/your_files/cycle2-audio/` +
`studio/evidence/cycle2-laneG/` only. No publish/push/delete/spend,
nothing integrated into the game tree. Candidates only.

## Verdicts

| Area | Verdict |
|---|---|
| Existing inventory audit | PASS (static) — see below |
| Free licence-clean search | PASS — numbered list below, CC0 preferred |
| External download | **FAIL** — Kenney direct zips returned HTTP 403 (stale hash URLs from search index); no URL guessing, nothing downloaded. Licence itself verified CC0 on the live Kenney page. Retry via browser download button. |
| Procedural candidates made | PASS (technical) — 17 files, deterministic re-run hash-identical |
| Loop seams / peaks / loudness measured | PASS (measured, table below) |
| Listening / phone speaker / mix vs existing stems | **NOT RUN** — maker cannot hear; user listening verdict owed |
| Independent QC | NOT RUN (maker lane) |
| Integration | NOT RUN (out of ownership) |

## Existing inventory (game/assets/audio/, read-only audit)

Already present: 100 SFX WAV (blade swing/hit x4, finisher, dash, enemy
frontline/rusher/shield/swarm alert/attack/telegraph/hit/defeat, boss set
incl. signature telegraph/strike, UI tap/confirm/cancel/denied/choice/skip,
dialogue advance, steps dirt/ford/grass/marble/stone/wood x3, sanctuary,
gate, dawnbrand, pickup, level-up, low-HP…), 5 music stems
(explore/combat/boss/sanctuary/close), 8 ambience loops (Briarford day,
battlefield, road ruins, interior hearth/night, Aldenmere approach,
sanctuary hum, corruption pool). Prior evidence: audio-2026-12-28,
audio-cycle2, audio-cycle16 (listening NOT RUN there too).

**Gaps for Ch1 crater→Briarford (this lane's targets):** no crater
ambience/music identity; no Briarford dusk/night bed; single-crystal-blade
canon (shards appear on attack only) has only legacy
`dual_blades_assembly`; no generic RED mob telegraph distinct from the 4
archetype families; no ash/gravel steps; no quest-accept chime; no crystal
UI pair; no shard pickup.

## Numbered external candidates (search first, licence verified on page)

1. **Kenney RPG Audio** — kenney.nl/assets/rpg-audio — **CC0** (verified
   live page "CC0 License", 50 assets: footsteps, weapon, foley).
   Fit: blade/foley/step layers. Commercial: yes, no credit.
   Download: FAIL 403 this lane (see above).
2. **Kenney Interface Sounds** — kenney.nl/assets/interface-sounds —
   **CC0**, 100 UI sounds. Fit: UI backup set. Download: FAIL 403.
3. **Kenney Impact Sounds** — kenney.nl/assets/impact-sounds — **CC0**,
   ~130 impacts. Fit: hit layers. Not attempted (same route).
4. **RPG Sound Pack, artisticdude** — opengameart.org/content/rpg-sound-pack
   — **CC0**, 95 WAV (swoosh, sword clash, magic, UI, steps).
   Fit: combat/UI variety. Not downloaded (procedural covers gaps;
   grab only if user wants recorded-style layers).
5. **Dark Cavern Ambient, Paul Wortmann** —
   opengameart.org/content/dark-cavern-ambient — **CC0** (verified page),
   2 OGG, #2 continuous loop. Fit: crater/ruin bed alternative.
6. **Dark Shrine Loop, qubodup** — opengameart.org/content/dark-shrine-loop
   — **CC0**, OGG/FLAC/MP3. Fit: sanctuary/shrine.
7. **Rune Halls, sheetwise** — sheetwise.itch.io/rune-halls-bgm-loops —
   **CC0**, 8 seamless dungeon/fantasy loops OGG+WAV (Last Campfire /
   Moonwell Glade / Rune Library pitched for inn/village edge/shop).
   Fit: Briarford town alternative. itch download needs browser flow.
8. **Free Game Music Sampler, Gong Logic** —
   gonglogic.itch.io/free-game-music-sampler — royalty-free (NOT CC0:
   no resell/redistribute files), commercial yes, no credit; "Ashen Crown"
   dark-fantasy title + "Steel in the Ash" combat, WAV 48k + OGG seamless.
   Fit: combat/title reference. Licence-clean for game use, weaker than CC0.
9. **Freesound CC0 singles** (per-file licence check mandatory; CC BY-NC
   and legacy Sampling+ must be rejected): e.g. Wind Chime Gentle
   (_natiKatz, CC0), knife/sword swing 471097 (spycrah, CC0).
   Fit: one-off foley. Login needed to download — not attempted.

Rejected: Thornbell (CC0 but $5.99 — paid, no spend), CSAF Dark Fantasy
($11.24, royalty-free), Decaz ambient pack ($2.99, AI-generated),
chiptune village pack (CC0 but style clash), Sonniss (redistribution/AI
restrictions), any CC BY-NC.

## Procedural candidates made (original synth, no samples/voices)

Generator: `generate_cycle2_audio.py` (this dir, deterministic seeds,
re-run hash-identical — verified). Output:
`~/workspace/your_files/cycle2-audio/candidates/` + 3 listening MP3s.
Crystal family = inharmonic partials (bright/glassy per creative
direction §3.3); corruption colour = detuned pair in rumble stinger;
telegraph energy centred 0.7–2 kHz for phone-speaker audibility.

| File | Dur | Peak dBFS | RMS dBFS | Centroid |
|---|---|---|---|---|
| sfx_crystal_blade_assemble.wav | 0.70 | −4.0 | −18.0 | 5056 Hz |
| sfx_crystal_blade_swing.wav | 0.45 | −4.0 | −20.2 | 6782 |
| sfx_crystal_blade_dissipate.wav | 0.80 | −7.0 | −19.0 | 2580 |
| sfx_telegraph_red_mob.wav | 0.60 | −3.0 | −11.6 | 1342 |
| sfx_telegraph_red_lock.wav | 0.18 | −3.0 | −15.9 | 2016 |
| sfx_ui_crystal_confirm/cancel.wav | 0.40 | −8.0 | −21.3/−20.2 | 3767/1679 |
| sfx_quest_accept_chime.wav | 1.10 | −6.0 | −17.7 | 2694 |
| sfx_pickup_crystal_shard.wav | 0.55 | −7.0 | −21.7 | 5699 |
| sfx_crater_rumble_stinger.wav | 1.60 | −3.0 | −14.1 | 389 |
| sfx_step_ash_1..3.wav | 0.22 | −11.0 | −27.6..−29.4 | ~3.2k |
| amb_crater_wind_ash_loop.wav/.ogg | 16.0 | −12.0 | −25.0 | 1229 |
| amb_briarford_dusk_loop.wav/.ogg | 16.0 | −12.0 | −29.1 | 1001 |
| music_crater_explore_loop.wav/.ogg | 32.0 | −5.0 | −14.6 | 958 |
| music_briarford_town_loop.wav/.ogg | 32.0 | −5.0 | −15.2 | 1395 |

Loop seam |first−last|: crater amb 0.00023, Briarford amb 0.0030,
crater music 0.00006, town music 0.00039 (periodic construction +
wrapped tails; Briarford cricket pulse is the largest, still <−50 dBFS).
Integrated loudness (ffmpeg loudnorm, OGG): crater music −12.2 LUFS /
TP −4.5; town music −12.4 / −4.5; crater amb −24.0; dusk amb −27.9.
Hashes: `sha256.txt`. Measurements: `candidates/measurements.json`.

## Loudness / format spec (mobile, POCO-first)

- SFX: WAV 48 kHz 16-bit mono (engine QOA/ADPCM import), peaks:
  telegraph/stinger −3, blade −4, quest −6, pickup/dissipate −7,
  UI −8, steps −11 dBFS. Telegraph tier must duck music, never be stolen.
- Music: OGG Vorbis q5 stereo 48 kHz, loop, ≈−13±1 LUFS-I, TP ≤−3 dBTP
  (candidates −12.2/−12.4, TP −4.5 — PASS spec, ear check owed).
- Ambience: OGG q5 stereo loop, −24..−28 LUFS-I under music
  (candidates −24.0/−27.9 — PASS spec), bus −5 dB existing.
- Buses Music/SFX/UI/Ambience separate (existing), master limiter −1 dB
  ceiling (existing). Mono-compat + phone-speaker check: NOT RUN.

## Owed / next

1. User listening verdict on the 3 MP3s (keep / redo / direction).
2. Browser-route download of Kenney RPG+Interface (CC0) if recorded
   layers wanted; store outside repo, licence file kept with zip.
3. Independent QC + integration (registry/events/wiring) by owning lane
   only after verdict. Nothing here is final/done.
