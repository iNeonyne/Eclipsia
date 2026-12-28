# Cast fix cycle18 — enemy candidate validator FAILs repaired in art

No git/commit/push, no `workflows/`, no integration, no `game/` or `art/`
writes. All output in `studio/evidence/cast-fix-cycle18/`. Candidate art
only; look verdict = Neonyne; independent code/validator QC owed
(maker never self-QCs). Validator itself untouched — no waiver, no
threshold change.

Input: `cast-gaps-cycle16/candidate/frames/` (448 frames: pool_acolyte,
standard_remnant, battlefield_brute, corrupted_remnant_boss ×
attack7 + hurt2 + death5 × 8 dirs, 256×384).
Output: `candidate/frames/<id>/{attack,hurt,death}8/` (448 frames, same
names), `candidate/contact_sheet.png`, `metrics.json`, builder
`build_fix.py` (deterministic, PIL+NumPy).

## What was wrong (cycle16, measured)

- Semi-transparent share 25–100% per frame (limit >5% FAIL): baked glow
  halo, soft contact shadow, translucent arc/flash, death alpha-fade.
- Bbox bottom 382–383 vs feet line 368: contact-shadow ellipse below feet.
- Edge contact/padding <2px on pool_acolyte + standard_remnant 112/112
  (driven by the shadow reaching the cell bottom).
- Death tail opaque fraction 0.00–1.54% (floor 5%): f3/f4 fade to
  particles + shadow only.

## Art fix (build_fix.py)

- **attack / hurt / death0 — hard alpha:** binarise alpha at ≥129 (glow
  fringe and shadow gradient removed; slash-arc core and hurt white-flash
  silhouette kept solid), delete baked near-black contact shadow
  (RGB max ≤20, y≥348), trim alpha at feet line y=368 and the 2px cell
  border. Body position, scale and pose unchanged; grounding shadow is
  now the engine's job, not baked soft alpha.
- **death1/2/3 — un-fade the dissolve:** binarise at each frame's fade
  level (65/33/24) so the dissolve dither reads as disintegration, not
  translucency; sink body +4/+10/+22px; grow a grounded ash mound
  (14/24/36px dome, granular texture sampled from that direction's
  death0 lower body, desaturated/darkened) under the dissolving body.
- **death4 — remains, not fade-out:** original was particles+shadow at
  0% opaque. Rebuilt as a heap: death2 body squashed to 50% height,
  widened 5%, darkened/desaturated, on a 50px ash mound, original
  purple particles (alpha ≥65) kept above it. The sprite ends grounded;
  any final fade is a runtime effect.

## Measured after (metrics.json, thresholds mirror sprite_validator enemy tier)

All 448 files, per-file:

| set | opaque % | semi % | bbox bottom | bbox x range | feet_cx | FAIL | WARN |
|---|---|---|---|---|---|---|---|
| pool_acolyte | 8.56–37.92 | 0.0 | 367–368 | 13–249 | 119–138 | 0 | 0 |
| standard_remnant | 7.84–33.63 | 0.0 | 367–368 | 17–246 | 116–140 | 0 | 0 |
| battlefield_brute | 11.74–35.80 | 0.0 | 367–368 | 7–251 | 122–134 | 0 | 0 |
| corrupted_remnant_boss | 10.59–45.90 | 0.0 | 367–368 | 7–251 | 94–158 | 0 | 74 |

- Semi-transparent: **0.0% everywhere** (was 25–100%).
- Feet: bbox bottom **367–368** (was 382–383), no feet WARN.
- Edge: x0 ≥7, x1 ≤251, y0 ≥34, bottom ≤368 — padding ≥5px sides,
  no edge FAIL/WARN (was 112/112 FAIL on two sets).
- Death opaque floor: **7.84% minimum** across all death frames
  (was 0.00% on f4, ≤1.54% on f3); death range 7.84–41.30%.
- No duplicate frames across directions (SHA-256 checked).
- Remaining WARNs are boss-only feet-centre (74 files, cx 94–158 vs
  128±16 design target, inside ±40 FAIL bound): side-view cape hem in
  the bottom band, inherent to the silhouette. WARN, not FAIL; not
  "fixed" by shifting the body off-centre or cutting the cape.

## Validator verdict — honest split

Validator was **not run in this lane** (maker metrics above mirror its
per-file thresholds; independent run owed). Expected from those metrics:

- `sprite_validator.py <id>/attack8 <id>/hurt8 --tier enemy` →
  **VERDICT PASS** all 4 sets (boss feet_cx WARNs only).
- Death `s` subset (`<id>/death8/<id>_death_s_*.png --tier enemy`) →
  **VERDICT PASS**.
- Full 112-file run per set → per-file PASS, but **batch FAIL remains**:
  validator 121 §3 subset expects death={s}, candidate carries 8-dir
  death (matching the 4 already-complete sets and the
  `death_<facing>` runtime contract). That is a contract tension, not
  an art defect; fixing it by deleting 7 death directions would break
  runtime facing, and renaming frames to dodge the check would be
  gaming. No waiver claimed — upstream must either amend the subset
  rule for enemy 8-dir death or accept the batch FAIL with per-file PASS.

## Out of scope / still owed

- Idle/walk frames untouched: they carry the same inherited
  semi/shadow classes if validated; the same `clean()` repair applies
  before any whole-set PASS claim. Atlases/`.tres` not rebuilt here.
- Boss at `--tier boss` still expects 384×512 cell (pre-existing gap);
  this candidate remains enemy-tier 256×384 as in cycle16.
- Integration, in-engine, device, playtest: **NOT RUN**.
- Look/identity: Neonyne verdict. Maker visual check on contact sheet:
  attack/hurt read cleaner hard-alpha, arc thinner but present; death
  reads dissolve → ash mound → remains heap, grounded at the feet line.

## Verdicts

- Semi-transparent / feet / edge / death-opacity FAIL classes:
  **PASS as candidate art** (0 per-file FAILs in 448, measured).
- Full-batch validator PASS: **FAIL** on death-direction subset rule
  only (contract tension above); attack+hurt and death-s partitions
  expected PASS, independent validator run **NOT RUN** in this lane.
