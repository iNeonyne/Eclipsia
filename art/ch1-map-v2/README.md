# Eclipsia Chapter 1 Map Remake v2 — planning diagram

**Status: CANDIDATE / PLANNING ONLY.** `ch1-map-v2.png` (3400×2420) is a
labelled planning diagram of design intent. It is **not** a Unity screenshot,
not production art, not built, not playtested, and not approved. Nothing in
game code was changed for this diagram. It awaits Neonyne's verdict before
any greybox, Tiled authoring, or code work follows from it.

Render: `python3 render_ch1_map_v2.py` (PIL only, deterministic).

## Anchors kept from the existing map

Zone/POI coordinates are copied from `Assets/Data/WestMapLevel.cs` +
`Gate1ALevel.cs` so v2 stays comparable with the old map
(`../ch1-map-design/`): 128×128u world, run speed 5.2u/s, 32u seamless
streaming cells. Key POIs: Awakening Crater (2,-3), First Sanctuary (16,12),
Remnant Clearing (0,27), Briarford (42,-30), Millow (-42,-30),
Veywatch Post (44,30), Aldenmere Gate Vista (16,50), Battlefield Graves
(6,-38), Corruption Front (-44,42), West Wilds Ruin Spire (-30,8),
Banner Road Shrine (38.15,-6.2). Height bands crater 0 → sanctuary 1 →
clearing 2, the resonance gate as the only crater→boss route, the post-boss
one-way drop, and the Aldenmere vista sealed until `remnant_broken`
(city unreachable in Ch.1, Gate-Widow is Ch.2) are all preserved.

## What changed vs the old map diagram

The old diagram plotted authored zones/props/POIs on flat green. V2 adds the
**landform-first layer** the settlement/world-region standard requires
(canon → landform → settlement reasons → routes → districts → greybox):

1. **Ridge/terraces** — contour arcs across the NW→N→NE high ground, with the
   existing band 0/1/2 terraces labelled, so height reads as one landform
   instead of three isolated blocks.
2. **Watershed stream (proposed)** — one stream with a source, route and
   destination: NW ridge headwaters → south past the ruin spire → **Millow
   millrace** (engineered parallel channel, sluice, mill wheel — why Millow
   exists where it does) → east along the south low ground past the graves →
   **Briarford ford** (shallow crossing at the south gate — why Briarford
   sits at the crossing) → out to the east plains. Flow arrows shown.
   Roads cross it only at chosen points: Millow bridge, south-road crossing,
   Briarford ford.
3. **Corruption front NW** — drawn as a jagged violet-black front line with
   crystal silhouettes eating into the ridge, not a flat zone rectangle.
4. **Coast/plains edge** — far-west shore band beyond the playable rim and
   paler east/south plains with field strips, matching the West region's
   coast + open-plains identity; the playable boundary stays honest.
5. **Story spine numbered 1–5** — crater wake → sanctuary Dawnbrand →
   causeway/resonance gate → remnant boss → Briarford first meal (gold
   dashed, including the post-boss return leg to beat 5).
6. **Optional loops (teal)** — Millow loop (crater SW breach → millrace
   village → south road → graves → Briarford ford, rejoining the spine with
   no dead-end backtrack), graves secret + desire line to the Banner Road
   Shrine, Veywatch loop to the Aldenmere approach, and the Aldenmere vista
   shown gated/locked for Ch.2.
7. **Settlement district insets** — proposed district layout for
   Briarford (ford, main street, hearth/meal house on the green, market/well
   node, fields), Millow (mill + millrace, granary, well green, field
   strips) and Veywatch Post (watchtower, palisade, muster yard, post
   hall/chapel). Each has a founding reason, a primary street, a node and a
   landmark — not house clusters. District detail is **proposed intent**,
   not canon and not built.
8. **Landmark hierarchy** — L1 sanctuary shrine + Aldenmere spires (orient
   from anywhere), L2 one per sub-area (ruin spire, Veywatch tower, Millow
   mill wheel, banner-road shrine), L3 banner pairs/signposts/ford stones.
9. **Route hierarchy** — regional roads (thick, ≥4u corridors, banner
   pairs), local roads (mid), desire lines (dotted optional shortcuts with
   the reward visible at the mouth).
10. **Quiet combat ground (Q rings)** — clear low-clutter ellipses on the
    approach, banner road, graves, Aldenmere approach and corruption edge,
    plus the boss arena ring: telegraph/dodge space kept readable, detail
    pushed to edges and landmarks (benchmark: shape hierarchy, controlled
    density, quiet negative space).
11. **Legend, north arrow, scale bar** (0/16u/32u) and travel note:
    128×128u, crossing ≈25s at 5.2u/s, meaningful POI pull ≈ every 30s of
    route travel, 32u seamless streaming cells.

## Honest status / what is NOT true yet

- The stream, millrace, ford, ridge contours, coast band, field strips and
  district layouts are **v2 proposals drawn on paper**. They do not exist in
  `WestMapLevel.cs`, in Tiled, or in Unity. Water/crossing placement needs
  approval before it becomes canon or geometry.
- No greybox, collision, sorting, camera, encounter or playtest evidence
  exists for v2. Per the level-design pipeline the next gates would be:
  verdict → region/settlement briefs → greybox at true scale → route-graph
  + soft-lock + travel-time validation → uncoached playtest → art last.
- Candidate ≠ final; a diagram pass is not a Gate 1A pass.

## Production notes (for when/if approved)

- **Pure 2D, 256 PPU:** new world-space production art is authored directly
  as 2D isometric pixel art at **256 PPU** (point filtering, no compression,
  no mipmaps; standard 2×1 ground diamond 512×256px) per handoff doc 04.
  No 3D models, 3D renders, or 2D/3D hybrid assets in game. 256 PPU is a
  density standard, not a licence to multiply detail — screen-space
  readability at phone size still governs.
- **Tiled authoring:** maps are authored in **Tiled** (LDtk is cut from the
  pipeline), then imported into Unity; landform/water/route layers should be
  separate Tiled layers (ground, water, roads, collision/foot-box, height
  bands, POI markers) so rendering, walkability and sorting derive from one
  authoritative structure. This diagram is the brief for that authoring,
  not a substitute for it.
- Keep one landmark per sub-area, reserved accent meanings (gold =
  sanctuary/story, violet-black = corruption, blue = water), and foot-box
  collision + foot-Y sorting walk-tests before any art pass.
