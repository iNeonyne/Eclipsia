# Cycle 5 Lane 5 — Progression / Abilities (candidate only)

Status: **candidate, not integrated, not canon.** No publish/spend/delete.
No combat-feel, music, VFX, or town-art files touched. This lane delivers
a data interface + validator + tests other lanes can consume.

## Rule applied

No pointless/filler tree, no Skinner grind. A progression reward must be
a **new weapon, new move, new choice, or new traversal verb, felt in the
next fight**. Stat-percent nodes (`+2% damage`) are banned by validator.
Chapter 1 slice: **one crystal blade (A-114), no skill tree, no grind
currency, authored milestones only.** Later different weapons are
data-driven rows, parked until the user rules list/order/chapters.

## What exists today (inspected, plain file view)

| Existing piece | Verdict |
|---|---|
| `game/scripts/systems/progression.gd` XP levels, `dmg_mult_per_level: 0.02`, `hp_per_level: 6` in `balance_tables.gd` | **Conflict / filler.** +2%/level is exactly the banned reward; invisible HP teaches kill-grinding. Candidate: no XP/level in slice. |
| `crystal_tiers`: `form_dual_blades` (0), `skill_slot_2` (3), `skill_slot_3` (7), `ultimate_enhance` (12), `crystal_mastery` (18) resonance | **Conflict / filler-shaped.** Vague slot/mastery tiers, dual blades at start contradict A-114 one blade. Candidate: sanctuary beat directly grants the move; resonance retired as spendable currency in slice. |
| `game/scripts/shard_forms.gd` FORMS Dual/Sword/Scythe, 9 skills, ultimates; Dawnbrand Arc locked until sanctuary resonance | **Parked variants + one reusable id.** Forms contradict Ch.1 scope (already flagged in-file); `dawnbrand_arc` id/numbers reused here as the single blade's one new move (candidate re-homing, combat lane owns feel). |
| `game/scripts/combat/combat_kit.gd` per-skill behaviours | Parked later-weapon behaviour; untouched. Its skill ids seed the later rows. |
| `balance_tables.gd` items/vendors/flask/cooking/crafting | **Keep.** Coin sinks are food/services, sell-at-a-loss blocks infinite money, staples never stock out, D1 flask charges (sanctuary/meal/death refill, no farmable heal) is the anti-grind model. |
| Regional band scaling in `progression.gd` | Keep concept: bounded scaling, no need for level grind to revisit areas. |

## Smallest real model (`progression_data.json`)

- **Weapons** are data rows: `purpose`, `tradeoffs` (arc/reach/speed/
  identity — different verbs, not bigger numbers), `ability_ids`,
  `visuals` (`idle_crystals: 0` enforced), `iteration`, `chapter_min`,
  `status` (`active` | `parked_later`). Adding a later weapon = adding
  a row + its ability rows; no code branch per weapon in this model.
- **Abilities** are modular data: `purpose`, `structure`
  (input/slot/cooldown/cost), `effects[]` (typed modules:
  `strike_arc`, `dash_through`, `apply_mark`, …), `balancing`,
  `visuals`, `testing` (test ids + feel check), `iteration`
  (status/tuning owner). Combat lane consumes `effects`/`structure`;
  VFX lane consumes `visuals.*_id`; UI consumes icon/slot. This lane
  tunes none of their feel/art.
- **Progression nodes**: `reward_kind` in
  {`new_weapon`,`new_move`,`new_choice`,`new_traversal`},
  `felt_immediately: true`, plain-language `effect_summary`, authored
  milestone unlock, prerequisites (acyclic). Choice nodes must have
  ≥2 distinct mutually-exclusive weapon/move options.

### Chapter 1 proof table (the whole slice progression)

| # | Milestone | Reward | Felt how, immediately | Cost/grind |
|---|---|---|---|---|
| 1 | Opening first fight | **Crystal Blade** (`new_weapon`) | Shards form one blade on attack; player can fight, spacing + RED-telegraph dodge taught | none |
| 2 | Sanctuary resonance beat | **Dawnbrand Arc** (`new_move`, existing id) | New skill-button wide arc (150°, 2 hits, 5 s cooldown starting data) for groups, used next fight | none |

That is all. No tree screen, no points, no level-up popup in the slice.
First reward inside the hook (first 5 min); second is a new verb, not a
number. If playtest shows the slice needs a third beat, it must pass the
same validator (new move/choice/traversal only) — candidate idea parked
for user: a traversal verb, not a stat node.

### Later weapons (parked data rows, proving extensibility)

| Weapon row | Chapter (placeholder) | Different verb/tradeoff |
|---|---|---|
| `dual_blades` + `twinfall_cross` | 2 | Fast chain, dash-through repositioning, no i-frames |
| `sword_form` + `cinder_halo` | 2 | Slow wide arc, 360° surrounded-answer ring, guard identity |
| `scythe_form` + `umbral_lance` | 4 | Slowest, 200° sweep, long pierce + mark setup/payoff |

Chapter numbers mirror existing `shard_forms.gd` unlock chapters as
placeholders only — user has not locked the later list/order. The
meaningful later choice is **which weapon/move to unlock or bring**
(different play), validated as a `new_choice` node; template in JSON.

## Economy sources / sinks

| Currency | Sources | Sinks | Grind risk |
|---|---|---|---|
| Coin (existing) | Quest rewards (owed), sell at a loss | Ingredients, inn rest/meal, repair, healer | Low: sell < buy, staples unlimited, coin never buys power nodes |
| Resonance (existing) | Story/quest beats | **None named** | Flagged: retire in slice; if kept later, authored-only, capped at total choice cost, named sink per tier |
| XP/levels (existing) | Combat (farmable) | None | Flagged: remove from slice; farmable source must never gate progression (validator) |
| Flask charges (D1) | Sanctuary rest, meal rest, death respawn | Drink heal | None: capped 3, no purchasable/farmable heal |

Balance-sheet targets: first meaningful reward in hook (<5 min), second
new move at sanctuary beat; no mid-slice grind wall because there is no
currency gate. Enemy difficulty comes from telegraphs/band scaling and
new enemy verbs, not player stat inflation. Meal buffs (existing, one at
a time, balance assumes none) remain the optional small choice layer.

## Validation / tests

- `validate_progression.py` — pure-stdlib validator (closed reward
  kinds, banned filler tokens, Ch.1 one-blade/no-tree/no-grind-cost,
  parked-later gating, modular ability fields, acyclic prerequisites,
  economy source/sink + farmable-gate ban).
- `test_validate_progression.py` — **20 unittest tests** (shipped data
  passes; second Ch.1 weapon, +2% filler, skill-slot tier, grind cost,
  idle crystals, fake choice, prerequisite cycle, sinkless currency,
  etc. each rejected; a real later weapon choice accepted).
- Run (when execution is approved): `python3 validate_progression.py`
  and `python3 -m unittest -v` in this folder.

**Execution status: NOT RUN.** The first repo command in this lane
tripped a system execution-risk check on the repo content, so no code,
git, or tests were run inside the repo; inspection was plain file
viewing and files were written only. Test count above is tests written,
not tests passed. Independent QC must run them (makers never self-QC).

## Conflicts / coordination (data interfaces only)

1. `progression.gd`/`balance_tables.gd` XP + resonance tiers vs this
   model: integrator decision needed to retire/gate them in slice;
   this lane did not edit them (disjoint scope, other lanes active).
2. `shard_forms.gd` Dual-first kit vs A-114: `dawnbrand_arc` re-homed
   to single blade here as candidate; combat lane confirms input/slot/
   numbers and whether the name stays.
3. Save/story unlock ids (`skill_milestones`, `apply_story_unlocks`):
   integrator maps node ids `ch1_unlock_crystal_blade` /
   `ch1_unlock_dawnbrand_arc` to save flags; no save code touched.
4. UI: no tree screen needed; HUD only needs skill slot appearing at
   node 2. Icons are `_todo` ids for art lane.

## Open design choices for the user

1. Slice rewards = blade + Dawnbrand Arc only — enough, or add one
   traversal verb later in Ch.1 (still no tree)?
2. Keep the name Dawnbrand Arc for the single blade's move?
3. Later weapons: list/order/chapters (Dual/Sword/Scythe as parked
   rows, or different weapons), and is weapon choice permanent,
   respec-able, or bring-one-per-area?
4. Resonance/XP: retire in slice as proposed, or keep hidden with no
   player-facing grind?
5. Later choice cost: authored milestone only (recommended), or an
   authored-only token with a named sink?

## Files

- `progression_data.json` — candidate data model (4 weapons: 1 active
  Ch.1 + 3 parked later; 5 abilities; 2 Ch.1 nodes; economy table).
- `validate_progression.py` — validator.
- `test_validate_progression.py` — 20 tests, NOT RUN (see above).
- `README.md` — this doc/proof table.
