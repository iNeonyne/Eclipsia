# Tiled — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **DELETED 2026-12-27 — historical record only. Do not run, do not re-download without Neonyne go.** See BOUNDARIES.md rule 7 and `tools/APPS.md (machine-local record, wiped/not in repo)`.


## Version / path / licence
- **1.12.2**, `tools/apps/Tiled.AppImage (machine-local, wiped)` (46 MB, SHA-256 matched GitHub digest), **GPL-2.0 / BSD-family per component** (free/open-source). Local record: `tools/APPS.md (machine-local record, wiped/not in repo)`.
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. Tiled is a 2D tile-map editor; Eclipsia's world is 3D. That mismatch decides this playbook.

## Eclipsia use (demoted: greybox/reference only)
- Fast 2D **layout greybox**: town footprint sketches, room/zone adjacency, road/plaza proportions, encounter-space diagrams — exported as PNG/JSON reference for the 3D level build.
- Reading/converting any legacy `.tmx/.tmj` reference material; rendering a legacy map to an image for comparison.
- Nothing shipped: no TMX importer plugin, no Tiled-authored production maps.

## When NOT to use
- **Production level authoring.** 3D iso production = native Blazium: meshes/`GridMap`+`MeshLibrary` for modular 3D tiles, `TileMapLayer`+`TileSet` only if a true 2D layer is ticketed (minimap, 2D overlay). Native routes give real 3D collision/navigation/occlusion, Y-sort/depth, streaming, code generation (`set_cell`, `set_cells_terrain_connect` for 2D; `GridMap.set_cell_item` for 3D), diffable `.tscn/.tres`.
- Height, roofs/interiors, occlusion, lighting, streaming design — a flat 2D diamond grid cannot represent them; greybox conclusions must be re-proven in 3D.
- Autotile terrain production → SpriteTerrain is also square-tile (see its playbook); 3D ground is mesh/material work.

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
Tiled ships **only the xcb Qt plugin**: `QT_QPA_PLATFORM=offscreen` fails; upstream docs likewise require an X server on Linux CLI → `xvfb-run -a`. Workspace TMPDIR/HOME mandatory (`/tmp` 512 MB), `libs/` libEGL via LD_LIBRARY_PATH:

```bash
cd tools/apps (machine-local, wiped)
mkdir -p .tmp .home
run_tiled() { TMPDIR=$PWD/.tmp HOME=$PWD/.home \
  LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  xvfb-run -a ./Tiled.AppImage --appimage-extract-and-run "$@"; }
run_tiled --version
run_tiled --help
# Export map (format from extension) / render reference image
run_tiled --export-map /abs/path/greybox.tmx /abs/path/greybox.tmj
run_tiled --export-map /abs/path/greybox.tmx /abs/path/greybox.png
run_tiled --export-tileset /abs/path/tiles.tsx /abs/path/tiles.tsj
rm -rf .tmp .home
```

- `--evaluate script.js` (Tiled ≥1.9 JS one-shot) exists upstream; not adopted — agent level generation happens in GDScript against Blazium scenes.
- Parallel agents: separate `.tmp`/`.home` per agent.

## Gotchas
- xcb-only + missing libEGL = startup failure that looks like a Tiled bug; recipe above is the fix.
- Isometric Tiled maps are a 2D projection trick: tile height/stacking order ≠ 3D height. Never read gameplay heights/collision off a Tiled iso sketch.
- Exported PNG scale is tile-pixel scale, not metres — label scale or the 3D build inherits wrong proportions.
- Infinite maps/chunks, flip-bit GIDs, external tilesets: legacy-reading hazards; irrelevant if greyboxes stay small/finite/embedded.
- Keeping Tiled files in the game repo invites "just import it" drift. Greyboxes live with docs/tickets, not `Eclipsia-Godot/`.

## QC checklist
- [ ] PASS/FAIL: `--version` = 1.12.2 via xvfb recipe; export exit 0, PNG/JSON exists and opens.
- [ ] PASS/FAIL: greybox states tile=metre scale, zones labelled, question it answers recorded.
- [ ] PASS/FAIL: no `.tmx`/importer dependency added to the Blazium project.
- [ ] PASS/FAIL: follow-up 3D build captured in-engine; greybox marked superseded/deleted after.
- [ ] NOT RUN (state it): any production-level claim from Tiled alone — always NOT RUN until 3D proof.

## Verdict
~~**DEMOTE — greybox/reference only, binary kept.** Production = Blazium GridMap/meshes (3D) / TileMapLayer (only ticketed 2D). Revisit only if Neonyne directs a 2D mode.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (version, xcb/xvfb, demote verdicts 2026-12-27).
- https://doc.mapeditor.org/en/latest/manual/export/
