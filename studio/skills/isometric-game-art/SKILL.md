---
name: isometric-game-art
description: Isometric 2:1 pixel-art production for Eclipsia — projection math, diamond footprint-first houses/props, texture density per plane, elevation/cliff/stair/bridge geometry, depth/Y-sort/occlusion, day/night readability. Use for any iso asset/map decision. Cainos palette/style law stays in cainos-style-copy; autotile math in autotile-terrain-transitions; collision truth in map-collision-y-sort; engine TileMap setup in blazium-tilemap; lighting maps in laigter-2d-lighting.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: art-production
  domain: chapter-1-iso
---

# Isometric Game Art (Eclipsia)

ISO LOCK 2026-12-30: true 2:1 dimetric (game iso), Cainos style kept,
remake all art iso, day/night + static lights, QC >=80 move on,
style-fit blocker below 80. User verdict final; candidate != done.

## Projection constants (never improvise)
- Ground tile diamond 64x32 native, display integer 2x (3x device option).
- Ground axes slope 2px run : 1px rise (26.565 deg). Every roof eave,
  stair stringer, cliff lip, path edge, telegraph edge uses +-2:1.
- Elevation step = 32px native up per level (one diamond height).
- Grid (col,row) -> screen: x = 32*(col-row), y = 16*(col+row) - 32*level
  (native px, before display scale). Inverse must round-trip in tests.
- Fixed sun SE: SE planes lit, SW planes 1-2 value steps darker,
  contact shadow cast NW, shadow colour #39160A ~30%.
- Anchor = footprint diamond centre at ground contact (feet/base centre),
  never sprite centre. Y-sort key = anchor screen y + elevation order.

## Footprint-first workflow (Golembert video method, applied)
1. Greybox footprint diamond(s) on plot: size in tiles, door tile-edge,
   path/bridge/stair alignment, neighbours, elevation, collision.
2. Block base + two wall faces + top/roof planes at exact 2:1.
3. Dress planes with Cainos texture density (below), props, anchors for
   moving parts later (door/sign/smoke/laundry/lamp) — reserve, don't animate yet.
4. Proof in situ 1280x720 day + night + beside top-down Cainos reference.
   Isolated sheet alone = QC fail.

## House texture density (style-loss fix, user verdict 2026-12-30)
Cainos = flat grounds, busy objects. A 3-flat-colour iso house loses style.
- Roof 55-65% of house height, two planes, both ridge orientations made.
  Countable staggered shingles on BOTH planes, grey ramp, ridge cap,
  eave shadow line; shingle size shrinks with plane foreshortening, not noise.
- Stone ground storey: individual stones both faces, mortar lines follow
  2:1 on side face. Timber upper: posts/beams on both faces, plaster
  texture clusters, gable band. No Tudor truss unless canon says so.
- Openings have reveal/depth: door arched/planked 1 tile-edge x ~48px,
  windows 4-pane warm, flower box/shutters where plot fits.
- Outline 1px #4F2913 family >=90% edge px, hard clusters, no painterly
  soft edges, no black/white/red roof. Basic muted tier, not Village bright.
- Props/garden/path density around house: fence, crates, plants, stones;
  no plain grass >4 tiles, no cloned trees, contact shadows everywhere.

## Elevation, cliffs, stairs, bridge
- Districts stacked by level: ford/river low, town mid, shrine/inn high.
- Cliff face = vertical band under diamond lip, stone strata + lip highlight
  + base shadow; retaining wall where town-built. 1 level readable in greyscale.
- Stairs/ramps only connectors between levels, >=1 tile wide, travel axis
  along iso axis, tread edges 2:1, side cheeks, no side-entry in collision.
- Bridge deck = diamond strip over water with rails/posts, deck aligns to
  lane both banks; never reads as side-on wall.
- Occlusion: tall south objects fade when player behind; foreground canopy
  fade; RED telegraphs (2:1 diamond/ellipse) never hidden by roofs/trees.

## Characters in iso
- 48px family kept, author S/SE/E/NE/N, mirror SW/W/NW + re-shade sun side.
- Walk: feet stay on footprint anchor, bob small, diagonal dirs move along
  iso axes (screen speed 2:1), facing from grid vector not screen vector.
- Silhouette reads at game size day + night grade; halo/cape/scarf shapes
  survive mirror without pop (asymmetry check both flips).

## Day/night readability
- Bake day once; grade dawn/day/dusk/night, night blue-dark never black.
- Static lights: lanterns, lit windows, hearth, forge, shrine, beacon —
  fake additive 2:1 pools distant, Laigter normal-map relight near
  (laigter-2d-lighting), max 8 real PointLight2D culled on device.
- RED telegraphs + Elyra read in every grade; windows emissive swap at dusk.

## QC gates (>=80, style blocker)
Score: projection/footprint, Cainos style density, palette/value tier,
outline/clusters, scale vs Elyra/door, neighbours/plot fit, elevation/
occlusion, day/night. Any style-fit <80 = FAIL regardless total.
Maker never self-QC. Proof: numbered sheet + in-situ day/night 1280x720.

## Pushback / rejected
Painterly/vector iso, true-30deg iso for tiles, 3D-iso hybrid, clone iso
packs, AI-credit scene skills without approval, script-bearing external
skills without user go-ahead. Method steals only; Cainos pixel style stands.

## Teach M2 (summary)
2:1 64x32, footprint-first, SE sun/SW shade/NW shadow, busy planes not
flat colour, both ridge orientations, anchors reserved, day+night proof,
QC>=80 style blocker, context-first plot, role-check before custom.

## Corrections / unified rules (QC 2026-12-30)
- Engine offset: formula above is private origin; Godot Diamond Down
  map_to_local cell (0,0) centre = (32,16) native for 64x32. Engine
  map_to_local is truth; add +(32,16) when mixing.
- Y-sort unified: unlifted anchor screen-y first, elevation tie-break
  only. Never elevation-band-first.
- Anchor unified: footprint diamond centre (characters feet centre).
  House sort point = footprint centre; roof/canopy separate fade layer.
- House architecture DECIDED: Node2D sprite layers (base walls, roof
  fade layer, anchors) with CanvasTexture/Laigter normals — NOT tall
  TileMap tiles. Terrain/cliff/stairs = TileMapLayer per level.
  House size candidate: footprint 3x3 diamonds cottage, 4x3 inn/smithy;
  storey ~48px, roof 55-65% total, eave overhang 4px native. Prove QC80.
- Density colours: jitter only within measured Cainos ramp hexes;
  colour-count targets capped by ramp steps (see cainos measured table).
- Facing table (grid vector -> screen facing): +col=SE, +row=SW,
  -col=NW, -row=NE, +col+row=S, +col-row=E, -col-row=N, -col+row=W.
  Speed constant in grid space; stride px = grid speed x frame time,
  check feet slide at 2x display.
