---
name: pixel-paint-editors
description: Operate the installed free paint/pixel editors for Eclipsia — Krita (painted parts, portraits, batch export), Pixelorama (primary pixel sprite/sheet editor, .pxo, CLI spritesheet+JSON export), and LibreSprite (Aseprite-compatible cleanup, batch sheet export). Use when a task needs one of these editors headless/CLI or a human-editable source file. Pixel-art craft itself is pixel-art; grid cleanup is pixel-cleanup-tools.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: tool
  domain: art-editors
---

> **Eclipsia override (2026-12-30):** User's latest instruction and Eclipsia locks win. Chapter 1 first, Cainos-style high top-down, whole-sprite chibi (no parts/layers for Elyra unless the user reverses it), 1px outline, CLI/headless first, candidate ≠ done, user look verdict final. Editors are tools, not art direction: palette/style locks come from pixel-art + tileset-style-matching. Aseprite is paid — do not buy/install it; Pixelorama/LibreSprite are the free route.

# Pixel / paint editors — Krita, Pixelorama, LibreSprite

## Source / licence note

Original Eclipsia skill (2026-12-30). External candidates rejected:
jablonkai/skills `krita` (GPL-3.0, script-bearing bridge that POSTs
arbitrary Python into a live Krita on 127.0.0.1:8737 — ASK before any
such install, and it fights our headless route); HKUDS CLI-Anything
`cli-anything-krita` (Apache-2.0 docs but requires pip-installing its
harness — script-bearing, ASK, not better than Krita's own CLI). No
docs-only Pixelorama/LibreSprite agent skill found better than the
tools' own `--help` + ENV.md notes. Tool licences: Krita GPL-3.0,
Pixelorama MIT, LibreSprite GPL-2.0 (tools, not game dependencies;
output art is ours).

## Local installs (verified 2026-12-30, `~/workspace/tools/ENV.md`)

| Tool | Version | Call | Role |
|---|---|---|---|
| Krita | 5.3.5 | `~/workspace/tools/bin/krita` (wrapper, xvfb when no DISPLAY) | Painted parts/portraits, .kra sources, batch convert/export |
| Pixelorama | 1.2.5 | `~/workspace/tools/bin/pixelorama` | Primary pixel editor, .pxo, animation, sheet+JSON export |
| LibreSprite | 1.3 | `~/workspace/tools/bin/libresprite` (wrapper) | .ase/.aseprite-compatible cleanup + batch sheet export; secondary to Pixelorama |

None are on PATH; always use the wrapper paths. GUI painting is NOT
RUN headless — agents use CLI export/batch and file generation, and
say so honestly instead of claiming brush work.

## Krita

```bash
~/workspace/tools/bin/krita --version
~/workspace/tools/bin/krita input.kra --export --export-filename output.png
~/workspace/tools/bin/krita --new-image RGBA,U8,512,512 --export --export-filename blank.png
```

- `--export-sequence` + `--export-filename` exports animation frames.
- Keep the `.kra` as the editable source; export PNG at final size,
  nearest-neighbour for pixel work, no accidental resampling/AA.
- Krita Python scripting exists but is script-bearing automation:
  review any script before running, never install bridge plugins
  without explicit user go-ahead (ASK).

## Pixelorama

```bash
# Headless spritesheet + JSON export (ENV.md-verified form)
~/workspace/tools/bin/pixelorama --headless --quit -- file.pxo \
  --spritesheet --json --output sheet.png
# Options seen in ENV.md: --export, --frames 1-6, --scale, --split-layers
```

- `--help` prints the Godot engine help (Pixelorama is a Godot app);
  user args go after `--`. Harmless headless shader warnings are known.
- `.pxo` is the source of truth; export sheet PNG + JSON together so
  frame rects/durations survive into Blazium (blazium-sprites).
- Pixelorama MCP (CyberIce2077, MIT) is installed locally but needs
  the GUI running + extension enabled; do not claim MCP edits when
  Pixelorama is not running — CLI export is the agent route.

## LibreSprite

```bash
~/workspace/tools/bin/libresprite -b input.ase --save-as output.png
~/workspace/tools/bin/libresprite -b input.ase --sheet sheet.png \
  --data sheet.json --format json-array --sheet-type packed
~/workspace/tools/bin/libresprite -b input.ase --list-layers --list-tags
```

- Batch flags: `--scale`, `--trim`, `--split-layers`, `--layer NAME`,
  `--frame-tag`, `--frame-range from,to`, paddings, `--palette file`.
- `--script` runs JavaScript: script-bearing, review first / ASK for
  third-party scripts. Prefer plain batch export.
- Use when an `.ase/.aseprite` file must be read/converted; new work
  starts in Pixelorama unless a reason is recorded.

## Shared rules

1. Source file (.kra/.pxo/.ase) + exported PNG/JSON both kept; never
   edit only the export.
2. Export at native size, nearest-neighbour, binary alpha, locked
   palette; verify dimensions/colour count after export.
3. Show the result at game size for the user verdict; independent QC
   before integration. A clean export is not a done asset.
