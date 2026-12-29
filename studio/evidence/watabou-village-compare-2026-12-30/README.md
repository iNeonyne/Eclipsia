# Watabou village vs Briarford plan — compare (free reference only)

2026-12-30, user: "Try watabou for village and compare with our plan".
**Candidate reference only. No production art copied, no canon/layout
change adopted, no paid tool. Chapter 1 NOT READY, Gate 1A 0/18,
final art 0, device/user verdict NOT RUN.**

Proof: `proof_watabou_vs_briarford_1280x720.png` — own-drawn schematic
(`make_proof.py`), panel 1 = Watabou grain abstracted from its public
description, panel 2 = our Briarford plan. **Not a Watabou export,
not game art.**

## What was actually tried
- Read Watabou Village public page (watabou.github.io/village.html,
  crawled 2026-12-29): villages "made of roads, not buildings. Houses
  are placed sparsely along these winding roads and complemented by
  fields and lots of trees"; terrain configurations with bridges/piers,
  elevation hachures/shading, fields/orchards/squares, PNG/SVG/JSON
  export, free browser generator.
- **Live generation/export: NOT RUN.** The generator itself
  (watabou.github.io/village-generator/) is a JS app with no
  extractable text for this lane and no live browser here. A parent/
  browser lane can roll it: small village, river/ford edge, square,
  no palisade, export PNG/SVG/JSON as reference, record seed/settings.
  Do not claim a seed was rolled until that happens.

## Compare — Watabou grain vs Briarford burgage/districts/loops

| Axis (world-layout-qc) | Watabou village | Briarford plan (ours) | Verdict |
|---|---|---|---|
| 1 Paths/edges | Winding roads first, organic bends, river/bridge terrain, fields as deep edge | One path material, bend 6–10 tiles, edges 2–3 deep, ford squeeze | **Adopt** winding + field/orchard edge bands; keep one-material rule |
| 2 Districts/nodes | Squares generic, no function districts | 6 districts (ground+exclusive props), exactly 2 nodes Market Green + Hearth | Ours wins; Watabou square = node shape only |
| 3 Burgage/frontages | Houses sparse, irregular lots/orientation along road | Equal frontages 5–6 tiles, yards behind, rear lane | Ours wins for readable town; adopt irregular yard depth behind equal frontage to avoid clones |
| 4 Loops/golden path | Road branches, loop not guaranteed, no story route | Golden path Ford Gate→Green→Hearth, rear-lane loop, branches rejoin | Ours wins; never let generator break spine |
| 5 Landmarks | Elevation/trees, no reserved landmark logic | Gate posts, briar tree, shrine light, Hearth smoke, marble vista | Ours wins |
| 6 Vignettes/functions | Fields/orchards visible, no smithy/inn/market function logic | Every function visible, role vignettes, placement rules | Ours wins; adopt orchard/field vignette density at edges |
| 7 Density | **Sparse by design** — conflicts user "way too empty / add more" | No plain grass >4 tiles, corners filled, 1 vignette/frontage | **Reject Watabou density** in playable core; sparse only outside soft border |
| 8 Hidden rows/doors | Random house orientation — doors/roofs would hide paths | Doors south only, street ≥4 tiles, nothing in hidden rows | Reject random orientation |
| 9 NPC anchors | None (plan only, no residents/story) | 3 anchors home/work/Green, ambience only | Ours wins |
| 10 Scale | Village scale correct; palisade option risks wall/city read | Town/village/post hierarchy, gate posts only, no wall | Adopt village scale; **reject palisade** for Briarford |

## Adopt / reject (for town maker, no layout change yet)
Adopt (grain only, redraw Cainos/Tiled): road bends before buildings,
irregular yard/field depth behind burgage frontages, orchard/field
edge bands 2–3 tiles, square widening at nodes, river/ford/bridge
terrain logic, tree groves filling corners.
Reject: sparse core density, random house orientation, palisade/wall,
generic districts/labels, any Watabou art/style in game, generator
output overriding spine/canon. Production stays Tiled/LDtk autotile
+ Cainos, per user 2026-12-30.

## Maker QC claim (independent QC owed — maker never self-QCs)
Scoring the **comparison + Briarford plan** (not a built town) on
world-layout-qc axes: paths 12/15, districts 9/10, burgage 8/10,
loops 9/10, landmarks 8/10, vignettes 8/10, density 7/10 (plan only,
built town still 54–63), hidden rows 8/10, NPC 4/5, scale 9/10 =
**82/100 claimed, no Blocker, ≥70 move on** — as a plan comparison.
Built/in-engine/device/user verdict NOT RUN; this does not raise any
town candidate score or Gate 1A.

## PASS / FAIL / NOT RUN
- Free reference read + compare + schematic proof: PASS (plan)
- No production art copy / no paid / no canon change: PASS
- Live Watabou roll + PNG/SVG/JSON export + seed: NOT RUN (browser lane)
- Town rebuild / Tiled / in-engine walk / device / user verdict: NOT RUN

## Independent QC (2026-12-30)
**71/100 — MOVE ON as plan comparison only** (maker 82 inflated,
unmeasured axes). No Blocker. Axes: paths 11/15, districts 8/10,
burgage 7/10, loops 7/10, landmarks 6/10, vignettes 7/10, density
6/10, hidden rows 7/10, NPC 3/5, scale 9/10. Major: proof branch
paths to shrine/craft/orchard missing (Blocker only if built that
way), landmark coverage/briar tree/marble vista + NPC anchor table
owed. No production art copy PASS, live Watabou NOT RUN honesty PASS.
Score must travel with scope: not a built-town pass, town candidates
54-63 and Gate 1A 0/18 unchanged.
