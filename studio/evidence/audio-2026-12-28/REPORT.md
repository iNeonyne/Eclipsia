# Audio wiring audit — 2026-12-28

Scope: `game/scripts/audio/`, related tests, this evidence dir. No asset
edits/creation, no commit/push/APK. Other lanes' uncommitted files untouched.

## Verdicts

| Area | Verdict |
|---|---|
| Buses / routing / limiter | PASS (headless) |
| Volume/mute + persistence interplay | PASS with UI gap noted below |
| Cue files referenced vs present | PASS — 0 missing assets |
| Combat/dialogue/sanctuary emitters | FAIL (gaps below; files exist, no emitter/event) |
| Ducking | PASS after fixes below |
| Mobile polyphony/streaming (code audit) | PASS; device perf NOT RUN |
| Listening / mix / phone speaker | NOT RUN (always; no human listening) |
| Real-tree test run | NOT RUN — cold cache, see Method |
| `test_audio02_emitters`, `test_audio_vfx_registry`, `test_ui_phone_audio` | NOT RUN (need Main3D/VFX/UI classes; real tree cold) |

## Method

Real tree has no `game/.godot/global_script_class_cache.cfg`; a real-tree
run parsed 0 tests (`logs/baseline-realtree-coldcache-test_audio_wiring.log`,
exit 0 despite parse errors — do not trust exit code alone). Full `--import`
is the known 300–600 s cold-cache problem (truth/ch1-route evidence), so
targeted tests ran in a minimal scratch project (`/tmp/eclipsia-audio-test`)
containing byte-identical copies of the 3 audio scripts, the 3 test files
below, and `assets/audio/` (hashes in `sha256.txt`, verified identical).
Blazium `~/workspace/tools/blazium/blazium --headless --aw-file=...`:

- `test_audio_wiring`: 11 tests / 658 asserts PASS
- `test_audio01_wiring`: 6 tests / 95 asserts PASS
- `test_audio03_hardening` (new): 10 tests / 53 asserts PASS

Baseline (pre-fix) wiring+audio01 also passed in the same harness; the new
tests pin bugs found by probing (probe results quoted in test comments).

## Buses, volume, persistence

- Buses Music/SFX/UI/Ambience → Master, created idempotently in code (no
  `default_bus_layout.tres`, no `[audio]` section in project.godot).
  Audit gains Music/SFX/UI 0 dB, Ambience −5 dB; master limiter ceiling
  −1 dB, threshold −3 dB. One-time mix apply (`static _mix_applied`) does
  not stomp later HUD volumes.
- `set_volume(bus, linear)`: clamped, squared perceptual map, slider 1.0 =
  audit gain (Ambience stays −5 dB), mute at ≤0.001, emits `volume_changed`.
- Persistence lives outside the audio layer by design:
  `PauseSettingsPanel` writes `volume_master/music/sfx/ui/ambience`
  (defaults 1.0/0.8/0.9/1.0/1.0) to `user://settings.cfg`, applies via
  `AudioWiring.set_volume`, and main re-applies after wiring exists.
  Mute persists as 0.0. Audio layer itself persists nothing.
- Gap (UI/integrator scope, not fixed here): `Hud` has a second volume
  panel that routes through the same manager/fallback but never writes
  `settings.cfg`; HUD changes revert on restart to panel values, and the
  two panels can show stale values relative to each other. HUD fallback
  also does `clampf(NaN)` unguarded (audio layer now rejects NaN).

## Cues referenced vs present — missing assets: NONE

92 cues, 111 variant files, all present on disk, 0 unwired files on disk,
0 missing. Music 5 stems + ambience 8 loops are OGG with `.import loop=true`
(and loop forced at runtime on a duplicate). 98 SFX WAV, 48 kHz, 97 mono +
1 stereo, QOA-compressed import (`compress/mode=2`), 57 s total, 13.3 MB
all audio. **No missing-asset list; nothing needs asset-creation approval.**

Emitter gaps (asset present, cue wired, but no registry event and no
gameplay emitter found; integrator/main scope — not fixed here):

- Enemy per-archetype alert/attack/hit/defeat ×4 archetypes (16 cues).
  Non-boss telegraphs all dispatch `telegraph_enemy` (frontline cue)
  regardless of archetype; `enemy_rusher/shield/swarm_telegraph` unused.
- Boss: `boss_rise/slam/sweep/stagger/defeat`, `boss_telegraph_sweep/pool`
  (only `boss_telegraph_slam` via `telegraph_boss`).
- Skills: `dawnbrand_cast/arc/impact/ready` (skill dispatch reuses
  hit/swing); enemy death reuses `weakness_hit`, not defeat cues.
- Sanctuary services: `sanctuary_cleanse/secured/menu_open/menu_close/
  repair_confirm` (heal/resonance are wired); `gate_resonance_open/denied`,
  `repair_start/complete/denied`, `save_confirm`, `interact_prompt`,
  `analysis_complete`, `level_up`, `pickup_material`, `low_hp_warn`,
  `shield_block`, `stagger_break`, `landing`, `skid`, `ui_choice`,
  `step_wood` (no wood surface tag in SurfaceResponse).
- Dialogue: advance + skip wired, text-only (no voices, by design);
  `ui_choice` unused.

## Ducking

- Dialogue: music player −8 dB (main-owned start/finish; `bind_dialogue`
  available but deliberately not also bound in main).
- Priority: telegraph/player-hurt/death/boss-slam cues duck music −5 dB
  for 0.7 s, stacks with dialogue (−13 dB), expiry timer now runs in pause.
- Controller profiles (bus-level): ultimate Ambience −3, pause
  Music −6/Ambience −12/SFX −12 held, death Music −10/Ambience −8;
  stacked cap −14 dB/bus; dialogue/telegraph profiles refused by the
  controller (wiring-owned, prevents double-duck). Note death also gets
  the wiring priority duck, so music totals −15 dB on death — flagged for
  ear tuning, not changed (listening NOT RUN).

## Mobile performance (code audit; device NOT RUN)

- Polyphony hard-capped: 12 SFX + 4 UI one-shot players (priority voice
  stealing, telegraphs never stolen by footsteps/UI), 2+2 music/ambience
  crossfade players = 20 players max. 40 ms identical-cue stack guard +
  per-event registry cooldowns (30–500 ms).
- Streaming: music/ambience OGG decode (2 streams steady, up to 4 during
  1.5 s crossfades); SFX loaded on demand and retained by resource cache —
  worst case all 98 SFX resident after first plays, no preload-all hitch.
  One-shot streams now cached in the wiring (no per-play path lookup/load),
  and pool-refused cues no longer load or consume variant rotation.
- No per-frame audio work except duck-controller `update` over ≤3 buses.

## Bugs fixed (all pinned by `test_audio03_hardening.gd`)

1. `set_volume(NaN)` returned true and poisoned stored volume;
   `set_bus_volume_db(NaN)` set bus volume to NaN. Both now reject NaN;
   `get_volume` guards externally-poisoned buses; `set_bus_volume_db`
   now emits `volume_changed` like `set_volume`.
2. `duck_priority(NaN)` left its timer stopped = priority duck stuck on;
   fade NaN would stick a silent channel in-tree. Fade/duck seconds are
   sanitized (NaN→default, inf clamps).
3. Priority-duck timer was pausable while music players run in pause:
   music stayed ducked for the whole pause. Timer is now `PROCESS_MODE_ALWAYS`.
4. `AudioDuckController.acquire(profile, NaN)` held forever; now rejected
   (inf = held). `update(NaN/≤0)` no longer poisons offsets.
5. Duck acquired before its bus existed silently never applied; bases are
   now captured lazily in `update` once the bus appears.
6. `release_all` used the last-noted release rate (death+pause released
   at pause's 0.4 s instead of death's 1.5 s); now slowest wins.
7. Bus recreated after the one-time mix apply came back at 0 dB (Ambience
   lost −5 dB audit gain); newly created buses get audit gain, and a
   removed master limiter self-heals in `ensure_buses`.
8. `bind_dialogue` from a second live wiring double-connected (double
   advance cues); now single-owner, rebinds after owner is freed.
9. `pool_busy_count(unknown)` silently reported the SFX pool; now −1.
   `validate()` flags cues with no variants; empty variant lists no
   longer crash stream loading.

## Files changed

- `game/scripts/audio/audio_wiring.gd` (modified)
- `game/scripts/audio/audio_duck_controller.gd` (modified)
- `game/tests/gdscript/test_audio03_hardening.gd` (+ `.uid`, new)
- `studio/evidence/audio-2026-12-28/` (this report, logs, sha256.txt)

`audio_event_registry.gd` audited, unchanged. No assets touched.
