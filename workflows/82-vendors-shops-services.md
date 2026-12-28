# 82 — Vendors, Shops & Services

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only).

> Owner (BOUNDARIES): vendor/shop/service design, stock rules, buy/
> sell flow, service NPCs. 19 owns prices/curves, 71 item definitions,
> 16 UI system, 47 NPC routines, 81 standing effects. Scout gap
> 2026-12-27: "shopkeeper" in only 2 files. Labels: [Canon]
> [Proposal]. Gates NOT RUN.

## 0. Verdict

Shops in Eclipsia are **people with a stall**, not vending menus:
a named keeper, a place in town life, stock that reflects region
and story state. [Proposal] Chapter 1: **3–4 vendors/services**
(market stall, repairer, inn/hearth, travelling trader) — enough to
teach buying, selling, and services; no shop in every building, no
gear shop ever [Canon no conventional gear].

## 1. Vendor types & services

| Type | Sells / does | Notes |
|---|---|---|
| General stall | consumables, ingredients (78) | Briarford market, restoration-linked (79) |
| Repairer | shard/kit repair service, project help (79) | artificial-being repairer is a story person, not a menu |
| Inn / hearth | rest, meals, rumours (78/13) | Second Bowl is the Ch1 heart |
| Travelling trader | rotating regional goods, rare ingredient | appears by phase/route (47/72), cart-home flag exists in quest data |
| Faction service | archive, blessing, passage (81) | standing-gated, often non-coin cost |
| Sanctuary keeper | cleansing, ledger, fast-travel help (46) | never sells power |

Services are verbs with scenes where it matters (repair = short
beat + bark), instant where it doesn't (buy 3 potions). No service
requires a minigame; no haggling system in Chapter 1 [Proposal] —
prices are honest, standing/quests change them (81), players don't
argue with a slider.

## 2. Stock rules

- Stock is authored per vendor per story state (56 data):
  `vendor_id, state_flag?, items[{item_id, price_override?, limit?}]`.
  Restock on rest/phase (78/72), limits only on genuinely scarce
  goods; staple consumables never stock-out into a soft-lock.
- Regional identity: stock nouns match region culture (59) and
  dressing (32); a West stall doesn't sell North delicacies until
  the trader brings them. Restoration (79) deepens stock visibly.
- **Never sold:** unique secret rewards (80), recipes (78 learned
  from people), key items, skill unlocks, gear, corruption goods
  in Briarford plaza [Canon]. Healing item availability follows the
  open healing-model decision (71) — vendor design must survive
  either answer.
- Sell-back: player can sell consumables/ingredients at a loss
  (19 rate); quest/key/recipe items unsellable; selling a gift from
  a named NPC triggers a bark if witnessed (81 deed, small).

## 3. Buy/sell flow (touch, 16 owns UI system)

One screen: keeper portrait/nameplate (67 decision), stock list
with icon+name+price+owned count, tap = detail, hold/quantity for
stackables, confirm only for expensive/unique, undo window for
misclick [Proposal 5 s toast]. Coin balance always visible; price
changes show reason ("Selene's friend: −10%") in words (81).
No nested menus deeper than 2, no shop loading screen, exit is one
tap and returns control at the stall (42 interaction contract).

## 4. Economy guardrails (19/48 own numbers)

- Chapter coin income vs vendor prices vs restoration costs (79)
  are one budget sheet; vendors are the main coin sink alongside
  projects and inn rest. No infinite money loop: buy/sell spread,
  gather-node respawn caps, trader rotation limits (48 degenerate
  audit covers shop exploits).
- Prices never scale with player level silently; story-state price
  changes are announced by the keeper. Difficulty presets (34) do
  not change prices.
- Free/premium currency: none. Monetization excluded — no shop
  design may assume real-money anything.

## 5. Keepers as people

Keeper = NPC identity card (31 want/verb/motif/voice), routine
(47: opens stall, lunch, closes, festival variant), memory bits
(first purchase, helped, witnessed), barks for stock/story states
(13). Closed shop = keeper visibly elsewhere, sign/ledger explains
hours; never an invisible wall with a menu. If keeper is quest-
involved, a stand-in or honest closure covers absence (66).

## 6. Data & validation

VendorDef/ServiceDef schemas (56); validator: item ids exist, no
banned categories, price within 19 bands, stock state flags
reachable, keeper NPC exists with routine. Simulation (48): chapter
income/spend paths, exploit scan. Capture: shop screen at phone
size, greyscale price readability (16/58).

## 7. Anti-patterns

Gear shop · vending-machine NPCs · haggling minigame · stock-out
soft-locks · secret rewards for sale · silent price scaling ·
shop in every house · real-money anything · keeper frozen 24 h.

## 8. Gates (all NOT RUN)

- VD1 Ch1 vendor list 3–4, keepers carded, routines placed.
- VD2 stock/state/price validator + economy sheet signed (19/48).
- VD3 buy/sell/undo flow phone capture; ≤2 menu depth.
- VD4 restoration/standing stock changes visible + explained.
- VD5 exploit simulation: no infinite coin/consumable loop.
- VD6 closed-shop and keeper-absent states honest in capture.

## 9. Worked Chapter 1 slice [Proposal]

Vendors: market stall (consumables/ingredients, deepens after
restoration), repairer (service + project help), Second Bowl inn/
hearth (rest/meals/rumours), travelling trader (rotating regional
goods, cart-home). Prices from 19 sheet; Selene-friend discount is
a later-chapter standing example, Ch1 discount comes from helping
the stall owner (deed, 81). No gear, no recipes, no secret prizes.

## 10. Ticket checklist

- [ ] VendorDef/ServiceDef complete; keeper carded with routine
- [ ] Stock by story state; staples never stock-out soft-lock
- [ ] Banned categories validator (gear/recipes/secrets/key items)
- [ ] Buy/sell/quantity/undo flow ≤2 depth, phone capture
- [ ] Price-change reasons shown in words (standing/restoration)
- [ ] Closed/keeper-absent states honest; stand-in or sign
- [ ] Economy/exploit simulation signed with 19/48
- [ ] Sell-back loss + unsellable classes; gates VD1–VD6 stated
