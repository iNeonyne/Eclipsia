# Chapter 1 beat sheet — CANDIDATE (resume cycle 1, Lane C)

Status: **candidate only. Not canon, not integrated, not done.**
User verdict owed · independent QC owed (maker ≠ QC) · no canon docs edited.

Method (story-structure-game): **string of pearls** — fixed spine scenes
alternate with free-play branch stretches. Branches converge; their effects
are carried forward as flags with named readers, never as new scene trees.
Wide-linear, soft gates, free town exploration, no hard borders.

## Canon locks applied

- Elyra: created guardian made by **Aevon**, protects the world from an
  **outside entity**, learns the creator truth later. Arc: protect → free →
  absorb/destroy corruption → lose powers → live quietly, help people, learn
  food/rest/care. **Chapter 1 plays only:** protect (seed) + first
  food/rest/care (meal/close). Creator/Aevon/entity are withheld from all
  Ch1 player text (enforced by `voice_knowledge_ch1.json` forbidden list).
- Appearance in text: **purple scarf, no spine cores**, no floating crystals
  in idle, weapons parked (Dawnbrand = resonance skill beat).
- Tone: dark fantasy with warmth. The meal is the payoff, not a reward screen.

## Spine: crater → sanctuary/Dawnbrand → resonance gate → Remnant → Briarford meal/close

| # | Beat | Quest | Sequence | Gate in → flag out | Play |
|---|------|-------|----------|--------------------|------|
| B1 | Crater wake | Awakening (main) | `ch1_wake` ✔existing | — → `flag_ch1_wake_done` | wake, bearings |
| B2 | First fight | Awakening | `ch1_first_fight` ✔ | wake → `flag_ch1_first_fight_done` | melee/dash tutorial; Dawnbrand still locked |
| B3 | Found | A Name (main) | `ch1_found` ✔ | fight → `flag_ch1_found_done` | Nia + Maren find her |
| B4 | Sanctuary / Dawnbrand | Dawnbrand (main) | `ch1_sanctuary` ✔ | found → `flag_dawnbrand_resonance_done` | rest/resonance unlocks Dawnbrand |
| B5 | Naming | A Name | `ch1_naming` ✔ | resonance → `flag_elyra_named` | single-option authored beat (not a branch) |
| B6 | **Resonance gate** | Dawnbrand | `ch1_resonance_gate` ★NEW | named → `flag_resonance_gate_open` + method flag | **two ways:** resonate (fast, Remnant alerted) / crank together (slow, quiet entry) |
| B7 | Remnant | Remnant of the Field (main) | `ch1_boss_intro/outro` ✔ | named+gate → `flag_remnant_boss_outro_done` | boss; entry variant from B6 method |
| B8 | Briarford meal | First Meal (main) | `ch1_briarford` ✔ | outro → `flag_first_meal_done`, `flag_region_west_open` | Alba's kitchen; branch reader line by flag |
| B9 | Close / rest | First Meal | `ch1_close` ✔ | meal → `flag_ch1_close_done` | rest; Second Bowl optional before close |

Quest rule check (quest-mission-design): main quests have ≥2 completion ways
where a choice is claimed (B6/B7); pure authored beats (B1/B3/B5/B8/B9) claim
no choice. Objective text is plain, progress visible, every objective has
declared failure/retry, no hidden timers. Rewards: codex/world-state only —
no gear, no XP inflation.

## Branches (all optional, none gates the spine)

| Branch | Type | State | Effect carried forward |
|--------|------|-------|------------------------|
| Millow | side + discovery | ✔ existing: early solo/escort + Second Bowl delivery | early visit never sets main flags; deliveries either order |
| Veywatch | discovery | ✔ existing early solo/escort only | sealed-gate vista; **register quest retired — not resurrected** (needs fresh user decision) |
| Banner Shrine | discovery | ★NEW `ch1_banner_shrine` | raise → banner world-state + Maren reader; leave → folded/resting state + different reader |
| Graves | discovery | ★NEW `ch1_graves` | tend → markers straightened + Alba reader; witness → unchanged + different Alba reader |
| Corruption loop | repeatable | ★NEW `ch1_corruption_pocket` | cleanse now → pocket fight, area recovers; mark → marker, return later, no timer/penalty. Finite authored pockets, each cleansed once. **Cleanse ≠ absorb** (absorb is later-arc) |

## Cast (character-design-narrative) — no new speakers (ledger 2/2 full)

- **Elyra** — want: complete the protective purpose she half-remembers;
  flaw: treats herself as equipment ("Damage. I am still standing.");
  voice: terse status-report that slowly learns person-words (name, soup,
  rest). Before/after Ch1: nameless guardian → named, fed, rested.
- **Nia** — want: Elyra to be a person, not a omen; flaw: stubborn,
  over-familiar too fast; voice: warm, concrete, names things.
- **Maren Holt** — want: get everyone home alive without saying what she
  suspects; flaw: withholding; voice: measured, road-wise, deflects.
- **Sister Alba** — want: feed people, keep the register; flaw: care as
  control (sit, eat first); voice: kitchen-plain. **Public-tier knowledge
  only** — never references shards/Dawnbrand/creator/entity.
- Millow Repairer / Ford Trader: existing Second Bowl speakers, unchanged.
- Routines independent of Elyra: Alba's kitchen/table, repairer/trader
  staging in Second Bowl (no teleporting speakers).

## Fake-choice check

| Choice | Options | Distinct next lines | Distinct sets | Named later reader | Verdict |
|--------|---------|--------------------|--------------|--------------------|---------|
| Resonance gate | resonate / crank | yes | yes | boss staging variant + Nia reader ×2 | real |
| Banner Shrine | raise / leave | yes | yes | world state + Maren reader ×2 | real |
| Graves | tend / witness | yes | yes | world state + Alba reader ×2 | real |
| Corruption pocket | cleanse / mark | yes | yes | pocket state cleansed/marked | real |
| Naming (existing) | accept only | — | — | — | **not a choice** — authored perform-beat; never market as branching |
| Second Bowl offer (existing) | accept / defer | yes | quest_state | quest state machine | real |

Validator enforces distinct next+sets per choice (see `validate.log`).

## Consistency scan (consistency-check, grep-first vs current canon only)

Contradictions / drift **found** — flagged, not silently resolved:

1. **Engine direction:** this task wires the Blazium GDScript runner, but
   `AGENTS.md`/`studio/GATE-MAP.md` (2026-12-29) record Unity + style
   supersession (Yarn Spinner in the Unity stack). Candidate data is
   engine-neutral JSON; README gives Blazium wiring as tasked + port note.
   Integrator/user decides which engine consumes it.
2. **Gate order:** built west-route comment (`main_3d.gd`): crater →
   sanctuary → gate → Remnant → resonance gate → plaza, vs tasked spine
   resonance gate → Remnant and trigger contract (naming → boss on causeway).
   Candidate follows tasked spine; if two gates exist, rename one.
3. **Dawnbrand trigger:** `story/content/arc1/` says danger-to-Nia in village
   ruins unlocks Dawnbrand; built game unlocks at sanctuary resonance before
   naming/boss. Candidate follows built game; arc1 pack is stale here.
4. **Elyra look in old text:** existing dialogue stage lines mention rising
   white shards; latest lock = purple scarf, **no spine cores**, no floating
   crystals idle, weapons parked. Candidate text follows latest lock; old
   lines need a text pass by their owner (not edited here).
5. **Veywatch register:** retired reference-only in side-quests doc vs
   "Veywatch branch" ask → candidate keeps early-arrival/vista only.
6. **Speaking ledger 2/2 full:** any new NPC speaker fails
   `DialogueBox.validate_data()`. Candidate adds zero speakers.
7. **Runner guards block new content today:** `MAIN_SEQUENCES` whitelist and
   `apply_choice_sets` (quest_state/objective_index only) refuse the new
   sequences/flag sets. Exact integrator changes listed in wiring JSON.
8. **`_side` overwrite trap:** a dialogue file containing
   `quest_id`/`barks`/`objectives` replaces Second Bowl extras in
   `DialogueBox._load_file`. Candidate dialogue file is sequences-only.

No contradiction found: creator/entity withheld in Ch1; meal/close as
food/rest/care seed; soft gating (early arrivals never set main flags);
Alba public-tier knowledge; Second Bowl reward rule (codex/table only).

## Content audit — planned vs built vs Gate 1A (content-audit)

Gate 1A truth: **0/18 (0/11 G, 0/7 P), Chapter 1 NOT READY** — this
candidate changes none of that; it is data + wiring spec, not integration.

| Content | Planned (this candidate) | Built today | Gap | Status |
|---------|--------------------------|-------------|-----|--------|
| Spine sequences | 9 beats | 8 existing sequences wired (wake→close) | resonance-gate sequence ★new, unintegrated | IN PROGRESS |
| Branch sequences | Millow/Veywatch/Banner/graves/corruption | Millow+Veywatch early + Second Bowl built | Banner/graves/corruption ★new, unintegrated | EARLY |
| Reader lines | 6 flag readers | 0 | ★new, needs conditional-bundle guard | NOT STARTED (integration) |
| Choice flag sets | 9 new flags | whitelist refuses them | integrator change owed | NOT STARTED (integration) |
| Quest data | spine+branch objectives in wiring JSON | Second Bowl quest JSON/code only; main chain = trigger flags + objective text in `main_3d.gd` | main-quest data file does not exist in game/data/quests/ | EARLY |
| Gate 1A G1 fresh-save wake→boss→meal | — | headless/route proof only, no fresh-player run | human playthrough NOT RUN | NOT RUN |
| Gate 1A overall | 18 criteria | 0 PASS | device/FPS/touch/listening/playtest/look verdict NOT RUN | 0/18 |

## PASS / FAIL / NOT RUN

- Structural maker self-check (`validate_candidate.py`): **PASS**
  (5 sequences, 31 lines, no id collisions vs 22 existing sequences,
  ledger/forbidden-terms/reachability/fake-choice checks).
- Independent QC: **NOT RUN** (maker never self-QCs).
- Integration into game: **NOT RUN** (outside claim; integrator changes listed).
- Fresh-player playtest / device / listening / user look+story verdict: **NOT RUN / owed**.
- Canon compliance of new beats (gate method choice, banner, graves,
  corruption loop): **user verdict owed** — candidate proposals, not canon.
