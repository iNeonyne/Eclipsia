# Only-3D cast placeholders — 2026-12-29

User direction: "Only 3d" — simple 3D placeholders for
characters/mobs, no detailed character models.

## What changed

- New single swap point `game/scripts/characters/cast_visual_config.gd`
  (`USE_3D_PLACEHOLDERS = true`, mirrors `McVisualConfig`).
  Flip it false to restore NPC/enemy sprites; nothing else moves.
- NPCs: `Main3D` no longer binds `NpcSpriteLayer`. The 8 staged
  NPCs show their existing `NpcStaging` kit bodies; the 6 detailed
  ambient NPCs (shrine_keeper, guard_captain, innkeeper,
  scout_cartographer, smith, messenger_boy), whose sprite was
  their only body, get bright placeholder kit bodies + role
  labels. Routes, talk-freeze, sidestep, prompts, dialogue
  unchanged (placeholder bodies are driven by `tick_animation`).
- Enemies/mobs: `Combat3DRemnantDummy` no longer binds
  `EnemySpriteLayer` for any archetype incl. boss
  (`sprite_status == "placeholder_3d"`); capsule + crystal
  dressing + HP bar is the body. AI/combat/telegraphs unchanged.
  `use_sprite_visual` seam keeps the sprite-bind contract tests
  exercising the restore path; production spawns never set it.
- No cast/enemy sprite pages prefetched/resident in this mode.
- MC already 3D placeholder (`McVisualConfig`), untouched.
- 2D `NpcDialogueTrigger` candidate is not wired into shipped
  main; left alone.

## Proof

- Screenshot: `cast_placeholder_3d.png` (1280x720, Xvfb real
  renderer, `game/tools/capture_cast_placeholder_3d.gd`):
  14 NPC bodies back row, 5 enemy archetype capsules front.
- New test `test_cast_placeholder_3d_20261229`: PASS 3 tests /
  137 asserts.
- Neighbours PASS: cycle4 integrator 5/2994, mc placeholder
  3/31, cast8_01 enemy sprite 15/464, cast8_02 named npc
  6/351, cast8_04 npc walk 5/282, npc lazybind 4/84, npc
  routes cycle6 6/1065, npc cycle9 6/3206, enemy01 boss
  10/5810, combat enemy lane 6/40, main integration 8/103,
  ch1 playthrough 3/41, combat3d 17/186. 0 SCRIPT ERROR.
- Full suite NOT RUN. Device/FPS/touch/look verdict NOT RUN.

## Known unrelated failures on this moving tree

- `test_town_cycle2_lane`: 5 failing asserts (placed pin
  136 vs 174, capsule blocked by gatehouse/arch) — parallel
  Ch1 mesh-integration lane state, not this change (NPC
  placeholder bodies have no collision).
- Gate1A route proof: FAIL, walker stuck at (-13.9,-7.0) and
  (12.1,4.0) — same mesh-collision state. Route was PASS
  46/46 before that lane landed; re-run owed after it settles.
  `NpcVisuals: placeholder_3d` printed in both main boots.

Candidate only. No push, no APK. Gate 1A still 0/18,
Chapter 1 NOT READY, strictly-final art 0.
