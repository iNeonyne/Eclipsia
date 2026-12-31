# QC calibration eval set — Eclipsia (adopted 2026-12-30)

Source: workflow research 2026-12-30 item 2 (owner adopted).
Problem: QC scoring is an uncalibrated LLM judgement (bar now ≥85). Makers have
claimed 75–76.7 on packs independent QC scored 57–68 (TRUTH.md);
the owner has repeatedly caught basic defects QC passed. This file
seeds a fixed eval set of 20 real failures so QC can be measured
against known-bad cases and against owner verdicts, instead of
trusted on vibes.

Bar (raised owner 2026-12-31, supersedes 75+75): QC ≥85 + style ≥85
to lock/final; 70–84 usable for
integration/device proof only; <70 redo; maker never self-QC;
owner look verdict final; candidate ≠ done.

## How the eval set works

1. **Frozen cases.** Each case below is a real past failure with a
   binary check. The expected QC verdict for every case is FAIL
   (score <85, or blocker named) — a QC pass that scores any case
   ≥85 without naming its defect is a calibration miss.
2. **Blind run.** Periodically (new QC agent/skill, bar change, or
   monthly), a QC lane scores the cases from their evidence
   (proofs/files/history as labelled) without reading this file's
   expected column first. Coordinator compares after.
3. **New failures join.** Every owner rejection of a QC ≥85 item,
   and every defect the owner catches first, becomes case 21, 22, …
   with source + binary check, before the fix lane starts.
4. **Cases retire only** when the failure class is mechanically
   impossible (validator/gate proves it), never because it is old.

Source labels: `[owner]` owner verdict/history summary ·
`[research]` workflow-research-2026-12-30 · `[repo]` TRUTH/CURRENT ·
`[brief]` Stage A brief naming the failure. Where evidence files no
longer exist in-repo (rebuild archive), the case is scored from the
recorded description — that limitation is stated, not hidden.

## The 20 seed cases (expected: FAIL / blocker named)

| # | Failure | Source | Binary check (pass = defect absent) |
|---|---|---|---|
| 1 | Well shipped with floating parts | [owner][research] | Every part touches/supports another part or ground in side + 3/4 views? |
| 2 | Style drift: brighter/warmer Village palette clashed with muted anchor; iso house "lost the style" | [owner] | Palette/density matches the named style anchor side-by-side at game size? |
| 3 | Old-rule work continued after direction revoked (iso work post-rebuild) | [owner][research] | Lane brief cites current TRUTH/delta spec, not a superseded lock? |
| 4 | Town "way too empty" — flat, sparse settlement | [owner][research] | Scene has all 5 detail layers (texture/trim/props/ground/light-life) without empty plots? |
| 5 | Elyra chibi/off-model; owner: "Not Elyra yet" | [owner][research] | Adult proportions + concept5 (sha256 58051871…) match: white bob/head-hair as shown, crimson eyes, broken segmented gold halo, purple scarf, bodysuit + long flame cape, NO petal dress? |
| 6 | Face-texture pass made faces worse than before (facetex) | [brief] | Before/after at game size: new face reads better than the version it replaced? |
| 7 | Atlas V-flip: texture regions mirrored vertically on model | [brief] | UV rects map to intended atlas regions (spot-check asymmetric marks top vs bottom)? |
| 8 | Inverted-hull outline covers face/detail instead of edging silhouette | [brief] | Outline visible only at silhouette; face/trim detail unobscured at 640? |
| 9 | 1,923 draw calls in proof scene (mobile budget ~≤500 target) | [research] | Draw calls measured and ≤ agreed cap for the scene class? |
| 10 | Decision presented with missing picture (not ready to judge) | [owner][brief] | Every option has a viewable pic at game size before owner is asked? |
| 11 | Boxy torsos/simple faces claimed 75–76.7; independent QC 57–68 | [repo] | Independent (non-maker) QC score recorded, and torsos/faces read non-boxy in context? |
| 12 | Day/night ground grid defect shipped in candidate pack | [repo] | Ground shows no unintended grid/seams at game size, day and night grades? |
| 13 | Elyra looked out of place beside town (scale/style mismatch in context) | [owner] | Character proved in situ beside buildings/props at game size, same style family? |
| 14 | Terrain "very flat", game "lacks details" | [owner] | Height/trim/micro-prop variation present; not a flat plane with objects on it? |
| 15 | Detail added as noise/cramped clutter (overcorrection of #4/#14) | [owner] | Paths/doors/objective readable; detail does not block movement or sightlines? |
| 16 | Idle floating crystals / weapon canon violation (A-114: shards on attack only) | [owner][repo] | No idle crystals; one crystal blade in Ch1; RED telegraphs only? |
| 17 | Model built before concept picked (concept-first rule skipped) | [owner][repo] | Owner-picked concept exists and model matches it feature-for-feature? |
| 18 | Candidate presented as done; maker self-QC | [owner][repo] | Done claim backed by validator PASS + independent QC + integration + owner verdict, all four named? |
| 19 | Placeholder Needs-you: decision asked before options/QC ready | [owner] | Options complete with QC notes; owner verdict is about taste, not missing basics? |
| 20 | Headless PASS reported as playable; device NOT RUN hidden | [repo] | Report separates logic PASS from POCO install/FPS/touch, NOT RUN named? |

Cases 1, 6, 7, 8, 9 are mechanical-check candidates: when the GLB/
asset gate (research item 3) can prove them, they move from LLM QC
to the validator and this set keeps them as gate regression cases.

## Re-judged under the 85 bar (2026-12-31, scores unchanged)

| Candidate | Visual/style | Old 75 bar | New disposition |
|---|---|---|---|
| rd_mimic v2 conversion | 77/75 | would lock | FAIL lock, usable candidate/integration only |
| Proof art | 65/68 | FAIL | FAIL, redo (<70) |
| Unfaker | 73/72 | usable | FAIL lock, usable only |
| Pixel Snapper | 76/71 | usable | FAIL lock, usable only |
| Elyra clothes v4 | 73/71 | usable | FAIL lock, usable only |

No candidate above is lock/final; strictly-final art stays 0 until
independent QC ≥85+85 AND owner verdict. Scores are not re-inflated
to meet the new bar — the gap is the work list.

## QC-vs-owner agreement tracking

Log every item that reaches an owner verdict with a prior QC score.
One row per item; coordinator owns the log (Space mirror optional).

| Date | Item | Maker | QC score (who) | Style | Owner verdict | Agree? | Defect owner caught (if any) |
|---|---|---|---|---|---|---|---|
| _example_ | _candidate pack_ | _Mue2_ | _76 (Mue3)_ | _74_ | _reject_ | _no_ | _boxy torso_ |

Agreement = QC ≥85 **and** owner accepts, or QC <85 **and** owner
rejects/never sees it as final. Track two rates over the last
20 verdicts (or all, if fewer):

- **False-pass rate** = owner rejects among QC ≥85 items ÷ QC ≥85 items
- **Owner-catches-first count** = defects owner named that QC missed

## Recalibration rule

If the false-pass rate exceeds **25%** (owner rejects more than a
quarter of QC ≥85 items), QC ≥85 stops meaning "ready for owner"
until recalibrated:

1. Freeze promotions to final/lock (70–84 usable work may continue).
2. Run the 20-case eval blind; name which binary checks QC missed.
3. Fix the cause in order: missing binary check → add it; check
   present but not applied → QC brief must quote check results;
   scoring drift → re-anchor with scored examples (a known 60 redo,
   75 usable-not-lock, 85 lock floor) in the QC brief. Never inflate
   a 70–84 candidate toward 85; name the defect that keeps it usable.
4. Re-run eval: QC must FAIL/name the defect on ≥18/20 cases before
   the bar is trusted again. Owner verdicts during recalibration
   still rule; no item locks on QC alone meanwhile.

Also recalibrate (same steps, no freeze) if owner-catches-first
hits 3 in any 10 consecutive verdicts — that is the historical
pattern this file exists to break.
