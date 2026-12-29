class_name CastVisualConfig
extends RefCounted
## SINGLE SWAP POINT for NPC/enemy visuals (user direction
## 2026-12-29: "Only 3d" — simple 3D placeholders for characters
## and mobs, no detailed character models yet). Mirrors
## McVisualConfig for the main character.
##
## While USE_3D_PLACEHOLDERS is true:
## - Main3D does NOT bind NpcSpriteLayer: staged NPCs show their
##   NpcStaging kit bodies (merged capsule/cone/sphere shapes),
##   and the 6 detailed ambient NPCs get simple placeholder kit
##   bodies at their posts/routes instead of AnimatedSprite3D.
## - Combat3DRemnantDummy does NOT bind EnemySpriteLayer: every
##   enemy archetype (incl. boss) shows its capsule + crystal
##   dressing + HP bar. sprite_status == "placeholder_3d".
## - No cast/enemy sprite pages are prefetched or resident.
## Gameplay is untouched: staging routes, talk-freeze, dialogue,
## prompts, enemy AI/combat/HP/telegraphs all run as before.
##
## TO RESTORE SPRITES: set USE_3D_PLACEHOLDERS = false; Main3D
## binds NpcSpriteLayer again, enemies bind EnemySpriteLayer,
## and the detailed-NPC placeholder bodies are not built. That
## is the whole swap. Real 3D character models later replace
## the kit/capsule bodies behind this same switch.
const USE_3D_PLACEHOLDERS := true
