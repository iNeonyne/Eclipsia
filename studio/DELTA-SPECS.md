# Delta specs — Eclipsia (adopted 2026-12-30)

Source: workflow research 2026-12-30 item 6 (OpenSpec pattern,
adapted, no install; owner adopted). Purpose: every change to
direction, scope, or a locked decision is written as a small delta
against `studio/TRUTH.md` before work starts, so no lane ever works
from memory, chat scrollback, or a revoked lock.

## The rule

- TRUTH.md is the baseline. It is DRAFT/unfrozen until the owner
  look verdict; deltas against a draft are still deltas — they say
  exactly what would change and why.
- Any lane that would change behaviour, look, scope, canon, or a
  provisional pick first writes (or cites) a delta in
  `studio/changes/<name>/`. Work without a delta is limited to
  fixes inside already-decided scope (bug/defect repair, proofs,
  READ evidence).
- A delta never silently edits TRUTH. TRUTH changes only when a
  delta is accepted (below), and the delta records the edit.

## Layout

```
studio/changes/<kebab-name>/
  proposal.md     # why, what, ADDED/MODIFIED/REMOVED, acceptance
  evidence/       # proofs, pics at game size, measurements (optional)
studio/changes/archive/<yyyy-mm-dd>-<name>/   # accepted + QC-passed
```

One change per folder; small enough to judge in one sitting. If a
proposal needs two owner decisions, it is two deltas.

## proposal.md template

```markdown
# <name> — proposal (yyyy-mm-dd, owner: Mue1/Mue2/Mue3)
Tag: DECIDE | WRITE          # see DELEGATION-CONTRACT.md
Serves: <Chapter 1 slice beat / named pending decision>
Baseline: studio/TRUTH.md @ <date/SHA read>

## Why
<problem or opportunity, evidence linked; what breaks if we don't>

## ADDED
- <new rule/feature/asset class, stated as a checkable sentence>

## MODIFIED
- <TRUTH line/section>: <old> -> <new>, because <reason>

## REMOVED
- <rule/scope being retired; where its material goes: archive/variant>

## Cost / risk
<lanes, token est, what it delays, reversibility>

## Acceptance
- [ ] <verifiable check + evidence>   (QC >=85 + style >=85 if visual)
- [ ] Owner verdict recorded (Space Needs-you) if DECIDE/taste
- [ ] TRUTH.md / CURRENT.md updated to match, delta archived
```

ADDED/MODIFIED/REMOVED are written against TRUTH's current text,
quoted or section-named — "improve the look" is not a delta,
"MODIFIED Direction: resolution 640 provisional -> locked" is.

## Lifecycle

1. **Propose** — folder + proposal.md; status line at top:
   `Status: PROPOSED`. READ evidence may attach before decision.
2. **Decide** — DECIDE deltas go to Space Needs-you when ready to
   judge (pics/options/QC complete, no placeholders). Coordinator
   provisional picks may unblock WRITE work but are labelled
   provisional in the delta and reversible until owner verdict.
3. **Build** — WRITE lanes cite the delta path in their brief
   header Sources (DELEGATION-CONTRACT.md). Files-out scope comes
   from the delta, not from lane invention.
4. **QC pass** — independent QC ≥85 (+ style ≥85 if visual),
   acceptance boxes checked with evidence paths.
5. **Archive** — on QC pass (and owner verdict where required):
   fold ADDED/MODIFIED/REMOVED into TRUTH.md/CURRENT.md, set
   `Status: ACCEPTED yyyy-mm-dd`, move folder to
   `studio/changes/archive/`. Rejected deltas move to archive too,
   `Status: REJECTED` + reason — rejected is information, keep it.
   Nothing is deleted; superseded material stays as variant/history.

## Anti-old-rule function

This is the mechanism that stops old-rule work (QC-CALIBRATION
case 3): a lane brief must cite TRUTH + its delta; if the cited
rule is not in current TRUTH or an open delta, the lane does not
start. When direction changes, the coordinator lists open deltas
and running lanes, stops/queues anything resting on the revoked
rule (even if nearly done, unless it directly serves the current
slice), and records stopped vs still-running with justification.
Revoked locks live in archive/history, never in a brief's Sources.

## Worked example (illustrative, not a live proposal)

```markdown
# detail-trim-pass — proposal (2026-12-30, owner: Mue2)
Tag: WRITE (taste already decided: owner "lacks details" 12:31)
Serves: Slice Proof area readability/detail
Baseline: studio/TRUTH.md @ 2026-12-30 13:18 update

## Why
Owner verdict: game lacks details; TRUTH requires 5 detail layers
without noise/cramped. Slice area currently reads flat (evidence/).

## ADDED
- Trim/micro-prop pass on Slice Proof area only: edge trim, ground
  variation, storytelling props; paths/doors stay readable.

## MODIFIED
- None. (Detail rule already in TRUTH; this implements it.)

## REMOVED
- None.

## Cost / risk
1 WRITE lane + 1 IQC lane; risk = noise/cramped (calibration #15).

## Acceptance
- [ ] 640 + HQ proof in situ; IQC >=85, style >=85
- [ ] Draw calls measured, within scene cap
- [ ] Owner look verdict in Space; then archive + CURRENT.md note
```
