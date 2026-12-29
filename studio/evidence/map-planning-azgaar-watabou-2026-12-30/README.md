# Chapter 1 region map planning — Azgaar / Watabou (free, reference only)

2026-12-30, user: "Sure use them" (free Azgaar/Watabou). **Candidate
reference only. No paid tool, no production art change, no canon change,
no gate delta. Chapter 1 NOT READY, Gate 1A 0/18, device NOT RUN.**

Files: `region-reference.svg` (own-drawn planning diagram applying the
Azgaar/Watabou method — region layers + town districts; **not** an export
from either site, live-browser generation NOT RUN by this lane),
`region-data.json` (nodes/edges/river/borders/districts, machine-readable).

## Tool roles (free only)
- **Azgaar's Fantasy Map Generator** (free/open-source, MIT; maps are
  yours): region scale — heightmap, rivers, routes, burgs, zones/borders.
  Export SVG/PNG/GeoJSON/JSON + editable `.map` when a live session runs.
  Use: sanity-check river course, road hierarchy, settlement placement.
- **Watabou** (free browser generators; village/city): town scale —
  street/district grain for Briarford only. Export image/vector as
  reference, then **redraw** in Cainos 32px / Blazium TileMapLayer.
  Never ship Watabou/Azgaar art as game art; style anchor stays Cainos.
- Paid Wonderdraft/Inkarnate/Canvas of Kings/Dungeondraft: **not used**.

## Region plan (west → east, north up)
Spine (core, solid): **Crater → Sanctuary/Dawnbrand → Resonance gate/
causeway → Remnant field → west road → Briarford Ford Gate → Market
Green → Alba's Hearth (meal/close).** Pacing sawtooth: teach → fight →
rest/vista → tension → boss spike → long town rest. No second spike in town.

Branches (optional, dashed, all rejoin, none gates spine):
Banner Shrine + roadside graves (north of west road), corruption pocket
(south loop, cleanse/mark), Millow (south-west, Second Bowl, rejoins via
ford path), Veywatch Post (north vista, sealed-gate view only; register
quest retired), Orchard & Ford + Shrine/Graves Rise (town loops).

## River, borders, town placement
- **River (working label only, not canon):** NW uplands → west of
  Briarford → **ford at West Entry** → south orchard edge → SE fields.
  Explains the name/function: ford + road junction = trade/herb/traveller
  flow through Market Green; orchard/washing stones south; craft SE
  downwind with water/cart access; shrine/graves on dry east rise.
  Crossings: ford (core), orchard stepping stones (loop B shortcut),
  east broken bridge (soft-gate vista, Ch.2 pull).
- **Borders are soft only (0 hard borders):** corruption danger band
  NW/W (band scaling/story, no wall), Aldenmere east road (guarded/
  broken bridge, explained in-world, vista visible), briar hedges/fields
  north and river/orchard south with walk-out gaps (west road, ford,
  east road, north lane). No invisible walls.
- **Briarford placement:** west bank arrival, hub on walked route
  (1 Ford Gate → 2 Market Green → 3 Hearth Quarter golden path),
  districts 4 Craft Row SE / 5 North Homes / 6 Orchard & Ford /
  7 Shrine & Graves Rise / 8 East Vista per Lane D plan
  (`evidence/resume-cycle1-laneD/`). Landmark at every decision:
  crater rim, sanctuary light, gate arch, banner pole, watch post,
  well, chimney smoke, briar tree, shrine light, marble vista.
  Watabou check when run: small village, river/ford edge, market
  green, no city wall (gate posts only), districts readable at phone size.

## Export / reproduce recipe (when live session runs)
1. Azgaar: new map, lock seed in this folder; edit heightmap so crater
   uplands sit NW, plain/fields E; place river as above; routes = spine
   solid + branches; burgs = Briarford (town), Millow (village),
   Veywatch (post); zones = corruption band only. Export SVG + JSON +
   `.map` here, name with seed/date. Compare against `region-data.json`;
   canon/plan wins over generator output — move generator, not story.
2. Watabou village generator: small, river/ford, market, shrine rise;
   export PNG/SVG here as reference; transcribe street grain into Lane D
   districts, then Cainos/Blazium build + walk/collision/Y-sort proof.
3. Any export is reference: licence note in folder, no raw generator art
   in game build, user look verdict before any layout change is adopted.

## PASS / FAIL / NOT RUN
- Spine/branches/river/borders/town placement documented + data: **PASS (plan)**
- Free-only, no paid, no production art/canon change: **PASS**
- Live Azgaar/Watabou generation + exports: **NOT RUN** (recipe above)
- In-engine walk/collision/device/playtest/user verdict: **NOT RUN / OWED**
