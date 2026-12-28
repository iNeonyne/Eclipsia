# 98 — Quest Objective Types & Objective Failure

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); narrative → 13 words/system, 59 truth/reveal, 62–66 structure/arcs/scene/branching/state (roles/02+13).

> Owner (BOUNDARIES): objective-type contracts (protect/defend/
> survive/cleanse…) and what objective failure does. 13 quest
> writing/taxonomy, 66 flags/reachability, 87 dynamic events,
> 92 death recovery, 46 markers. Scout gap 2026-12-27:
> "objective type" and "objective fail" in 0 files; Ch2 protect-
> Nia is canon. [Canon] [Proposal]. Closed type list, no new types
> without a scope decision.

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
- Failure: retry in place from objective start, story flags
  unchanged (66); protected-NPC death in a protect objective is
  a retry, never a canon death — Nia's canon death is authored
  Ch3 story, not a failed objective [Canon].
- Timers only when authored and visible; no hidden fail states,
  no fail-by-walking-away without warning (13 walk-away rules).
- Marker/compass behaviour per type stays 46; witness rule for
  journal credit stays 66/13.
- Rewards/failure costs follow 13/19; no gear, no currency loss
  on objective failure (92 law).

## 2. Chapter 1 slice
Second Bowl = reach/talk/deliver only; protect is taught in Ch2
Millow/ruin before the Cinder Halo choice [Canon].

## 3. Ticket checklist
Type schema + validator · protect readability test · retry-state
matrix · timer visibility audit · marker-per-type table (46).

## 4. Gates (NOT RUN)
OB1 types closed/validated · OB2 protect threat readable ·
OB3 failure retries clean · OB4 no story soft-lock · OB5 no
hidden timer/fail · OB6 Ch2 protect playtest.
