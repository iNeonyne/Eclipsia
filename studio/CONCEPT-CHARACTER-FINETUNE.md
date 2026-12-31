# Concept + character pipe fine-tune (2026-12-31)

Goal: good results, not more candidates. Decisions, owner-changeable.
No hand-drawn, generated/script/3D only, variants easy, money excluded,
POCO not blocking lanes. Current QC bar 85+85, below-bar no owner
pictures unless explicitly asked. Chapter1 NOT READY, Slice NOT PASSED,
final art 0.

## Why results were bad (measured)
- Concept generation drifts proportions (2.7-5.5 heads vs target),
  halo/scarf/cape/blade-hand change per view. Rounds 76/81, 78/66, 72/61.
- Chibi concept v1 PASS 87/86 but face weird; v2 FAIL 83/81.
- Concept->pixel conversion FAIL 72/62: averaging/quantize kills face,
  halo breaks, gold trim; dark bodysuit/cape/scarf/hair merge.
- Tree/env lesson transfers: silhouette/anchors first, render tricks after.

## New mandatory stages
1. **Anchor sheet first** (`concept-character anchor-sheet`): parametric
   proportion guide, zones halo/face/clasp/cape/blade/feet, min feature px.
   Generate/edit concept against the sheet, not free-form.
2. **Simplification sheet**: concept redrawn-by-generation/script into
   flat palette blocks, exaggerated anchors (see spec JSON rules).
   Painted concept is reference only, never converted directly.
3. **Simplify-check gate** before sprite build: colours at 128, erosion
   survival (thin features), dark-merge share, edge density, width.
   FAIL = simplify again, do not convert and hope.
4. **Sprite-check gate**: 160 cell, baseline 144±2, colours <=34,
   binary alpha, thin-feature survival. (Found: earlier pixel test
   baseline was 160, not 144 — machine gate catches what eyes missed.)
5. **Variants by script** (`variant`): hue variants of saturated pixels,
   skin/outline protected. Outfit variants = part/material swap + rebake,
   never per-frame redraw.
6. **Route decision by experiment**, not opinion: 7 frames/pipe
   (front idle, side walk x4, back-diag idle, front attack, variant),
   blind IQC, gates lexicographic, max 3 fix rounds. See matrix below.

## Anchor rules (Elyra, transferable)
- Face: red eye 4-5x3px + lash + brow + mouth only. No nose detail,
  no blush, no star/clasp micro-detail (lost at 128).
- Halo: >=2px thick, breaks >=3px visible in EVERY view incl front,
  air gap >=3px, locked tilt.
- Scarf clasp >=5px single anchor, no duplicate chest diamond.
- Cape: 5-7 large irregular flame tongues >=8px wide, narrow magenta,
  no flag stripes, hem above feet baseline.
- Blade >=4px wide, hand connected in side/back views, correct hand.
- Dark-on-dark: rim/value separation >=40 luminance between bodysuit,
  cape, scarf, hair shadow.
- Back: open-V raised/narrow, 3 blue cores spaced to survive 128.

## 2D vs 3D vs hybrid (predicted, experiment decides)
| | 2D concept->pixel | 3D render->pixel | Hybrid puppet |
|---|---|---|---|
| Front idle | best style | weakest (52/44 prior) | good, parts oversized |
| Face/halo 128 | known loss | loss unless geometry exaggerated | best control, dedicated parts |
| 8 dirs | 8x drift | free rotate | ~112 part sprites hidden cost |
| Temporal | pop risk | best | joint gap risk |
| Variants/2nd char | regenerate | material swap, rig reuse | part swap, rig reuse |
| Kill gate | drift/temporal | quality jump 52->85 unlikely | back-diag parts/joints |

Decision: gates first (85/85 front + walk separately, >=6/7 anchors,
proportion 128±2/head 32±2, zero per-frame manual touch). Multiple pass:
quality40 consistency25 marginal-cost20 reuse15. None pass: fix top
defect once, retest failed frames only; still fail = owner decision on
design density vs standard, not more churn.

## Tool
`studio/tools/concept-character/concept_character.py`
anchor-sheet / simplify-check / sprite-check / variant / compare-routes.
Tests 4/4 PASS (manual harness, pytest absent). Proof: v2 front crop
simplify-check FAIL colour explosion 4100 at 128; pixel test sprite
FAIL baseline. Mechanical PASS never = art PASS.
