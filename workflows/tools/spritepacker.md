# godot-universal-spritepacker — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: godot-universal-spritepacker. Status (verified 2026-12-28): INSTALLED. godot-universal-spritepacker 1.4.0. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Verified commands (2026-12-28, from `--help`)

```sh
~/workspace/tools/bin/godot_universal_spritepacker --help
~/workspace/tools/bin/godot_universal_spritepacker \
  --source_directory sprites/ \
  --spritesheet_path atlas/cast \
  --godot_sprites_directory godot_sprites/ \
  --godot_resource_directory res://textures/ \
  --sprite_padding 4 --disable_trimming
# Options: --save_json, --image_directory, --max_spritesheet_size,
# --min_trim_margin, --default_framerate, --inkscape_path/--svg_dpi
# (SVG route needs Inkscape — NOT installed; do not use it.)
```

## Eclipsia use

- Pack 256×384 cast/portrait/shard sprites → atlas + Godot
  AtlasTexture/SpriteFrames handoff (roles 05→08). Padding/dilation
  per topic 41; trimming OFF for cast (anchor contract) unless the
  ticket proves anchor offsets are preserved.
- Order: Unfaker/Pillow conformance → pack → pngquant (only where
  loss proven invisible, originals kept) → oxipng last. See
  oxipng-pngquant.md.
- Atlas/memory budgets: topic 41/BOUNDARIES; role 12 owns pipeline.
  Maker conformance checks; no art-QC gate.

## Sources

- Installed `--help` (2026-12-28); `~/workspace/tools/ENV.md`.
- Internal: `../41-asset-pipeline-import-validation.md`, roles 05/08/12.
