---
name: retro-diffusion-mimic
description: >
  Free local mimic of the Retro Diffusion pixel-art pipeline: turn AI
  pseudo-pixel art / soft renders into native-resolution, palette-locked
  sprites (background removal, grid-snap medoid downscale, OKLab palette
  lock, cleanup, binary alpha, QA metrics) with Pillow+NumPy only, no API
  key, no credits. Use when owner sends a pixel-style image and wants a
  real sprite, asks how Retro Diffusion makes it / can we mimic it free,
  or before SpriteRoom / sprite-sheet / Blazium import. Does NOT generate
  characters from text and does not copy RD model, code, or assets.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", created: "2026-12-31"}
---

# Retro Diffusion mimic (free, local)

Owner 2026-12-31: "This free?" → "Can you use the method?" → "I mean how
they make it" → "Train your self" → "Mimc" → "Expand full skill." →
"I like the mic keep improving" (v2 same day).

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
| Native resolution, grid-aligned | Cell-snap downscale (proportional cells, no phase alignment to the estimated source grid): each output px = real colour nearest the cell's weighted median. Never bilinear/Lanczos — averaging invents muddy colours and AA fringe |
| Palette-controlled, few colours | Deterministic farthest-point k-means in OKLab over unique colours, weight = √count × (1+3·chroma): big saturated areas can't hog slots with near-duplicate reds (v1 flaw), tiny accents (red eyes, gold) still earn one; near-duplicate centres merged; fixed palette in/out (`.txt/.gpl/.json/.png`); optional Bayer dither |
| Clean transparent background | Border flood, bg auto-detected (border median) / white / `#hex` / none; interior whites kept; desaturated AA fringe decontaminated to interior colour; binary alpha, RGB zeroed under transparency |
| No mixels / stray noise | Cleanup levels: 1 = specks (saturated shards kept) + tiny holes, preserves 1px filigree (default); 2 = + isolated-px majority (icons/tiles, erases detail); 0 = binary alpha only |
| Pixel QA before spending | QA JSON: colours, alpha, fringe, isolated %, reconstruction ΔE mean/p95/max vs snapped, palette usage %, warnings list, estimated source grid; `--preview` dark/checker/magenta panels |
| Sprite-sheet / GIF export | Batch mode: directory of frames → one shared palette + union crop box (same canvas every frame, no size jitter; shared palette, but per-frame cleanup can still flicker — check temporal proof); sheet mode `--sheet CxR --no-crop` → atlas JSON + GIF; SpriteRoom after, owner's upload approval |
| Animation / 8-direction rotation | NOT mimicked — needs redrawn poses, cutout rig, or 3D-rendered frames (see limits) |

## Tool

`scripts/rd_mimic.py` v2 — Pillow + NumPy only, fully deterministic
(no RNG). Tests: `scripts/test_rd_mimic.py` (28 synthetic checks, run
after any edit).

```bash
S=~/workspace/custom-skills/retro-diffusion-mimic/scripts/rd_mimic.py
python3 $S in.png out.png --preset elyra --preview prev.png --report qa.json
python3 $S in.png out.png --preset elyra --outline       # selout inside budget
python3 $S in.png out.png --height 240 --palette-out elyra.gpl   # lock palette
python3 $S other.png out2.png --height 240 --palette elyra.gpl   # reuse it
python3 $S frames/ out_frames/ --preset elyra            # batch, shared palette
python3 $S sheet.png sheet_out.png --sheet 4x2 --no-crop --height 512
python3 $S in.png out.png --width 256 --height 256 --pad # fixed frame, feet bottom
```

Presets: `elyra` 240/32, `hero` 320/48, `sprite` 128/24, `icon` 64/16
cleanup2, `tile` 32/16 cleanup2. **Character standard is NOT a preset:**
owner-locked 2026-12-31 (`~/workspace/Eclipsia/studio/
CHARACTER-SPRITE-STANDARD.md`) = 128px hair-to-feet in 160×160 cells,
4 heads, 8 dirs all drawn, full set, 24 fps, locked 64 palette, 1px dark
outline, normal map, ellipse shadow, 1080p, NPCs same 128px, concept art
reference only (redraw). The 240/32 `elyra` preset is a conversion proof
on the pseudo-pixel ref, not the character target — do not ship it as
the standard sprite, and do not convert concept art itself into a final. Options: `--height/--width/--colors`,
`--cleanup 0|1|2`, `--snap medoid|mode|median`, `--alpha-thresh`,
`--bg auto|white|none|#hex --bg-tol`, `--no-crop`, `--outline
--outline-color`, `--dither 0.04`, `--palette/--palette-out`, `--pad`,
`--sheet`, `--preview/--preview-scale`, `--report`. QA JSON to stdout.

### Choosing size and colours (measured on Elyra, 2026-12-31)

- Source ref: 1024×1024, **96,132 colours**, estimated fake-pixel grid 4px.
- **240px tall, 32 colours: sweet spot.** Halo/eyes/scarf/cape/gold read,
  0 near-white fringe px, binary alpha. 64 colours barely better — spend
  the extra only for hero close-ups.
- **128px tall: identity floor breached** — face and gold filigree dissolve.
  Elyra-class detail needs ≥180–240px native; simpler characters can go
  lower. Rule: if eyes/halo/emblem don't read at native 1×, size is wrong,
  not colours.
- Naive Lanczos resize to same size: **13,884 opaque colours** (14,443 counting RGB under transparency) + grey AA fringe
  outline on dark backgrounds. That is the failure this pipeline exists to
  prevent; never ship a plain resize as a "sprite".
- Isolated-pixel % stays ~14% at 240px on Elyra (gold filigree is genuinely
  1px detail) — trend/QA signal, not a hard gate at hero sizes; at ≤128px
  high isolated % means detail must be cut/redrawn, not cleaned harder.
- **v2 measured (same Elyra ref):** runtime 6.4s → 3.8s; palette gained a
  true hair highlight (#f8f1f4) and brighter golds (#e2bf7b), palette
  near-duplicate pairs (<0.05 ΔE) 6 → 3, hair gold-speckle reduced (not
  gone); palette-only recon ΔE (snapped→locked, before cleanup) mean
  0.0228 / p95 0.0469; 11 fringe px decontaminated; warnings [].
  Independent QC: v2 77 visual / 75 style as a *conversion* (v1 72/71)
  — FAIL lock under the 85+85 bar (owner 2026-12-31), usable only.
  Lock/final for any conversion output needs independent QC
  >=85 visual AND >=85 style + owner verdict; 70-84 usable, <70 redo,
  but source is ~4-head chibi vs the ~7.3-head Elyra target — NOT a
  lockable Elyra asset, owner verdict owed. Outline measured worse on
  Elyra (+9.8% opaque px, thickened silhouette) — opt-in only. Cleanup 2 drops
  isolated 14.4% → 11.3% but fixes 344 px (filigree loss) — keep level 1
  for Elyra. **Dither 0.04 hurt Elyra** (isolated 20.5%, bodysuit noise)
  — dither is for smooth gradients/skies, not detailed characters.
  Outline now inside the 32 budget (was 33rd colour in v1).
- **Batch proof:** 8 walk frames → shared 32 palette, identical 148×240
  canvas (per-frame crop gave 146–149px widths = jitter), isolated
  10.5–11.3% every frame. Shared palette ≠ no flicker: per-frame
  cleanup varies (specks 0–13, holes 3–30) and each frame wastes one
  slot (<0.1% px); temporal proof still owed. Sources were already-clean
  frames, so this proves re-quantisation consistency, not raw handling.

## Recipes

1. **Owner ref → sprite**: run 240/32 first, show native + ×4 nearest on
   dark beside naive resize. Owner verdict before sheet/animation work.
2. **Animation frames**: build frames first (cutout rig / redraw / 3D
   render), put them in a directory, batch mode — one shared palette +
   union crop box. Never per-frame runs (palette flicker + size jitter).
   Existing sheet: `--sheet CxR --no-crop` for atlas JSON + GIF.
   SpriteRoom upload is owner's approval step.
2b. **Cast consistency**: lock Elyra's palette once (`--palette-out`),
   reuse `--palette` for her other poses; NPCs get their own palettes
   unless a shared world palette is locked by owner.
3. **3D render → sprite**: render ortho, AA off, flat/toon, then mimic at
   target height. Thick features only: halo bar, scarf, cape survive;
   thin filigree dies below 180px (see sprite-render research).
4. **Tiles/props**: same tool, `--width/--height` = tile size, `--pad`;
   check seams by tiling 4×4 — mimic does not make art seamless.
5. **Blazium import**: texture filter Nearest, mipmaps off for sprites,
   integer display scale, UI native res. Non-integer scale re-creates
   mixels the pipeline just removed.

## QA gate (before showing owner)

- [ ] Colours ≤ requested, alpha exactly [0, 255], QA `warnings` empty
      or explained (fringe / isolated >18% / wasted palette slots)
- [ ] `--preview` panels checked: dark AND checker AND magenta
- [ ] Eyes/halo/emblem read at native 1×, not only zoomed
- [ ] Palette hexes + usage listed; accents present (crimson, gold, purple);
      palette-only recon ΔE p95 ≲ 0.05 at hero size (not total fidelity)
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
- Background removal assumes a flat bg colour (auto/white/#hex) or real
  alpha; busy photo backgrounds need a proper cutout first. Auto-bg on a
  character touching the border can eat same-colour edge parts — check
  preview panels, use `--bg none` + pre-cut alpha if so.
- Dither and cleanup 2 both destroy fine detail; defaults are off/level 1
  for a reason. Batch union box assumes frames share one canvas size.
- If owner wants actual RD generation: paid, needs account + balance +
  explicit spend approval with exact price first (check_cost / estimate).

## Proof (2026-12-31)

`~/workspace/your_files/retro-diffusion-mimic/` — v1 compare sheet
(naive vs 240/32 vs 240/64 vs 128/32) + v2 `compare_v1_v2.png`
(v1 / v2 / cleanup2 / dither / outline), `elyra_rd_v2_240_32.png`,
`elyra_rd_v2_outline.png`, `elyra_walk_v2.gif` (batch shared palette),
`preview_dark_checker_magenta.png`, `elyra_palette.gpl`, QA JSONs.
Candidate only, nothing published.
