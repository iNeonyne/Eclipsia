---
name: eclipsia-audio
description: Eclipsia audio in Blazium — buses/limiter/ducking, 5-stem synchronized music states, ambience crossfade, pooled SFX families, loudness tiers, registry, listening-verdict protocol. Use for any music/SFX/mix wiring. Free/open/our-built only.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-31"}
---

# Eclipsia Audio (candidate wiring, 2026-12-31)

## Money rule (owner, 2026-12-31)
Free/open/our-built only. **Parked/excluded, do not propose or buy:**
REAPER, FMOD, Wwise (any tier), paid DAWs, paid SFX/music packs,
commissioned composer, paid middleware. Allowed: Blazium built-in audio,
LMMS, Audacity, ffmpeg, rfxgen, our synth recipes, CC0/free assets with
licence recorded per file. yt-dlp = reference listening only, never ships.

## QC bar (owner, 2026-12-31)
Lock/final needs QC **≥85 + style ≥85** + owner listening verdict.
70–84 = usable candidate (integration/device only). <70 = redo.
Maker never self-QC; candidate ≠ done. Agents QC mechanically
(loudness/loops/clipping/registry); taste/motif = owner ear verdict.

## Runtime (wired in game3d, candidate)
- Autoload `EclipsiaAudio` = `game3d/scripts/audio/audio_manager.gd`;
  shipped layout `game3d/default_bus_layout.tres`
  (`audio/buses/default_bus_layout` in project.godot). Manager
  `ensure_buses()` is an idempotent fallback, not a second system.
- Buses: Master (hard limiter, ceiling −1 dB) ← Music / Ambience / SFX /
  UI / Telegraph. Music has a compressor **sidechained from Telegraph**
  (threshold −24, ratio 6, attack 5 ms, release 350 ms): telegraphs and
  player-hurt duck music automatically. Dialogue duck is manual:
  `duck_for_dialogue(true/false)` = music −6 dB.
- Music: ONE `AudioStreamSynchronized` player, 5 stems sample-locked
  (explore/combat/boss/sanctuary/close, 72 BPM 8-bar candidate set).
  `set_music_state("explore"|"combat"|"boss"|"sanctuary"|"close"|"off")`
  crossfades stem gains (~1 s). Combat layers over explore (−4/0 dB);
  boss replaces explore pad. Music bus runs **−3 dB headroom** (summed
  combat peak measured −0.54 dBFS before SFX, QC-UI-AUDIO audio #5);
  limiter is the second line, not a substitute for headroom.
- Ambience: 2-player crossfade, `set_ambience("briarford_day"|"hearth"|
  "interior_night"|"battlefield"|"")`. Day/night = paired beds of the
  same area, crossfade, never hard cut.
- SFX: pool of 16 players, round-robin. `play_sfx(id)` routes by id:
  `sfx_ui_*` + dialogue advance → UI bus, `*telegraph*` → Telegraph bus,
  else SFX. Variant families (`swing`, `hit`, `step_stone/grass/dirt`,
  `dash`) pick a take, never the same twice, ±3% pitch jitter.
  `play_ui(id)` = no jitter. Missing id fails soft + warning.
- Volumes: Music/Ambience/SFX/UI sliders + mute persist to
  `user://eclipsia_audio.cfg`; settings menu is `scripts/ui/pause_menu.gd`.
- Demo hooks (demo_main): explore + briarford_day on start, swing on ATK,
  footsteps while moving, interact prompt/confirm, dialogue
  advance/choice + duck, save confirm, updater confirm.

## Assets / registry
- Wired subset: `game3d/assets/audio/` (42 files: 5 stem OGGs, 4 ambience
  OGGs, 33 SFX WAVs) + `audio_registry.json` (rows copied from the
  111-file candidate registry; masters/full set stay in the pre-rebuild
  archive). No registry row + licence = no integration.
- Candidate set status: re-QC PASS (conditional) 2026-12-26. **Owner
  listening verdict + POCO mix test still owed** — nothing is locked.
- Loudness tiers (measured scheme, don't reinvent): telegraphs loudest
  (−1.5…−3 dBFS peak), player impacts next, music ≈ −18 LUFS, ambience
  ≈5 LU under music, UI −8…−16, footsteps lowest (−18). Every sound
  needs a visual twin; audio never carries gameplay info alone.
- New sounds: author with LMMS/synth/rfxgen, process with ffmpeg
  (trim/loudnorm/OGG), save recipe/seed, register, then wire by id.
  One motif re-instrumented per context (Octopath lesson); no new tracks
  before the motif listening verdict. No voice pipeline in Ch1.

## Proof
- Headless logic: `blazium --headless --path game3d -s tests/test_audio_ui.gd`
  (buses, limiter, sidechain, stem states, duck, persistence, pool).
  `-- --make-layout` regenerates the bus layout resource.
- Dummy driver proves logic only. Listening, POCO speaker vs headphones,
  telegraph distinctness, loop-seam audibility: **NOT RUN** until owner +
  device session. Never claim heard/mixed from headless.
