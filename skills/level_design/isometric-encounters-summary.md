# Isometric and encounter/dungeon summary (level_design)

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

> Moved verbatim from `level_design/SKILL.md` in the 2026-12-26 skills refactor (selective loading). Content preserved; this file is the canonical detail, SKILL.md keeps the stub.

## Isometric specifics (2026-12-26 selective merge)

Detail: eclipsia_game_dev/isometric-merge.md. Gaps only:
round-trip cell↔world↔screen picking gate (negative/edge/
corner cells), no magic offsets; multi-tile props/buildings
sort by front-most occupied tile with deterministic tie-breaks,
walk-tested four sides + diagonal corners; footprint in tiles
+ anchor + collision declared before prop/building art;
seamless terrain = identical diamond shape/edge first, surface
second, nothing tiling-breaking baked in, 3+ terrains panned
together; autotile scheme chosen by corner needs (47-tile
default, cardinal-only concave corners wrong), transition
inventory counted before painting, interior variants seeded
by cell hash never re-rolled on reload; pathfinding in grid
coords over walkable layer, diagonals never cut blocked
corners, bounded search, smoothing only with foot-radius
sweep, grid path guides steering not replaces it; map layers
ground/transition/objects/walkable/height separate, stable
tile IDs, versioned+validated, scene stays source of truth.
No router/Canvas/ComfyUI.

## Encounters/dungeons additions (2026-12-26)
Detail: eclipsia_game_dev/encounters-balance-merge.md. Encounter
card + one pressure source at a time, role = distinct answer,
spawn fairness (visible/told, telegraph cap by arrival), arena
sized from boss projected reach + two escape routes, dungeon
role-graph (loop + optional branch, route past optional boss),
carve order hazards→connectors→crossings→interiors, clearance
erosion proof, separate RNG streams, cutaway from same data.

