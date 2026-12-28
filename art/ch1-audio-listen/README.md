# Eclipsia Chapter 1 — listening pack for Neonyne (candidate, not final)

**Agents cannot hear.** Everything here is assembled and measured, not
listened to. Your ears are the QC for balance, harshness and taste;
the numbers below only prove loudness/peak safety. Audio status:
123 clips, 116 wired, 0 final. Listening + phone speaker/headphone
mix is the owed proof this pack exists for.

How made: shipping clips from
`Eclipsia/Assets/Resources/Production/Audio/` mixed at their authored
levels (no gain changes, limiter ceiling −1 dBTP), stems looped ×2
(26.7 s loop → 53.3 s) so you can hear the loop seam at ~26.7 s.
MP3 192 kbps for easy phone playback. Project read-only; nothing
deleted, published or pushed.

⚠️ Start at moderate volume: file 09 (combat SFX montage) measures
much louder than the music because one-shots are dense back-to-back.

## Files + measured loudness (ffmpeg loudnorm, integrated)

Target for music stems: **−18 LUFS ±2, true peak ≤ −1 dBTP**.

| # | File | What it is | Dur | LUFS-I | True peak |
|---|---|---|---:|---:|---:|
| 01 | `01-boot-menu_explore-stem_x2.mp3` | Boot music (explore stem — see gap: no menu/title stem exists) | 53.3 s | −17.6 | −5.1 |
| 02 | `02-briarford_explore-stem+briarford-day-ambience.mp3` | Briarford day: explore stem + village ambience | 53.3 s | −16.1 | −3.9 |
| 03 | `03-battlefield_explore-stem+battlefield-ambience.mp3` | Battlefield: explore stem + battlefield ambience | 53.3 s | −16.4 | −3.9 |
| 04 | `04-boss_boss-stem_x2.mp3` | Remnant boss stem | 53.3 s | −17.5 | −3.7 |
| 05 | `05-sanctuary_sanctuary-stem+hum-loop.mp3` | Sanctuary stem + sanctuary hum | 53.3 s | −17.1 | −4.4 |
| 06 | `06-combat_combat-stem_x2.mp3` | Combat stem (adaptive layer) | 53.3 s | −16.3 | −2.5 |
| 07 | `07-close_night-close-stem_x2.mp3` | Close/night stem (Alba night + chapter close) | 53.3 s | −17.3 | −8.6 |
| 08 | `08-briarford-interior_hearth-ambience.mp3` | Alba interior hearth ambience alone | 40.0 s | −23.5 | −11.6 |
| 09 | `09-combat-sfx-montage.mp3` | 29 combat SFX in sequence (timestamps below) | 32.0 s | −11.5 ⚠️ | −0.8 |
| 10 | `10-menu-ui-sfx-montage.mp3` | 12 UI/menu SFX in sequence | 11.9 s | −17.4 | −5.2 |

Source-stem measurements from the audio audit (single loop, OGG):
explore −18.2, combat −17.0, boss −18.1, sanctuary −18.1, close
−18.0 LUFS — all inside −18 ±2. Ambience sits lower by design
(Briarford day −22.5, battlefield −23.1, hearth −24.2, sanctuary
hum −27.8 LUFS); mixes above therefore read ~1–2 LU louder than
the stem alone. In game, music+ambience duck to 35% under priority
cues and 55% under dialogue — these files are unducked.

## Listening checklist

For each file, ideally once on phone speaker, once on headphones:

- [ ] **Balance** — does ambience bury the music in 02/03, or sit
      under it? Is the sanctuary hum (05) soothing or annoying?
- [ ] **Loop seams** — at ~26.7 s in 01/04/05/06/07: click, jump,
      or seamless? Ambience loops: 40 s (02/08), 12 s hum (05).
- [ ] **Harshness/fatigue** — any piercing highs (Caster chirps
      16.3 s, Dawnbrand 6.0–8.1 s in file 09)? Could you hear the
      combat stem (06) for a 3-minute fight without tiring?
- [ ] **Telegraph readability by ear** — file 09, 12.3–19.4 s:
      can you tell Frontline/Rusher/Shield/Swarm/Caster/Bruiser
      telegraphs apart blind? Boss sweep vs slam (21.4/23.7 s)?
- [ ] **Identity** — does boss (04) feel like the same world as
      sanctuary (05) and Briarford (02)? Does close (07) land the
      quiet ending?
- [ ] **UI** — file 10: tap/confirm/cancel distinct? Anything too
      loud, too gamey, or too similar to another cue?
- [ ] **Phone speaker** — bass loss acceptable? Bruiser thumps
      (19.4 s) and boss slam (23.7 s) still read without headphones?

## File 09 timestamps (combat SFX montage)

0.0 blade swing · 0.7 swing 2 · 1.4 blade hit · 2.1 hit 3 ·
2.9 finisher · 4.3 dash · 5.1 Dawnbrand ready · 6.0 cast ·
7.0 arc · 8.1 impact · **9.6 crystal morph (form switch)** ·
10.4 dual-blades assembly · 12.3 Frontline telegraph ·
13.3 Rusher · 14.3 Shield · 15.3 Swarm · **16.3 Caster
telegraph · 17.4 Caster attack · 18.2 Bruiser telegraph ·
19.4 Bruiser attack** · 20.2 boss sweep telegraph · 21.4 sweep ·
22.4 slam telegraph · 23.7 slam · 25.1 boss pool · 26.3 player
hit · 27.1 weakness hit · 28.1 sanctuary heal · 30.0 secured.
Machine-readable: `montage-timestamps.json`.

## Known gaps (honest)

- **No menu/title music stem exists** — boot plays the explore
  stem (file 01). A dedicated menu theme is unmade, not hidden.
- **Caster/Bruiser + crystal morph are no longer missing** (the
  old gap list is stale): Caster ×5, Bruiser ×5, `sfx_crystal_morph`
  and boss-pool were authored and wired 2026-12-26 (116/123
  wired). They are in file 09 — but nobody has heard them yet;
  that is exactly what this pack tests.
- **7 clips unwired** (no owner system, not faked):
  analysis-complete, repair-start, sanctuary repair-confirm,
  gate-resonance-denied, pickup-material, level-up, skid.
- **No volume-slider UI yet**, so in-game balance is fixed until
  that lands; your notes here set the target.
- Non-Dawnbrand skill/ultimate cues are locked in Chapter 1 and
  unmade. No voice acting anywhere (text only, by design).
- Candidate only: final audio status needs this listening pass +
  in-game/device mix proof by independent QC.
