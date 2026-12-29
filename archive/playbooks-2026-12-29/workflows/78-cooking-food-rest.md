# 78 — Cooking, Food & Rest (Elyra learns to enjoy eating)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Cooking/food/rest: Ch1 cooking at Second Bowl + sanctuary hearths, meal buffs only, 7 recipes, sanctuary-only rest heal. 71 owns items/draught cap, 19 prices, 72 phases, 20 save. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**78 resolution (71 vs 78):** **Ch1 cooking single truth (71 = 78): cooking exists in Ch1 at exactly two hearths — the Second Bowl hearth and the sanctuary hearth; 7 recipes (Alba soup, orchard pie, ford fish, banner stew, herb tea, Maren's plant broth, 1 secret recipe); meals give buffs only, never heal; rest heals at sanctuary only (plus limited draughts, PB-D9). No field cooking, no inn/home/campfire heal.** Healing = sanctuary rest + limited draughts (71 owns draught item/cap); meals never heal and never gate main-path healing. No hunger punishment.

## 0. Verdict

Food is not a stat system first; it is Elyra's arc made playable
[Canon: Alba's soup/table/recipe, Elyra learns to enjoy food/rest,
food/rest parity in the payoff ledger]. Mechanics serve that:
**cook/share a meal → small, warm, temporary benefit + a moment of
rest** — never a mandatory pre-boss buff checklist, never hunger
punishment, never a crafting grind. If a player never cooks, the
game is fully completable; if they cook often, Elyra visibly changes.

## 1. The loop

Gather/buy ingredients (71 items, 82 vendors) → cook at the Second
Bowl hearth or the sanctuary hearth (the only two Ch1 hearths) → eat alone or share
(companion/NPC scene, 13/55) → meal buff (buffs only, never heal) → recipe
journal fills (13 codex rules: witnessed only).

- Cooking is a **place verb**, not a menu anywhere: hearths are
  authored interactables (42), placed where rest makes sense (06).
  Cooking only at Second Bowl + sanctuary hearths, never field/mid-combat, never inn/home/campfire in Ch1.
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
| Sharp | skill-charge / cooldown small gain | 76 resource class, one source; never a floating-crystal/shard charge (D24/D26) |
| Steady | poise/stagger resist small | 76; never immunity |
| Warm | corruption buildup slower | 73; never plaza-style immunity |
| Restful | meal buff persists through sanctuary rest (base rest already clears statuses, §4) | convenience, not power |

- Shared-meal presentation follows D25 locked refs (purple scarf +
  inside lining <15%, no ear units, no chest/side core, blue spine
  core on back; idle 0 floating crystals, D24; Dual daggers hidden
  at the table, combat layer only, D26) — a meal scene never adds
  orbiting crystals for warmth. Buffs are **horizontal comfort**, sized so 48 balance assumes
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

- **Rest heal is sanctuary only.** Sanctuary rest [Canon respawn/
  fast travel] is the only rest that heals. Inn bed, home/Second
  Bowl table and campfires are meal/scene points in Ch1 — they
  never heal, clear statuses, advance phase or respawn enemies.
- Sanctuary rest does: full heal (draughts per 71 are the only
  other heal), clear statuses (76), advance phase only if 72
  option B adopted (rest→dawn), respawn regular enemies per 61/20
  rules, save point behaviour per 20. Rest never respawns
  bosses/quest actors. Meals at any hearth/table give buffs only.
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
Chapter 1 scope: **7 recipes, 2 hearths (Second Bowl + sanctuary)**, Alba soup as teach beat (33), 1 shared-meal scene — the single truth in the resolution above; 71 states the same count/scope.

## 7. Anti-patterns

Hunger punishment · buff checklist before every boss · 40-ingredient
recipes · cooking minigame that can fail · meal buffs in balance
assumptions · recipe RNG drops · rot timers · eating animation
unskippable after first time · food as monetization-adjacent energy.

## 8. Gates (all NOT RUN)
**Gates (2026-12-28): NOT RUN;** owner = 78 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

- FD1 Ch1 completable with zero cooking; boss math assumes no meal.
- FD2 one-buff rule, expiry rules, boss-phase extension tested.
- FD3 recipe learn sources reachable in order (66 validator).
- FD4 shared-meal scene + memory bit + journal entry end-to-end.
- FD5 rest matrix: sanctuary rest heals/clears, phase/respawn/save per §4 conditions (72/61/20); Second Bowl/inn points prove **no heal** (DEFERRED leg: home/campfire rest points — no such Ch1 points, §10); meals prove buff-only, zero HP change.
- FD6 Elyra reaction lines reviewed against arc stage (63/64).

## 9. Open decisions for Neonyne (batched, not blocking greybox)

Healing resolved: sanctuary + limited draughts (71). Meal buff duration basis · inn meal/scene price (19/82; inn rest never heals in Ch1) · campfire scene points post-Ch1 only. Defaults above are [Proposal]; scope/count/heal rules above are locked single truth.

## 10. Worked Chapter 1 slice [Proposal]

Teach: Alba cooks Second Bowl soup (story), Elyra eats, first meal
buff (no heal), recipe learned. Player cooks at Second Bowl hearth with
market ingredients; shares with Nia (memory bit + bark). Sanctuary
hearth cooking is a `sealed_by_story` interactable until first
cleanse (D28): the sanctuary area itself stays reachable/
load-eligible early — only the hearth verb refuses, with a
quest-refusal line, never a border or story-flag load gate.
Likewise regional ingredients/recipes in an early-visited region
are gatherable/buyable at band-appropriate stock; only authored
quest beats refuse out of order. **Recipes Ch1 = 7:**
Alba soup, orchard pie, ford fish, banner stew, herb tea, Maren's
plant broth (teaches his arc), 1 secret recipe (80). Buffs assume
no-meal balance throughout; sanctuary rest is the only rest heal.

## 11. Ticket checklist

- [ ] RecipeDef complete; learn source reachable in order (66)
- [ ] Ingredients ≤3, buyable/gatherable in-region, no rot/tiers
- [ ] One-buff replace rule; expiry/boss-phase extension tested
- [ ] Hearth interactable placed; cooking blocked in combat
- [ ] Shared-meal scene/memory/journal end-to-end
- [ ] Rest matrix: sanctuary-only heal; meals buff-only (zero HP change) at both hearths
- [ ] Elyra reaction lines match arc stage (63/64 review)
- [ ] Zero-cooking completion proof; gates FD1–FD6 stated
