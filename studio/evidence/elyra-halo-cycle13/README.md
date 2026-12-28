# Elyra halo H0–H4 candidates (A/B/C) + 8-dir turnaround spec — cycle13

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Date: 2026-12-28. **CANDIDATES ONLY.** Halo damage layers derived from
the A/B/C candidate halo layers; **not hand-authored final art**.
**Palette PENDING** (placeholder ramps), **ear resolved none (D22)** — gold disc in composites is non-conforming, to be removed in rebuild,
**Neonyne look verdict PENDING**. No `git add`/commit/push by this
lane, `workflows/` not touched, no integration.

> **D22 UPDATE (Neonyne, 2026-12-28):** halo layers/pattern are
> unaffected as layers, but every **composite** here inherits a
> D22-non-conforming body (chest core, ear disc, purple scarf).
> D22: short BLUE spine core upper back/3 segments, no chest core,
> NO ear units (resolved none), purple inside lining only (purple
> scarf out, ⚠ scarf ambiguity flagged), dress gold minimal, no
> centre panel, blue allowed D21. **Rebuild bodies, then
> re-composite halo stages**; composites are not final-look
> approval candidates as-is. `workflows/` sync owed.

Sources: A `studio/evidence/elyra-pixel-candidate-cycle10/`,
B/C `studio/evidence/elyra-pixel-bc-cycle11/` (body / halo /
crystals12 layers + composites). The older master-cycle10 B halo set
(different source, pre-blue-core) was **not** used; its H0–H4 read
(hairline → cracked → right-lower segment missing → absent) is the
stage definition followed here, re-derived on the current A/B/C set.

## Halo states (all poses, one crack pattern)

Pattern defined once in halo-local ellipse angle theta
(`atan2((y-cy)/ry, (x-cx)/rx)`; −90 top, 0 viewer-right, +90
bottom/front arc hair-occluded, ±180 viewer-left), applied identically
to A/B/C so cracks sit in the same place within a stage across poses
while geometry follows each pose's own ring (ellipse fits in
`metrics.json`: A c(130.5,40) r(27,10) / B c(122,42.5) r(28,11) /
C c(127.5,41) r(28,10)):

- Primary crack **P θ=−38°** (upper right), secondaries
  **S1 θ=−118°** (upper left), **S2 θ=+32°** (right-lower).
- **H0 full** — source halo layer unchanged.
- **H1 hairline** — P recoloured near-black (placeholder ramp
  `#050508`), ring complete, 0px removed.
- **H2 cracked** — P opens (alpha gap), S1+S2 hairlines, P edges
  darkened to placeholder dark bronze `#4A361C`.
- **H3 fractured** — right-lower segment θ∈[−14°,+58°] removed
  (contains S2), P gap widened, S1 hairline widened, fractured
  ends darkened.
- **H4 absent** — empty layer.

Method (`build_elyra_halo_cycle13.py`, reproducible): alpha
removal/recolour of existing halo-layer pixels only — no resampling,
no new colours (stays on placeholder ramps), **Pixel Snapper not
used**. Body and crystals12 layers untouched; composites =
body + crystals12 + halo stage. Asserted in-script: alpha monotonic
H0=H1>H2>H3>H4=∅ per pose, and **H0 composite == source candidate
exactly** (byte-identical pixels) for A, B and C.

## Measured metrics (`metrics.json`)

| Pose | H0 halo px | H1 | H2 | H3 | H4 | Colours (all stages) | Semi-transp. |
|---|---|---|---|---|---|---|---|
| A regal | 340 | 340 (−0, 5 recol.) | 333 (−7) | 268 (−72) | 0 | 43 | 0 |
| B ready | 340 | 340 (−0, 5 recol.) | 334 (−6) | 256 (−84) | 0 | 44 | 0 |
| C gentle | 308 | 308 (−0, 4 recol.) | 301 (−7) | 243 (−65) | 0 | 45 | 0 |

H3 removes ~21–25% of the ring (right-lower arc); H1 is deliberately
subtle (hairline) — judge it on the 3x head crop, H2/H3/H4 read at 1x.

## Validator (honest)

`tools/studio/sprite_validator.py --tier elyra --no-directions` on
A H0/H4, B H0/H3/H4, C H0/H4 composites (`validator-report.txt`):
**VERDICT PASS** (exit 0); B carries the known feet-centre WARN
(x155 vs 128, ready-stance weight shift, inherited from cycle11).
Halo layers alone are not elyra-tier subjects (partial layers).
Validator does not verify halo stage/crack pattern — look verdict.

## 8-direction turnaround

`8DIR_TURNAROUND_SPEC.md` + `turnaround_8dir_candidate_plan.png`:
spec and candidate plan only — **no turnaround art authored**.
Phase 1 = idle-A-family 8-dir (48 layers: 8 body + 8 crystals12 +
32 halo H0–H3), true S authored from A (A is 3/4 front, not a locked
S frame), per-dir visibility table, halo crack-azimuth rotation
convention (sign to lock on first se/sw pair), no-blind-mirror
policy, production order, acceptance checklist. B 8-dir / C talk
subset {s,se,sw} phased after look verdict.

## Files

- `elyra_idle{A,B,C}_halo_h{0..4}_256x384.png` — 15 halo layers
- `elyra_idle{A,B,C}_candidate_h{0..4}_256x384.png` — 15 composites
- `contact_sheet_halo_ABC_H0-H4_dark_1x.png` (3 poses × 5 stages)
- `preview_halo_headcrop_ABC_H0-H4_dark_3x.png` (halo readability)
- `preview_halo_B_H0-H4_checkerboard.png` (transparency proof)
- `turnaround_8dir_candidate_plan.png`, `8DIR_TURNAROUND_SPEC.md`
- `metrics.json`, `validator-report.txt`, `build_elyra_halo_cycle13.py`

## Known deltas / debt (for look verdict)

- Crack side/pattern (P upper-right, H3 right-lower missing) is a
  candidate choice, not canon-locked — flip/relocate is a theta
  constant change in the build script.
- H1 hairline may read too subtle at gameplay size; widening is
  trivial, removing subtlety entirely would collapse H1 into H2.
- Halo ring geometry inherits A/B/C extraction (thick gold ring,
  front arc hair-occluded); hand-author pass may thin/regularise it.
- Centre cloth panel, purple hem lining, alpha-filled concavities,
  crimson eye blobs: inherited A/B/C cleanup debt, unchanged.
- Ear disc/chest core/purple scarf D22-non-conforming in composites; palette placeholder pending.

## Verdicts

- Halo H0–H4 layer candidates A/B/C (15 layers + 15 composites): **PASS** (maker conformance)
- Sprite validator (sampled composites incl. H3/H4): **PASS** (B feet WARN only)
- 8-dir turnaround spec + candidate plan: **PASS** (spec only)
- 8-dir turnaround art: **NOT RUN** (7 dirs + true S owed)
- Hand-authored final: **NOT RUN**
- User look verdict (halo pattern, rebuilt A/B/C, palette, scarf): **NOT RUN** — required (ear resolved none D22)
- Integration: **NOT RUN**
