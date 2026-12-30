---
name: blazium-tilemap
description: >
  Builds Blazium 0.8.x 2D tile worlds with TileMapLayer and TileSet on
  Godot 4.8.x. Use when painting cells, autotile, terrains, or JustAMCP
  tilemap_tools (tilemap_set_cell, tilemap_fill_rect, tilemap_configure_atlas,
  validate_tilemap_structure). Tiled TMX/Tileson import → blazium-tiled.
  Not a player controller.
when-to-use: >
  TileMapLayer, TileSet, paint tiles, autotile, tilemap_set_cell,
  tilemap_fill_rect, validate_tilemap_structure, 2D tile world
metadata:
  author: blazium-games
  short-description: TileMapLayer paint, atlas, and cell validation
---

> **Eclipsia local override (installed 2026-12-29, source: blazium-games/blazium-skills@ae75e9f MIT):** User latest instruction and Eclipsia locks win over this generic skill. GDScript only (no C#/Luau), GitHub-only publishing (no Steam/itch/Play), CLI/headless first, **no Blender MCP**, whole-sprite chibi/no layers/no weapon-VFX yet for Elyra, 1px outline, RED telegraphs only, POCO budgets, candidate never final without QC + user verdict. Verify API claims against installed Blazium 0.9.149 / Blender 5.2.4 before relying.

# Blazium tilemap

Blazium 0.8.x uses **`TileMapLayer`** (not the old single `TileMap` as the
primary API). **Pick one pipeline:** paint cells here, or import TMX via
`blazium-tiled`. Do not mix both on the same layer blindly.

**Version drift:** inspect `config_version` / `features` in `project.blazium`
(or `project.godot`). Keep `blazium_4.8`-safe APIs unless the user asks to migrate.

## When to use

- Use when creating TileSet / TileMapLayer or terrains.
- Use when Autowork must assert a known cell after paint.

**When not to use:** `.tmx` / Tiled JSON import → `blazium-tiled`. Player
controllers → `blazium-2d-movement`. Atlas slicing without a grid →
`blazium-sprites`. Nav bake after paint → `blazium-navigation`.

## Grok host

Read this file only. Spawn `level-designer` for layer roles and
`gameplay-programmer` for `set_cell`. Child prompts must include TileSet
path, layer names, and source_id / atlas coords. Evidence is
`validate_tilemap_structure` or Autowork `assert_eq` on a cell — not a
screenshot of the map.

## Workflow

1. **Inspect.** Existing TileSet / Tiled project assets.
2. **Choose.** Native TileMapLayer here. Tiled import → `blazium-tiled`.
3. **Implement.** JustAMCP `tilemap_set_cell`, `tilemap_fill_rect`,
   `tilemap_configure_atlas`, `validate_tilemap_structure`.
4. **Verify.** `validate_tilemap_structure`; Autowork `assert_eq` on a known
   cell after `tilemap_set_cell`. Collision/nav on the right layer.
5. **Handoff.** Layer names + TileSet path. Tiled files → `blazium-tiled`.

## Patterns

One `TileMapLayer` per collision/nav/visual role. Physics: assign
collision on TileSet physics layers (`blazium-physics`).

```gdscript
extends TileMapLayer

func paint_floor(cell: Vector2i, source_id: int, atlas: Vector2i) -> void:
	set_cell(cell, source_id, atlas)
```

JustAMCP: `tilemap_configure_atlas` then `tilemap_set_cell` / `tilemap_fill_rect`.
Assign the TileSet before any paint.

### Palette and rule tiles

The TileSet atlas source is the paint palette. One source id per sheet
(`tilemap_configure_atlas`).

Edge rules: add a TileSet terrain set with peering bits, then
`set_cells_terrain_connect(cells, terrain_set, terrain)`. Do not hand-place
every edge cell when that terrain set already matches the art.

## Output contract

- TileSet path
- Layer names and roles (visual / collision / nav)
- Cells or rect painted
- `validate_tilemap_structure` or Autowork cell assert

## Pitfalls

- **Used Godot 3 `TileMap` API only** → `TileMapLayer.set_cell` on `blazium_4.8`.
- **Imported Tiled as a screenshot** → `blazium-tiled`.
- **Painted collision on the wrong layer** → validate with physics tools.
- **TileMapLayer with no TileSet** → `set_cell` / `tilemap_set_cell` paints
  nothing. Assign the TileSet first.

## Resources

- JustAMCP: `tilemap_tools`

## Related skills

- `blazium-tiled` — TMX / Tileson import
- `blazium-2d-movement` — controllers
- `blazium-physics` — collision
- `blazium-sprites` — atlas art
- `blazium-autowork` — cell asserts

## Isometric TileMap (ISO LOCK 2026-12-30, Eclipsia)
- TileSet: Tile Shape = Isometric, Tile Layout = Diamond Down,
  Tile Size = 64x32 (ground diamond, NOT picture size).
- Tall tiles (cliff/house/tree): Texture Region Size = picture size,
  Texture Origin Y = (picture height - 32) / 2 so ground diamond sits
  on cell. Separate atlas sources per picture height.
- Y Sort Enabled on parent Node2D + every TileMapLayer sorting against
  characters/props. Flat floor layer may stay unsorted, drawn first.
- Height: one TileMapLayer per elevation level, position.y -= 32*level,
  y_sort_origin = 32*level, ground layer first in tree (tie-break).
- Gameplay in grid space (col,row,level); screen = 32*(col-row),
  16*(col+row)-32*level native. Collision/stair/bridge rules:
  map-collision-y-sort. Autotile masks: autotile-terrain-transitions.
- Verify in installed Blazium before relying; screenshot + cell asserts,
  device FPS/touch NOT RUN until POCO proof.
