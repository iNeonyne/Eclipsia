# 78 — Cooking, Food & Rest (Elyra learns to enjoy eating)

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: Cooking/food/rest: sanctuary-only cooking, meal buffs, recipes, rest loop. 71 owns items/draught cap, 19 prices, 72 phases, 20 save. Precedence/tool status: BOUNDARIES.
> Gates: NOT RUN until run; owner = this file; unblock = named evidence in body.

**78 resolution (71 vs 78):** Cooking + materials **EXIST in Ch1, sanctuary-only** — cook only at sanctuary hearth (Second Bowl table scenes are story/shared-meal beats; mechanical cooking/restock at sanctuary). Healing = **sanctuary + limited draughts** (71 owns draught item/cap); meals never gate main-path healing. No field cooking, no hunger punishment.

## 0. Verdict

Food is not a stat system first; it is Elyra's arc made playable
[Canon: Alba's soup/table/recipe, Elyra learns to enjoy food/rest,
food/rest parity in the payoff ledger]. Mechanics serve that:
**cook/share a meal → small, warm, temporary benefit + a moment of
rest** — never a mandatory pre-boss buff checklist, never hunger
punishment, never a crafting grind. If a player never cooks, the
game is fully completable; if they cook often, Elyra visibly changes.

## 1. The loop

Gather/buy ingredients (71 items, 82 vendors) → cook at sanctuary hearth
(sanctuary hearth; Second Bowl/inn/home are story/shared-meal scenes) → eat alone or share
(companion/NPC scene, 13/55) → meal buff + rest benefits → recipe
journal fills (13 codex rules: witnessed only).

- Cooking is a **place verb**, not a menu anywhere: hearths are
  authored interactables (42), placed where rest makes sense (06).
  Cooking only at sanctuary hearth, never field/mid-combat.
- One action, no minigame by default: pick recipe → short animation
  beat → meal. Optional timing flourish only if it never fails the
  dish. Burned-food failure states are comedy for NPCs, not Elyra
  punishment.
- Sharing beats solo: same buff, plus relationship memory bit (31:
  met/helped/witnessed — shared-meal is a witnessed-class memory)
  and bark/scene variation. The table is the reward.

## 2. Meal buffs (small, warm, bounded)

[Proposal] One active meal buff at a time; eating again replaces it.
Duration = until next sanctuary rest or [Proposal 20 min] real play,
whichever first; never ticks down during dialogue/cutscene (55) or
while app backgrounded.

| Meal class | Example effect | Cap logic |
|---|---|---|
| Hearty | +max HP small % | 48 owns number; never required for boss math |
| Sharp | shard-charge / cooldown small gain | 76 resource class, one source |
| Steady | poise/stagger resist small | 76; never immunity |
| Warm | corruption buildup slower | 73; never plaza-style immunity |
| Restful | sanctuary rest also clears a status | convenience, not power |

- Buffs are **horizontal comfort**, sized so 48 balance assumes
  *no meal* — a meal is margin, not entry ticket (34 difficulty).
- No stacking meals, no ingredient-quality tiers, no rare-drop
  ingredients. Ingredient count per recipe ≤3, all buyable or
  gatherable in-region (19/21), no farming respawn timers.
- Meal buff icon + remaining state in HUD glance tier (16/51);
  expiry is quiet (small toast), never mid-boss surprise: buff
  cannot expire during boss phase, extends to phase end [Proposal].

## 3. Recipes as collection & story

- Recipes learned by: being cooked for (Alba), helping a cook
  (side quest, 13), finding a kitchen note (32/80 secret), Maren's
  plant knowledge stages [Canon payoff ledger]. Never bought as
  generic shop stock, never random drops.
- Recipe journal: dish, who taught it, one-line memory, ingredients.
  Completion % shown per region, no global % pressure, no reward
  locked behind 100% (80 discovery law).
- Regional dishes express culture (59): West battlefield-hearty,
  South beastfolk spiced, East dwarf/dragon preserved, North elf
  delicate, Center mixed/artificial — ingredient nouns match region
  dressing (32) and vendor stock (82).
- Elyra's reaction lines evolve by chapter (63 arc): early = fuel
  language, later = taste/preference, finale/epilogue = she cooks
  for others. Writers own lines (64); system exposes
  `meals_shared`, `recipes_learned`, `first_favourite` flags (66).

## 4. Rest system

- Rest points: sanctuary [Canon respawn/fast travel], inn bed (82
  service), home/Second Bowl table, campfire where authored.
- Rest does: heal (sanctuary full heal; draughts per 71),
  clear statuses (76), advance phase only if 72 option B adopted
  (rest→dawn), respawn regular enemies per 61/20 rules, save point
  behaviour per 20. Rest never respawns bosses/quest actors.
- Rest is safe: no ambush-at-rest in Chapter 1; later chapters only
  authored, telegraphed story beats (55), never random.
- Death → last sanctuary [Canon]; meal buff cleared on death,
  ingredients never lost. No corpse-run, no food-as-currency loss.

## 5. Ingredients & economy guardrails

- Ingredients are 71 items with `food` tag; stack, no weight/rot/
  spoilage timers. Selling ingredients back is allowed at loss (19).
- No hunger meter, no starvation, no cooking skill level, no
  recipe failure chance. Scarcity comes from story (siege, winter
  chapter), authored — not from grind (19 anti-grind).
- Gather nodes (herbs, orchard) respawn on rest/phase, are
  interactables (42/45 dressing), and never gate main-path healing.

## 6. Data & production

RecipeDef (56): `id, name, region, ingredients[], buff_class,
learn_source, teacher_npc, journal_text_id, scene_id?`. Validator:
ingredient exists, learn source reachable (66), buff class in closed
set, no recipe requires an item from a later chapter for Ch1 hearths.
Chapter 1 scope [Proposal]: 6–8 recipes, 2 hearths (Second Bowl +
sanctuary camp), Alba soup as teach beat (33), 1 shared-meal scene.

## 7. Anti-patterns

Hunger punishment · buff checklist before every boss · 40-ingredient
recipes · cooking minigame that can fail · meal buffs in balance
assumptions · recipe RNG drops · rot timers · eating animation
unskippable after first time · food as monetization-adjacent energy.

## 8. Gates (all NOT RUN)

- FD1 Ch1 completable with zero cooking; boss math assumes no meal.
- FD2 one-buff rule, expiry rules, boss-phase extension tested.
- FD3 recipe learn sources reachable in order (66 validator).
- FD4 shared-meal scene + memory bit + journal entry end-to-end.
- FD5 rest matrix: heal/status/phase/enemy-respawn/save per point.
- FD6 Elyra reaction lines reviewed against arc stage (63/64).

## 9. Open decisions for Neonyne (batched, not blocking greybox)

Healing resolved: sanctuary + limited draughts (71).
meal buff duration basis · inn rest price (19/82) · field campfires
anywhere vs authored points only. Defaults above are [Proposal].

## 10. Worked Chapter 1 slice [Proposal]

Teach: Alba cooks Second Bowl soup (story), Elyra eats, first meal
buff, recipe learned. Player cooks at Second Bowl hearth with
market ingredients; shares with Nia (memory bit + bark). Sanctuary
sanctuary hearth cooking unlocks after first cleanse. Recipes Ch1:
Alba soup, orchard pie, ford fish, banner stew, herb tea, Maren's
plant broth (teaches his arc), 1 secret recipe (80). Buffs assume
no-meal balance throughout.

## 11. Ticket checklist

- [ ] RecipeDef complete; learn source reachable in order (66)
- [ ] Ingredients ≤3, buyable/gatherable in-region, no rot/tiers
- [ ] One-buff replace rule; expiry/boss-phase extension tested
- [ ] Hearth interactable placed; cooking blocked in combat
- [ ] Shared-meal scene/memory/journal end-to-end
- [ ] Rest matrix per point (heal/status/phase/respawn/save)
- [ ] Elyra reaction lines match arc stage (63/64 review)
- [ ] Zero-cooking completion proof; gates FD1–FD6 stated
