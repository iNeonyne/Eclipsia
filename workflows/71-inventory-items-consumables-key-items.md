# 71 — Inventory, Items, Consumables & Key Items

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: Inventory/items/consumables/key items: taxonomy, caps, lifecycles, data contract. Ch1 cooking at Second Bowl + sanctuary hearths, 7 recipes, meals buff-only, rest heal sanctuary-only (78). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = roles/04 + roles/09 + roles/18; unblock = named evidence in body.

**71 resolution (71 vs 78):** **Ch1 cooking single truth (71 = 78): cooking exists in Ch1 at exactly two hearths — the Second Bowl hearth and the sanctuary hearth; 7 recipes (Alba soup, orchard pie, ford fish, banner stew, herb tea, Maren's plant broth, 1 secret recipe); meals give buffs only, never heal; rest heals at sanctuary only (plus limited draughts, PB-D9). No field cooking, no inn/home/campfire heal.** Materials are used only at those hearths/workbench — no field crafting/cooking. Draughts: capped carry, restock at sanctuary/table/vendor, timed use, no paused-menu heal. No longer an open decision.

## 0. Decision question and core verdict

**Decision question** `[Proposal framing, per 44 §1]`: In a mobile-only isometric ARPG with **no conventional gear**, three shard forms, sanctuaries, and an ultimate that damages Elyra herself, what — if anything — should Elyra carry, so that items serve story, rest, and expedition decisions without becoming a loot treadmill, a menu-healing exploit, or a second progression syst…

### 0.1 The verdict, counted

`[Proposal]` **Elyra carries almost nothing, on purpose.** The inventory is a *satchel of named things*, not a warehouse:

| Ch1 budget `[P]` | Count | Rule |
|---|---:|---|
| Item definitions, total | **12–16** | Every one named, authored, quest- or place-tied |
| Usable consumable types | **≤4** | Incl. the locked limited draughts (§5) |
| Key + quest item types | **4–6** | Unsellable, undroppable, auto-used at their lock |
| Lore/knowledge unlocks shown as items | **3–5** | Letters, recipe, register page — read, not spent |
| Generic material types | **Exist Ch1; use at Second Bowl/sanctuary hearths only** | §8; quest-specific gathered things are quest items |
| Quick-use HUD slots | **1** (2 max, open §19) | One thumb, one decision (§11) |
| Tabs in inventory screen | **3** | Satchel / Key & Quest / Keepsakes & Letters |
| Rarity tiers | **0** | No rarity, no affixes, no item levels (§3.3) |
| Weight / grid-tetris / bag upgrades | **0** | Caps are per-type counts, legible (§4.2) |

1. **Power never lives in the bag.** `[Canon]` No weapons/armour loot; power = levels + crystal progression + form mastery (19 §1, 49 §2). An item that raises DPS permanently is gear wearing a false moustache — reject it at review.
2. **Food is story first, system second.** `[Canon]` Elyra learns food/rest; Alba's soup/table/recipe and the Second Bowl quest are the motif (13 §4.0 care/restoration). Field consumables, if any, must not turn that motif into "eat 14 pies mid-boss."
3. **Healing = sanctuary + limited draughts (LOCKED, BOUNDARIES PB-D9).** §5 states the locked model; there is no model menu to decide. 48 owns the numbers (cap/refill/throughput tuning only).
### 0.2 What "good" looks like, testable

- A returning player opens the satchel and can say what every item is for in one breath each. Any item needing a wiki fails.
- No fight is won or lost in a paused menu. Healing, if usable in combat, is a timed, interruptible act in the world (§12).
- Nothing in the bag is vendor trash: every item is used, read, given, or deliberately kept as a keepsake.
- Death, rest, fast travel and quest refusal can never strand, duplicate, or silently delete a quest-critical item (§7, §15).
- The whole Ch1 item set fits one phone screen per tab at ≥56 dp slots (16 §7.4) with no search box and no sort menu needed to find the healing item. If search is needed, we authored too many items — shrink the set, not the font.
---

## 1. Canon frame — the constraints items must obey

- `[Canon]` **No conventional gear.** No swords/armour drops, no rarity loot treadmill, no vendor-trash (19 §1). Shards visibly assemble into Dual Blades / Sword / Scythe; never a solid standalone weapon item, never a hilt in the bag (BOUNDARIES §2).
- `[Canon]` **Three forms, 3 skills + ultimate each; ultimate enhances the form, damages enemies, and damages Elyra, floor 1 HP.** Any healing item is therefore also an ultimate-cost refund mechanism and must be audited as one (48 §5.5).
- `[Canon]` **Sanctuaries** are checkpoint, heal, save boundary and free sanctuary-to-sanctuary fast travel (42 §9.4, 19 §6.3). Items must not make sanctuaries pointless (infinite field healing) or mandatory after every fight (no field recovery at all on long routes) — 48 owns that dial, this file owns the item shapes that turn it.
- `[Canon]` **Story beats items must serve, not flatten:** Elyra learns to enjoy food and rest; Alba's soup, table and recipe; Second Bowl as care/restoration with visible town change (13 §4.0); Maren the travelling healer, who in the epilogue — corrupted arm, healing magic gone — learns healing via plants.
- `[Canon]` **Colour law** (30 via 51 §4): white crystal = Elyra/sanctuary only, never generic heal/rarity/currency; purple = corruption + Elyra's scarf only, never magic/rarity/ Scythe; red = danger/low-HP/lethal cost + heraldic accent, never ordinary damage or a health-potion colour by default. Item icons, pickup glows and toasts obey it (§11.4).
- `[Canon]` **Corruption never in Briarford plaza;** no item, drop or container may imply otherwise (BOUNDARIES §2).
- `[Canon]` Mobile-only Android, landscape, thumbs. Input buffer 200 ms. The action cluster is already full — Attack, Dash, Skill×3, Ultimate, form swap, contextual Interact (16 §5.3) — so an item button is a real estate decision, not a free addition (§11.2).
### 1.1 The four jobs items are allowed to do `[Proposal]`

Every proposed item must name exactly one primary job; an item with no job is cut, an item with three jobs is split or cut.

| Job | Question it answers | Example shape |
|---|---|---|
| **Expedition** | "Can I push one more room, or turn back?" | Capped healing/cleanse charges |
| **Access** | "What does this open, prove, or permit?" | Key, seal, letter of passage |
| **Care** | "Who fed / taught / trusted Elyra?" | Recipe, shared meal, gift |
| **Memory** | "What does Elyra keep because it mattered?" | Letter, register page, keepsake |

Explicitly **not** jobs: stat stick, build component, currency in disguise, crafting ingredient for a system Ch1 does not have, completion-percentage filler (13 §5.6: no x/y totals in Ch1).

## 2. Reference games — take / adapt / reject

- Take/adapt/reject verdicts retained as headings; research essay trimmed: 2.1 Sekiro — the refillable vessel, one katana, no armour; 2.2 Hades — no gear, many currencies, gifts that return; 2.3 Hollow Knight — healing that competes with offence; 2.4 Death's Door — healing planted in the world, not carried; 2.5 Hyper Light Drifter — tiny carry cap, full heal, real risk; 2.6 Failure cases — CrossCode, Breath of the Wild, Genshin; 2.7 Synthesis `[Proposal]`.
- Sources: 0 URL(s) in pre-trim research (2026-12-27); decisions/numbers above are the retained record — re-verify externally before quoting a source as fact (44).

## 3. Item taxonomy — a closed enum

`[Proposal]` Item `kind` is a closed enum in data (56 §1 closed by default). Adding a kind is a Playbook change, not a content decision. There is **no `equipment` kind** — the validator rejects it by construction (56 §7.2 canon-lock validators).

### 3.1 The six kinds

| Kind | Carried? | Stacks? | Spent? | Job (§1.1) |
|---|---|---|---|---|
| `consumable` | Yes, capped | Yes, small cap | On use | Expedition |
| `key_item` | Yes, unique | No (count 1) | At its lock, or kept | Access |
| `quest_item` | Yes, quest-bound | Only if quest counts | On turn-in/stage | Access/Care |
| `lore_item` | Yes, unique | No | Never | Memory |
| `keepsake` | Yes, unique | No | Never (given back only by story) | Memory/Care |
| `knowledge` | Not an object | No | Never | Care/Access |

- **Consumable:** usable from quick slot or satchel; effect is a closed `effect_kind` enum (§13.2), never free-form script. Food, draught, cleanse — one shape, different fiction.
- **Key item:** opens/proves/permits exactly one authored thing (door, seal, passage, sanctuary rite). Auto-used on interact with its lock; never manually "used" from the bag (§7.2).
- **Quest item:** exists inside one quest's state machine (13 §4.5). May be countable (ingredients for a meal, letters to deliver) only when count is the point (13 §4.4).
- **Lore item:** letter, register page, broken banner clasp. Reading it may unlock a codex entry (13 §5.6); the object stays as the physical receipt. Never the only copy of critical instructions (42 §9.5 examine rule).
- **Keepsake:** given by a person, kept. No stats in Ch1 (§2.2). Its detail pane is a memory: who, where, one line.
- **Knowledge:** recipe, plant lore, a name Elyra can now say. Shown in Keepsakes & Letters tab as a learned thing, not a stackable object. Alba's recipe lives here, not as 40 ingredient items (§6.3).
**Not items, ever:** XP, crystal essence, coin (wallet, 19 §2 — shown in inventory header, never as grid objects); shard forms and skills (49); sanctuary attunements (19/46); map markers; difficulty assists (49 §7.4). If it has a balance curve, it is a resource; if it has a name and a giver, it may be an item.

### 3.2 Sub-rules per kind `[Proposal]`

- Consumables are the **only** kind usable in combat, and only via quick slot (§11.2). Everything else is pause/world use.
- Key/quest/lore/keepsake: unsellable, undroppable, undeletable, unstackable-with-duplicates. A second grant of a unique is a data bug the grant API refuses loudly (§13.3), not a stack of 2.
- Knowledge is granted once, by scene/quest flag; re-grant is a no-op with a journal line, never a duplicate entry.
- No kind may carry permanent stat modifiers in Ch1. Temporary buffs only via consumable, one active food buff at a time (§6.4).
### 3.3 Banned item concepts `[Proposal, canon-derived]`

Rarity tiers and coloured borders-as-rarity (51 §3.2: frame pattern + label if ever needed — Ch1 needs neither); item levels; affixes/random rolls; set bonuses; durability/repair; ammunition for shard forms; lockpicks-as-consumable tax on exploration; resurrection items (death → sanctuary is canon, a revive item would argue with it);

## 4. What Elyra carries — Ch1 counted proposal

### 4.1 The Ch1 satchel `[Proposal — names are working names]`

Counts assume the locked sanctuary+limited-draught model (§5).

| # | Working name | Kind | Source | Sink / fate |
|---|---|---|---|---|
| 1 | Alba's flask / field draught | consumable | Alba, Ch1 early | Charges refill at sanctuary/table (§5) |
| 2 | Traveller's ration (bread, dried fruit) | consumable | Shop, gifts, containers | Eaten; **buff only, never heal** (§6.1) |
| 3 | Bitterleaf cleanse | consumable | Maren | Clears corruption status (§12.3) |
| 4 | Emberroot tonic *(only if buff food adopted)* | consumable | Shop/quest | One timed buff, 48 numbers |
| 5 | Briarford gate key / seal token | key_item | Quest | Auto-used; kept as receipt or surrendered |
| 6 | Sanctuary rite token *(if rite adopted)* | key_item | Exploration | Spent at sanctuary attune |
| 7 | Second Bowl ingredients (named, ≤3 types) | quest_item | Gathering/gifts | Cooked in scene, never field-eaten |
| 8 | Undelivered letter | quest_item → lore_item | NPC | Delivered; copy kept as lore |
| 9 | Alba's recipe (learned) | knowledge | Second Bowl | Unlocks table meal (§6.3) |
| 10 | Maren's plant notes, page 1 | knowledge/lore | Maren | Foreshadows epilogue plant healing |
| 11 | Torn banner clasp / register page | lore_item | Exploration | Codex unlock |
| 12 | Keepsake from first table scene | keepsake | Alba/Nia beat | Kept; detail = memory |
| 13–16 | *Reserve: quest-specific, max 4 more* | quest/key | Writers | Each needs §17 checklist |

Rules: reserve rows are a budget, not a quota — shipping 12 is better than padding to

16. Every row must pass: named giver or place, one-sentence purpose, authored source **and** sink, icon distinct at 32 dp (51 §5.2), and a reason it is not a flag, a wallet number, or a line of dialogue instead.
### 4.2 Caps `[Proposal]`

- Per-type carry cap on consumables, single digits, shown as `3 / 5` in detail pane. Cap is the balance knob (48 sets values); the *shape* — small, legible, upgradeable only by authored care beats — is owned here.
- No total-bag cap in Ch1: with ≤4 consumable types and unique everything else, a total cap only creates refusal friction. Revisit if consumable types ever exceed 6 (§19).
- Quest-item count cap = quest's required count + small slack authored per quest; gathering beyond it is refused in fiction ("Enough. More would spoil.") not by grey UI (§9.3).
- Wallet caps, if any, are 19's; inventory only displays them.
### 4.3 What Elyra pointedly does not carry

No bedroll/camp kit (rest is sanctuary/table, §6.2), no rope/ torch/tool belt (access is form/quest-gated, 13 §4.7 diegetic gating), materials used only at sanctuary workbench/hearth (§8), no second currency in item form, no "junk" category. If a designer wants Elyra to carry a tool, it is a key item with one lock or it is cut.

## 5. Healing model — RESOLVED: sanctuary + limited draughts

**LOCKED (BOUNDARIES PB-D9):** sanctuary full heal + limited draughts (capped, timed, restock sanctuary/table/vendor).

### 5.1 The locked model

Sanctuary rest = full heal + save. Field healing = **limited
draughts only**: capped carry, restock at sanctuary/table/vendor,
timed interruptible use in the world, never from a paused menu.
Cooking buffs are separate from healing (BOUNDARIES PB-D9). No other
healing model is open for adoption; tuning (cap, refill cost,
throughput vs ultimate cost) is 48's, within this shape.

### 5.2 Interaction rules `[Proposal numbers, 48]`

- Healing never refunds ultimate charge, never triggers "on heal" combat bonuses unless 49 designs one explicitly.
- Healing cannot exceed max HP; overheal is wasted and the UI says so before use (`Full` state, §11.3) — no silent waste.
- Draught use is timed and interruptible in combat (§12); never instant, never from paused menu in combat (§15.2).
- Refill points are sanctuary + Alba's table/vendor (fiction: someone fills it). Refill is free or trivially priced; coin never gates baseline healing or poor players spiral (19 anti-grind contract).
- Death refills to the same state as rest (no death tax on charges; 19 §6.3 death keeps resources). Dying to refill must never beat resting: rest is closer or equal, always.
- Level-up heal interaction is 19 §8's proposal; draught healing must be audited together with it, not separately (48 §6.3 degenerate-loop audit, item rows added §15.5).

## 6. Food, rest, and the table — fiction into system

### 6.1 Two kinds of eating `[Proposal]`

| | Cooked meal (7 Ch1 recipes) | Field ration |
|---|---|---|
| Where | Second Bowl hearth or sanctuary hearth only | Anywhere, quick slot |
| Fiction | Elyra learns food/rest; people, talk, time passes | Survival; brief, unglamorous |
| Effect | **One meal buff only — never heal** + scene/memory | **One small buff only — never heal** (48) |
| Cost | Ingredients/time/quest state; sometimes coin (19) | One capped consumable |
| Combat | Never | Timed, interruptible (§12) |

Meals/rations never heal in any form: healing is sanctuary rest +
limited draughts only (PB-D9). Conflating meal with heal is the BOTW
failure (§2.6) and breaks the draught economy. Keep cooked meals
place-bound to the two hearths; keep rations modest, capped, honest.

### 6.2 Rest without items

`[Canon]` **Sanctuary rest is the only rest that heals** (and saves, 42 §9.4); inn/home/Second Bowl table/campfire rest or meals never heal. `[Proposal]` No hunger/thirst/sleep meters, ever — Elyra learning to enjoy rest is an arc, not a survival timer. Rested bonus, if adopted, is 19 §7.5's session-based proposal; inventory's only role is showing the state and its remaining time in the detail pane.

### 6.3 Recipes are knowledge, not ingredient piles `[Proposal]`

- Alba's soup is 1 of the **7 Ch1 recipes** (78 single truth), learned once (`knowledge`); cooking happens only at the Second Bowl + sanctuary hearths, meals buff-only. Second Bowl gathering is quest items for *that* meal, consumed by the scene (§4.1 #7); other recipes use their ≤3 buyable/gatherable ingredients (78).
- Maren's plant notes: knowledge that foreshadows epilogue plant healing. In Ch1 they justify the cleanse consumable's fiction and one examine/gather beat — they do **not** unlock a crafting system. Writers (13) own when plant healing becomes mechanical; inventory must not pre-empt the epilogue.
- A full cooking/crafting system **beyond the locked Ch1 scope (2 hearths, 7 recipes, buff-only meals, §6.1/§8, BOUNDARIES PB-D9)** is **rejected for Ch1**: ingredient taxonomy, recipe UI, buff matrix and economy sink all at once, for a chapter whose food beat is one bowl of soup shared at a table. Revisit post-Ch1 only with a named design need (§19).
### 6.4 Buff food rules `[Proposal, numbers 48]`

One active food buff; eating another replaces (UI warns with both names). Buffs are expedition preparation (eat before the ford), not combat rotation: duration in minutes, effect legible in one line, no stacking with same-bucket skill effects beyond 48 §7.4 buckets. No buff is required to pass a gate; a fight tuned assuming buff food is a tuning defect.

## 7. Key, quest, and lore item lifecycle

### 7.1 Lifecycle states `[Proposal]`

```text
ungranted -> carried -> (spent_at_lock | turned_in |
            transformed_to_lore | kept_as_receipt)
```

Every key/quest item declares its terminal state in data. "Kept as receipt" is deliberate: the gate key Elyra keeps after Briarford is memory; the seal token surrendered at the rite is spent. Ambiguous fate = authoring defect (§17).

### 7.2 Use is contextual, never menu-driven `[Proposal]`

Walking to the lock with the key shows the Interact prompt (42 owns prompt); pressing it consumes/presents the item in the world with a line of fiction. The inventory detail pane for a key item shows *where it belongs* in Elyra's voice ("Briarford gate. Alba said the lock sticks.") — a hint surface, not a Use button.

### 7.3 Soft-lock armour (with 13 §4.5, 42 §11)

- Quest items unsellable/undroppable or re-issuable; never a single-copy consumable gating main progress (13 §4.5.6).
- Death keeps carried quest items (13 §4.5.4); fast travel keeps them; refusal/abandon keeps progress (13 §4.5.2–3).
- Pre-completion: gathering the item before the quest stage credits the stage with an acknowledging line (13 §4.5.1); the grant API must therefore accept items before the quest is active, and quest evaluation reads inventory state, not only grant events (13 §4.5 state-from-world rule).
- Fallback recipient/route for every turn-in (13 §4.5.5); inventory shows the fallback in the detail hint once known.
- Item loss by story (stolen, broken, given away) is a quest state transition with journal entry, never silent removal.
### 7.4 Lore items and codex

Reading a lore item opens its text card (42 §9.5 examine) and may unlock a codex entry (13 §5.6: biased in-world author, no wiki voice, nothing load-bearing only in optional text). Item text template is 13 §5.6's: concrete name → one line function → 1–2 sentences naming a person/place → optional hint; mechanics in a separate field, rendered separately.

## 8. Crystals, materials, and crafting — sanctuary-only

- `[Canon/19]` Crystal progression is a resource (essence), spent on forms/tree/attunements. Exploration shard clusters grant essence **directly to wallet** on pickup (42 magnet, toast `+N essence`); they are never inventory stacks the player must "use" to convert. Conversion steps are friction with no decision inside them.
- **Materials EXIST Ch1:** small named ingredient/material set (cooking/restoration), gathered/bought, used only at the Second Bowl/sanctuary hearths or sanctuary workbench; no field crafting, no gear crafting, no gathering-node grind, caps prevent hoarding (78/79).
- If a later chapter adopts materials, entry conditions: a named sink shipping in the same chapter, ≤3 types, caps, a person who wants them (Maren's plants are the obvious fiction), and 19 re-running source/sink. Until then, "material" in a ticket is a review flag.
- Enemy drops: coin, essence (elites/bosses, authored); draught refill only where 48 caps it per encounter (48 §5.6: no infinite sustain). No random loot tables with rarity; drops are authored per encounter family with bounded variance (48 §6.2 reward cadence).
---

## 9. Pickup, loot, and grant rules (42 delivers, 71 receives)

42 §9.3 owns proximity, prompt, magnet and presentation. This section owns what happens to inventory state on grant.

### 9.1 Grant paths `[Proposal]`

| Path | Presentation (42) | Inventory effect |
|---|---|---|
| Auto/magnet | Fly-to-Elyra, aggregated toast | Wallet or stack +N, cap-checked |
| Press pickup | Labelled prompt, refusal moment | Unique grant or stack +N |
| Container | Press, once by id, lid persists | Authored contents, all-or-refused |
| Quest reward | Scene/journal, kind previewed (13) | Grant on turn-in commit |
| Shop | Vendor UI (19 prices) | Stack +N, coin −price, atomic |
| Gift/scene | Dialogue/staging (55/13) | Unique/knowledge grant |

### 9.2 Atomicity and idempotence `[Proposal]`

Grant is a transaction: check cap/unique/quest-state → apply → toast/journal. Partial grants are banned (container with 3 items where 1 is capped: refuse whole container with reason, or author contents that cannot cap — pick per container in data, default refuse-whole).

### 9.3 Full-cap refusal `[Proposal]`

At cap, press pickups stay in the world with a reason toast ("Flask full", "Satchel full of rations"); auto/magnet items that cannot be taken **do not magnetise** — they remain as press pickups. Nothing is destroyed, converted to coin, or auto-consumed on pickup (reject Hyper Light behaviour, §2.5).

### 9.4 Persistence `[Proposal, save format 20]`

Taken-ids in save delta (42 §9.3); respawn authored per pickup: world uniques once, container contents once, gathering quest items per quest state, enemy drops session-only.

## 10. Stacking, sorting, selling, dropping

- **Stacking `[P]`:** identical consumables stack to cap; no partial-stack splitting, no stack merging UI. Draught charges are one item with `charges/max_charges`, not N flasks.
- **Sorting `[P]`:** fixed authored order — quick-slot item first, then consumables by job (heal, cleanse, buff), then newest. No sort menu, no manual drag-arrange, no search in Ch1; needing them means the set is too big (§0.2). New-item pip clears on viewing the item, not on opening the tab (16 §7.2 badge rule, applied to items).
- **Selling `[P, prices 19]`:** only surplus consumables may be sold, at a loss vs buy price (no converter arbitrage, 48 §6.3.5); key/quest/lore/keepsake/knowledge unsellable. Vendor buyback of a just-sold consumable at sell price, same visit only — misclick armour, not a bank.
- **Dropping/discarding `[P]`:** banned in Ch1. No drop, no destroy, no "make room" — caps are per-type, uniques are few, and dropped-item world state is pure soft-lock surface. The only exits from the bag are use, turn-in, lock-spend, story loss, and (if kept) selling surplus consumables.
- **Gifting `[P]`:** giving is a scene/quest act (Second Bowl, Hades loop §2.2), never a freeform "give any item to any NPC" verb. Giftable items are flagged per quest in data.

## 11. Mobile inventory UI (16 owns layout, 51 owns icons)

### 11.1 Screen shape `[Proposal within 16 §7]`

Pause → Inventory, ≤3 taps from pause, Android Back = one level up (16 §7.1). Three labelled tabs (icon + text, never icon-only): **Satchel** (consumables) / **Key & Quest** / **Keepsakes & Letters** (lore, keepsake, knowledge). Header: coin + crystal essence (wallet display only, §3.1). Grid of ≥56 dp slots with count badges (16 §7.4);

### 11.2 Quick slot — the one-thumb decision `[Proposal]`

16 §5.3 warns the combat cluster is full and potion-like things go to top-edge or pause. That is right for menus and wrong for mid-fight healing: Genshin needed the NRE gadget precisely because bag-diving on a phone fails (§2.6).

### 11.3 States and feedback `[Proposal]`

Every slot/button: ready, pressed, selected, full, empty, unusable-with-reason (`Full HP`, `No charges — rest or see Alba`, `Not in combat` for seated/quest use), new pip. Reason is text in the detail pane, never colour alone (51 §8 state language). Use-from-satchel outside combat: one tap on Use, no confirm (reversible-by-refill or cheap);

### 11.4 Icons and colour `[Canon law, craft 51]`

Literal object first, one variant cue second; consumable containers differ by shape (flask/bundle/wrap/vial), not liquid colour alone (51 §3.2). No white-crystal heal icon (white = Elyra/sanctuary), no purple tonic, no red potion (red = danger/cost); heal/restore mark is bowl/arch/returning shard family (51 §3.1).

## 12. Using an item in combat — state machine

`[Proposal, timings 48/25, buffer canon 200 ms]`

```text
idle -> requested (quick tap, buffered 200 ms, revalidated)
     -> committed (animation starts, charge/count reserved)
     -> applied (effect lands at authored frame)
     -> recovery -> idle
interrupt: hit/dash before applied = cancelled, reservation
  refunded or partial per 48 §5.6 rule — never silent full
  consumption for zero effect.
```

- Movement during use, cancel windows and lockouts are 48/25 numbers; this file requires only: use is *visible* (Elyra drinks/eats, shards lower), *interruptible*, and *priced in time* so it competes with attacking/dashing (§2.3 lesson).
- One consumable use at a time; buff + heal cannot queue. Shared use-cooldown (fullness-equivalent, §2.6) only if 48's throughput audit demands it — charges/caps first.
- Cleanse (`bitterleaf`) removes corruption status; it never heals HP as well. One item, one verb; combo items are how a 4-item satchel becomes a mandatory item.
- Paused-menu use in combat is banned for consumables (§15.2). Opening pause mid-fight to *look* is safe (16 §7.1 pause truly pauses); eating there is not offered.

## 13. Data model, IDs, validation (56 owns machinery)

### 13.1 Definitions `[Proposal]`

One authored source per field (56 §0): item defs are JSON or `.tres` per 56 §3.1 matrix row "Item/reward definitions — no equipment type exists". Ch1 count (≤16) is far below bulk threshold; no CSV. Fields:

```text
ItemDef: id, kind (closed enum §3.1), name_key, function_key,
  fiction_key, icon_id, effect_kind (closed, §13.2) | none,
  cap | charges_max, quick_slot_eligible, sellable,
  source_refs[] (quest/shop/container ids), sink_ref,
  terminal_state (key/quest), codex_unlock_id | none,
  colour_law_tags[] (validator input, §13.4)
InventoryState (save, 20): stacks {item_id: count},
  charges {item_id: n}, uniques_owned[], knowledge_owned[],
  quick_slot_item_id, seen_item_ids[]  # ids only, never positions
```

### 13.2 Closed effect enum `[Proposal]`

`heal_charges`, `heal_flat`, `cleanse_status`, `buff_timed`, `none`. A new effect kind needs 48 numbers + 49 interaction check + validator row in the same ticket. Effects reference balance rows by id; item data never hard-codes heal amounts (48 §8 one source of truth for numbers).

### 13.3 Grant/consume API `[Proposal]`

Single authoritative path (49 §13 pattern): `grant(item_id, count, source_id) -> ok | refusal_reason`, `consume(...)`, `spend_at_lock(...)`. All paths in §9.1 call it; no system mutates InventoryState directly. Refusals are named (`at_cap`, `already_owned`, `quest_not_active_ok` is *not* a refusal, §7.3) and UI renders the reason.

### 13.4 Validators `[Proposal encoding, 56 §7]`

Fail build on: unknown kind/effect; `equipment` anything; consumable without cap; unique with cap >1; key/quest item sellable or droppable; item with no source or no sink/terminal state; icon_id missing or colour-law tag violation (white/ purple/red misuse §11.4); quest item referenced by no quest; shop stock referencing unsellable/unique item;

## 14. Economy boundary (19 owns curves and prices)

This file supplies item *shapes*; 19 §5 supplies faucets, sinks, ratios and prices, and re-runs its chapter budget when items change. Boundary rules `[P]`: coin buys convenience and care (rations, seated meals, services), never baseline survival, never crystal essence, never XP (19 §2 no conversion);

## 15. Failure modes — detection and prevention

| Failure | Smell / metric | Prevention in this file |
|---|---|---|
| **15.1 Hoarding** | Finish chapter with full stacks; heal use ≈0 | Refillable or cheap+legible (§5); no rare tiers; teach use early in a forced-but-safe beat; `[Sourced]` finite+opaque value = rational hoarding (§20) |
| **15.2 Menu-healing trivialises** | Kills/deaths decided in pause; ult→pause→eat loop | Combat use = timed world act (§12); no paused eating; throughput capped by charges (48) |
| **15.3 Item bloat** | >16 Ch1 defs; tiered duplicates; search needed | Counted budget §4.1; reserve rows; one-in-one-out after cap |
| **15.4 Dead items** | Item never used/read/given in playtest | Source+sink required (§13.4); §17 per-item checklist; cut, don't buff into mandatory |
| **15.5 Ult/heal degenerate loop** | Ult casts/encounter spikes; value-per-HP-paid collapses (48 §5.5) | 48 audit incl. item rows; heal never refunds ult charge (§5.3) |
| **15.6 Soft-lock by item** | Key sold/dropped/consumed; single-copy gate | §7.3 armour; unsellable/undroppable; re-issue/fallback |
| **15.7 Converter arbitrage** | Buy→sell, farm pickup→coin loops | Sell at loss; no overflow-to-coin (§9.3); 48 §6.3 audit |
| **15.8 Sanctuary irrelevance / tyranny** | Never rest, or rest after every fight | Route-length + charge tuning is 48's dial (§5.2); items must not pre-empt it |
| **15.9 Icon/colour confusion** | Heal read as danger; purple tonic read as corruption | Colour law §11.4; 51 recognition gates |
| **15.10 Save duplication** | Reload duplicates uniques/stacks | Idempotent grant by source id (§9.2); ids-not-positions (13 §7) |

## 16. Chapter 1 scope and production cost

### 16.1 In / out `[Proposal]`

**In:** taxonomy + grant API + satchel UI (3 tabs) + quick slot (if B/C) + ≤16 item defs + validators §13.4 + Second Bowl quest items + Alba recipe knowledge.

### 16.2 Cost per item `[Proposal]`

An item is content: design line, icon (51 pipeline), name + function + fiction text (13), world prop/pickup presentation if placed (42), use animation/VFX/audio if consumable, balance row if effect-bearing (48), source placement, sink wiring, validator fixture, QC pass. Consumable ≈ 3× lore item cost. Budget the 12–16 accordingly;

## 17. QC gates and checklists — all NOT RUN
**Gates status (2026-12-28):** owner = roles/04 + roles/09 + roles/18; checker = independent code/technical QC only (makers never self-QC code), art/look verdict = user (no art-QC gate, PB-D14); every gate NOT RUN until run with named evidence in this section.

Makers never self-QC (58). Honest PASS / FAIL / NOT RUN / BLOCKED per gate; no gate below has run.

| Gate | Bar `[P]` | Status |
|---|---|---|
| G1 Taxonomy/validator | §13.4 rules fail known-bad fixtures, pass Ch1 set | NOT RUN |
| G2 Soft-lock matrix | 42 §11 rows for items: sell/drop/death/refusal/pre-completion/full-cap | NOT RUN |
| G3 Healing tuning proof | Locked sanctuary+draughts (§5) route test, 48 interprets numbers | NOT RUN |
| G4 Thumb test | Quick slot vs Dash/Ult mis-tap rate on device, landscape | NOT RUN |
| G5 Satchel glance test | New player names each item's job after one open | NOT RUN |
| G6 Hoarding audit | Playtest end-of-chapter stacks/charges vs §15.1 | NOT RUN |
| G7 Icon recognition | 51 §11 protocols at 32 dp + greyscale + colour law | NOT RUN |
| G8 Economy re-run | 19 chapter budget with final item sources/sinks | NOT RUN |
| G9 Save/load | Grant/consume/death/rest/fast-travel state integrity | NOT RUN |

**Per-item checklist** (ticket items): one primary job (§1.1) · kind + terminal state · named source and sink · cap/charges (48) · icon + colour law · text template (13 §5.6) · refusal behaviour at cap · death/refusal/pre-completion behaviour · telemetry event · validator fixture if new shape.

## 18. Anti-patterns — instant review flags

Equipment kind or stat-bearing keepsake in Ch1 · rarity colours · stack cap >9 on a combat consumable · tiered duplicate foods · paused-menu eating · quick-item cycling · drop/destroy UI · overflow-to-coin · material with no sink · recipe requiring ingredient farming in Ch1 · hunger meter · revive item · essence-priced consumables · quest reward = potion stack · item text that…

## 19. Open decisions (studio/Neonyne, not assumed)

1. **Draught numbers only** (cap/refill/throughput, §5 locked model): 48 tunes, G3 proves. Model choice is locked (sanctuary + limited draughts, PB-D9) — not an open decision.
2. **Second quick slot** (cleanse/buff) vs cluster crowding (16 §5.3). Needs device thumb test G4.
3. ~~Buff food in Ch1?~~ RESOLVED: meals/rations buff-only, never heal; 7 recipes, Second Bowl + sanctuary hearths (§6.1, 78).
4. **Selling** kept (surplus consumables) or cut (§10)?
5. **Keepsake effects** ever, or memory-only forever (§2.2)? If ever: 49/48 own the effect, this file owns the object.
6. **Materials/crafting** post-Ch1 entry conditions (§8) — Maren plant fiction is the candidate, epilogue timing is 13's.
7. **Carry-cap growth** cadence: care beats only, or also sanctuary attunement (19 §5.2 sink list)? Pick one owner.
8. **Cleanse status**: does Ch1 corruption apply a cleansable status at all (07/48), or is bitterleaf cut with it (§16.1)?

## 20. Sources (accessed 2026-12-27, own-wording synthesis)

- Sources: 12 URL(s) in pre-trim research (2026-12-27); decisions/numbers above are the retained record — re-verify externally before quoting a source as fact (44).
