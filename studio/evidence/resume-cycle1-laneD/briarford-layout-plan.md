# Lane D — Briarford district / route / NPC anchor plan (candidate)

Resume cycle 1, 2026-12-29. Skills: `settlement-design` + `level-design`
(Eclipsia overrides). **Candidate only — user verdict owed. In-engine
proof NOT RUN (Lane A separate). No canon changes:** district labels
below are functional working labels, not new canon names; cast/places
used are existing canon (Elyra, Nia, Maren Holt, Sister Alba; crater →
first sanctuary → causeway → Briarford; Millow, Veywatch Post, Banner
Road Shrine, Aldenmere vista/gate — gdd-canon §29.5/§30.7). Corruption
never in Briarford plaza; church presence Ch.1 = traces/Veywatch only.

## Design intent (one line)
A wide, learnable-in-minutes village you enter from the west, can loop
three ways, and always read by landmark — not a corridor with houses
stuck on it, and not a realistic city you cannot read on a phone.

## Site logic (why Briarford is shaped like this)
- **Ford + road junction:** village sits where the west road crosses a
  shallow ford (name = function). Trade, herbs (Millow run), and
  travellers pass *through*, so shops/inn sit on walked routes, not in
  a dead-end "shop district."
- **Water south, rise east:** homes cluster near water/ford and the
  well; shrine + graves on the quiet eastern rise (history, drainage,
  vista back over roofs). Craft work downwind/south-east by the ford
  (water, cart access, fire separation from thatch homes).
- **Layered, not planned:** oldest ring around Market Green + Alba's
  table house; newer homes along North Lane and orchard edge; one
  repaired/burned plot left as garden (disaster scar, no lore dump).
- **Scale discipline:** ~14–18 enterable/meaningful buildings max for
  Ch.1; every district has a gameplay job or it is cut (table below).

## Districts (numbered as on `briarford-map.png`)

| # | District (working label) | Gameplay job | Key buildings / anchors | Landmark (seen before junction) |
|---|---|---|---|---|
| 1 | West Entry & Ford Gate | Arrival beat, orientation, cart yard, first villager sightline | Gate posts (no wall), watch post, signpost, cart + crates, herb-drying rack | Watch post + banner pole |
| 2 | Market Green (plaza) | Hub: shop, trader/repairer cart, notice board, well, quest/social centre | General shop (counter to green), 2–3 stalls, well, notice board | Banner pole + well; **no corruption here (canon)** |
| 3 | Hearth Quarter | Rest/meal/save-feel hub; first-meal beat; inn function | Alba + Nia home with long table room, guest cot room, herb garden, soup kitchen hearth | Chimney smoke + warm windows |
| 4 | Craft Row | Repair/upgrade, work noise, materials | Smith/repair shed (open front), carpenter yard, storehouse/granary | Forge chimney, anvil yard |
| 5 | North Homes Lane | Lived-in homes, errands, optional interiors, back-alley loop | 4–5 homes, laundry lines, woodpiles, small gardens | Big briar tree at lane bend |
| 6 | Orchard & Ford (south) | Optional area, gathering, laundry/water life, shortcut | Orchard rows, ford stepping stones, washing stones, fish/herb baskets | Ford stones + orchard canopy gap |
| 7 | Shrine & Graves Rise (east) | Quiet/rest, lore, future grave plot (unmarked in Ch.1), vista | Small shrine, tended graves, mile-shrine stones, bench | Shrine light / pale stone against roofs |
| 8 | East Road & Aldenmere Vista | Forward pull, soft story gate, departure | Road out, broken cart bridge / guarded pass dressing, Aldenmere silhouette vista | Marble ruin silhouette on horizon |

## Routes — wider, less linear (3 loops + 2 optional branches)
Golden path (first visit): **1 → 2 → 3** (entry → green → Alba's table).
Everything else is discoverable before/after without breaking beats.

- **Loop A (village ring):** 1 → 2 → 5 → 7 → 4 → 2. Full circuit;
  no dead-end district; player can always keep walking to re-orient.
- **Loop B (hearth shortcut):** 2 → 3 → 6 → 4 → 2. Back gate from
  Alba's herb garden to orchard path (opens by walking it, not a key).
- **Loop C (shrine steps):** 5 → 7 → 8 → 4 → 2. Steps down from rise
  to Craft Row; one-way *feel* only — steps are walkable both ways
  (no one-way drop in a town; soft-lock check below).
- **Optional branch 1 — Orchard/ford (6):** gathering, a villager
  errand anchor, ford crossing to a small west-bank picnic/herb spot
  that rejoins the west road (rejoin, not dead end).
- **Optional branch 2 — North back alley (5):** behind homes, cats/
  crates/laundry, a lore prop + shortcut 5↔3; narrow but ≥2 tiles
  clear for touch movement, no prop blocking.
- **West route in (canon spine):** crater (wake/fight) → meet
  Nia/Maren → first sanctuary (Dawnbrand/naming) → resonance
  gate/causeway → Remnant boss → west road → **1 Ford Gate** →
  Briarford first meal. Branches off west road (Banner Road Shrine,
  graves secret, corruption-front secret) rejoin the road; Millow and
  Veywatch Post are world branches, not town districts. Branches
  cannot grant `remnant_broken`, open Aldenmere, or fire meal/close
  early (canon §29.5).
- **Pacing (level-design sawtooth):** crater teach (low) → first
  fight → sanctuary rest/vista → causeway tension → boss spike →
  town = long rest/social. No second spike inside Briarford Ch.1.

## Soft gates, no hard borders
- **East (8):** Aldenmere gate = diegetic story lock (guarded/broken
  bridge + corruption beyond, explained by NPC/sign), vista visible.
  Never invisible wall, never "come back later" UI.
- **Town edge:** hedges, briar thickets, ford water, garden fences
  with gaps, slope to rise — readable soft edges with 3+ walk-out
  gaps (west road, ford, east road, north lane end to fields path).
- **Interiors:** locked home doors are *doors* (knock/bark), not
  invisible blockers; quest-state doors state their reason in-world.
- **Danger gating** lives outside town (corruption front, causeway),
  scaled in regional bands; town itself stays safe/rest.

## Shops / inn / homes on walked routes
- Shop front + stalls face Market Green on the 1→2→3 golden path —
  seen within seconds of entry, before the player needs them.
- Trader/repairer cart parks at green's south edge (existing
  `npc_trader/repairer_at_briarford` flag home); cart-home spot is a
  marked pitch, not mid-path.
- Inn function = Alba's table house (3): meal, cot, social hub.
  **Flag:** canon gives Alba's first meal/home; a separate commercial
  "inn" building is *not* canon — candidate merges inn services into
  Hearth Quarter unless user wants a distinct inn. Verdict owed.
- Homes (5, 6-edge, 3) front lanes people walk; workplaces (4, 2, 3)
  within one short walk of homes/water. No house fronts a dead end.

## Interiors matching exteriors (Epic Interiors)
Rule: interior footprint ≈ exterior footprint; door/window positions
agree; purpose readable in 3 seconds.
- Alba/Nia home: long table room (hearth end) + small bedrooms +
  herb store; table seats the meal beat cast; cot room off hall.
- Shop: counter across front third, shelves behind, store room back;
  stall goods outside match stock inside.
- Smith/repair: open-front shed, forge at back wall (chimney aligns),
  anvil/quench visible from lane; no bedroom inside forge.
- Homes: 1–2 rooms, bed/hearth/table, one personal prop set each
  (tools, laundry, toys, herbs) — lived-in, not copy-paste.
- Shrine: single small room/niche, offerings, no shop UI.
- Epic Interiors (RafaelMatos, free V1.3, local library): use 32×32
  subset first for scale match; larger sheets only after in-engine
  scale/Y-sort proof. Raw PNGs stay out of public repo (licence).

## Cainos Basic + Modular Houses placement notes
> Style-truth note (AGENTS.md 2026-12-29 16:41): high three-quarter
> top-down, pretty 2D environment with depth, no 3D buildings, arena
> proof gate before Chapter 1 scale-up. Pack notes below are placement/
> palette candidates under that lock, not an override of it.
- **Cainos Pixel Art Top Down – Basic v1.2.3** (approved Briarford base
  style): ground/wall/props/plant tilesets set palette + roof/wall
  language; paths = worn stone/dirt on grass, plaza = stone ground;
  props (crates, barrels, fences) dress edges, never narrow a route
  below 2 tiles or block doors/NPC anchors. Raw PNGs out of repo.
- **Modular Village Houses 32×32** (Schwarnhild, free): candidate for
  home/shop shells where Cainos lacks a footprint; recolour roofs/
  walls toward Cainos palette before judging fit; one house style
  family per district (Hearth = warmest, Craft = plainer, North =
  varied repairs) so districts read at game size. Licence: no
  redistribution, no AI-training use; raw files out of repo.
- **Fit test owed (NOT RUN):** one street (1→2→3) dressed at game
  size on phone-class viewport, Y-sort/walk-behind, collision —
  Lane A in-engine proof, then user look verdict. Candidate ≠ done.

## NPC anchors (home / work / social) — schedules gap noted
| NPC / role | Home anchor | Work anchor | Social anchor | Route between |
|---|---|---|---|---|
| Sister Alba | Hearth Quarter (3) | Table/kitchen + herb garden (3) | Market Green well (2), shrine (7) | 3→2, 3→7 via ring |
| Nia | Alba's home (3), own corner/room | Herb/message runs: 3→2→1, Millow road | Orchard (6), briar tree (5) | Golden path + Loop B |
| Maren Holt | Guest cot (3) / cart pitch edge | Watch post (1), Craft Row consult (4) | Green bench (2), shrine steps (7) | Ring A |
| Trader/repairer (role) | Cart pitch (2 south) | Cart + Craft Row (4) | Table house evenings (3) | 2→4→3 |
| Shopkeeper (role) | Rooms above/behind shop (2) | Shop counter (2) | Well/green (2) | Within 2 |
| Smith/repair (role) | North Homes (5) | Forge (4) | Green (2) | 5→7→4 or 5→2→4 |
| Villagers (ambient roles) | North Homes (5), orchard edge (6) | Gardens/orchard/ford (6), storehouse (4) | Green, washing stones (6), shrine (7) | Loops A/B |
| Watch (role, light Ch.1) | North Homes (5) | Ford Gate post (1) | Green (2) | 5→2→1 |

- **Schedules: GAP — NOT DESIGNED/RUN.** Anchors + walkable routes are
  specified; time-of-day schedule table, quest-state overrides, and
  NPC pathing/collision proof do not exist yet. No NPC is a static
  signpost by design; until schedules land, place at work/social
  anchor by quest state and say so honestly in build notes.
- Named-canon discipline: only Alba/Nia/Maren are named Ch.1 town
  cast; other rows are *roles* — naming them is a canon decision,
  not done here. Tomas Reed stays Millow one-scene (canon demotion).

## Route graph + soft-lock check
Machine-checked on the plan graph (`route-graph-check.py` +
`route-graph-check.txt`): every district reachable from entry (1),
every district can return to entry/green, no one-way edges, east gate
(8) is a leaf *vista* node whose return edge exists (gate blocks
onward travel diegetically, never traps), optional branches rejoin.
This checks the *plan graph only* — collision/camera/NPC-route proof
in engine is NOT RUN.

## ASCII sketch (numbered diagram: `briarford-map.png`)
```
        [5 North Homes]----[7 Shrine/Graves Rise]
       /        |  alley      | steps    \
[1 Ford Gate]--[2 Market Green]      [8 East Rd/Vista]
       \        |      \      /          /
        [3 Hearth]--[6 Orchard/Ford]--[4 Craft Row]
   west road ^          (ford)            |
  crater/sanctuary              ring back to [2]
```

## PASS / FAIL / NOT RUN
- Districts with gameplay jobs, shops/inn/homes on walked routes,
  landmarks before junctions: **PASS (plan)**
- Wider less-linear layout, 3 loops, shortcuts, optional branches
  rejoining: **PASS (plan)**
- Soft gates, no hard borders/invisible walls: **PASS (plan)**
- Crater → west route → Briarford entry spine respected: **PASS (plan)**
- Interiors match exteriors (spec): **PASS (plan)**; built interiors **NOT RUN**
- NPC home/work/social anchors: **PASS (plan)**; schedules/pathing **NOT RUN (gap)**
- Cainos + Modular Houses placement notes: **PASS (plan)**; style-fit at game size **NOT RUN**
- Route graph + soft-lock check (plan graph): **PASS** (see txt)
- In-engine grey build, walk/collision/camera/Y-sort, device, playtest: **NOT RUN** (Lane A)
- User look verdict: **OWED** — candidate, not done, not final.

## Open verdicts for user (via parent)
1. Inn merged into Alba's Hearth Quarter vs separate inn building?
2. District working labels OK as internal labels (not canon names)?
3. Orchard/ford optional branch + back alley in Ch.1 scope, or cut to ring only?
