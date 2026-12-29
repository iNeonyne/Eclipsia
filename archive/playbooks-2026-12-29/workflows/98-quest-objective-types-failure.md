# 98 — Quest Objective Types & Objective Failure

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns objective types+objective failure (92 death, 87 event-ignore, 13 quest writing, 66 flags). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 98 maker; unblock = body evidence.

**D28 audit sync (2026-12-28):** no borders / open soft gating wins — early or out-of-order arrival is exploration, quest machines refuse the beat and set **no flag**; a `reach` objective must never be fenced by a border/wall ring or a story-flag load gate (proximity streaming only, 20/21). `sealed_by_story` may lock a gate interactable/shortcut, never traversal. D24–D27 state no objective rule here.

## 0. Verdict
[Proposal] Every objective is a contract the player can read:
what, where, what failure costs, and how retry works — failure
re-teaches, it never soft-locks the story.

## 1. Rules
- Closed types: reach, talk, collect, deliver, defeat, protect,
  defend-point, survive, cleanse. A new type needs a ticket
  proving no existing type expresses it.
- Protect/defend: protected NPC/point HP and threat direction
  read on a phone (16/77); enemies target the objective by
  authored priority (17), not by accident; Elyra's tools (dash,
  form skills) must be able to answer every threat wave (07).
- Objective failure owned HERE (death → 92, event-ignore → 87):
  retry in place from objective start, story flags unchanged (66);
  protected-NPC death in a protect objective is
  a retry, never a canon death — any authored story death in a
  later chapter is a scripted beat, not a failed objective
  [Canon; specifics stay in story docs, not restated here].
- Timers only when authored and visible; no hidden fail states,
  no fail-by-walking-away without warning (13 walk-away rules).
- Marker/compass behaviour per type stays 46; witness rule for
  journal credit stays 66/13.
- Rewards/failure costs follow 13/19; no gear, no currency loss
  on objective failure (92 law).

## 2. Chapter 1 slice
Ch1 types exactly: reach, talk, deliver (Second Bowl). 0 protect/
defend/survive/cleanse in Ch1; protect is taught in a later
chapter before any authored choice that depends on it [Canon;
place/choice specifics stay in story docs].

## 3. Ticket checklist
Type schema + validator · protect readability test · retry-state
matrix · timer visibility audit · marker-per-type table (46).

## 4. Gates (NOT RUN)
Owner: 98 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
OB1 type list closed/validated in data · OB2 (DEFERRED with OB6 — 0 protect in Ch1, §2) protect HP+threat direction visible in phone capture (shape+colour) · OB3 failure retry restores objective-start state, flags unchanged · OB4 0 story soft-locks in reachability audit · OB5 0 hidden timers/fail states · OB6 (DEFERRED to Ch2, not an aging Ch1 NOT RUN) Ch2 protect: every threat wave answerable with dash/forms in test log (07).

## 5. Worked examples (illustrative; §1/§4 win on conflict)

### 5.1 Type audit walk (OB1)
List every objective in data; each type must be one of the closed
list — reach, talk, collect, deliver, defeat, protect,
defend-point, survive, cleanse. Worked reading for Ch1: only
reach, talk, deliver (Second Bowl) appear (§2); a Ch1 protect/
defend/survive/cleanse row, or any type outside the closed list
without a ticket proving no existing type expresses it, is OB1
FAIL. Marker/compass per type is read against 46, journal credit
against the witness rule (66/13) — neither is re-decided here.

### 5.2 Failure + retry walk (OB3/OB4)
Fail an objective without dying (death → 92, event-ignore → 87):
retry in place from objective start, story flags unchanged (66),
no gear/currency loss (92 law; rewards/costs 13/19). Pass
reading: pre-failure and post-retry flag states diff clean
except the objective's own progress. A flag advanced by the
failed attempt, a cost deducted, or a story state with no route
forward (reachability audit) is OB3/OB4 FAIL — failure
re-teaches, it never soft-locks (§0).

### 5.3 Protect readability (OB2/OB6, DEFERRED)
No Ch1 leg: 0 protect in Ch1 (§2), OB2 deferred with OB6 to Ch2
— not an aging Ch1 NOT RUN. When run: protected NPC/point HP and
threat direction read on a phone capture by shape+colour (16/77),
enemies target the objective by authored priority (17), and
every threat wave is answerable with dash/form skills (07) in
the test log. Protected-NPC death = retry, never canon death;
authored story death is a scripted beat in story docs, not a
failed objective [Canon, §1].

### 5.4 Timer visibility (OB5)
Every timer in data is authored and visible; walk away from each
objective type and confirm the 13 walk-away warning fires before
any fail. A fail with no prior visible timer/warning is a hidden
fail state = OB5 FAIL, however reasonable the timer felt.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| New type by convenience | Objective type outside closed list | No ticket proving existing types cannot express it (§1) | OB1 |
| Ch1 scope leak | Protect/defend/survive/cleanse in Ch1 data | §2 Ch1 slice (reach/talk/deliver) bypassed | OB1 |
| Retry keeps failed progress | Flags advanced after failed attempt | Retry restores objective-start state incompletely (66) | OB3 |
| Failure taxed | Gear/currency lost on objective failure | 92 law / 13/19 costs misapplied | OB3 |
| Story soft-lock | No route forward after failure/ignore | Reachability gap; death (92)/ignore (87) paths not audited | OB4 |
| Hidden timer/fail | Fail with no visible timer or warning | Timer not authored+visible; walk-away warning (13) missing | OB5 |
| Protect unreadable | HP/threat direction lost on phone capture | Shape+colour read (16/77) not met; OB2 deferred to Ch2 | OB2 |
| Unanswerable wave | Threat wave dash/forms cannot answer | Wave authored past Elyra's tools (07); OB6 deferred to Ch2 | OB6 |
| Canon death by failure | Protected NPC death treated as story death | §1 retry rule inverted; scripted beats live in story docs | OB3 |

## 7. Evidence template (copy per ticket)

```text
98 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Build/device: <build id / device or headless>
OB1 type audit: <path; every objective → closed-list type;
  Ch1 rows reach/talk/deliver only; new-type ticket if any>
OB2/OB6 protect (DEFERRED to Ch2): <phone capture path, HP+threat
  shape+colour; wave-answerability log (07) — or DEFERRED>
OB3 retry matrix: <per type: fail → retry state diff, flags (66)
  unchanged, no gear/currency loss>
OB4 reachability audit: <path; soft-locks found = count as measured>
OB5 timer audit: <every timer authored+visible; walk-away warning
  observed per type>
Verdicts: OB1 <PASS|FAIL|NOT RUN> OB2 < > OB3 < > OB4 < > OB5 < > OB6 < >
  (OB2/OB6 read DEFERRED for Ch1, not NOT RUN; PASS elsewhere
  needs the audit/log above, not the schema alone)
```
