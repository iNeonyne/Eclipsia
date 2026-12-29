---
name: level-map-editors
description: Author and export 2D levels with Tiled (.tmx/.tmj, terrain/autotile, object layers, CLI export) and LDtk (.ldtk, IntGrid, AutoLayer rules, entities, JSON) for Eclipsia/Briarford, and choose between them. Use when creating/editing/exporting a tile level file or setting map conventions. Importing Tiled into Blazium is blazium-tiled; native TileMapLayer painting is blazium-tilemap; what a good level is is level-design; generated map bundles are generate2dmap.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: tool
  domain: level-editing
---

> **Eclipsia override (2026-12-30):** User's latest instruction and Eclipsia locks win. Chapter 1/Briarford first, simple layout, Cainos-style high top-down, POCO budgets, candidate ≠ done. Pick ONE editor pipeline per map/layer and record it — do not mix Tiled, LDtk and native TileMapLayer on the same layer blindly. Collision/reachability must be checked, not eyeballed; device/playtest proof is separate and NOT RUN until run.

# Level map editors — Tiled + LDtk (authoring)

## Source / licence note

Original Eclipsia skill (2026-12-30), informed by TerminalSkills
`tiled` (Apache-2.0, docs-only — rejected as a duplicate of
blazium-tiled + this authoring gap, generic Phaser/Unity framing),
arcosian-levels `level-editors` and acpdk `tilemaps` (both
script-bearing checker/importer skills — ASK before installing any
scripts; their editor-choice/convention method is reflected here in
our own words). Tool licences: Tiled GPL-2.0-or-later (editor),
LDtk MIT. Map data we author is ours.

## Local installs (verified 2026-12-30, `~/workspace/tools/ENV.md`)

- Tiled 1.12.2: `~/workspace/tools/bin/tiled` (wrapper, xvfb headless;
  `--export-map` works headless).
- LDtk 1.5.3: `~/workspace/tools/bin/ldtk` (wrapper; Electron GUI,
  launches under xvfb — treat as GUI authoring + JSON parsing, no
  reliable headless export CLI).
- Neither is on PATH. Existing coverage: blazium-tiled (importer),
  blazium-tilemap (native), generate2dmap (exports to both).

## Choose one

| Need | Pick |
|---|---|
| Scriptable CLI export, terrain sets, isometric/hex, mature importer into Blazium | Tiled |
| IntGrid gameplay-first painting, AutoLayer rules, linked multi-room world view, entity fields | LDtk |
| Map already native in Blazium scene | Neither — blazium-tilemap |

Default for Briarford Chapter 1: whichever the current scene already
uses; switching editors mid-map needs a recorded reason, not novelty.

## Conventions (set once, write them in the map folder README)

- Tile size, origin, render order (y-sort rules for high top-down).
- Layer names: e.g. `ground`, `decoration`, `walls`, `collision`
  (invisible, authoritative), `objects` (spawns/exits/triggers).
- Collision lives on its own layer/IntGrid value, never inferred
  from pretty tiles. Entity/object types + required properties
  listed (spawn, exit, NPC, chest, trigger) with id conventions.
- Tileset image paths relative and valid in-repo; no absolute paths,
  no raw store PNGs in the public repo (Cainos rule).

## Tiled

```bash
~/workspace/tools/bin/tiled --version
~/workspace/tools/bin/tiled --export-formats
~/workspace/tools/bin/tiled --export-map map.tmx map.tmj
~/workspace/tools/bin/tiled --export-map --embed-tilesets map.tmx map.tmj
~/workspace/tools/bin/tiled --export-tileset tiles.tsx tiles.tsj
```

- Tile layers render, object layers carry game logic (rect/point/
  polygon + custom properties), image layers are backgrounds only.
- Terrain sets auto-pick edge/corner variants; verify seams in-game,
  not only in the editor. Animated tiles: check frame timing in-engine.
- Export is data, not proof: import via blazium-tiled, then check
  used cells, collision and reachability in Blazium.

## LDtk

- Author in GUI; agents read/edit the `.ldtk` JSON carefully
  (levels, layerInstances, IntGrid values, entityInstances + fields)
  and validate JSON + ids after any hand edit. Keep a backup copy
  before scripted edits; never hand-edit while LDtk has it open.
- IntGrid = gameplay truth (wall/floor/water/door values documented);
  AutoLayer rules paint visuals from it — change rules, not pixels,
  when the look is wrong everywhere.
- Separate level files / world layout: record which level is the
  Chapter 1 entry and how exits link levels.

## Checks before calling a map ready (independent QC)

1. Opens in editor + imports in Blazium with no missing tileset/path errors.
2. Collision layer matches walls/water/edges; spawn + every exit reachable
   (path check or walked route), no sealed rooms by accident.
3. Y-sort/above-player layers correct at game size on a screenshot.
4. File + exported data committed together; conventions README updated.
5. PASS/FAIL/NOT RUN stated; playtest/device still owed until run.
