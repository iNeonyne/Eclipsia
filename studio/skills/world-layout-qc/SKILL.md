---
name: world-layout-qc
description: QC checklist for Eclipsia world, region, town and city layout/design — Lynch paths/edges/districts/nodes/landmarks, burgage plots, loops and golden path, vignettes and town functions, density/no-empty-ground, tall-sprite hidden rows, NPC anchors, and settlement scale hierarchy. Use to review Briarford or any Chapter 1 map/town plan, greybox, screenshot or in-engine scene before showing it, when a town reads empty/cloned/symmetric/confusing, or when teaching M2/town maker the layout bar. QC only, not generation: settlement-design owns settlement logic, level-design owns critical path/gating/pacing, world-map-generators owns Azgaar/Watabou reference, cainos-style-copy owns art style, independent-qc owns QC method.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# World Layout QC

User order 2026-12-30: "Make qc for world layout and design."
Reviewer is named **QC** only. Maker never self-QCs (see
`independent-qc` for method/evidence contract; this skill owns the
layout axes and thresholds).

Candidate ≠ done. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final
art 0 until integration + device proof + **user verdict** (final).
Layout QC PASS means "move on to next lane", never "final town".

## Move-on bar (user, 2026-12-30)

- **QC ≥70/100 = move on.** Do not loop perfection below the user's
  bar; record defects, fix in integration/next cycle.
- **<70 = redo** the failing axes, then re-QC changed + regression axes.
- **Blocker = FAIL at any score:** softlock/unreachable required door,
  quest NPC, gate or objective; required path/door hidden behind a
  roof; dead-end golden path with no door/secret/reason; raw store art
  committed/sent; scale inflated past canon (village built as city);
  layout contradicts story spine/canon. Fix blockers before moving on.
- Unmeasured axis = **NOT RUN**, named in report, never blended into
  PASS. Device walk/FPS/touch, fresh-player wayfinding and user look
  verdict are NOT RUN until actually run on the POCO / by the user.
- Score from measurements (tiles, counts, widths, contrast), not
  vibes. "Looks lived-in / QC 90" with no counts = FAIL the QC itself.

## Inputs QC must have before scoring

Claim that can fail (which map, which version, greybox or dressed) ·
plan/graph or scene + 1280×720 game-size screenshot(s) numbered ·
tile size and character scale declared (Cainos native: 32px tile,
~48px human, display integer 2×/3×) · district list, golden path,
node/landmark list, NPC anchor table if claimed · what changed since
last QC (regression axes). Missing input = that axis NOT RUN.

Proof set: full-map overview + game-size screens at every node and
decision point + greyscale (path/landmark contrast) + collision/
walkable overlay if in-engine. Judge game size first, overview second:
a pretty overview that fails at 720p on phone is a FAIL.

## Scoring — 10 axes, 100 points

| # | Axis | Pts |
|---|---|---:|
| 1 | Lynch paths + edges | 15 |
| 2 | Districts + nodes | 10 |
| 3 | Burgage plots + frontages | 10 |
| 4 | Loops + golden path + branches | 10 |
| 5 | Landmarks + wayfinding | 10 |
| 6 | Vignettes + visible town functions | 10 |
| 7 | Density / no empty ground | 10 |
| 8 | Hidden rows, doors, street width | 10 |
| 9 | NPC anchors + lived-in life | 5 |
| 10 | Scale hierarchy + region fit | 10 |

Each axis: PASS / FAIL / NOT RUN + measured evidence + points.
Overall = sum. ≥70 and no Blocker = move on. Any axis FAIL is
recorded with owner + fix, even when overall moves on.

### 1. Lynch paths + edges (15)

Paths / Edges / Districts / Nodes / Landmarks (Kevin Lynch, as tile
rules — see research evidence below).

- [ ] **One path material** for ALL main routes, used for nothing
      else; a player can follow it without a minimap.
- [ ] Path-vs-grass lightness contrast **≥9/100** (measure hexes;
      greyscale proof still reads). Path/stone values too close =
      FAIL (known transition defect).
- [ ] Path **bends every 6–10 tiles**; no straight run of nothing.
      Widen where people stop (stalls, well, Hearth door), narrow at
      squeezes (ford, gate posts); cut corners, no graph-paper grid.
- [ ] Every path ends at a door, node, gate, secret or stated reason.
      Path into a wall / stairs or arch to nowhere = FAIL.
- [ ] Paths connect door-to-door; no disconnected plaza slabs,
      checkerboard dissolving into grass, or floating market clutter.
- [ ] **Edges 2–3 tiles deep** (briar hedge, river bank, orchard
      rows, graves rise) so a border reads as a reason, not a line.
      Soft borders only in Chapter 1: walk-out gaps kept, 0 hard
      invisible walls on the spine.

### 2. Districts + nodes (10)

- [ ] Each district = **one dominant ground + 3–4 props that appear
      nowhere else**, and its difference states in one line. Can't
      state it = merge it. Count districts built vs planned.
- [ ] Briarford reference set: Market Green (stone+stalls/crates),
      Craft Row SE (dirt+forge/coal/racks), North Homes
      (grass+gardens/laundry/woodpiles), Orchard & Ford S (soil
      rows+trees/washing stones), Shrine & Graves E rise (pale
      stone+shrines/banners), Hearth Quarter (warm stone+tables/
      smoke). New districts need a function (axis 6), not decoration.
- [ ] **Nodes = open space ~2× as wide as paths meeting there.**
      Chapter 1 has exactly two: Market Green + Alba's Hearth
      forecourt (well = sub-node). Extra plaza = scale creep, FAIL.
- [ ] District ground/prop change is visible at game size without
      reading a sign; greyscale still separates node from path.

### 3. Burgage plots + frontages (10)

Medieval market-town order without a grid — the fix for clone /
symmetric-arena towns (prior town QC 54–63 failures).

- [ ] Houses **front the golden path/street** with consistent
      frontage (custom house 192px = 6 tiles, cottage 160px = 5);
      equal-width plots, long strips running back.
- [ ] **Gardens/work yards behind** houses, **rear lane behind plots
      = the town loop** (axis 4). Side lanes at plot boundaries.
- [ ] Variety by small-edit variants + yard vignettes (roof value in
      ramp, awning, sign, planter, chimney side), **never identical
      silhouette clones** in a ring/row. Count unique silhouettes vs
      houses; all-same = FAIL.
- [ ] No arena/courtyard symmetry, no showcase layout: streets lead
      somewhere, plots differ by use (inn/smithy/shop/home readable
      from frontage + vignette, axis 6).

### 4. Loops + golden path + branches (10)

- [ ] **Golden path** (route most players take) is walkable end to
      end and stated in one line. Chapter 1 spine: Crater →
      Sanctuary/Dawnbrand → Resonance gate → Remnant → west road →
      Briarford Ford Gate → Market Green → Alba's Hearth. Order or
      geography contradicting canon = Blocker.
- [ ] Town has a **loop** (rear lane / ring street): player can
      circle without backtracking the same street; count loops and
      edges on the graph, report true numbers (prior plan claimed
      16 edges/9 loops, true was 14/7 — recount, never copy claim).
- [ ] Branches (Banner Shrine/graves, corruption pocket, Millow,
      Veywatch) **rejoin** the spine; optional branch reward/reason
      stated; no branch is a required-path softlock.
- [ ] Backtrack after objective is short or changed (visible
      consequence: market reopens, banners up); long empty re-walk
      = FAIL. Combat/telegraph space on the path stays readable
      (RED telegraph shape+colour, room to dodge).

### 5. Landmarks + wayfinding (10)

- [ ] Each landmark **one of a kind, tall, reserved colour/shape**,
      never cloned as decoration. Briarford: Ford gate posts, briar
      tree, shrine light, Hearth chimney smoke, east marble vista.
- [ ] **One landmark visible at every decision point** (junction,
      node exit, district entry) at game size — verify per junction,
      count covered/total.
- [ ] Landmark reads in greyscale silhouette, not colour alone;
      reserved colour is not reused on ordinary props/roofs.
- [ ] Signs point to real places; blank signposts = FAIL. First-time
      player can answer "where is the Hearth / gate / shrine" from
      any node without opening a map (playtest = NOT RUN until run).

### 6. Vignettes + visible town functions (10)

- [ ] **Functions visible or they don't exist:** water (well+ford),
      food (market+orchard+gardens), craft (smithy/repairer
      downwind SE, cart/water access), social (Hearth+Green),
      shrine/graves (dry east rise), defence (gate posts only, no
      city wall at village scale), storage (barn/granary near
      market), waste/animals (pens south, downwind). Each function
      has a building/vignette or is cut from claims.
- [ ] **Vignettes by role**, authored small groups against wall/road
      edge: smithy coal+rack+firewood; farm hay+cart+trough+fenced
      plot; inn tables+barrels+sign+smoke; stall crates+sacks+stool;
      home woodpile+laundry+planter+cat spot; ford washing stones+
      baskets+moored cart. Random scatter ≠ vignette.
- [ ] Placement rules, zero exceptions: never on walkable path width,
      never in front of a door/gate, never in water, NPC talk spot
      in front of each NPC kept clear, gate not blocked by cart/prop.
- [ ] Picturesque, not cluttered: vignette frames the route/view;
      centre populated **and** corners filled (prior dense-town QC
      fail was empty perimeter).

### 7. Density / no empty ground (10)

User verdicts: town "way too empty", "add more" — density is a
scored axis, not a taste note.

- [ ] Per 1280×720 screen: **no plain-grass run >4 tiles** without
      edge, prop, ground change or vignette. Measure longest run.
- [ ] ~**1 vignette per house frontage, 1 per stall**, edges dressed,
      corners filled; count props/vignettes per screen vs claim
      (dense candidate: 101 props, still QC 62 — count alone ≠ pass;
      placement + variety decide).
- [ ] Density never blocks routes, doors, talk spots or telegraphs;
      collision footprint = plot/prop base, roof overhang north only.
- [ ] Ground itself stays Cainos-flat (base+speckle, see
      `cainos-style-copy`); density comes from objects/edges, not
      noisy ground or transition cuts (visible tile cuts = FAIL,
      transitions QC 58 lesson).

### 8. Hidden rows, doors, street width (10)

Top-down specific: a 192–256px house hides **~2 tile rows north
(behind) it**.

- [ ] **Nothing important in hidden rows:** no paths, items, signs,
      turns, doors or NPC talk spots north of a tall house/tree.
- [ ] **Doors on south face only**, bottom on ground line, path meets
      every door; door ~1×1.5–2 tiles vs 48px human (door under one
      tile = FAIL, house QC lesson).
- [ ] Two house rows facing across a street: **street ≥4 tiles**, or
      north-row doors/paths vanish behind south roofs.
- [ ] Y-sort walk-behind works: player behind house/tree is hidden
      correctly, in front occludes correctly; no roof clipping the
      street, no clipped houses at map edge. In-engine check or
      NOT RUN — screenshot alone cannot PASS this.

### 9. NPC anchors + lived-in life (5)

Ambience fidelity only in Chapter 1 — no full simulation, no
clock-gated shops.

- [ ] Data rows exist: npc, anchor name, activity tag, priority
      **story > event > weather > routine**.
- [ ] **3 anchors per townsfolk** (home / work / Green-or-Hearth),
      fake offscreen movement; same person, same spot, same job each
      visit — consistency > wandering. 100 random wanderers = FAIL.
- [ ] Talk spot clear (axis 6), NPC scale matches doors/props (48px
      family), NPC not occluded by stall/roof at anchor.
- [ ] Visible consequence beats simulation: after Remnant, market/
      banners/NPC placement change is authored and checkable.
      Animals 2–3 cats/chickens at fixed sun/door spots.

### 10. Scale hierarchy + region fit (10)

- [ ] **Hierarchy correct, do not inflate:** Briarford = small market
      town, Millow = smaller village, Veywatch = post only. City
      wall, capital districts, second plaza, million-person logic =
      FAIL (scope lock: Chapter 1 playable slice, hook first 5 min,
      device proof before scale-up).
- [ ] Region logic: settlements at crossings/water, roads follow
      river/ford and ridge, not evenly spaced; river NW → ford West
      Entry → orchard south → SE fields explains why Briarford is
      here; corruption band NW explains why the west road matters.
- [ ] Walking distances sane at player speed: node-to-node and
      gate-to-Hearth timed in tiles/seconds, no 10-second empty
      straight (axis 1 bend rule), catchment = walking-day scale.
- [ ] Azgaar/Watabou used as **reference/seed only**
      (`world-map-generators`); playable town rebuilt Cainos-style,
      seed/settings recorded for anything kept. Paid map makers,
      city-builder realism, full NPC sim: push back, not Chapter 1.

## Report format (QC, every review)

```
World layout QC — <map/version> — <score>/100 — MOVE ON / REDO / BLOCKED
Chapter 1 NOT READY · Gate 1A 0/18 · final art 0 · candidate only
Axis scores: 1 paths/edges x/15 · 2 districts/nodes x/10 · 3 burgage x/10
  4 loops x/10 · 5 landmarks x/10 · 6 vignettes/functions x/10
  7 density x/10 · 8 hidden rows x/10 · 9 NPC anchors x/5 · 10 scale x/10
Per axis: PASS/FAIL/NOT RUN + measured evidence (tiles/counts/hexes)
Blockers: none / list with owner
Defects: Blocker/Major/Minor/Note, piece or tile coords, owner lane
NOT RUN: device walk/FPS/touch, fresh-player wayfinding, user verdict…
Regression: what previously passing layout was re-checked
```

Summarise for the user; do not dump useless report files in chat.
Show numbered game-size proof when asking for a look verdict.

## Failure quick-fix

Empty → vignettes by role + corners + edge dressing (axis 6/7), not
random scatter. Cloned/symmetric → burgage frontages + rear lane +
small-edit variants (axis 3). Lost player → one path material,
contrast, landmark per junction (axis 1/5). Pasted-on district →
dominant ground + exclusive props (axis 2). Hidden door/path →
move south, widen street ≥4 (axis 8). Dead town → NPC anchors +
visible consequence (axis 9). Too big → cut to hierarchy, park
never delete (axis 10). Transition cuts → organic edge motif,
repeat proof (see `cainos-style-copy` tiles).

## Teach M2 / town maker (send verbatim, keep updated)

> World layout QC bar: score ≥70/100 move on, <70 redo, Blocker
> (softlock, hidden required door/path, dead-end golden path, raw
> store art, village built as city, canon contradiction) fails at
> any score. Lynch tile rules: one path material only, contrast vs
> grass ≥9, bend every 6–10 tiles, widen at stops, edges 2–3 tiles
> deep soft borders, district = dominant ground + 3–4 exclusive
> props, nodes Market Green + Hearth only ~2× path width, landmark
> one-of-a-kind reserved colour visible at every decision point.
> Burgage plots: equal frontages on golden path (house 6 tiles,
> cottage 5), yards behind, rear lane = town loop, no clone ring,
> no arena symmetry. Golden path Crater→Sanctuary→gate→Remnant→
> west road→Ford Gate→Market Green→Hearth; branches rejoin; count
> true loops/edges. Vignettes by role (smithy coal/rack, inn
> tables/smoke, home laundry/woodpile), never on path/door/water,
> talk spot clear; every town function visible or cut. Density: no
> plain grass >4 tiles, 1 vignette per frontage/stall, corners
> filled, routes/telegraphs clear. Hidden rows: house hides ~2 rows
> north — nothing important there, doors south only, facing street
> ≥4 tiles. NPCs: 3 anchors home/work/Green, story>event>weather>
> routine, no clock-gated shops Ch1. Scale: Briarford town, Millow
> village, Veywatch post — do not inflate. Proof numbered 1280×720
> game size + overview + greyscale; QC independent, maker never
> self-QCs; candidate only, user verdict final.

## Evidence / sources

Applied research: `Eclipsia/studio/evidence/world-town-city-research-2026-12-30/README.md`
(Lynch tile rules, burgage, vignettes, hidden rows, NPC ambience,
scale sanity; sources 80.lv Dimopoulos, Lynch tile guide, Dekiro
vignettes, NPC schedule fidelity, burgage history — free text/
chapters only). Map plan: `studio/evidence/map-planning-azgaar-watabou-2026-12-30/`.
Prior layout failures this checklist encodes: town vignette QC 58
(too empty), dense 62 (empty perimeter, clones), assets-only remake
57 (mixed packs), Cainos-only 54 (no houses in Basic), Cainos+house
63 (best direction), transitions 58 (cuts) — independent QC review
2026-12-30, nothing PASS, final art 0.

## Eclipsia rule — Always Watabou (2026-12-30 02:46, user)
"Always Watabou": every settlement — Briarford, Millow, Veywatch, and all future
towns/cities — starts from a good Watabou natural roll used as
reference, adapted to Eclipsia canon and height/terraces, then
redrawn in Tiled in Cainos style. Never start from a grid/arena
skeleton layout. The old Briarford grid skeleton is superseded:
keep it as variant/history, do not delete it.
QC blocker: a settlement layout not traceable to a kept Watabou
natural-roll reference (seed/tags/export recorded), or built on a
grid/arena skeleton, fails at any score. Candidate only; Gate 1A
0/18; device NOT RUN; user verdict final.
