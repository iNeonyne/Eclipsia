# AUDIO-01 — audio wiring proof (cycle3)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Listening verdict: **NOT RUN** (Neonyne gate; no listening/mix claim).
Playbooks: 14 §5/§10, 109 (via find_playbook.py). Touch: `scripts/audio/*`,
new test, this report + boot log. No new music/SFX generated.

## Audit counts

- Registry events 17 → **19**; music states 5, ambience zones 8,
  duck profiles 5 (2 wiring-owned, 3 controller-owned).
- `main_3d.gd` emits 16 unique events; **2 were unregistered**
  (`quest_update` ×3, `interact_confirm`) → `unknown_event` silence.
  Now 16/16 covered.
- Orphan registry events (no production emitter): 3 —
  `elyra_heavy_hurt`, `hit_resist`, `dialogue_advance` (cue itself
  plays via `bind_dialogue`).
- Music states emitted 1/5 (`explore`); ambience zones 1/8
  (`briarford`). Cues 92, wired files 111/111, missing files 0;
  **55 cues have no emitter and no registry event** (enemy/boss
  alert/attack/hit/defeat, dawnbrand, ui_cancel/denied/choice/skip,
  gate/repair/sanctuary-menu, `step_wood`, …).
- Buses Music/SFX/UI/Ambience → Master, limiter ceiling −1 dB;
  gains 0/0/0/−5 dB. Voices: SFX pool 12 + UI pool 4 + music 2 +
  ambience 2 = 20 (14 §5.4 cap 24–32).

## Fixes (allowed files only)

1. Registry: added `quest_update`→`unlock_card` (UI, 500 ms cooldown)
   and `interact_confirm`→`interact_confirm` (UI). `validate()` now
   fails on bus≠routed-bus, priority≠cue-priority, looping-channel
   event cues, bad cooldown, duck profile bus/boost/timing errors.
   Registry `bus`/`priority` were previously decorative.
2. Wiring: `bus_for_cue()`/`cue_priority()` are the single routing/
   priority truth (interact/save/unlock/analysis cues → UI, was SFX).
   Pool stealing was always slot 0; now oldest lowest-priority, and
   a lower-priority cue is refused rather than stealing a telegraph.
   Separate UI pool (4, runs in pause); music players run in pause
   (ducked), ambience/world SFX pause. 40 ms identical-cue stack
   guard in `play_cue` (direct callers bypassed the registry guard).
3. Bus volumes: slider 1.0 now equals audit bus gain (Ambience
   −5 dB); previously touching the slider erased the −5 dB offset
   and `get_volume` reported 0.56 at full. Pre-defined buses are
   re-sent to Master; an existing limiter's ceiling is corrected.
4. Duck controller: runs in pause; released/expired profile's own
   `release_s` governs (was fixed 0.8 s, plus a 30 dB/s floor that
   released the −10 dB death duck in ~0.3 s); HUD volume changes
   during a duck are absorbed instead of stomped; acquire+release
   before an update no longer leaves a stale captured base.
5. Stop-channel tweens are all tracked/killed on restart (a leftover
   stop-tween could silence restarted music); off-tree priority
   duck now expires on tree entry instead of sticking.

## Proof

- New `tests/gdscript/test_audio01_wiring.gd`: **PASS** 6 tests /
  95 asserts. Existing `test_audio_wiring` PASS 11/658,
  `test_audio_vfx_registry` PASS 11/164. (Autowork is off-tree, so
  dispatch uses a recording fake and pool stealing is proven via
  the pure `steal_index`; real one-shots refuse off-tree by design.)
- Headless boot (`--quit-after 600`, exit 0): log scan clean, zero
  audio errors — `audio01-boot.log` beside this report.

## Escalations (emitters outside `scripts/audio/`, not touched)

- `scripts/main_3d.gd`: music-state transitions (combat/sanctuary/
  boss/close) and 7 ambience zones never set; `pause` duck profile
  never acquired/released (also `scripts/ui/pause_settings_panel.gd`);
  `elyra_heavy_hurt`/`hit_resist` emitters missing.
- Combat/UI/world owners: emitters for the 55 orphan cues above.
- `scripts/hud.gd` / `scripts/ui/pause_settings_panel.gd`: direct
  AudioServer volume fallback stomps the Ambience −5 dB gain;
  pause panel has no Ambience/UI sliders, HUD has no UI slider
  (14 §5.2). Route both through `AudioWiring.set_volume`.

## CHANGELOG line

2026-12-28 · AUDIO-01 · audio · quest/interact events silent→registered,
pool slot-0 steal→priority steal + UI pool, ambience slider erased
−5 dB→preserved, duck release floored→profile timing · proof PASS
(tests+boot log), listening NOT RUN · rollback below.

## Rollback / QC owed

Rollback: revert `scripts/audio/audio_wiring.gd`,
`audio_event_registry.gd`, `audio_duck_controller.gd`; delete
`tests/gdscript/test_audio01_wiring.gd`. No save/canon/data change.
QC owed: independent code QC (maker ≠ QC), full Autowork suite,
device + Neonyne listening verdict — all NOT RUN here.
