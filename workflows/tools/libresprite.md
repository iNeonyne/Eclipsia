# LibreSprite — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: LibreSprite. Status (verified 2026-12-28): NOT INSTALLED. Replacement: Unfaker (allowed) + Pillow/ImageMagick + spritepacker (installed). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

~~> ✅ **REVIVED 2026-12-28 for HD-2D** (Neonyne directed research+install):~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
> Historical only: LibreSprite is NOT installed. Current sprite route: Unfaker + Pillow/ImageMagick + spritepacker (installed); Aseprite NOT installed (paid).


## Version / path / licence
- Historical record only: **1.3** was once recorded at a former AppImage path (removed) — **NOT INSTALLED / not present now** (BOUNDARIES Tool Status); no local `--version` verification stands. **GPL-2.0** upstream (Aseprite fork).
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. In 3D iso, LibreSprite's job shifts from "character sprites" to **pixel textures for meshes** plus any true 2D elements (billboards, VFX flipbooks, UI pixel icons, decals).

## Eclipsia use
- Author/fix **pixel textures** at final resolution: albedo tiles (stone, wood, roof, ground detail), trim sheets, decal/alpha cards (foliage, banners), emissive masks — crisp grid, controlled palette, binary/controlled alpha.
- Pixel cleanup of generated/painted bases: palette reduction, cluster cleanup, seam fixing for tiling textures (tile preview), dither control.
- True 2D leftovers: VFX flipbooks, UI pixel icons, sprite billboards if a ticket adopts them. Export sheet PNG + JSON → Blazium `SpriteFrames`/`AnimatedSprite2D`/`AtlasTexture`; no importer plugin.
- Batch CLI export/scale/sheet generation in agent pipelines (its strongest agent feature).

## When NOT to use
- Concept painting / soft illustration → Krita. Vector icons needing clean scaling → Inkscape.
- 3D modelling/UV/baking → Blender; texture *placement* is a UV problem, not a LibreSprite problem.
- Large photographic/soft textures where pixel grid is not the style — forcing them through LibreSprite just posterises.
- Normal generation → no default generator installed (spritefusion-normals/laigter deleted, NOT INSTALLED); topic 04 SL rules govern — do not hand-paint normals. Background cutout → pixfix route (also NOT INSTALLED; Pillow/ImageMagick chroma route).

## Step workflow — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)
1. Ticket states: final texture size (power-of-two for tiling 3D textures unless justified), texel density target, palette/reference, tiling axes, alpha mode (opaque / cutout binary / blended), mip behaviour expectation.
2. Author at **final size** (or integer multiple, downscale nearest only). Indexed/palette discipline where practical; Resurrect 64 is a guide, not a hard lock (APPS.md).
3. Tiling textures: paint with tile preview on; check 3×3 repeat for seams, obvious repetition, directional bias. Remember 3D iso sees top faces large — ground/roof textures need macro variation in-engine (vertex colour/second detail), not just a perfect tile.
4. Save master `.ase`; export PNG via CLI (below). Validate with PIL: size, alpha values, palette count, edge-wrap diff for tiling.
5. Blazium import: pixel textures = nearest filter; mipmaps **on** for 3D world textures (minification shimmer on mobile otherwise — unlike 2D sprites), compression per ticket (lossless for hero/small, VRAM ETC2/ASTC only with quality proof). Capture in-scene at iso distance; QC there.

## Exact headless / agent commands — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

> **HISTORICAL / NOT RUNNABLE:** this tool is NOT INSTALLED (BOUNDARIES Tool Status); commands below are a historical record only — do not run them. Use the replacement route in the header.
AppImage recipe (workspace TMPDIR/HOME mandatory; `/tmp` is 512 MB):

```text
# HISTORICAL / NOT RUNNABLE — tool NOT INSTALLED (BOUNDARIES Tool Status); do not run.
cd tools/apps
mkdir -p .tmp .home
run_ls() { TMPDIR=$PWD/.tmp HOME=$PWD/.home QT_QPA_PLATFORM=offscreen \
  LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  ./LibreSprite.AppImage --appimage-extract-and-run "$@"; }
run_ls --version
# Single texture / frame export
run_ls -b /abs/path/wall.ase --save-as /abs/path/wall.png
# Sprite sheet + JSON metadata (options apply to files AFTER them: layer/tag opts before file)
run_ls -b --frame-tag walk --trim --shape-padding 2 /abs/path/hero.ase \
  --sheet /abs/path/walk.png --data /abs/path/walk.json --format json-array
# Inspect without exporting
run_ls -b --list-layers --list-tags /abs/path/hero.ase
# Integer upscale preview (nearest)
run_ls -b /abs/path/wall.ase --scale 4 --save-as /abs/path/wall-x4.png
rm -rf .tmp .home
```

- `-b/--batch` = no UI. Option order matters: options apply to documents opened after them.
- If offscreen Qt fails on a given build, fall back to `xvfb-run -a` (same TMPDIR/HOME) and record which worked in the ticket.
- JS `--script file.js` exists; scripting API docs are stale vs builds — spike-test any script headless before depending on it; dialog-opening commands hang in batch.

## Gotchas
- Multi-frame `--save-as out.png` writes numbered `out1.png, out2.png…`; a name ending in a digit becomes the sequence start. `{frame}` needs `--filename-format`.
- `--sheet-type vertical/columns` naming has surprised users in 1.3 — verify sheet dimensions with PIL, never trust the flag name.
- Trim + shape-padding changes UV/atlas rects: for 3D trim sheets/atlas textures, **no trim** unless the atlas metadata is consumed by the material setup; diffuse/normal/emissive must share identical rects.
- Palette quantise on export can shift approved colours — export, then diff palette vs master.
- Nearest + no mipmaps (2D habit) shimmers badly on 3D ground at iso angle on mobile. 3D texture import settings are a separate decision from sprite settings.
- Parallel agents: separate `.tmp`/`.home` per agent.

## QC checklist
- [ ] PASS/FAIL: `--version` = 1.3 headless; export exit 0; PNG size/palette/alpha match ticket (PIL).
- [ ] PASS/FAIL: tiling textures pass edge-wrap + 3×3 repeat visual; no seam/repetition failure.
- [ ] PASS/FAIL: sheet JSON frame count/rects match PNG; diffuse/`_n`/`_e` rects identical if atlased.
- [ ] PASS/FAIL: in-Blazium iso capture at phone viewport — crisp, no shimmer/mush, texel density consistent with neighbours.
- [ ] NOT RUN (state it): on-device FPS/filtering until a device build proves it.

## Verdict
~~**KEEP — primary pixel authoring/batch tool**, re-scoped from 2D sprites to pixel textures + 2D leftovers. Godot/Blazium has no pixel editor; nothing replaces it.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: BOUNDARIES Tool Status (NOT INSTALLED); upstream docs below are historical reference.
- https://libresprite.dev/docs/cli/
- https://libresprite.dev/docs/export/
