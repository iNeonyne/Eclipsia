---
name: sprite-image-pipeline-tools
description: Use ImageMagick, Pillow, pngquant, oxipng, godot-universal-spritepacker, and uv for Eclipsia sprite sheets, atlases, contact sheets, PNG optimization, and scripted image checks. Use for magick montage/identify/compare, Pillow sheet assembly, atlas packing to Godot AtlasTexture/SpriteFrames, PNG size reduction, or running Python image tooling with uv.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: toolchain
  domain: sprite-image-pipeline
---

# Sprite / image pipeline tools (Eclipsia local toolchain)

Docs-only skill. No bundled scripts. Tool truth: `~/workspace/tools/ENV.md`.
All binaries are symlinked in `~/workspace/tools/bin/`:
`export PATH="$HOME/workspace/tools/bin:$PATH"`.

## Installed versions and paths (ENV.md, verified 2026-12-29/30)

| Tool | Version | Path | Job |
|---|---|---|---|
| ImageMagick | 7.1.2-39 Q16-HDRI | `~/workspace/tools/imagemagick/` (`magick`/`convert`/`identify`) | montage, identify, compare, convert |
| Pillow | 10.2.0 (system python3); 13.0.0 in python-tools venv | system / `~/workspace/tools/python-tools/` | scripted sheets, checks, diffs |
| pngquant | 3.0.3 | `~/workspace/tools/pngquant/` | lossy palette PNG (run first) |
| oxipng | 10.2.1 | `~/workspace/tools/oxipng/` | lossless PNG (run last) |
| godot-universal-spritepacker | 1.4.0 | `~/workspace/tools/python-tools/` venv | atlas + Godot `.tres` AtlasTexture/SpriteFrames |
| uv | 0.14.0 | `~/workspace/tools/python-tools/` venv, `bin/uv` | Python package/script runner |

Always print the version you actually used (`magick -version`,
`python3 -c "import PIL; print(PIL.__version__)"`): Pillow differs between
system python and the venv, and results must name which one ran.

## PNG order — non-negotiable

**pngquant → oxipng, never the reverse, originals kept.**

```sh
pngquant --quality=70-90 --speed 1 --skip-if-larger --output out.png in.png
oxipng -o 4 --strip safe out.png        # lossless finish; -o 2 default is fine for iteration
```

- pngquant is lossy (RGBA → palette): keep the untouched original, compare
  at game size (1px outlines, gold trim, eyes die first), and let the user
  look verdict decide. `--quality=min-max` refuses to save below min.
- oxipng is lossless: safe as the final step on any shipped PNG. Do not run
  pngquant after it (re-inflates and re-lossies). `--strip safe` keeps
  display-affecting chunks correct; do not strip colour profiles blindly.
- Report bytes before/after per file; a smaller file that looks worse FAILs.

## ImageMagick

```sh
magick identify -format '%f %wx%h %m %A\n' *.png        # size/format/alpha audit
magick montage frame*.png -tile 8x -geometry +2+2 -background none sheet.png
magick compare -metric SSIM a.png b.png null:           # similarity score
magick in.png -resize 50% -filter point out.png         # pixel art: point/nearest only
```

- Pixel art: never default (smooth) resize filters; use `-filter point`.
  Never let ImageMagick dither or palette-reduce sprites silently.
- Contact sheets are proof, not assets: label frames, show at game size.

## Pillow (scripted sheets and checks)

Use for deterministic assembly/measurement ImageMagick makes awkward:
trim/anchor maths, alpha-bbox audits, palette extraction, pixel diffs,
numbered proof sheets. Pattern:

```python
from PIL import Image
im = Image.open("in.png").convert("RGBA")
print(im.size, im.getchannel("A").getbbox())  # content bbox / empty-margin check
im.save("out.png", optimize=True)             # then pngquant -> oxipng if shipping
```

- Work in RGBA, preserve transparent-pixel RGB deliberately (clean it when
  the pipeline requires), and state anchor/padding in the handoff.
- Deterministic code beats eyeballing: counts, bboxes, hashes, diffs.

## godot-universal-spritepacker 1.4.0

Primary TexturePacker replacement (TexturePacker is paid — do not buy).
Smoke-verified: 3 PNGs → sheet + JSON + Godot AtlasTexture `.tres`.

```sh
godot_universal_spritepacker \
  --source_directory <frames/> \
  --spritesheet_path <out/sheet> \
  --save_json \
  --godot_sprites_directory <out/godot/> \
  --godot_resource_directory res://textures/ \
  --sprite_padding 1 --max_spritesheet_size 4096
```

- `--disable_trimming` when anchors must stay identical across frames
  (character directions); trimming without anchor compensation makes sprites
  swim. `--min_trim_margin` keeps a safety border.
- Verify the generated `.tres` regions against the sheet before integration;
  packer output is a candidate until checked in-engine at game size.

## uv 0.14.0

Fast Python package/script runner. Adapted from Astral's official uv skill
(Apache-2.0): prefer `uv run` for scripts/projects, `uvx` for one-off tools,
PEP 723 inline deps for standalone scripts, avoid the pip interface unless
needed, and do not force uv into projects managed by other tools.

```sh
uv run script.py                  # run in project/script environment
uv run --with pillow script.py    # ad-hoc dependency, nothing installed globally
uvx <tool> <args>                 # isolated one-off tool
uv pip install --python ~/workspace/tools/python-tools/bin/python <pkg>
```

Eclipsia override: existing venvs (`~/workspace/tools/python-tools/`,
cut-tools, mcp) are the installed truth — use uv to run/add deliberately,
pin versions, and record installs in ENV.md. No silent global installs, no
`curl | sh` installers (uv is already installed).

## Eclipsia overrides

- Final game: 2D high top-down, Cainos style anchor; whole-sprite cast,
  1px outline. Show candidates at game size; user look verdict is final;
  candidate ≠ done. Makers never self-QC proof.
- Raw store/licensed PNGs stay out of the public repo.
- Pixel Snapper: free CLI only as a cleanup step per ENV.md 2026-12-30
  re-check; manual final cleanup + user verdict still required. (Historical
  ban superseded only to that extent.)
- Related skills: `blazium-sprites`, `blazium-pixel-perfect`, `pixel-art`,
  `game_sprite_production`, `tileset-style-matching`. This skill owns the
  CLI tools beneath them, not art direction.
