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
- Start from `TEMPLATE-feature-handoff.md`; fill every field —
  including the freshness stamp (data-as-of, commit/HEAD, re-read
  list), proof links (evidence path + verdict per claim; no proof
  = NOT RUN), user decisions verbatim with date, blockers, and
  exactly the top-3 next steps in order. Lean rule (129 §2.4):
  paths, verdicts, one-line results — no pasted
  logs/transcripts/whole files, no restated locks (point to
  `workflows/BOUNDARIES.md`), no secrets ever. Bulk belongs in an
  evidence bundle the handoff points to.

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

## Auto-update every cycle — integrator duty, never chat-only

**Every studio cycle, the integrator updates every active
(not yet integrated/closed) handoff and this index.** No active
handoff may sit untouched through a cycle, and no update may live
only in chat: **never chat-only** — if a verdict, decision,
blocker, or next step is not written into the handoff file (or
its superseding file) and reflected in the index row below, it
did not happen, however clearly it was said in chat.

Each cycle, for each active handoff, the integrator must:

1. **Refresh the freshness stamp** — data-as-of (date/time +
   cycle), commit/HEAD the claims were checked against, and the
   re-read list.
2. **Re-check proof links** — every evidence path still resolves
   at that HEAD and still supports its verdict; downgrade stale
   PASSes to FAIL / NOT RUN / BLOCKED rather than leaving them
   standing.
3. **Refresh decisions, blockers, and the Next 3** — new user
   decisions entered verbatim with date, blockers added/cleared
   (cleared ones struck through with clearing proof, not deleted),
   and exactly the top-3 next steps re-ordered.
4. **Record the update in the file** — a dated integrator cycle
   note appended below the divider (append-only; never rewrite
   earlier claims). A "reviewed, no change" cycle is still
   recorded, with date and HEAD.
5. **Update this index in the same change** — status, data-as-of,
   and superseded-by columns must match the handoff file. An
   index row that disagrees with its handoff is a defect.
6. **Supersede stale handoffs** — when a subject has materially
   changed (new decision, gate/verdict change, integration,
   push, tree freeze/thaw), write a new dated handoff that
   supersedes the old one, mark the old one superseded (cycle
   note + index), and carry forward only still-true claims with
   fresh proof. Superseded handoffs are history, not current
   truth, and leave the active set.

A handoff leaves the auto-update set only when the integrator
marks it integrated/closed (or superseded) in both the file and
this index. Until then, a missed cycle update is reported as
NOT RUN in the cycle digest — never silently carried.

## Freshness rule — handoffs go stale

- **A handoff is stale after 48h, the next studio cycle or any state
  change** (new Neonyne decision, gate/verdict change,
  integration, push, tree freeze/thaw) that touches its subject,
  whichever comes first. Stale = history, not current truth. The
  per-cycle auto-update above is how staleness is cleared: fresh
  stamp + re-checked proof, or a superseding handoff.
- Before starting work, agents **re-read `studio/CURRENT.md`
  (slice for the area) and `workflows/BOUNDARIES.md` (locks +
  ownership row)** — plus the contract/finder route per 129 §1.1,
  and the handoff's own re-read list. **Never trust chat** (or a
  handoff, or memory) for current state, locks, or verdicts; if a
  handoff conflicts with CURRENT/BOUNDARIES or a newer Neonyne
  decision, flag it and escalate to coordinator/integrator — do
  not silently pick one (129 §1).
- Stale handoffs (superseded, or >1 cycle with no integration
  decision) are escalated like NOT RUNs: integrate, cut, or
  re-scope — never silently carried (129 §2.3).

## Index

One line per handoff: date, lane, task, status, data-as-of (last
cycle update), superseded-by, path. The integrator keeps this
table current **every cycle**, in the same change that updates
each handoff — not only when integrating.

| Date | Lane | Task | Status | Data as of (last cycle update) | Superseded by | Path |
|---|---|---|---|---|---|---|
| 2026-12-28 | mr-mak adoption (lane A) | First handoff: honest studio state, decisions, mr-mak items being added, dirty-tree/behind-origin warning | DONE_WITH_CONCERNS (maker-reported; QC/integration NOT RUN) | 2026-12-28 as filed; cycle update NOT RUN — integrator to stamp next cycle | — | `2026-12-28-mr-mak-adoption.md` |
| 2026-12-28 | mr-mak adopt (129 completion) | 129 completion: manifest registry created empty, §1.2 three-layer index, path fixes | DONE_WITH_CONCERNS (maker-reported; QC/integration NOT RUN) | 2026-12-28 as filed; cycle update NOT RUN | — | `2026-12-28-129-completion-manifest-index.md` |

Template (not a handoff): `TEMPLATE-feature-handoff.md`.
