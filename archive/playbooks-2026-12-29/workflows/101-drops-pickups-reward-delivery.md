# 101 — Drops, Pickups & Reward Delivery

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: how rewards physically reach the player. Neighbours: 19 economy, 71 items, 82 vendors, 80 secrets, 91 breakables, 48 balance numbers (pointer only). No gear [Canon]. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 101 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Rewards are delivered, never farmed: authored tables,
visible pickups, guaranteed story items. Killing the same enemy
forever must never be the best income.

## 1. Rules
- Closed drop classes: **crystal fragments** (progression drop
  class — distinct from Elyra's Dual crystal daggers, the
  sanctuary crystal, and the ditched floating idle crystals
  (0 idle, LEDGER D24), none of which are drops, currency or
  count-variable, PB-D2/121 §5;
  wallet/essence accounting stays 19/71), consumable
  ingredients (71/78/93), authored key/story items (never random,
  never missable). No gear, no rarity tiers [Canon].
- Tables in data (56) with pity/guarantee counts; quest-critical
  rewards go straight to inventory with a toast, never to ground.
- Pickup: magnet radius + walk-over collect, no button press in
  combat; pickups persist through the encounter. On proximity
  chunk unload (LEDGER D28 streaming) only the visual despawns:
  uncollected authored/story pickup state is saved and restored
  on return (20/66); a transient respawn drop may expire only
  where its authored table says so, never by unload alone.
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
- DP3 pickup persists encounter end + chunk unload/reload + save/reload + reads at phone size in capture.
Evidence: sim output + capture. NOT RUN.

## 5. Worked example — Chapter 1 reward paths [Proposal]

Walk each §2 source through §1; the delivery channel, not the
player's luck, decides whether a reward can be missed:

| Source | Delivery | Player experience / system truth |
|---|---|---|
| Remnant defeated (authored encounter) | crystal fragments as visible ground pickups | silhouette/glint reads by class without text; magnet + walk-over collect, no button press in combat; fragments are the progression drop class, never Dual daggers, sanctuary crystal, or floating idle crystals (PB-D2/121 §5) |
| Same encounter repeated after first clear | reduced/zero drop rate per anti-farm rule | repeat-kill income never beats first-clear income (§1, DP2); farming is never the best route |
| Orchard ingredient source / breakable (91) | consumable ingredient pickup from the shared table | one economy across enemies and breakables; full stack converts to fragments at the stated rate instead of deleting the reward |
| Second Bowl story reward | direct to inventory with toast | quest-critical rewards never touch the ground, never roll random, never become missable (DP1) |
| Pickup left behind as encounter ends | persists through the encounter | visual despawns on proximity unload, authored/story state saved and restored on return (20/66), so leaving and returning cannot eat a reward |

Pass reading: every reward is either visibly collectable where
it fell or already in the inventory with a toast — nothing
depends on noticing a random roll.

## 6. Failure modes & recovery

- **Missable story reward:** a quest-critical item drops to the
  ground, rolls random, or despawns → DP1 defect; move it to
  direct-to-inventory delivery, never add a recovery grind.
- **Fragment confusion:** a drop reads as a Dual dagger, the
  sanctuary crystal, or a floating idle crystal, or white is
  used for a non-crystal/sanctuary
  pickup → readability/canon defect (§1); fix silhouette/glint
  class, not just colour.
- **Farm beats authored play:** respawn or breakable tables pay
  better than first clears → anti-farm defect (DP2); retune the
  shared table with 19/48, never add a separate breakable economy.
- **Silent overflow loss:** full stack deletes, overwrites, or
  blocks a reward with no conversion → overflow defect (§1);
  convert to fragments at the stated rate and say so in the toast.
- **Pickup eaten by streaming/save:** uncollected or
  story-relevant pickup vanishes on chunk unload or reload →
  persistence defect (DP3, 20/66); save the state, never ask the
  player to re-earn it.
- **Combat pickup friction:** collecting needs a button press,
  magnet pulls through collision, or pickups clutter telegraph
  reading → delivery defect; walk-over collect and class
  readability are the contract (§1).

## 7. Evidence bundle (what unblocks DP1–DP3)

Filed together per claim: drop-table export showing closed
classes and pity/guarantee entries with quest-critical rows
marked direct-to-inventory; anti-farm + overflow simulation
output traced to the 19 curves (repeat-kill vs first-clear,
full-stack conversion); magnet/collect test record with no
combat button press; persistence record across encounter end,
chunk unload, and save/reload; and phone-size capture showing
pickup classes readable without text. Name the build/commit the
capture and sim came from. Until that bundle exists for a gate,
its verdict stays **NOT RUN** (§4) — a drop table alone passes
nothing.
