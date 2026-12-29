---
name: pixel-cleanup-tools
description: Clean AI/generated pixel art to a true grid with Sprite Fusion Pixel Snapper (free CLI) and Unfaker/unfake (detect, snap, downscale, quantize/palette-lock). Use when a sprite/tileset has mixels, off-grid pixels, fractional scale, or too many colours and must become strict pixel art before manual cleanup and QC. Not a substitute for drawing, palette design (pixel-art), or the user look verdict.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: tool
  domain: pixel-art-cleanup
---

> **Eclipsia override (2026-12-30):** User's latest instruction and Eclipsia locks win. Chapter 1 first, Cainos-style high top-down, whole-sprite chibi, 1px outline, palette-lock to the approved style, candidate ≠ done. Cleanup is one step only: manual final cleanup + independent QC + user look verdict still required. Show before/after at game size, numbered. Never overwrite the raw source.

# Pixel cleanup tools — Pixel Snapper + Unfaker

## Source / licence note

Original Eclipsia skill (2026-12-30); no external agent skill for
either tool was found that is docs-only and better (web/GitHub search
2026-12-30). Tool licences: Sprite Fusion Pixel Snapper CLI —
Hugo-Dz/spritefusion-pixel-snapper, MIT (commercial OK, keep notice
with the code; paid Desktop edition NOT bought/needed). Unfaker —
jenissimo/unfake.js, MIT. Cleaning an image does not clear the
input image's licence; record the input's source/rights separately.

## Local installs (verified 2026-12-30, `~/workspace/tools/ENV.md`)

- Pixel Snapper 1.0.0 CLI: `~/workspace/tools/pixel-snapper/spritefusion-pixel-snapper`
  (built from source @02f9315, audited: no network). Ban history: it
  was banned, then the user said "Use it and compare" and the
  2026-12-30 compare lifted the ban **for the free CLI as a cleanup
  step only**. That lift supersedes older "banned" notes (incl. the
  studio skills README) until the user says otherwise.
- Unfaker `unfake` 1.4.0: `~/workspace/tools/bin/unfake`
  (detect / snap / downscale / quantize).

## Which tool when

| Problem | First try | Why |
|---|---|---|
| Off-grid / mixel AI sprite, unknown grid | Pixel Snapper, then Unfaker palette-lock | Snapper grid-snaps well; its palette mode collapsed 32→15 colours and dulled eyes/gold in the Elyra variant-3 compare |
| Fractional grid (e.g. 200 cells at 2048px = 10.24px/cell), resampled canvas | Unfaker `detect` + `downscale` | Fractional + elastic grid handling is Unfaker's strength |
| Palette must match an approved/locked palette exactly | Unfaker `quantize --palette` | Fixed palette / reserved chroma colour, bit-exact |
| Small input, auto-detect looks wrong | Manual scale + either tool | Sanity-check detected scale (`-m auto`) on small inputs; a wrong cell size ruins everything downstream |

Run both on a copy and compare when the asset matters (MC, tileset
anchor): numbered proof + metrics (size, colour count, alpha), look
at game size, keep the winner as a candidate only.

## Pixel Snapper CLI

```bash
~/workspace/tools/pixel-snapper/spritefusion-pixel-snapper input.png output.png [COLORS]
~/workspace/tools/pixel-snapper/spritefusion-pixel-snapper input.png output.png 32 --pixel-size 8
~/workspace/tools/pixel-snapper/spritefusion-pixel-snapper inputs/ outputs/ --palette 0d2b45,ffecd6
```

- `COLORS` defaults to 16 — state it explicitly; for Eclipsia
  keyframes do not let the default silently flatten the palette.
- `--pixel-size` overrides auto-detection when the true cell size is
  known. `--palette` takes comma-separated 6-digit hex.
- Directory input = batch; output must be a different directory.
- After Snapper: palette-lock via Unfaker, clean transparent RGB
  (hidden colour under alpha=0), pad/anchor to the sprite contract.

## Unfaker (`unfake`) CLI

```bash
~/workspace/tools/bin/unfake detect input.png                 # -m runs|acpeak|tiled|auto, --integer
~/workspace/tools/bin/unfake snap input.png -o snapped.png    # crop to aligned bounds
~/workspace/tools/bin/unfake downscale input.png -o out.png --scale 10.24 -m dominant
~/workspace/tools/bin/unfake quantize out.png -o locked.png --palette palette.txt
~/workspace/tools/bin/unfake quantize out.png -o locked.png -c 32 --reserve-color "#FF00FF"
```

- `downscale` methods: `dominant` (default), `mode`, `median`,
  `nearest`, `qvote`. Never average colours into existence.
  `--no-elastic` keeps a fixed grid; default elastic follows jitter.
- `quantize` is RGB-only; alpha is copied through untouched — harden
  alpha (0 or 255) as a separate checked step. `--palette` accepts
  comma hex or a file with one hex per line. `--manifest file.json`
  on detect/downscale/quantize records scale/palette/params — use it
  for QC evidence.
- Verify with `--help` on the subcommand before inventing flags.

## QC checklist (independent, maker never self-QCs)

1. True 1x size + anchor/padding match the sprite/tileset contract.
2. Colour count + palette = locked palette; eyes/gold/skin ramps not dulled.
3. Alpha is binary; transparent RGB cleaned; 1px outline intact, no halo.
4. No mixels at game size; contact sheet looked at, not just metrics.
5. Raw, Snapper, Unfaker and final versions kept side by side with
   parameters recorded; user verdict before anything is called done.
