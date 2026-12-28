# TOWN-GROUND-01 — Briarford ground/plaza/street material pass

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


**Visual PASS (candidate, improved) / Route PASS / Draws PASS.**
Real Blazium 0.9.149 renderer, Xvfb + Mesa llvmpipe, 1280x720, UI
hidden, rot (-35.264, 45) — same 3 views as cycle2 town-capture.
Playbooks: 53 §4 macro/medium/micro, §6 roads, §7 transitions;
06 §15.1 morphology; 32 placement (contact = caused wear).

## What changed (allowed files only)
- `scripts/world/authored_dressing.gd`: new ground-detail layer,
  2 draws total. Opaque vertex-colour mesh: plaza paving field
  (ring+radial joints, per-cell wear, well-wear centre, banner-ring
  scuff, kerb ring, irregular dirt→grass rim), street ribbons on
  existing centrelines (worn centre, cart ruts, cobble speckle,
  dirt margins, noise-width grass feather), paved stone shrine
  lane plaza→ramp foot (-12.6,-4.8), S market-row dirt lane.
  Alpha disc mesh: contact darkening under cottage ring/inn/Alba/
  shrine base/stalls/well/crates/table/trees, dirt aprons under
  outliers + vista slabs (58,-20)/(64,0)/terrace walls, 52 seeded
  field-mottle discs; former PATCHES discs folded in (replaces
  4 plaza patch draws). Veg palette unify: textured grass/bush/
  flower/reed/wheat cards + green-dominant mats tinted deep-olive
  toward canopy/grass family (meta-guarded, never compounds).
- `scripts/world/greybox_briarford.gd` (ramp materials only):
  procedural ashlar stone texture (nearest, mortar joints) on ramp
  slab/cheeks/treads/landing/apron; white treads gone.
- `scripts/world/region_models.gd`: canopy leaf palette lifted out
  of near-black blob into the same green family.
- Not touched: briarford_models placements/ground mesh, main_3d,
  UI/combat/audio/canon/MC. No collision/route geometry changed.

CHANGELOG: TOWN-GROUND-01 ground-detail layer (plaza paving,
street ribbons, shrine lane, contact/apron/mottle discs, veg+canopy
green unify, ashlar ramp stone) in authored_dressing/greybox/
region_models; route PASS, plaza draws not worse.

## Proof
- Capture PASS x3: `town_plaza.png`, `town_shrine_street.png`,
  `town_whole.png` (this folder; `capture.log`). Plaza now reads
  as jointed paving with wear/kerb instead of flat grey disc;
  shrine lane paved plaza→ramp, ramp stone-textured; contact
  darkening grounds stalls/table/buildings; fields mottled;
  tufts deepened (still brighter than ground — see defects).
  Iteration note: ribbon winding initially downward → backface-lit
  near-white lane; fixed by forcing upward winding in _g_quad.
- Route walked PASS: `tools/playthrough_ch1_3d.gd` headless,
  PLAYTHROUGH PASS, max_step 0.397 m (`route-walk.log`).
- Draws PASS: perf_worst_view static plaza main 92 (before,
  `perf-before.log`) → 70 (after, `perf-after.log`; drop larger
  than this lane's −2 net, parallel lanes likely contributed —
  this layer is +2 draws replacing 4 patch draws). Plaza tris
  73k→85k static audit (whole ground-detail mesh counted).
  Worst total_est 151→128, still over-design (>120), not review.

## Defects remaining / tickets
1. Shrine terrace model itself still stark white + blue roof vs
   red-tile town (briarford_models/GLB — outside touch map):
   ticket TOWN-SHRINE-01 retexture/retint shrine GLB stone.
2. Purple capsules E/S remain: remnant_dummy combat protos
   (combat, forbidden here): ticket COMBAT-VISUAL replace capsule
   enemy presentation; do not delete (route/combat depend on them).
3. Vista slabs/outlier cottages dressed with aprons only — still
   isolated silhouettes; pull-in needs briarford_models placement
   ticket (route02 freeze).
4. Tuft/bush cards still brighter than ground family; canopy W
   cluster still merged blobs over roofs. S market lane reads
   darker than main street. Plaza joint pattern slightly
   diamond-regular at close view. NPC nameplates visible UI-hidden
   (pre-existing).
5. Ground macro relief unchanged (flat slab, edge/void at ortho
   52): authored ground mesh lives in briarford_models; true
   macro/medium rework needs that file in a future touch map.

QC owed: independent visual QC of the 3 captures + code review of
authored_dressing ground layer (maker ≠ QC). Device/FPS/touch and
Neonyne verdict: NOT RUN.
