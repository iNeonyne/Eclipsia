# Briarford house + tree — scale/palette spec (CANDIDATE, round 3 tree)

Status: candidate pending independent QC. Tree maker round 3 fixed
the round-2 QC rejects; makers do not self-QC and this pair is
**not final**.

## Scale decision (resolves door / Elyra / cluster conflict)
Authored at **final display resolution, display scale 1.0, 1px
clusters** — the same density as the cast (Elyra front idle is
96x128 with ~75px visible height at scale 1.0). No per-scene
rescaling: place at scale 1.0. (The older small-area scene scales
Elyra 1.62; that scene's cast scale is a separate reconciliation —
this pair is specified against Elyra at 1.0 / 75px visible.)
- House door: **92px tall** (1.23x Elyra visible height), 34px wide
  along the SE wall axis. Elyra reads as a person who fits the door.
- House wall height 104px; ridge top ~228px above footprint centre.
- Tree choice: **ancient landmark, taller than the house** —
  440px canvas vs house 356px; opaque bbox x19–306, y18–439
  (288px wide canopy, narrower than the house's 357px), crown top
  410px above the pivot. Measured trunk width: 18px at y340,
  20px at y353, 22px at y370, 24px at y390; base 53px wide at
  the pivot row y428 (x142–194, limit 55). The trunk leans/kinks
  right of centre at Elyra head/body height and the canopy bottom
  is raised in the centre (notch rim ~y248–266, inner edges
  x~124 / x~212; drooping side lobes bottom ~y304–316), so in
  the behind capture (Elyra foot 26px north of the pivot) her
  head/halo and readable majority show: 72.1% of her opaque
  pixels visible, 86.1% in the head/halo zone; canopy
  fade/split is therefore not required, but Y-sort still applies.
- Tree maker round 3 (2026-12-27, candidate, not final; rounds
  1–2 rejected by independent QC): crown rebuilt as one
  overlapping-lobe mass (stepped asymmetric silhouette, high
  left peak, lower right shoulder, drooping side lobes framing
  a high wide centre notch) instead of separated round blobs;
  large grouped leaf-pad shelf clusters with shadow lips, no
  dot speckle — dark undersides/back and lower lobes
  (predominantly dark/mid, lit top edge only), light only on
  top-left crowns (foliage shares #2e4a26 23.7% / #3f6130
  27.1% / #557a38 20.6% / #739647 15.6% / #93b356 12.4% /
  #c2c46a 0.6%, 0 singleton pixels); branches asymmetric bent
  and mostly seated/hidden inside the canopy, only short
  tapered fork sections visible in the notch, no T/Y bar, no
  centre stub, no bare twig sticks; lantern hangs from a short
  bent front-right branch emerging from the right lobe; trunk
  leaning with kink/bulges, flat knot (round-2 loop burl
  removed), asymmetric buttress-fin roots along the 2:1 iso
  axes with separated front toes; fruit 2 sparse warm clusters
  (3+2). No baked ground, grass, moss or shadow — root contact
  only. 13 opaque colours, all from the locked shared palette,
  binary alpha. Validator FAIL 0 (no tree warnings); headless
  Blazium import exit 0; proof-scene captures front + behind
  pass (collision tree hit / open miss), behind capture shows
  Elyra's head/halo + majority silhouette.

## Geometry (true 2:1 dimetric)
House footprint corners (canvas px): S(205,338) W(25,248) E(345,268)
N(165,178). Both wall top/bottom edges and the roof eave/ridge run
on the +-0.5-slope iso axes; corner (south arris) faces the viewer,
SW wall lit, SE wall shaded, gable on the SE end, ridge parallel to
the SW axis. No baked ground disc on either sprite: clean alpha
base, foundation/root contact detail retained in-sprite.

## Pivots, footprints, collision
- `briarford_house.png` 384x356. Pivot/foot origin = footprint
  centre **(185,258)**; sprite offset from node = (-185,-258)+
  (192,178) i.e. position sprite at node + (-185+192, -258+178)
  with `centered=true`, or use `offset = Vector2(-185,-258)` with
  `centered=false` (preferred, exact). Footprint = 4.5 x 3.5 tiles
  at 80x40px iso tiles (360x140px diamond incl. foundation).
  Collision: CollisionPolygon2D diamond rel. pivot:
  (20,80) (-160,-10) (-20,-80) (160,10).
- `briarford_tree.png` 320x440. Pivot = trunk foot **(160,428)**,
  `centered=false`, `offset = Vector2(-160,-428)`. Footprint
  1 x 1 tile; collision circle radius 20px at pivot.
- `contact_shadow.png` 256x96 separate soft shadow (stepped alpha),
  placed under each prop at pivot + (10,6), z_index -1 relative to
  the Y-sort layer, scaled (1.5,1.0) house / (1.1,0.9) tree.
  Engine light/shadow may replace it later; never bake it back in.
- Y-sort: house/tree/Elyra are Node2D children of one
  `y_sort_enabled` parent, node origin = pivot above.

## Locked shared palette (16 exact shared colours)
Outline #241a20; timber/bark #4a2f22 #65402a #7d5433 #96683d;
foliage #2e4a26 #3f6130 #557a38 #739647 #93b356 #c2c46a;
stone #6b6259 #8a7f70 #a89a85 #c9bba3; warm light #e8b45a #f6d98a.
House-only: plaster + roof-tile ramps, banner navy/red, glass.
Tree uses only shared colours. Import: lossless, no mipmaps,
nearest (validator-enforced).

## Proof scene
`scenes/world/briarford_house_tree_test.tscn` (isolated; the
candidate small-area scene was left untouched) with foot collision,
Y-sort, separate shadows; capture via
`tools/capture_house_tree.sh <out> <front|behind|door>`.
