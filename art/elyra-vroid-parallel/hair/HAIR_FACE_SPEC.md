# Elyra hair + face lane — candidate spec

Look target: concept sheet `1000536271_2_pbko.png` — chin-length white bob,
sharp bangs, soft volume, red eyes (low glow, doll-like iris), human skin
face/hands at full health. Playbook 02 Human models + Reference study:
cap + 10–30 large tapered clumps, 1–2 painted highlight bands, fringe above
red eyes, side locks frame (never cover) face, back mass clears scarf/cloak.

## Fit (measured, Base_Female.vrm Face mesh)
- glTF Y-up, front −Z: x ±0.108, height 1.354 (chin) – 1.587 (crown),
  nose z −0.107, back of head z +0.041. Darkness_Shibu head is ~same width
  (±0.107) but +0.034 taller — refit root_z/tips +0.03 if that base wins.
- Blender glTF import maps (x,y,z)→(x,−z,y): front = +Y, nose y +0.107.
  Head centre (0, +0.028, 1.475). NOTE for integrator: hair GLB front is
  Blender +Y → glTF −Z, same facing as the VRM; no rotation fix needed. Hair outer Rx 0.124 / Ry 0.098 (≈12–19 mm proud of skull).

## Hair build (`build_hair.py`, deterministic, headless)
- `elyra_hair_cap`: ellipsoid scalp shell (0.117×0.093×0.122), cut below
  z 1.448 and at front hairline z 1.525; double-sided, band texture by height.
- `elyra_hair_clumps`: 18 solid tapered clumps (6-gon loft, root→sharp tip),
  no alpha cards: 5 fringe (tips z 1.483–1.510, centre longest, slight sweep —
  eyes ≈1.458, so bangs clear them incl. iso top-down), 3+3 side locks to
  chin/jaw (tips 1.355–1.375, x ≈ ±0.12 framing face), 7 back clumps chopped
  (tips 1.350–1.385, above scarf wrap ≈1.33 → clears scarf/cloak at rest).
- UV: u around clump, v root→tip. `elyra_hair_band.png` (128×256): cool
  grey-blue root shadow → white highlight band v≈0.58–0.78 → soft tip shadow,
  darker clump edges for separation on light backgrounds. Principled,
  roughness 0.5, texture embedded in GLB. Bone-white #F2F2E6 family, shaded
  cool so it does not blow out to a white blob.
- Export: `elyra_hair.glb` (cap+clumps only, +Y up, transforms applied).
  Preview face/iris discs are NOT exported. No skinning yet — parent to
  J_Bip_C_Head (rigid) or weight 100% head; hair-tip bones later if wanted.

## Red-eye material / texture tweak (apply on VRoid face materials)
VRoid face material slots (both bases): `F00_000_00_EyeIris_00_EYE`,
`…_EyeWhite_00_EYE`, `…_EyeHighlight_00_EYE`, `…_FaceEyeline/Eyelash/Brow…`,
`…_Face_00_SKIN`. Tweak, do not rebuild face geometry:
1. EyeIris base-colour texture → `elyra_eye_iris_red.png` (256², this folder):
   near-black pupil, deep-red inner iris → Eye Red #CB1E2E rim, dark limbal
   ring, white highlight dot, faint glow wedge. If keeping VRoid iris UV
   layout, recolour existing texture instead: hue-shift iris pixels to
   #CB1E2E, darken pupil/limbal ring, keep highlight white.
2. Emissive: #73050A at low strength (≈0.25–0.4 in Blender Principled /
   MToon emissive) — "low glow" per sheet, readable at iso, not neon.
3. EyeWhite: keep near-white, slight cool tint; Eyeline/Eyelash: near-black
   #121016; Brow: soft grey (white hair → brows light grey, not black).
4. Skin (`Face_00_SKIN` + body skin): human skin, full health — no robotic
   plates/cracks on face or hands in this state; damage-state swap is a
   separate later mesh/shader (playbook 02), not this lane.
5. Red gems elsewhere (ear units/dress) reuse Eye Red #CB1E2E + same low
   emissive so eyes/gems read as one accent family.

## Limits / NOT RUN
- Candidate only: fit judged on Blender Cycles preview vs imported VRoid
  face, not in Blazium, not at gameplay iso camera, no head-turn/dash
  clipping test vs scarf/cloak (those lanes not integrated here).
- Clumps are rigid lofts (no hair bones/spring); cap is an open shell.
- Eye disc position in preview is estimated (±0.036, +0.0905, 1.458) Blender;
  confirm against actual iris UVs when applying the texture tweak.
- No independent QC; maker preview only.
