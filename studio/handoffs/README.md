# Studio Handoffs — Index & Rules

Contract: `workflows/129-studio-knowledge-handoffs-portable-skills.md`
§2 (handoff contract). This README is the directory index and local
summary only; 129 §2 wins on format/lifecycle, and
`studio/OPERATING-CONTRACT.md` §1 wins on precedence. Chat is
transport, not memory: a chat/subagent report alone is **not** a
handoff — the file here is the record.

## Naming

- `studio/handoffs/<YYYY-MM-DD>-<lane>-<task>.md`
  (e.g. `2026-12-28-mr-mak-adoption.md`).
- One file per lane-task. Follow-ups write a **new** dated file and
  link the one they supersede. Handoffs are append-only history:
  never rewrite one to look cleaner, never edit another lane's
  handoff. Corrections go in a new file, or an integrator note
  appended below a dated divider.
- Integrator owns this directory: naming collisions, this index,
  and folding accepted results into `studio/CURRENT.md` /
  `studio/LEDGER.md` / roadmap. Makers write only their own
  handoff file.
- Start from `TEMPLATE-feature-handoff.md`; fill every field.
  Lean rule (129 §2.4): paths, verdicts, one-line results — no
  pasted logs/transcripts/whole files, no restated locks (point
  to `workflows/BOUNDARIES.md`), no secrets ever. Bulk belongs
  in an evidence bundle the handoff points to.

## When a handoff is required

Every lane that **changes files, produces evidence, or reaches a
verdict** leaves a handoff file before reporting — including
FAIL / BLOCKED / NOT RUN outcomes. "Nothing worked, here is
exactly where it stopped" is the most valuable handoff there is;
a missing handoff for a failed lane reads as "never attempted"
and gets re-attempted (129 §2.1).

The accompanying chat return is only a pointer: status + handoff
path + verdicts + next step.

Lifecycle (129 §2.3): maker writes handoff → integrator indexes
it → independent QC verdict appended/linked → integrator
integrates in a small batch → CURRENT/LEDGER/roadmap synced →
handoff marked integrated by integrator note. Rejected work
stays, with the rejection reason.

## Freshness rule — handoffs go stale

- **A handoff is stale after the next studio cycle or any state
  change** (new Neonyne decision, gate/verdict change,
  integration, push, tree freeze/thaw) that touches its subject,
  whichever comes first. Stale = history, not current truth.
- Before starting work, agents **re-read `studio/CURRENT.md`
  (slice for the area) and `workflows/BOUNDARIES.md` (locks +
  ownership row)** — plus the contract/finder route per 129 §1.1.
  **Never trust chat** (or a handoff, or memory) for current
  state, locks, or verdicts; if a handoff conflicts with
  CURRENT/BOUNDARIES or a newer Neonyne decision, flag it and
  escalate to coordinator/integrator — do not silently pick one
  (129 §1).
- Stale handoffs (superseded, or >1 cycle with no integration
  decision) are escalated like NOT RUNs: integrate, cut, or
  re-scope — never silently carried (129 §2.3).

## Index

One line per handoff: date, lane, task, status, path. Integrator
keeps this table current in the same change that integrates.

| Date | Lane | Task | Status | Path |
|---|---|---|---|---|
| 2026-12-28 | mr-mak adoption (lane A) | First handoff: honest studio state, decisions, mr-mak items being added, dirty-tree/behind-origin warning | DONE_WITH_CONCERNS (maker-reported; QC/integration NOT RUN) | `2026-12-28-mr-mak-adoption.md` |

Template (not a handoff): `TEMPLATE-feature-handoff.md`.
