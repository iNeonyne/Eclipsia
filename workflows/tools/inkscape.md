# Inkscape — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: Inkscape. Status (verified 2026-12-28): NOT INSTALLED. Replacement: Pillow/ImageMagick raster routes + 2D portrait/icon production (roles 05/09). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: `../BOUNDARIES.md`.

## Version / path / licence
- Historical record only: **1.4.3** was once recorded at a former AppImage path (removed) — **NOT INSTALLED / not present now** (BOUNDARIES Tool Status); do not cite that path as current. **GPL-3.0** upstream.
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. Inkscape serves UI/icon/vector-decal work, not world pixel textures.

## Eclipsia use — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)
- **SVG icons/UI**: skill icons, map markers, menu glyphs, logo/wordmark masters, heraldry/banner emblems, achievement/store icons — one vector master, many raster sizes.
- Vector decals/signage designs later rasterised into pixel textures (shop signs, banners, carved patterns) — rasterise, then pixel-clean via the installed Unfaker/Pillow/ImageMagick route (LibreSprite NOT INSTALLED).
- Diagrams/docs graphics where crisp scaling matters.

## When NOT to use
- Pixel textures/sprites at final size (vector AA ≠ pixel grid) → installed Unfaker/Pillow/ImageMagick/spritepacker route (LibreSprite NOT INSTALLED).
- Concept painting / photo-soft texture work → no installed paint tool (Krita NOT INSTALLED); ticketed route only.
- Assuming SVG stays vector in-game (see caveat below) or using SVG for tiling world textures (AA edges → seams).
- Text left as live text in a shipped SVG (fonts won't travel) — convert to paths in delivery copy.

## Godot/Blazium SVG rasterise caveat (critical)
- Blazium/Godot **rasterises SVG at import time** (ThorVG) into a fixed-size texture by default: `SVG > Scale` in the Import dock multiplies the SVG's intrinsic size (64×64 at scale 2.0 → 128px texture). Scaling the node up later = blur; import at the largest displayed size.
- ThorVG support is limited: complex filters/effects may render wrong or drop; **text must be converted to paths** or it disappears. For complex vectors, official Godot guidance is to render PNGs externally instead — Eclipsia default: **ship PNG** (Inkscape NOT INSTALLED, so no SVG-master route stands until a role-12 ticket installs a vector tool).
- `DPITexture` import can re-rasterise for oversampling at runtime, but it is experimental/version-sensitive; adopt only via a spike ticket proving it in pinned Blazium 0.9.149 on Android. Default = PNG exports at exact sizes (e.g. 48/96/192 for mobile densities) or SVG-as-Texture2D at fixed scale for simple glyphs.

## Step workflow — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)
1. Author on a square canvas with viewBox, pixel-grid-aware geometry (snap key edges to whole units at the smallest export size), stable object IDs, named layers; keep an editable master (live text OK) + delivery copy (text→paths, plain SVG).
2. Design at smallest size first (e.g. 48px): if it doesn't read there, simplify — mobile UI is judged small.
3. Export PNGs via CLI at each required size, transparent background, area = page (consistent padding) unless ticket says drawing/object.
4. PIL-validate sizes/alpha; check on dark + light backgrounds (Eclipsia UI + white-screen presentation rule).
5. Import PNGs lossless; mipmaps on if displayed much smaller than file, off/nearest only for pixel-exact glyphs per ticket. Capture in UI scene at phone viewport.

## Exact headless / agent commands — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

> **HISTORICAL / NOT RUNNABLE:** NOT INSTALLED (BOUNDARIES); do not run — use header replacement.
AppImage recipe (workspace TMPDIR/HOME; `/tmp` 512 MB):

```text
# HISTORICAL / NOT RUNNABLE — tool NOT INSTALLED (BOUNDARIES Tool Status); do not run.
cd ~/workspace/tools/apps  # former machine-local AppImage dir (removed; historical)
mkdir -p .tmp .home
run_ink() { TMPDIR=$PWD/.tmp HOME=$PWD/.home QT_QPA_PLATFORM=offscreen \
  LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  ./Inkscape.AppImage --appimage-extract-and-run "$@"; }
run_ink --version
# Icon PNG, exact size, page area (keeps designed padding), transparent
run_ink --batch-process /abs/path/icon.svg --export-type=png \
  --export-area-page --export-width=192 --export-height=192 \
  --export-background-opacity=0 --export-filename=/abs/path/icon_192.png
# Tight crop / single object variants
run_ink --batch-process /abs/path/icon.svg --export-type=png \
  --export-area-drawing --export-width=192 \
  --export-background-opacity=0 --export-filename=/abs/path/icon_tight.png
run_ink --batch-process /abs/path/sheet.svg --export-type=png \
  --export-id=badge --export-id-only --export-width=192 \
  --export-background-opacity=0 --export-filename=/abs/path/badge.png
# Delivery plain SVG (strip Inkscape metadata), text already paths
run_ink --batch-process /abs/path/icon.svg --export-type=svg \
  --export-plain-svg --export-filename=/abs/path/icon_plain.svg
rm -rf .tmp .home
```

- `--export-width/height` override `--export-dpi` (default 96). Prefer explicit width/height for icons.
- If offscreen fails, retry under `xvfb-run -a` with same env and record it. Batch many icons in one shell loop, one Inkscape invocation per file (clear failure isolation), absolute paths.

## Gotchas
- Export area changes artwork scale at same output width: page vs drawing vs id are different crops — ticket must name one; QC checks padding.
- Filters/blur/blend modes rasterise differently in ThorVG vs Inkscape: another reason PNG-from-Inkscape is the shipped artifact.
- Stroke scaling: strokes designed at 192px look heavy/light at 48px if scaled naively — check smallest size, adjust stroke per size variant if needed.
- Colour: sRGB hex in SVG; verify exported PNG sampled colours vs spec (no colour-profile surprises).
- `--export-id` without `--export-id-only` includes overlapping neighbours in the crop.
- Parallel agents: separate `.tmp`/`.home`.

## QC checklist — NOT RUN (tool NOT INSTALLED; every item below is NOT RUN until a role-12 install ticket re-verifies it)
- [ ] PASS/FAIL: `--version` headless; each PNG exact size, transparent corners, alpha sane (PIL).
- [ ] PASS/FAIL: reads at smallest size; dark + light background previews pass; padding consistent across icon set.
- [ ] PASS/FAIL: delivery SVG plain, text as paths, viewBox present; master kept editable.
- [ ] PASS/FAIL: in-Blazium UI capture at phone viewport, no blur (import size ≥ display size).
- [ ] NOT RUN (state it): DPITexture route, on-device density rendering until proven.

## Verdict
SUPERSEDED (former verdict withdrawn): NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: BOUNDARIES Tool Status (NOT INSTALLED); upstream docs below are historical reference.
- https://docs.godotengine.org/cs/4.x/_sources/tutorials/assets_pipeline/importing_images.rst.txt
- https://perfectvector.com/blog/inkscape-cli-export
- https://perfectvector.com/blog/godot-svg-import
