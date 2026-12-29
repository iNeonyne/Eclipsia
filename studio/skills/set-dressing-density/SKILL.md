---
name: set-dressing-density
description: Eclipsia set dressing and prop density — role vignettes (smithy/inn/home/stall), no plain grass run over 4 tiles, props never on path/door/water, corners filled, downloaded assets plus small edits in Cainos palette. Use when dressing Briarford or any Chapter 1 map that reads empty/plain/cloned, placing props, or fixing "too empty" QC. Owns making density; world-layout-qc scores it, cainos-style-copy owns style/palette/scale, settlement-design owns town logic.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Set Dressing & Density

Purpose: kill the empty-map read. A town is not houses on grass; it is
evidence of work and life between the houses — the smith's quench barrel
and coal pile, the inn's benches and barrels, laundry, woodpiles, carts,
planters. Density is authored in **vignettes by role**, measured in
tiles, and never allowed to block play.

## When to use

Dressing any Chapter 1 exterior/interior; a map/QC/user verdict says
empty, plain, cloned, symmetric, or "houses on a lawn"; placing props;
deciding where downloaded prop assets go and what small edits they need.
Not for layout/districts, not for art style itself, not for scoring.

## Owns vs adjacent

| This skill owns | Adjacent skill owns |
|---|---|
| Making density: vignettes, prop placement, spacing, corner fill, ground variation | `world-layout-qc` — scores density/no-empty-ground and blockers; QC only, never dresses |
| Which props, how many, exactly where (tile-level) | `cainos-style-copy` — Cainos palette ramps, scale (32px tile, ~48px human), outline/shadow, downloaded-assets + small-edits rule |
| Role read: does this cluster say "smithy" without a sign? | `settlement-design` — town logic: districts, functions, plot layout the dressing sits on |
| | `level-design` — critical path/gating; dressing must never fight it |
| | `tileset-style-matching` / `pixel-art` — general fit method / craft |

Boundary rule: "does it pass density?" → world-layout-qc. "Is this prop
on-palette/on-scale?" → cainos-style-copy. "What goes in this corner so
it stops reading empty, and where exactly?" → here.

## Density rules (measurable)

1. **No plain grass run > 4 tiles.** Scan rows and columns: any run of
   5+ consecutive plain-grass tiles (no prop, path, fence, flower/grass
   tuft cluster, dirt patch, stone, shadow-casting object) is a defect.
   Break it with ground variation first (tufts, dirt, stones, path
   spur), then a prop if the role supports one. Same rule indoors:
   no 5+ tile run of bare floor.
2. **Corners filled.** Every building corner, fence corner, plot corner
   and map-edge corner gets something: barrel, crate stack, planter,
   bush, woodpile, signpost. Bare 90° corners are the loudest "unfinished"
   tell in top-down. Corner fill must not narrow the path below rule 4.
3. **Every building front has a vignette** (below). A door opening onto
   plain grass = undressed, whatever the rest of the map does.
4. **Placement never on path / door / water.** No prop, and no prop
   collision, on: path tiles, door tile + 1 tile in front of door
   (door swing/talk spot — see `npc-routines-anchors`), bridge/ford
   tiles, water tiles (except designed dock/boat/mooring pieces),
   NPC talk spots, quest/objective tiles, golden-path pinch points.
   Visual overhang (roof, awning, tree canopy) may cross; collision
   and ground footprint may not.
5. **Path clearance kept.** Dressing never narrows a walkable route
   below 2 tiles (1 tile only for designed alleys/shortcuts), never
   creates a dead-end pocket with no door/secret/reason, never hides a
   required door/path behind a tall sprite.
6. **Vary, don't clone.** Same prop 3+ times in view needs variation:
   flip, recolour inside Cainos ramps, different cluster partner,
   different rotation where the asset allows. Rows of identical barrels
   at identical spacing = cloned read, FAIL the vignette.
7. **Density gradient.** Densest at Market Green / inn / smithy /
   stalls, medium on residential fronts, sparse-but-not-plain at town
   edge/fields. Uniform density everywhere reads as noise; empty centre
   with dressed edges reads as broken.

## Prop vignettes by role

A vignette = 3–7 props clustered to tell one job/story, placed as a
unit, then varied per instance. One lonely barrel is not a vignette.

| Role | Vignette contents (pick 3–7, vary) | Placement |
|---|---|---|
| **Smithy** | Anvil/forge glow, quench barrel, coal/ore pile, weapon/armour rack, grindstone, crate of ingots, chimney smoke source | Beside/front-side of smithy, work anchor adjacent; hot/bright accent small, inside palette |
| **Inn** | Benches + table, barrel cluster, hanging sign, lanterns, hitching post/trough, crates, planter | Front terrace edge, clear of door + talk spot; dusk social anchor nearby |
| **Home** | Woodpile, planter/flower box, laundry line, bench, water butt, garden patch/fence, cat spot, stacked firewood + axe stump | Front garden strip / side wall; each home varies (garden vs woodpile vs laundry lead) |
| **Stall / market** | Counter + awning, crates of goods, sacks, scales, stool, banner/bunting, stacked baskets | Market Green edge facing in; goods colour accents small; stall front = talk spot, keep clear |
| **Well / Market Green centre** | Well, benches ring, notice board, lantern posts, planters, crates | Centrepiece, paths radiating kept clear; social anchors at benches |
| **Farm / field edge** | Hay bales, cart, fence run + gate, scarecrow, tool lean-to, sacks | Field boundary, not in crop rows' walk lines |
| **Shrine / gate** | Lanterns, offering bowls, banner poles, stone markers, planters | Flanking, symmetric-ish allowed here only (ritual read), path centre clear |
| **Alley / back lane** | Crates, barrels, rubbish sacks, broken cart, puddle/dirt | Against walls, route still ≥1–2 tiles and readable |

Interior equivalents: hearth + table + stools + shelf (home), counter +
shelves + barrels + menu board (inn/shop), forge + rack + quench
(smithy). Same >4-tile bare-floor rule, same door clearance.

## Assets: downloaded + small edits, Cainos palette

- **Downloaded assets default** (Cainos Basic/Icon Pack, approved free
  style-fit packs), **small edits for variants**: recolour inside
  Cainos ramps, flip, awning/sign/planter swaps, integer scale only.
  Name base pack + licence per prop set. Raw store PNGs never committed
  to the public repo, never sent to M2, never fed to an image model.
- **Custom-fit generation is the exception**, only where no downloaded
  piece exists/fits (per `cainos-style-copy` source rule).
- **Cainos palette lock**: Basic tier values on Basic terrain (muted
  olive/warm-grey/dark-brown, body L47–L146); no cream/bright-tan/
  saturated accents pasted from brighter packs without recolour into
  ramps. One small accent per vignette max (forge glow, stall goods,
  flowers) — accents everywhere = noise, accents nowhere = drab.
- Scale/footprint: whole/half-tile footprints, bottom-centre anchor,
  Y-sort origin at base, collision = footprint. Tall props (trees,
  signposts, lantern posts) checked for hidden rows behind them.
- Shadows consistent with Cainos direction/length; a prop with no
  shadow or wrong-direction shadow reads pasted-on at game size.

## Workflow

1. **Scan first**: overlay grid, mark plain runs >4 tiles, bare corners,
   undressed fronts. Count defects — that count is the work list.
2. **Role map**: label each building/plot role (smithy/inn/home/stall/…)
   and assign its vignette type; no role = no vignette = fix the role
   map with settlement-design first.
3. **Place vignettes** front-by-front, then corners, then ground
   variation to break remaining >4 runs, then Market Green/centrepiece.
4. **Clearance pass**: walk every path/door/talk spot/golden path;
   remove/move anything violating never-on-path/door/water or
   clearance. Collision checked in scene, not just visually.
5. **Clone pass**: screenshot at game size, hunt repeats; flip/recolour/
   re-cluster until no 3 identical in view.
6. **Proof + independent QC**: 1280×720 game-size screenshots (centre,
   a residential front, smithy/inn/stall), defect counts before/after.
   world-layout-qc scores; maker never self-QCs.

## Eclipsia locks

- **Chapter 1 first, simple layout, Cainos style anchor.** Density
  serves the playable slice; no dressing pass may delay/block Gate 1A
  playability, and no prop may block a required route/objective.
- **QC ≥70/100 = move on** (world-layout-qc scores density; <70 redo
  failing axes). Blocker at any score: prop blocking required
  door/path/quest tile, required door hidden behind tall sprite, raw
  store art committed/sent.
- **Maker never self-QCs.** Independent QC named **QC** only.
- **Candidate ≠ done.** Done = QC PASS + integration + user look
  verdict. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0
  until verdicts land. "Town too empty" was a user verdict — density
  proof is shown at game size for the next verdict, not asserted.
- **Device NOT RUN** until run on the POCO X6 Pro: FPS/overdraw with
  full dressing, touch navigation around props, readability at device
  size are NOT RUN, never blended into PASS.
- Downloaded-assets + small-edits default; generation exception only;
  Cainos palette/scale per `cainos-style-copy`.

## Pitfalls

- Sprinkling single props evenly ("one barrel per 10 tiles") — still
  reads empty, now with litter. Cluster into vignettes; leave designed
  breathing space on paths/green, break only plain runs.
- Dressing the screenshot, not the map: dense centre, bare edges/corners
  the player walks through. Scan the whole walkable area.
- Props on path/door/water or narrowing routes — pretty softlock.
  Clearance pass is not optional.
- Clone rows: identical crates/barrels/planters at identical spacing.
- Palette tourists: bright Village/Epic pieces dropped onto Basic
  terrain unrecoloured; saturated accent in every vignette.
- Tall props hiding doors, NPCs, or the path behind them (hidden rows).
- Over-dressing: every tile filled, no rest for the eye, golden path
  unreadable, FPS/overdraw cost on device. Density gradient, not max.
- Generating a bespoke prop where a downloaded piece + small edit fits.
- Scoring your own density. Maker ≠ QC.

## Proof required

- Before/after defect counts: plain runs >4 tiles, bare corners,
  undressed fronts (target 0 / 0 / 0 in dressed area, or named exceptions).
- Game-size (1280×720) screenshots: Market Green centre, smithy + inn +
  stall vignettes, one residential front, one formerly-plain run fixed.
- Clearance statement: paths/doors/talk spots/water checked in scene,
  collision = footprint, no required route narrowed/blocked.
- Asset list: base pack + licence + small edits per prop set; palette
  tier declared.
- Independent QC score ≥70 or blocker list; device/FPS/readability
  explicitly NOT RUN until run.
