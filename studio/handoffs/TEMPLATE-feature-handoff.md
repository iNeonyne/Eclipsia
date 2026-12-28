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
- Freshness: written against `studio/CURRENT.md` as of
  <date/cycle>; stale after next cycle/state change touching
  this subject — re-read CURRENT + BOUNDARIES before acting
  on it, never trust chat (see `studio/handoffs/README.md`).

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

## 2. Implementation — what was actually changed

- <what the maker did, in one or two lines per item>
- Implementation status: PASS (landed in working tree as
  described) | FAIL (attempted, did not land — where it
  stopped) | NOT RUN | BLOCKED

### Files

- <repo-relative path> — <created/modified, one line each>
- Explicitly NOT touched: <hotspots/assets/canon held back, why;
  zero-asset rule: assets held local unless Neonyne approved
  those assets explicitly>

## 3. Verification — checks run, by whom

- Maker checks: <validator/tests/captures + PASS/FAIL per check>
- Independent QC: <reviewer + verdict + evidence path, or
  NOT RUN + who owes it> (code/proof: makers never self-QC,
  PB-D14; art: maker conformance + Neonyne look verdict, no
  art-QC gate)
- Verification status: PASS | FAIL | NOT RUN | BLOCKED
  (a maker-only PASS is reported as maker PASS, QC NOT RUN)

### Evidence

- <command> → <one-line result> · artefact: <evidence path>
- (commands + results, not logs; large output lives in files)

## 4. User acceptance — Neonyne's verdict only

- Look/identity/playtest verdict: PASS | FAIL | NOT RUN |
  BLOCKED · date + pointer <where recorded>
- Agents never fill this in for Neonyne (PB-D14). "No complaint
  in chat" is NOT RUN. Asset/push approval, if any: <exact
  scope approved, or NOT RUN — manifest/handoff ≠ approval>

## Blockers / concerns / ruled-out paths

- <blocker + owner + unblock condition; dead ends tried, so the
  next lane does not rediscover them (39 §6)>

## Next

- <exact next step + owner; what the integrator must
  merge/sync (index, CURRENT/LEDGER/roadmap/BOUNDARIES);
  decisions owed by Neonyne, named as decisions>

## Tokens / cost

- Tokens used by this lane: <number if known, else NOT RUN /
  unknown — never estimate as fact> · model/agent: <name>
- (Token economy rules: workflow 74; 10M reserve rule 74 §0.1.)
