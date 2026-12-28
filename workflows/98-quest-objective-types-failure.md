# 98 — Quest Objective Types & Objective Failure

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: this file owns objective types+objective failure (92 death, 87 event-ignore, 13 quest writing, 66 flags). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 98 maker; unblock = named evidence in body.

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
