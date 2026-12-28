# 71 — Inventory, Items, Consumables & Key Items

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
> **Summary card:** Inventory/items/consumables/key items in a no-gear game: taxonomy, caps, lifecycles, item data contract.
> **NOT RUN owner:** roles/04 + roles/09 + roles/18. **Unblock:** item data validating (56) + inventory screen capture at phone size.

> **Status:** researched and written 2026-12-27; BOUNDARIES ownership
> row present (integrated as topic owner). Index/router/count sync is
> integrator-owned — verify there, do not re-claim candidate status.
> Content below remains proposal until its gates pass.
> Every device, playtest, balance and visual verdict named here is
> **NOT RUN** until proved otherwise. (Gate 1A 0/2 / Chapter-1-not-ready
> was a 2026-12-27 snapshot — historical; verify current state in
> `studio/STATUS.md`.)
> **Scope:** Eclipsia — mobile-only Android, landscape, 3D isometric dark-fantasy
> action RPG in Blazium 0.9.149 (Godot 4.8-line fork) + GDScript, pixel-texture art,
> Chapter 1 (West / Briarford) first, agents build, Neonyne directs and holds the gates.
> **Boundary — this file OWNS:** what kinds of items may exist in a no-gear game, the
> closed item taxonomy, what Elyra carries and its caps, consumable/food/key/quest/lore
> item lifecycles, stacking, sorting, sell/drop rules, pickup-to-inventory grant rules,
> the inventory screen's item-level behaviour, and the item data contract other systems
> consume.
> **This file does NOT own** (summarise + link only, never a second table):
> healing/ultimate/balance numbers ([48](48-game-balance.md) §5.5–§5.6); XP/crystal/coin
> curves, prices, source/sink ratios ([19](19-economy-progression.md)); quest structure,
> reward kinds, item prose voice ([13](13-game-writing-story-dialogue-lore-quests.md)
> §4.6, §5.6); interaction prompts, proximity, pickup presentation
> ([42](42-interaction-system-interactables.md) §9.3); HUD layout, touch targets,
> pause-menu information architecture ([16](16-ui-ux.md) §5, §7); icon craft and colour
> law execution ([51](51-icon-making-game-ui.md) §3.2, §4); skills/tree
> ([49](49-skills-and-skill-trees.md)); content schemas, ID grammar, validator machinery
> ([56](56-content-authoring-tools-data-design.md)); save format/migration (20);
> research method ([44](44-how-to-research-game-dev.md)).
> Canon (`gdd-canon.md`), the master directive, `BOUNDARIES.md`, and Neonyne's latest
> direction win on any conflict with this file. Excluded, never re-propose (Neonyne,
> 2026-12-27): localization, accessibility, marketing, monetization. Nothing here
> implies IAP, gacha, premium currency, ads, energy timers, or paid item packs — ever.
> If a sentence below can be read that way, it is a defect.

**Labels** (per [44](44-how-to-research-game-dev.md), never blur): `[Canon]`
Neonyne/studio-adopted truth · `[Sourced]` stated by a cited source in §20 ·
`[Proposal]`/`[P]` an Eclipsia rule derived from sources — adopt, then validate ·
`[Verify]` must be checked on device/in build before use · `[Unknown]` explicitly not
known. A proposal quoted later as a fact is a defect. Item names below are working names
for writers (13) to approve or replace; naming an item here does not canonise it.

---

## 0. Decision question and core verdict

**Decision question** `[Proposal framing, per 44 §1]`: In a mobile-only isometric ARPG
with **no conventional gear**, three shard forms, sanctuaries, and an ultimate that
damages Elyra herself, what — if anything — should Elyra carry, so that items serve
story, rest, and expedition decisions without becoming a loot treadmill, a menu-healing
exploit, or a second progression system competing with levels and crystals?

### 0.1 The verdict, counted

`[Proposal]` **Elyra carries almost nothing, on purpose.** The inventory is a *satchel
of named things*, not a warehouse:

| Ch1 budget `[P]` | Count | Rule |
|---|---:|---|
| Item definitions, total | **12–16** | Every one named, authored, quest- or place-tied |
| Usable consumable types | **≤4** | Incl. any healing vessel if adopted (§5) |
| Key + quest item types | **4–6** | Unsellable, undroppable, auto-used at their lock |
| Lore/knowledge unlocks shown as items | **3–5** | Letters, recipe, register page — read, not spent |
| Generic material types | **0 in Ch1** | §8; quest-specific gathered things are quest items |
| Quick-use HUD slots | **1** (2 max, open §19) | One thumb, one decision (§11) |
| Tabs in inventory screen | **3** | Satchel / Key & Quest / Keepsakes & Letters |
| Rarity tiers | **0** | No rarity, no affixes, no item levels (§3.3) |
| Weight / grid-tetris / bag upgrades | **0** | Caps are per-type counts, legible (§4.2) |

Three sentences carry the whole file:

1. **Power never lives in the bag.** `[Canon]` No weapons/armour loot; power = levels +
   crystal progression + form mastery (19 §1, 49 §2). An item that raises DPS
   permanently is gear wearing a false moustache — reject it at review.
2. **Food is story first, system second.** `[Canon]` Elyra learns food/rest; Alba's
   soup/table/recipe and the Second Bowl quest are the motif (13 §4.0 care/restoration).
   Field consumables, if any, must not turn that motif into "eat 14 pies mid-boss."
3. **Healing consumables are an open decision, not a default.** §5 presents five models
   with costs. 48 §5.6 already carries a flask proposal with numbers; that is a
   `[Proposal]` in the balance file, **not canon**, and this file does not canonise it
   by repeating it. Decide once, in one ticket, with 48+19+13 at the table (§19.1).

### 0.2 What "good" looks like, testable

- A returning player opens the satchel and can say what every item is for in one breath
  each. Any item needing a wiki fails.
- No fight is won or lost in a paused menu. Healing, if usable in combat, is a timed,
  interruptible act in the world (§12).
- Nothing in the bag is vendor trash: every item is used, read, given, or deliberately
  kept as a keepsake.
- Death, rest, fast travel and quest refusal can never strand, duplicate, or silently
  delete a quest-critical item (§7, §15).
- The whole Ch1 item set fits one phone screen per tab at ≥56 dp slots (16 §7.4) with no
  search box and no sort menu needed to find the healing item. If search is needed, we
  authored too many items — shrink the set, not the font.

---

## 1. Canon frame — the constraints items must obey

- `[Canon]` **No conventional gear.** No swords/armour drops, no rarity loot treadmill,
  no vendor-trash (19 §1). Shards visibly assemble into Dual Blades / Sword / Scythe;
  never a solid standalone weapon item, never a hilt in the bag (BOUNDARIES §2).
- `[Canon]` **Three forms, 3 skills + ultimate each; ultimate enhances the form, damages
  enemies, and damages Elyra, floor 1 HP.** Any healing item is therefore also an
  ultimate-cost refund mechanism and must be audited as one (48 §5.5).
- `[Canon]` **Sanctuaries** are checkpoint, heal, save boundary and free
  sanctuary-to-sanctuary fast travel (42 §9.4, 19 §6.3). Items must not make sanctuaries
  pointless (infinite field healing) or mandatory after every fight (no field recovery
  at all on long routes) — 48 owns that dial, this file owns the item shapes that turn
  it.
- `[Canon]` **Story beats items must serve, not flatten:** Elyra learns to enjoy food
  and rest; Alba's soup, table and recipe; Second Bowl as care/restoration with visible
  town change (13 §4.0); Maren the travelling healer, who in the epilogue — corrupted
  arm, healing magic gone — learns healing via plants. A generic "+HP potion" with no
  person attached wastes the strongest item fiction the game owns.
- `[Canon]` **Colour law** (30 via 51 §4): white crystal = Elyra/sanctuary only, never
  generic heal/rarity/currency; purple = corruption + Elyra's scarf only, never
  magic/rarity/ Scythe; red = danger/low-HP/lethal cost + heraldic accent, never
  ordinary damage or a health-potion colour by default. Item icons, pickup glows and
  toasts obey it (§11.4).
- `[Canon]` **Corruption never in Briarford plaza;** no item, drop or container may
  imply otherwise (BOUNDARIES §2).
- `[Canon]` Mobile-only Android, landscape, thumbs. Input buffer 200 ms. The action
  cluster is already full — Attack, Dash, Skill×3, Ultimate, form swap, contextual
  Interact (16 §5.3) — so an item button is a real estate decision, not a free addition
  (§11.2).

### 1.1 The four jobs items are allowed to do `[Proposal]`

Every proposed item must name exactly one primary job; an item with no job is cut, an
item with three jobs is split or cut.

| Job | Question it answers | Example shape |
|---|---|---|
| **Expedition** | "Can I push one more room, or turn back?" | Capped healing/cleanse charges |
| **Access** | "What does this open, prove, or permit?" | Key, seal, letter of passage |
| **Care** | "Who fed / taught / trusted Elyra?" | Recipe, shared meal, gift |
| **Memory** | "What does Elyra keep because it mattered?" | Letter, register page, keepsake |

Explicitly **not** jobs: stat stick, build component, currency in disguise, crafting
ingredient for a system Ch1 does not have, completion-percentage filler (13 §5.6: no x/y
totals in Ch1).

---

## 2. Reference games — take / adapt / reject

Per 44 §5.1/§18: ≥3 references incl. failure cases, verdicts for a single-character
story ARPG on a phone. Sources §20; claims below are `[Sourced]` about the reference,
`[Proposal]` for us.

### 2.1 Sekiro — the refillable vessel, one katana, no armour

`[Sourced]` Healing Gourd: charges refill on resting at a Sculptor's Idol; charge count
grows by giving found Gourd Seeds to Emma (1 → max 10); efficacy grows via skills. A
secondary finite consumable (Medicinal Pellet) exists with a small carry cap (3). No
armour/weapon loot; progression is skills, prosthetic tools, prayer beads.

- **Take:** healing as *charges that refill at rest*, so using one is never a permanent
  loss — the anti-hoarding shape (§15.1). Capacity upgrades are authored finds tied to a
  person (Emma), not shop stock.
- **Adapt:** sanctuary = idol; capacity growth, if any, is a story/care beat (Alba,
  Maren), never crystal essence — healing capacity must not compete with form investment
  (19 §2).
- **Reject:** quick-item cycling through a list mid-fight (d-pad shuffle is a controller
  answer; on touch it is a mis-tap generator), and 10 charges of anything in Ch1.

### 2.2 Hades — no gear, many currencies, gifts that return

`[Sourced]` No equipment drops; power is boons (run), Mirror talents (Darkness), weapon
aspects (Titan Blood). Nectar given to a character returns a Keepsake on first gift; one
Keepsake equipped per run. Permanent currencies are uncapped and kept on death; run
currency (Obols) dies with the run.

- **Take:** the *gift loop* — give food/nectar-equivalent to a person, receive a named
  keepsake/memory back. That is Alba/ Maren fiction already; items as relationship, not
  stats (13 §3.7 relationships without a meter).
- **Adapt:** keepsakes as Memory-job items with **no combat stats** in Ch1 (§3.2); if a
  keepsake ever gains an effect, it is a 49/48 decision with opportunity cost, not an
  item designer quietly adding gear.
- **Reject:** eight currencies. 19 §2 already locks three resources (XP, crystal
  essence, coin) `[Proposal in 19]`; inventory must not smuggle in a fourth via
  "materials."

### 2.3 Hollow Knight — healing that competes with offence

`[Sourced]` No gear slots; charms (45) cost notches against a 3 → 11 budget, swapped
only at benches. Focus heals one mask for 33 SOUL — the same pool and price as a spell —
earned by hitting enemies, channelled ~1.14 s, cancelled (and spent) if hit. Benches
heal fully and checkpoint.

- **Take:** healing priced in *time + a competing resource* is a decision inside the
  fight, not a menu errand. Also: build changes only at rest points preserves expedition
  commitment.
- **Adapt:** if Eclipsia adopts pool-healing (§5, model D), the pool must not be
  ultimate charge — ult already costs HP; making heal and ult share a meter double-taxes
  the same fantasy and invites the 1 HP exploit in a new costume (48 §5.5).
- **Reject:** charm-style equippable stat items in Ch1. That is gear by another name and
  duplicates the skill tree's job (49).

### 2.4 Death's Door — healing planted in the world, not carried

`[Sourced]` No potions, no healing spells, no enemy health drops. Life Seeds are planted
in fixed pots; the flower fully heals once, withers, and regrows after death/door trip.
Seeds are finite finds; hoarding them gains nothing once pots are planted. Max health
grows via shrines, separately.

- **Take:** *place-based healing* as a real alternative to carried healing — a tended
  place (table, shrine, garden) that restores Elyra is Second Bowl fiction made
  mechanical.
- **Adapt:** Briarford table / sanctuary-adjacent rest spots as authored heal points
  between sanctuaries (§5, model E), visible in the world, no inventory entry at all.
- **Reject:** full-heal-or-nothing granularity for a game with an HP-cost ultimate;
  Eclipsia needs partial recovery math (48), and pots cannot be tuned per-encounter as
  finely.

### 2.5 Hyper Light Drifter — tiny carry cap, full heal, real risk

`[Sourced]` Med Kits fully heal over ~1 s; carry 3 by default, 5 after two purchased
upgrades; using one under attack can waste it. Gearbits (4 bits = 1 unit) buy
abilities/capacity. Health maximum itself never grows — only carry capacity does.

- **Take:** small integer caps the player can hold in their head ("3 kits") beat
  stack-of-99 abstraction; capacity as the upgrade axis instead of potency tiers.
- **Adapt:** cap growth as care beats (§2.1), potency fixed by 48 so a kit means the
  same thing all chapter.
- **Reject:** full heal per kit (erases ultimate-cost math), and destroying a pickup
  gathered at cap — refusal must leave the item in the world (§9.3), never silently eat
  it.

### 2.6 Failure cases — CrossCode, Breath of the Wild, Genshin

`[Sourced]` CrossCode: 62 consumables, five sandwich tiers, equipment in four slots,
99-per-type stacks, trader sets — a fine game whose inventory is a second job. Breath of
the Wild: food eaten from a paused menu, hearty meals full-heal; players and critics
note pause-healing trivialises fights and breaks flow. Genshin (mobile): food healing
gated by a Fullness gauge and cooldowns, plus the NRE gadget — a quick-use slot —
because opening the bag mid-fight on a phone is miserable.

- **Take (from the failures):** Genshin's admission is the lesson — if healing needs a
  gadget to be usable, design the quick slot first (§11.2) and cap total healing
  throughput (fullness/cooldown/charges are all the same dial, 48 owns it).
- **Reject:** tiered duplicates (Sandwich / Hi- / Chef / Mega- / Cross-), buff-food
  matrices, cooking-as-spreadsheet, paused menu eating, and any stack cap above single
  digits for anything usable in combat. Item bloat is a production tax: each def costs
  icon, text, balance, test (§16.2).

### 2.7 Synthesis `[Proposal]`

The references converge: **light-inventory ARPGs heal by charges, pools, or places — not
by stacks of potions**; they grow *capacity/access*, not item tiers; and their memorable
items are tied to people. Eclipsia's fiction (soup, table, healer, sanctuary) points the
same way. The open question is only which healing shape (§5), not whether to have a bag
of 40.

---
## 3. Item taxonomy — a closed enum

`[Proposal]` Item `kind` is a closed enum in data (56 §1 closed by default). Adding a
kind is a Playbook change, not a content decision. There is **no `equipment` kind** —
the validator rejects it by construction (56 §7.2 canon-lock validators).

### 3.1 The six kinds

| Kind | Carried? | Stacks? | Spent? | Job (§1.1) |
|---|---|---|---|---|
| `consumable` | Yes, capped | Yes, small cap | On use | Expedition |
| `key_item` | Yes, unique | No (count 1) | At its lock, or kept | Access |
| `quest_item` | Yes, quest-bound | Only if quest counts | On turn-in/stage | Access/Care |
| `lore_item` | Yes, unique | No | Never | Memory |
| `keepsake` | Yes, unique | No | Never (given back only by story) | Memory/Care |
| `knowledge` | Not an object | No | Never | Care/Access |

- **Consumable:** usable from quick slot or satchel; effect is a closed `effect_kind`
  enum (§13.2), never free-form script. Food, draught, cleanse — one shape, different
  fiction.
- **Key item:** opens/proves/permits exactly one authored thing (door, seal, passage,
  sanctuary rite). Auto-used on interact with its lock; never manually "used" from the
  bag (§7.2).
- **Quest item:** exists inside one quest's state machine (13 §4.5). May be countable
  (ingredients for a meal, letters to deliver) only when count is the point (13 §4.4).
- **Lore item:** letter, register page, broken banner clasp. Reading it may unlock a
  codex entry (13 §5.6); the object stays as the physical receipt. Never the only copy
  of critical instructions (42 §9.5 examine rule).
- **Keepsake:** given by a person, kept. No stats in Ch1 (§2.2). Its detail pane is a
  memory: who, where, one line.
- **Knowledge:** recipe, plant lore, a name Elyra can now say. Shown in Keepsakes &
  Letters tab as a learned thing, not a stackable object. Alba's recipe lives here, not
  as 40 ingredient items (§6.3).

**Not items, ever:** XP, crystal essence, coin (wallet, 19 §2 — shown in inventory
header, never as grid objects); shard forms and skills (49); sanctuary attunements
(19/46); map markers; difficulty assists (49 §7.4). If it has a balance curve, it is a
resource; if it has a name and a giver, it may be an item.

### 3.2 Sub-rules per kind `[Proposal]`

- Consumables are the **only** kind usable in combat, and only via quick slot (§11.2).
  Everything else is pause/world use.
- Key/quest/lore/keepsake: unsellable, undroppable, undeletable,
  unstackable-with-duplicates. A second grant of a unique is a data bug the grant API
  refuses loudly (§13.3), not a stack of 2.
- Knowledge is granted once, by scene/quest flag; re-grant is a no-op with a journal
  line, never a duplicate entry.
- No kind may carry permanent stat modifiers in Ch1. Temporary buffs only via
  consumable, one active food buff at a time (§6.4).

### 3.3 Banned item concepts `[Proposal, canon-derived]`

Rarity tiers and coloured borders-as-rarity (51 §3.2: frame pattern + label if ever
needed — Ch1 needs neither); item levels; affixes/random rolls; set bonuses;
durability/repair; ammunition for shard forms; lockpicks-as-consumable tax on
exploration; resurrection items (death → sanctuary is canon, a revive item would argue
with it); fast-travel consumables (travel is free, 19 §6.3); XP/essence potions (buying
pacing); "mystery" items whose use is unknown (hoarding fuel, §15.1).

---

## 4. What Elyra carries — Ch1 counted proposal

### 4.1 The Ch1 satchel `[Proposal — names are working names]`

Counts assume healing model B or C from §5; model A/E delete rows 1–2 and the satchel
gets smaller, which is fine.

| # | Working name | Kind | Source | Sink / fate |
|---|---|---|---|---|
| 1 | Alba's flask / field draught | consumable | Alba, Ch1 early | Charges refill at sanctuary/table (§5) |
| 2 | Traveller's ration (bread, dried fruit) | consumable | Shop, gifts, containers | Eaten; small heal or buff (§6.4) |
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
16. Every row must pass: named giver or place, one-sentence purpose, authored source
**and** sink, icon distinct at 32 dp (51 §5.2), and a reason it is not a flag, a wallet
number, or a line of dialogue instead.

### 4.2 Caps `[Proposal]`

- Per-type carry cap on consumables, single digits, shown as `3 / 5` in detail pane. Cap
  is the balance knob (48 sets values); the *shape* — small, legible, upgradeable only
  by authored care beats — is owned here.
- No total-bag cap in Ch1: with ≤4 consumable types and unique everything else, a total
  cap only creates refusal friction. Revisit if consumable types ever exceed 6 (§19).
- Quest-item count cap = quest's required count + small slack authored per quest;
  gathering beyond it is refused in fiction ("Enough. More would spoil.") not by grey UI
  (§9.3).
- Wallet caps, if any, are 19's; inventory only displays them.

### 4.3 What Elyra pointedly does not carry

No bedroll/camp kit (rest is sanctuary/table, §6.2), no rope/ torch/tool belt (access is
form/quest-gated, 13 §4.7 diegetic gating), no crafting bench materials (§8), no second
currency in item form, no "junk" category. If a designer wants Elyra to carry a tool, it
is a key item with one lock or it is cut.

---

## 5. Healing model — the open decision

**This section decides nothing.** `[Unknown]` Whether Eclipsia has a healing consumable
at all is open (§19.1). 48 §5.6 proposes flask charges with numbers; 19 §5.2 proposes
coin- bought heal draughts; neither is canon. The five models below are the option
space; pick one primary, optionally one secondary, in a single recorded decision (44 §17
ADR) with 48 (numbers), 19 (economy), 13 (fiction), 16 (thumb) present.

### 5.1 The five models

| Model | Shape | Hoarding | Ult-cost interaction | Fiction fit |
|---|---|---|---|---|
| **A. Sanctuary only** | No field heal; rest/death refills HP | None | Ult cost is real until rest; harsh on long routes | Rest matters most; food purely story |
| **B. Refillable vessel** | Charges, refill at sanctuary/table; capacity grows by care beats | Low — refillable = spendable (§2.1) | Flask tax risk: ult → drink → repeat; needs 48 audit | Alba's flask; Maren refills |
| **C. Finite consumables** | Bought/found food & draughts, capped stacks | High unless cheap+plentiful+legible (§15.1) | Coin converts to ult refunds; 19 must price it | Market/food economy; ration fiction |
| **D. Shared pool** | Heal spends combat-earned pool (Hollow Knight shape) | None | Must not share ult meter (§2.3); new meter = HUD cost | Shards mend Elyra; least food fiction |
| **E. Placed rest** | Authored heal points: tables, gardens, shrines (Death's Door shape) | None | Route design prices ult use between points | Second Bowl table as mechanic |

### 5.2 Evaluation criteria `[Proposal]`

Judge each model, in prototype, on: (1) route length between sanctuaries in Briarford
Ch1 as actually built — model A is only fair if routes are short; (2) boss attempt loop
— time from death to re-engaging at full resources; (3) ultimate cadence distortion —
does healing make ult spammable or unusable (48 §5.5 value-per-HP-paid table); (4) thumb
cost — one quick slot vs menu; (5) fiction — does the model make Elyra *more* a person
who eats and rests, or a flask with legs; (6) production — animation, VFX, icon,
tutorial, balance rows.

### 5.3 Interaction rules whichever model wins `[Proposal]`

- Healing never refunds ultimate charge, never triggers "on heal" combat bonuses unless
  49 designs one explicitly.
- Healing cannot exceed max HP; overheal is wasted and the UI says so before use (`Full`
  state, §11.3) — no silent waste.
- If B/C: use is timed and interruptible in combat (§12); never instant, never from
  paused menu in combat (§15.2).
- If B: refill points are sanctuary + Alba's table (fiction: someone fills it). Refill
  is free; coin never gates baseline healing or poor players spiral (19 anti-grind
  contract).
- If C: baseline healing must be cheap and everywhere (19 owns price); rare/expensive
  healing tiers are banned (§3.3) — they are hoarding fuel with a price tag.
- Death refills to the same state as rest (no death tax on charges; 19 §6.3 death keeps
  resources). Dying to refill must never beat resting: rest is closer or equal, always.
- Level-up heal interaction is 19 §8's proposal; item healing must be audited together
  with it, not separately (48 §6.3 degenerate-loop audit, item rows added §15.5).

### 5.4 Prototype plan before deciding `[Proposal, NOT RUN]`

Build the cheapest testable slice of B and E (vessel charges + one placed table heal),
plus A as the control (charges = 0). Same Briarford route, same encounters. Measure:
deaths, sanctuary returns per route, ult casts per encounter, HP at route end, time in
menus. 48 interprets; this file does not pre-judge. Until then, **no item, icon, shop
stock, or quest reward may assume a healing consumable exists.**

---

## 6. Food, rest, and the table — fiction into system

### 6.1 Two kinds of eating `[Proposal]`

| | Seated meal | Field ration |
|---|---|---|
| Where | Alba's table, inn, sanctuary rest scene | Anywhere, quick slot |
| Fiction | Elyra learns food/rest; people, talk, time passes | Survival; brief, unglamorous |
| Effect | Full heal + rested state (19 §7.5 proposal) + scene | Small heal *or* one buff (48) |
| Cost | Time/quest state; sometimes coin (19) | One capped consumable |
| Combat | Never | Timed, interruptible (§12) |

Conflating them is the BOTW failure (§2.6): if the field ration is just a portable
seated meal, the table means nothing. Keep seated meals strictly better and strictly
place-bound; keep rations modest, capped, and honest.

### 6.2 Rest without items

`[Canon]` Sanctuary rest heals and saves (42 §9.4). `[Proposal]` No hunger/thirst/sleep
meters, ever — Elyra learning to enjoy rest is an arc, not a survival timer. Rested
bonus, if adopted, is 19 §7.5's session-based proposal; inventory's only role is showing
the state and its remaining time in the detail pane.

### 6.3 Recipes are knowledge, not ingredient piles `[Proposal]`

- Alba's recipe: learned once (`knowledge`), thereafter the table meal is available at
  Alba's table / sanctuary rest. No per-meal ingredient tax in Ch1; Second Bowl
  gathering is quest items for *that* meal, consumed by the scene (§4.1 #7).
- Maren's plant notes: knowledge that foreshadows epilogue plant healing. In Ch1 they
  justify the cleanse consumable's fiction and one examine/gather beat — they do **not**
  unlock a crafting system. Writers (13) own when plant healing becomes mechanical;
  inventory must not pre-empt the epilogue.
- A full cooking/crafting system is **rejected for Ch1**: ingredient taxonomy, recipe
  UI, buff matrix and economy sink all at once, for a chapter whose food beat is one
  bowl of soup shared at a table. Revisit post-Ch1 only with a named design need (§19).

### 6.4 Buff food rules `[Proposal, numbers 48]`

One active food buff; eating another replaces (UI warns with both names). Buffs are
expedition preparation (eat before the ford), not combat rotation: duration in minutes,
effect legible in one line, no stacking with same-bucket skill effects beyond 48 §7.4
buckets. No buff is required to pass a gate; a fight tuned assuming buff food is a
tuning defect.

---

## 7. Key, quest, and lore item lifecycle

### 7.1 Lifecycle states `[Proposal]`

```text
ungranted -> carried -> (spent_at_lock | turned_in |
            transformed_to_lore | kept_as_receipt)
```

Every key/quest item declares its terminal state in data. "Kept as receipt" is
deliberate: the gate key Elyra keeps after Briarford is memory; the seal token
surrendered at the rite is spent. Ambiguous fate = authoring defect (§17).

### 7.2 Use is contextual, never menu-driven `[Proposal]`

Walking to the lock with the key shows the Interact prompt (42 owns prompt); pressing it
consumes/presents the item in the world with a line of fiction. The inventory detail
pane for a key item shows *where it belongs* in Elyra's voice ("Briarford gate. Alba
said the lock sticks.") — a hint surface, not a Use button. Manual use-from-bag is
banned: it creates "which item on which door" pixel-hunting.

### 7.3 Soft-lock armour (with 13 §4.5, 42 §11)

- Quest items unsellable/undroppable or re-issuable; never a single-copy consumable
  gating main progress (13 §4.5.6).
- Death keeps carried quest items (13 §4.5.4); fast travel keeps them; refusal/abandon
  keeps progress (13 §4.5.2–3).
- Pre-completion: gathering the item before the quest stage credits the stage with an
  acknowledging line (13 §4.5.1); the grant API must therefore accept items before the
  quest is active, and quest evaluation reads inventory state, not only grant events (13
  §4.5 state-from-world rule).
- Fallback recipient/route for every turn-in (13 §4.5.5); inventory shows the fallback
  in the detail hint once known.
- Item loss by story (stolen, broken, given away) is a quest state transition with
  journal entry, never silent removal.

### 7.4 Lore items and codex

Reading a lore item opens its text card (42 §9.5 examine) and may unlock a codex entry
(13 §5.6: biased in-world author, no wiki voice, nothing load-bearing only in optional
text). Item text template is 13 §5.6's: concrete name → one line function → 1–2
sentences naming a person/place → optional hint; mechanics in a separate field, rendered
separately.

---

## 8. Crystals, materials, and crafting — mostly "no"

- `[Canon/19]` Crystal progression is a resource (essence), spent on
  forms/tree/attunements. Exploration shard clusters grant essence **directly to
  wallet** on pickup (42 magnet, toast `+N essence`); they are never inventory stacks
  the player must "use" to convert. Conversion steps are friction with no decision
  inside them.
- `[Proposal]` **No generic materials in Ch1.** No herb/ore/ cloth taxonomy, no
  gathering-node economy, no crafting. Reasons: no gear to craft, no cooking system
  (§6.3), coin sink already exists (19), and every material type is a promise of a
  future use that Ch1 cannot keep — the classic dead-item / hoarding trap (§15.4).
  Gathering fiction is served by named quest items (Second Bowl ingredients).
- If a later chapter adopts materials, entry conditions: a named sink shipping in the
  same chapter, ≤3 types, caps, a person who wants them (Maren's plants are the obvious
  fiction), and 19 re-running source/sink. Until then, "material" in a ticket is a
  review flag.
- Enemy drops: coin, essence (elites/bosses, authored), consumable refill only if model
  C and 48 caps it per encounter (48 §5.6: no infinite sustain). No random loot tables
  with rarity; drops are authored per encounter family with bounded variance (48 §6.2
  reward cadence).

---

## 9. Pickup, loot, and grant rules (42 delivers, 71 receives)

42 §9.3 owns proximity, prompt, magnet and presentation. This section owns what happens
to inventory state on grant.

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

Grant is a transaction: check cap/unique/quest-state → apply → toast/journal. Partial
grants are banned (container with 3 items where 1 is capped: refuse whole container with
reason, or author contents that cannot cap — pick per container in data, default
refuse-whole). Grant is idempotent by source id (42 §9.3 duplicate guard): re-firing a
pickup, container or quest reward never duplicates a unique or double-pays a stack.

### 9.3 Full-cap refusal `[Proposal]`

At cap, press pickups stay in the world with a reason toast ("Flask full", "Satchel full
of rations"); auto/magnet items that cannot be taken **do not magnetise** — they remain
as press pickups. Nothing is destroyed, converted to coin, or auto-consumed on pickup
(reject Hyper Light behaviour, §2.5). Overflow-to-coin is banned generally: it teaches
players to farm pickups as currency and breaks 19's source accounting.

### 9.4 Persistence `[Proposal, save format 20]`

Taken-ids in save delta (42 §9.3); respawn authored per pickup: world uniques once,
container contents once, gathering quest items per quest state, enemy drops
session-only. State per class whether a pickup taken since last sanctuary survives
death, and make toast/journal agree (42 §9.3) — default: uniques and quest items survive
death, consumable stack gains since last rest survive too (death is not an inventory
tax, 19 §6.3), enemy-drop coin follows 19.

## 10. Stacking, sorting, selling, dropping

- **Stacking `[P]`:** identical consumables stack to cap; no partial-stack splitting, no
  stack merging UI. Charges (model B) are one item with `charges/max_charges`, not N
  flasks.
- **Sorting `[P]`:** fixed authored order — quick-slot item first, then consumables by
  job (heal, cleanse, buff), then newest. No sort menu, no manual drag-arrange, no
  search in Ch1; needing them means the set is too big (§0.2). New-item pip clears on
  viewing the item, not on opening the tab (16 §7.2 badge rule, applied to items).
- **Selling `[P, prices 19]`:** only surplus consumables may be sold, at a loss vs buy
  price (no converter arbitrage, 48 §6.3.5); key/quest/lore/keepsake/knowledge
  unsellable. Vendor buyback of a just-sold consumable at sell price, same visit only —
  misclick armour, not a bank. If model B (refillable) wins, selling may be cut entirely
  in Ch1: nothing else is sellable, and a sell UI for rations alone is scope without a
  decision inside it (§19).
- **Dropping/discarding `[P]`:** banned in Ch1. No drop, no destroy, no "make room" —
  caps are per-type, uniques are few, and dropped-item world state is pure soft-lock
  surface. The only exits from the bag are use, turn-in, lock-spend, story loss, and (if
  kept) selling surplus consumables.
- **Gifting `[P]`:** giving is a scene/quest act (Second Bowl, Hades loop §2.2), never a
  freeform "give any item to any NPC" verb. Giftable items are flagged per quest in
  data.

## 11. Mobile inventory UI (16 owns layout, 51 owns icons)

### 11.1 Screen shape `[Proposal within 16 §7]`

Pause → Inventory, ≤3 taps from pause, Android Back = one level up (16 §7.1). Three
labelled tabs (icon + text, never icon-only): **Satchel** (consumables) / **Key &
Quest** / **Keepsakes & Letters** (lore, keepsake, knowledge). Header: coin + crystal
essence (wallet display only, §3.1). Grid of ≥56 dp slots with count badges (16 §7.4);
tap selects, detail pane (right in landscape) shows name, one-line function, fiction
lines (13 §5.6 template), cap/charges, source hint ("Alba refills this"), and the one
legal action if any (Use / Read / Assign to quick slot). No drag-only actions;
tap-to-select, tap-to-act (16 §7.4, `[Sourced]` touch pattern §20). Empty tab = one
sentence in Elyra's voice + where the first such thing comes from, never a blank grid.

### 11.2 Quick slot — the one-thumb decision `[Proposal]`

16 §5.3 warns the combat cluster is full and potion-like things go to top-edge or pause.
That is right for menus and wrong for mid-fight healing: Genshin needed the NRE gadget
precisely because bag-diving on a phone fails (§2.6). So: **one** quick-use button,
fixed home at the right thumb arc edge, ≥56 dp, showing icon + charges/count, assigned
in the satchel (default: healing item if model B/C). It never cycles, never opens a
radial in Ch1, and is absent (not greyed) if model A/E wins — no dead button. A second
slot (cleanse/buff) is open (§19): cost is cluster crowding and mis-taps against
Dash/Ultimate; prototype must prove thumb separation on device `[Verify]`, makers do not
self-QC this (58).

### 11.3 States and feedback `[Proposal]`

Every slot/button: ready, pressed, selected, full, empty, unusable-with-reason (`Full
HP`, `No charges — rest or see Alba`, `Not in combat` for seated/quest use), new pip.
Reason is text in the detail pane, never colour alone (51 §8 state language).
Use-from-satchel outside combat: one tap on Use, no confirm (reversible-by-refill or
cheap); confirm only for selling and for replacing an active buff (§6.4). Toasts
aggregate and cap at queue 2 (42 §9.3/16).

### 11.4 Icons and colour `[Canon law, craft 51]`

Literal object first, one variant cue second; consumable containers differ by shape
(flask/bundle/wrap/vial), not liquid colour alone (51 §3.2). No white-crystal heal icon
(white = Elyra/sanctuary), no purple tonic, no red potion (red = danger/cost);
heal/restore mark is bowl/arch/returning shard family (51 §3.1). Every icon passes 32 dp
recognition and greyscale tests (51 §11) before the item is final.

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

- Movement during use, cancel windows and lockouts are 48/25 numbers; this file requires
  only: use is *visible* (Elyra drinks/eats, shards lower), *interruptible*, and *priced
  in time* so it competes with attacking/dashing (§2.3 lesson).
- One consumable use at a time; buff + heal cannot queue. Shared use-cooldown
  (fullness-equivalent, §2.6) only if 48's throughput audit demands it — charges/caps
  first.
- Cleanse (`bitterleaf`) removes corruption status; it never heals HP as well. One item,
  one verb; combo items are how a 4-item satchel becomes a mandatory item.
- Paused-menu use in combat is banned for consumables (§15.2). Opening pause mid-fight
  to *look* is safe (16 §7.1 pause truly pauses); eating there is not offered.

## 13. Data model, IDs, validation (56 owns machinery)

### 13.1 Definitions `[Proposal]`

One authored source per field (56 §0): item defs are JSON or `.tres` per 56 §3.1 matrix
row "Item/reward definitions — no equipment type exists". Ch1 count (≤16) is far below
bulk threshold; no CSV. Fields:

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

`heal_charges`, `heal_flat`, `cleanse_status`, `buff_timed`, `none`. A new effect kind
needs 48 numbers + 49 interaction check + validator row in the same ticket. Effects
reference balance rows by id; item data never hard-codes heal amounts (48 §8 one source
of truth for numbers).

### 13.3 Grant/consume API `[Proposal]`

Single authoritative path (49 §13 pattern): `grant(item_id, count, source_id) -> ok |
refusal_reason`, `consume(...)`, `spend_at_lock(...)`. All paths in §9.1 call it; no
system mutates InventoryState directly. Refusals are named (`at_cap`, `already_owned`,
`quest_not_active_ok` is *not* a refusal, §7.3) and UI renders the reason. Every
mutation logs item_id, delta, source_id for telemetry/QC (23 schema).

### 13.4 Validators `[Proposal encoding, 56 §7]`

Fail build on: unknown kind/effect; `equipment` anything; consumable without cap; unique
with cap >1; key/quest item sellable or droppable; item with no source or no
sink/terminal state; icon_id missing or colour-law tag violation (white/ purple/red
misuse §11.4); quest item referenced by no quest; shop stock referencing
unsellable/unique item; healing item existing while healing model decision (§19.1) is
unrecorded — the decision record id is a required field on heal items. Known-bad
fixtures per rule (56 §6.2); validator never proven to fail is assumed broken. All **NOT
RUN** until built.

## 14. Economy boundary (19 owns curves and prices)

This file supplies item *shapes*; 19 §5 supplies faucets, sinks, ratios and prices, and
re-runs its chapter budget when items change. Boundary rules `[P]`: coin buys
convenience and care (rations, seated meals, services), never baseline survival, never
crystal essence, never XP (19 §2 no conversion); essence never buys consumables (scarce
identity currency must not become potion money); vendor stock is authored per vendor
with caps mirroring carry caps — infinite stock + small carry cap is fine, infinite
stock + big stack is a hoard with a shop attached. Quest rewards pay items by 13 §4.6
kinds (access/knowledge/relationship/world-change first); a consumable stack as a
quest's primary reward reads as filler and needs writer sign-off. Reward preview shows
kind honestly before accept (13 §4.6).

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

**In:** taxonomy + grant API + satchel UI (3 tabs) + quick slot (if B/C) + ≤16 item defs
+ validators §13.4 + Second Bowl quest items + Alba recipe knowledge. **Out:** crafting,
cooking system, materials, shops beyond one Briarford vendor (19 decides), gifting verb,
keepsake effects, second quick slot (pending §19), bag upgrades, item comparison UI
(nothing to compare — that is the point). Cut order if scope bites: buff tonic first,
reserve quest items second, cleanse third (only if corruption status itself slips);
never cut key/quest armour (§7.3) or validators to save time.

### 16.2 Cost per item `[Proposal]`

An item is content: design line, icon (51 pipeline), name + function + fiction text
(13), world prop/pickup presentation if placed (42), use animation/VFX/audio if
consumable, balance row if effect-bearing (48), source placement, sink wiring, validator
fixture, QC pass. Consumable ≈ 3× lore item cost. Budget the 12–16 accordingly; "just
add a potion" is a multi-role ticket, not a data row.

## 17. QC gates and checklists — all NOT RUN

Makers never self-QC (58). Honest PASS / FAIL / NOT RUN / BLOCKED per gate; no gate
below has run.

| Gate | Bar `[P]` | Status |
|---|---|---|
| G1 Taxonomy/validator | §13.4 rules fail known-bad fixtures, pass Ch1 set | NOT RUN |
| G2 Soft-lock matrix | 42 §11 rows for items: sell/drop/death/refusal/pre-completion/full-cap | NOT RUN |
| G3 Healing prototype | §5.4 A/B/E route test, 48 interprets, ADR recorded | NOT RUN |
| G4 Thumb test | Quick slot vs Dash/Ult mis-tap rate on device, landscape | NOT RUN |
| G5 Satchel glance test | New player names each item's job after one open | NOT RUN |
| G6 Hoarding audit | Playtest end-of-chapter stacks/charges vs §15.1 | NOT RUN |
| G7 Icon recognition | 51 §11 protocols at 32 dp + greyscale + colour law | NOT RUN |
| G8 Economy re-run | 19 chapter budget with final item sources/sinks | NOT RUN |
| G9 Save/load | Grant/consume/death/rest/fast-travel state integrity | NOT RUN |

**Per-item checklist** (ticket items): one primary job (§1.1) · kind + terminal state ·
named source and sink · cap/charges (48) · icon + colour law · text template (13 §5.6) ·
refusal behaviour at cap · death/refusal/pre-completion behaviour · telemetry event ·
validator fixture if new shape. **Per-chapter:** count vs budget, dead-item audit,
hoarding audit, 19 budget re-run, decision records still true.

## 18. Anti-patterns — instant review flags

Equipment kind or stat-bearing keepsake in Ch1 · rarity colours · stack cap >9 on a
combat consumable · tiered duplicate foods · paused-menu eating · quick-item cycling ·
drop/destroy UI · overflow-to-coin · material with no sink · recipe requiring ingredient
farming in Ch1 · hunger meter · revive item · essence-priced consumables · quest reward
= potion stack · item text that is only numbers · white/purple/ red misuse in icon or
pickup glow · "mystery item" · shop selling the healing baseline at a price poor players
feel · any monetization-shaped item (paid pack, premium currency, energy refill) —
excluded, full stop.

## 19. Open decisions (studio/Neonyne, not assumed)

1. **Healing consumable: yes/no, and which model (§5)?** Options A–E; needs 48+19+13+16,
   prototype G3, ADR. Blocks: consumable rows 1–2, quick slot, shop stock.
2. **Second quick slot** (cleanse/buff) vs cluster crowding (16 §5.3). Needs device
   thumb test G4.
3. **Buff food in Ch1** at all, or seated-meal buff only (§6.4)?
4. **Selling** kept (surplus consumables) or cut with model B (§10)?
5. **Keepsake effects** ever, or memory-only forever (§2.2)? If ever: 49/48 own the
   effect, this file owns the object.
6. **Materials/crafting** post-Ch1 entry conditions (§8) — Maren plant fiction is the
   candidate, epilogue timing is 13's.
7. **Carry-cap growth** cadence: care beats only, or also sanctuary attunement (19 §5.2
   sink list)? Pick one owner.
8. **Cleanse status**: does Ch1 corruption apply a cleansable status at all (07/48), or
   is bitterleaf cut with it (§16.1)?

## 20. Sources (accessed 2026-12-27, own-wording synthesis)

Reference-game and design sources; internal Playbooks cited inline by number. URLs
verbatim as returned by search.

- Sekiro Healing Gourd — charges, idol refill, Emma seed upgrades:
  https://sekiroshadowsdietwice.wiki.fextralife.com/Healing_Gourd
- Sekiro Gourd Seed — capacity growth, offering-box fallback:
  https://sekiroshadowsdietwice.wiki.fextralife.com/Gourd_Seed
- Hades resources — currencies, nectar→keepsake, kept on death:
  https://gamesavelab.com/hades/guides/resources/
- Hollow Knight SOUL economy — heal/spell shared pool, Focus:
  https://teemo.dev/game-design/hollow-knight/systems/soul-economy-attack-feeds/
- Death's Door seed pots — placed healing, no potions:
  https://kotaku.com/13-things-i-wish-someone-told-me-before-i-started-death-1848117572
- Hyper Light Drifter Med Kits — carry 3→5, full heal, waste:
  https://hyperlightdrifter.fandom.com/wiki/Med_Kits
- CrossCode items — 62 consumables, equipment, 99 stacks:
  https://crosscode.fandom.com/wiki/Items
- Genshin food — Fullness gauge, cooldowns, inventory tab:
  https://genshin-impact.fandom.com/wiki/Food
- Genshin NRE gadget — quick-use slot vs bag-diving:
  https://progameguides.com/genshin-impact/how-to-eat-food-without-opening-the-inventory-in-genshin-impact/
- Item hoarding as rational response to finite/opaque value:
  https://blog.seattlebubbles.com/schrodingers-commodity-why-i-beat-games-without-using-potions/
- Inventory UI patterns — grid/list, tap-to-select on touch:
  https://abratabia.com/game-ui-design/inventory-ui.php
- Dark Souls Estus — refillable charges at rest (background):
  https://darksouls.wiki.fextralife.com/Estus_Flask
