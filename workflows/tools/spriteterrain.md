# SpriteTerrain — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **DELETED 2026-12-27 — historical record only. Do not run, do not re-download without Neonyne go.** See BOUNDARIES.md rule 7 and `tools/APPS.md (machine-local record, wiped/not in repo)`.


## Version / path / licence
- **0.4.0** (`waterdolphinkiller/sprite-terrain`, HEAD `b702b96`), `tools/sprite-terrain/ (machine-local, wiped)`, **MIT**. Zero-dependency Node CLI. Local record: `tools/APPS.md (machine-local record, wiped/not in repo)` (run 2026-12-27 after explicit approval despite check; tests `verify_core`, `verify_template` PASS).
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**.

## Eclipsia use (seamless material source)
- **Auto-seamless processing** of ground/material textures: half-shift cosine feathering (`makeSeamlessImage`) applied locally to grass/plaza/road textures → `Eclipsia-Godot/assets/world/west/ground/seamless_{grass,plaza,road_worn}.png`, sampled world-space into macro ground bake. This is the proven use.
- Source material generation/reference: seeded terrain/biome previews, template-guide art, palette-matched texture variants to then author properly in LibreSprite/Krita.
- 47-blob atlas generation **only** for a ticketed square-tile 2D surface (minimap, 2D overlay, UI map) — see square-vs-diamond below.

## When NOT to use
- **Drop-in isometric terrain.** The 47-blob autotile is **square-tile** autotiling; iso is a preview projection, not a 2:1 diamond TileSet, and certainly not 3D terrain. Eclipsia 3D ground = meshes + materials + macro bake/streaming; transitions are material/blend/vertex work, not blob tiles.
- Shipping its generated Godot `.tres/.tscn`, Tiled `.tsx/.tmj`, LDtk/Unity exports into production without a ticket — second source of truth, 2D assumptions (physics polygons, CanvasTexture normals) baked in.
- Its Sobel normal atlas / shore SDF / water shader as production lighting/water without proof: 2D-canvas assumptions, mobile cost unproven.
- MCP server route: network/editor services need security review + explicit go (master directive). CLI only.
- Final ground art judgement from its web studio preview: judge in Blazium iso capture at phone viewport.

## Square autotile vs diamond/3D (critical)
- 47-blob: each square tile assembled from 4 quadrants based on 8-neighbour bitmask; atlas 12×4. Works for top-down square grids.
- 2:1 diamond iso tiles have different adjacency/geometry; previewing square tiles in iso projection does not create diamond-edge transitions, height, or occlusion.
- 3D iso ground additionally needs: slope/height blending, road/river carving in geometry or shader, macro variation to kill repetition at open-world scale, streaming LOD. SpriteTerrain solves none of these; seamless source textures feed that pipeline, blob atlases do not.

## Step workflow (seamless source route)
1. Ticket: material, final texture size, texel density, tiling axes, where sampled (macro bake / mesh material), repetition-mitigation plan (macro variation, rotation, second detail layer).
2. Start from authored/generated texture with even lighting (no baked shadow/gradient — seamless feathering cannot fix lighting seams).
3. Run auto-seamless (studio function/CLI route below as applicable); export seamless PNG.
4. Validate: edge-wrap diff ≈ 0, 3×3 + 8×8 repeat previews (seams + obvious repetition + directional streaks), palette/colour vs reference, mip chain shimmer check in-engine.
5. Integrate as world-space sampled detail in macro ground bake (rebake + re-import) or mesh material; capture Briarford-scale iso view; QC repetition at gameplay distance, not texture zoom.

## Exact headless / agent commands
```bash
cd tools/sprite-terrain (machine-local, wiped)
# Seeded generation / preview bundle (reference material)
node packages/cli/bin/spriteterrain.mjs generate --seed 73104 --size 64x40 --tile 32 --proj topdown --out ./export
node packages/cli/bin/spriteterrain.mjs generate --seed 73104 --size 64x40 --tile 128 --proj iso --out ./export-iso
# Own-art 47-blob (square-tile 2D only): template then atlas
node packages/cli/bin/spriteterrain.mjs template-guide --tile 128 --out template.png
node packages/cli/bin/spriteterrain.mjs from-template template.png --out ./export
# Local tests
ls tests/   # verify_core / verify_template per APPS.md; run per repo README
```
- `--proj iso` = preview projection only (see above). Tile size read from template width÷4 unless `--tile` passed.
- Seamless integration locally was via its `makeSeamlessImage` in studio code + macro bake (`west_world.gd _apply_seamless_detail`, rebake `-- --bake-macro-ground` then re-import) — follow current project code, not generic CLI export, for ground work.
- No install step (zero-dep Node); do not `npm install` blindly, do not start MCP server.

## Gotchas
- Feathering blurs detail at wrap cross: check centre-cross artefacts, especially plaza paving/road edges where structure must stay crisp. Structured materials may need hand seam repair in LibreSprite after.
- Seamless ≠ repetition-free: a perfect tile repeated over open world reads as wallpaper. Macro bake variation is mandatory, texture alone fails QC.
- Palette-match/quantise options posterise; keep original colours unless ticket adopts palette.
- Generated normals (Sobel luminance) ≠ spritefusion default and ≠ baked mesh normals; do not mix into material without ticket + lit proof.
- Export bundles include engine files expecting specific atlas filenames (`spriteterrain_47blob_<size>px.png`): renaming breaks references; another reason bundles stay out of production.
- Upstream is young/small (few stars, fast-moving): pin HEAD `b702b96` behaviour; re-verify CLI flags after any update.

## QC checklist
- [ ] PASS/FAIL: seamless edge-wrap diff + repeat previews pass; no cross artefact.
- [ ] PASS/FAIL: in-Blazium iso capture at gameplay distance: no wallpaper repetition, texel density consistent.
- [ ] PASS/FAIL: no blob atlas/engine bundle shipped as 3D terrain; MCP not running.
- [ ] PASS/FAIL: source texture + seed/parameters recorded for reproducibility.
- [ ] NOT RUN (state it): water/SDF/normal-atlas production value, device perf, until ticketed proof.

## Verdict
~~**KEEP (narrow) — seamless material source only. DEMOTE blob autotile/engine exports** for 3D iso; square autotile ≠ diamond ≠ 3D terrain.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (version/HEAD, seamless integration, square-vs-diamond note).
- https://waterdolphinkiller.github.io/sprite-terrain/
- https://waterdolphinkiller.github.io/sprite-terrain/apps/template/index.html
