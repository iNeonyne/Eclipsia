# 82 — Vendors, Shops & Services

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns vendors/shops/service presentation+stock (95 sanctuary services, 93 repair rules, 19 prices, 71 items). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 82 maker; unblock = body evidence.

**User decision 2026-12-28 — "design Trader":** Trader
(travelling trader, §1/§9) design work is authorised by the
user. This is a design-work go only: the Trader is not designed
yet by this record, and no Trader canon (identity, stock, route,
or story detail beyond what this file already states as
proposal) is invented or decided here. Design output still
needs its own evidence; gates VD1–VD6 remain NOT RUN (§8).

## 0. Verdict

Shops in Eclipsia are **people with a stall**, not vending menus:
a named keeper, a place in town life, stock that reflects region
and story state. [Proposal] Chapter 1: **exactly 4 vendors/services**
(market stall, repairer stall, inn/hearth, travelling trader) — enough to
teach buying, selling, and services; no shop in every building, no
gear shop ever [Canon no conventional gear].

## 1. Vendor types & services

| Type | Sells / does | Notes |
|---|---|---|
| General stall | consumables, ingredients (78) | Briarford market, restoration-linked (79) |
| Repairer stall | presents repair service (rules/outputs: 93), project help (79) | artificial-being repairer is a story person, not a menu |
| Inn / hearth | NPC-served meals, rumours (78/13); player cooking Ch1 = Second Bowl + sanctuary hearths only (78 single truth; 95 sanctuary services) | Second Bowl is the Ch1 heart; inn meal = buff, not HP heal (96) |
| Travelling trader | rotating regional goods, rare ingredient | appears by phase/route (47/72), cart-home flag exists in quest data |
| Faction service | archive, blessing, passage (81) | standing-gated, often non-coin cost |
| Sanctuary keeper | — not a vendor; sanctuary services owned by 95 (pointer only) | never sells power; no shop UI at sanctuary |

Services are verbs with scenes where it matters (repair = short
beat + bark), instant where it doesn't (refill Alba's flask charges up to cap, 71 item / 48 numbers / 96 source pool). No service
requires a minigame; no haggling system in Chapter 1 [Proposal] —
prices are honest, standing/quests change them (81), players don't
argue with a slider.

## 2. Stock rules

- Early arrival (D28): a vendor in a region visited before its
  story beat is present and proximity-loaded regardless of story
  flags, selling staples at band-appropriate stock; story-state
  rows deepen stock / open a `sealed_by_story` service interactable
  only — never a border, wall ring, or story-flag load gate that
  hides the stall. Stock is authored per vendor per story state (56 data):
  `vendor_id, state_flag?, items[{item_id, price_override?, limit?}]`.
  Restock on rest/phase (78/72), limits only on genuinely scarce
  goods; staple consumables never stock-out into a soft-lock.
- Regional identity: stock nouns match region culture (59) and
  dressing (32); a West stall doesn't sell North delicacies until
  the trader brings them. Restoration (79) deepens stock visibly.
- **Never sold:** unique secret rewards (80), recipes (78 learned
  from people), key items, skill unlocks, gear, **Elyra's Dual
  crystal daggers / floating crystals / Sword/Scythe forms
  (D24/D26 — weapons are never shop stock, repairer never reforges
  a paused form into stock)**, corruption goods
  in Briarford plaza [Canon]. Healing is LOCKED: sanctuary rest +
  limited draughts only (71 flask item, 48 cap numbers, 96 source
  pool; 93 alchemy refills the same charges). Vendors refill flask
  charges to cap only — no draught stockpile to bypass the cap.
- Sell-back: player can sell consumables/ingredients at a loss
  (19 rate); quest/key/recipe items unsellable; selling a gift from
  a named NPC triggers a bark if witnessed (81 deed, small).

## 3. Buy/sell flow (touch, 16 owns UI system)

One screen: keeper portrait/nameplate (67; detailed 2D locked PB-D10), stock list
with icon+name+price+owned count, tap = detail, hold/quantity for
stackables, confirm only for expensive/unique, undo window for
misclick [Proposal 5 s toast]. Coin balance always visible; price
changes show reason ("Selene's friend: −10%") in words (81).
No nested menus deeper than 2, no shop loading screen, exit is one
tap and returns control at the stall (42 interaction contract).

## 4. Economy guardrails (19/48 own numbers)

- Chapter coin income vs vendor prices vs restoration costs (79)
  are one budget sheet; vendors are the main coin sink alongside
  projects and inn meals (buff only, 0 HP — 96; rest/heal is
  sanctuary, not a paid inn service). No infinite money loop: buy/sell spread,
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
Owner: 82 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.

- VD1 Ch1 vendor list = the 4 named in §9, keepers carded, routines placed.
- VD2 stock/state/price validator + economy sheet signed (19/48).
- VD3 buy/sell/undo phone capture; ≤2 menu depth, ≤3 taps to refill flask, undo toast 5 s.
- VD4 restoration stock changes visible + explained (DEFERRED leg: standing-driven stock/discount — later-chapter example, §9).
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

## 11. Worked example — market stall, before and after restoration [Proposal]

Walk the §9 market stall through the §3 flow in both story
states; the keeper stays a person throughout (§5):

| Beat | Player sees / does | System truth |
|---|---|---|
| Approach, stall broken | keeper present with want/verb stated; limited or no stock, honest sign/ledger | VendorDef state flag = pre-restoration; no invisible menu (§5) |
| Restoration completes (79) | stall rebuilt, keeper bark acknowledges the help | stock deepens by authored state (§2); any price change shows its reason in words (§3) |
| Buy staples | icon + name + price + owned count; tap detail, quantity for stackables | coin balance always visible; staples never stock-out into a soft-lock (§2) |
| Refill flask | service verb at the stall, charges restored up to cap only | no draught stockpile bypassing the cap (§2 healing lock; numbers stay 48/96) |
| Misclick | undo toast offered, then expires | purchase reversed inside the §3 window; no silent coin loss |
| Sell back | consumable sold at a loss; quest/key/recipe item refused | unsellable classes enforced by validator, not by greyed-out hope (§2/§6) |
| Keeper absent | stall closed, keeper visibly elsewhere or stand-in present | closure explained in-world; quest absence never soft-locks a service (§5) |

Pass reading: the same stall reads as one named person's
livelihood improving with the town — not a menu that gained rows.

## 12. Failure modes & recovery

- **Banned stock appears:** gear, recipe, secret reward, key
  item or skill unlock listed for sale → validator failure (§6);
  remove the entry, never price it out of reach as a fix.
- **Healing bypass:** vendor sells stockpilable healing beyond
  the flask cap, or an inn meal restores HP → breaks the §2/§4
  healing lock (96); refill-to-cap and buff-only meals are the
  whole allowance.
- **Silent price drift:** price changes with level, difficulty,
  or story state without the keeper announcing the reason →
  defect per §3/§4; show the reason in words or revert the change.
- **Stock-out soft-lock:** a staple or required service becomes
  unavailable with no alternative → restock/state-flag defect
  (§2); scarce limits belong only on genuinely scarce goods.
- **Money loop:** buy/sell spread, gather respawn, or trader
  rotation yields unbounded coin or consumables → economy defect
  for the 48 degenerate audit (VD5); close the loop in data.
- **Frozen keeper:** keeper never leaves, closes, or reacts;
  closed shop is an invisible wall → routine/memory defect (§5,
  VD6); place the routine and honest closure states.

## 13. Evidence bundle (what unblocks VD1–VD6)

Filed together per claim: VendorDef/ServiceDef export with
keeper cards and routines; stock/state/price validator output
including banned-category checks; the signed chapter economy
sheet tracing vendor prices against income and restoration costs
(19/48/79); phone capture of buy/sell/quantity/undo and flask
refill at readable size; before/after-restoration stock capture
with the price-reason wording visible; exploit-simulation output;
and closed-shop / keeper-absent captures. Name the build/commit
the captures came from. Until that bundle exists for a gate, its
verdict stays **NOT RUN** (§8) — a priced stock list alone
passes nothing.
