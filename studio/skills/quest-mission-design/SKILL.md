---
name: quest-mission-design
description: Defines the quest type list, objective trees, quest briefs and reward rules for any game genre. Use when designing a quest, mission, quest chain or reward structure, or when a quest feels like a fetch task with no point.
---

> **Eclipsia local override:** user instruction + Eclipsia locks win. GDScript only, GitHub-only publishing, CLI/headless first, no Blender MCP, whole-sprite chibi/no layers/no weapon-VFX yet, 1px outline, RED telegraphs only, POCO budgets, candidate != final without QC + user verdict. Verify APIs against installed Blazium 0.9.149.


# Quest and Mission Design

Apply `quest-narrative-coherence` before you design any quest, and again at the end to register it. It owns the five-step check and the registry format. This skill does not repeat them.

## Quest types

One list, used in the quest brief, in `docs/quest-registry.md` and in the `QuestType` union in `boilerplate/quest-system.ts`.

| Type | Use for |
|------|---------|
| `main` | Advances the primary story arc |
| `faction` | Advances one faction's storyline and standing |
| `side` | Optional, enriches the world |
| `chain` | Several steps, each unlocks the next |
| `repeatable` | Can be done more than once |
| `discovery` | Starts from exploration |
| `social` | Needs other players |
| `timed` | Has a deadline |
| `collection` | Gather a set of items |
| `escort` | Keep a target safe |

A quest of any type can contain a choice. A choice is an objective, not a type.

## Steps

1. Apply `quest-narrative-coherence` steps 1 to 4.
2. Pick the type from the list above.
3. Design the objective tree (below).
4. Set rewards. Check the scale against `game-economy-design` and against similar quests in the registry.
5. Write the brief. Write it from `templates/quest-template.md`.
6. Apply `quest-narrative-coherence` step 5 to register the quest.

## Rules

- Main and faction quests have at least two ways to complete them. Other types may be linear.
- A quest that is mechanically simple needs a narrative reason. A collection quest says why the items matter and asks for a reasonable count.
- Write the required action in plain words. Put the mystery in the story, not in what the player has to do.
- Make the goal obvious, show progress, and give a stuck player a hint. These are Schell's puzzle principles; they apply to puzzle objectives.
- Keep quest text short.
- In a persistent shared economy, prefer goods over coin as rewards, so their value floats with supply and demand. Goods still inflate if everyone gets the same one.
- Vary quest types in a sequence. Do not stack several of one type in a row.
- Do not open many quests at once. A map full of markers makes the player lose track of the story.

## Objective tree

`boilerplate/quest-system.ts` implements the tree and the quest state machine.

```
Quest: [Name]
├── Objective 1: [Required]
│   ├── 1a: [Required]
│   └── 1b: [Optional bonus]
├── Objective 2: [Choice A or Choice B]
│   ├── A: [Path, consequence X]
│   └── B: [Path, consequence Y]
└── Objective 3: [Final, depends on the choice]
```

## Pitfalls

- A collection quest with no reason.
- Rewards that inflate the economy.
- A main or faction quest with one solution.
- An NPC who talks for minutes while the player does nothing.
- A prerequisite the player cannot discover.

## Files

- `templates/quest-template.md`: copy when you start a brief.
- `boilerplate/quest-system.ts`: read when you implement the tree and the quest state machine. It has the types, the transitions between states and the completion logic.
- `references/sources.md`: read when you need the support for the rules above.

## Related skills

- `quest-narrative-coherence`: the check and the registry.
- `game-economy-design`: reward scale.
- `worldbuilding`: world context for the setting.
- `character-design-narrative`: NPC roles.
- `postgres-game-schema`: persisting quest state.
- `game-localization`: string IDs for quest names and objective text.

<!-- eclipsia-2026-12-30-video-lessons -->
## Eclipsia video-lessons addendum (2026-12-30, authoritative)

**Scope + hook (locked):** Chapter 1 playable slice only until Gate 1A
re-proof + POCO device proof; park (never delete) non-serving work.
Hook = first 5 minutes on phone: fluid Elyra, one crystal blade from
shards on attack (A-114), RED telegraph dodge, one personhood/
ordinary-life beat, clear objective. No scale-up/"playable" claim
before device proof; headless PASS = logic only.
**Weapons later, data-driven:** Ch.1 one crystal blade only, shards
attack-only, no idle crystals, no form-switching/UI. Later chapters
Elyra makes different weapons (Dual/Sword/Scythe parked, list open);
build then as data (assembly/animation, combo, hitbox, skills/ult,
cost/cooldown/tags, unlock beat), never Ch.1 scope creep.
**Tool record:** yt-dlp in venv `~/workspace/tools/yt-dlp-venv`
(binary `~/workspace/tools/yt-dlp-venv/bin/yt-dlp`, verified
2026.12.12 on 2026-12-30) for user-sent video research
(metadata/transcripts/frames); Muse handles it, user does not.

**Story gameplay-first + consequences:** every beat must change
play — a verb, space, enemy, resource, or relationship state the
player can see — not exposition alone; gameplay must never
contradict story. Consequences show soon after the choice/beat and
again later via carried flags/effects; fake choices (same result,
no visible effect) are FAILs. Fixed authored story, no branching
storylines; convergence carries effects forward.
**Core vs peripheral:** core = mandatory spine beats/quests every
player gets and understands unaided; peripheral = optional
branches/lore/side quests that enrich character/world but never
gate core comprehension, core rewards, or power. Peripheral work
never starves the Ch.1 core slice.
**Authored quests:** hand-authored objective trees only — no
procedural filler, no fetch/kill quest without a story reason,
discoverable prerequisites, objective readable in-world + HUD,
reward priced to economy, completion changes something visible.

