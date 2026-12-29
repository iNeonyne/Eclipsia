# 87 — Dynamic World Events & Ambushes

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns authored dynamic events/director (98 objective failure, 07 combat, 66 state). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 87 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Authored events with variable timing, never procedural
quest generation and never daily/retention loops. Events make routes
feel alive between story beats; they never gate main progress,
never punish resting/town time, never spawn corruption in safe
plazas [Canon].

## 1. Rules
- Event types: ambush pocket, traveller in trouble, corrupted beast
  sighting, caravan passing, sanctuary light flicker (story trace,
  capped 62/66; authored sanctuary only — never the pending LEDGER D4
  Briarford shrine, 95, and never implies safety is lost). Each: trigger zone, cooldown, once-per-phase cap,
  authored start/end, clean fail/ignore path.
- Director budget: ≤1 active event per chunk, global cooldown
  [Proposal ≥4 min], no event during dialogue/cutscene/low-HP
  retreat unless authored; difficulty from 34/48; enemy/telegraph caps owned by 07 still hold.
- Telegraphing per 07 (RED telegraphs, caps/floor owned there):
  sound/animals/sightline warn before ambush locks; player can
  always retreat; no arena lock without visible cause.
- Rewards: story/standing/materials within 19/81 caps; no required
  power, no missable uniques (80); ignoring an event = 87 ignore
  path only (objective failure is 98, death is 92) — never quest failure.
- State: event flags are local + cooldown timestamps in save (20);
  witness rule for journal/standing (66/81). Soft gating only
  (LEDGER D28): traversal/region load is never story-gated and an
  early visit is exploration — an authored beat may refuse to fire
  early, but that refusal sets no flag, consumes no cooldown or
  once-per-phase cap, and grants no quest credit/failure (66/98);
  the event can still fire when its state is reached.

## 2. Chapter 1 slice
Two events only: road ambush pocket (teaches retreat/return) and
traveller cart at ford (help or pass). Both off the plaza, both
ignorable, neither repeatable for farming.

## 3. Ticket checklist
Event table + triggers · director caps · warn/retreat proof ·
chapter-state matrix · reward audit · save/cooldown test · perf spawn.

## 4. Gates (NOT RUN)
Owner: 87 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
EV1 0 events triggered in safe/dialogue states (log) · EV2 retreat succeeds in both Ch1 events · EV3 ≤1 active/chunk and ≥4 min global cooldown in log · EV4 chapter-state matrix pass incl. early visit = exploration only (0 flags/cooldown/cap consumed, LEDGER D28) · EV5 reward audit vs 19/81 caps · EV6 both Ch1 events ignorable with 0 quest-failure flags set.

## 5. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — road ambush, traveller cart
- On the road outside Briarford, warning cues land first —
  sound, animals, sightline (§1) — before the ambush pocket
  commits. Elyra can engage, or retreat along the route she
  came from; no arena lock appears without a visible cause,
  and RED telegraphs/caps stay owned by 07.
- If she retreats, the event resolves through its ignore/
  retreat path: no quest-failure flag (98), no death routing
  (92), cooldown and once-per-phase cap recorded in save (20),
  and the director stays within its §1 budget before any
  further event can start.
- At the ford, the traveller cart offers help-or-pass: helping
  pays only story/standing/materials within 19/81 caps;
  passing is a clean ignore with no missable unique lost (80)
  and no repeatable farming on return visits.
- Neither event fires in the plaza, during dialogue/cutscene,
  or as punishment for resting/town time. Arriving early is
  exploration (LEDGER D28): Elyra can walk in and out, the beat
  refuses without consuming its cap/cooldown, and it can still
  fire once its authored state is reached.

### Failure modes [Proposal]
- Ambush without warning or retreat: lock-in reads as a trap
  the player could not read or leave. Catch: EV2 retreat
  proof in both Ch1 events, warning-cue capture.
- Director pile-up: overlapping events in a chunk, or events
  during dialogue/cutscene/low-HP retreat. Catch: EV1/EV3
  director log against §1 caps and cooldown.
- Ignore punished: passing the cart sets quest failure, loses
  a unique, or blocks progress. Catch: EV6 ignorable proof
  with flag audit; reward audit vs 19/81 (EV5).
- Chapter bleed / early-visit consumption: later-chapter event
  triggers early, an early refusal burns the once-per-phase cap
  or sets a flag, or a
  sanctuary flicker implies safety is lost / uses the pending
  Briarford shrine (95, LEDGER D4). Catch: EV4 chapter-state
  matrix; authored-sanctuary-only review (62/66).
- Farm/retention drift: repeatable rewards or daily-style
  pressure creep in. Catch: once-per-phase + cooldown save
  test; reward audit shows no required power.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock EV1–EV6, attach: event
table with triggers/cooldowns, director log, warn/retreat
capture for both Ch1 events, chapter-state matrix, reward
audit, and save/cooldown test output. No spawn rate or reward
figure beyond §1/§4 is claimed here; PB-D1–PB-D15 locks apply.
