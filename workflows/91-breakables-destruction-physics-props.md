# 91 — Breakables, Destruction & Physics Props

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, blue allowed, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: this file owns breakables/physics props (03 prop craft, 60 physics, 79 restoration state). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 91 maker; unblock = named evidence in body.

## 0. Verdict
[Proposal] Destruction is authored and small: pre-fractured swaps,
not runtime fracturing. Breaking things should feel good and mean
something (clearing corruption, opening a path) — not loot confetti
in people's homes.

## 1. Rules
- Tiers: smashable dressing (crates/pots, pooled debris) is the
  Ch1 scope; structural (cracked wall/bridge — authored state
  change, saved) is exactly the 1 Ch1 wall below; physics props
  (barrels/logs, ≤12 awake, sleep fast — 53 floater budget kin)
  are [Proposal, post-Ch1 scope] unless a roadmap ticket pulls
  them in — no runtime fracturing in any tier.
- No breaking NPC property without consequence (81); town props
  respawn on rest, structural breaks persist (79/20).
- Rewards: materials/paths/secrets, never gear [Canon]; no farm
  loop — respawned breakables drop nothing.
- Shard forms break by job (70): Sword cracks, Scythe sweeps
  dressing, Dual Blades fastest — same result, different feel.
  No breakable may require a form the player does not yet have
  on the main path (optional secrets only, 80).
- Perf: debris pooled, no per-piece rigid bodies beyond budget,
  worst-view capture (08/52); collision swaps with visual (60).

## 2. Chapter 1 slice
Battlefield authored crates (map-data list) + exactly 1 cracked ruin
wall (secret, 80). Briarford: corruption-clearing breakables only, 0 in plaza.

## 3. Ticket checklist
Tier table · pre-fracture assets · save/reset rule · reward audit ·
debris pool · perf capture.

## 4. Gates (NOT RUN)
Owner: 91 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
BR1 state persists/resets per §1 tier rule (save/reload + rest-reset test) · BR2 respawned breakables drop 0 loot · BR3 Ch1 leg NOT RUN = pooled debris within 52 budget (capture/log); BR3 DEFERRED leg (physics props post-Ch1 scope, §1) = ≤12 awake physics props, pooled debris within 52 budget · BR4 collision matches visual in both states (capture + 60 sweep) · BR5 (DEFERRED — no NPC-property breakable in Ch1 slice, §2) NPC-property break sets 81 deed · BR6 break response ≤2 frames from hit, debris pooled (capture/log).
