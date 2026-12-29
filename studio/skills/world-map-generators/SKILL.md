---
name: world-map-generators
description: Use Azgaar's Fantasy Map Generator (world/continent, states, burgs, rivers, SVG/PNG/JSON/GeoJSON export) and Watabou generators (Medieval Fantasy City / Village / dungeon plans, PNG/SVG/JSON) as reference and layout seeds for Eclipsia world/town design. Use when planning Briarford's region, a town plan, or world geography. Not the playable map itself — playable maps are level-design + level-map-editors/generate2dmap + settlement-design.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: tool
  domain: worldbuilding-maps
---

> **Eclipsia override (2026-12-30):** User's latest instruction and Eclipsia locks win. Chapter 1/Briarford first — do not generate a whole world instead of finishing Chapter 1. Generated maps are candidates/reference only: Eclipsia canon, settlement-design logic and the user's verdict decide what survives. Never ship a raw generated map as final art; redraw/rebuild in Cainos style for in-game use. Record seed + settings + export files for anything kept.

# World map generators — Azgaar + Watabou

## Source / licence note

Original Eclipsia skill (2026-12-30). No docs-only external agent
skill for either was found better than the tools' own docs;
mcp-for-Azgaar and mapwright-style importers are script/MCP-bearing
— ASK before installing/running them, not needed for reference use.
Licences: Azgaar's Fantasy Map Generator is MIT; maps/exports you
create are yours, commercial included, attribution appreciated not
required (bundled fonts/icons may carry their own licences — check
before shipping those assets). Watabou Medieval Fantasy City
Generator: author states maps may be used as you like, including in
commercial RPG adventures, attribution appreciated not required
(itch.io page, checked 2026-12-30). Re-check terms at ship time;
licence notes here are not legal advice.

## Local state (verified 2026-12-30)

- Neither is installed in `~/workspace/tools/` and neither is on
  PATH. Both are browser tools; use via the live browser only when
  the task actually needs a generated reference — do not install
  local copies/MCP servers by default.
- Azgaar: browser app from https://github.com/Azgaar/Fantasy-Map-Generator
  (runs locally in-browser; `.map` save + Export dialog).
- Watabou: https://watabou.itch.io/medieval-fantasy-city-generator
  (also Village/Dungeon/Region generators by the same author).

## Azgaar — world/continent scale

Use for: continent shape, biomes/climate sanity, river/route logic,
state/burg placement ideas, names to adapt (not copy wholesale).

- Save the editable `.map` first (Save dialog), then Export:
  SVG (full map, editable), PNG/JPEG (visible fragment, up to 8x),
  tiles ZIP for giant rasters, GeoJSON (cells/routes/rivers/markers/
  zones), JSON (full/minimal/pack/grid cells) for our own tooling.
- CSV overviews (Burgs/States/Rivers/Routes/Markers) are the useful
  design data; only some data imports back (burg names, namesbases,
  notes, heightmap templates) — exports are mostly one-way.
- Keep: seed, `.map`, chosen export, and a short note of what we
  took (e.g. "river bend + ford town") vs rejected. Generated
  cultures/religions/names are prompts, not Eclipsia canon.

## Watabou — settlement/dungeon plan scale

Use for: Briarford street/block/district layout seeds, wall/river/
coast constraints, village and dungeon plan references.

- Set size + required features (walls, river, coast, castle, temple)
  before generating; reroll/warp/restyle rather than accepting the
  first plan. Rename districts/streets to Eclipsia canon.
- Export PNG (quick reference), SVG (editable, crisp — preferred
  for redraw), JSON (roads/districts/buildings data; detail depends
  on visible layers, district view still exports the whole city).
- Permalink encodes seed/tags/size only — manual edits (renames,
  landmarks) are NOT saved by it. Keep the exported file.
- A Watabou plan has no residents, shops or story: settlement-design
  + quest/dialogue skills supply who lives there and why; the plan
  must then be rebuilt as a playable map (level-map-editors) with
  collision, spawns and reachability checks.

## Rules

1. Reference first, playable second: no generated image goes into
   the game as-is; redraw in Cainos style / rebuild as tiles.
2. One kept seed per place, recorded; do not reroll away a layout
   the user already approved.
3. Names/lore from generators are placeholders until checked against
   Eclipsia canon (consistency-check).
4. Report what was generated, exported, kept and rejected; PASS/FAIL/
   NOT RUN for any in-game integration claim.
