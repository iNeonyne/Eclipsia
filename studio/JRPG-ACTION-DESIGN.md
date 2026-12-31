# Eclipsia — JRPG-with-Action Design (owner-approved 2026-12-31)

Owner: "I do want the game to feel like JRPG with actions" → "Sure add that."
Status: design direction added to Game Design pipeline. Chapter 1 slice scope
only; later systems parked. Chapter 1 NOT READY, Slice Proof NOT PASSED,
final art 0, POCO/fresh-player NOT RUN. Money tools excluded entirely.
QC lock ≥85 visual + ≥85 style, maker never self-QC, owner verdict final.
Art gate: concept art shown + owner verdict BEFORE character build
(Elyra exempt, already shown; every new NPC/enemy/companion stops).
Space deleted 2026-12-31, rebuild later — do not update Space.

## Vision in one line
JRPG heart (story, town, party talk, authored quests/rewards) + action body
(real-time dodge/parry/combo, readable boss tells) on touch, in Briarford.
Not turn-based field menus, not MMO hotbar, not grind, not open-world empty.

## Research first — what similar games proved (adopt / reject)
- **CrossCode** — 8-dir action combat (melee/ranged/guard/dash), party banter,
  bustling quest town, break enemies via weakness, chests on ledges.
  Adopt: banter, weakness-break, town quest density, expression animation.
  Reject: skill-circuit tree, fetch-quest volume, puzzle density, years of
  sprite cost. Eclipsia Ch1 = 2 authored rewards, no tree.
- **Ys VIII/IX** — attack/dodge/block, Flash Guard (perfect block = crit +
  invuln) and Flash Move (perfect dodge = slow-time), 3-party AI + instant
  swap, Slash/Strike/Pierce attributes → Break state, big bosses.
  Adopt: flash parry/dodge reward, break/stagger, simple inputs.
  Reject for Ch1: 3 playable swap roster (3× character cost), attribute
  hard-gating that punishes playing Elyra.
- **Tales of Arise / Granblue Relink** — party AI skills, boost/link attacks,
  stagger, perfect dodge/block, assist modes, character-distinct kits.
  Adopt: companion AI on same combat rules as player, one signature skill,
  assist/difficulty options. Reject: roster/skill-tree/sigil grind, raid loot.
- **Octopath** — town tiers (inn/shop/tavern), Path Actions per character
  (inquire/guide/purchase/challenge), day/night NPC change, side stories.
  Adopt: town services, one town verb per companion, day/night schedules,
  side stories with story payoff. Reject: 8 protagonists, reputation grind,
  turn-based combat.
- **Hyper Light Drifter** — sword/dash/gun only, upgrades change what you can
  do not numbers, no XP/levels, readable patterns, secrets reward observation.
  Adopt: reward economy (2 verb-rewards), few deep verbs, forgiving checkpoints.
  Reject: wordlessness — Eclipsia has dialogue/warmth.
- **Sea of Stars / Eastward** — dense hand-crafted towns, normal-mapped sprite
  light, bespoke story-beat animation, lived-in detail.
  Adopt: town density, meal/hearth beats, silhouette-first.
  Reject: multi-year hand-production scale as Ch1 plan.

## Provisional picks (owner did not choose — owner override anytime)
Labelled PROVISIONAL, unblock work, never presented as owner locks:
1. **Party timing:** Elyra solo for hook → **Nia joins as companion follower
   mid-Ch1** (talk/banter + one assist skill), full party later chapters.
   Rationale: JRPG feel early without 3-character art/AI cost in slice;
   Nia already canon (finds/names Elyra). Companion art still art-gated.
2. **Combat speed:** **CrossCode-medium**, not Ys-fast, not Hyper-Light-slow.
   Touch + 128px sprites + POCO: readable tells beat speed. Soft lock /
   auto-face, input buffering, generous i-frames.
3. **Reward 1 = Shard Dash-Strike** (dash through enemy, shards burst on
   attack only — canon A-114 kept). **Reward 2 = Halo Parry-Counter**
   (perfect guard → slow-time flash + counter window, Ys Flash Guard lesson).
   Both are verbs, visible within minutes, exactly 2, no tree/points/grind.
4. **Elements/status timing:** **light in Ch1** — one weakness icon +
   stagger/break bar + one status (shard-burn) taught on Remnant; full
   element wheel parked to Ch2. No element hard-gate on Elyra.

## Chapter 1 slice systems (build these, nothing more)
### Party / companion
- Nia follower: pathing behind Elyra, town/field banter triggers, talk icon,
  one assist skill on cooldown (throw/food distract — final form owner/art
  gate), cannot die / no babysitting, hearth scenes together.
- Party UI minimal: Elyra HP, companion icon + assist cooldown. No swap in Ch1.
### Action verbs (touch: ATK / DODGE / SKILL / USE, big buttons)
- Light combo 3 hits, heavy = hold ATK charged shard slash.
- Dodge roll/dash with i-frames; perfect dodge = brief slow-time.
- Guard/parry: tap SKILL-guard window; perfect = Reward 2 counter.
- Shard burst: shards assemble/burst on attack only, never idle crystals.
- Frame data as data (combat-frame-data skill): startup/active/recovery,
  telegraph timing, cancel windows, input buffer. RED telegraphs only.
### Enemies / boss
- 2–3 field enemy types max in slice, each one readable tell + weakness.
- Remnant mini-boss: wind-up tells, weak point (banner spine / helm crown),
  stagger bar → break window, phase change at HP threshold, arena hazard
  (corruption pools), forgiving checkpoint + retry, leave-and-return allowed.
### Town hub — Briarford
- Alba's Hearth: heal + save + meal scene + banter. Shop (Tomas): few items,
  no grind economy. Quest board/rumours at Market Green.
- NPC schedules: day/night positions for named NPCs, background NPC loops;
  talk icons, portrait dialogue, choices → flags.
- One town verb (Octopath lesson, light): **Ask** — Nia/Elyra inquire for
  rumour/hidden-item hints. No steal/reputation system in Ch1.
### Quests
- Main beat sheet string-of-pearls; 3–5 authored side quests, each story
  payoff (not collect-10). Optional content never gates rewards/comprehension.
### Equipment / progression
- Crystal slot: 2–3 crystals change shard colour/effect + visual; scarf/halo
  visual upgrade beat. Small readable numbers. Story-beat level/HP only.
- Exploration: chests, terrace/waterfall hidden path, lore stones, hearth
  cooking buff (one recipe in Ch1).
### Dialogue
- Portrait + name, choices to flags, walking banter, hearth camp scene,
  skippable, short scenes. EN vs EN+AR still owner decision.

## Parked (later chapters, do not build in Ch1)
Party of 3 + switching, combo/link skills, element wheel, crafting, fishing/
minigames, world-map travel, arena trials, New Game+, reputation/path-action
suite, skill trees, random encounters, gacha/energy, damage-number soup.

## Costs / risks (honest)
- Companion = named-NPC sheet (144 frames) + follower AI + assist anim/VFX +
  banter writing; art gate first. Biggest new Ch1 cost.
- Parry/dodge feel = frame-data + temporal proof + POCO touch latency proof;
  cannot pass on screenshot.
- Town schedules/quests = writing + flag testing, cheap in code, expensive
  in QA paths. Cap side quests at 5.
- Boss phases/stagger = encounter data + VFX; reuse field-enemy tells.

## Proof plan (Slice Proof additions)
1. Greybox combat room: combo/dodge/parry/shard vs dummy + 1 enemy,
   frame-data table, temporal GIF, touch buttons on POCO.
2. Briarford loop: hearth save/heal → shop → Ask rumour → side quest →
   ford fight → Remnant phase 1 → Reward 1 use → save/load round-trip.
3. Fresh-player 5-min hook test: halo reacts, blade forms, first fight
   teaches dodge; companion banter read without exposition dump.
4. Independent QC ≥85+85 on art/UI, owner look/feel verdict, POCO
   FPS/touch/thermal. FAIL/NOT RUN reported honestly, breaker max 3 rounds.

## Owner decisions still open (batched)
Provisional picks above (party timing, speed, Reward 1/2, elements),
EN vs EN+AR, UI family, audio listening, interiors beyond Alba's Hearth,
DOF in/out, CI activation. None block greybox proof.
