# m2townsfolk1 — Briarford Chapter 1 cast/townsfolk (candidate)

**Maker QC 46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 7 · pack/proof 9 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Contents
- 20 GLBs: 10 roles × idle+walk keyframe meshes — elder, alba_innkeeper, smith,
  merchant, guard, farmer, child, herbalist, fisher, priest.
- Metres, +Y up, base y=0, facing −Z, vertex colours, flat shading, muted Cainos.
  Heights 1.27m (child) – 2.17m (guard incl. spear); bodies ~1.78–1.82m.
  3,820–5,900 tris each, ~95k total. Each GLB: named part nodes, `COL_capsule`
  collision proxy (hide_in_game), anchor nodes (hand L/R, head, tool, foot L/R).
- `anchors.json`, `stats.json`, `scene_placements.json`, script `m2_townsfolk1.py`.
- Proof: `proof_scene_480x270_day.png` + `_night.png` (Briarford street/market:
  timber houses shingle rows/stone base/lit windows, striped market stalls, well,
  lamps, bent organic cobble street, trees/fences/crates — no slab/checker),
  `preview_sheet.png` (idle row + walk row, labelled, 960×540).

## Method / provenance
Python-authored (disclosed; no Marmor/Blender claimed). Scaffold/primitives and
elder/Alba/smith/guard/farmer/fisher builders adapted from `m2_cast3.py`;
merchant/child/herbalist/priest new. Tapered lathe bodies, tube limbs, ball
heads with eyes/brows/cheeks, cloth fold ridges, role hats/hair/aprons/tools
(staff+book, tray+mug, hammer, ledger+pack+purse, spear+shield+plume, straw hat
+hoe+basket, wooden sword+satchel, herb bundle+basket+vials, rod+fish basket,
stole+circlet+book). Walk = keyframe mesh variant only: legs rotated ±0.42rad
about hip, arms counter-swing ±0.34rad, +0.035m bob. **No rig, no animation
clips** — keyframe meshes for Lane A to rig/interpolate or replace.

## Verified
- All 20 GLBs re-parsed (magic/length/JSON, COL node present) in script run.
- Day+night 480×270 and preview sheet visually checked; iterated twice
  (scale/crowding, preview cell overlap, priest/farmer occlusion reduced).
- Zip testzip clean (see pack listing).

## Fails / owed
- Procedural Python forms; vertex-colour only, no textures/UV.
- Walk is a single keyframe per role, not a cycle; hand props do not perfectly
  follow swung arms; robe/dress hems static, legs hidden under them.
- Faces minimal at 480×270; child/priest partly occluded in scene proof
  (clear in preview sheet). Backdrop is 2D painter-sort proof, not engine scene;
  night is grade + lamp/window glow composite, no real lights.
- COL capsule untested; anchors approximate (hand/tool anchors not per-pose).
- Scale vs Elyra/house kit, beside-real Robert-K, in-engine: NOT RUN.
- No raw store art, no spend/publish/push/integration. Candidate only.
