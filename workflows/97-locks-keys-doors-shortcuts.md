# 97 — Locks, Keys, Doors & Shortcuts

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

> Owner (BOUNDARIES): door/gate mechanism states and shortcut
> unlocks. 21 macro gating, 71 key items, 42 interaction prompts,
> 80 secrets, 75 puzzles, 43 occlusion. Scout gap 2026-12-27:
> gating in 36 files, "door state" in 2, sealed gate in 0.
> [Canon] [Proposal]. No lockpicking verb/minigame = no scope growth.

## 0. Verdict
[Canon] Gating is diegetic and soft: the world shows why Elyra
cannot pass yet, and the answer is story, a key, or a route —
never an invisible wall or a new minigame.

## 1. Rules
- Door states are authored data: open / closed / locked-by-key /
  sealed-by-story / shortcut-barred-from-this-side; state saves
  (20) and is flag-audited (66). One writer per door.
- Soft-lock law: a key is never behind its own door; a consumed
  key is never needed again; quest keys cannot be sold/dropped
  (71/82). Validator walks key-before-door reachability (66).
- Tell before touch: lock, seal, bar or damage reads at gameplay
  zoom before the prompt (42); sealed ≠ locked ≠ secret (80) —
  different silhouettes, sounds and journal wording (13).
- Shortcuts unlock from the far side and stay open; one-way drops
  (85) pair with a return route or sanctuary, never a trap.
- Enemies/NPCs respect door state in pathing (17); a door never
  becomes a combat exploit (kite-through-door) by accident (07).
- Occlusion/roof fade around doors stays 43; this file owns state
  and fairness, not rendering.

## 2. Chapter 1 slice
Veywatch sealed gate teaches sealed-by-story; one Briarford
shortcut door teaches barred-from-this-side. No key hunt in Ch1.

## 3. Ticket checklist
Door-state schema · key reachability validator · tell silhouettes ·
shortcut pairing audit · enemy pathing test · save-state test.

## 4. Gates (NOT RUN)
LK1 no key-behind-own-door · LK2 states save/reload · LK3 tells
read at zoom · LK4 shortcut stays open · LK5 no door exploit ·
LK6 no invisible-wall gating.
