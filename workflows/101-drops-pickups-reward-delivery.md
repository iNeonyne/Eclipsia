# 101 — Drops, Pickups & Reward Delivery

> Owner (BOUNDARIES): how rewards physically reach the player.
> 19 economy, 71 items, 82 vendors, 80 secrets, 91 breakables.
> Scout gap 2026-12-28: "loot drop" in 0 files, "enemy drop"
> in 3, no owner. [Canon] [Proposal]. No gear [Canon].

## 0. Verdict
[Proposal] Rewards are delivered, never farmed: authored tables,
visible pickups, guaranteed story items. Killing the same enemy
forever must never be the best income.

## 1. Rules
- Closed drop classes: crystal shards (progression), consumable
  ingredients (71/78/93), authored key/story items (never random,
  never missable). No gear, no rarity tiers [Canon].
- Tables in data (56) with pity/guarantee counts; quest-critical
  rewards go straight to inventory with a toast, never to ground.
- Pickup: magnet radius + walk-over collect, no button press in
  combat; pickups persist through the encounter, despawn only on
  chunk unload, and are saved if story-relevant (20/66).
- Anti-farm: respawning enemies drop at reduced/zero rate after
  first clear of an authored encounter (87); breakables (91)
  share the same tables, one economy.
- Readability: pickup silhouette/glint by class, white reserved
  for crystal/sanctuary [Canon]; value readable without text.
- Overflow: full consumable stack converts to shards at a stated
  rate, never silently deletes a reward.

## 2. Chapter 1 slice
Remnant shard drops + orchard ingredient pickups + Second Bowl
reward direct-to-inventory; no random key items.

## 3. Ticket checklist
Drop schema + tables · pity test · magnet/collect test ·
persistence test · anti-farm audit · overflow conversion test.

## 4. Gates (NOT RUN)
DP1 no missable story reward · DP2 anti-farm holds · DP3 pickup
read at phone size · DP4 save/reload persistence · DP5 overflow
never deletes · DP6 economy sim vs 19 curves.
