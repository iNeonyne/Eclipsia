# Independent reviewer scoring sheet — ground fix round 2

Reviewer: independent (made none of round-2 art/code). Score from
captures/metrics/gate log on the frozen revision, not filenames.
Verdict words: PASS / Partial / **FAIL**. Any bold FAIL = send
back, 0 final. Candidate ≠ final; final needs consistency
side-by-side + measured rubric + in-engine playtest + device proof
where applicable.

## A. Directive goals (Neonyne, 2026-12-27 03:17)

| # | Goal | Verdict | Evidence |
|---|---|---|---|
| D1 | Flat grid eliminated | | |
| D2 | Repetitive/low-quality textures gone | | |
| D3 | Materials rich/continuous (grass/dirt/mud/gravel/cobble/stone/rock/moss/sand/snow/water-edge) | | |
| D4 | Variants/autotiling/transitions authored, corners true | | |
| D5 | Depth: shading, contact shadows, foundations | | |
| D6 | Composition handcrafted, not artificial rectangles | | |
| D7 | Showcase original-vs-improved at gameplay cameras, honest pairs | | |
| D8 | Decorations not counted as ground quality (S1 ground-alone) | | |

## B. Rubric R1–R12 (carry-over, with round-1 verdict)

| # | Rubric | Was | Verdict | Evidence / metrics |
|---|---|---|---|---|
| R1 | Same-camera honesty, fresh contact sheets, sidecars | Partial | | |
| R2 | Material field: dominant 60–75%, transition <8%*, checkerboard <1.5%, singleton <6%, straight runs | FAIL | | dominant __/15, transition __/15, runs __/15 |
| R3 | Value hierarchy, grayscale route/hazard/safe, marble vs actors | Partial | | |
| R4 | Transitions/corners: reverse/concave/peninsula/T/three-material, no frame line | Partial | | |
| R5 | Roads: bend with cause, width breathes, junction is a place, hierarchy in grayscale | FAIL | | |
| R6 | Water: one system, banks, no lane-lines, ford/bridge, collision=edge | Partial/FAIL | | |
| R7 | Height/foundations/sorting walk-test in production art | FAIL | | W1–W10 result |
| R8 | Repetition: S1 checker/motif/frame, tuft habitat | FAIL | | |
| R9 | Combat quiet + arena telegraphs 50%/grayscale | Partial | | T1–T10 safe-area yes/no |
| R10 | Performance: atlas pages/budget, ASTC, per-view renderers, mip/shimmer | Partial | | |
| R11 | Regression: frozen gate log, self-tests, validators, mutation check | Partial | | |
| R12 | Believability: places not patches, lore in ground, field/graves, cleansed scar | Partial | | |

\* Or recorded spec revision with reasoning, made before scoring.

## C. Remaining P0s from re-review (each must close)

| # | P0 | Closed? | Evidence |
|---|---|---|---|
| P0-1 | Pool rectangles + cobble/marble inset frame line gone (not softened) | | corruption-front, clearing, marsh, S1/S2, shelf |
| P0-2 | Settlement field composition gates (Briarford/Millow/shelf/sanctuary) | | metrics per window |
| P0-3 | S1 repetition: dirt/marble checker, rocky motif, tuft habitat (none on marble) | | S1 100%/50%/close |
| P0-4 | Water read: no full-length white flow lines, marsh checker gone, Elyra restaged | | millrace/marsh/banner/ford |
| P0-5 | Sorting walk-test + foundation/threshold + attached shadow + arena telegraphs | | docs 01/02 captures |

## D. P1 checklist (score, don't block unless regressed)

Roads as places · marble value on device · S5 production slope/
stairs · atlas 2-page budget + Android ASTC + mip decision ·
field/graves families · cleansed scar · animated water/foam ·
ford/bridge/millrace pieces · device FPS/thermal + light-ground
check (needs Neonyne APK go) · canonical original befores if a
pre-overhaul revision appears.

## E. Verdict block

- Overall: PASS / FAIL send back. Ground sets final: __ (expect 0
  until device proof where applicable).
- Gate 1A: passed / not passed (ground alone cannot pass it).
- Claims rejected/downgraded: ___
- Remaining P0/P1 ranked: ___
- Final Assets Space promotion: none / list with per-set evidence.
