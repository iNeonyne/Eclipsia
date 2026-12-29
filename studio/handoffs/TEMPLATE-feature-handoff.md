# Handoff — <task title>

Copy this file to `studio/handoffs/<YYYY-MM-DD>-<lane>-<task>.md`,
fill **every** field, delete these instructions. Contract:
`workflows/129-studio-knowledge-handoffs-portable-skills.md` §2.
Keep it lean (129 §2.4): paths, verdicts, one-line results; bulk
in an evidence bundle. No secrets, no pasted logs/transcripts,
no restated locks (point to `workflows/BOUNDARIES.md`).

- Date / lane / task-id: <YYYY-MM-DD> / <lane> / <ticket id or none>
- Producer (Muse-P, maker): <role/agent> · Reviewer (Muse-R, QC):
  <name, never Muse-P for code/proof, or NOT RUN + who owes it>
- Integrator: <name> · Milestone/gate served: <10/CURRENT pointer>
- Status: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
  (39 §7 RETURN vocabulary; maker DONE = "reported", never
  "done", until QC + integration)
- Loop state / verdict / round: PRODUCED | IN_REVIEW | FIXING |
  RE_REVIEW | INTEGRATED/CLOSED · PASS | FAIL | NOT RUN |
  BLOCKED · R<0 produce, 1 review, 2+ re-review> (README
  two-Muse pipeline; overall PASS only if every §5 claim PASSes)
- Claim board: <claim-board row link/path, or "NOT RUN — no
  board row" for the integrator to create/link; never invent a
  path — §5 below is the fallback claim table>
- SLA: review due <same cycle / date> · fix due <one cycle
  after FAIL> · re-review due <one cycle after fix> (breach =
  NOT RUN in cycle digest; ticket may tighten, never loosen
  silently)
- User escalation: none | look | device | publish | spend
  (only these four reach Neonyne — §9; all else Muse-P/Muse-R/
  integrator decide and record)
- Supersedes / superseded by: <handoff path or none>

## Freshness stamp (stale after 48h / next cycle / state change, 136 §6) — required, update every cycle

| Field | Value |
|---|---|
| Data as of | <YYYY-MM-DD HH:MM TZ + studio cycle id/name> |
| Commit / HEAD | <full or short HEAD hash the claims were checked against, plus dirty/clean; if not checked, write NOT RUN — never guess> |
| Written against | `studio/CURRENT.md` as of <date/cycle> |
| Last integrator cycle update | <YYYY-MM-DD cycle, integrator name; NOT RUN if never> |
| Last loop round | <R# + state/verdict + date/time TZ + Muse-P/Muse-R; restamp every produce/review/fix/re-review round> |
| SHA manifest | <`studio/manifests/assets.jsonl` row(s) / `studio/evidence/<id>/asset-sha256-manifest.txt` / none — no binary artefact; verify result PASS/FAIL/NOT RUN + date> |
| Next review due | <SLA due above / next studio cycle, or earlier trigger: decision/gate/integration/push/tree change touching this subject> |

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

| # | Claim | Proof / evidence link | SHA-256 (binary/asset/capture only) | Check (command or inspection) | Verdict | Checked by / date |
|---|---|---|---|---|---|---|
| P1 | <claim, one line> | <repo-relative evidence path/link> | <64 lowercase hex + bytes, manifest row pointer; or n/a — text/code claim> | <command → one-line result> | PASS \| FAIL \| NOT RUN \| BLOCKED | <Muse-P/Muse-R/Neonyne, YYYY-MM-DD> |

- Evidence bundle root: <path or none>
- SHA manifest: <assets.jsonl rows / evidence snapshot path /
  none> · verify: <`python3 tools/asset_manifest.py verify` →
  PASS/FAIL/NOT RUN + date; hash mismatch = FAIL, investigate
  changed bytes — never edit the hash to match; a manifest row
  is identity only; push scope per claim board §Push rules —
  push everything incl. assets allowed, no APK publish (129 §3)>
- Claim board row: <row id/link on the canonical board
  `studio/TWO-MUSE-CLAIM-BOARD.md`, or NOT RUN — no row there>
- Claims with no proof yet: <list, each NOT RUN + who owes the
  proof, or "none">

## 6. User acceptance — Neonyne's verdict only

- Look/identity/playtest verdict: PASS | FAIL | NOT RUN |
  BLOCKED · date + pointer <where recorded>
- Agents never fill this in for Neonyne (PB-D14). "No complaint
  in chat" is NOT RUN. Push scope: <standing rule 2026-12-28 —
  push everything incl. 2D/3D assets allowed, integrator-claimed,
  no APK publish/send, no force-push; record any narrower
  instruction for this lane verbatim, or "standing rule">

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

1. <exact next step> — Owner: <Muse-P/Muse-R/integrator/Neonyne-
   gate> · Done when: <observable condition + proof link it will
   produce> · Depends on: <blocker/decision/step, or none> ·
   Due/SLA: <cycle/date; breach reported NOT RUN>
2. <second step> — Owner: <...> · Done when: <condition> ·
   Depends on: <...> · Due/SLA: <...>
3. <third step> — Owner: <...> · Done when: <condition> ·
   Depends on: <...> · Due/SLA: <...>

- Beyond the top 3 (pointer only): <ticket/backlog path, or none>
- Integrator must merge/sync: <index, CURRENT/LEDGER/roadmap/
  BOUNDARIES items, or none>

## 9. Two-Muse review loop — producer → reviewer → fix → re-review

One row per round; detail in the signed blocks below the divider
(Muse-R never edits above it; Muse-P answers findings there,
never by rewriting history). Muse-R re-runs/recomputes proof —
reading Muse-P's claim is not review. Art: Muse-R checks
claims/provenance/conformance only; look verdict is Neonyne's.

| Round | Actor | Action | Verdict | Findings / response | Data as of / HEAD |
|---|---|---|---|---|---|
| R0 | Muse-P | Produce + this handoff | PASS \| FAIL \| NOT RUN \| BLOCKED (maker-reported) | — | <date/time TZ, HEAD> |
| R1 | Muse-R | Independent review | PASS \| FAIL \| NOT RUN \| BLOCKED | F1… → P# + severity + fix condition, or none | <date/time TZ, HEAD> |
| R1-fix | Muse-P | Fix / dispute / defer each F# | PASS \| FAIL \| NOT RUN \| BLOCKED | F# → fixed <proof link> \| disputed <evidence> \| deferred <blocker> | <date/time TZ, HEAD> |
| R2 | Muse-R | Re-review changed claims + regression spot-check | PASS \| FAIL \| NOT RUN \| BLOCKED | <new F# or "all F# closed"> | <date/time TZ, HEAD> |

- Loop exit: PASS (all §5 claims) → integrator integrates/
  closes · two consecutive FAIL rounds on one claim, or >1
  cycle with no integration decision → integrator/coordinator
  integrates, cuts, or re-scopes (record which) · NOT RUN /
  BLOCKED rows name owner + due/unblock condition, never sit
  silent.
- Escalation to Neonyne (only look / device / publish / spend;
  header field): <none, or one packet — decision owed, options,
  Muse-P + Muse-R recommendation, evidence links, verdicts so
  far, what stays NOT RUN until answered>. Everything else is
  decided Muse-P/Muse-R/integrator and recorded here; existing
  canon/delete/asset locks (BOUNDARIES/AGENTS) route through
  the look/publish gates, never around them.

## Tokens / cost

- Tokens used by this lane: <number if known, else NOT RUN /
  unknown — never estimate as fact> · model/agent: <name>
- (Token economy rules: workflow 74; 10M reserve rule 74 §0.1.)

---

## Round + integrator notes (append-only, signed, below divider)

Append below this divider for every loop round and each studio
cycle while this handoff is active; never edit the sections
above to rewrite history (corrections are stated here, or in a
superseding handoff). Update the header loop state, §9 row, and
README index row in the same change.

### R1 review — <YYYY-MM-DD HH:MM TZ>, Muse-R <name>

- Freshness: data as of <date/time TZ>, HEAD <hash, dirty/clean>;
  re-read list checked: PASS | FAIL | NOT RUN
- Per-claim verdicts: <P# PASS/FAIL/NOT RUN/BLOCKED, proof
  re-run/recomputed — command → one-line result, SHA verified
  where applicable>
- Findings: <F# → P#, severity, exact fix condition; or none>
- Overall verdict: PASS | FAIL | NOT RUN | BLOCKED · Next:
  <fix owner + SLA due, or integrate>

### R1-fix — <YYYY-MM-DD HH:MM TZ>, Muse-P <name>

- Freshness restamped: data as of <date/time TZ>, HEAD <hash,
  dirty/clean>; files changed since R1: <paths or none>
- Finding responses: <F# → fixed <proof link + SHA if binary> |
  disputed <evidence> | deferred <blocker + owner>>
- Maker verdict: PASS | FAIL | NOT RUN | BLOCKED (reported;
  re-review owed by Muse-R, due <SLA>)

### <YYYY-MM-DD> — cycle <id/name>, integrator <name>

- Freshness: data as of <date/time TZ>, HEAD <hash, dirty/clean>
- Proof links re-checked: <P# verdicts unchanged/changed + why>
- Loop state / SLA: <state, round, verdict, due/breach NOT RUN>
- Decisions/blockers/Next 3: <what changed, or "reviewed, no
  change" — a no-change review is still recorded, with date>
- Index row updated (incl. claim-board link): PASS | FAIL | NOT RUN
- Superseded by: <new handoff path, or "still current">
