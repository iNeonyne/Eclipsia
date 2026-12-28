# 119 — Deterministic Fixed-Tick Simulation & Input Replay

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: simulation determinism (fixed tick/seeds/input recording/golden replays). Neighbours: 40 architecture, 27 QA, 57 CI, 115 staggering, 116 event order. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 119 maker; unblock = body evidence.

## 0. Verdict
Thin-file label: decision-record scope with checklist + gates below; expand only when a recorder prototype exists.
[Proposal] Combat and quest logic simulate on a fixed tick
from recorded inputs + seed, so any bug or balance claim
reproduces exactly — headless, in CI, without a player.
Presentation may interpolate; simulation never freelances.

## 1. Rules
- Fixed simulation tick 60 Hz decoupled from render FPS (29):
  accumulator, catch-up clamped to ≤4 ticks/frame (≤66.7 ms sim/frame;
  beyond that slow-motion beats spiral; 200 ms input buffer PB-D8 still
  timestamps in real ms, 42 §7.3); render
  interpolation is visual only and never feeds logic.
- All gameplay randomness from seeded streams per system
  (combat, drops 101, ambient 47): seed in save + replay
  header; wall-clock/OS entropy banned in logic (lint 114).
- Input recording: tick-stamped inputs (joystick, buttons,
  form swap, interact) + build id + seed + start state
  hash; replay drives the same code path as live play.
- Golden replays: curated recordings (Second Bowl chain,
  boss phase 66/33, death→sanctuary 92) asserted by end-
  state hash in CI (57); hash change = intentional change
  reviewed like a golden capture (112), never auto-blessed.
- Scope honesty: physics-engine bodies (60) and staggered
  ambient systems (115) are outside the determinism promise
  unless proven; quest/combat state must not depend on
  their exact rest positions (53 buoyancy rule).
- Failure value: a replay attached to a bug report is the
  reproduction; "cannot reproduce" requires a replay attempt
  first (27).

## 2. Chapter 1 slice
Fixed-tick combat/quest core, recorder in dev build (84),
3 golden replays in CI (wake, first meal, combat pocket).

## 3. Ticket checklist
Tick/accumulator spec · seeded RNG streams · recorder +
format · golden replay set + hash assert · non-determinism
lint (114) · bug-report replay rule (27).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
DT1 same inputs+seed = same end hash headless and on device; render FPS does not change outcome · DT2 golden replays green in CI (57), hash change reviewed not auto-blessed · DT3 no unseeded randomness/wall-clock in logic (114 lint). Owner: 119 maker, independent code QC. NOT RUN.
