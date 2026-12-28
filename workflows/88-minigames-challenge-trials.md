# 88 — Minigames & Challenge Trials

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

> Owner (BOUNDARIES): optional minigames, challenge trials, boss-rush
> verdict. 07/18 combat/boss rules, 13 quests, 78 cooking, 80 secrets,
> 34 difficulty. Scout gap 2026-12-27: minigame 4 files, boss rush 0,
> fishing 0. Labels: [Canon] [Proposal]. Gates NOT RUN.

## 0. Verdict
[Proposal] Chapter 1: no standalone minigame. Ordinary-life play
(cooking, helping, exploring) is the counterweight [Canon tone].
Later chapters may add at most one authored minigame per region if
it teaches place/culture; challenge trials (timed arena, no-damage
rematch) are post-story optional content, boss rush deferred until
≥4 bosses exist. Fishing rejected unless a region's identity needs it.

## 1. Rules
- A minigame must reuse core verbs/touch (16) — no new control
  scheme, no rhythm/QTE that fights text-dialogue pacing.
- Rewards: cosmetic/story/materials only; never required power,
  never gear [Canon], never missable uniques (80); score is local,
  no leaderboards/accounts.
- Trials: unlocked after the related story beat, use existing
  arenas/enemies (06/61), modifiers from status/elements (76),
  clear fail/retry in <10 s, no stamina/energy gating.
- Difficulty assists (34) apply inside trials; trial completion
  never required for endings (65).
- Cost rule: minigame/trial tickets state reuse %; a new mechanic,
  rig or interior reclassifies it as a feature needing roadmap slot
  (10), not side content.

## 2. Chapter 1 slice
None shipped. One prototype candidate only if time remains after
vertical slice: shard-target practice at Veywatch (teaches aim 77),
reward = dialogue + materials.

## 3. Ticket checklist
Reuse audit · reward audit · touch scheme check · retry loop ·
assist coverage · save of best scores · cut criteria.

## 4. Gates (NOT RUN)
MG1 core-verb reuse · MG2 reward economy audit · MG3 retry <10 s ·
MG4 assists work · MG5 no ending/progress gating · MG6 playtest fun
without grind.
