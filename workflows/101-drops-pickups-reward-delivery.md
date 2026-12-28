# 101 — Drops, Pickups & Reward Delivery

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: how rewards physically reach the player. Neighbours: 19 economy, 71 items, 82 vendors, 80 secrets, 91 breakables, 48 balance numbers (pointer only). No gear [Canon]. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 101 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Rewards are delivered, never farmed: authored tables,
visible pickups, guaranteed story items. Killing the same enemy
forever must never be the best income.

## 1. Rules
- Closed drop classes: **crystal fragments** (progression drop
  class — distinct from Elyra's 12 white crystal shards, which
  are never drops, currency or count-variable, PB-D2/121 §5;
  wallet/essence accounting stays 19/71), consumable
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
- Overflow: full consumable stack converts to crystal fragments at a stated
  rate, never silently deletes a reward.

## 2. Chapter 1 slice
Remnant crystal-fragment drops + orchard ingredient pickups + Second Bowl
reward direct-to-inventory; no random key items.

## 3. Ticket checklist
- [ ] Drop schema + tables (56 data; closed classes §1)
- [ ] Pity/guarantee test
- [ ] Magnet/collect test (no button press in combat)
- [ ] Persistence test (encounter + chunk unload + save, 20/66)
- [ ] Anti-farm audit (repeat-kill income ≤ first-clear)
- [ ] Overflow conversion test (full stack → fragments, never deleted)

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; owner = 101 maker, checker = independent
code QC (maker ≠ checker, PB-D14); unblock = evidence named below.
- DP1 story reward never missable/random (data audit: 100%
  quest-critical direct-to-inventory).
- DP2 anti-farm + overflow conversion proven in sim vs 19 curves
  (repeat-kill income ≤ first-clear).
- DP3 pickup persists save/reload + reads at phone size in capture.
Evidence: sim output + capture. NOT RUN.
