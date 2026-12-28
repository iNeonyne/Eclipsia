# 104 — Fault Recovery & Safe Fallback

> Owner (BOUNDARIES): runtime fault containment + safe fallback.
> 20 save/streaming, 27 QA, 83 front-end, 84 dev tools, 38
> security/privacy. Scout gap 2026-12-28: "error recovery" in
> 0 files, crash handling scattered. [Proposal]. No new feature.

## 0. Verdict
[Proposal] A fault must cost the player seconds, never progress:
detect, contain, fall back to a safe state, log locally, keep
playing. Silent corruption is the only unforgivable failure.

## 1. Rules
- Save integrity (20): checksum + backup slot; corrupt slot
  quarantined with a plain message, never silently defaulted
  over a real save; autosave never overwrites the last good.
- Missing/failed asset or chunk: placeholder-free fallback =
  safe empty chunk + blocked entry + log, never a crash or a
  hole the player falls through (60/43).
- Stuck detection: player out-of-bounds/no-progress watchdog
  offers return-to-sanctuary (92/95), no progress/currency loss.
- Dialogue/quest state faults (66): unknown flag/objective
  fails validation in dev, in release routes to journal-safe
  state and logs; story can never soft-lock on bad data.
- Logs local only (38): ring buffer, no personal data, export
  only by explicit player action; no telemetry by default (23).
- Every fallback is tested by fault injection (27/84 gyms):
  corrupt save, missing chunk, bad flag, killed mid-save.

## 2. Chapter 1 slice
Checksum+backup saves, chunk fallback, stuck return, fault-
injection gym scene; plain-language messages (83).

## 3. Ticket checklist
Save checksum/backup · chunk fallback · watchdog · bad-data
routing · local log ring · fault-injection tests.

## 4. Gates (NOT RUN)
FR1 corrupt save quarantined, good save kept · FR2 missing
chunk no crash/hole · FR3 stuck return no loss · FR4 bad flag
no soft-lock · FR5 logs local/private · FR6 kill-mid-save safe.
