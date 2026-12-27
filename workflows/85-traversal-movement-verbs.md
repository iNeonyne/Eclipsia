# 85 — Traversal & Movement Verbs

> Owner (BOUNDARIES): which movement verbs exist, where they are
> allowed, gating/readability. 60 owns controller/physics mechanics,
> 06 map layout, 21 macro gating, 49 unlock structure, 70 shards.
> Scout gap 2026-12-27: climbing in 7 files, swimming 3, no owner.
> Labels: [Canon] [Proposal]. Gates NOT RUN.

## 0. Verdict
[Proposal] Small verb set, authored places: walk/run, dash [Canon],
step/vault, ladder/stair, shallow wade, ledge drop, shard-assisted
crossing at marked points. No free climbing, swimming, gliding or
mounts in Chapter 1 — each is a whole animation/collision/camera
system; compact world + sanctuary fast travel [Canon] makes mounts
unnecessary. Revisit only with a chapter whose identity needs it.

## 1. Rules
- Every verb: one touch input or context prompt (42), readable
  start/end, cancel/fail state that never strands Elyra.
- Traversal never skips story gating (21/66): marked crossings are
  authored nodes with state, not physics exploits; dash distance is
  fixed and cannot cross designed gaps unless marked.
- Heights are authored in tiers (06 metrics gym): step ≤0.45 m auto,
  vault 0.45–0.9 m, ladder above; drops >3 m blocked or sanctuary-
  return, no fall-damage stat [Proposal].
- Water: wade to knee depth slows 30%; deeper = blocked edge with
  visible reason (current, depth colour), never invisible wall.
- Iso readability: landing zone visible before committing; no blind
  drops toward camera; occlusion fade (24/43) covers under-ledge.
- Enemies/NPCs use only verbs their rig/nav supports (17/47);
  Elyra-only routes are marked by shard-white accents, sparingly
  (colour law: white = Elyra/sanctuary).
- Unlocks (if any later) come from story/crystal progression, never
  gear [Canon]; earlier areas gain optional secrets (80), never
  required backtracking for main quest.

## 2. Chapter 1 slice
Dash + step/vault + stairs/ladders + ford wading + 2 marked shard
crossings (orchard, shrine terrace). Teach in safe ground (33),
test once, then optional use. No new verb after Briarford arrival.

## 3. Ticket checklist
Verb table with heights/speeds · metrics-gym proof (84) · nav/collision
agreement (60) · camera occlusion pass · fail/stranding sweep ·
enemy/NPC verb matrix · save mid-traversal resume (20).

## 4. Gates (NOT RUN)
TV1 metrics gym pass · TV2 no stranding in greybox sweep · TV3 landing
readability at phone size · TV4 gating cannot be skipped · TV5 touch
input conflict-free with combat (16/29) · TV6 device perf with dash VFX.
