# World / town / city making — Briarford applied research
2026-12-30. Candidate plan only. Chapter 1 NOT READY, Gate 1A 0/18, final art 0.
User rules in force: Cainos-only map art + custom-fit house exception, downloaded
assets + small edits, QC >=70/100 move on (no perfection loops), user verdict final.

## Already covered — push back, do not redo
- Azgaar (region) + Watabou (town grain) free reference method: done,
  `evidence/map-planning-azgaar-watabou-2026-12-30/`. Spine Crater→Sanctuary→
  gate→Remnant→west road→Ford Gate→Market Green→Alba's Hearth; branches rejoin;
  river/ford explains town; soft borders only. Live generation still NOT RUN.
- Settlement-design skill (10 principles, typologies) + level-design skill
  (golden path, loops, pacing, landmarks): installed, generic.
- Picturesque vignettes, landmarks/loops, 9-element style QC, picturesque
  density complaint ("way too empty"): already in workflow/cycles.
- Paid map makers (Wonderdraft/Inkarnate/Canvas of Kings), city-builder
  realism (Cities Skylines/Foundation), million-person capital / World Anvil,
  full NPC simulation: NO for Ch1 slice. Scope lock wins.

## New useful findings applied to Briarford

### 1. Lynch 5 elements, as tile rules (measurable)
Paths / Edges / Districts / Nodes / Landmarks (Kevin Lynch, via game-town sources).
- Path: one ground material for ALL main routes, used for nothing else;
  lightness contrast vs grass >= ~9/100 or players lose it; bend every
  6–10 tiles (straight = 10s of nothing); widen where people stop
  (stalls, well, Hearth door), narrow at squeezes (ford, gate posts);
  cut corners; path never ends at a wall unless door/secret/reason.
- Edge: 2–3 tiles deep (briar hedge, river bank, orchard rows, graves rise)
  so it reads as a reason, not a line. Soft borders keep walk-out gaps.
- District: one dominant ground + 3–4 props that appear NOWHERE else.
  Briarford: Market Green (stone+stalls/crates), Craft Row SE
  (dirt+forge/coal/racks), North Homes (grass+gardens/laundry/woodpiles),
  Orchard & Ford S (soil rows+trees/washing stones), Shrine & Graves E rise
  (pale stone+shrines/banners), Hearth Quarter (warm stone+tables/smoke).
  If a district can't state its difference in one line, merge it.
- Node: open space ~2x as wide as paths meeting there. Market Green and
  Hearth forecourt are the only two Ch1 nodes; well = sub-node.
- Landmark: one of a kind, tall, reserved colour. Ford gate posts, briar
  tree, shrine light, Hearth chimney smoke, east marble vista. One visible
  at every decision point; never clone a landmark as decoration.

### 2. Burgage plots = order without grid (fixes clone/symmetric towns)
Medieval market towns: equal-width plots fronting main street, long strips
running back, rear lane behind plots, side lanes at plot boundaries.
Apply: houses front the golden path with consistent frontage (custom house
192px wide = 6 tiles, cottage 160px = 5), gardens/work yards BEHIND,
rear lane = the town loop. Vary roof/wall small-edit variants + yard
vignettes, not silhouette clones in a ring. No arena/courtyard symmetry.

### 3. Vignettes by role, placed by rules (fixes empty + random scatter)
Lived-in = authored small groups against wall/road edge, role-specific:
smithy coal+rack+firewood; farm hay+cart+trough+fenced plot; inn
tables+barrels+sign+smoke; stall crates+sacks+stool; home woodpile+
laundry+planter+cat spot; ford washing stones+baskets+moored cart.
Hard placement rules: never on walkable path width, never in front of a
door/gate, never in water, talk spot in front of NPC kept clear.
Density budget per 1280x720 screen: no plain-grass run >4 tiles without
edge/prop/ground change; centre populated AND corners filled (prior QC
fail); ~1 vignette per house frontage, 1 per stall, edges dressed.

### 4. Tall-sprite hidden rows (top-down specific)
House ~192-256px tall hides ~2 tile rows behind (north of) it. No paths,
items, signs, turns, or NPC talk spots in hidden rows. Doors on south
face only. Two house rows facing across a street need street >=4 tiles
or north row doors/paths vanish behind south roofs.

### 5. Functions checklist (why town exists, visible)
Water (well+ford), food (market+orchard+gardens), craft (smithy/repairer
downwind SE, water/cart access), social (Hearth+Green), shrine/graves
(dry east rise), defence (gate posts only, no city wall — village scale),
storage (barn/granary near market), waste/animals (pens south, downwind).
Every function gets a building/vignette or it does not exist for player.

### 6. NPC life: ambience slots, not simulation
Ch1 = ambience fidelity only. Data rows: npc, anchor name, activity tag,
priority (story > event > weather > routine). 3 anchors per townsfolk
(home/work/Green-or-Hearth), fake offscreen, no clock gating of shops in
Ch1. Consistency > randomness: same person, same spot, same job each visit;
visible consequence after Remnant (market reopens / banners up) beats
100 wandering NPCs. Animals: 2-3 cats/chickens at fixed sun/door spots.

### 7. World scale sanity
Market town serves a walking-day catchment; Briarford small, Millow smaller,
Veywatch post only — hierarchy is correct, do not inflate to city.
Region: roads follow river/ford and ridge; settlements at crossings and
water, not evenly spaced. Corruption band NW is the edge that explains
why west road matters.

## Build order for town maker / M2
1. Golden path + 2 nodes + rear-lane loop (grey, walkable, doors south).
2. Burgage frontages: house variants, district grounds + exclusive props.
3. Role vignettes by placement rules; fill corners; density budget check.
4. Landmarks last, reserved colour; screenshot 1280x720, QC >=70 move on.
5. NPC anchors + 3-anchor ambience; device walk/touch proof owed.

## Sources (free, text/chapters only, not full watch)
- 80.lv Planning of Video Game Cities (Dimopoulos): urban functions, Lynch.
  https://80.lv/articles/planning-of-video-game-cities
- Top-Down Map Design: Paths, Landmarks and Pacing (Lynch tile rules,
  path contrast/bends, hidden rows). https://tilemapstudio.app/top-down-map-design
- Dekiro dev blog: clutter vignettes by role + placement rules, animals.
  https://dekiro.d12r.io/16-making-the-world-feel-alive
- NPC schedules ambience vs gating vs puzzle fidelity.
  https://gamedesignerx.com/blog/where-is-everyone-at-3-pm-designing-npc-schedules-that-make-a-town-feel-alive
- Medieval accidental grid / burgage plots.
  https://www.streetgrid.art/blog/medieval-accidental-grids
- yt-dlp chapters: LsGcmUURpHA capital districts (push back scale),
  o_DSr8tY4pQ G.U.A.R.D.S. town method (functions checklist only).

## PASS / FAIL / NOT RUN
- Research + applied Briarford spec: PASS (plan)
- Town rebuild to this spec / in-engine / device / user verdict: NOT RUN
