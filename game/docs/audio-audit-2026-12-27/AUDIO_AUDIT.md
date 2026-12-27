# Eclipsia Chapter 1 audio audit — 2026-12-27 (candidate, NOT final)

Status: **production-candidate, listening verdict NOT RUN** (Neonyne ear +
phone speaker owed, master ruling 5). Nothing published/sent. Production
files in `assets/audio/` were **not overwritten**; normalized candidate pack
is internal at `~/workspace/studio-prep/audio-audit-2026-12-27/`
(`normalized/`, `listening/`, `MANIFEST.json`). Integrator installs only
after independent QC + listening verdict. Makers do not self-QC: this audit
is measurement, not a final pass.

Method: ffprobe + ffmpeg `loudnorm` measurement (integrated LUFS / true
peak) on all 111 files, decoded-waveform peak/RMS/DC/silence/seam analysis
(`audit.json` beside this file), cue-map cross-check vs
`scripts/audio/audio_wiring.gd` and call sites in `scripts/main.gd`.
Tools: ffmpeg 9.1, SoX 14.4.2 (`~/workspace/tools/bin/sox`). LMMS 1.2.2 /
Audacity 4.0.2 present but not needed — sources are deterministic numpy
synth (registry method), no LMMS project exists to re-render; Audacity
edits were done equivalently in SoX/ffmpeg batch. No new composition in
this ticket.

## Inventory (verified)

| Set | Files | Duration | Size | Format |
|---|---|---|---|---|
| Music stems (West, 72 BPM, 8 bars) | 5 | 26.667 s each | 0.93 MB | OGG stereo 48 kHz, **43–68 kbps (too low)** |
| Ambience loops | 8 | 12–60 s | 4.59 MB | OGG stereo 48 kHz, 62–154 kbps |
| SFX one-shots | 98 | 57.0 s total | 5.62 MB | WAV mono 48 kHz 16-bit (1 stereo) |
| **Total** | **111** | | **12 MB** | all 48 kHz, no dup hashes, no clipping, no DC, no head silence >50 ms |

Registry `assets/audio/REGISTRY.json` lists 111 assets but names the 13
loops as `.wav`; on disk they ship as `.ogg` (WAV masters live outside the
project in `~/workspace/your_files/ch1-audio/`). Registry should be
corrected to shipping filenames at integration.

## Findings (measured)

1. **FAIL — `music_west_close_stem` is half silence.** 13.333 s music +
   13.333 s digital silence; integrated −14.07 LUFS is meaningless and the
   loop would hang silent for half its length. Candidate repair in pack:
   first half repeated to restore 26.667 s stem sync, then −18 LUFS.
   Musical repetition needs Neonyne's ear; proper fix is re-synth of a
   full 8-bar close cue.
2. **FAIL — summed stems clip.** explore+combat = −15.57 LUFS, TP
   −0.51 dBTP; adding one boss telegraph one-shot peaks **+0.93 dBTP**
   (audible clipping). `audio_wiring.gd` has no limiter and no tier-1
   ducking (registry already flagged this 2026-12-26; still open).
   Required at integration: master limiter (ceiling −1 dBTP), combat
   layer at −6 dB relative, ambience bus −5 dB, telegraph/player-hurt/
   death duck music ≈ −4…−6 dB.
3. **Music loudness mostly on target:** explore −18.44, sanctuary −18.38,
   boss −18.39 LUFS (target −18 ±2 PASS); combat layer −17.03 (hot for a
   layer — see bus gain above); close broken (above).
4. **Ambience 4.6–10.2 LU under target:** −22.62 (Briarford day) to
   −28.16 (sanctuary hum). Registry intent is ambience ≈5 LU under music
   (−23 effective), so files were normalized to −18 LUFS in the pack with
   a documented −5 dB Ambience bus gain (hum/pool −8 dB in mixes) —
   effective −23, consistent across areas instead of today's 5.5 LU
   spread between areas.
5. **SFX tiering is correct and must not be LUFS-normalized.** Peaks are
   deliberately tiered: footsteps −18 dBFS, UI −8…−16, hits −4…−9,
   telegraphs −2…−3.5, boss slam −1.5; max true peak −1.5 dBTP (PASS
   ≤ −1). Integrated LUFS is −inf/gated for most <0.3 s one-shots —
   forcing −18 LUFS would raise footsteps ~+14 dB and destroy the mix
   hierarchy. Pack copies preserve tiers, adding only 1 ms-in/5 ms-out
   de-click fades (several one-shots end non-zero, e.g. boss_slam).
6. **Wiring gap is the biggest Ch1 risk: 68 of 111 files are not in the
   cue map**, and `main.gd` calls only 9 cues. Unwired includes **all**
   enemy alert/attack/hit/defeat/telegraph (20), all boss
   telegraph/slam/sweep/stagger/defeat (8), death transition, level-up,
   pickup, repair set, sanctuary menu/cleanse/secured, gate resonance,
   dirt/ford/wood footsteps, close stem, Aldenmere/interior ambience,
   corruption-pool and sanctuary-hum loops. Canon requires every damaging
   attack telegraphed in sound — today no telegraph sound can play.
7. **Loop flags:** all 13 OGG `.import` files have `loop=false`; looping
   is enabled at runtime on a duplicated stream. Works, but fragile —
   set loop points in `.import` at integration so any other player loops
   correctly. Master WAV seams are clean (combat master starts/ends at
   0); OGG seam deltas are encoder artefacts, reduced by q6 re-encode
   from WAV masters in the pack (not lossy-to-lossy).
8. **Bitrate:** music stems 43–68 kbps stereo Vorbis will smear pads/
   reverb tails on headphones. Pack re-encodes at SoX `-C 6` from WAV
   masters. Ambience 62 kbps hum is fine (near-sine), others re-encoded
   q6 too.

## Chapter 1 music/SFX gaps (missing, not just unwired)

Music (one West track exists; cue-sheet states missing):
- Title/menu cue (close stem was presumably this; broken, see #1)
- Victory stinger (boss defeat → sanctuary resolution) and defeat/death
  sting (death → sanctuary return)
- Boss intro sting + phase-2 layer; pre-combat tension layer
- Dialogue-thinned variant (today: ducking only, and ducking is not
  implemented in the mix path)
- Briarford night / interior music variant (ambience exists, music doesn't)
- Aldenmere approach is Ch1-adjacent; ambience exists, no music state

SFX:
- Form-switch morph + skill-ready / cooldown-denied (Dual Blades set has
  assembly/swing/hit/finisher only); Dawnbrand ready exists, unwired
- Quest complete / objective update, map open/close, inventory, shop buy/
  sell, chest/door/lever/bridge interact variants (only generic interact)
- Weather (rain/wind gusts), ford/water ambience loop (ford footsteps
  exist), fire/hearth crackle is interior ambience only
- Enemy caster/bruiser families if they enter Ch1 (4 families covered:
  frontline/rusher/shield/swarm × 5)
- Elyra low-HP heartbeat layer, stagger-break exists unwired; hitstop/
  perfect-dash accent if those mechanics land
- Footstep variation: 3 takes × 6 surfaces is thin for hours of walking;
  add pitch/volume randomisation in wiring before recording more

Priority order: (1) wire telegraphs/enemy/boss/death cues + limiter/duck
(integration ticket), (2) fix/replace close stem + title/victory/defeat
stingers, (3) install normalized pack after listening verdict,
(4) tension/boss-phase layers, (5) UI/quest/shop SFX.

## Normalized candidate pack

`~/workspace/studio-prep/audio-audit-2026-12-27/`
- `normalized/music|ambience/*.ogg` — 13 loops from WAV masters, SoX gain
  to **−18.00 LUFS target, TP ≤ −1 dBTP**, OGG q6. Per-file before/after
  LUFS, gain, bus gain, hash in `MANIFEST.json`.
- `normalized/sfx/*.wav` — 98 one-shots, tier peaks preserved, de-click
  fades (SoX `fade t 0.001 <dur> 0.005`).
- `listening/01–07_*.mp3` — internal mixes at documented bus gains with
  −1 dBTP limiter: explore+battlefield, combat layered, boss, sanctuary,
  Briarford day, close-repaired loop ×2, SFX tier montage (UI → steps →
  dash → blade → Dawnbrand → telegraphs → boss → hurt → heal → unlock).
  **Internal only — not sent to Neonyne in this ticket** (verdict later).

## Validation

- PASS: 111/111 files measured; 0 clipped, 0 duplicate, 0 missing from
  disk; cue-map paths all exist (43 wired, 0 broken).
- PASS: pack loops re-measured after encode (values in MANIFEST.json).
- FAIL (pre-existing, not introduced): close stem silence; stem-sum
  clipping without limiter; 68 unwired cues.
- NOT RUN: listening verdict (Neonyne), phone-speaker/mono check, in-
  engine mix proof, device thermal/perf. No Blazium run in this ticket
  (audio-only; wiring unchanged).

## Next task

Integrator ticket: install pack + `.import` loop flags + limiter/ducking/
bus gains from MANIFEST.json, wire the 68 cues (telegraphs first), then
independent QC + Neonyne listening pack verdict.

**FIX cycle D 2026-12-27: integrator ticket DONE** (pack installed
111/111 hash-verified, loop=true x13, limiter -1 dB, bus/cue gains,
priority duck, 111/111 cues wired, main call sites; Autowork 204/5027
PASS, autotest PASS). Remaining: independent QC + Neonyne listening
verdict (NOT RUN), phone-speaker check, missing cue-sheet states
(title/victory/defeat stingers etc. above).
