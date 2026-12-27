# 87 — Dynamic World Events & Ambushes

> Owner (BOUNDARIES): unscripted-feeling authored events, ambush
> triggers, event director/budgets. 07 combat rules, 61 roster,
> 47 town life, 21 world/gating, 66 story state, 72 weather.
> Scout gap 2026-12-27: "dynamic event" in 0 files, ambush scattered.
> Labels: [Canon] [Proposal]. Gates NOT RUN.

## 0. Verdict
[Proposal] Authored events with variable timing, never procedural
quest generation and never daily/retention loops. Events make routes
feel alive between story beats; they never gate main progress,
never punish resting/town time, never spawn corruption in safe
plazas [Canon].

## 1. Rules
- Event types: ambush pocket, traveller in trouble, corrupted beast
  sighting, caravan passing, sanctuary light flicker (story trace,
  capped 62/66). Each: trigger zone, cooldown, once-per-phase cap,
  authored start/end, clean fail/ignore path.
- Director budget: ≤1 active event per chunk, global cooldown
  [Proposal ≥4 min], no event during dialogue/cutscene/low-HP
  retreat unless authored; difficulty from 34/48, ≤6 enemies and
  ≤3 telegraphs still hold [Canon].
- Telegraphing: sound/animals/sightline warn before ambush locks;
  player can always retreat; no arena lock without visible cause.
- Rewards: story/standing/materials within 19/81 caps; no required
  power, no missable uniques (80); ignoring an event has at most a
  small authored consequence, never quest failure.
- State: event flags are local + cooldown timestamps in save (20);
  witness rule for journal/standing (66/81); events respect chapter
  state — early visits cannot trigger later-chapter events.

## 2. Chapter 1 slice
Two events only: road ambush pocket (teaches retreat/return) and
traveller cart at ford (help or pass). Both off the plaza, both
ignorable, neither repeatable for farming.

## 3. Ticket checklist
Event table + triggers · director caps · warn/retreat proof ·
chapter-state matrix · reward audit · save/cooldown test · perf spawn.

## 4. Gates (NOT RUN)
EV1 no event in safe/dialogue states · EV2 retreat always possible ·
EV3 cooldown/cap enforced · EV4 chapter-state correctness · EV5 reward
economy audit · EV6 playtest: alive, not annoying.
