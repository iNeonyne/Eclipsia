---
name: retro-diffusion-mimic
description: >
  Free local mimic of the Retro Diffusion pixel-art pipeline: turn AI
  pseudo-pixel art / soft renders into true grid-aligned, palette-locked
  sprites (background removal, grid-snap medoid downscale, OKLab palette
  lock, cleanup, binary alpha, QA metrics) with Pillow+NumPy only, no API
  key, no credits. Use when owner sends a pixel-style image and wants a
  real sprite, asks how Retro Diffusion makes it / can we mimic it free,
  or before SpriteRoom / sprite-sheet / Blazium import. Does NOT generate
  characters from text and does not copy RD model, code, or assets.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-31"}
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/retro-diffusion-mimic/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

# Retro Diffusion mimic (free, local)

Owner 2026-12-31: "This free?" → "Can you use the method?" → "I mean how
they make it" → "Train your self" → "Mimc" → "Expand full skill."

## How Retro Diffusion actually makes it (public facts, checked 2026-12-31)

- Hosted paid service, not free generation: examples repo
  `github.com/Retro-Diffusion/api-examples` is free to read; generation is
  pay-per-image (RD Lite ~$0.05, RD Core ~$0.10, RD Pro ~$0.18+, low-poly
  3D $0.10–0.25+, Fixer ~$0.002/call; prices move, recheck before quoting
  for a purchase). Free: account, cost estimates, pixel QA, browser Fixer.
- Their core trick is a diffusion model trained/fine-tuned on pixel art so
  it generates **at native sprite resolution on a real pixel grid** with
  palette control and style presets (characters, iso, top-down, tilesets,
  turnarounds, animation, 8-direction rotation), instead of a normal image
  model painting fake pixels at 1024×1024 with ~100k colours, anti-aliased
  edges and mixels (mixed pixel sizes).
- Around the model: reference-image input, img2img/edit/inpaint, seamless
  tiling, animation from a start frame, GIF/sprite-sheet export, and a
  Pixel Fixer that repairs off-grid/soft pixel art (grid snap + palette).
- We cannot train/copy their model here and must not copy their code,
  weights, styles data, or outputs. What we CAN mimic free is the
  **observable output contract** + the Fixer half of the pipeline, applied
  to art we already have (owner refs, our renders, licensed assets).

## The mimic: RD guarantee → free local step

| Retro Diffusion guarantee | Free mimic step (`scripts/rd_mimic.py`) |
|---|---|
| Native resolution, grid-aligned | Grid-snap downscale: each output px = medoid (most central real colour) of its source cell. Never bilinear/Lanczos — averaging invents muddy colours and AA fringe |
| Palette-controlled, few colours | Weighted k-means palette lock in OKLab, saturation-weighted so tiny accents (red eyes, gold halo) earn a slot; no dithering |
| Clean transparent background | Edge flood-fill background removal (interior whites kept), binary alpha |
| No mixels / stray noise | Cleanup: 1px specks removed, saturated 2px shards kept (halo), tiny enclosed holes filled, isolated px → neighbour majority |
| Pixel QA before spending | QA JSON: colours, alpha values, near-white fringe px, isolated px %, estimated source grid, palette hexes |
| Sprite-sheet / GIF export | Run on the whole sheet as one image (shared palette across frames), then slice/atlas; SpriteRoom for preview/cleanup after |
| Animation / 8-direction rotation | NOT mimicked — needs redrawn poses, cutout rig, or 3D-rendered frames (see limits) |

## Tool

`scripts/rd_mimic.py` — Pillow + NumPy only, deterministic (seed 7).

```bash
S=~/workspace/custom-skills/retro-diffusion-mimic/scripts/rd_mimic.py
python3 $S in.png out.png --height 240 --colors 32 --report qa.json
python3 $S in.png out.png --height 128 --colors 32          # smaller sprite
python3 $S in.png out.png --height 240 --colors 32 --outline # +1px selout
python3 $S in.png out.png --width 256 --height 256 --pad     # fixed frame, feet at bottom
```

Options: `--height` native sprite height (default 240), `--width`
(0 = keep aspect), `--colors` (default 32), `--outline`, `--pad`,
`--report`. Prints QA JSON to stdout always.

### Choosing size and colours (measured on Elyra, 2026-12-31)

- Source ref: 1024×1024, **96,132 colours**, estimated fake-pixel grid 4px.
- **240px tall, 32 colours: sweet spot.** Halo/eyes/scarf/cape/gold read,
  0 near-white fringe px, binary alpha. 64 colours barely better — spend
  the extra only for hero close-ups.
- **128px tall: identity floor breached** — face and gold filigree dissolve.
  Elyra-class detail needs ≥180–240px native; simpler characters can go
  lower. Rule: if eyes/halo/emblem don't read at native 1×, size is wrong,
  not colours.
- Naive Lanczos resize to same size: **14,443 colours** + grey AA fringe
  outline on dark backgrounds. That is the failure this pipeline exists to
  prevent; never ship a plain resize as a "sprite".
- Isolated-pixel % stays ~14% at 240px on Elyra (gold filigree is genuinely
  1px detail) — trend/QA signal, not a hard gate at hero sizes; at ≤128px
  high isolated % means detail must be cut/redrawn, not cleaned harder.

## Recipes

1. **Owner ref → sprite**: run 240/32 first, show native + ×4 nearest on
   dark beside naive resize. Owner verdict before sheet/animation work.
2. **Sprite sheet**: build frames first (cutout rig / redraw / 3D render),
   assemble sheet, run mimic ONCE on the whole sheet so all frames share
   one palette (per-frame runs = palette flicker in animation). Then atlas
   JSON + GIF preview; SpriteRoom upload is owner's approval step.
3. **3D render → sprite**: render ortho, AA off, flat/toon, then mimic at
   target height. Thick features only: halo bar, scarf, cape survive;
   thin filigree dies below 180px (see sprite-render research).
4. **Tiles/props**: same tool, `--width/--height` = tile size, `--pad`;
   check seams by tiling 4×4 — mimic does not make art seamless.
5. **Blazium import**: texture filter Nearest, mipmaps off for sprites,
   integer display scale, UI native res. Non-integer scale re-creates
   mixels the pipeline just removed.

## QA gate (before showing owner)

- [ ] Colours ≤ requested, alpha values exactly [0, 255]
- [ ] Near-white fringe px ≈ 0; check on dark AND magenta backgrounds
- [ ] Eyes/halo/emblem read at native 1×, not only zoomed
- [ ] Palette hexes listed; accents present (Elyra: crimson, gold, purple)
- [ ] Naive-resize comparison shown when claiming "cleaner"
- [ ] Candidate ≠ done: independent QC + owner look verdict still owed;
      POCO/in-engine NOT RUN until actually run

## Honest limits — say these, don't oversell

- **No text-to-sprite generation.** Input art must already exist and be
  ours/licensed. A bad drawing mimics into a clean bad sprite.
- **No new views/poses.** Walk cycles, 8-direction, expressions need
  redrawn poses, cutout rigs (rigid limbs, front only), or 3D renders.
  RD's animation/rotation is model magic we do not have free.
- **Cleanup ≠ redraw.** Mixels/blur baked at small size, wrong proportions,
  closed halo, idle crystals (canon breaks) survive the pipeline untouched.
- Background removal assumes light/white or real alpha; busy photo
  backgrounds need a proper cutout first.
- If owner wants actual RD generation: paid, needs account + balance +
  explicit spend approval with exact price first (check_cost / estimate).

## Proof (2026-12-31)

`~/workspace/your_files/retro-diffusion-mimic/` — compare sheet
(naive vs 240/32 vs 240/64 vs 128/32), native PNGs, ×4 preview,
32-colour palette strip, QA JSONs. Candidate only, nothing published.
