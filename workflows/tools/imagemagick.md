# ImageMagick — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: ImageMagick. Status (verified 2026-12-28): INSTALLED. ImageMagick 7.1.2-39 Q16-HDRI. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Verified commands (2026-12-28)

```sh
~/workspace/tools/imagemagick/magick -version
~/workspace/tools/imagemagick/magick identify sprite.png
~/workspace/tools/imagemagick/magick identify -format '%wx%h %m %[bit-depth]\n' sprite.png
# Integer upscale preview, nearest only (never bilinear for pixel art):
~/workspace/tools/imagemagick/magick sprite.png -filter point -resize 400% preview-x4.png
# Trim transparent border (record offsets; cast anchor contract is role 05's):
~/workspace/tools/imagemagick/magick sprite.png -trim +repage trimmed.png
# Palette/colour audit:
~/workspace/tools/imagemagick/magick sprite.png -format %c histogram:info: | sort -rn | head
```

## Eclipsia use

- Sprite/texture inspection (size, format, alpha, histogram) in maker
  conformance checks; nearest-neighbour previews; trim/crop/split
  sheets where Pillow is not already the scripted route.
- Chroma-key/despill assistance for cutouts (pixfix replacement route)
  — scripted, with independent code QC for pipeline code (role 11).
- Never a bilinear/JPEG step in the production chain; never resize
  cast sprites off the 256×384 canvas contract; final PNG squeeze is
  oxipng (last), palette loss only via pngquant where proven.
- Pair with Unfaker (grid/quantize) and Pillow (programmatic checks);
  one route per asset family, recorded in the manifest.

## Sources

- Installed binary `-version` (2026-12-28); `~/workspace/tools/ENV.md`.
- Internal: `../41-asset-pipeline-import-validation.md`, roles 05/06/12.
