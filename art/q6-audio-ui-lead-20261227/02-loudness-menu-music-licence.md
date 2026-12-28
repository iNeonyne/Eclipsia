# 02 — Loudness table, menu-music normalised spec, licence re-check

Target (ui-systems-specs): music −18 LUFS-I ±2, true peak ≤ −1 dBTP,
perceptual sliders, limiter is safety only. Provenance per row:
**[audit]** = Q-14/pack record (validator re-run NOT RUN, known crash);
**[measured 2026-12-27]** = ffmpeg loudnorm run for this prep, read-only.

## Loudness table

| Item | LUFS-I | TP dBTP | Source | vs target |
|---|---:|---:|---|---|
| music_west_explore_stem | −18.2 | ≤−3.3* | [audit] | PASS |
| music_west_combat_stem | −17.0 | ≤−3.3* | [audit] | PASS |
| music_west_boss_stem | −18.1 | ≤−3.3* | [audit] | PASS |
| music_west_sanctuary_stem | −18.1 | ≤−3.3* | [audit] | PASS |
| music_west_close_stem | −18.0 | ≤−3.3* | [audit] | PASS |
| amb_briarford_day / battlefield / hearth | −22.5 / −23.1 / −24.2 | — | [audit] | by design |
| Sanctuary hum / corruption pool | −27.8 / −25.3 | — | [audit] | ⚠️ may vanish on POCO speaker |
| Pack mixes 01–07 (stem+amb, unducked) | −17.6…−16.1 | −8.6…−2.5 | [audit] pack README | reference only |
| Pack 09 combat montage | −11.5 | −0.8 | [audit] | ⚠️ dense one-shots; not a mix target |
| **04 - Main Menu LOOP 85bpm** (59.29 s, 44.1k/16-bit stereo) | **−28.48** | **−14.44** | [measured] | −10.5 LU under target |
| 22 - Pause Menu LOOP 82bpm (23.41 s) | −24.28 | −13.58 | [measured] | −6.3 LU under |
| 03 - Intro Ominous LOOP 60bpm (42.0 s, LRA 18.4) | −21.48 | −2.89 | [measured] | ⚠️ gain alone clips (below) |

*Audit gives TP ceiling across stems, not per-stem; per-stem TP owed on
validator re-run. No DSP limiter in game — headroom-managed.

## Menu-music normalised spec (candidate, not integrated)

Preferred candidate: Free Epic Fantasy Music Pack
`04 - Main Menu LOOP 85bpm.wav` in gitignored
`AssetStorePackages/downloads/Assets/Free Music 01/LOOP VERSIONS/`
(not in project, not in the 123, raw file never committed/redistributed).

- **Linear gain +10.5 dB** → −18.0 LUFS-I, TP ≈ −3.9 dBTP. Headroom is
  ample: **no limiter, no compression, no loudnorm dynamic mode** —
  dynamics (LRA 6.0) preserved. Verify after gain with ffmpeg loudnorm;
  accept −18±1 LUFS, TP ≤−1.5 dBTP (margin for OGG encode overshoot).
- Encode OGG Vorbis (music-stem rule), keep 44.1 kHz stereo (no resample
  need), loop points sample-exact: check seam click/level over 10 loops,
  tail wrap not truncated (soundtrack QA gate).
- Wire as menu/title cue only via `ProductionAudio.PlayMusic` on boot/
  menu state; explore stem remains in-world. Transition menu→explore on
  game start = crossfade on bar boundary or authored fade — undefined
  jump = FAIL. Pause must duck/thin current music, **not** restart a
  separate pause track (spec) — so `22 - Pause Menu` (+6.3 dB → TP −7.3,
  technically clean) is **not recommended** despite measuring well.
- `03 - Intro Ominous` rejected as drop-in: +3.5 dB to −18 pushes TP to
  ≈+0.6 dBTP; would need limiting/compression that changes its character,
  and LRA 18.4 risks inaudible-to-startling swings on phone speaker.
- Identity risk (Neonyne ear): external track carries no Elyra/Threnos
  motif; menu is first impression. Alternatives: keep explore at boot
  (motif-consistent, zero licence risk) or original LMMS menu cue.
  Maker recommendation: licence-check first, render normalised preview
  into listening pack, decide by ear — do not wire before both.
- Registry row required before shipping (id, trigger, duration, licence/
  source, status=candidate); THIRD_PARTY entry updated in same pass.

## Licence re-check list (BLOCKED until all answered from listing/EULA)

Pack: Free Epic Fantasy Music Pack, Asset Store id 382266
(`Docs/THIRD_PARTY.md`: extra terms "no AI training/derivatives" recorded
2026-12-26 — re-verify current listing text, do not rely on summary).

- [ ] Exact extra terms today: derivatives barred? Does gain-normalise +
      OGG re-encode + loop trim count as a derivative/edit under them?
      (If edits barred → candidate dead unless used bit-exact, which
      fails loudness; fall back to explore/original.)
- [ ] Embedded-in-built-game use allowed; raw-file redistribution barred
      (keep gitignored, out of public repo, out of Final Assets Space).
- [ ] Commercial/free-game use, credit/attribution wording if required.
- [ ] AI-training clause scope: does it bind our agents/tools in any way
      beyond not training on the files? Record answer verbatim.
- [ ] One-seat/account scope: Neonyne's My Assets licence covers build
      by agents on this machine? Any per-seat condition?
- [ ] Same re-check template applied to Music For Your RPG (Sound Guild,
      −20…−24 LUFS backup) and Timbeaux SFX before any track from them
      is wired — none is cleared by this prep.
- [ ] Record: listing URL, date checked, terms snapshot reference,
      checker (not maker) in `Docs/THIRD_PARTY.md` before integration.
