# Source

Custom Muse skill, 2026-12-30, docs-only, free, no scripts.
Written for Eclipsia Chapter 1 8-direction character animation
(Elyra/cast/mobs).

Gap check: `blazium-animation` owns engine animation wiring;
`game_sprite_production` owns production lanes/workflow;
`pixel-art` owns general pixel craft; `cainos-style-copy` owns Cainos
style, 48px native scale, proportions, palette, and the note that
8 directions are played with 5 authored + mirror. None owns the
8-direction authoring method itself: frame maps for idle/walk/run/
attack, bottom-centre anchor discipline, mirror/asymmetry audit,
whole-sprite rule, or sheet drift/mixel QC. This skill owns only that
animation layer and points to the others for engine, production,
craft, and style.

Sources (local, numbers/text only, no raw art copied):
`cainos-style-copy` SKILL.md (48px native / integer 2×/3×, 3.2–3.6
heads, width 20–26px, whole sprite no parts, author S/SE/E/NE/N +
mirror, Elyra locks incl. petal skirt, accent hexes, no idle
weapon/crystals); Eclipsia memory locks 2026-12-29/30 (combat canon
A-114: one crystal blade Chapter 1, shards attack-only; keyframe-first
then copy style; candidate ≠ done, user look verdict final; final
game 2D high top-down). Frame maps, timing, anchor/canvas rules and
QC rubric are original synthesis for Eclipsia. Nothing paid, no
external skill copied, no scripts.
