# Ground camera-proof pack — reviewer preparation (2026-12-27)

Status: **preparation only.** No screenshots were captured for this pack
(the ground integrator is mid-work in `~/workspace/Eclipsia`; Unity
contention avoided). Everything here is candidate-evidence plumbing,
not final art evidence. Gate 1A is not passed; strictly-final remains
10 HD props. Maker ≠ reviewer: whoever integrated the ground must not
score it with `scoring-sheet.md`.

Skills followed: `eclipsia_game_dev`, `level_design` +
`ground-terrain-design.md`, `game_making_workflow` (fixed cameras,
same position before/after, phone size, no moving goalposts).

## Files

- `shot-list.md` — the 10-part terrain showcase mapped to exact
  Chapter 1 fixtures (coordinates, band, camera) + ground-only
  showcase boards S1–S6, with gaps named.
- `shots.json` — same shot list machine-readable for the capture pass.
- `scoring-sheet.md` — fill-in independent reviewer sheet.
- This README — original-vs-improved comparison protocol.

## Canonical camera (frozen, do not improvise)

Source: `~/workspace/your_files/ground-overhaul-benchmark/fixtures.json`
+ integrator tool `Assets/Editor/GroundOverhaulScreenshot.cs`
(read-only inspection 2026-12-27).

- Resolution **2400×1080** (20:9 landscape), orthographic.
- Ortho half-height **6.0** = designed view
  (`ElyraMetrics.CameraOrthoHalfHeight = 6.0`). Note honestly:
  POCO-solved gameplay ortho is 6.354 at 1220 px height
  (`PixelPerfectCameraMath`); the benchmark freezes 6.0 so
  before/after are comparable. One extra gameplay-ortho pass at
  6.354 on two fixtures (briarford-market, battlefield-clearing)
  is listed in the shot list as a readability sanity check, never
  as a substitute pair.
- Camera render position = `IsoMath.GroundToRender(focus, band)
  + (0, +1.2)`, z = −10. Briarford-market before/after pair is the
  one exception: exact legacy camera focus (43,−32), ortho 7.6,
  lift +1.6, matching the existing city screenshot.
- Elyra teleported to focus + (−1.2, −1.6), idle, same facing both
  sides; day stage; DepthLayers on; no dialogue/night/interior
  forcing; HUD as in existing captures (none visible).
- Animated water frozen at t=0 (harness must pin `Time.time`;
  `EnvVfx256View` otherwise animates). Ground choice/tint/tufts are
  world-coordinate hash deterministic — same seed both sides.
- Derivatives per capture: colour 2400×1080, grayscale, 50%
  nearest-neighbour 1200×540
  (`ground-overhaul-benchmark/tools/ground_metrics.py derivatives`).
  Derivatives are review aids derived from the real capture, never
  presented as captures themselves.

## Original-vs-improved comparison protocol

1. **Real Unity screenshots only.** Captures come from the actual
   game scene via `GroundOverhaulScreenshot.CaptureFixtures` /
   `CaptureShowcase` (batchmode, scene never saved) or an equivalent
   in-scene tool. No PIL/mock/concept/contact-sheet substitutes, no
   caption/footer edits on the image, no recolouring. A failed or
   licence-blocked capture is reported as blocked, never replaced.
2. **Same camera or it is not a pair.** A before/after claim needs
   identical focus, band, ortho, lift, resolution, Elyra position/
   facing, stage and seed. Only `briarford-market` currently has an
   exact legacy-camera before. The other legacy before shots
   (millrace/shelf/banner at ortho 5.5/5.2, Greybox foci at solved
   5.625) prove the before *look* as context; they must be labelled
   `candidate-legacy (different camera — context only)` and never
   scored as same-camera improvement.
3. **If the integrator has already switched the ground**, a true
   canonical-camera "before" no longer exists for the other 14
   fixtures. Do not fake one (no toggling art back for a photo
   unless the integrator provides a supported legacy-ground switch
   and labels it as such). Score those fixtures absolute against
   the scoring sheet + legacy context, and say so in the verdict.
4. **Naming:** `before/<fixture-id>__before__candidate-legacy.png`,
   `after/<fixture-id>__after__candidate.png`. Never overwrite a
   before. Files with `transitional-race` in the name (captured
   while parallel edits raced) are **invalid evidence** — exclude
   from scoring, keep only as a record of the race.
5. **Honest labels on every image shown:** real Unity screenshot,
   candidate art (not final, not phone capture), fixture id,
   camera, date. Ground-only showcase boards are labelled
   "showcase board, no props/actors — not a gameplay view".
6. **One fast pass after integration:** freeze the tree (no parallel
   edits during capture — the truth-gate lesson), run
   `CaptureFixtures` then `CaptureShowcase` once, generate
   derivatives, record active/merged renderer counts from the
   capture log per fixture, then hand the untouched set to the
   independent reviewer with `scoring-sheet.md`. Any recapture after
   a fix is a new dated set; old sets are kept, not overwritten.
7. **Review order per fixture:** colour at 100% → 50% (phone-size
   proxy) → grayscale (value/hierarchy) → before pair if it exists.
   Score grid/repetition/transitions/depth at 100%, readability and
   hierarchy at 50% and grayscale.

## Known gaps the reviewer must not paper over

- Showcase **S6 combat-quiet board** is spec-only in
  `fixtures.json`; integrator tool implements S1–S5. Combat
  readability therefore rests on battlefield-crater-approach +
  battlefield-clearing fixtures until S6 exists.
- **Snow and sand** families from the overhaul directive have no
  Chapter 1 biome; they can only appear on a showcase board if the
  art exists. Absence in-world is correct, not a fail; absence from
  the asset set is a scope note for later chapters.
- Rocky/scree was a missing family at benchmark-spec time;
  `wilds-spire-rocky` is its proof fixture — score what is actually
  in frame.
- Editor captures use unpacked source textures; Android ASTC atlas
  quality and on-device readability remain device proof, owed
  separately (APK is Neonyne's gate).
