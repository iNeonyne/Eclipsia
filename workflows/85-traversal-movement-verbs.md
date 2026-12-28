# 85 — Traversal & Movement Verbs

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: this file owns movement verb set/gating/readability (60 controller, 06 layout, 21 macro gating). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 85 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Small verb set, authored places: walk/run at 4.5 m/s (200 ms input buffer), dash [Canon],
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
- Heights are authored in tiers (06 metrics gym) within 60's collision
  mechanics (60 wins on mechanics): curbs ≤0.09 m roll-over, 0.10–0.25 m
  micro-ramp or guarded step-up (60 §5.4/60-Q2), vault only as an
  authored context verb where 60 collision support is proven in the gym
  (no free mantle/climb, 60 §5.4.5), ladder above; drops >3 m
  blocked/returned to ledge (sanctuary return is death-only, 92), no
  fall-damage stat. Vault height band is `[Proposal]` until TV1 proves it.
- Water: wade to knee depth slows 30%; deeper = blocked edge with
  visible reason (current, depth colour), never invisible wall.
- Iso readability: landing zone visible before committing; no blind
  drops toward camera; occlusion fade (24/43) covers under-ledge.
- Enemies/NPCs use only verbs their 2D sprite state set (121)
  and nav support (17/47);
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
Owner: 85 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
TV1 metrics gym pass (heights in §1) · TV2 0 strandings in greybox sweep of every verb · TV3 landing zone visible in phone-size capture before commit · TV4 0 gating skips in sweep (21) · TV5 dash/vault within 200 ms buffer, no combat-input conflict (16/29) · TV6 dash VFX within 52 budget on device.
