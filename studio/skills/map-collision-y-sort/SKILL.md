---
name: map-collision-y-sort
description: Map collision and Y-sort correctness for Eclipsia Chapter 1 isometric 2:1 maps — TileMapLayer physics layers/masks, Y-sort origins at feet, footprint-diamond collision, occlusion fade, door-edge alignment, triggers, navigation vs collision separation, and proof-overlay verification. Use when a player walks through walls/roofs, renders over/under props wrongly, doors/triggers misfire, or a Briarford map is checked before integration. Owns collision/Y-sort truth; level-map-editors owns authoring, blazium-tilemap owns painting, blazium-navigation owns navmesh, art-qc owns scoring.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30", type: docs-only, domain: map-collision-ysort}
---

> **ISO LOCK 2026-12-30:** isometric true 2:1 Cainos-style, tile 64×32, day/night+static lights; bible `Eclipsia/studio/evidence/iso-lock-2026-12-30/`. Top-down wording below superseded where it conflicts.

# Map Collision & Y-Sort

> **Eclipsia locks win:** Chapter 1 / Briarford first, simple
> layout, Cainos-style isometric 2:1, 64×32 px tiles, ~48px
> native people, integer display scale. Candidate ≠ done.
> QC ≥80 = move on. Maker never self-QCs — independent QC
> scores, user look verdict is final. Device / FPS / touch /
> playtest proof is **NOT RUN** until run on the POCO X6 Pro 5G;
> an editor overlay is not device proof. Raw Cainos store PNGs
> stay out of the public repo.

## Purpose

Make the map's invisible truth match its visible art: the player
collides with exactly what looks solid, passes behind/in front of
exactly what the drawing implies, doors and triggers fire where
drawn, and NPC navigation agrees with collision — all provable
from one overlay screenshot set, not from "felt fine walking".

## When to use / when not

Use when: building/checking collision for a town, interior, or
route; Y-sort glitches (player over a roof, under a fence);
adding houses/props/trees; wiring doors, exits, triggers;
NPCs pathing through walls or refusing open ground.

Not this skill:
- `level-map-editors` — Tiled/LDtk authoring, layer conventions,
  export. This skill defines what the collision layer must mean.
- `blazium-tilemap` — painting cells/terrains natively;
  `blazium-tiled` — TMX import. Painting a wall tile ≠ collision.
- `autotile-terrain-transitions` — terrain edge correctness.
  A perfect autotile border can still have wrong collision.
- `blazium-navigation` — navmesh baking/agents API. This skill
  owns the nav-vs-collision *agreement*, not the bake mechanics.
- `blazium-2d-movement` / `blazium-input` — controller, speeds,
  touch. Collision shapes here; how the body moves is theirs.
- `settlement-design` / `level-design` — layout intent. This
  skill makes the built layout behave as intended.
- `art-qc` — scoring; this skill defines what to check.

## Collision layers & masks (TileMapLayer)

- One `TileMapLayer` per role: `ground` (no collision),
  `walls/props` (collision), `above` (roof/canopy, Y-sorted, no
  collision), `collision` (invisible authoritative shapes if
  used). Never infer collision from pretty tiles alone: either
  the TileSet physics layer carries shapes per tile, or an
  explicit collision layer does — declare which, per map.
- TileSet physics layers: assign collision **layer** (what the
  tile *is*) and **mask** (what it *detects*) deliberately.
  Project-wide layer table written down once, e.g.:
  1=world/static, 2=player, 3=npc, 4=trigger/interact,
  5=projectile. Tiles sit on `world`; player mask includes
  `world`; triggers detect `player` and collide with nothing.
  A tile on the wrong layer is invisible to the player body —
  the classic "walk through walls after import" bug.
- Shapes match footprints, not sprites: house collision =
  footprint diamond(s), tree = trunk base
  (~1 tile or less), fence = footprint edge, water/cliff = full diamond
  tile. Roof/canopy overhang never collides.
- Partial shapes (half-tile ledges, diagonal cliff edges) only
  where art shows that edge; a full-tile shape on a half-tile
  visual blocks invisible air and reads as a bug.
- Import check: Tiled/LDtk collision objects/IntGrid must land
  on the declared Blazium layer after import — verify in scene,
  not in the editor file. Re-imports can silently reset layers.

## Y-sort origins

- Y-sort compares **origin Y** (the sort point), not sprite
  centre or top. Rule: sort origin = feet / ground-contact line
  for people, mobs, props, trees, houses (footprint-centre anchor (characters: feet centre; houses: footprint centre, sort point defined in isometric-game-art),
  per `cainos-style-copy`). A 48px character sorts by feet Y;
  head Y sorting makes tall sprites pop over things behind them.
- Enable Y-sort on the parent container/layer that holds player
  + props + above-layer together; Y-sort on only one of them
  does nothing useful. Ground layer never Y-sorts (always under).
- Tall multi-tile objects (house, tree): one sort origin at the
  base/front wall line, whole sprite sorts as one unit. Splitting
  a house into per-row sprites to fake depth creates seams and
  wrong order at corners — use hidden collision rows instead.
- Same-Y tie-breaks: props on the same row as the player path
  (fences, stalls) need origin offset by a few px toward viewer
  or a declared z-index tiebreak; test walking along both sides.
- Shadows: ground shadows render under everything Y-sorted
  (child of ground or z below), never sort with the caster, or
  shadows will cover feet of things behind.

## Hidden rows north of houses ⚠ top-down history — iso: footprint diamond + occlusion fade (see ISO section)

High top-down houses are drawn taller than their footprint: the
roof/wall art extends north (up-screen) over tiles the player
could otherwise walk "behind". Without correction the player
walks up behind the house and is hidden by / drawn over the
roof wrongly, or clips through the back wall.

- ⚠ history only: hidden collision rows covering
  the tiles north of the house footprint that the art occupies
  visually — typically 1–2 rows behind the front wall line,
  matching roof depth. Invisible, authoritative, on `world`.
- The player may walk behind a house only where the map intends
  a real back lane; then art, Y-sort origin, and collision must
  all agree the lane exists (roof sorts over player, lane is
  visibly a lane). Accidental back lanes = FAIL.
- Same rule for trees (canopy rows), cliffs (face rows), tall
  props: collision covers the visual mass north of the base,
  Y-sort origin stays at the base.
- Document per building type: footprint diamond, occlusion fade,
  door cell. Reuse the template; don't re-derive per house.

## Doors SW/SE (iso)

- ⚠ history: doors south. Iso: door on SW or SE wall per ridge orientation, opening onto
  walkable ground, door cell itself non-colliding (or trigger),
  threshold tile walkable, no prop/fence blocking the step-out
  tile. Door wall follows ridge orientation (SW or SE).
- Door = trigger area (detect player) + interact/exit target,
  not a collision shape the player bumps into. Door swing/
  fade/loading is scene logic; this skill owns placement +
  reachability: spawn→door and door→street both walkable,
  checked on the overlay, not assumed.
- Interior exit mirrors exterior door position logic; player
  re-enters facing out door axis, one tile clear of the door trigger,
  so it does not instantly re-fire.

## Triggers

- Triggers (exits, quest zones, interact prompts, cutscene
  starts) are `Area2D`-style detectors: mask = player layer,
  layer = trigger, collide with nothing, never block movement.
- Size = the drawn threshold/zone, snapped to tiles; oversized
  triggers firing from behind a wall = FAIL. One trigger, one
  job, named `exit_<dest>`, `quest_<id>`; overlapping triggers
  need declared priority.
- Trigger proof: enter from every walkable side, confirm fire
  once, confirm no fire from the blocked side (through wall).

## Navigation vs collision

- Navigation (where NPCs *can* go) and collision (where bodies
  *stop*) are separate systems that must agree. Navmesh/nav
  tiles derived from the same authoritative collision data —
  never hand-painted separately, or they drift.
- Agent radius matters: a 1-tile door passable for the player
  may be impassable for an NPC agent with larger radius; check
  door widths against the largest agent that must use them.
- Nav must exclude footprint diamonds, water, cliff faces exactly as
  collision does; NPCs pathing behind houses through hidden
  rows = nav/collision disagreement = FAIL.
- Dynamic blockers (closed door, quest barrier) update both:
  collision shape toggled *and* nav rebaked/avoidance updated.
  One without the other strands or ghosts NPCs.
- Player-only areas (behind counters, trigger pads) are
  collision-legal but nav-excluded by design — declared, listed.

## Proof overlay contract

Before calling any map correct, produce overlay proof at game
size (integer scale, player sprite for scale):

1. **Collision overlay:** collision shapes/layer visible over
   art (debug draw or editor collision view), whole map +
   close-ups of each house type, door, tree, cliff, water edge.
2. **Y-sort walk:** screenshots/video frames of player north,
   south, east, west of a house/tree/fence — behind = hidden
   correctly, in front = drawn over, sides = no pop.
3. **Reachability:** spawn → every door/exit/quest point route
   marked or walked; sealed areas listed as intentional or FAIL.
4. **Trigger test:** each trigger fired from legal side, not
   fired from blocked side; results listed per trigger.
5. **Nav agreement:** nav overlay vs collision overlay compared;
   disagreements listed (must be zero or declared player-only).

Report PASS / FAIL / NOT RUN per item. Independent QC scores via
`art-qc` / map checks; ≥80 moves on, <80 fixes collision/Y-sort
truth (not art hacks). Maker never self-QCs. Candidate until QC
PASS + integration + user verdict; device/touch/playtest NOT RUN
until run on device.

## Workflow

1. Declare layer table + which layer carries collision truth.
2. Place footprint diamonds + occlusion-fade layers from building templates;
   door-edge alignment, thresholds clear.
3. Set Y-sort origins (feet/base) and container Y-sort; shadows
   under.
4. Wire triggers (detect-only) and derive nav from collision.
5. Produce proof overlay set; fix disagreements at the source
   (shape/origin/layer), re-proof.
6. Hand to independent QC with overlays + reachability list.

## Elevation / height (2026-12-30, user: "Add some hight to the world")

Full spec: `~/workspace/your_files/briarford-height/CH1-ELEVATION-SPEC.md`
(candidate; Gate 1A 0/18, device NOT RUN). The world is not flat:
every Ch.1 area has ≥2 readable levels, landmarks on high ground,
and level changes only via drawn connectors. This skill owns the
collision/Y-sort truth of height; `autotile-terrain-transitions`
owns cliff-edge masks.

- **Elevation is data:** integer `E` (Ch.1 E0–E3) per cell in the
  authoritative `collision_elevation` IntGrid, with connector /
  drop / bridge-deck flags. Collision, nav, Y-sort, triggers all
  read it; art painted from it. Art/`E` disagreement = art bug.
  Adjacent walkable ΔE ≤1 at a connector, ≤2 stacked cliff, never 3.
- **Legal steps only:** ΔE=0, a declared connector (stairs/ramp
  both ways, bridge deck = bank `E`), or a marked drop ledge
  **down only** (ΔE 1–2, landing + 1 tile clear, return route in
  area). No diagonal corner-cutting across cliff corners. NPCs use
  stairs/ramps/bridges, never drops unless scripted; nav derives
  from the same grid — nav/collision disagreement at a cliff = FAIL.
- **Cliff collision:** face + lip cells solid both sides except
  connector mouths; collision shapes match footprint diamond/face, not lip highlight.
  Doors open onto their own terrace, never onto face/stair cells.
  Triggers live on one level, never fire through a face.
- **Y-sort = unlifted feet/anchor screen-y, elevation tie-break only:**
  within band; never sprite centre/top, never scale by level.
  Stair/ramp sort `E` interpolates by connector progress (no pop);
  bridge-deck actors always over underpass actors; cliff faces are
  fixed `cliff_face` layer, not sorted actors; lip props sort in
  upper band, base props in lower; contact shadow stays on the
  actor's own level, never across a face.
- **Layer stack:** `parallax_far` → `ground_low` → `cliff_face` →
  `ground_high` → `stairs_ramps` → `props_ysort` → `foreground`
  (occluders fade when player behind/under; tween ends at rest,
  killed on exit, never moves collision) → `collision_elevation`
  (truth). Repeat ground/cliff pair per level band on 3+ levels.
  Verify order + `E` grid in scene after Tiled/LDtk import.
- **Readability:** SW/SE cliff faces ΔE 32px/level (candidate, user
  verdict on Briarford proof), lip highlight SE/SW faces, value bands
  top > face > base AO (warm browns, no pure black), stair mouths
  worn/light and never covered, greyscale-at-game-size test, RED =
  telegraphs only (never cliff warning paint).
- **Proof additions:** `E`-grid overlay; every connector walked
  both ways (drops down only); every face bumped both sides;
  Y-sort walk at lip/stairs/bridge over+under; drop-landing return
  routes; PASS/FAIL/NOT RUN per item, independent QC.

## Pitfalls

- Collision painted on visual layer / wrong physics layer after
  import → walk-through walls.
- Y-sort origin at sprite centre/top → popping over roofs/trees.
- No occlusion fade → player disappears behind houses; or footprint diamond too deep blocks street.
- Roof/canopy carrying collision → invisible walls in open air.
- Door blocked by its own trigger/shape, or exit re-firing on
  re-entry.
- Triggers that collide, or fire through walls.
- Nav hand-painted apart from collision → NPCs in walls, or
  refusing open doors (agent radius).
- Shadow sorting with caster; ground layer Y-sorted.
- "Walked it once, felt fine" as proof — no overlay, no QC,
  device NOT RUN = candidate, always.

## Output contract

- Layer/mask table + collision-truth declaration per map
- Building templates used (footprint diamond/occlusion/door edge)
- Proof overlay set: collision, Y-sort walk, reachability,
  trigger results, nav-vs-collision comparison
- PASS/FAIL/NOT RUN per item; independent QC score;
  device/playtest status stated honestly

## Iso video lessons (2026-12-30)
Footprint/grid-first, layer split base/canopy/roof, invisible grid decals, verticality districts, 2:1 discipline. Bible: Eclipsia/studio/evidence/iso-lock-2026-12-30/ISO-CAINOS-STYLE-BIBLE.md §8.

## ISO collision/Y-sort (user 2026-12-30, supersedes top-down)

True 2:1, tile 64×32, ΔE 32px. Collision = footprint diamond(s),
never sprite/roof bounds; Y-sort key (unlifted anchor screen-y, elevation tie-break);
stairs/ramp/bridge only level connectors, travel-axis entry, no
cliff side-entry/fall; bridge deck over water; occlusion fade for
walls/roofs/canopy when player NE/NW behind, roof/canopy separate
layer with wall-top cap beneath. Door bottom on footprint edge,
path/steps meet door vertex. Anchors reserved door/sign/smoke/
laundry/lamp/window/chimney. Proof overlays: footprint, elevation,
connectors, Y-sort walk-behind, day/night static-light pools
(≤8 real lights). Independent QC ≥80, style-fit blocker in art-qc.
