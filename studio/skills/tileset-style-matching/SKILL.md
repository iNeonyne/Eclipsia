---
name: tileset-style-matching
description: Match new 2D environment pixel art (tiles, props, buildings, decals) to an existing approved tileset's style so a batch does not clash. Use when making missing pieces for a bought/free pack (e.g. Cainos iso 64x32), when environment candidates are rejected as flat/wrong-scale/wrong-palette, or before sending any env batch for look verdict. Covers measuring the anchor pack (palette ramps, outline, detail density, view angle, shadows, value/saturation zoning), drawing to those measurements, and proving fit in a scene mock at game size beside real anchor props.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.1"
  type: art-production
  domain: 2d-environment
---

# Tileset Style Matching

> **ISO LOCK banner 2026-12-30:** isometric 2:1 Cainos-style 64x32, QC>=80 style blocker. Any top-down/32px/150px wording below is history, superseded.

Created 2026-12-29 after M2 Cainos-fit batches C1/C2 were rejected by the
user ("These don't fit at all"): readable pieces, wrong detail density,
approximated palette, flat vs the anchor. The failure was method, not
effort: pieces were drawn from a description of the style instead of
measurements taken from the anchor pack, and judged alone instead of
beside real anchor art at game size.

Companions: `pixel-art` (craft, ramps, QA scripts), `create-game-assets`
(families, manifest, provenance), `blazium-tilemap` / `blazium-tiled`
(import), `settlement-design` (what the town needs), `blazium-visual-proof`
(in-engine proof). This skill owns only the fit-to-anchor method.

## Rule zero: measure the anchor, never approximate it

Before drawing anything, extract from the actual anchor files:

1. **Palette ramps per material** — sample the anchor's grass, dirt, stone,
   wood, roof, foliage, water. Record each ramp as ordered hex steps
   (highlight → mid → shadow → outline-adjacent). New art uses these exact
   hexes first; a new hue (e.g. corruption purple) is built as a ramp with
   the same step count, value spacing and saturation ceiling as the
   anchor's ramps, hue-shifted (shadows cooler, highlights warmer), never
   brightness-only shading.
2. **Outline treatment** — is there a full outline, selective outline
   (selout), or none? Outline colour per material (usually the ramp's
   darkest step, not pure black), thickness at native size (Eclipsia: 1px
   at game size), and where outlines are dropped (ground contact, top
   edges catching light).
3. **Detail density** — count detail clusters per 64x32 diamond on anchor
   props/ground (tufts, speckles, plank lines, stone joints). New pieces
   land within ±30% of that count. Flat = too few clusters and too-large
   flat colour masses; noisy = detail smaller than the anchor's smallest
   cluster. Match cluster size, not just count.
4. **View angle** — iso 2:1: SE/SW faces + top plane
   on a crate/wall/roof in the anchor (measure front-face height in px per
   tile of depth). Every new prop uses the same ratio. A side-view or
   true-top-down piece clashes instantly even with the right palette.
5. **Scale** — prop footprint in whole/half tiles, door height vs
   character height, tree canopy diameter in tiles. Draw on the tile grid;
   never scale finished pixel art to fit — redraw at density.
6. **Shadows** — anchor shadow shape (ellipse/blob/offset silhouette),
   colour/alpha, offset direction and distance, soft or hard edge.
   Separate shadow layer/sprite if the anchor separates them. Contact
   shadow under every grounded prop; no shadow = floating = clash.
7. **Value/saturation zoning** — ground lives in a muted mid band; props
   slightly above it; characters/interactables/hazards own the extremes.
   Sample anchor ground vs prop values; keep new ground inside the ground
   band so Elyra never gets lost. RED is telegraphs only (Eclipsia).

Write these measurements into a one-page style sheet beside the batch.
"Palette approximated" in a manifest is an automatic FAIL — exact hexes
or a stated, measured extension ramp.

## Style-quantify checklist: the 9 elements (2026-12-30)

Adopted from the "9 Elements of Video Game Art Style" video the user sent
(perspective, resolution, colour, proportions, light/shadow, texture,
line, post-processing, review). Style is not a vibe: each element gets a
number, a Cainos lock, and a FAIL condition, recorded on the batch style
sheet before drawing and re-measured by independent QC before sending.
An element left unmeasured caps QC at 89 (see `independent-qc`).

| # | Element | Quantify (measure, don't describe) | Cainos / Eclipsia lock | FAIL if |
|---|---|---|---|---|
| 1 | Perspective | Front-face px per tile of depth on crate/wall/roof; top:front ratio; horizon/eye level | ISO LOCK: true 2:1 diamond 64x32, SE lit/SW shade, footprint-first; Cainos palette/density kept | Top-down square tile, side-view prop, slope off 2:1, flat-colour planes |
| 2 | Resolution | Native px (tile, sprite cell), display px at 720p, scale factor, filtering | 64x32 diamond base, whole-diamond footprints; Elyra 48px family native, 96px at 720p 2x; integer/nearest scaling, no smoothing filter | Off-grid size, non-integer scale blur, filtered/mushy pixels |
| 3 | Colour | Exact hex ramps per material, off-palette px count, hue/sat/value bands | Grass base `#72751B` (hue ~62°), path `#7C7B6E`→`#939189`, stone `#878579`, wall/roof `#5F554C`→`#94928B` (no saturated red roof), wood `#482413`→`#5B4435`, leaf `#575112`→`#888431`; env luminance ~L47–146; warm neutrals, never blue-grey; RED telegraphs only | "Palette approximated", saturated/clashing hue, blue-grey neutrals, red outside telegraphs |
| 4 | Proportions | Heads-tall, head:body ratio, door/prop height vs character, canopy tiles | Elyra variant 3 elegant ~3.5 heads; cast same family (not ~4+ heads vs her); props character-relative, doors fit cast | Cast/prop scale drift vs Elyra, giant/tiny prop vs 48px-family adult |
| 5 | Light / shadow | Light direction, shadow hex + alpha %, offset px, contact shadow present y/n | One light story batch-wide; warm shadow `#311512`/`#39160A` ~30% baked, contact `#38170D` ~20%; never grey/black shadow; contact shadow under every grounded prop | Grey/black shadow, missing contact shadow (floating), mixed light directions |
| 6 | Texture | Detail clusters per 64x32 diamond, smallest cluster px, flat-field share % | Grounds near-flat (grass base ~95% of green, stone ~87%) + sparse speckle; props/plants dense painterly micro-variation; new detail within ±30% cluster count, matched cluster size | Flat 3-colour props (C1/C2 failure), noisy sub-anchor clusters, gradiented ground field |
| 7 | Line | Outline px at game size, outline hex family, where line breaks | 1px outline at game size, `#4F2913` warm-brown family (plant `#563915`), no pure black; selout/breaks where anchor breaks (ground contact, lit top edges) | Black outline, 2px+ at game size, outline vanishing at 48px |
| 8 | Post-processing | Filter/bloom/vignette/grade settings, telegraph/VFX readability over grade | Minimal: nearest/no-filter pixel presentation; warm town light; any vignette/grade must keep ground/prop/character value bands + RED telegraph shape+colour readable; device look NOT RUN until POCO proof | Blur/bloom washing pixels, grade crushing value bands or hiding telegraphs, post used to fake style fit |
| 9 | Review | Beside-anchor strip y/n, scene mock game-size y/n, greyscale y/n, repeat 4x4 y/n, QC score per element | Numbered side-by-side vs real Cainos same scale + scene mock at 1x game size with Elyra scale + greyscale + repeat check; independent QC >=80, style-fit blocker, no element FAIL; user look verdict final | Judged alone/zoomed only, maker self-QC, QC 80+ with any element unmeasured |

How to use: maker fills the 9 rows with measured numbers on the style
sheet (hexes, px, %, counts — not adjectives); QC re-measures the same
rows from the files/proof and scores per element. A batch that cannot
fill a row is not ready to draw (elements 1–8) or not ready to send (9).

## Drawing order (per piece)

1. Silhouette on iso grid native (64x32 diamond; multi-tile
   props in whole tiles). Readable in pure black at game size first.
2. Flat masses in anchor ramp mids. No detail yet.
3. Form shading: top face lightest, front face mid, side/shadow step
   darkest; hue-shift each step. One light story for the whole batch.
4. Detail clusters at anchor density/size — edges and material breaks
   first (plank ends, stone corners, thatch rows), interiors last.
5. Outline/selout per anchor rule; break outline where anchor breaks it.
6. Contact shadow per anchor shadow rule, on its own layer.
7. Overhang where the anchor overhangs (grass, vines, roof eaves, rubble)
   to break the grid; collision stays on the grid.

Tiles additionally: design the edge motif first, test in a 4x4 repeat and
a 3x3 transition block before detailing; variants differ in detail, not
value/silhouette; move any high-contrast detail to a decal layer so
repetition does not lock the eye. Pick the autotile scheme (16 / 47-blob /
dual-grid) from engine support before drawing the family.

## Proof before sending (mandatory, no exceptions)

A batch is not sendable on a contact sheet of itself. Required proof:

1. **Side-by-side strip**: each new piece next to the closest real anchor
   prop, same scale, numbered. If a viewer can tell which is new by
   palette/outline/density alone, it does not fit yet.
2. **Scene mock at game size**: new pieces placed in a mock built from
   real anchor ground/props, at the game's actual camera zoom, with the
   character sprite for scale. Judge at 1x game size first, zoomed second.
3. **Greyscale check**: mock desaturated — ground/props/character value
   bands still separate.
4. **Repeat check** for tiles: 4x4 block, no visible seam or pattern lock.
5. Independent QC (maker never self-QCs) scores fit per piece:
   palette / outline / density / angle / scale / shadow / zoning.
   Below 90% overall, or any single axis failing, means redo before send,
   not send-and-hope. QC 100 claims on unmeasured batches are how C1/C2
   happened — QC must cite the style-sheet measurements it checked.

## Failure table

| Symptom | Cause | Fix |
|---|---|---|
| Flat, crude vs anchor | Detail density/cluster size unmeasured | Count anchor clusters per tile; redraw to count |
| Colours "close but wrong" | Approximated palette | Exact anchor hex ramps; measured extension only |
| Looks pasted on | No/wrong contact shadow, wrong front-face ratio | Anchor shadow rule + view-angle ratio |
| Too big/small in scene | Drawn off-grid, scaled after | Whole-tile footprints, character-relative heights |
| Graph-paper town | Everything grid-aligned, no overhang | Overhang decals, variants, edge breaks |
| Character lost | Ground/props in character value band | Re-zone values; mute ground saturation |
| Repeat pattern locks eye | One loud detail inside a tile | Plain variants + decal layer |

## Eclipsia override (authoritative)

- Anchor Cainos Basic palette/density, adapted iso 64x32 (ISO LOCK),
  clean soft palette. Raw store PNGs stay out of the public repo;
  measurements/hexes derived from them are fine to record.
- Environment only for M2 lane: no mobs/characters. Whole-sprite chibi
  cast, 1px outline at game size, RED telegraphs only, purple corruption
  accents, warm town light.
- Candidate ≠ done: validator/QC PASS + integration + user look verdict.
  User verdict is final; a rejected batch is redone, never integrated.
- No Pixel Snapper ever. No credit spend (PixelLab etc.) without exact
  cost + explicit approval; a configured key is not consent.
- Number every comparison image; show game size, not only zoomed.

<!-- eclipsia-2026-12-30-video-lessons -->
## Eclipsia video-lessons addendum (2026-12-30, authoritative)

**9-element style quantify:** every art batch fills/scores all 9
(perspective, resolution, colour, proportions, light/shadow,
texture, line, post-processing, review) with measured numbers vs
the Cainos anchor before drawing and again in independent QC;
any element FAIL or unmeasured caps the batch below sendable
(<90), user look verdict final. "Looks Cainos-ish" is not a claim.

**Perspective + depth:** high-angle three-quarter top-down, upright
characters, elliptical rings; measure anchor front-face px per tile
of depth (9-element #1) — iso diamond required, no top-down square, side-view props, or true
overhead. Depth is built, not hoped: Y-sort walk-behind, foreground
occluders that fade, background/parallax layer, value bands
(ground < props < characters), warm contact shadows, elevation
read by front faces + shadow, never by scaling sprites.
**Picturesque vignettes:** every area gets composed, screenshot-
worthy pockets (foreground frame / mid subject / background
landmark, off-centre subject, warm light pool) on or beside walked
routes — beauty the player passes through, never a blocked route,
never decoration that hides telegraphs/objectives. QC captures each
vignette at 1x game size; flat graph-paper dressing is a FAIL.
**Landmarks + loops:** a readable landmark visible at every route
decision (tower, shrine, great tree, gate); routes loop/shortcut/
rejoin with soft gates, no hard borders, no soft-locks; optional
branches pay out (loot/lore/shortcut) and rejoin the spine. Lost
player = missing landmark/sightline, fix that before adding walls.
**Tilemap:** Blazium TileMapLayer stack (ground / path / decal /
collision / Y-sorted props), 32px Cainos grid, terrain/autotile
edges, plain variants + decal layer against repeat-lock, overhang
decals breaking grid alignment; interiors match exteriors.
**Shape language:** Elyra = diamond/halo + soft scarf curves;
Briarford = rounded, warm, lived-in; corruption/Remnant = sharp,
fractured, angular; danger = RED shape+colour telegraphs only.
Silhouette must read at game size in greyscale before detail.

