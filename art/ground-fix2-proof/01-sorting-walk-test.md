# Sorting walk-test plan + fixtures (R7, review P0-5)

Goal: prove in **production art** (not S5 grey slabs/silhouettes)
that Elyra sorts correctly behind/in front of tall props, buildings,
terraces and stairs, collision matches the readable edge, and the
contact shadow stays attached to her feet (re-review: detached
black-hole shadow; Millow stall-roof artefact in round 0).

## Method

- Real Unity PlayMode/editor captures, canonical camera
  (2400×1080, ortho 6.0) unless fixture says close (ortho 3.5).
- Each fixture: scripted Elyra path (waypoints in ground coords),
  capture at each waypoint, same facing/idle frame where possible.
  Record path + waypoint coords in the sidecar.
- Pass = at every waypoint, occlusion order matches foot-Y/band:
  behind a tall prop she is occluded by it; in front she occludes
  it; no pop at the crossover waypoint pair; feet never visually
  inside a blocking footprint; shadow ellipse centred under feet
  (±0.15 u) on flat, slope and stairs.
- Also record: collision stop points (walk into prop/water/cliff,
  capture at stop), footstep surface at stop, any clipping frame.

## Fixtures (production locations, from benchmark fixtures.json)

| ID | Location (focus) | Path / waypoints | Proves |
|---|---|---|---|
| W1 | Briarford market (42,-32) | Loop around market stall + well: N side → E side → S side → W side | Tall-prop behind/in-front, stall canopy vs feet, foundation/threshold |
| W2 | Briarford house row (in W1 frame) | Along house fronts, then behind house corner | Building occlusion, wall-foot/foundation wear, door threshold |
| W3 | Sanctuary court (16,13) band 1 | Up east stairs, across court, down stairs | Stair band change, sorting on steps, marble value vs actor |
| W4 | Aldenmere shelf (12,56) band 1 | Along shelf edge, behind/in front of terrace lip + column | Cliff/skirt read, drop-edge collision stop, no floating |
| W5 | Millow yard (-42,-30) | Around mill + wagon + stall (round-0 roof artefact site) | Regression: never on roof/wagon; yard stripes vs actor |
| W6 | Millow millrace (-51.9,-24) | Along bank both sides, onto footbridge, off | Water collision = readable edge; Elyra NOT staged in channel (re-review defect) |
| W7 | Briarford ford (50.7,-31.5) | Cross ford W→E and back | Ford walkable, deep water blocks, wet-bank read |
| W8 | Graves pocket (6,-37.5) | Weave between graves/tree | Small-prop sorting, grave foundations |
| W9 | Battlefield clearing (0,27) band 2 | Arena perimeter + behind boss-arena props | Arena sorting under combat framing (feeds doc 02) |
| W10 | S5 board rebuilt in production art | Sorting lane behind/in front of house/stall/wall/shrine + slope/stairs | Board-level proof; grey slabs = automatic fail |

## Capture set per fixture

- `walk-<id>-wp<n>__candidate.png` per waypoint + sidecar JSON
  (waypoint ground coords, band, facing, shadow offset measured).
- One contact strip per fixture (waypoints in order), generated
  after captures.
- Grayscale + 50% for W1, W3, W4, W10 (value/sorting legibility).

## Fail conditions (any one = R7 stays FAIL)

- Elyra drawn over a prop she is behind (or vice versa) at any
  waypoint; visible pop between adjacent waypoints.
- Feet inside blocking footprint, on a roof/wagon, or in deep
  water; collision stop visibly inside/outside readable edge.
- Contact shadow detached, purple, or rectangular AO patch
  substituting for foundation/threshold treatment.
- S5 still grey slabs, or walk-test only on the board (must be
  in-world fixtures W1–W9 as well).
