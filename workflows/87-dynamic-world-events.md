# 87 — Dynamic World Events & Ambushes

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: this file owns authored dynamic events/director (98 objective failure, 07 combat, 66 state). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 87 maker; unblock = named evidence in body.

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
- Telegraphing per 07 (RED telegraphs, caps/floor owned there):
  sound/animals/sightline warn before ambush locks; player can
  always retreat; no arena lock without visible cause.
- Rewards: story/standing/materials within 19/81 caps; no required
  power, no missable uniques (80); ignoring an event = 87 ignore
  path only (objective failure is 98, death is 92) — never quest failure.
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
Owner: 87 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
EV1 0 events triggered in safe/dialogue states (log) · EV2 retreat succeeds in both Ch1 events · EV3 ≤1 active/chunk and ≥4 min global cooldown in log · EV4 chapter-state matrix pass · EV5 reward audit vs 19/81 caps · EV6 both Ch1 events ignorable with 0 quest-failure flags set.
