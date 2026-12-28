# Fixed-camera shot list — ground overhaul review

Canonical camera for all in-world fixtures unless noted: 2400×1080,
ortho half-height 6.0, camera = `IsoMath.GroundToRender(focus, band)
+ (0,+1.2)`, Elyra at focus+(−1.2,−1.6) idle, day, water frozen t=0.
Coordinates are world ground units, cross-checked against
`Maps/west.tmx` POIs (world = (tmxX/48−64, 64−tmxY/48); e.g.
Briarford POI (42,−30), Millow POI (−42,−30), First Sanctuary
(16,12), Remnant Clearing (0,27)) and frozen in
`ground-overhaul-benchmark/fixtures.json`. Capture tool:
`Eclipsia.Editor.GroundOverhaulScreenshot.CaptureFixtures`
(`-fixture <id>` for singles) and `.CaptureShowcase`.
Per capture: colour + grayscale + 50% nearest (1200×540) derivatives.

## The 10-part terrain showcase → where each part is proven

| # | Showcase requirement | Primary fixture(s) | Board | Must be visible in frame |
|---|---|---|---|---|
| 1 | Large grass surface | millow-fields (−36,−36), wilds-spire-rocky (−31,8.5) | S1 | Dominant grass field, variant mix, no tile grid, tuft habitat logic |
| 2 | Detailed dirt surface | millow-yard (−42,−30), battlefield-crater-approach (7,1) | S1 | Packed/ash dirt with wear, ruts, edge fray — not flat brown |
| 3 | Detailed cobblestone road | banner-road (42,−16) | S3 | Regional cobble road, kerb/ditch, dirt shoulders, junction apron |
| 4 | Large paved plaza | briarford-market (42,−32; pair camera 43,−32 ortho 7.6), veywatch-parade (44,29.5), sanctuary-court (16,13) | S1 | Plaza field + threshold slabs + repair patches, subdivided open space |
| 5 | Grass→road transition | banner-road (42,−16), briarford-market | S2/S3 | Cobble→packed→grass chain, irregular worn edge, no one-tile frame |
| 6 | Dirt→grass transition | millow-fields, graves-pocket (6,−37.5), corruption-front (−44,40) | S2 | Ecotone with bays/tongues, intermediate material, corners clean |
| 7 | Natural rocky terrain | wilds-spire-rocky (−31,8.5, band 1) | S1 | Rock/scree family in situ (was missing — score what exists) |
| 8 | Raised terrain and slopes | aldenmere-shelf (12,56, band 1), sanctuary-court (band 1), battlefield-clearing (0,27, band 2) | S5 | Cliff face, slope skirt, stairs, coping, base shading, drop edge |
| 9 | Water and shoreline | briarford-ford-stream (50.7,−31.5), millow-millrace (−51.9,−24), briar-marsh (50.6,−51) | S4 | Deep→shallow→silt→bank chain, ford gravel, flow direction, one water system |
| 10 | Building foundations | briarford-market, millow-yard, veywatch-parade | S5 | Threshold slabs, foundation wear, contact/cast shadow, grounded walls/stalls |

Sand/snow: no Chapter 1 biome — board-only if art exists, otherwise
scope note (see README gaps). Combat-quiet ground (quiet arena,
telegraph over every material): battlefield-clearing +
battlefield-crater-approach in-world; S6 board still spec-only.

## In-world fixtures (15, frozen)

| Fixture | Focus | Band | Elyra at | Before status |
|---|---|---|---|---|
| briarford-market | 42,−32 (pair cam 43,−32, ortho 7.6, lift 1.6) | 0 | 40.8,−33.6 | **Exact legacy-camera before exists** |
| briarford-ford-stream | 50.7,−31.5 | 0 | 49.5,−33.1 | none |
| millow-yard | −42,−30 | 0 | −43.2,−31.6 | none |
| millow-millrace | −51.9,−24 | 0 | −53.1,−25.6 | legacy context (ortho 5.5) |
| millow-fields | −36,−36 | 0 | −37.2,−37.6 | none |
| veywatch-parade | 44,29.5 | 0 | 42.8,27.9 | none |
| battlefield-crater-approach | 7,1 | 0 | 5.8,−0.6 | legacy context (Greybox focus) |
| battlefield-clearing | 0,27 | 2 | −1.2,25.4 | legacy context (Greybox boss focus) |
| sanctuary-court | 16,13 | 1 | 14.8,11.4 | legacy context (Greybox shrine focus) |
| graves-pocket | 6,−37.5 | 0 | 4.8,−39.1 | legacy context (Greybox hdgraves) |
| aldenmere-shelf | 12,56 | 1 | 10.8,54.4 | legacy context (ortho 5.2) |
| banner-road | 42,−16 | 0 | 40.8,−17.6 | legacy context (gate framing) |
| corruption-front | −44,40 | 0 | −45.2,38.4 | none |
| wilds-spire-rocky | −31,8.5 | 1 | −32.2,6.9 | none |
| briar-marsh | 50.6,−51 | 0 | 49.4,−52.6 | none |

Extra sanity pass (not a pair): briarford-market +
battlefield-clearing at gameplay ortho 6.354, same focus, to check
readability at the real POCO-solved view height.

## Ground-only showcase boards (no props/actors)

From `fixtures.json` spec; integrator tool implements S1–S5.

- **S1 material fields** — six 8×8 fields (grass, dirt/packed,
  cobble, plaza marble, rocky/scree, ash/crater), 2-cell transition
  gutters, Elyra scale figure per field; ortho 6.0 + close 3.5.
- **S2 transitions/corners** — per material pair: straight, convex,
  concave, diagonal pinch, T-junction, three-material junction.
- **S3 road hierarchy** — regional/local/desire/service ribbons +
  flared junction; must rank in grayscale with no signs.
- **S4 water chain** — deep→shallow→silt→bank, ford crossing,
  marsh still-water corner, consistent flow.
- **S5 slope/foundations** — band 0→1 terrace, cliff/skirt/stairs/
  coping/base AO; house/stall/wall/shrine foundations; sorting lane.
- **S6 combat-quiet** — spec-only, not built: telegraph + Elyra +
  enemy silhouette over grass/dirt/cobble/corruption-rim.

Boards prove tile/system quality with nothing hiding the ground;
fixtures prove it survives composition. Neither substitutes for the
other, and boards are never labelled gameplay views.

## Capture pass checklist (one fast pass, frozen tree)

- [ ] Tree frozen; integrator confirms ground switch state + revision
- [ ] `CaptureFixtures` full set, log saved (renderer/merged counts)
- [ ] `CaptureShowcase` S1–S5, log saved
- [ ] Gameplay-ortho sanity pair (6.354) ×2
- [ ] Derivatives generated (grayscale + 50% nearest) for every shot
- [ ] Naming per protocol; no before overwritten; race files excluded
- [ ] Set handed untouched to independent reviewer + scoring sheet
