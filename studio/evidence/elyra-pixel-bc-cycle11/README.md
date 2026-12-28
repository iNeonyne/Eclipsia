# Elyra Idle B + C 256×384 pixel candidates — cycle11 (maker only)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Date: 2026-12-28. **CANDIDATES ONLY.** Generated-source cleanup, **not
hand-authored final art**. User (Neonyne) look verdict required before
any integration. No `git add`/commit/push by this lane, `workflows/`
not touched, no asset integration.

> **D22 NON-CONFORMING (Neonyne, 2026-12-28, cycle 13):** B/C carry a
> **blue chest core** (D22: short BLUE **spine** core, upper back,
> 3 segments, no chest core), gold **ear discs** (D22: NO ear units,
> resolved none), and **purple scarves** (D22: purple inside lining
> only — purple scarf now out on a literal reading; ⚠ scarf
> ambiguity flagged, replacement not invented). Dress gold
> re-check vs **minimal**; **no centre panel**. **Rebuild owed**
> (A/B/C together) before final look approval; candidates only,
> not integrated. Blue allowed per D21. `workflows/` sync owed.

Same-costume variants of the cycle10 Idle A candidate
(`studio/evidence/elyra-pixel-candidate-cycle10/`), built to its B/C
spec table: identical costume (combat gown, high-slit layered skirt,
armoured thigh boots, black cloth gloves gold trim, purple scarf),
**blue chest core**, **reduced dress gold**, 256×384 cell, feet
baseline 368, body/halo/crystals-12 layer split, 12 white crystals,
≤64 colours, purple <15%.

- **Ear unit PENDING (disc / fin / none) — NOT locked.** Both poses
  keep the source gold disc as placeholder only, same as A.
- **Palette PENDING.** Identical placeholder ramps to Idle A
  (`palette-placeholder-ramps.txt`, 44 colours); not final colours.

## Sources

Same generated series as Idle A (1312×1632, dark-grey ground), so the
set is one costume, not two:

- B ready: `~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-b-0-a53ea4a8-e1a3-4d21-94f5-d3e113798f71.webp`
- C gentle: `~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-c-0-7d73165d-8f8d-4d8c-ba05-4c36b6b820f6.webp`

The earlier B in `studio/evidence/elyra-pixel-master-cycle10/` (different
source, no blue core, pre-lock-change gold/ear state) was **not** used;
reconcile/retire it against this set at look verdict — not decided here.

## Method (`build_elyra_pixel_bc.py`, reproducible)

Same pipeline as Idle A: PIL/scipy border-flood background removal,
halo-interior pocket removal, **Unfaker** downscale `--scale 4.58
-m dominant --no-elastic` (identical scale = identical character size
across A/B/C), Unfaker quantize to the identical placeholder ramp
palette, crimson eye emphasis, blue core over the sternum disc
(B centre 123,106 / C 127,103 in downscaled space), dress-gold
reduction (dim → dark bronze placeholder, brightest → muted antique
gold; halo/ear gold untouched), layer split, feet baseline 368.
**Pixel Snapper BANNED, not used.**

Pose-specific cleanup:

- Crystals classified as detached white components (white fraction
  >0.4); dark detached fragments ≥50px (dress/hem pieces, enclosed
  pockets) stay with the body — same alpha-filled-concavity debt as A.
- **B:** 12 detached crystals, plus 2 white shards merged into the
  swung scarf tail; the merged shards were removed (3,782 source px,
  bright-neutral mask in two boxes) so visible crystals = exactly 12,
  all in the crystal layer. Scarf ribbon tips separated by this read
  as detached ribbon fragments in the body layer (97px + 95px).
- **C:** 13 detached crystals; smallest (1,280 source px) dropped →
  exactly 12, same rule as A.

## Measured metrics (`metrics.json`)

| | A regal (cycle10) | B ready | C gentle |
|---|---|---|---|
| bbox | [10,29,244,368] | [4,31,250,368] | [11,30,244,368] |
| feet baseline | 368 | 368 | 368 |
| opaque px | 24,932 | 31,045 | 28,221 |
| opaque colours | 43 | 44 | 45 (≤64 ✓) |
| semi-transparent px | 0 | 0 | 0 |
| purple (validator def) | 7.71% | 6.65% | 7.62% (<15% ✓) |
| blue core+glow px | 134 | 116 | 124 |
| dress gold before→after | 648→209 | 937→349 (−63%) | 744→278 (−63%) |
| layer px body/halo/crystals | 23,481/340/1,111 | 29,756/340/949 | 26,768/308/1,145 |
| crystal components | 12 | 12 (31–179px) | 12 (59–179px) |

Dress-gold-after is higher than A in absolute px because the wider
poses show more trim/boot straps; the reduction treatment and ratio
are the same. Layer reconstruction (body+crystals+halo) equals the
composite exactly for both poses (asserted in the build script).

## Validator (honest)

`tools/studio/sprite_validator.py --tier elyra --no-directions` on
composite + body per pose (`validator-report.{txt,json}` per pose):
**B VERDICT PASS** with feet-centre WARN (x155 vs 128 — ready-stance
weight shift, same WARN class as cycle10 master B); **C VERDICT PASS**
clean. The validator now implements D21 (blue allowed / blue core
approved), so no expected-FAIL as in cycle10. It does not verify pose,
costume, core, ear unit or hems — that is the user look verdict.

## Spec conformance / known deltas (for look verdict)

- **B ready:** weight shifted, knees bent, one foot forward, torso
  turned, chin down, sterner gaze, scarf swings out/back ✓. Arms are
  out/down in a ready guard rather than spec lead-hand chest-high;
  crystal orbit is the source orbit (≈A positions, 7L/5R by count),
  not yet tightened/forward-biased — crystals are a separate layer,
  so orbit tightening is a layer reposition in the hand pass.
- **C gentle:** weight even, shoulders dropped, head tilt, softer
  gaze down ✓. One hand is raised to the scarf/chin rather than spec
  hands-low-clasped or hand-over-core; scarf drapes to one side, not
  forward over the shoulder; crystal orbit ≈A (7L/5R), not yet
  lower/wider — same layer-reposition note as B.
- Halo is the level ring in both (B tilt marginal at best).
- Centre cloth panel, purple hem lining, alpha-filled concavities,
  crimson eye blobs: same cleanup debt as Idle A, unchanged.
- Ear disc + chest core + purple scarf: **D22-non-conforming** (see banner); palette placeholder (pending).

## Files

- `elyra_idleB_candidate_256x384.png`, `elyra_idleC_candidate_256x384.png`
- `elyra_idle{B,C}_{body,halo,crystals12}_256x384.png` — layer mocks
- `preview_ABC_dark_2x.png` (A cycle10 | B | C, for look verdict),
  `preview_{B,C}_dark_{1x,2x}.png`, `preview_{B,C}_checkerboard.png`,
  `preview_{B,C}_layers_dark.png` (body | halo | crystals)
- `palette_placeholder_sheet.png` (labelled PLACEHOLDER),
  `palette-placeholder-ramps.txt`, `palette-placeholder.json`,
  `quantize-manifest-{B,C}.json`
- `metrics.json`, `validator-report.txt`, `validator-report-{B,C}.json`,
  `build_elyra_pixel_bc.py`

## Verdicts

- Candidate production (size/alpha/colours/purple/layers/12 crystals): **PASS**
- Sprite validator: **PASS** both poses (B feet-centre WARN only)
- Hand-authored final: **NOT RUN** (this is cleanup, not final art)
- User look verdict: **NOT RUN** — required on D22-rebuilt A/B/C
  (incl. B/C pose deltas above, scarf clarification, palette,
  master-B reconciliation; ear resolved none)
- Halo H1–H4, 8-dir sets, integration: **NOT RUN**
