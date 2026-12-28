# Eclipsia — Chapter 1 world text (final story pass, 2026-12-26)

Player-facing non-dialogue text for Chapter 1: objectives, environmental
storytelling, item/codex and bestiary entries. Dialogue lives in
`chapter1.ink`; staging/presentation rules live in `GAME-FORMAT.md`.
Text only, no voice. IDs are stable localisation keys — never reuse a
retired ID; a source-text change re-flags that ID's translations.

Canon guardrails applied to every string below: hint tier only — no
creator, purpose, entity, Divine War truth or battlefield true history;
Maren suspects only (the Dawnbrand entry records his word, not a fact);
Dawnbrand by sanctuary resonance, never by protecting Nia; Elyra's
crystals are white, corruption is purple and distinct; death/respawn is
never referenced in player-facing text; the journal knows no more than
Elyra. [D-X1 UNRESOLVED — coordinator decision owed] Side-quest opening in Chapter 1 is disputed: canon DAG + quest source open `sq_west_second_bowl` Ch.1 after `flag_first_meal_done`; this file previously said no side quest opens in Ch.1 citing superseded gdd §29. Under §30 optional places grant no required story flag and never
`remnant_broken`, never the meal/close beats early, never Aldenmere.

## Objective text — spine (mandatory, ordered)

Journal voice is Elyra's: short, literal, one verb per objective.

| ID | Where / when | Player-facing text | Chars | +30% loc |
|---|---|---|---:|---:|
| `obj_ch1_01_wake` | spine · game_start | Find a way out of the field. | 28 | 37 |
| `obj_ch1_02_fight` | spine · first_combat | Drive off the remnants. | 23 | 30 |
| `obj_ch1_03_meet` | spine · meet_nia_maren | Walk with Nia and Maren. | 24 | 32 |
| `obj_ch1_04_sanctuary` | spine · sanctuary_resonance | Reach the sanctuary shrine. | 27 | 36 |
| `obj_ch1_05_name` | spine · name_accept | Take the name Elyra. | 20 | 26 |
| `obj_ch1_06_boss` | spine · remnant_boss_intro | Break the remnant on the causeway. | 34 | 45 |
| `obj_ch1_07_road` | spine · remnant_boss_outro | Follow the road to Briarford. | 29 | 38 |
| `obj_ch1_08_meal` | spine · first_meal | Eat at Alba's table. | 20 | 26 |
| `obj_ch1_09_close` | spine · chapter1_close | Rest under a roof. | 18 | 24 |

## Objective text — branches (optional, rejoin the spine)

Shown only on entering the branch area; clearing or ignoring a branch
never blocks, skips or reorders a spine beat.

| ID | Where / when | Player-facing text | Chars | +30% loc |
|---|---|---|---:|---:|
| `obj_ch1_b_millow` | branch · Millow (optional, loops back) | See Millow. Then return to the road. | 36 | 47 |
| `obj_ch1_b_veywatch` | branch · Veywatch Post (optional, loops back) | Look at Veywatch Post from the road. | 36 | 47 |
| `obj_ch1_b_banner_shrine` | branch · Banner Road Shrine (optional) | Rest at the Banner Road Shrine. | 31 | 41 |
| `obj_ch1_b_graves` | branch · graves secret (optional) | Read what the grave rows still say. | 35 | 46 |
| `obj_ch1_b_corruption_front` | branch · corruption-front secret (optional) | See where the pools stop spreading. | 35 | 46 |
| `obj_ch1_b_ford_orchard` | branch · Briarford ford/orchard (optional) | Walk the ford and the orchard rows. | 35 | 46 |

## Environmental storytelling — signs, graves, notice board

Signs are diegetic gates and ordinary life, not quest offers: the
notice board activates nothing in Chapter 1, and the Aldenmere sign is
the visible, explained gate for the forward vista (never an invisible
wall). Grave stones keep names partial — the battlefield's true
history stays unknown, and nothing explains the soldier ring.

| ID | Where / when | Player-facing text | Chars | +30% loc |
|---|---|---|---:|---:|
| `env_ch1_sign_battlefield` | sign · battlefield edge | WEST ROAD. KEEP TO THE STONES. POOLS BITE. | 42 | 55 |
| `env_ch1_sign_causeway` | sign · causeway foot | SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD CLOSED. | 57 | 75 |
| `env_ch1_sign_briarford` | sign · Briarford entry | BRIARFORD. FORD SHALLOW AFTER RAIN. ASK BEFORE TAKING. | 54 | 71 |
| `env_ch1_sign_millow` | sign · Millow lane | MILLOW. GRAIN, HERBS, MENDING. NO CREDIT FOR MAPS. | 50 | 65 |
| `env_ch1_sign_veywatch` | sign · Veywatch Post, road side | VEYWATCH POST. TRAVELLERS REPORT AT THE GATE. | 45 | 59 |
| `env_ch1_sign_aldenmere_gate` | sign · Aldenmere approach vista (gated) | ALDENMERE ROAD. NO PASSAGE. THE CITY KEEPS ITS OWN. | 51 | 67 |
| `env_ch1_plaque_sanctuary` | plaque · first sanctuary shrine | REST HERE. LEAVE THE GRAVES AS YOU FOUND THEM. | 46 | 60 |
| `env_ch1_plaque_banner_shrine` | plaque · Banner Road Shrine | FOR THE ONES WHO CARRIED WATER. THE ROAD REMEMBERS. | 51 | 67 |
| `env_ch1_grave_01` | grave row · legible stone | — WHO MENDED BANNERS. THE CLOTH OUTLASTED THE NAME. | 51 | 67 |
| `env_ch1_grave_02` | grave row · legible stone | — WHO CARRIED WATER, AND CAME BACK FOR MORE. | 44 | 58 |
| `env_ch1_grave_03` | grave row · weathered stone | THE REST OF THIS NAME IS UNDER THE MOSS. | 40 | 52 |
| `env_ch1_grave_fresh_flowers` | grave row · interact, flowers present | Fresh flowers on one row. None on the others. | 45 | 59 |
| `env_ch1_notice_01` | notice board · Briarford | HERB RUN TO MILLOW: TWO HANDS, ONE BASKET, HOME BY DARK. | 56 | 73 |
| `env_ch1_notice_02` | notice board · Briarford | FORD CART STUCK AGAIN. BRING ROPE, NOT ADVICE. | 46 | 60 |
| `env_ch1_notice_03` | notice board · Briarford | SOUP AT ALBA'S FOR ROAD-WORN TRAVELLERS. KNOCK TWICE. | 53 | 69 |
| `env_ch1_notice_04` | notice board · Briarford, older hand | LOST: ONE BROWN HEN. ANSWERS TO NOTHING. REWARD: EGGS. | 54 | 71 |
| `env_ch1_pool_edge` | interact · corruption pool edge | Purple, still, and wrong. It does not reflect the sky. | 54 | 71 |
| `env_ch1_helmet` | interact · fallen helmet, wake field | Grass grows through it. Someone was here. | 41 | 54 |
| `env_ch1_register` | interact · Alba's register, after meal | Elyra. Just Elyra. Between the miller and the midwife. | 54 | 71 |

## Item / codex entries (Chapter 1)

| ID | Where / when | Player-facing text | Chars | +30% loc |
|---|---|---|---:|---:|
| `item_ch1_soup_recipe` | Alba's Soup (recipe kept) | Warm, plain, and enough. Alba measures nothing. Elyra watches twice. | 68 | 89 |
| `item_ch1_herb_bundle` | Millow Herb Bundle | Bitter leaves, tied tight. Nia carried them the whole way. | 58 | 76 |
| `item_ch1_crystal_shard` | White Crystal Shard | White, warm, and light in the hand. It is not glass. | 52 | 68 |
| `item_ch1_dawnbrand_codex` | Dawnbrand (as Maren named it) | Two white blades from her own shards. Maren knew a word for the shape. | 70 | 91 |

## Bestiary entries (Chapter 1)

Entries unlock only after the encounter they describe; the analysis
note unlocks only after analysis hits reveal it (bestiary is read
outside combat). No defeat counts, no pinpoint spawn points.

| ID | Where / when | Player-facing text | Chars | +30% loc |
|---|---|---|---:|---:|
| `best_ch1_remnant` | Battlefield Remnant — after first fight | Armour that stands up wrong. It remembers a war, not a face. | 60 | 78 |
| `best_ch1_remnant_weak` | Battlefield Remnant — analysis note | White crystal light breaks its hold. Cut where the purple gathers. | 66 | 86 |
| `best_ch1_boss_remnant` | Remnant of the Field — after boss | It wore a banner for a shroud. The graves stayed. The road reopened. | 68 | 89 |

## Early-arrival gating (OW-7)

No string above changes; this section fixes *when* each may first be
shown, so an out-of-order visit cannot leak a later beat. Signs
(`env_ch1_sign_*`, plaques, graves, pool, helmet) are phase-safe and
may show on any first arrival. Everything else is gated:

- Branch objectives (`obj_ch1_b_millow`, `obj_ch1_b_veywatch`) may
  show pre-Dawnbrand — their text names only the place — but must
  never replace or reorder the spine objective, and the Veywatch
  text ("from the road") must not be read as permission to enter:
  the guard knot owns the turn-away (GAME-FORMAT.md, Early arrival).
  `obj_ch1_b_ford_orchard` stays unmapped in Briarford (it would
  hide the meal objective in the shared zone).
- Notice board (`env_ch1_notice_01` herb run, `env_ch1_notice_03`
  soup at Alba's): show only after `meet_nia_maren` — before the
  meet they name people/errands Elyra has not learned. Notices 02/04
  are phase-safe. `env_ch1_register`: after the meal only (as its
  row already states); never readable early.
- Codex unlocks keep their beat gates on early visits:
  `item_ch1_herb_bundle` names Nia, so it unlocks only after the
  meet (never from entering Millow early); `item_ch1_dawnbrand_codex`
  only after resonance; `item_ch1_soup_recipe` only after the meal.
  Entering a settlement early unlocks nothing by itself.

## Localisation length check

- Strings checked: 41 (objectives 15, environmental 19, item/codex 4, bestiary 3).
- Longest string: `item_ch1_dawnbrand_codex` at 70 chars → 91 chars at +30% expansion.
- Strings over the 90-char warn threshold: 0.
- Budget: dialogue-box strings ≤100 chars (warn >90), objectives and
  sign lines kept short enough that +30% still fits one journal/sign
  line pair; no concatenated fragments, no placeholders in Chapter 1
  world text, so no placeholder/plural mismatch surface.
