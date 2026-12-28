# 91 — Breakables, Destruction & Physics Props

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: this file owns breakables/physics props (03 prop craft, 60 physics, 79 restoration state). Precedence/tool status: BOUNDARIES.
> Gates: NOT RUN until run; owner = this file; unblock = named evidence in body.

## 0. Verdict
[Proposal] Destruction is authored and small: pre-fractured swaps,
not runtime fracturing. Breaking things should feel good and mean
something (clearing corruption, opening a path) — not loot confetti
in people's homes.

## 1. Rules
- Tiers: smashable dressing (crates/pots, pooled debris), structural
  (cracked wall/bridge — authored state change, saved), physics
  props (barrels/logs, ≤12 awake, sleep fast — 53 floater budget kin).
- No breaking NPC property without consequence (81); town props
  respawn on rest, structural breaks persist (79/20).
- Rewards: materials/paths/secrets, never gear [Canon]; no farm
  loop — respawned breakables drop nothing.
- Shard forms break by job (70): Sword cracks, Scythe sweeps
  dressing, Dual Blades fastest — same result, different feel.
- Perf: debris pooled, no per-piece rigid bodies beyond budget,
  worst-view capture (08/52); collision swaps with visual (60).

## 2. Chapter 1 slice
Battlefield authored crates (map-data list) + exactly 1 cracked ruin
wall (secret, 80). Briarford: corruption-clearing breakables only, 0 in plaza.

## 3. Ticket checklist
Tier table · pre-fracture assets · save/reset rule · reward audit ·
debris pool · perf capture.

## 4. Gates (NOT RUN)
BR1 state persists/resets right · BR2 respawned breakables drop 0 loot · BR3 ≤12 awake physics props, pooled debris within 52 budget · BR4 collision matches visual · BR5 NPC-property break sets 81 deed · BR6 break response ≤2 frames from hit, debris pooled (capture/log).
