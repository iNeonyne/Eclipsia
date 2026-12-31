---
name: fresh-player-playtest
description: Fresh-player playtest protocol for Eclipsia Chapter 1 — first-5-minutes hook test, observe-don't-help rules, wayfinding/combat/touch/FPS measures, PASS/FAIL/NOT RUN reporting, and POCO X6 Pro device proof. Use before claiming Ch1 is playable, at gate reviews, after onboarding/wayfinding/combat changes, or when a build needs human proof. Owns the playtest protocol; game-design-loop owns design iteration, independent-qc owns QC method, blazium-visual-proof owns screenshots.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: playtest-protocol
  domain: chapter-1-2d
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/fresh-player-playtest/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

# Fresh-Player Playtest (Eclipsia)

## Purpose
Prove a stranger can start Chapter 1, get hooked in the first
5 minutes, find their way, fight, and use touch controls — on the
actual phone — without a developer standing over them explaining.
Internal/agent playthroughs, bots, and headless runs are useful
checks; they are not a fresh-player playtest and never reported as one.

## When to use
- Before any "Chapter 1 playable / ready" claim or gate sign-off.
- After changes to spawn, onboarding, quest wiring, wayfinding,
  combat, touch controls, or performance.
- When deciding if the first-5-minutes hook works.
- To convert "should be fine" into PASS / FAIL / NOT RUN evidence.

## Owns / does not own
- **Owns:** playtest protocol, session script, measures, thresholds,
  report format, device-proof requirements.
- **game-design-loop:** what to change after findings (design iteration).
- **independent-qc:** QC method, scoring, maker != QC enforcement.
- **blazium-visual-proof:** screenshot capture/compare method.
- **blazium-performance / android-sdk-adb-jdk:** profiling + device
  tooling; this skill defines what must be measured on device.

## Eclipsia locks (non-negotiable)
- Chapter 1 playable slice, hook first 5 minutes, device proof before
  scale-up. A slice that only works with developer guidance fails.
- Final game 2D high top-down, Cainos base style; RED telegraphs only.
- Combat canon Ch1: one crystal blade, shards on attack only, no idle
  floating crystals. Playtest checks the player reads this correctly.
- Target device: POCO X6 Pro 5G, 12 GB RAM. Device proof means that
  phone (or named equivalent), named in the report.
- Candidate != done; maker != QC; QC >= 70 to show. Playtest PASS is
  evidence for a gate, not "done" — user verdict still closes work.
- **NOT RUN until run.** No device session = device NOT RUN. No fresh
  player = fresh-player NOT RUN. Never blend NOT RUN into PASS.

## Who counts as fresh
- Has not seen this build/area, was not briefed on controls, route,
  or quest solutions. Prior genre experience is fine; record it.
- The maker, the QC agent who reviewed the build, and anyone who
  watched development of the tested beat do not count as fresh.
- One fresh player = one data point (report n=1 honestly); 3+ for a
  gate claim where possible. Agent-simulated "fresh" runs are labelled
  simulated, never counted as fresh-player evidence.

## Session protocol (observe, don't help)
1. **Setup:** fresh install/save (no dev flags, no cheats, release-like
   build), device charged, screen recording + timer ready, observer
   sheet printed/open. Note build id/version + device + date.
2. **Brief (only this):** "Play as you normally would. Think aloud if
   you like. I can't help or answer questions about the game."
3. **Observe silently.** No hints, no pointing, no "try the button",
   no facial steering. Log timestamps: first input, first movement,
   first objective understood, first combat, first death/fail, each
   stuck moment (>15 s no progress), each wrong turn, each question
   the player asks (unanswered), quit point if any.
4. **Stuck rule:** let them struggle. Intervene only for crash,
   softlock, hardware issue, or >3 min total stuck — and log the
   intervention as a FAIL for that beat, with timestamp.
5. **After:** 5 questions max — What were you trying to do? Where did
   you get lost/confused? What was fun? What felt unfair/broken?
   Would you keep playing, why/why not? Record verbatim, don't argue.
6. **No fixing mid-session.** Defects go to the report; fixes get a
   new build and a new fresh player (the same player is no longer fresh).

## Measures & thresholds (first 5 minutes + slice)
Report each PASS / FAIL / NOT RUN with the measured number:
- **Hook:** player reaches first meaningful action (move + interact or
  first combat) <= 60 s; can state their goal in own words by 5 min;
  "would keep playing" = yes (verbatim) for hook PASS.
- **Wayfinding:** reaches first objective without help; wrong turns
  and stuck moments counted; PASS = 0 interventions, <= 2 stuck
  moments >15 s in first 5 min. Exit/path findable after combat.
- **Combat:** first fight won or survived as designed; player notices
  RED telegraph and reacts (dodges/moves) by 2nd telegraph; attack
  input discovered without prompting; deaths counted with cause.
- **Touch:** movement + attack + interact all performed via touch as
  designed; mis-taps / thumb occlusion / accidental inputs counted;
  PASS = no control the player never found, no repeated mis-tap on
  the same control (>3 = FAIL that control).
- **FPS / performance (device):** sustained FPS + worst frame time in
  busiest Ch1 area, loading time to first playable frame, thermal/
  stutter notes over >= 10 min. PASS = holds target FPS (state target)
  with no >100 ms hitches in normal play. Desktop numbers don't count.
- **Stability:** crashes, softlocks, save/load, resume-after-background:
  any crash/softlock = FAIL, logged with repro steps.
- **Comprehension:** quest text/objective understood (player paraphrase
  matches intent); dialogue skipped vs read noted, not judged.

## Device proof (POCO X6 Pro)
- Install the actual build on the POCO X6 Pro 5G; record build id,
  install method, Android version if known.
- Play the full Ch1 slice start-to-current-end on device, touch only.
- Capture FPS/frame-time (overlay or profiler), loading time, and at
  least start / first-combat / busiest-area screenshots on device.
- Until this has happened, every report says device: NOT RUN — even
  if desktop/headless tests all pass. Device install/in-game update
  download likewise NOT RUN until actually done on the phone.

## Workflow
1. Maker declares build ready for playtest (claim stated so it can fail).
2. Independent QC checks build identity + known-issue list first
   (maker != QC; QC >= 70 to proceed to a fresh player).
3. Run session per protocol; observer != maker where possible.
4. Report within the cycle using the format below; defects graded
   Blocker (crash/softlock/can't progress) / Major (beat FAIL) /
   Minor / Note, each with timestamp + owner lane.
5. Fixes -> new build -> new fresh player for changed beats +
   regression check that previously passing beats still pass.
6. Gate claim only with named evidence: n players, device, build id.

## Pitfalls
- Helping ("just tap there") then reporting PASS — intervention = FAIL
  for that beat, always logged.
- Testing with the maker/QC/friend-who-watched as "fresh".
- Briefing controls/route before the session, then measuring discovery.
- Reporting agent/bot/headless runs as playtest or device proof.
- Averaging away a stuck player ("2 of 3 fine") without reporting the
  stuck beat as a defect.
- Fixing mid-session and continuing as if the run were clean.
- FPS from desktop/editor; thermal throttling only shows on device.
- Asking leading post-questions ("the combat was fun, right?").

## Report format
Build id + date · device (POCO X6 Pro named, or NOT RUN) · player
freshness + genre experience, n= · session length, completed slice?
Y/N, quit point · timeline (key timestamps) · measures table:
hook / wayfinding / combat / touch / FPS / stability / comprehension,
each PASS/FAIL/NOT RUN + measured number · interventions (count +
timestamps) · defects graded with owner · verbatim answers (5 Qs) ·
screenshots/recording paths · what was NOT tested, named ·
recommendation: ship to next gate / fix-and-retest beats listed.
