# 86 — Wildlife & Ambient Animals

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: this file owns ambient wildlife/reactions (61 enemies, 17 AI, 47 town life). Precedence/tool status: BOUNDARIES.
> Gates: NOT RUN until run; owner = this file; unblock = named evidence in body.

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
Exactly 5 ambient sets: crows over battlefield (silence at corrupted
pocket), hens + 1 cat in Briarford, fish shadows at ford, doves at
shrine. One scripted beat: cat follows Elyra to Second Bowl door, then leaves.

## 3. Ticket checklist
Species list per region · rig/anim budget · flee radius tuning ·
phase/weather table (72) · audio cap · chunk pooling · plaza-ban check.

## 4. Gates (NOT RUN)
WL1 each of 5 Ch1 sets identifiable in phone-size capture · WL2 ≤24 visible, perf cap on device · WL3 0 path/telegraph blocks in sweep · WL4 ≥4/5 testers read bird-silence as danger cue · WL5 phase table matches day/night log · WL6 0 corrupted/purple animals in plaza capture.
