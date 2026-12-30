# Playtest protocol — Eclipsia (adopted 2026-12-30, NOT RUN)

Source: workflow research 2026-12-30 item 10 (owner adopted:
protocol written now, run at playable slice). Status today:
**NOT RUN** — Chapter 1 NOT READY, Slice Proof NOT PASSED, POCO
proof NOT RUN. Nothing in this file is a result; it is the
pre-written method so the first playable slice is tested properly
instead of improvised.

## When it runs

At the first playable slice: Elyra moves in one 3D-pixel area
(entry → objective → one RED-telegraph fight, A-114 blade) on the
POCO, per TRUTH.md Slice Proof gate. Playtest bugs outrank new
candidates from that point. Not before: testing a non-playable
build measures the build, not the game.

## The method (one question, five fresh testers)

1. **One question per round.** Written before recruiting, e.g.
   "Can a fresh player reach the objective and win the first fight
   without help?" Everything observed is judged against it; other
   observations are noted, not chased.
2. **Five fresh testers.** People who have not seen the game, the
   Space, or prior builds. Five finds most first-run blockers;
   more testers on a broken first five minutes wastes goodwill.
   Owner and studio agents do not count as testers.
3. **Watch first, ask after.** Tester plays unaided; observer is
   silent, notes where they stall, misread, or tap wrongly, with
   timestamps. No hints, no "you're supposed to…", no defending.
   A stall is data; rescuing the tester destroys it.
4. **Ask after, briefly.** Three questions max: What were you
   trying to do? Where did it feel unfair/confusing? Would you
   keep playing — why/why not? Record answers verbatim.
5. **Fix top 1–3, retest.** Rank issues by (blocks the question ×
   how many testers hit it). Fix only the top 1–3, then retest
   with fresh testers (returning testers measure memory, not the
   fix). Repeat rounds until the question passes clean.

## Feedback file (quote → interpret → status, cap 5 reviewers)

One file per round: `studio/playtests/<yyyy-mm-dd>-<question-slug>.md`

```markdown
# Playtest <date> — <one question>
Build: <APK/version + SHA> · Device: POCO X6 Pro · Testers: 5 fresh
Result: PASS / FAIL / NOT RUN + one line

| # | Quote / observed behaviour (verbatim, timestamp) | Interpretation | Status |
|---|---|---|---|
| 1 | "…" (tester 2, 01:40, stalled at gate) | Objective marker unreadable at 640 | FIXED in <build> / OPEN / WONT-FIX + why |
```

Rules: quote and interpretation are separate columns — never merge
what a tester said with what we think it means. Status is one of
OPEN / FIXED (build named) / WONT-FIX (reason named) / NEEDS-DECIDE
(owner). Cap 5 reviewers commenting per round; more opinions than
that is a meeting, not a playtest. Severity = blockers first.

## POCO handover (each round)

- Build handed over: debug-signed preview APK (or in-game update
  channel build) with version + SHA-256 recorded in the feedback
  file; install steps written for a non-technical tester.
- Session capture: screen recording or observer notes minimum;
  FPS/thermal/touch issues logged as observed behaviour, then
  measured separately (perf logger) — feelings first, numbers to
  explain them.
- No publish: playtest builds go to named testers only; public
  release/itch/Steam stays parked until owner publish decision.
- After the round: feedback file + top 1–3 fixes become delta
  specs (`studio/DELTA-SPECS.md`) if they change scope/look, or
  defect lanes if they don't. Results summary goes in Space;
  raw quotes stay in the feedback file.

## Pass bar for Slice Proof round

Question answered yes by ≥4/5 fresh testers unaided, no blocker
(open severity-1) remaining, owner look/feel verdict recorded.
Anything less: fix top 1–3 and retest; do not scale up content,
towns, or chapters on a failed round.
