# 91 — Breakables, Destruction & Physics Props

> Owner (BOUNDARIES): breakable/destructible props + loose physics
> props. 03 prop craft/reuse, 60 physics/collision, 41 budgets,
> 71 rewards, 79 restoration state. Scout gap 2026-12-27:
> breakable/destruction in 6 files, no owner. [Canon] [Proposal].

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
Battlefield crates + one cracked ruin wall (secret, 80). Briarford:
only corruption-clearing breakables, none in plaza [Canon].

## 3. Ticket checklist
Tier table · pre-fracture assets · save/reset rule · reward audit ·
debris pool · perf capture.

## 4. Gates (NOT RUN)
BR1 state persists/resets right · BR2 no farm loop · BR3 perf ·
BR4 collision matches visual · BR5 town consequence · BR6 feel.
