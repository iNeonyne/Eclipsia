# AUDIO-02 — emitters (cycle3)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Listening verdict: **NOT RUN** (Neonyne gate; no listening/mix claim).
Touch: `scripts/main_3d.gd` (audio emission only; slot/load/shadow
logic untouched), `scripts/ui/pause_settings_panel.gd`,
`scripts/hud.gd`, new `tests/gdscript/test_audio02_emitters.gd`,
one stale assert in `tests/gdscript/test_hud.gd` (VOLUME_BUSES now
includes UI), this report + `audio02-boot.log`. `scripts/audio/*`
untouched.

## Wired

- **Music states 5/5** (`main_3d.gd`): `_tick_audio_state` in
  physics + immediate refresh on start/dialogue/service/death/
  fast-travel; dispatch only on change. Priority boss (aggroed
  boss) > combat (aggroed, 4 s exit hold) > close (`*_close`
  dialogue, 20 s hold) > sanctuary (≤6 m of SANCTUARY_POS) >
  explore. Death/fast-travel clear combat hold so sanctuary is not
  masked. Pure table: `music_state_for`.
- **Ambience zones 8/8**: geography anchors reusing authored
  spawns/zones (`ambience_zone_at`: corruption_pool ford pocket +
  Gate Widow, battlefield west approach, aldenmere Ch2 ruin,
  road_ruins Veywatch/Millow-route/Ch2-close + far-from-town
  default, briarford town+spawn r32) with context overrides
  sanctuary_hum (near sanctuary), interior_hearth (Alba meal
  dialogues / service screen open), interior_night (close hold;
  "night close" per AUDIO_LISTENING_PREP). World lane owns
  refining anchors into authored zone volumes.
- **Pause duck**: panel acquires held `pause` profile on
  open_pause/open_settings, releases on close (all back paths go
  through close) and best-effort on _exit_tree. Main injects
  `duck_controller`/`audio_manager` seams; group/name lookup is
  fallback. Open/close before _ready no longer crash on null
  tree/root (was a real crash path).
- **Orphan emitters 3/3**: `elyra_heavy_hurt` on enemy strike
  ≥20 dmg (bruiser 24/boss 22; caster/frontline/rusher stay
  `elyra_hurt`); `hit_resist` when a hit lands during enemy
  hyperarmor (poise-resisted; 3D forms are not element-coded, so
  no elemental-resist hook exists — combat owner may refine);
  `dialogue_advance` dispatched from main on `line_shown`, with
  dialogue duck main-owned on started/finished.
  `AudioWiring.bind_dialogue` deliberately no longer bound, or the
  advance cue would double.
- **Volume stomping fixed**: pause panel routes through
  `AudioWiring.set_volume`; standalone fallback (panel + hud)
  applies the audit bus-gain offset itself (Ambience slider 1.0 =
  −5 dB, hud initial read 1.0 at −5 dB). Panel built before audio
  buses exist: persisted volumes re-applied deferred + by main
  after the audio lane (previously silently dropped at boot).
- **Sliders**: pause panel gains UI + Ambience sliders/defaults
  (1.0 = audit gain, persisted); hud gains UI row (panel height
  scales with row count, fits per test_hud).

## Proof

- New `test_audio02_emitters`: **PASS** 6 tests / 65 asserts
  (state table 5/5, zone anchors + overrides 8/8, heavy threshold
  vs archetypes, pause duck acquire/release, slider gain math,
  hud fallback).
- Audio+UI subset PASS: audio01 6/95, audio_wiring 11/658,
  audio_vfx_registry 11/164, hud 6/68, slice_ui_lane6 5/28,
  ui_front_end 5/24, ui_kit 4/92. Main: main_integration 8/95,
  integrator_main_lane 2/17, story_chain_main 2/33.
- Temporary in-tree probe (deleted after run): start
  explore/briarford → sanctuary/sanctuary_hum → battlefield/combat
  → corruption_pool/boss, dialogue_advance cue played, pause duck
  held/released through the real panel — all OK. Note: dialogue
  pauses the tree, so physics-tick transitions pause with it;
  dialogue-edge transitions refresh immediately instead.
- Headless boot (`--quit-after 600`, exit 0): zero error/audio
  lines — `audio02-boot.log` beside this report.

## CHANGELOG line

2026-12-28 · AUDIO-02 · audio emitters · music 1/5→5/5 states,
ambience 1/8→8/8 zones, pause duck never→held/released, heavy/
resist/dialogue-advance orphans→emitted, hud/pause fallback
stomped Ambience −5 dB→preserved + UI/Ambience sliders · proof
PASS (tests+probe+boot), listening NOT RUN · rollback below.

## Rollback / QC owed

Rollback: revert `scripts/main_3d.gd`,
`scripts/ui/pause_settings_panel.gd`, `scripts/hud.gd`,
`tests/gdscript/test_hud.gd` assert; delete
`tests/gdscript/test_audio02_emitters.gd`. Settings cfg gains
volume_ui/volume_ambience keys (harmless if left). No save/canon/
data change.
QC owed: independent code QC (maker ≠ QC), full Autowork suite,
device + Neonyne listening verdict, world-lane authored zone
volumes replacing anchor radii — all NOT RUN here. 55 orphan cues
from AUDIO-01 (enemy/boss/ui_cancel/…) remain combat/UI/world
owners' emitters.
