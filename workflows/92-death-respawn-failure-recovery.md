# 92 — Death, Respawn & Failure Recovery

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only).

> Owner (BOUNDARIES): death/failure loop + recovery. Canon: death
> returns Elyra to last sanctuary. 34 difficulty/death loop bands,
> 20 save, 46 fast travel, 62 chapter beats. Scout gap 2026-12-27:
> respawn in 45 files, no single owner. [Canon] [Proposal].

## 0. Verdict
[Proposal] Death is a return, not a punishment screen. Elyra wakes
at the sanctuary, world keeps what she changed, player keeps what
they learned. Failure teaches; it never deletes progress or story.

## 1. Rules
- Respawn: last sanctuary [Canon], full HP, shards restored;
  enemies in current pocket reset, cleared story beats never do.
- No corpse run, no currency loss, no durability — no gear [Canon].
  Optional stakes live in difficulty presets (34), never default.
- Death causes recorded (23): repeated same-cause deaths trigger
  a hint/rest suggestion, never hidden difficulty change.
- Boss death: short return path, boss HP reset, phase knowledge
  kept by player; dialogue on retry is one line max (13).
- Non-combat failure (puzzle/hazard/quest) recovers in place (75/90)
  — sanctuary return is for death only.
- Wake staging: quiet beat, sanctuary light, optional NPC reaction
  capped (47); skip after first time (55).

## 2. Chapter 1 slice
Battlefield sanctuary wake teaches loop before Briarford; first
death gets Alba/Maren concern line, later deaths silent.

## 3. Ticket checklist
Respawn state matrix · pocket reset rules · cause logging · retry
dialogue cap · wake staging/skip · save integrity (20).

## 4. Gates (NOT RUN)
DR1 no progress loss · DR2 pocket reset correct · DR3 return time
short · DR4 hint trigger works · DR5 save safe · DR6 playtest kind.
