# Handoff — <task title>

Copy this file to `studio/handoffs/<YYYY-MM-DD>-<lane>-<task>.md`,
fill **every** field, delete these instructions. Contract:
`workflows/129-studio-knowledge-handoffs-portable-skills.md` §2.
Keep it lean (129 §2.4): paths, verdicts, one-line results; bulk
in an evidence bundle. No secrets, no pasted logs/transcripts,
no restated locks (point to `workflows/BOUNDARIES.md`).

- Date / lane / task-id: <YYYY-MM-DD> / <lane> / <ticket id or none>
- Owner (maker): <role/agent> · Reviewer (QC): <name or NOT RUN>
- Integrator: <name> · Milestone/gate served: <10/CURRENT pointer>
- Status: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
  (39 §7 RETURN vocabulary; maker DONE = "reported", never
  "done", until QC + integration)
- Supersedes / superseded by: <handoff path or none>

## Freshness stamp (stale after 48h / next cycle / state change, 136 §6) — required, update every cycle

| Field | Value |
|---|---|
| Data as of | <YYYY-MM-DD HH:MM TZ + studio cycle id/name> |
| Commit / HEAD | <full or short HEAD hash the claims were checked against, plus dirty/clean; if not checked, write NOT RUN — never guess> |
| Written against | `studio/CURRENT.md` as of <date/cycle> |
| Last integrator cycle update | <YYYY-MM-DD cycle, integrator name; NOT RUN if never> |
| Next review due | <next studio cycle, or earlier trigger: decision/gate/integration/push/tree change touching this subject> |

Re-read list before acting on this handoff (check each, with date):

- [ ] `studio/CURRENT.md` — slice for this area
- [ ] `workflows/BOUNDARIES.md` — locks + ownership row
- [ ] This handoff's superseding handoff, if any: <path or none>
- [ ] Proof links in §5 still resolve at the stated HEAD
- [ ] <contract/finder route or ticket pointer for this task>

Stale rule: this handoff is stale after the next studio cycle or
any state change touching its subject, whichever comes first.
Stale = history, not current truth. Never trust chat (or memory)
over the re-read list; on conflict, flag and escalate to
coordinator/integrator — do not silently pick one.

**Auto-update rule (every cycle, no exceptions for active
handoffs):** the integrator updates this handoff and the
`studio/handoffs/README.md` index **each studio cycle** until it
is marked integrated/closed. Each cycle update must, at minimum:
refresh the freshness stamp (data-as-of + commit/HEAD), re-check
proof links and verdicts, refresh blockers and the Next 3, and
update the index row to match. History is append-only: record
cycle updates as a dated integrator note appended below a divider
(see end of file) — never rewrite earlier claims to look cleaner.
If the subject has materially changed, write a **new** dated
handoff that supersedes this one, mark this one superseded by it
(integrator note + index), and carry forward only still-true
claims with fresh proof. A chat/subagent report alone is never
an update: **never chat-only** — if it is not in this file (or its
superseding file) and the index, it did not happen.

Verdict vocabulary, per claim, no exceptions: **PASS / FAIL /
NOT RUN / BLOCKED**. Proposal ≠ implementation ≠ verification ≠
user acceptance — never let a PASS in one section imply the
others. Internal checks are never "Chapter 1 ready".

## 1. Proposal — what was proposed/decided, by whom

- <proposal or Neonyne decision, date, source pointer
  (LEDGER/DECISION-PACK/CURRENT) — or "none, implementation of
  existing decision <pointer>">
- Proposal status: PASS (approved, by whom/date) | FAIL
  (rejected, why) | NOT RUN (awaiting decision — name the
  decision owed, do not bury it) | BLOCKED (on what)

## 2. Decisions — user decisions, verbatim

Record Neonyne's decisions **verbatim** (exact wording, in
quotes) with date. Paraphrase is not a decision: agent summaries,
inferred intent, and chat recollection must be labelled as such
and never entered here as a user decision. If no verbatim wording
was captured, write "verbatim NOT RUN — not captured" and name
where it should be confirmed; do not reconstruct it.

| Date | User decision (verbatim) | Scope it covers | Source pointer | Status |
|---|---|---|---|---|
| <YYYY-MM-DD> | "<exact words>" | <what it approves/rejects> | <LEDGER/CURRENT/DECISION-PACK pointer> | PASS (in force) \| FAIL (rejected/superseded — by what) \| NOT RUN (awaiting) \| BLOCKED |

- Decisions still owed by Neonyne: <each named as a decision with
  options if known, or "none">
- Agent proposals awaiting decision (not decisions): <pointer to
  §1, or "none">

## 3. Implementation — what was actually changed

- <what the maker did, in one or two lines per item>
- Implementation status: PASS (landed in working tree as
  described) | FAIL (attempted, did not land — where it
  stopped) | NOT RUN | BLOCKED

### Files

- <repo-relative path> — <created/modified, one line each>
- Explicitly NOT touched: <hotspots/assets/canon held back, why;
  zero-asset rule: assets held local unless Neonyne approved
  those assets explicitly>

## 4. Verification — checks run, by whom

- Maker checks: <validator/tests/captures + PASS/FAIL per check>
- Independent QC: <reviewer + verdict + evidence path, or
  NOT RUN + who owes it> (code/proof: makers never self-QC,
  PB-D14; art: maker conformance + Neonyne look verdict, no
  art-QC gate)
- Verification status: PASS | FAIL | NOT RUN | BLOCKED
  (a maker-only PASS is reported as maker PASS, QC NOT RUN)

## 5. Proof links — every claim points at its evidence

One row per claim. **No proof link = NOT RUN**, however confident
the maker is. Paths are repo-relative and must resolve at the
HEAD in the freshness stamp; a broken/missing path downgrades
the claim to FAIL (evidence missing) or BLOCKED (evidence
unreachable) at the next cycle update — never leave a stale PASS
standing. Commands + one-line results only, not logs; large
output lives in the evidence bundle the path points to.

| # | Claim | Proof / evidence path | Check (command or inspection) | Verdict | Checked by / date |
|---|---|---|---|---|---|
| P1 | <claim, one line> | <repo-relative evidence path> | <command → one-line result> | PASS \| FAIL \| NOT RUN \| BLOCKED | <maker/QC/Neonyne, YYYY-MM-DD> |

- Evidence bundle root: <path or none>
- Claims with no proof yet: <list, each NOT RUN + who owes the
  proof, or "none">

## 6. User acceptance — Neonyne's verdict only

- Look/identity/playtest verdict: PASS | FAIL | NOT RUN |
  BLOCKED · date + pointer <where recorded>
- Agents never fill this in for Neonyne (PB-D14). "No complaint
  in chat" is NOT RUN. Asset/push approval, if any: <exact
  scope approved, or NOT RUN — manifest/handoff ≠ approval>

## 7. Blockers / concerns / ruled-out paths

Write "None" explicitly if there are no blockers — an empty
section reads as "not checked", not "clear". Refresh every cycle;
a blocker cleared since the last cycle is struck through in the
cycle note with the clearing proof link, not silently deleted.

| Blocker / concern | Impact (what it stops) | Owner | Unblock condition | Since | Verdict |
|---|---|---|---|---|---|
| <blocker, one line> | <gate/task stopped> | <name/role> | <exact condition + who can satisfy it> | <YYYY-MM-DD> | BLOCKED \| FAIL \| NOT RUN |

- Ruled-out paths / dead ends tried: <so the next lane does not
  rediscover them (39 §6), or "none">

## 8. Next 3 — exactly the top three, in order

Exactly three numbered steps, ordered by priority — no fourth
step, no unnumbered extras. Anything beyond the top 3 goes to a
backlog/ticket pointer below, not into this list. If fewer than
three genuine steps exist, fill the remaining slot(s) with
"None owed — <reason / what is awaited>" marked NOT RUN; never
invent work to fill the list. Re-order and refresh every cycle.

1. <exact next step> — Owner: <name/role> · Done when: <observable
   condition + proof link it will produce> · Depends on: <blocker/
   decision/step, or none>
2. <second step> — Owner: <name/role> · Done when: <condition> ·
   Depends on: <...>
3. <third step> — Owner: <name/role> · Done when: <condition> ·
   Depends on: <...>

- Beyond the top 3 (pointer only): <ticket/backlog path, or none>
- Integrator must merge/sync: <index, CURRENT/LEDGER/roadmap/
  BOUNDARIES items, or none>

## Tokens / cost

- Tokens used by this lane: <number if known, else NOT RUN /
  unknown — never estimate as fact> · model/agent: <name>
- (Token economy rules: workflow 74; 10M reserve rule 74 §0.1.)

---

## Integrator cycle notes (append-only, one per cycle)

Append below this divider each studio cycle while this handoff
is active; never edit the sections above to rewrite history
(corrections are stated here, or in a superseding handoff).

### <YYYY-MM-DD> — cycle <id/name>, integrator <name>

- Freshness: data as of <date/time TZ>, HEAD <hash, dirty/clean>
- Proof links re-checked: <P# verdicts unchanged/changed + why>
- Decisions/blockers/Next 3: <what changed, or "reviewed, no
  change" — a no-change review is still recorded, with date>
- Index row updated: PASS | FAIL | NOT RUN
- Superseded by: <new handoff path, or "still current">
