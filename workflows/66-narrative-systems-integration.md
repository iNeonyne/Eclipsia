# 66 — Narrative Systems Integration: Flags, Order Protection, Reachability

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
> **Overlap-cluster boundary:** narrative → 13 words/system, 59 truth/reveal, 62–66 structure/arcs/scene/branching/state (roles/02+13).
> **Summary card:** Narrative state correctness: flags, order protection, reachability proof, witness rule. 56 owns schemas, 40 code craft.
> **NOT RUN owner:** roles/04 + roles/11 + roles/13. **Unblock:** validator + headless dialogue-walk running (real entry: `game/tools/run_blazium.sh`).

Researched and audited 2026-12-27 (narrative-systems/quest-state design · open-world story gating ·
dialogue validation/testing · read-only audit of the actual Eclipsia data and scripts). Direction:
Eclipsia is a **3D isometric, pixel-textured, dark-fantasy action RPG, mobile-only Android**
(Neonyne locks 2026-12-27), Blazium 0.9.149 / GDScript, **open world with an ordered main-quest
chain**, sanctuary-to-sanctuary fast travel, Chapter 1 (Briarford/West) first. Canon
(`../story/gdd-canon.md`) is story/design truth, the master directive is process
authority, Neonyne's latest direction wins over both. **This Playbook invents no canon** — it is the
system that keeps authored story *true* when the player arrives early, late, by fast travel, after a
death, or not at all. Excluded, never researched here: localization, accessibility, marketing,
monetization.

**Labels:** `[Canon]` locked in gdd-canon/BOUNDARIES · `[Sourced]` supported by a cited source in
§20 · `[Proposal]` Eclipsia recommendation/threshold, not measured · `[Unknown]` deliberately open —
do not fill silently. Certainty: high for the local audit (files read directly), moderate for
practitioner sources (several are recent SEO-shaped guides — patterns only, never authority, never
copied verbatim), low for any number not yet measured on device.

**Boundaries — who owns what.** This Playbook owns **narrative state correctness end-to-end**: the
flag registry and lifecycle, the story state matrix, open-world order protection, dialogue/quest
reachability proof, journal/objective *truthfulness* (never tell the player what Elyra has not
witnessed), bark selection mechanics, world-state reaction *wiring*, headless dialogue-walk testing,
and story-state save compatibility rules. It does **not** re-own:

| Neighbour | Owns | 66 keeps only |
|---|---|---|
| **13** writing/quests | words, voice, quest structure/text, journal/codex content, naming of people/places, reaction *content* (§3.8), bark trigger table (§3.10), ID law summary (§7) | state semantics behind the words; §7's validation list is specified here as a checker |
| **59** lore/canon | what is true, truth tiers, reveal rationing, who-knows-what as *lore* | the machine-readable witness ledger that enforces 59's rationing |
| **42** interaction | prompts, interactable contract, which thing a tap uses | which narrative event an interact *emits* and its gating |
| **46** map/markers | marker precision, tracking display, fast-travel UX | whether a marker/objective may truthfully exist yet |
| **56** content data | schemas, stable IDs, validation layers L0–L5, authoring format | the narrative checks that run *inside* 56's layers (§12) |
| **20** save/streaming | save format, slots, migration mechanism, streaming cells | which narrative state is authoritative vs derived, and its compat rules |
| **40** code architecture | GDScript craft, composition root, signals, test craft | narrative service boundaries and invariants code must uphold |
| **21** macro world | regions, routes, spatial gating, sanctuary spacing | story-order consequences of arriving somewhere early |
| **55** staging | cutscene/dialogue staging, skip/replay presentation | skip *semantics*: what state a skip may and may not set |
| **47** ambient NPC | NPC routines, town life, companion behaviour | reaction/bark eligibility state NPCs read |

One-line test: **13 = what it says; 59 = what is true; 66 = what the game remembers, in what order
it may be learned, and proof every line can actually be reached.** Supersedes nothing; it is the
missing integration layer the other files assume. BOUNDARIES.md needs a new ownership row for 66 in
the same change that adopts this file (standing studio-sync rule) — that edit is Scout's, not this
file's.

---

## 1. Verdict in one page

Eclipsia's Chapter 1 narrative *data* is unusually disciplined for its stage — trigger contract with
requires/forbids/sets, early-visit variants, a voice/knowledge ledger with a forbidden-terms list, a
quest state machine with either-order objectives, save-side mirrors and retirement rules. What is
missing is the **integration**: after the 2D deletion, `scenes/main.tscn` is an empty `Node3D` stub,
nothing instantiates dialogue or quest code, and the one flag the side quest waits on
(`flag_region_west_open`) has no live writer. The story is written; in the shipped scene it cannot
happen. That is the canonical narrative-systems failure: a condition referencing state that is never
set produces content that never appears, which looks exactly like content that was never written
`[Sourced, §20]`.

Five rules carry most of the weight:

1. **One registry, one writer, one truth per fact** `[Proposal]`. Every flag is declared once
   (owner, writer, readers, default, lifecycle) before any line references it. A fact lives in
   exactly one place — quest machine, flag, or ledger — and every other surface *derives* from it.
   Mirrors (completion flag, objective index) are computed, never authored. Two writable copies of
   one fact will disagree; the disagreement will surface hours later as a soft-lock or a lie.
2. **Order protection is authored, not hoped for** `[Canon structure, Proposal method]`. Open world
   + ordered main chain means every place, NPC and sanctuary exists in at least three story states:
   *before* its beat (early visit), *at* its beat, *after* its beat — plus pre/post key-death states
   for anyone whose death recontextualises a region. Early content never sets main-chain flags,
   never spoils, and always has an in-fiction reason the beat cannot start yet.
3. **Reachability is proved by machine, not by playing one route** `[Sourced, §20]`. A branching
   story is a program; the routes nobody played hold the defects. Static graph checks (unreachable,
   orphan, read-never-set, set-never-read, dead end, cycle-no-exit) plus a headless dialogue walk
   over every sequence × choice × skip path are L2 gates, not polish.
4. **Surfaces tell only witnessed truth** `[Proposal, from 13/59]`. Journal, objective, bark, marker
   and codex are all *claims about what Elyra knows*. Each claim must trace to a witnessed event
   flag. An objective naming a person Elyra has not met, or a journal explaining a motive she has
   not learned, is a defect of the same severity as a broken trigger — it spends reveal budget
   silently.
5. **State survives everything the player does** `[Canon loop, Proposal rules]`: death-to-sanctuary,
   fast travel, save/reload, app kill, chapter retirement, and a game update. If a transition can
   strand a quest, duplicate a reward, resurrect a speaker, or unlock a codex entry late, the matrix
   row for that transition is unfinished.

**Chapter 1 scope:** wire what exists before writing more. The 15 main sequences, 7 side sequences,
8 barks and Second Bowl machine need an integrator (§15), a validator (§12) and a walk test (§13) —
in that order. New regions/chapters reuse the same matrix; nothing in this file is Ch1-only except
the worked example.

---

## 2. Current state — audited, not assumed (2026-12-27, read-only)

Ground truth from the repo `game/` tree [historical audit 2026-12-27 — re-verify before quoting]; QC findings from the review are confirmed and
extended. Status words matter: **candidate** data, **unwired** runtime, **NOT RUN** proof.

**What exists and is good:**

- `data/dialogue_ch1_main.json` — 15 sequences / 122 lines, incl. six early-visit variants
  (solo/escort × Briarford/Millow/Veywatch).
- `data/dialogue_sq_west_second_bowl.json` — 7 sequences / 44 spoken lines + 1 choice node, 5
  objectives, 8 barks, 8 journal lines, 3 reward strings; `data/quests/sq_west_second_bowl.json` —
  explicit state machine (`not_offered→offered→active→abandoned/complete`), either-order deliveries,
  abandon/re-accept, retirement rule.
- `data/dialogue/triggers_ch1.json` — per-sequence contract: event, location, actors,
  `requires_flags`, `forbids_flags`, `sets_on_finish`, repeat, play window, retire point, skip
  policy. This is exactly the storylet shape (prerequisites + effects) `[Sourced, §20]` and is the
  seed of the state matrix (§5).
- `data/dialogue/voice_knowledge_ch1.json` — per-speaker knows / must-not-know +
  `forbidden_in_ch1_player_text` list (10 terms). The lint list exists; nothing runs it (below).
- `scripts/dialogue.gd` (`DialogueBox`, 614 lines) — playback, choices, skip, `start_line` for
  conditional bundles, `validate_data()` covering duplicate/empty line IDs, missing `next`/choice
  targets, speaker ledger, empty text, reward-kind guard.
- `scripts/ui/dialogue_trigger_registry.gd` (253) — pure gating: requires/forbids/seen for main,
  quest-state gate for side, conditional bundles refused as sequences, fail-closed on missing quest
  state.
- `scripts/quest_second_bowl.gd` (353) — pure state transitions over a save-state dictionary;
  `displayed_objectives()` derives from `delivered_*` bools, never from `objective_index` (correct
  pattern).
- `scripts/save_game.gd` (713) — versioned JSON, atomic write + `.bak`, migration ladder,
  sanitisation with caps, pinned-ID table (`PINNED_IDS`), completion-flag-as-mirror with backfill,
  chapter advance one-way/idempotent, discovered-sanctuary set, world deltas.
- `scripts/ui/journal_codex.gd` (123) — read-only builder; locked entries expose no text; unknown
  unlocked IDs preserved, never dropped.

**What is broken or missing (the QC findings, verified):**

1. **Unreachable by construction.** `scenes/main.tscn` is two lines: an empty `Node3D` named Main.
   No autoloads in `project.godot`. Nothing instantiates `DialogueBox`, the registry,
   `SecondBowlQuest`, `SaveGame`, or any NPC/zone trigger. `NpcDialogueTrigger` and `Sanctuary` are
   still 2D (`Area2D`/`Node2D`, `Vector2` positions) — migration inputs, not 3D wiring.
2. **`flag_region_west_open` has no live writer.** It is required by the Second Bowl offer (data +
   `can_offer()`), pinned in `SaveGame`, and asserted in `autotest.gd`/`playthrough_check.gd` [historical/proposal harnesses — not present as current entry points; real entry is `game/tools/run_blazium.sh`] — but
   those harnesses call methods on a deleted 2D `main.gd` (`_on_dialogue_finished`,
   `_play_main_sequence`, literal call-site greps). In the current tree nothing sets it, so Second
   Bowl can never open. The intended writer is known from the harness assertions: first meal done ⇒
   west opens; boss death/outro explicitly does **not** open it; meal skipped before first viewing ⇒
   no flags, retry offered. That intent lives only in test code for a deleted scene — §5 promotes it
   into the matrix.
3. **One orphaned line** (QC finding) and, structurally, no orphan detection: `validate_data()`
   checks targets exist, never that every line is reachable from a sequence start or a declared
   `start_line` selector. Conditional bundles (progress/abandon lines) are reachable only via
   `select_*_line()` in code — invisible to any data-only check.
4. **Barks unwired.** 8 barks carry a free-text `gate` string ("Alba, after-meal, before offer,
   ch1") — prose, not machine-readable eligibility. No selector, no cooldown, no priority, no
   display surface. `DialogueBox` only validates their speaker/text.
5. **Validator gaps.** No forbidden-terms lint (list exists, unused), no reachability, no flag
   cross-check (read-never-set / set-never-read), no cycle/dead-end check, no budget lint. There is
   no `validate_content.py` in `tools/` at all [proposal name, NOT PRESENT] — only `game/tools/asset_validator.py` exists; run via `game/tools/run_blazium.sh` / `game/tools/proof_ladder.sh`. 56's L2 gate therefore
   has nothing narrative to run.
6. **Dead and drifting state** (found in this audit): `flag_sq_second_bowl_offered` is forbidden-by
   the offer trigger but set by nothing (offered-ness already lives in the quest machine — a second
   copy of one fact, rule 1). `npc_trader_at_briarford` / `npc_repairer_at_briarford` are required
   by the quest data's complete transition and asserted by the old playthrough, but absent from
   `state_schema`, from `SaveGame._validate_quest()` (unknown quest keys are dropped), and from
   `can_start_sequence()` (which checks only `cart_home`) — data, save and code each tell a
   different story about the same gate. `flag_shared_table_set` is set in code but declared in no
   registry. `objective_index` is stored and validated yet correctly never read for display — stored
   derived state, §14 risk.
7. **Journal truthfulness slips** (audit, §9): `JournalCodex.main_quest()` names "Alba's kitchen,
   Briarford" immediately after the boss flag — before Elyra has met Alba or been told her name —
   and tells the player the shrine "knows your shards" on the strength of `flag_ch1_found_done`,
   before the sanctuary beat witnesses it. Small leaks, exactly the class rule 4 exists to catch
   mechanically.

None of this is a writing failure. It is the predictable result of content landing faster than the
integration layer — which is why this Playbook exists and why §15 is a wiring ticket, not a rewrite.

---

## 3. The state model — four kinds of memory, never blurred

Every narrative fact is exactly one of these. Choosing the kind is a design decision recorded in the
registry (§4); moving a fact between kinds later is a save-compat event (§14).

| Kind | Shape | Examples | Rules |
|---|---|---|---|
| **Story flag** | monotonic bool, set once | `flag_elyra_named`, `flag_first_meal_done` | Never unset in normal play. Set by exactly one writer. Read anywhere. |
| **Quest machine** | enum state + sub-bools, one quest | Second Bowl `state`, `delivered_millow`, `pot` | Transitions only via the quest's own functions; dialogue *requests*, machine *decides*. |
| **Ledger** | append-only set of IDs | `seen_dialogue`, `journal_unlocked`, `codex_unlocked`, `discovered_sanctuaries`, sanctuary cleansing (§6.3) | Add-only; membership is the fact; order is presentation only. |
| **Derived** | computed on read | completion mirror flag, displayed objectives, marker target, journal main line | Never authored, never saved as truth; recomputed after load and after every transition. |

Plus two non-kinds that must never leak into save: **session state** (bark cooldowns, current
sequence, prompt target — dies with the app, §10) and **world deltas** (20's streaming persistence;
narrative reads them through flags/ledgers, never as a second story store).

Principles, each `[Proposal]` unless noted:

- **State, not event listening.** A quest written as a line of triggers waits forever for an event
  that already happened `[Sourced, §20]`. Conditions evaluate against current state on accept, on
  load, on zone entry and on relevant change — so pre-completion (killed it yesterday, visited
  early, carried the pot before being asked) is credited, with an acknowledging line where 13 wants
  one.
- **Forward-only main chain.** Main beats move one way; there is no "unhappen" `[Sourced: Horizon
  graph problem, §20]`. If a beat must be undoable, it is not a main beat — model it as quest
  machine or world delta. Death, fast travel and reload never rewind a story flag.
- **Effects are declarative data.** `sets_on_finish`, choice `sets`, quest transition `sets` —
  enumerated in data so tooling can list every state change a conversation can produce `[Sourced,
  §20]`. Arbitrary script side-effects inside dialogue are banned; code *applies* declared effects
  through one applier (§15).
- **Fail closed.** Unknown sequence, missing quest state, retired play window, absent actor: refuse
  with a reason code, change nothing. The registry already does this; it is law for every new gate.
- **Skip is a state transition, not an absence.** Every sequence declares skip semantics in its
  contract (existing vocabulary is good: `allowed_after_first_viewing`,
  `not_before_first_viewing_retry`, `skip_as_defer_never_strands`,
  `apply_on_finish_even_if_skipped`, `single_line_only`). Skipping may set witnessed-flags only
  where the journal summary carries the knowledge (§9); it never grants a reward the scene was the
  proof of, unless the contract says so explicitly.

---

## 4. Flag naming, ownership, lifecycle

### 4.1 Naming grammar `[Proposal]`

Existing names are mostly good; the grammar ratifies them and bans the drift found in §2.6.

```
flag_<scope>_<subject>_<event>     story/world/knowledge flags
state_<quest_id>_complete          derived mirror ONLY (never authored)
npc_<id>_at_<place>                staging facts (quest machine or world delta, §4.3)
seen / journal / codex / sanctuary IDs live in their ledgers, no flag_ prefix
```

- `<scope>` = `ch1`…`ch12`, `region_<name>`, `sq_<quest>`, or a place id. Scope tells a reader when
  the flag retires.
- `<event>` is a witnessed past-tense fact: `_done`, `_seen`, `_named`, `_open`, `_defeated`,
  `_cleansed`. Never an intention (`_should_`), never a UI state (`_shown` belongs in
  `seen_dialogue`), never a negation (`flag_not_met_x` — absence is the false value).
- One fact, one name, forever (13 §7 ID law). Rename = migration ticket (20 mechanism), never a
  find-replace. Retired IDs are never reused.
- Quest-local progress (`delivered_millow`, `pot`) gets **no** global flag. If another system must
  read it, it reads the quest machine through a named query, or the fact is promoted to a flag
  deliberately and the machine stops storing its own copy.

### 4.2 The flag registry — declare before use

One data file (56 owns format; proposal: `data/narrative/flags.json`, generated index nobody
hand-edits per 56) with one row per flag:

| Field | Meaning |
|---|---|
| `id` | exact string, pinned once shipped |
| `kind` | story / world / knowledge / staging / derived-mirror |
| `owner` | role accountable (writer / quest / world / integrator) |
| `writer` | the single sequence, transition or system allowed to set it |
| `readers` | sequences, quests, surfaces, world reactions that read it |
| `default` | always `false` = "not yet happened" for new flags |
| `play_window` / `retire_at` | chapter it may be set in; after that, read-only history |
| `witness` | what Elyra saw/did that makes this true (feeds §9 truthfulness) |
| `save` | persisted / session-only / derived-never-saved |

Lifecycle: **proposed** (in a ticket, not in data) → **declared** (registry row, validator knows it)
→ **live** (writer + ≥1 reader wired) → **retired** (play window closed; still readable, never set
again) → **archived** (no readers; kept in registry so old saves parse, §14). A flag that is
set-never-read or read-never-set at L2 is a defect, not a curiosity — §2.2 and §2.6 are both
instances. The only legal exceptions are declared mirrors and flags whose reader is a future
chapter, marked `reader: future:<chapter>` so the waiver is visible.

### 4.3 Staging facts — where NPCs physically are

"Repairer and trader are at Briarford" is neither story flag nor quest progress; it is world
staging. Rules: staging facts live in the quest machine (if quest-scoped) or world deltas (if
place-scoped), are saved, and are *reconciled on load/zone entry* — the NPC is placed from state,
never the reverse. Speakers never teleport to satisfy a scene (existing trigger-contract rule,
ratified): if staging says the actor is elsewhere, the sequence refuses and the objective/journal
must say something true about waiting or going to them. The §2.6 `npc_*_at_briarford` drift is the
worked failure: pick the quest machine as home, add the fields to `state_schema` + save validation,
and make `can_start_sequence()` check what the data promises — or delete the requirement from data.
Data, save and code must tell one story.

---

## 5. The story state matrix — template and Ch1/West worked example

The matrix is the contract every other artefact derives from: trigger rules, quest gates, journal
lines, bark eligibility, reaction tables, validator expectations, walk-test scenarios. One row per
beat/quest stage; one matrix per chapter, kept with the chapter's data.

### 5.1 Template `[Proposal]`

| Column | Content |
|---|---|
| Beat / stage | sequence or quest-stage ID |
| Entry event | zone / interact / combat / dialogue-finish that offers it |
| Requires | flags + quest state + staging that must hold |
| Forbids | flags that retire or pre-empt it |
| Sets on finish | flags, ledger adds, quest transitions (declarative) |
| Early variant | what plays if the player arrives before Requires (or "refused, reason in fiction: …") |
| Late variant | what plays if arrived after a later beat (aged/retired handling) |
| Skip semantics | per §3 vocabulary |
| Surfaces | objective / journal / bark / marker / codex changes this beat causes |
| Witness | what Elyra learns here (truthfulness source for §9) |

A row with an empty Early or Late cell is unfinished work, not a simplification — in an open world
both cells *will* be exercised.

### 5.2 Worked example — Chapter 1 / West (from audited data)

Main chain (ordered `[Canon]`; requires/forbids/sets from `triggers_ch1.json`, writer column added
by this audit):

| Beat | Requires | Sets | Early / late handling |
|---|---|---|---|
| `ch1_wake` | — (new save) | `flag_ch1_wake_done` | n/a; once |
| `ch1_first_fight` | wake | `flag_ch1_first_fight_done` | arena entry before wake impossible by spawn; fleeing arena: beat stays pending, no flag |
| `ch1_found` | first fight | `flag_ch1_found_done` | meeting Nia/Maren early is the beat itself; solo early-variants retire here |
| `ch1_sanctuary` | found | `flag_dawnbrand_resonance_done` | visiting shrine solo before found: early variant, **no** resonance, no Dawnbrand implication |
| `ch1_naming` | resonance | `flag_elyra_named` | before: Elyra is nameless — journal/objectives must not use "Elyra" as known name (§9) |
| `ch1_boss_intro` | named | — | arena entry pre-naming: refused by diegetic gate or early variant; never intro text |
| `ch1_boss_outro` | named, boss defeated event | `flag_remnant_boss_defeated`, `flag_remnant_boss_outro_done` | death mid-boss: respawn at sanctuary, intro seen, outro pending; **west does not open here** |
| `ch1_briarford` (first meal) | boss outro | `flag_first_meal_done` **+ `flag_region_west_open`** (writer to wire, §15) | early Briarford solo/escort variants; skip-before-viewing = retry, no flags |
| `ch1_close` | first meal | `flag_ch1_close_done`, chapter→2 | Second Bowl unfinished at close: retires per §7, journal/codex persist |
| Early visits ×6 | wake (solo) / found (escort) | `flag_early_<place>[_escort]_seen` only | never set main flags; retire at first meal / chapter close |

Second Bowl (side; opens after `flag_first_meal_done` + `flag_region_west_open`, play window ch1,
ages out at close):

| Stage | Gate | Truthful surfaces |
|---|---|---|
| offer | Alba talk + both flags; defer = re-offer line | no journal entry before accept; bark pool `pre` only |
| active, pot in kitchen | accept choice | objective "Take Alba's pot."; title *Alba's Pot* (ask, not spoil) |
| deliveries either order | pot carried; door/camp interact | both pending objectives shown; done one disappears; progress line selected by (state, delivered count, pot, cart) |
| cart | both delivered | objective "Push the cart back…"; staging: trader with cart, repairer walks road (§4.3) |
| complete | sit interact + cart home + both NPCs present | title becomes *The Second Bowl*; codex + journal unlock once; `flag_shared_table_set` world reaction |
| abandoned | any active point | progress kept, pot returns to kitchen, re-accept resumes; closing journal line, never silent |

Reading the matrix as a checklist exposes the §2 defects mechanically: a Sets cell with no writer
(`flag_region_west_open`), a Requires cell nothing sets (`flag_sq_second_bowl_offered` as forbids),
staging in Requires but not in save (`npc_*_at_briarford`), barks with prose gates instead of matrix
references. That is the point of the artefact.

---

## 6. Open-world order protection

### 6.1 Early visits — arriving before the story does

Every named place and speaking NPC gets an early state designed, not improvised: what Elyra can see,
who will talk, what they will not say, and the in-fiction reason the main beat cannot start (door
barred by custom, person absent, corruption too thick, no name to give at a door — the existing
solo-variant logic is the model). Rules `[Proposal]`:

- Early content sets only `flag_early_*_seen`-class knowledge flags. It never sets, implies or
  spoils a main beat; forbidden-terms lint (§12) runs on early lines with the *earliest* chapter
  list.
- Early variants are written against the knowledge ledger at that moment: pre-`found`, Elyra is
  nameless and alone; escort variants may use Nia/Maren's knowledge, solo variants may not borrow
  it.
- Repeat early visits degrade gracefully: first visit full variant, later visits bark/short line,
  never the full scene on loop, never silence that reads as a bug (42 owns prompt honesty; 66 owns
  the state that decides which line the prompt leads to).
- Fast travel and death-respawn are early-visit generators (§6.4): any arrival path lands in the
  same state evaluation.

### 6.2 Pre/post key-death states

Canon includes deaths that recontextualise regions and relationships (e.g. Nia, end of Ch.3
`[Canon]`; corrupted gods; the finale). For each such death, the matrix gains a **before/after
pair** for every affected surface, authored when the death is authored — not patched after:

- **Speaker retirement:** the dead do not bark, offer, or react. Repeat-visit openers, hub topics
  and rumour lines referencing them switch to post-death variants or retire; validator checks no
  live line's speaker is dead in any state where the line is eligible.
- **Quest integrity:** no active quest may require the dead as giver, recipient or escort (13 §4.5
  fallback recipient). Quests they gated get a botched-with-dignity close or a successor path,
  journal entry included — silent disappearance reads as a bug `[Sourced pattern]`.
- **Knowledge asymmetry:** who knows of the death, who has not heard, who lies about it — rumour
  propagation delays (13 §3.8) are state: `flag_<death>_witnessed` (Elyra), per-settlement
  heard-flags with delay, never universal instant knowledge.
- **Place state:** rooms, stalls, seats, sanctuaries associated with the dead change visibly (empty
  chair, kept place — Second Bowl's shared table is the Ch1-scale rehearsal). World reaction wiring
  §11.
- **No resurrection by system:** respawn, fast travel, reload and chapter replay never restore a
  retired speaker; `seen_dialogue` history remains readable in backlog/journal as memory, clearly
  past.

### 6.3 Sanctuary cleansing ledger

Sanctuaries are respawn + fast-travel points; some are corrupted and must be cleansed, cleansing
restores all functions permanently, at a canon cost `[Canon]`. Narrative state per sanctuary is a
ledger entry, not a flag pile `[Proposal]`:

```
sanctuary_id -> { discovered, cleansed, cleansed_chapter, threatened }
```

- `discovered` gates fast-travel destination (existing save set); `cleansed` gates functions
  (rest/heal/save/skill reset/fast travel origin — exact function list is 20/46 territory; 66 owns
  that the ledger is the single source each function checks).
- A corrupted sanctuary visited early: discoverable as a *place*, not usable as a function, with
  early-variant text that does not explain cleansing before Elyra could know it. Threatened-by-story
  sanctuaries (canon allows story events to threaten them) flip `threatened` by main-beat writer
  only, and every surface (map icon truthfulness is 46's; journal reason is 66's) derives from it.
- Cleansing is monotonic: never un-cleansed by death, travel or update. If canon ever wants
  re-corruption, that is a new ledger field and a matrix revision, not a flag flip.
- Respawn target must always be a discovered, cleansed sanctuary; load-time reconciliation (§14)
  repairs a save that violates this rather than spawning Elyra inside corruption.

### 6.4 Fast-travel bypass — travel is not a story skip

Fast travel is sanctuary→sanctuary, free, discovered-only, until Neonyne signs a change
`[Canon/BOUNDARIES]`. Order-protection rules `[Proposal]` (46 owns UX, 20 owns pipeline):

- Travel changes position only. It sets no story flag, witnesses nothing, discovers nothing en
  route, and cannot satisfy an escort, delivery or "walk the road" objective (pot/cart rules already
  imply this: carried quest items and staging travel by their own rules or the objective stays
  truthfully pending).
- Arrival re-evaluates state exactly like walking in: early variant, bark eligibility, reaction
  table, objective truthfulness. There is no "arrived by menu" state where NPCs know more or less.
- A sanctuary discovered early (before its region's beat) is a valid destination but not a story
  shortcut: the region's early state is what greets Elyra, however she arrives. If a beat requires
  arriving on foot with someone, the matrix says so and travel refuses or the beat stays pending
  with a truthful journal reason — never a silent teleport of the companion to satisfy staging
  (§4.3).
- Death-respawn is fast travel with a cost already paid: same re-evaluation, quest stages persist,
  carried quest items never lost (13 §4.5), escort/defend stages reset to stage start with an
  acknowledging line.

### 6.5 Codex reveal gating

59 decides what may be known by which chapter; 66 enforces it as state:

- Codex entries unlock from witnessed events only (ledger add by the beat that witnesses), never
  from visiting a menu, never late: locked entries stay locked after their play window (existing
  Second Bowl rule, generalised), unlocked stay readable forever as historical text.
- Locked entries expose no title/body (existing builder behaviour, ratified) — a locked title is
  itself a reveal.
- Every codex entry declares `unlock_witness` (flag/beat) and `reveal_ceiling` (chapter); validator
  fails an entry whose text contains terms forbidden at its ceiling (§12) or whose witness flag is
  set after the ceiling chapter.
- Journal is Elyra's memory; codex is the world's record (13 §5.6). Neither may contain the other's
  knowledge: codex must not narrate Elyra's feelings, journal must not explain what she has not
  learned.

---

## 7. Quest state machines

13 §4.5 owns quest design patterns; this section owns the machine contract every quest implements so
surfaces, validator and walk test can treat all quests alike `[Proposal]`.

**Canonical states** (map existing names onto these; Second Bowl already fits): `undiscovered →
rumoured → offered → active(stage) → ready_to_turn_in → complete(outcome)` with side exits
`abandoned` (resumable), `refused` (cooldown/re-offer), `botched` (dignified close), `expired`
(telegraphed only, never main). Rules:

- Transitions are a declared table (from, event, guard, to, sets, sequence) — Second Bowl's
  `transitions` array is the template. Code implements the table; it does not invent transitions.
  Any transition not in the table is refused with a reason code.
- Guards evaluate state, not event history (§3): accept/load/zone-entry re-evaluation credits
  pre-completion and detects botch conditions (giver dead, item destroyed, window closed) at the
  moment they become true, with journal closure — never discovered by the player as a stuck
  objective.
- Objective display derives from sub-state bools (either-order deliveries shown together — existing
  correct pattern). A stored `objective_index` is derived cache at most; if stored, validator checks
  it equals the derived value in every reachable state, or it is deleted from save (§14).
- Rewards grant once, guarded by machine state + `reward_granted`, applied on scene finish
  *including* skip where the contract says so, never on scene start. Reload mid-reward reconciles to
  granted-once.
- Retirement: at play-window close, unfinished side quests transition to `expired`/`botched` with
  journal closure; no late starts, finishes, unlocks or rewards (existing `is_retired` enforcement,
  generalised). Main quests never expire.
- Every state has authored surfaces (§9 four-surface rule): objective, journal, bark/reaction,
  marker eligibility. A state with no truthful objective line is a design bug, not a UI bug.

## 8. Dialogue reachability — every line earnable, every path ends

Dialogue data is a graph: sequences, lines, `next` edges, choice options, conditional bundles
selected by code, bark pools selected by eligibility. Reachability proof covers all five `[Proposal,
Sourced checker pattern §20]`:

- **Sequence reachability:** from new-game state, following requires/ forbids/sets and quest
  transitions, every sequence is fireable in some reachable state, or declared `future:<chapter>` /
  retired. `flag_region_west_open` with no writer fails here — mechanically, before a human playtest
  wastes an hour.
- **Line reachability:** within a sequence, every line is reachable from the start line via
  `next`/choice edges, or is a declared `start_line` target with a named selector function whose
  guard is satisfiable. Conditional bundles (progress/abandon) must declare their selector + guard
  per line in data — prose `when` strings ("active, no delivery, pot carried") become
  machine-readable guards or the line is unverifiable and fails L2. The one orphaned line (QC) is
  this check's first catch.
- **Path termination:** every path ends (`__end__`, choice, or declared loop with exit); cycles
  without a choice or state change fail. Dead ends not marked as endings fail.
- **Guard satisfiability:** no line requires a flag its own sequence forbids; no equality guard on a
  value nothing sets; contradictory guards in one selector reported with both line IDs.
- **Speaker presence:** a line's speaker must be stageable in every state where the line is eligible
  (§4.3, §6.2). Lines for absent or dead speakers fail, however good the writing.
- **Waivers are written, not silent:** unreachable-by-design content (future chapter, cut variant
  kept for reference) carries `waiver: {reason, owner, revisit}` in data; validator reports waived
  items separately so they cannot hide real orphans. Cut content is deleted per master directive
  unless it is licence/canon history — waiver is not an archive.

## 9. Journal, objective and marker truthfulness

The witness rule `[Proposal, enforcing 13 §4.6 + 59 rationing]`: **no surface may state a fact whose
witness flag is unset.** Each objective/journal/marker/bark text declares (in data or matrix) the
witness it depends on; validator cross-checks text against the knowledge ledger, humans check
implication.

- **Names:** before `flag_elyra_named`, surfaces do not call her Elyra as known fact; before meeting
  Alba, no objective names Alba. (Audit §2.7: `main_quest()` violates both patterns — fix by
  deriving from witness flags, adding the missing stage rows for wake/first-fight/ sanctuary/naming
  instead of collapsing them.)
- **Places:** an objective may name a place Elyra has been told of or seen; otherwise it describes
  direction/landmark ("the shrine light, east road" — existing early line is the model). Marker
  precision is 46's; marker *existence* before witness is 66's refusal.
- **Motives and mechanisms:** journal never explains corruption, shards, sanctuaries or people
  beyond witnessed evidence. "Something there knows your shards" before the sanctuary beat is a
  leak, however atmospheric. Suspicions are labelled as whose suspicion (Maren's), never promoted to
  journal fact (59 truth tiers, enforced).
- **Stage rewriting:** every stage change rewrites objective + journal in the same pass (13
  four-surface rule). Stale objective pointing at a completed delivery is a truthfulness defect,
  severity equal to a broken trigger. Derived display (§7) makes staleness structurally hard;
  hand-edited surface text per state makes it inevitable.
- **Skip summary:** skipping a scene writes the journal summary that carries goal/stakes/next action
  (13), and only then may witnessed flags set. A skip that sets flags without summary creates a
  player who "knows" what they never saw — surfaces will lie on their behalf.
- **Resume recap:** on load, recap derives from current machine/flag state (place + person +
  reason), never from stored text. If recap cannot be derived truthfully, the matrix row is
  incomplete.

## 10. Barks — selection mechanics (content stays 13 §3.10 / 47)

Barks are state-triggered, non-blocking, interruptible lines `[Sourced, §20]`. Ch1 has 8 Alba/Elyra
barks with prose gates and no runtime. The mechanism to wire `[Proposal, numbers to tune on
device]`:

- **Eligibility as data:** each bark declares `speaker`, guard (flags + quest state + place + play
  window, machine-readable), `priority` tier (critical info > reactive character > social texture >
  idle flavour), `pool` id, `cooldown_scope`, `expiry`. Prose `gate` strings are migrated to guards
  or the bark fails L2 (§8).
- **Selector:** on trigger (zone entry, proximity, state change — 47 owns when NPCs attempt),
  collect eligible barks for present speakers, drop suppressed contexts (dialogue open, choice
  pending, combat telegraph active, grief beat — 13), pick highest priority, then
  least-recently-heard from a **shuffle bag** per pool (never pure random; bag refills avoiding
  immediate repeat) `[Sourced, §20]`. Specificity wins ties: the bark whose guard matches the most
  facts of the moment (Hades/Valve pattern `[Sourced, §20]`) — e.g. post- completion Alba beats
  generic after-meal Alba.
- **Cooldowns at three scopes** `[Sourced, §20]`: global floor between any two barks,
  per-trigger/per-speaker cooldown, per-line lockout. Text-only display duration scales with
  characters; ≤1 ordinary bark bubble at a time (13). Silence is a valid selector outcome — a pool
  with nothing eligible says nothing, never a fallback generic line that breaks knowledge rules.
- **Memory:** session-only heard-set + last-heard timestamps; not saved (§3). On load, pools
  reshuffle; a bark repeating after reload is acceptable, a bark contradicting state is not.
- **Truthfulness:** barks obey §9 and speaker knowledge (Alba never references shards — existing
  leak guard). Bark eligibility is part of reachability (§8): a bark whose guard is unsatisfiable in
  its play window fails L2 exactly like an orphaned line.
- **Telemetry for tuning:** log bark id/trigger/suppression reason in debug builds; review
  most-heard lines per hour (13 §3.10). Numbers are tuned from that log, not guessed in this file
  `[Unknown until device/playtest]`.

## 11. World-state reactions — wiring

13 §3.8 owns reaction content (witness immediate + specific, settlement delayed + distorted, distant
late/generic/never; per-event budget). 66 owns the wiring contract `[Proposal]`:

- Each major event (beat flag, quest completion, death, cleansing) declares a **reaction table** in
  the matrix: event → audience (witnesses / settlement / region) → delay condition (flag or chapter
  boundary, never wall-clock) → surface (bark pool, repeat-visit opener, journal, place change) →
  expiry.
- Reactions read state; they never write story state. A rumour line may set a `heard` knowledge flag
  for that settlement (§6.2) — that is its only legal write, declared in the registry.
- Place changes (shared table set, cart home, cleansed sanctuary, empty chair) are
  world-delta/staging facts reconciled on zone load from flags/ledger (§4.3), so leaving, dying,
  travelling and reloading all show the same world. A reaction that only exists if the player was
  present when it triggered is a bug.
- Priority when reactions compete: fresh personal consequence > fresh public news > ongoing hardship
  > generic ambient (13); selector (§10) enforces, expiry retires stale reactions so Briarford does
  not congratulate Elyra on the meal in Chapter 4.

---

## 12. Validator spec — narrative checks inside 56's layers

56 owns schemas and the L0–L5 ladder; 66 specifies the narrative checks that run in it. One checker
(proposal: `tools/validate_narrative.py`, stdlib-only, exit 1 with `file: id: code: reason` per
finding `[Sourced pattern, §20]`), plus Autowork data tests for runtime invariants. Known-bad
fixtures must keep failing (56 L2 rule): seed fixtures for orphan line, read-never-set flag,
forbidden term, dead speaker, unsatisfiable bark guard.

| # | Check | Layer | Catches (worked) |
|---|---|---|---|
| V1 | Schema/closed fields, ID grammar, duplicate IDs | L0/L2 | existing `validate_data()` scope, moved earlier |
| V2 | Referential integrity: `next`/choice/sequence/trigger/quest/journal/codex IDs resolve | L2 | existing target checks, extended to triggers + surfaces |
| V3 | Flag registry cross-check: every flag declared; read-never-set, set-never-read, multiple writers, undeclared staging | L2 | `flag_region_west_open` no writer; `flag_sq_second_bowl_offered` dead; `npc_*_at_briarford` undeclared |
| V4 | Reachability: sequences fireable from new-game state; lines reachable or declared `start_line`+selector; bark guards satisfiable in window | L2 | orphaned line; unwired barks; conditional bundles |
| V5 | Termination: dead ends, cycle-no-exit, choice with <2 real options or identical outcomes undeclared | L2 | soft-lock conversations |
| V6 | Guard consistency: requires∩forbids, contradictory selector guards, equality on never-set value | L2 | content that can never appear |
| V7 | Forbidden-terms lint per chapter/play window over **all** player text (dialogue, barks, journal, objectives, codex, reward) | L2 | Ch1 list exists unused; Alba leak guard becomes mechanical |
| V8 | Speaker/knowledge lint: speaker in ledger; per-speaker must-not-know terms; speaker alive + stageable where eligible | L2 | dead/absent speaker lines; knowledge leaks |
| V9 | Witness lint: objective/journal/marker/codex witness flags declared and set no later than the surface's earliest state; name-use before naming/meeting flags | L2 + human | §2.7 journal leaks |
| V10 | Quest machine audit: transition table total (every state×event = transition or explicit refuse), reward-once guard, retirement closure, derived index = derived value | L2 | stuck states, double rewards |
| V11 | Budget lint (13 §7 numbers): line/choice/bark/objective/journal/codex lengths, per-speaker avg words drift | L0 warn / L2 fail | voice collapse, mobile overflow |
| V12 | Save-compat audit: pinned IDs unchanged, new flags default false, retired IDs not reused, mirror fields not authored | L2 | §14 breaks |
| V13 | Counts floor: sequences/lines/barks/journal vs `dialogue_index.json` declared counts | L2 | silent content loss in merge |
| V14 | Runtime invariants in Autowork: gating fail-closed, skip semantics, retirement refusal, mirror sync after load | L2/L4 | code/data drift |
| V15 | Human truthfulness + implication read (maker ≠ checker) | L5 | what lint cannot see: implication, tone, spoiler-by-emphasis |

Error messages must be fixable by the agent who gets them: name the file, ID, code, and the one-line
remedy ("flag X read by Y, written by nothing — declare writer in registry or remove read"). A
validator whose output needs a meeting is a validator that gets bypassed.

## 13. Headless dialogue-walk testing

Static checks prove the graph; the walk proves the runtime honours it `[Sourced: automated path
testing, §20]`. Runs headless in the L2 gate (57 owns pipeline), no rendering, no device.

**Harness shape** `[Proposal]`: instantiate the pure layer only — registry, quest machines, save
state, effect applier — exactly the parts that already exist as `RefCounted`/static logic. Drive it
with scripted event sequences; assert state after each step. The 3D scene is not required and must
not be: if narrative logic needs the scene to test, the logic is in the wrong layer (40).

**Coverage obligations:**

1. **Golden path:** new game → every main beat in order → chapter close; assert flags, journal,
   codex, recap truthfulness at each step.
2. **Every sequence × every choice branch**, including defer/refuse/ abandon/re-accept;
   branch-coverage report lists unvisited lines — must be empty or waived (§8).
3. **Skip matrix:** skip each sequence before first viewing, after viewing, mid-choice; assert §3
   skip semantics per contract.
4. **Order abuse:** early-visit every place solo and escorted; attempt every beat before its
   requires (must refuse with reason, change nothing); fast-travel/death/reload between every pair
   of beats.
5. **Quest abuse:** pre-complete objectives before offer, deliver in both orders, abandon at each
   stage, die carrying quest items, retire unfinished at chapter close, attempt late finish in Ch.2.
6. **Save round-trips:** save/load at every beat boundary and mid-quest stage; assert derived
   surfaces identical after load; load every corpus save (§14) and walk one beat from each.
7. **Random/coverage-guided walks** `[Sourced strategies, §20]` once content exceeds hand-scripting:
   seeded, reproducible, shortest reproducing path reported per failure. Ch1 is small enough for
   exhaustive scripted coverage; adopt random walks when exhaustive stops being honest, and say so
   in the gate report.

Coverage is measured in **states and transitions visited**, not lines heard `[Sourced, §20]`. A walk
that hears every line on one route proves almost nothing about order protection.

## 14. Save compatibility of story state

20 owns format/migration mechanism; these are the narrative rules the mechanism must preserve
`[Proposal, Sourced save patterns §20]`:

- **Save authoritative state only:** flags, quest machines, ledgers, chapter, staging. Derived
  values (mirrors, objectives, recap, marker) recompute on load. Stored derived state that disagrees
  with its source is repaired toward the source, never trusted (existing completion-mirror sync is
  the model; stored `objective_index` should follow it or leave the save).
- **IDs forever:** flag/sequence/quest/journal/codex/sanctuary IDs in a shipped save are pinned
  (existing `PINNED_IDS`); text edits under the same ID are always safe; rename/reuse is a migration
  with a corpus test, never an edit.
- **Additive by default:** new flag = false ("not yet happened"), new quest = undiscovered, new
  ledger = empty. A player mid-chapter when an update lands must not gain witnessed knowledge, lose
  progress, or find a retired quest resurrected. Content added *behind* the player's current beat
  needs an explicit backfill rule (existing Second Bowl journal/codex backfill, chapter-gated, is
  the template) or it waits for new saves — decided in the ticket, not discovered by players.
- **Unknown IDs tolerated:** future/removed IDs in ledgers and quest dicts are preserved sanitised,
  never crash, never silently drop (existing behaviour, ratified). Newer-schema saves refused whole,
  never half-loaded (existing).
- **Reconciliation on load:** after migration, run narrative repair — respawn sanctuary
  discovered+cleansed, staging matches quest state, mirrors resynced, retired quests closed with
  journal entry, chapter consistent with close flags. Repair is logged in debug; silent repair that
  changes story facts is a defect report, not a feature.
- **Corpus:** keep one save per beat boundary per chapter as test fixtures (`test_save_corpus.gd`
  exists — extend it); every schema or content change loads the whole corpus in L2. A save that
  returns OK is not a save that round-trips `[Sourced, §20]` — walk one beat from each corpus save
  (§13.6).

## 15. Integrator wiring checklist — 3D scene

The integrator is the only role that wires narrative into the scene (40 composition root; makers
never self-wire their own content into Main and call it integrated). Ticket sketch first, checklist
after.

### 15.1 Ticket sketch: NAR-INT-1 "Make Ch1 story happen in 3D"

- **Goal:** from new game in `main.tscn`, the full Ch1 main chain + Second Bowl are playable in
  order and out of order, with validator and walk test green. No new writing, no new art.
- **Scope in:** composition root (SaveGame, registry, DialogueBox, quest machines, effect applier,
  bark selector); 3D trigger volumes / interactables emitting declared events (42 contract); NPC
  staging from state; journal/objective/bark surfaces reading derived state; `flag_region_west_open`
  writer on first-meal finish; staging fields into quest schema+save; bark guards as data; validator
  V1–V13; walk harness §13.1–13.6.
- **Scope out:** new sequences, voice, staging polish (55), marker rendering (46), NPC routines
  (47), balance.
- **Acceptance:** NAR gates §17; independent QC plays early-visit, skip-abuse and abandon paths;
  screenshots only if Neonyne asks (master ruling 1), internal capture for visual wiring mandatory.
- **Risks:** 2D trigger/sanctuary scripts are migration inputs — port contracts, not `Vector2` code.
  Deleted-`main.gd` harness assertions are requirements to re-express in the walk test, not code to
  revive.

### 15.2 Wiring checklist `[Proposal]`

- [ ] Composition root owns narrative services; autoloads only if 40
      approves; signals up, calls down; no sibling references.
- [ ] One **effect applier**: dialogue/quest declared effects
      (`sets_on_finish`, choice sets, transitions, ledger adds) applied
      in one place, logged in debug with sequence + flag diff.
- [ ] Every matrix entry event has exactly one emitter in scene
      (zone volume, interactable, combat event, dialogue-finish);
      emitter list diffed against matrix by validator (V2 extension:
      event with no emitter = unreachable beat).
- [ ] Gating evaluated at offer time against live state; refusal shows
      in-fiction reason or honest prompt (42), never silent nothing.
- [ ] Actors staged from state on zone load; absent/dead speaker =
      sequence refuses (§4.3/§6.2), objective stays truthful.
- [ ] Dialogue open/close locks input cleanly; ending dialogue never
      falls through to attack/dash (42 invariant); skip input obeys
      contract semantics.
- [ ] Surfaces (objective chip, journal, codex, bark bubble, marker
      eligibility) all derive from the same state snapshot; no surface
      caches text across a transition.
- [ ] Death/fast-travel/reload paths re-evaluate state (§6.4) and
      re-stage NPCs; carried quest items and staging survive.
- [ ] Save on beat finish + quest transition (20 autosave rules);
      mid-dialogue save restarts at sequence start or skip-via-seen
      (13 §7), never mid-line.
- [ ] Debug overlay (debug builds only): current flags diff, quest
      states, last sequence, bark suppression log — the state-coverage
      tool §13 needs `[Sourced, §20]`.

## 16. Checklists

**Author (writer/quest designer), per beat or quest:**
- [ ] Matrix row complete incl. early/late cells, skip semantics,
      witness, surfaces. [ ] Flags declared in registry before lines
      reference them. [ ] Guards machine-readable; no prose gates.
- [ ] Four surfaces written in same pass. [ ] Knowledge checked against
      speaker ledger + chapter forbidden list. [ ] L0 validator clean.

**Integrator, per chapter:**
- [ ] §15.2 complete; emitter↔matrix diff empty. [ ] Walk harness
      covers new beats incl. order abuse. [ ] Corpus saves added at new
      beat boundaries. [ ] No narrative logic inside scene scripts
      beyond emitting events and staging actors.

**Independent QC (maker never self-QCs):**
- [ ] Play the abuse paths, not the golden path first: early, skip,
      abandon, die, travel, reload, retire. [ ] Read surfaces against
      witness rule with fresh eyes (V15). [ ] Verify gate report claims
      against artefacts, not summaries.

## 17. QC gates — PASS / FAIL / NOT RUN / BLOCKED

All gates **NOT RUN** as of this Playbook (no wired scene, no validator, no walk harness). NOT RUN
is first-class, never omitted (56/58).

| Gate | Criterion | Status |
|---|---|---|
| NAR1 Registry | Every flag/staging fact declared; V3 clean; one writer each | NOT RUN |
| NAR2 Reachability | V4–V6 clean; orphan count 0 or waived in writing | NOT RUN |
| NAR3 Knowledge lint | V7–V9 clean on all player text incl. barks/journal/codex | NOT RUN |
| NAR4 Order protection | Walk §13.4–13.5 green: early/skip/abandon/die/travel/reload/retire | NOT RUN |
| NAR5 Truthfulness | V15 human read: no surface ahead of witness; recap derives | NOT RUN |
| NAR6 Barks | Selector+cooldowns wired; guards satisfiable; suppression log reviewed | NOT RUN |
| NAR7 Save compat | Corpus loads + one-beat walk each; mirrors resync; additive-update test | NOT RUN |
| NAR8 Integration | §15.2 checklist verified in 3D scene by independent QC | NOT RUN |
| NAR9 Chapter close | Retirement closes side content with journal dignity; nothing unlocks late | NOT RUN |

## 18. Anti-patterns (detection test each)

1. **Condition on never-set state.** *Test: V3 read-never-set.* (`flag_region_west_open` today.)
2. **Two writable copies of one fact.** *Test: grep the fact; >1 writer or a flag duplicating quest
   state.* (`flag_sq_second_bowl_offered`.)
3. **Event-listener quest.** *Test: pre-complete the objective before offer; stage must credit or
   acknowledge.*
4. **Prose gate.** *Test: guard is a sentence, not data.* (Bark `gate` strings; conditional-line
   `when` strings.)
5. **Orphan/waiver hiding.** *Test: V4 report; waivers without owner or revisit date.*
6. **Surface ahead of witness.** *Test: V9 + read journal at each beat boundary asking "how does
   Elyra know this?"*
7. **Teleporting speaker.** *Test: staging says elsewhere, scene plays anyway.*
8. **Skip sets knowledge without summary.** *Test: skip first viewing; journal must carry
   goal/stakes or flags must not set.*
9. **Stored derived truth.** *Test: corrupt the mirror/index in a save; load must repair toward
   source.*
10. **Silent refusal / silent botch.** *Test: attempt gated beat, kill giver; player must see
    in-fiction reason or closing journal entry.*
11. **Universal instant knowledge.** *Test: distant NPC reacts to an event same-scene with no rumour
    delay state.*
12. **Dead speaker, live line.** *Test: V8 across pre/post-death states.* 13. **Fast travel as story
skip.** *Test: travel past an escort/delivery
    beat; objective must stay truthfully pending.*
14. **Validator theatre.** *Test: seed a known-bad fixture; L2 must go red. Green that cannot go red
    proves nothing.*
15. **Golden-path-only testing.** *Test: coverage report by states/ transitions, not lines heard.*

## 19. Open decisions

Each decided via ticket + recorded in matrix/registry, not filled by drift. Canon/identity items go
to Neonyne; the rest are studio calls.

- Flag registry file format/location with 56 (JSON vs generated index); whether `triggers_ch1.json`
  folds into the matrix or stays separate.
- `npc_*_at_briarford`: quest-machine fields (proposal §4.3) vs world deltas; and whether
  complete-gate checks them or data drops them.
- Delete `flag_sq_second_bowl_offered` vs give it a writer — proposal: delete, quest state already
  says it (save-compat check first: it was never set, so no shipped save can contain it true).
- Bark numbers (cooldowns, pool sizes, display duration) — tune from telemetry on device
  `[Unknown]`; Ch1 pool of 8 may need variants or lower trigger frequency (13 §3.10).
- Fast-travel origin rule (46 §8.1 anywhere-safe vs sanctuary-only) — Neonyne decision already open
  in 20/46; 66 works under either.
- Sanctuary function list per cleansing state (with 20/46/21) and threatened-sanctuary narrative
  beats per chapter.
- Which key deaths get full pre/post surface pairs vs speaker-retirement only (cost call per
  chapter, with 13/59).
- Random-walk adoption point (§13.7) and coverage floor per chapter.
- Debug overlay scope vs 40/57 tooling; never in release builds.

## 20. Sources (researched 2026-12-27, own-wording synthesis)

Narrative/quest state design: https://gamedesign.gg/articles/branching-dialogue-systems/ ·
https://gamedevsuperpowers.com/lessons/quests-and-objectives/ ·
https://falcon.so/resources/game-design/narrative-design ·
https://www.zachsimms.com/game-dev/design/open-world/ ·
https://gamedesignerx.com/blog/quests-that-aren-t-errands-a-structure-kit-for-objective-design ·
https://aevon.ink/blog/quest-design-narrative-designers

Storylets / quality-based narrative:
https://emshort.blog/2017/05/25/mailbag-high-agency-narrative-systems/ ·
https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf

Reactive dialogue reference (Hades):
https://www.christi-kerr.com/post/how-the-dialogue-system-in-hades-rewards-failure ·
https://teemo.dev/game-design/hades/systems/narrative-theme-and-worldbuilding/

Validation / testing: https://ai.szolotov.com/plugins/gamedev/game-narrative-graph-check/ ·
https://pulsegeek.com/articles/qa-branching-dialogue-and-quest-logic/ · https://storybonsai.com/

Barks:
https://gamedesignerx.com/blog/barks-that-don-t-wear-out-budgets-cooldowns-and-priority-for-reactive-dialogue
· https://learn.sharebox.app/storytelling-in-games/2-3/ ·
https://pulsegeek.com/articles/dialogue-barks-timing-and-cooldown-best-practices/

Save compatibility: https://ignarts.dev/blog/save-system-versioning ·
https://bugnet.io/blog/debugging-save-corruption-across-versions ·
https://regiellis.github.io/godot-mcp-go/docs/guides/save-systems/llm.txt

Local (audited read-only): `gdd-canon.md`, BOUNDARIES.md, Playbooks 13/20/40/42/46/56/59,
`Eclipsia-Godot/data/` (dialogue, triggers, voice/knowledge, Second Bowl quest),
`scripts/dialogue.gd`, `scripts/quest_second_bowl.gd`, `scripts/save_game.gd`,
`scripts/ui/dialogue_trigger_registry.gd`, `scripts/ui/journal_codex.gd`, `scenes/main.tscn`. No
signup/spend/publish. Gates NAR1–NAR9 NOT RUN.
