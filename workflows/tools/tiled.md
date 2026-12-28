# Tiled — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: Tiled (greybox/reference only). Status (verified 2026-12-28): INSTALLED. Wrapper `~/workspace/tools/tiled/tiled` runs (`--version` exit 0, bundled libEGL, headless `--export-map` works). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Version / path / licence
- **1.12.2**, wrapper `~/workspace/tools/tiled/tiled` (AppImage extracted beside it; wrapper sets `LD_LIBRARY_PATH` to bundled `libs/` incl. `libEGL` and auto-uses `xvfb-run` when no `DISPLAY`), **GPL-2.0 / BSD-family per component**. Verified 2026-12-28: `--version` exit 0, headless `--export-map` works. Local record: `~/workspace/tools/ENV.md`.
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. Tiled is a 2D tile-map editor; Eclipsia's world is 3D. That mismatch decides this playbook.

## Eclipsia use (demoted: greybox/reference only)
- Fast 2D **layout greybox**: town footprint sketches, room/zone adjacency, road/plaza proportions, encounter-space diagrams — exported as PNG/JSON reference for the 3D level build.
- Reading/converting any legacy `.tmx/.tmj` reference material; rendering a legacy map to an image for comparison.
- Nothing shipped: no TMX importer plugin, no Tiled-authored production maps.

## When NOT to use
- **Production level authoring.** 3D iso production = native Blazium: meshes/`GridMap`+`MeshLibrary` for modular 3D tiles, `TileMapLayer`+`TileSet` only if a true 2D layer is ticketed (minimap, 2D overlay). Native routes give real 3D collision/navigation/occlusion, Y-sort/depth, streaming, code generation (`set_cell`, `set_cells_terrain_connect` for 2D; `GridMap.set_cell_item` for 3D), diffable `.tscn/.tres`.
- Height, roofs/interiors, occlusion, lighting, streaming design — a flat 2D diamond grid cannot represent them; greybox conclusions must be re-proven in 3D.
- Autotile terrain production: no tool adopted (former square-tile candidates deleted/NOT INSTALLED, BOUNDARIES Tool Status); 3D ground is mesh/material work.

## Why not native TileMapLayer/GridMap comparison
| Need | Tiled 1.12.2 | Blazium native |
|---|---|---|
| 3D iso world, height, roofs | No (2D only, iso = diamond drawing) | GridMap/meshes, real depth |
| Collision/nav/occlusion | Exported data, needs importer | Per-tile/per-mesh, in-engine |
| Agent generation | JS scripting inside Tiled process | GDScript headless, scene files diffable |
| Mobile perf/streaming | N/A (not shipped) | Engine streaming/culling proof route |
| Quick 2D footprint sketch | Fast, familiar | Slower to sketch, but is the real thing |

Tiled does have a Godot 4 exporter and `--export-map` automation upstream — irrelevant here: adopting it means an importer/exporter dependency and a second source of truth for levels. Explicitly rejected in APPS.md audits (2026-12-27).

## Step workflow (greybox only)
1. Ticket states the question the greybox answers (e.g. "does Briarford plaza fit market + shrine + road widths?") and the 3D build it feeds. No question = no Tiled work.
2. Sketch at coarse tile size (1 tile = 1 m or 2 m, stated on the map), orthogonal or isometric orientation for readability; label zones with object layer text.
3. Export PNG reference + keep `.tmx` beside the ticket docs (not in the game project). Record tile-to-metre scale in the filename/notes.
4. Build the real thing in Blazium 3D; capture iso screenshots; QC compares 3D result to intent, not to Tiled pixels.
5. Delete greybox when superseded (hash/reference-checked, reported) — do not archive stale maps as pseudo-canon.

## Exact headless / agent commands
Use the installed wrapper — it bundles `libEGL` (`libs/`) and auto-uses
`xvfb-run` when no `DISPLAY`, so headless export works as-is
(verified 2026-12-28: `--version` exit 0, `--export-map` works).
Do not invoke the raw AppImage / extracted `AppRun` directly.

```bash
TILED=$HOME/workspace/tools/tiled/tiled   # wrapper; also ~/workspace/tools/bin/tiled
$TILED --version                          # expect: Tiled 1.12.2, exit 0
# Export map (format from extension) / render reference image
$TILED --export-map /abs/path/greybox.tmx /abs/path/greybox.tmj
$TILED --export-map /abs/path/greybox.tmx /abs/path/greybox.png
$TILED --export-tileset /abs/path/tiles.tsx /abs/path/tiles.tsj
```

- `--evaluate script.js` (Tiled ≥1.9 JS one-shot) exists upstream; not adopted — agent level generation happens in GDScript against Blazium scenes.
- Parallel agents: separate output paths per agent; wrapper handles display/EGL.

## Gotchas
- Raw AppImage/`AppRun` without the wrapper can fail on `libEGL`/display; always call `~/workspace/tools/tiled/tiled`.
- Isometric Tiled maps are a 2D projection trick: tile height/stacking order ≠ 3D height. Never read gameplay heights/collision off a Tiled iso sketch.
- Exported PNG scale is tile-pixel scale, not metres — label scale or the 3D build inherits wrong proportions.
- Infinite maps/chunks, flip-bit GIDs, external tilesets: legacy-reading hazards; irrelevant if greyboxes stay small/finite/embedded.
- Keeping Tiled files in the game repo invites "just import it" drift. Greyboxes live with docs/tickets, not `game/`.

## QC checklist
- [ ] PASS/FAIL: `~/workspace/tools/tiled/tiled --version` = 1.12.2 exit 0; `--export-map` exit 0, PNG/JSON exists and opens.
- [ ] PASS/FAIL: greybox states tile=metre scale, zones labelled, question it answers recorded.
- [ ] PASS/FAIL: no `.tmx`/importer dependency added to the Blazium project.
- [ ] PASS/FAIL: follow-up 3D build captured in-engine; greybox marked superseded/deleted after.
- [ ] NOT RUN (state it): any production-level claim from Tiled alone — always NOT RUN until 3D proof.

## Verdict
**Verdict (2026-12-28, installed):** **DEMOTE — greybox/reference only, binary kept.** Production = Blazium GridMap/meshes (3D) / TileMapLayer (only ticketed 2D). Revisit only if Neonyne directs a 2D mode.

## Sources
- Local: `~/workspace/tools/ENV.md` (version, wrapper/libEGL/xvfb, demote verdicts 2026-12-27).
- https://doc.mapeditor.org/en/latest/manual/export/
