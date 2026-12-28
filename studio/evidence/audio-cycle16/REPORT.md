# Audio cycle16 — Q-9 Signature unique cue gap — 2026-12-28

Scope: `game/scripts/audio/`, Signature dispatch sites in
`game/scripts/main_3d.gd`, 2 new candidate WAVs + `.import` +
`game/assets/audio/REGISTRY.json` entries, audio tests, this evidence
dir. No git/commit/push, no workflows, no APK. Candidate cues only.

## Verdicts

| Area | Verdict |
|---|---|
| Registry/events audit | PASS (headless/static) — 82 events / 94 cues / 113 files, 0 missing, 0 unwired, 0 registry↔disk mismatch (`logs/audit.txt`) |
| Signature unique cue gap | FIXED (candidate) — was slam telegraph + slam impact; now own telegraph + strike cues/events/verbs, wired at windup grant + strike |
| Candidate cue generation | PASS (deterministic, re-run hash-identical) — original synth, no samples/voices |
| Headless tests | PASS — 5 files, 37 tests / 1202 asserts (scratch harness, below) |
| `main_3d.gd` parse | PASS — `--check-only` exit 0, no errors (`logs/main_3d_check_only.log`) |
| Real-tree import / in-game Signature fight | NOT RUN (scratch import only; other lanes active in tree) |
| Listening / mix / phone speaker | **NOT RUN** (always; Neonyne ear owed) |
| Independent QC | NOT RUN (maker lane; coordinator to route) |

## Audit (pre-fix state)

- 80 events / 79 distinct event cues / 92 wiring cues / 111 files;
  every file wired, every one-shot cue covered by ≥1 event (only
  shared cue: legacy `telegraph_enemy` alias = frontline telegraph),
  music 5 + ambience 8 via state/zone maps, `REGISTRY.json` 111/111.
- Main dispatch literals all resolve to registered events; enemy/boss
  emitter API (`emit_enemy`/`emit_boss`) integrated since cycle2.
- **The gap:** Q-9 Signature (boss-only ring/annulus, 1.05 s windup,
  sole band above heavy; doc06 Q-9 requires unique
  pose/shape/colour/**sound**) had no cue, event or boss verb. In
  `main_3d._tick_one_enemy` the ring windup fell through
  `lane ? telegraph_sweep : telegraph_slam` and the strike through
  `lane ? sweep : slam` — audibly identical to an ordinary P1 slam,
  despite the white annulus marker. No `signature` string existed
  anywhere in the audio layer or `REGISTRY.json`.
- Still registered-but-silent (no emitter, unchanged this cycle):
  `analysis_complete`, `repair_start`, `repair_complete`,
  `sanctuary_menu_open/close`, `shield_block` (no block verb),
  `step_wood` (no wood surface tag), `telegraph_boss_pool` (no pool
  attack in `attack_params`), legacy `telegraph_enemy`.
  Provisional archetype aliases remain: bruiser→shield family,
  caster→swarm family (dedicated cues = future candidate work).
  `ui_skip`/`ui_tap` still play via `UiKit.play_ui_cue` directly,
  bypassing registry cooldowns (pre-existing, noted not fixed).

## Candidate cues generated

Generator: `generate_signature_cues.py` (this dir; deterministic
seeds 1601/1602, re-run produces hash-identical WAVs + registry).
48 kHz 16-bit mono WAV, peak-normalised to boss tier, DC removed,
clean zero endpoints, QOA import (`compress/mode=2`) like the pack.
Editor-regenerated `.import` UIDs adopted
(`uid://ctflo21gxwfme` / `uid://ctflo21gxweme`).

| Cue | Dur | Peak | RMS | Identity |
|---|---|---|---|---|
| `boss_telegraph_signature` (`sfx_boss_telegraph_signature.wav`) | 1.05 s = exact Signature windup | −2.0 dBFS | −9.52 dBFS | 5 accelerating white-crystal pulses (A5 C6 E6 G6 C7, inharmonic partials, last at 0.94 s) over rising 196→392 Hz body sweep + hiss; energy 1–3 kHz 48.6%, quintile RMS rises −11.8→−7.5 dB |
| `boss_signature_strike` (`sfx_boss_signature_strike.wav`) | 0.90 s | −1.5 dBFS | −14.04 dBFS | Sub drop 98→36 Hz + lowpassed boom + crystal cluster, second annulus crack at 0.16 s (ring, not filled circle), faint third at 0.34 s |

Measured distinctness vs existing boss telegraphs (same analysis):
slam = 0.80 s sustained, 78.8% energy 100–300 Hz, flat quintiles;
sweep = 0.70 s, 79.7% 300–1000 Hz; pool = 0.70 s, 97% 100–300 Hz.
Signature telegraph is the only pulsed, rising, >1 s, 1–3 kHz-led
cue; strike RMS sits between sweep impact (−14.7) and slam (−16.6)
at slam peak. Audibility/identity by ear: NOT RUN.

## Wiring

- `audio_wiring.gd`: both cues in `CUES`; telegraph tier 0
  (contains "telegraph"), strike added to `PRIORITY_1_CUES`
  (sole band above heavy, never stolen by ordinary combat) and
  `PRIORITY_DUCK_CUES` (like `boss_slam`); both priority-duck music.
- `audio_event_registry.gd`: events `telegraph_boss_signature`
  (pri 0, cooldown 500 ms, duck `telegraph`) and
  `boss_signature_strike` (pri 1, 500 ms, duck `telegraph`);
  boss verbs `telegraph_signature` / `signature_strike` in
  `BOSS_EVENTS`. `validate()` now fails loud if either Signature
  cue ever equals the slam pair or the verbs stop resolving.
- `main_3d.gd` (2 surgical sites, explicit if/elif):
  windup grant — `signature` in `attack_params` →
  `telegraph_signature`, else lane→sweep / circle→slam unchanged;
  strike — snapshot `strike["signature"]` → `signature_strike`,
  else lane→sweep / circle→slam unchanged. Snapshot (not live
  params) decides the strike cue, matching hit-area truth.
- `REGISTRY.json`: 2 entries (H-07, seeds, trigger, visual twin,
  licence) inserted with the boss set; 113 assets, valid JSON.
- Tests: counts updated 80→82 events, 92→94 cues, 111→113 files,
  79→81 covered one-shots; new `test_audio05_cycle16.gd` (+`.uid`)
  pins uniqueness, tiers, verbs, emit + cooldown, validate counts.

## Method / evidence

Scratch harness `/tmp/eclipsia-audio-cycle16` (byte-identical copies
of 3 audio scripts + 5 test files + `assets/audio/`, hashes in
`sha256.txt`), Blazium 0.9.149 headless:

- `--import`: PASS, 113 assets, both Signature `.sample`s produced
  (`logs/import.log`).
- `test_audio05_cycle16`: 3 tests / 35 asserts PASS
- `test_audio04_cycle2`: 7 / 221 PASS
- `test_audio01_wiring`: 6 / 221 PASS
- `test_audio_wiring`: 11 / 672 PASS
- `test_audio03_hardening`: 10 / 53 PASS
- Real-tree `main_3d.gd --check-only`: exit 0, no output errors;
  file hash unchanged by the check.
- `test_audio02_emitters` / `test_audio_vfx_registry` /
  `test_ui_phone_audio`: NOT RUN this cycle (need Main3D/VFX/UI
  classes; unchanged by this lane except counts they don't pin —
  verify at integrator/QC pass).

## Files changed

- `game/assets/audio/sfx/sfx_boss_telegraph_signature.wav` (+`.import`, new)
- `game/assets/audio/sfx/sfx_boss_signature_strike.wav` (+`.import`, new)
- `game/assets/audio/REGISTRY.json` (2 entries)
- `game/scripts/audio/audio_wiring.gd`, `audio_event_registry.gd`
- `game/scripts/main_3d.gd` (Signature dispatch only)
- `game/tests/gdscript/test_audio05_cycle16.gd` (+`.uid`, new);
  count updates in `test_audio01_wiring.gd`,
  `test_audio04_cycle2.gd`, `test_audio_wiring.gd`
- `studio/evidence/audio-cycle16/` (report, generator, logs, sha256)

No commit/push/APK. Listening NOT RUN — candidate identity, level
vs boss stem, and phone-speaker readability all owed to Neonyne ear
before any final claim.
