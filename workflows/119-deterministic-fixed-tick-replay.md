# 119 — Deterministic Fixed-Tick Simulation & Input Replay

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.

> Owner (BOUNDARIES): simulation determinism contract —
> fixed tick, seeds, input recording, golden replays.
> 40 architecture, 27 QA, 57 CI, 115 staggering, 116 event
> order. Scout gap 2026-12-28: "input replay" in 0 files.
> [Canon] [Proposal].

## 0. Verdict
[Proposal] Combat and quest logic simulate on a fixed tick
from recorded inputs + seed, so any bug or balance claim
reproduces exactly — headless, in CI, without a player.
Presentation may interpolate; simulation never freelances.

## 1. Rules
- Fixed simulation tick decoupled from render FPS (60
  design, 29): accumulator with clamped catch-up; render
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
DT1 same inputs+seed = same end hash · DT2 render FPS does
not change outcomes · DT3 golden replays green in CI ·
DT4 no unseeded randomness in logic · DT5 replay reproduces
a seeded bug · DT6 device/headless hash match.
