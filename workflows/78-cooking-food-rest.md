# 78 — Cooking, Food & Rest (Elyra learns to enjoy eating)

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

> Owner (BOUNDARIES): cooking/food/rest mechanics, meal buffs, recipe
> collection, inn/home rest loop. 71 owns item definitions, 19 prices/
> curves, 13/63 story beats, 72 day/night phases, 20 save. Scout gap
> 2026-12-27: "cooking" in only 3 files. Healing-consumable model is
> still an OPEN Neonyne decision (71) — this file proposes, not locks.
> Labels: [Canon] [Proposal]. Gates NOT RUN.

## 0. Verdict

Food is not a stat system first; it is Elyra's arc made playable
[Canon: Alba's soup/table/recipe, Elyra learns to enjoy food/rest,
food/rest parity in the payoff ledger]. Mechanics serve that:
**cook/share a meal → small, warm, temporary benefit + a moment of
rest** — never a mandatory pre-boss buff checklist, never hunger
punishment, never a crafting grind. If a player never cooks, the
game is fully completable; if they cook often, Elyra visibly changes.

## 1. The loop

Gather/buy ingredients (71 items, 82 vendors) → cook at a hearth
(Second Bowl, inn, sanctuary campfire, home) → eat alone or share
(companion/NPC scene, 13/55) → meal buff + rest benefits → recipe
journal fills (13 codex rules: witnessed only).

- Cooking is a **place verb**, not a menu anywhere: hearths are
  authored interactables (42), placed where rest makes sense (06).
  Field cooking only at sanctuary/camp points, never mid-combat.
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
- Rest does: heal (amount = open healing-model decision, 71),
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

Healing model (71: consumable vs sanctuary-only vs meal-based) ·
meal buff duration basis · inn rest price (19/82) · field campfires
anywhere vs authored points only. Defaults above are [Proposal].

## 10. Worked Chapter 1 slice [Proposal]

Teach: Alba cooks Second Bowl soup (story), Elyra eats, first meal
buff, recipe learned. Player cooks at Second Bowl hearth with
market ingredients; shares with Nia (memory bit + bark). Sanctuary
campfire unlocks field cooking after first cleanse. Recipes Ch1:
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
