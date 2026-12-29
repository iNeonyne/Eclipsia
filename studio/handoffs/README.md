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

## Two-Muse pipeline — producer → reviewer → fix → re-review

Default staffing for every handoff above. **Muse-P (producer)**
makes the change/evidence and writes the handoff; **Muse-R
(reviewer)** independently checks it; the **integrator** (either
Muse, never Muse-P approving its own code/proof) indexes,
integrates, and syncs CURRENT/LEDGER/roadmap. Makers never
self-QC code/proof (PB-D14); art keeps its exception — maker
conformance + Neonyne look verdict, no art-QC gate, so Muse-R
checks art claims/provenance only, never the look.

Loop states (index `Loop state / verdict` column must match the
file): `PRODUCED → IN_REVIEW → PASS | FAIL | NOT RUN | BLOCKED
→ FIXING → RE_REVIEW → PASS → INTEGRATED/CLOSED`. FAIL loops
back with numbered findings; PASS is per claim (§5 of the
template), never a blanket "done" — a handoff with any FAIL /
NOT RUN claim is not PASS overall. NOT RUN means the check was
not executed (name who owes it + due); it is never a soft PASS.
BLOCKED names the exact unblock condition and owner.

Round discipline (append-only, one file):

1. **Produce (R0):** Muse-P fills the template completely —
   freshness stamp, proof links, SHA manifest pointer, claim
   board link, Next 3 with SLA — *before* reporting in chat.
   Chat return = status + handoff path + verdicts + next step.
2. **Review (R1):** Muse-R re-reads the freshness re-read list,
   re-runs/recomputes proof (not just reads it), and appends a
   signed reviewer block below the divider: per-claim
   PASS/FAIL/NOT RUN/BLOCKED, findings `F1…` tied to claim ids
   `P1…`, severity, and exact fix condition. Muse-R never edits
   Muse-P's text above the divider.
3. **Fix:** Muse-P appends a signed fix block answering every
   finding (`F# → fixed <proof link> | disputed <evidence> |
   deferred <blocker>`), restamps freshness/data-as-of + HEAD,
   and updates §5 verdicts only via that block (history stays).
4. **Re-review (R2, R3…):** Muse-R re-checks changed claims
   plus regression spot-checks, appends a new verdict block.
   Repeat until PASS, or escalate/re-scope (below). A round
   that changes nothing material still records "reviewed, no
   change" with date + HEAD.
5. **Integrate/close:** integrator folds PASSed work in a small
   batch, syncs index/CURRENT/LEDGER/roadmap in the same
   change, and marks the handoff integrated/closed. Rejected
   work stays with its rejection reason.

Scoped exception to "never edit another lane's handoff": signed
append-only review/fix blocks below the divider in the same file
are the two-Muse record; editing above the divider is still
forbidden. 129 §2.3 does not yet state this exception — the
integrator must sync 129 in the same integration batch or this
section is drift to flag, not silently follow over 129.

Evidence + SHA manifest (every round): every claim row carries
an evidence link that resolves at the stamped HEAD; binary /
asset / capture artefacts also carry SHA-256 (lowercase hex) +
bytes, recorded in / checked against `studio/manifests/
assets.jsonl` (129 §3; `python3 tools/asset_manifest.py verify`)
or a snapshot under `studio/evidence/<id>/asset-sha256-
manifest.txt`. No evidence link = NOT RUN; broken link or hash
mismatch = FAIL (changed bytes are investigated, never "fixed"
by editing the hash). A manifest row is identity only; push scope is the claim
board's §Push rules (push everything incl. assets allowed,
no APK publish/send).

Claim board link: each handoff header + index row links its row
on the one canonical board, `studio/TWO-MUSE-CLAIM-BOARD.md`
(exists since 2026-12-28; there is no `studio/CLAIM-BOARD.md` —
never invent a second board path). The board is the
cross-handoff claim/verdict view; this file stays the record.
No row for this handoff yet = write `NOT RUN — no row on
studio/TWO-MUSE-CLAIM-BOARD.md` and the integrator creates/links
it at indexing; template §5 is the fallback claim table until
then.

SLA (defaults; a ticket may tighten, never silently loosen):
review verdict within the same studio cycle as PRODUCED, else
NOT RUN with owner + due in the index; fix block within one
cycle of a FAIL; re-review within one cycle of the fix; two
consecutive FAIL rounds on the same claim, or any handoff
>1 cycle without an integration decision, escalates to the
integrator/coordinator to integrate, cut, or re-scope — never
silently carried, and not to Neonyne unless it hits the gate
below. Next 3 stays exactly three, each with owner, done-when
proof, dependency, and due/SLA; SLA breaches are reported in
the cycle digest as NOT RUN.

Escalation to Neonyne — only these four gates: **look**
(identity/taste/art-or-audio verdict), **device**
(playtest/listening/physical-device verdict), **publish**
(APK/release/send outside the archive — GitHub push of
everything incl. 2D/3D assets is allowed per the claim board's
§Push rules, integrator-executed, no force-push; APK
publish/send is not), **spend** (paid
tools/services). Everything else — scope order, tool choice
(free), QC disputes, re-scope, cut — is decided between the
two Muses / integrator, recorded in the handoff, and surfaced
in the one cycle digest, not as per-lane questions. An
escalation packet is one block: decision owed, options,
Muse-P/Muse-R recommendation, evidence links, verdicts so far,
and what stays NOT RUN until Neonyne answers. Existing locks
(canon, destructive delete — BOUNDARIES/AGENTS)
are unchanged by this section; they route through the look /
publish gates above, never around them.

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
5. **Update this index in the same change** — status, loop
   state/verdict + round, claim-board link, data-as-of, and
   superseded-by columns must match the handoff file; check SLA
   (review/fix/re-review due) and report breaches as NOT RUN.
   An index row that disagrees with its handoff is a defect.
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

One line per handoff: date, lane, task, status, loop state /
verdict + round, claim-board link, data-as-of (last cycle
update), superseded-by, path. The integrator keeps this table
current **every cycle** and at every loop transition (produce,
review, fix, re-review, integrate) in the same change that
updates the handoff — not only when integrating. An index row
whose loop state, verdict, claim-board link, or data-as-of
disagrees with its handoff is a defect.

| Date | Lane | Task | Status | Loop state / verdict (round) | Claim board | Data as of (last cycle update) | Superseded by | Path |
|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | mr-mak adoption (lane A) | First handoff: honest studio state, decisions, mr-mak items being added, dirty-tree/behind-origin warning | DONE_WITH_CONCERNS (maker-reported; QC/integration NOT RUN) | PRODUCED / NOT RUN (R0; review owed) | NOT RUN — no row on `studio/TWO-MUSE-CLAIM-BOARD.md` | 2026-12-28 as filed; cycle update NOT RUN — integrator to stamp next cycle | — | `2026-12-28-mr-mak-adoption.md` |
| 2026-12-28 | mr-mak adopt (129 completion) | 129 completion: manifest registry created empty, §1.2 three-layer index, path fixes | DONE_WITH_CONCERNS (maker-reported; QC/integration NOT RUN) | PRODUCED / NOT RUN (R0; review owed) | NOT RUN — no row on `studio/TWO-MUSE-CLAIM-BOARD.md` | 2026-12-28 as filed; cycle update NOT RUN | — | `2026-12-28-129-completion-manifest-index.md` |
| 2026-12-28 | roadmap-sync | Cycle 20 sync: CURRENT/STATUS/LEDGER/roadmap from cycle19+20 evidence, Gate 1A 0/2, final art 0 | DONE_WITH_CONCERNS (maker-reported; QC/integration NOT RUN) | PRODUCED / NOT RUN (R0; review owed) | NOT RUN — no row on `studio/TWO-MUSE-CLAIM-BOARD.md` | 2026-12-28 cycle 20 as filed | — | `2026-12-28-cycle20-roadmap-sync.md` |

Template (not a handoff): `TEMPLATE-feature-handoff.md`.
