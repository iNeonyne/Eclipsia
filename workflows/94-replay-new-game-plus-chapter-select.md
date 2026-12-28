# 94 — Replay, New Game+ & Chapter Select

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
> **Overlap-cluster boundary:** narrative → 13 words/system, 59 truth/reveal, 62–66 structure/arcs/scene/branching/state (roles/02+13).

> Owner (BOUNDARIES): replaying finished content. 65 endings,
> 62 chapter structure, 20 save, 83 front-end, 88 trials.
> Scout gap 2026-12-27: new game plus in 0 files, chapter select
> in 1. [Canon] [Proposal]. NOT RUN.

## 0. Verdict
[Proposal] Replay serves story re-reading (foreshadowing payoff,
13 §10A), not power farming. Chapter select after finishing a
chapter; NG+ only if it changes choices/knowledge, never just
bigger numbers. Nothing missable forces a replay (80).

## 1. Rules
- Chapter select: unlocked per completed chapter, separate save
  slot, choices inside replay never overwrite main save (20/83).
- Carry-over: codex/journal knowledge + cosmetics only; shard
  forms re-earned by story beats (70) unless NG+ variant chosen.
- NG+ variant (deferred decision): earlier dialogue options from
  knowledge, harder enemy mixes (61/34), no new ending gate —
  true ending reachable first run [Canon ending order fixed].
- Achievements/completion: quiet in-game journal marks (13),
  no FOMO, no missable-power achievements.
- Spoiler guard: replay UI hides future chapter titles/art (83).

## 2. Chapter 1 slice
None shipped. Design save slots (20/83) so chapter select can
exist later without migration pain.

## 3. Ticket checklist
Slot isolation · unlock rules · carry-over table · spoiler guard ·
NG+ decision record · save migration test.

## 4. Gates (NOT RUN)
RP1 main save untouched · RP2 unlocks correct · RP3 no missable
force · RP4 spoiler guard · RP5 migration safe · RP6 re-read fun.
