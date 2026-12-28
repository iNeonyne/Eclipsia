# 86 — Wildlife & Ambient Animals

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
> **Overlap-cluster boundary:** animation craft/feel → 05/25 + roles/08 (HD-2D direction sets: 8 guaranteed / 16 stretch); renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).

> Owner (BOUNDARIES): non-hostile animals, ambient ecology, animal
> reactions. 61 owns enemy/creature roster, 17 AI substrate, 47 NPC
> town life, 45 vegetation, 78 cooking ingredients.
> Scout gap 2026-12-27: wildlife in 3 files, ecology 3, no owner.
> Labels: [Canon] [Proposal]. Gates NOT RUN.

## 0. Verdict
[Proposal] Animals are life-signals, not loot or combat filler.
Small authored sets per region (birds, orchard hens, ford fish
shadows, battlefield crows, sanctuary doves), cheap shared rigs/
shader motion, flee/ignore reactions only. No hunting system, no
pet system, no animal drops in Chapter 1.

## 1. Rules
- Each species: silhouette readable at iso phone size, 2–3 motions
  (idle, move, flee), one sound at most (14), region-true (59).
- Corruption tells through animals first: birds go silent/leave,
  crows gather — never purple animals in Briarford plaza [Canon
  plaza ban]; corrupted creatures are enemies (61), not wildlife.
- Budget: instanced/batched, no per-animal skeleton beyond hero
  species; cap visible ambient animals per screen [Proposal ≤24],
  pooled spawns tied to chunk/phase (20/72), despawn off-screen.
- Reactions: flee from combat/dash, ignore walking Elyra, gather at
  food/rest spots (78) — Elyra learning ordinary life includes
  animals trusting her; scripted beats only for named animals.
- Animals never block paths, doors, telegraphs or interact prompts;
  no collision with Elyra.
- Fishing/hunting: rejected for Chapter 1 (minigame cost, tone);
  ingredients come from vendors/gathering authored nodes (71/82).

## 2. Chapter 1 slice
Crows over battlefield → silence at corrupted pocket; hens + cat in
Briarford; fish shadows at ford; doves at shrine. One scripted beat:
cat follows Elyra to Second Bowl door, then leaves.

## 3. Ticket checklist
Species list per region · rig/anim budget · flee radius tuning ·
phase/weather table (72) · audio cap · chunk pooling · plaza-ban check.

## 4. Gates (NOT RUN)
WL1 phone-size silhouette read · WL2 perf cap on device · WL3 no path/
telegraph blocking · WL4 corruption-tell comprehension in playtest ·
WL5 phase behaviour correct day/night · WL6 no plaza corruption leak.
