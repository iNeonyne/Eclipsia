# Q-2 cliff-mesh fallback — design (maker, candidate, no self-QC)

Board truth held: Q-0 frozen `d17bde29`, Q-1 RED, Gate 1A 0/2,
strictly-final 10, Q-2 FAIL/BLOCKED (217/226 hash-exact, 9 delta,
skirt/trim FAIL, cliff-mesh fallback studio-chosen). This pack
builds on `~/workspace/studio-prep/q2-ground-fix2/` (REPORT +
QC-VERDICT + delta-9-manifest); nothing there is redone. Live
tree was read-only; all output is in this directory.

## Why the tiles failed, structurally

`skirt_*`/`trim_*` are 512×256 **flat diamond decals merged onto
the terrace top** (`GreyboxLevelBuilder.AddGroundDecals`, sorting
order+2), not vertical faces. The purple fringe is therefore
painted on the top surface and reads as a frame/halo around the
edge — exactly the independent-QC finding, unchanged across two
recolour rounds (Q-2 repaired: purple share ~30/52%, saturation
rose; live Q-0: value crushed to lum ~24–42, black-hole risk).
The vertical face already exists separately (slope pieces
`cliff_face_se/sw_*`, else legacy `CliffFace` mesh), generic and
unrelated to the corrupted material. Fix = stop painting the
fringe on top; make the **vertical face itself** carry the
corrupted material identity, on the authored edge.

## Design (patch: 3 files, corrupted cells only)

1. **Plan** (`Assets/Data/GroundField.cs`, pure): `Resolve` now
   records `CliffEdgeMask` (IsoTileSpec cardinal bits N=1, E=4,
   S=16, W=64) + `CliffDropBands` (max drop; previously drop
   magnitude was ignored) for every material. For **corrupted**
   cells with a lower cardinal neighbour, `CliffMesh=true` and
   `Skirt256`/`Trim256` stay null. All other materials emit
   skirt/trim names exactly as before.
2. **Decal guard** (`GreyboxLevelBuilder.AddGroundDecals`):
   `plan.CliffMesh` ⇒ no skirt/trim quad, defence in depth.
3. **Front faces** (south edge = SE face in shade, west edge =
   SW face lit, locked light): per-cell vertical quads merged
   into **one mesh per terrace** (`terrace_<id>_cliffmesh_corrupted`,
   +1 draw call per corrupted terrace). Segment endpoints clamp
   to the authored rect (fractional terraces keep exact edges);
   drop = terrace band − outside-neighbour band via the sampler
   (drop ≤ 0 ⇒ no segment: no elevation break, no face).
   SW corner cell contributes both faces sharing the exact
   corner vertex. Slope pieces and legacy `CliffFace` runs skip
   corrupted cells (legacy path is now run-segmented), so no
   cell ever gets two faces; non-corrupted terraces are
   behaviour-identical except legacy runs replace whole-edge
   quads when pieces are missing (same geometry/colours).
4. **Back edges** (N/E, no visible vertical face): trim decal
   replaced by a thin sheared **coping lip mesh** inside the top
   edge — same 0.28u footprint and order+3 as the legacy Diamond
   trim, corrupted vertex colour on the cliff material. Terraces
   with no corrupted back-edge cell keep the legacy Diamonds.
5. **Trigger evidence**: `LastCorruptedCliffSegmentCount` +
   `[Q2-CLIFFMESH] terrace <id>: N segments` log, so QC can prove
   edge cells actually resolved corrupted (composition could make
   an edge cell ash/dirt, in which case that cell keeps its own
   material's skirt — by design, but it must be seen, not assumed).

## Geometry / UV / value (validator-measured, offline)

- Vertices: `IsoMath.GroundToRender(edge endpoints, band)` top,
  `band−drop` bottom. Drop 1 = 0.85u vertical (HeightBandLift),
  drop 2 = 1.70u; cell face render width √1.25 ≈ 1.118u.
  Note slope-piece art drops 0.5u/band vs lift 0.85 (pre-existing
  candidate mismatch, walk-test owed) — the mesh uses the true
  lift, so mesh meets the top edge and the lower ground exactly.
- UV matches legacy `CliffMesh` exactly: u = 0.5 per ground unit
  along the edge (strata repeat every 2u, accumulated across
  cells so no per-cell seam reset), v = drop × 0.8. Bottom
  vertex colour ×0.52 gradient, same as legacy.
- Material/shader: **no new shader, no new material asset**.
  Reuses `CliffMaterial` = `Sprites/Default` + existing
  `Production/cliff_strata_hd` (256×256, Point, Repeat via
  `ProductionArt.CliffTexture()`), shadows off. Vertex colours:
  SE shade (0.62,0.55,0.66), SW lit (0.78,0.70,0.84), coping
  (0.55,0.48,0.62) — violet-grey, saturation 0.17–0.23.
  Predicted luminance (strata mean 63.9 × tint): SE 36.6,
  SW 46.4, coping 32.3 — below corrupted top (~52) for depth,
  far above Q-0 tile black-hole (~24–26), inside the sibling
  family value system. **Prediction only; QC measures in-engine.**

## 256 PPU / pure-2D compliance + risk

The mesh is a **geometry carrier for a pixel texture**, the same
mechanism the game already uses for ground merge, diamonds,
stairs and legacy cliff faces; no 3D model, no baked render, no
new art pipeline. Honest risk: `cliff_strata_hd` is a legacy
128 PPU texture; at u-repeat/2u its texel density on the face is
~114 px/render-unit vs the 256 PPU world-art standard — softer
than the 256 slope pieces beside it. Phase 1 (this patch) reuses
it to remove the FAIL defect class with zero new art. Phase 2
(only if QC passes the mesh direction) is an authored
256 PPU cliff-face texture, spec: 512×256 px, point filter,
repeat-x, seamless horizontally over 2 ground units, strata
bands horizontal, value band lum 60–75 pre-tint, purple share
≤10% at sat >0.15, no fringe/frame motif, authored in
LibreSprite as pure 2D pixel art (never blind-upscaled strata),
dropped at `Assets/Resources/Production256/Pieces/cliff_face_corrupted_256.png`
with a `ProductionArt` loader switch in `CliffMaterial` — a
separate ticket, not in this patch. Until then the face is
candidate, never final.

## Sorting / foot-Y contract

Unchanged orders: flat ground −1000, base AO −998, cliff mesh /
slope pieces / legacy faces terrace `order−2` (−900+band·10−2),
terrace tiles +1, decals/tufts +2, coping +3, actors/props by
`IsoMath.SortingOrder` foot-Y (~1000+). One merged mesh = one
sorting order for the whole terrace face (same as today's
whole-edge `CliffFace` and per-terrace slope-piece order): an
actor at the cliff base draws in front of the face; an actor on
top draws in front of tiles and face. Per-cell foot-Y sorting
is **not** introduced. Contingency if walk-test shows an
actor-vs-face sort defect at corners: split the merged mesh
into per-cell renderers sorted by base foot-Y (bounded extra
draw calls on corrupted terraces only) — QC evidence first,
not pre-emptive.

## Collision contract

**Zero change.** No collider, no `HeightField`/`BandAt`, no
blocker, no terrace rect edit (patch touches none of those
files; validator asserts it). Collision stays the authored
terrace rect/band; drops legal, climbing illegal except stairs,
exactly as today. The mesh sits on the authored edge, so drawn
boundary == blocking boundary — better than the skirt decal,
which painted inside the top and said nothing about the edge.

## Rollback

One flag, single source of truth:
`GroundField.UseCliffMeshForCorrupted = false` restores legacy
skirt/trim names, slope pieces and whole-edge behaviour (also
the QC A/B switch). No file on disk changes either way; the 6
FAIL-final tiles stay in place, labelled, until a delete gate.
Full revert = reverse-apply the patch (3 files).

## Known risks / open questions for QC

- Edge-cell material truth: does `terrace_corruption_ridge`
  (−62,52,10×10, band 1) actually resolve corrupted on its
  S/W/N/E edge cells under composition? Segment-count log is
  the evidence; 0 segments = design not triggered, FAIL.
- Corner seam where a corrupted mesh segment meets a
  non-corrupted slope piece (piece alpha shape vs exact quad).
- Strata density mismatch (128 vs 256 PPU) at phone size.
- Telegraph readability over the new face/top (Q-3 shape≠strike
  still FAIL-final independently; ground does not fix it).
- Atlas still contains the 6 retired tiles until repack
  (residency waste, not correctness).
