# Source

Original Eclipsia skill, written 2026-12-30, docs-only, no scripts,
nothing paid, no external skill copied. Gap check: `level-map-editors`
owns Tiled/LDtk authoring, `blazium-tilemap` owns native painting,
`blazium-navigation` owns navmesh mechanics, `autotile-terrain-
transitions` owns terrain edges, `art-qc` owns scoring — none owned
the collision/Y-sort truth contract for high top-down maps (physics
layers/masks, feet-origin Y-sort, hidden rows north of houses,
south doors, trigger discipline, nav-vs-collision agreement,
proof overlay). This skill owns only that.

Method sources credited generally (standard, widely documented
practice, restated in our own words): Godot/Blazium TileMapLayer
physics layers, collision layers/masks, Y-sort origin behaviour,
and Area2D trigger patterns; classic 2D RPG top-down conventions
for footprint collision, behind-building blocking rows, and
south-facing entrances; navigation-mesh/agent-radius practice from
Godot navigation docs. Eclipsia-specific locks (Chapter 1/Briarford,
Cainos 32px / ~48px people, QC ≥70 move-on, maker never self-QC,
candidate ≠ done, device NOT RUN) come from the user's studio rules
recorded 2026-12-29/30. No Cainos art or store assets reproduced;
raw store PNGs stay out of the repo per studio rule.
