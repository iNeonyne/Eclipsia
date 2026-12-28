# Audio/VFX lane (candidate; listening/visual/device NOT RUN)

Playbooks 14, 15, 24 (§8/§16 glow), 25 (§11 sync), 99.

## Audio (`scripts/audio/`)
- `audio_wiring.gd` (pre-existing): buses Music/SFX/UI/Ambience→Master,
  limiter −1 dB, all cue files, SFX pool, music/ambience crossfade,
  dialogue (−8 dB) + priority/telegraph (−5 dB) player-level ducking.
- `audio_event_registry.gd` (new): gameplay event→cue/bus/priority/
  cooldown table, music-state + ambience-zone maps, duck profiles.
  Gameplay sends events, never paths. `validate()` fails on any
  unknown cue/bus/profile.
- `audio_duck_controller.gd` (new): bus-level ducking for ultimate/
  pause/death only; refuses dialogue/telegraph (wiring-owned, avoids
  double-duck). Captures/restores bus base dB exactly.
- Integrator: create AudioWiring first (buses), then registry/controller;
  dispatch events in-tree (one-shots refuse off-tree by wiring contract).

## VFX (`scripts/vfx/`, scenes in `scenes/vfx/`)
- `vfx_manager.gd`: prewarmed pools (sparks 16, telegraph 6, sanctuary 4,
  shard transform 2, halo 12, surface 12) at scene origin. Steals oldest
  sparks/halo/surface only; telegraph/transform/sanctuary exhaustion
  fails loud (`pool_exhausted`). Quality LOW/MEDIUM/HIGH scales
  amount/ambient, never telegraph edge or shard count.
- `telegraph_marker_3d.gd`: flat mesh markers (circle/cone/line/ring),
  purple fill = exact area, bright rim, fill wipe = timer, strike flash
  then gone. Player-aim variant white-gold. Mesh chosen over Decal
  projector (mobile cost/predictability).
- `hit_sparks_3d.gd`: CPUParticles directional bursts 12/22/34,
  white-gold (Elyra) vs purple (corruption), 80 ms contact halo.
- `shard_transform_vfx.gd`: 12 countable shards, gather→travel→lock
  staging clamped 240–320 ms, bezier paths + stagger + lock glint;
  caller supplies orbit/form slot positions.
- `sanctuary_glow_3d.gd` + `fake_halo_3d.gd`: fake halos first —
  additive gradient quads, crossed pillar, ground ring, rising motes,
  steady (no flicker). **Post glow OFF on Low and not enabled at any
  tier here** (24 §8: separate device-measured decision).
- `surface_response.gd` (99): closed 7-tag table → footstep cue,
  particle kind, speed/friction hook, bend flag; unknown tag/modifier
  and corrupted-in-Briarford-plaza return `{}` (data bug, no default).

## Roadmap only (NOT implemented, per task)
Day/night cycle, dynamic/pooled lights, lamp practicals, night emissive
ramp, weather states. Fake halos are the current spill solution; real
lights join only with the 24 §3/§7 rig + device budget proof.

## Proof
`blazium --headless --path . --import` exit 0; Autowork
`--aw-dir=res://tests/gdscript` PASS (see digest for counts).
Listening, in-scene visual capture, device FPS: NOT RUN.
