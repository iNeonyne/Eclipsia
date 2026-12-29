---
name: interior-scene-design
description: Design Eclipsia building interiors — inn, smithy, shop, sanctuary — that read instantly, play cleanly, and match Cainos exteriors. Use when laying out or redressing any interior room, recolouring Epic Interiors pieces to Cainos ramps, placing doors/exits, furniture collision and Y-sort, or warm interior lighting. Owns interiors only; settlement-design owns the town, cainos-style-copy owns style/palette, level-design owns the critical path.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Interior Scene Design

Purpose: an interior the player understands in two seconds — what this
place is, where to go, who to talk to, how to leave — dressed in the same
muted Cainos world as the street outside, never a pasted-on asset pack.

Candidate ≠ done: independent QC ≥70 + integration in-scene + **user look
verdict** (final). Maker never self-QCs. Chapter 1 NOT READY until
verdicts land; a pretty room mock is a candidate, not a finished room.

## When to use / owns / does not own

- **Use:** inn / smithy / shop / sanctuary (and any Chapter 1 interior)
  layout, redress, recolour, door/exit placement, furniture collision,
  Y-sort, warm lighting, interior proof/QC.
- **Owns:** room function legibility, interior layout, Epic Interiors →
  Cainos recolour, interior collision/Y-sort rules, interior lighting.
- **Does not own:** town layout, districts, building placement
  (`settlement-design`); palette ramps, outline, scale, house geometry
  (`cainos-style-copy` — obey it, never re-derive it here); critical
  path, quest routing, encounter pacing (`level-design` — interiors
  serve the path, they do not reroute it); engine wiring
  (`blazium-tilemap`, `blazium-nodes-scenes`, `blazium-navigation`).

## Eclipsia locks (non-negotiable)

- **Style anchor:** Cainos Pixel Art Top Down – Basic, muted tier.
  Basic palette + Village geometry outside; inside, the same value band:
  body luminance **L47–L146**, warm neutrals (hue 37–51°), olive greens
  (57–62°), no pure black/white, no saturated red/blue, **RED =
  telegraph only** (never decor).
- **Scale:** tile 32×32, human ~21×48px native, author native, display
  integer 2×/3× only. Interior door = exterior door family: ~1 tile
  wide × 1.5–2 tiles tall. Never mix the retired ~150px tier indoors.
- **Perspective:** high top-down, south-face dominant. North wall shows
  its face (the tall interior wall); side walls are narrow 8–10px
  strips; south wall is cut low / implied so the room is readable.
  No isometric diamond, no side view, no true overhead.
- **Outline** 1px native `#4F2913` family, never black. **Shadow** warm
  brown `#39160A` ~30% baked / contact `#38170D` ~20%, soft edge, under
  every grounded prop. No shadow = floating = FAIL.
- **Downloaded assets default + small edits** (recolour inside ramps,
  flip, sign/awning/planter-style swaps); custom generation only where
  no downloaded piece fits. Name base pack + licence per asset.
  **Raw store PNGs never commit to the public repo, never send to M2,
  never feed to an image model.** Hexes/measurements are fine.
- Final game is 2D high top-down. No 3D interior blockouts as art proof.

## Epic Interiors recolour — the clash fix

Epic Interiors (RafaelMatos, **not Cainos**) clashes by default:
red-brown floors, near-black outlines, brighter/higher-saturation
furniture. Used raw beside Cainos Basic it reads as a different game.
**Never place an Epic piece unrecoloured. Never sample Epic colours for
exteriors.** Recolour is a palette remap, not a filter:

1. **Census first:** list the piece's colour clusters (floor, wall,
   wood, cloth, metal, outline) with counts. Map cluster → Cainos ramp
   step by **value order**, preserving the piece's light/shadow steps
   (adjacent steps 6–12 L), changing hue/saturation to the ramp.
2. **Remap table (target ramps from `cainos-style-copy`):**

   | Epic cluster | Cainos target |
   |---|---|
   | Near-black outline | `#4F2913` family, 1px, softened `#5A3B27` inside |
   | Red-brown floor planks | Wood props ramp `#4F2913 → #5B3923 → #644630 → #765B3C → #836A4D → #957D5D`, floor body in the mid steps, seams darkest |
   | Bright plaster / cream wall | Wall ramp `#5F554C → #665F58 → #676159 → #6C675F → #767469 → #868579 → #94928B`; no cream above L146 |
   | Stone / hearth / forge | Stone `#645E52 → #747065 → #7B766E`, base `#878579`, light to `#A2A09A` |
   | Path/dirt/rug neutrals | `#7C7B6E → #807F72 → #878679 → #8D8B83 → #939189` (rug pattern = value steps, not new hues) |
   | Leaf / plant / herb | Leaf `#575112 → #606215 → #6B6D17 → #76761E → #807F23 → #888431` |
   | Lantern / candle glow accent | Tiny accent only, e.g. `#C6A740`; glow is light, not body colour |
   | Saturated cloth (red/blue) | Desaturate into warm neutrals or approved accent exceptions only (Elyra purple `#6B3FA0` family, tiny area) |

3. **Palette-lock** to the exact ramps (Unfaker; Pixel Snapper free CLI
   for cluster cleanup if needed — Snapper palette mode dulls, lock via
   Unfaker). Manual cluster cleanup after: binary alpha, isolated px,
   1px outline, bottom-centre anchor.
4. **Check the seam:** place the recoloured piece on Cainos floor/wall
   beside a Cainos prop at native size. If it still pops (too bright,
   too red, outline too dark), the value band is wrong — fix values,
   do not add detail. Greyscale proof must show one value family.
5. Record the mapping per pack piece so variants reuse it; a second
   room must not drift to a second recolour.

## Room layout — function visible at a glance

Rule: **entry → focal function → service point**, readable from the
door. The room's job is the biggest, warmest, most central dressed
cluster; storage/clutter supports it, never competes with it.

- **Inn:** common room first — hearth (focal, north wall), long tables
  + benches centre, counter/bar with innkeeper station to one side,
  stairs or door to beds; beds in a side/back room, not the common
  room. Signs of life: mugs, stools, rug, notice board, plants.
- **Smithy:** forge + chimney (focal, north wall, warm light source),
  anvil in open floor in front of forge with clear swing space around
  it, quench barrel beside anvil, workbench + bellows flanking,
  weapon/tool rack on wall, ore/coal sacks in a corner. No beds, no
  dining clutter — heat and work only.
- **Shop:** counter across the room dividing customer floor (south)
  from keeper + stock (north); shelves/crates/barrels behind counter
  showing the goods type at a glance; one display table on customer
  side; keeper station behind counter facing the door. Player never
  needs to walk behind the counter to shop.
- **Sanctuary:** altar/shrine (focal, north end, centred on the entry
  axis), pews/benches in two banks with a clear centre aisle from door
  to altar, candles/lanterns flanking the aisle, quiet side corners
  (offering table, plants). Symmetry sells sacred; break it only with
  small lived-in details.

Layout rules for every room:

- **Circulation:** main aisle ≥2 tiles wide from entry to service
  point; secondary gaps ≥1 tile; no furniture maze, no dead-end pocket
  with nothing in it, no blocking the door swing/landing tile.
- **Density:** no empty ground bands (user: town "way too empty" —
  same indoors). Dress walls and corners: rugs, crates, barrels,
  shelves, plants, wall hangings, floor decals. But routes, the
  service point frontage, and any telegraph space stay clear.
- **Stations:** NPC standing spot faces the entry/aisle, behind their
  counter/anvil/altar, with 1 tile of clear floor in front for the
  player to stand and talk. Never park an NPC in a doorway or aisle.
- **Footprints:** whole/half-tile, bottom-centre anchor, feet/prop
  bottom on the ground line. Tall pieces (shelves, racks, hearth)
  against the north/side walls so they never hide the player.
- **One room, one job.** A second function gets a door and its own
  room (inn beds, shop stockroom), not a corner of the main room.

## Doors and exits

- **Entry door on the south wall** (or the wall matching the exterior
  door side), centred on the main aisle where possible; exit mat /
  threshold tile + light spill marks it as the way out. The player
  must never hunt for the exit.
- Door bottom on the ground line, path/rug meets the door, landing
  tile inside is empty of collision and NPCs.
- Interior doors (to beds/stockroom) on north/side walls, same door
  family, visibly secondary (smaller dressing, no exit mat).
- Spawn/transition point just inside the door, facing into the room
  (north), never facing a wall or inside furniture collision.
- Windows small (~16×16 native, four-pane, muted glass, never bright
  cyan/white) on north/side walls; window light agrees with exterior
  time of day. No window on the cut south wall.

## Collision and Y-sort

- **Collision = footprint:** walls, hearth/forge, counter, tables,
  shelves, beds, racks, barrels/crates block their footprint tiles.
  Rugs, floor decals, light pools, exit mat: no collision.
- Collision stays on the grid even where art overhangs (shelf top,
  hanging sign, hearth mantel may overhang north only).
- **Y-sort origin at feet / prop bottom.** Player walks behind tall
  props (counter, shelf, hearth) and in front of north-wall dressing;
  table-height props sort by their bottom edge so the player can pass
  both sides without popping.
- Test the sort by walking the full loop: entry → service point →
  around every tall prop → exit. Any pop, clip-through, or hidden
  player = FAIL, however good the still looks.
- Keep a clear interaction tile in front of every usable thing
  (counter, anvil, altar, bed, notice board); interaction prompt range
  must not require standing inside collision.

## Lighting — warm, pooled, readable

- **Warm sources, pooled light:** hearth/forge (strongest, flicker
  subtle), lanterns/candles (small pools), windows (cool-neutral
  contrast, muted). Light falls as soft warm pools on floor/wall —
  value lift inside ramps, not white/yellow wash over everything.
- Ambient stays in the Cainos value band: corners darker (warm brown,
  never black/blue-grey), focal function brightest. The service point
  and exit are always readable; darkness never hides collision edges.
- Contact shadows stay under props even inside light pools; baked
  shadow direction agrees across the room (wider east/south).
- Sanctuary: candle pools + altar glow, calmer and dimmer than inn;
  smithy: forge glow dominates, rest falls off; shop: even, bright
  enough to read goods; inn: hearth warmth centre, corners cosy-dark.
- No saturated coloured light (no red/blue wash). Corruption purple is
  a story exception, desaturated, and never in a safe Chapter 1 room
  unless the scene says so.

## Workflow

1. **Function brief:** room job, focal cluster, service point, NPC
   station, entry/exit, second rooms. One line each; if the job needs
   two sentences, split the room.
2. **Grey layout:** floor/wall tiles + footprint blocks at native tile
   size; walk the aisle widths on the grid before any dressing.
3. **Recolour pass:** census → remap → palette-lock → seam check for
   every Epic (or other-pack) piece (above). No raw pack piece enters
   the scene.
4. **Dress:** focal cluster → service point → wall dressing → clutter
   vignettes → decals/rugs. Density check: no empty band >2 tiles.
5. **Collision/Y-sort/lighting pass**, then the walk-loop test.
6. **Proof** (below) → independent QC → user verdict. Key room first
   (inn common room), verdict, then repeat the recipe for the rest;
   no mass-producing four interiors before the first verdict.

## Proof

Numbered proof set, judged at game size first:

- Scene mock 1280×720 at declared integer scale (2×/3×), player
  sprite in room at the service point and at the door.
- Native 1× crop of focal cluster + one recoloured piece beside a
  Cainos prop (seam check), greyscale version (one value family).
- Layout overlay: collision tiles, Y-sort origins, aisle widths,
  door/exit + spawn marked.
- Walk-loop evidence: entry → service → around tall props → exit,
  no pop/clip (capture or recorded test result; NOT RUN if not run).
- Provenance list: pack + licence + recolour mapping per piece.
  Raw store art stays out of repo/proof commits (DO-NOT-COMMIT).

## QC — sendable bar (≥70, no FAIL)

Independent QC scores /100; **≥70 and zero FAIL items** to show the
user. Maker never self-QCs; candidate ≠ done until user verdict.

| Area | Weight |
|---|---|
| Function legibility (job/focal/service readable from door) | 20 |
| Cainos fit (recolour in ramps, value band, outline, shadow) | 25 |
| Layout/circulation (aisles, stations, density, no empty bands) | 20 |
| Doors/exits/collision/Y-sort (walk-loop clean) | 20 |
| Lighting (warm pools, readable exit/service, no wash) | 15 |

FAIL regardless of score: unrecoloured Epic piece; black outline or
pure black/white body; exit not findable; blocked aisle/door landing;
Y-sort pop or player hidden; NPC unreachable; raw store art committed
or sent; mixed scale tier; RED decor.

Checklist:

- [ ] Job readable in 2s from entry; focal cluster biggest/warmest
- [ ] Every piece recoloured to Cainos ramps, L47–L146, warm neutrals
- [ ] Outline `#4F2913` 1px, warm contact shadow under grounded props
- [ ] Aisle ≥2 tiles, gaps ≥1, stations face entry, density no voids
- [ ] Exit obvious (mat/threshold/light), spawn faces into room
- [ ] Collision = footprint, rugs/decals free, interaction tiles clear
- [ ] Y-sort walk-loop clean, tall props never hide player
- [ ] Warm pooled light, corners warm-dark, service/exit readable
- [ ] Proof numbered at game size + greyscale + overlay + provenance

## Pitfalls

- **Raw Epic Interiors dropped in** — red-brown floor + black outline
  clash instantly; recolour is the job, not an optional polish.
- **Filter instead of remap** — a warm tint over Epic colours keeps the
  wrong values; map clusters to ramp steps by value order.
- **Pretty but unreadable** — clutter everywhere, no focal cluster,
  player cannot tell smithy from shop. Function first, dressing second.
- **Furniture maze / 1-tile main aisle** — feels broken on touch;
  widen before dressing, not after.
- **Tall props mid-room** — hide the player, break Y-sort; tall goes
  to north/side walls.
- **South wall built tall** — hides the room; cut it low/implied.
- **Light wash** — yellow overlay flattening values and hiding
  collision; pool the light, keep the value band.
- **Clone rooms** — four interiors with identical dressing; vary small
  edits (rug, sign, clutter, window count), keep the recipe.
- **Self-QC / candidate called done** — independent QC ≥70, then the
  user's look verdict decides.
