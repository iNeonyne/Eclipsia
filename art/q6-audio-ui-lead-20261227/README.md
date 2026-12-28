# Q-6 audio/UI maker prep — decision pack (2026-12-27, candidate only)

Skills used: eclipsia-autonomous-studio, eclipsia_game_dev
(+ `ui-systems-specs.md`, `soundtrack-deep-merge.md`), game_making_workflow.
Live project read-only; nothing integrated, promoted, published or sent.
Screenshots OFF. Local-first.

## Status (honest)

- Audio: **116/123 wired, 7 unwired, 0 final** — candidate.
- UI: **114 PNG candidate, 0 final** (114/113/113 manifest mismatch owed).
- Listening verdict: **Neonyne's — NOT RUN** (agents cannot hear; no claim).
- POCO device proof (touch/HUD/mix): **NOT RUN**.
- `validate_audio.py` re-run: **NOT RUN / BLOCKED** (crashes on removed
  master paths per Q-14 audit) — LUFS numbers below are audit-record +
  fresh ffmpeg measurement of the menu candidate only, labelled per row.

## Files

1. `01-listening-pack-index.md` — decision-ready index over
   `~/workspace/your_files/ch1-audio-listen/` (10 MP3s), verdict form,
   stale-README correction.
2. `02-loudness-menu-music-licence.md` — loudness table, menu-music
   normalised spec (measured today), licence re-check list.
3. `03-ui-touch-hud-accessibility-audit.md` — phone-size audit from code
   geometry: HUD targets pass on POCO, menu rows/sliders FAIL 64 dp.
4. `04-remaining-wiring-7-clips.md` — exact owner/event/visual-twin/test
   per unwired clip; no proxy wiring.

## Decisions queued (max 3, for coordinator → Neonyne)

1. **Menu music**: adopt Free Epic Fantasy `04 - Main Menu LOOP`
   normalised (+10.5 dB, spec in 02) subject to licence re-check +
   listening, keep explore stem at boot (zero licence risk), or commission
   original LMMS menu cue (motif-consistent, slowest)?
2. **Menu-row/slider targets**: fix hit heights to ≥64 dp before device
   pass (03, FAIL rows) — maker ticket, no Neonyne taste call needed
   unless panel density must change.
3. **Listening session**: run pack 01 + checklist 03 (Q-14) on POCO
   speaker + headphones; record keep/rework/cut per set. Until then
   final count stays 0.

## Verdicts

| Check | Verdict |
|---|---|
| Pack index + verdict form prepared | PASS (this folder) |
| Menu candidate measured + normalised spec | PASS (measurement only) |
| Menu licence cleared | BLOCKED (re-check list in 02, not done) |
| Listening (Neonyne ear) | NOT RUN |
| POCO touch/HUD/mix device proof | NOT RUN |
| UI geometry vs 64–84 dp / 14 dp floor | FAIL (menu rows/sliders; HUD pass on POCO) |
| Colour-blind sim / grayscale / chaos frame | NOT RUN |
| 7-clip wiring | BLOCKED (no owner systems; exact list in 04) |
| validate_audio.py --lufs re-run | NOT RUN (known crash, Q-14 audit) |
| Final promotion | FAIL to claim — 0 final, independent QC owed |
