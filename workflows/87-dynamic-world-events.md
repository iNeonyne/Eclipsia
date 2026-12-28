# 87 — Dynamic World Events & Ambushes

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).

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
