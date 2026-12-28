# Ground fix round 2 — proof/QC preparation pack

Prepared 2026-12-27 by help agent 7/7. **Preparation only**: no live
project edits, no captures taken, nothing integrated or final.
Coordinator/integrator executes; independent reviewer scores.
Ground remains **production candidate, 0 sets final, Gate 1A not
passed** until the re-review passes with this evidence.

Sources read: `eclipsia_game_dev` + `level_design`/
`ground-terrain-design` skills, `Eclipsia/Docs/GROUND-OVERHAUL-REVIEW.md`
(incl. fix-round re-review: FAIL, remaining P0s ranked 1–5),
`your_files/ground-overhaul-benchmark/fixtures.json` (canonical camera
2400×1080, ortho 6.0, 15 fixtures + S1–S6).

## Files

| File | Purpose |
|---|---|
| `01-sorting-walk-test.md` | Behind/in-front walk-test plan + fixtures (review P0-5, R7) |
| `02-arena-telegraph-proof.md` | Real-arena telegraph shot list (P0-5, R9) |
| `03-frozen-tree-gate-checklist.md` | Freeze + gate run checklist (R11, R1) |
| `04-recapture-spec.md` | Same-camera before/after recapture spec (R1) |
| `05-reviewer-scoring-sheet.md` | Scoring sheet: directive + R1–R12 + remaining P0/P1 |
| `fixtures-proof.json` | Machine-readable fixture/shot list for the harness |

## Execution order (integrator)

1. Land fix-round-2 changes; announce freeze (checklist §1).
2. Run frozen gate (checklist §2–3); fix only P0 breakage, re-freeze.
3. Recapture per spec 04 (all 15 fixtures + S1–S6 + details).
4. Sorting walk-test captures (01) and arena telegraph shots (02).
5. Regenerate contact sheets **after** captures; verify mtimes.
6. Hand pack + scoring sheet (05) to independent reviewer who made
   none of the round-2 art/code. Makers never score their own work.

## Honesty rules (from review R1)

- Only Briarford has a true pre-overhaul same-camera before. Round-2
  "before" = fix-round-1 captures in
  `ground-overhaul-benchmark/after/` — label pairs
  `fix1 → fix2`, never "original → improved" except Briarford.
- No stale contact sheets: sheet mtime must postdate every capture
  it contains; verify by listing, not by eye.
- Every capture: colour 2400×1080 + grayscale + 50% derivative +
  JSON sidecar (camera, focus, band, Elyra pos/facing, magenta px,
  per-view renderer/ground-group counts — per-view, not
  session-cumulative; that was a re-review residual).
- Real Unity screenshots only. No PIL/mock/concept substitutes.
- Candidate labelling on every file (`__candidate`), 0 final claims.
