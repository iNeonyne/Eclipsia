# 66 — Narrative Systems Integration: Flags, Order Protection, Reachability

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Narrative state correctness: flags, order protection, reachability proof, witness rule. 56 owns schemas, 40 code craft. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = roles/04 + roles/11 + roles/13; unblock = body evidence.

**66 resolution:** Setup/payoff rows live in canon §36.5, governance in [65](65-branching-consequence-endings.md) §5, epilogue staging in 65 §§8/9; §6.3 sanctuary cleansing ledger is state data only, not the payoff ledger. Corvin lives (canon §14.2/§25.5/§36.1) — flags must encode alive/waystation, never dead. Canon §36.4/§36.6 state law governs where this file's earlier audit wording differs.

**Citation status (2026-12-28):** pre-trim source URLs were stripped and not retained. The named Horizon claim is re-verified and cited in §20. Every other `[Sourced, §20]` label in this file is **unverifiable practitioner synthesis** — do not quote it as sourced until re-verified per 44.

## 1. Verdict in one page

Eclipsia's Chapter 1 narrative *data* is unusually disciplined for its stage — trigger contract with requires/forbids/sets, early-visit variants, a voice/knowledge ledger with a forbidden-terms list, a quest state machine with either-order objectives, save-side mirrors and retirement rules.

1. **One registry, one writer, one truth per fact** `[Proposal]`. Every flag is declared once (owner, writer, readers, default, lifecycle) before any line references it. A fact lives in exactly one place — quest machine, flag, or ledger — and every other surface *derives* from it. Mirrors (completion flag, objective index) are computed, never authored.
2. **Order protection is authored, not hoped for** `[Canon structure, Proposal method]`. Open world + ordered main chain means every place, NPC and sanctuary exists in at least three story states: *before* its beat (early visit), *at* its beat, *after* its beat — plus pre/post key-death states for anyone whose death recontextualises a region.
3. **Reachability is proved by machine, not by playing one route** `[Sourced, §20]`. A branching story is a program; the routes nobody played hold the defects. Static graph checks (unreachable, orphan, read-never-set, set-never-read, dead end, cycle-no-exit) plus a headless dialogue walk over every sequence × choice × skip path are L2 gates, not polish.
4. **Surfaces tell only witnessed truth** `[Proposal, from 13/59]`. Journal, objective, bark, marker and codex are all *claims about what Elyra knows*. Each claim must trace to a witnessed event flag.
5. **State survives everything the player does** `[Canon loop, Proposal rules]`: death-to-sanctuary, fast travel, save/reload, app kill, chapter retirement, and a game update. If a transition can strand a quest, duplicate a reward, resurrect a speaker, or unlock a codex entry late, the matrix row for that transition is unfinished.
**Chapter 1 scope:** wire what exists before writing more. The 15 main sequences, 7 side sequences, 8 barks and Second Bowl machine need an integrator (§15), a validator (§12) and a walk test (§13) — in that order. New regions/chapters reuse the same matrix; nothing in this file is Ch1-only except the worked example.

## 2. Current state — HEAD reality (2026-12-28, HEAD 6dff073, read-only)

Verified against HEAD files only (dirty worktree ignored); nothing
was run for this update, so no PASS is claimed here — proof stays
NOT RUN until a named gate runs. Status words matter: **wired**
code exists, **unproven** behaviour, **NOT RUN** proof.

**What exists at HEAD:**

- `game/data/dialogue_ch1_main.json` (paths in this bullet are `game/`-relative) — 15 sequences; `data/dialogue_sq_west_second_bowl.json` — 7 sequences, 5 objectives, 8 barks, 9 journal entries, 3 reward strings; `data/quests/sq_west_second_bowl.json` state machine; `data/dialogue/triggers_ch1.json` per-sequence requires/forbids/sets contract; `data/dialogue/voice_knowledge_ch1.json` speaker ledger + forbidden-terms list.
- `scripts/dialogue.gd` (`DialogueBox`, 998 lines at HEAD), `scripts/ui/dialogue_trigger_registry.gd` (341), `scripts/quest_second_bowl.gd` (705), `scripts/save_game.gd` (1038), `scripts/ui/journal_codex.gd` (123).
- **Wired, not unreachable:** `scenes/main.tscn` is a real 3D main scene (`scripts/main_3d.gd`, 2510 lines) whose `_wire_systems()` instantiates SaveGame, SecondBowlQuest and DialogueBox and connects dialogue signals. The old "empty Node3D, nothing instantiates anything" audit is superseded.
- `flag_region_west_open`: canon requires it written **atomically with the first meal** (boss/outro never sets it) `[Canon §36.6]`, and §5.2/§15.1 below encode that writer. Any other writer (e.g. in Second Bowl quest code) is a divergence for the game integrator to remove, not a supersession — this Playbook does not verify game code, and route order remains a reachability-gate question, NOT RUN here.

**Still open / NOT RUN (do not quote as PASS):**

1. Reachability/orphan proof: no verified forbidden-terms lint run, flag cross-check (read-never-set / set-never-read), cycle/dead-end check or budget lint is evidenced at HEAD; `validate_content.py` remains a proposal name, not a present entry point.
2. Bark eligibility, journal truthfulness and skip-transaction behaviour need the §12/§13 validator + walk test; existence of wiring code is not proof any sequence is reachable, ordered or witnessed correctly.
3. Any earlier line-count/sequence-count claim not re-verified above is historical (2026-12-27 audit) and must be re-counted before quoting.

## 3. The state model — four kinds of memory, never blurred

Every narrative fact is exactly one of these. Choosing the kind is a design decision recorded in the registry (§4); moving a fact between kinds later is a save-compat event (§14).

| Kind | Shape | Examples | Rules |
|---|---|---|---|
| **Story flag** | monotonic bool, set once | `flag_elyra_named`, `flag_first_meal_done` | Never unset in normal play. Set by exactly one writer. Read anywhere. |
| **Quest machine** | enum state + sub-bools, one quest | Second Bowl `state`, `delivered_millow`, `pot` | Transitions only via the quest's own functions; dialogue *requests*, machine *decides*. |
| **Ledger** | append-only set of IDs | `seen_dialogue`, `journal_unlocked`, `codex_unlocked`, `discovered_sanctuaries`, sanctuary cleansing (§6.3) | Add-only; membership is the fact; order is presentation only. |
| **Derived** | computed on read | completion mirror flag, displayed objectives, marker target, journal main line | Never authored, never saved as truth; recomputed after load and after every transition. |

Plus two non-kinds that must never leak into save: **session state** (bark cooldowns, current sequence, prompt target — dies with the app, §10) and **world deltas** (20's streaming persistence; narrative reads them through flags/ledgers, never as a second story store).

- **State, not event listening.** A quest written as a line of triggers waits forever for an event that already happened `[Sourced, §20]`. Conditions evaluate against current state on accept, on load, on zone entry and on relevant change — so pre-completion (killed it yesterday, visited early, carried the pot before being asked) is credited, with an acknowle…
- **Forward-only main chain.** Main beats move one way; there is no "unhappen" `[Sourced: Horizon graph problem, §20]`. If a beat must be undoable, it is not a main beat — model it as quest machine or world delta. Death, fast travel and reload never rewind a story flag.
- **Effects are declarative data.** `sets_on_finish`, choice `sets`, quest transition `sets` — enumerated in data so tooling can list every state change a conversation can produce `[Sourced, §20]`. Arbitrary script side-effects inside dialogue are banned; code *applies* declared effects through one applier (§15).
- **Fail closed.** Unknown sequence, missing quest state, retired play window, absent actor: refuse with a reason code, change nothing. The registry already does this; it is law for every new gate.
- **Skip is a state transition, not an absence.** Every sequence declares skip semantics in its contract (existing vocabulary is good: `allowed_after_first_viewing`, `not_before_first_viewing_retry`, `skip_as_defer_never_strands`, `apply_on_finish_even_if_skipped`, `single_line_only`).

## 4. Flag naming, ownership, lifecycle

### 4.1 Naming grammar `[Proposal]`

Existing names are mostly good; the grammar ratifies them and bans naming drift (§2 current-state audit).

```
flag_<scope>_<subject>_<event>     story/world/knowledge flags
state_<quest_id>_complete          derived mirror ONLY (never authored)
npc_<id>_at_<place>                staging facts (quest machine or world delta, §4.3)
seen / journal / codex / sanctuary IDs live in their ledgers, no flag_ prefix
```

- `<scope>` = `ch1`…`ch12`, `region_<name>`, `sq_<quest>`, or a place id. Scope tells a reader when the flag retires.
- `<event>` is a witnessed past-tense fact: `_done`, `_seen`, `_named`, `_open`, `_defeated`, `_cleansed`. Never an intention (`_should_`), never a UI state (`_shown` belongs in `seen_dialogue`), never a negation (`flag_not_met_x` — absence is the false value).
- One fact, one name, forever (13 §7 ID law). Rename = migration ticket (20 mechanism), never a find-replace. Retired IDs are never reused.
- Quest-local progress (`delivered_millow`, `pot`) gets **no** global flag. If another system must read it, it reads the quest machine through a named query, or the fact is promoted to a flag deliberately and the machine stops storing its own copy.
### 4.2 The flag registry — declare before use

One data file (56 owns format; proposal: `data/narrative/flags.json`, generated index nobody hand-edits per 56) with one row per flag:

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

Lifecycle: **proposed** (in a ticket, not in data) → **declared** (registry row, validator knows it) → **live** (writer + ≥1 reader wired) → **retired** (play window closed; still readable, never set again) → **archived** (no readers; kept in registry so old saves parse, §14).

### 4.3 Staging facts — where NPCs physically are

"Repairer and trader are at Briarford" is neither story flag nor quest progress; it is world staging. Rules: staging facts live in the quest machine (if quest-scoped) or world deltas (if place-scoped), are saved, and are *reconciled on load/zone entry* — the NPC is placed from state, never the reverse.

## 5. The story state matrix — template and Ch1/West worked example

The matrix is the contract every other artefact derives from: trigger rules, quest gates, journal lines, bark eligibility, reaction tables, validator expectations, walk-test scenarios. One row per beat/quest stage; one matrix per chapter, kept with the chapter's data.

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

A row with an empty Early or Late cell is unfinished work, not a simplification — in an open world both cells *will* be exercised.

### 5.2 Worked example — Chapter 1 / West (from audited data)

Main chain (ordered `[Canon]`; requires/forbids/sets from `triggers_ch1.json`, writer column added by this audit):

| Beat | Requires | Sets | Early / late handling |
|---|---|---|---|
| `ch1_wake` | — (new save) | `flag_ch1_wake_done` | n/a; once |
| `ch1_first_fight` | wake | `flag_ch1_first_fight_done` | arena entry before wake impossible by spawn; fleeing arena: beat stays pending, no flag |
| `ch1_found` | first fight | `flag_ch1_found_done` | meeting Nia/Maren early is the beat itself; solo early-variants retire here |
| `ch1_sanctuary` | found | `flag_dawnbrand_resonance_done` | visiting shrine solo before found: early variant, **no** resonance, no Dawnbrand implication |
| `ch1_naming` | resonance | `flag_elyra_named` | before: Elyra is nameless — journal/objectives must not use "Elyra" as known name (§9) |
| `ch1_boss_intro` | named | — | arena entry pre-naming: refused by diegetic gate or early variant; never intro text |
| `ch1_boss_outro` | named, boss defeated event | `flag_remnant_boss_defeated`, `flag_remnant_boss_outro_done` | death mid-boss: respawn at sanctuary, intro seen, outro pending; **no traversal/region gate changes here (D28 no borders)** |
| `ch1_briarford` (first meal) | boss outro | `flag_first_meal_done` **+ `flag_region_west_open`** atomically `[Canon §36.6]` — story-state flag only: D28 open soft gating, it must never gate traversal, region load, or streaming eligibility | early Briarford variants set early-seen flags only; skip-before-viewing = retry, no flags; Alba public-tier, no shards/origin lines |
| `ch1_close` | first meal + Nia's want witnessed + Seraphine trace on Second Bowl's first errand `[Canon §36.2]` | `flag_ch1_close_done`, chapter→2 | Second Bowl unfinished at close: Ch.1 text retires (`play_window: ch1`), quest state/table/cart persist, completion waits for a later chapter's authorised aged pass `[Canon §31.3]` — never expired/botched; journal records the light only as "unknown" |
| Early visits ×6 | wake (solo) / found (escort) | `flag_early_<place>[_escort]_seen` only | never set main flags; retire at first meal / chapter close |

Second Bowl (side; offer unlocks after `flag_first_meal_done` + `flag_region_west_open` story flags — quest-offer gating only, D28: traversal/load stay open — play window ch1, ages out at close):

| Stage | Gate | Truthful surfaces |
|---|---|---|
| offer | Alba talk + both flags; defer = re-offer line | no journal entry before accept; bark pool `pre` only |
| active, pot in kitchen | accept choice | objective "Take Alba's pot."; title *Alba's Pot* (ask, not spoil) |
| deliveries either order | pot carried; door/camp interact | both pending objectives shown; done one disappears; progress line selected by (state, delivered count, pot, cart) |
| cart | both delivered | objective "Push the cart back…"; staging: trader with cart, repairer walks road (§4.3) |
| complete | sit interact + cart home + both NPCs present | title becomes *The Second Bowl*; codex + journal unlock once; `flag_shared_table_set` world reaction |
| abandoned | any active point | progress kept, pot returns to kitchen, re-accept resumes; closing journal line, never silent |

## 6. Open-world order protection

### 6.1 Early visits — arriving before the story does

Every named place and speaking NPC gets an early state designed, not improvised: what Elyra can see, who will talk, what they will not say, and the in-fiction reason the main beat cannot start (door barred by custom, person absent, corruption too thick, no name to give at a door — the existing solo-variant logic is the model). Rules `[Proposal]`:

- Early content sets only `flag_early_*_seen`-class knowledge flags. It never sets, implies or spoils a main beat; forbidden-terms lint (§12) runs on early lines with the *earliest* chapter list.
- Early variants are written against the knowledge ledger at that moment: pre-`found`, Elyra is nameless and alone; escort variants may use Nia/Maren's knowledge, solo variants may not borrow it.
- Repeat early visits degrade gracefully: first visit full variant, later visits bark/short line, never the full scene on loop, never silence that reads as a bug (42 owns prompt honesty; 66 owns the state that decides which line the prompt leads to).
- Fast travel and death-respawn are early-visit generators (§6.4): any arrival path lands in the same state evaluation.
### 6.2 Pre/post key-death states

Canon includes deaths that recontextualise regions and relationships (e.g. Nia, end of Ch.3 `[Canon]`; corrupted gods; the finale). For each such death, the matrix gains a **before/after pair** for every affected surface, authored when the death is authored — not patched after:

- **Speaker retirement:** the dead do not bark, offer, or react. Repeat-visit openers, hub topics and rumour lines referencing them switch to post-death variants or retire; validator checks no live line's speaker is dead in any state where the line is eligible.
- **Quest integrity:** no active quest may require the dead as giver, recipient or escort (13 §4.5 fallback recipient). Quests they gated get a botched-with-dignity close or a successor path, journal entry included — silent disappearance reads as a bug `[Sourced pattern]`.
- **Knowledge asymmetry:** who knows of the death, who has not heard, who lies about it — rumour propagation delays (13 §3.8) are state: `flag_<death>_witnessed` (Elyra), per-settlement heard-flags with delay, never universal instant knowledge.
- **Place state:** rooms, stalls, seats, sanctuaries associated with the dead change visibly (empty chair, kept place — Second Bowl's shared table is the Ch1-scale rehearsal). World reaction wiring §11.
- **No resurrection by system:** respawn, fast travel, reload and chapter replay never restore a retired speaker; `seen_dialogue` history remains readable in backlog/journal as memory, clearly past.
### 6.3 Sanctuary cleansing ledger

Sanctuaries are respawn + fast-travel points; some are corrupted and must be cleansed at authored beats, cleansing restores all functions permanently `[Canon §16]`. There is no per-cleansing canon cost: each authored cleansing is a permanent anchor that lowers the finale absorption load, and optional cleansing lowers mechanical load only, never story outcome `[Canon §24.11, §28.9]`. Before its chapter a sanctuary cannot be cleansed in fiction (sealed/anchored) and the ledger counts authored cleansings only `[Canon §36.4]`. Narrative state per sanctuary is a ledger entry, not a flag pile `[Proposal]`:

```
sanctuary_id -> { discovered, cleansed, cleansed_chapter, threatened }
```

- `discovered` gates fast-travel destination (existing save set); `cleansed` gates functions (rest/heal/save/skill reset/fast travel origin — exact function list is 20/46 territory; 66 owns that the ledger is the single source each function checks).
- A corrupted/sealed sanctuary visited early: discoverable as a *place*, not usable as a function and **not a fast-travel destination until cleansed**, with early-variant text that does not explain cleansing before Elyra could know it; early visits set only `flag_early_*_seen`. Threatened-by-story sanctuaries (canon allows story events to threaten them) flip `threatened` by main-beat writer only, and every surface (map icon truthfulness is 46's; objective/journal/bark follow §9) reflects the threatened state until the authored resolution beat.
- Cleansing is monotonic: never un-cleansed by death, travel or update. If canon ever wants re-corruption, that is a new ledger field and a matrix revision, not a flag flip.
- Respawn target must always be a discovered, cleansed sanctuary; load-time reconciliation (§14) repairs a save that violates this rather than spawning Elyra inside corruption.
### 6.4 Fast-travel bypass — travel is not a story skip

Fast travel is free and discovered-only; origin rule (strict sanctuary→sanctuary vs anywhere-safe→sanctuary) is **BLOCKED on 46-Q1** (Neonyne) — interim build assumes strict sanctuary→sanctuary, flag-supported for (B) per 46 §8.1. Order-protection rules `[Proposal]` (46 owns UX, 20 owns pipeline):

- Travel changes position only. It sets no story flag, witnesses nothing, discovers nothing en route, and cannot satisfy an escort, delivery or "walk the road" objective (pot/cart rules already imply this: carried quest items and staging travel by their own rules or the objective stays truthfully pending).
- Arrival re-evaluates state exactly like walking in: early variant, bark eligibility, reaction table, objective truthfulness. There is no "arrived by menu" state where NPCs know more or less.
- A sanctuary discovered early (before its region's beat) is a destination only once cleansed/authored-open, and never a story shortcut: the region's early state is what greets Elyra, however she arrives. The closed East high pass stays closed to fast travel until Kaizhar's terms reopen it in Ch.10 `[Canon §36.4]` — discovered-only is necessary, not sufficient.
- Death-respawn is fast travel with a cost already paid: same re-evaluation, quest stages persist, carried quest items never lost (13 §4.5), escort/defend stages reset to stage start with an acknowledging line.
### 6.5 Codex reveal gating

59 decides what may be known by which chapter; 66 enforces it as state:

- Codex entries unlock from witnessed events only (ledger add by the beat that witnesses), never from visiting a menu, never late: locked entries stay locked after their play window (existing Second Bowl rule, generalised), unlocked stay readable forever as historical text.
- Locked entries expose no title/body (existing builder behaviour, ratified) — a locked title is itself a reveal.
- Every codex entry declares `unlock_witness` (flag/beat) and `reveal_ceiling` (chapter); validator fails an entry whose text contains terms forbidden at its ceiling (§12) or whose witness flag is set after the ceiling chapter.
- Journal is Elyra's memory; codex is the world's record (13 §5.6). Neither may contain the other's knowledge: codex must not narrate Elyra's feelings, journal must not explain what she has not learned.

## 7. Quest state machines

13 §4.5 owns quest design patterns; this section owns the machine contract every quest implements so surfaces, validator and walk test can treat all quests alike `[Proposal]`.

**Canonical states** (map existing names onto these; Second Bowl already fits): `undiscovered → rumoured → offered → active(stage) → ready_to_turn_in → complete(outcome)` with side exits `abandoned` (resumable), `refused` (cooldown/re-offer), `suspended-aged` (play-window text retired, finishable only under a later aged pass — Second Bowl `[Canon §31.3]`), `botched` (dignified close), `expired` (only where canon marks a quest expirable, never main). Rules:

- Transitions are a declared table (from, event, guard, to, sets, sequence) — Second Bowl's `transitions` array is the template. Code implements the table; it does not invent transitions. Any transition not in the table is refused with a reason code.
- Guards evaluate state, not event history (§3): accept/load/zone-entry re-evaluation credits pre-completion and detects botch conditions (giver dead, item destroyed, window closed) at the moment they become true, with journal closure — never discovered by the player as a stuck objective.
- Objective display derives from sub-state bools (either-order deliveries shown together — existing correct pattern). A stored `objective_index` is derived cache at most; if stored, validator checks it equals the derived value in every reachable state, or it is deleted from save (§14).
- Rewards grant once, guarded by machine state + `reward_granted`, applied on scene finish *including* skip where the contract says so, never on scene start. Reload mid-reward reconciles to granted-once.
- Retirement: at play-window close, a quest's *text* retires with its play window. What happens to the quest follows canon per quest: Second Bowl suspends — state/table/cart persist, no Ch.1 lines/barks/notices on late completion or Ch.9 revisit, finishing waits for that chapter's authorised aged pass `[Canon §31.3]`. Only a quest canon marks expirable transitions to `expired`/`botched` with journal closure; never generalise expiry over a finishable-later quest. Main quests never expire.
- Every state has authored surfaces (§9 four-surface rule): objective, journal, bark/reaction, marker eligibility. A state with no truthful objective line is a design bug, not a UI bug.

## 8. Dialogue reachability — every line earnable, every path ends

Dialogue data is a graph: sequences, lines, `next` edges, choice options, conditional bundles selected by code, bark pools selected by eligibility. Reachability proof covers all five `[Proposal, Sourced checker pattern §20]`:

- **Sequence reachability:** from new-game state, following requires/ forbids/sets and quest transitions, every sequence is fireable in some reachable state, or declared `future:<chapter>` / retired. `flag_region_west_open` with no writer fails here — mechanically, before a human playtest wastes an hour.
- **Line reachability:** within a sequence, every line is reachable from the start line via `next`/choice edges, or is a declared `start_line` target with a named selector function whose guard is satisfiable.
- **Path termination:** every path ends (`__end__`, choice, or declared loop with exit); cycles without a choice or state change fail. Dead ends not marked as endings fail.
- **Guard satisfiability:** no line requires a flag its own sequence forbids; no equality guard on a value nothing sets; contradictory guards in one selector reported with both line IDs.
- **Speaker presence:** a line's speaker must be stageable in every state where the line is eligible (§4.3, §6.2). Lines for absent or dead speakers fail, however good the writing.
- **Waivers are written, not silent:** unreachable-by-design content (future chapter, cut variant kept for reference) carries `waiver: {reason, owner, revisit}` in data; validator reports waived items separately so they cannot hide real orphans. Cut content is deleted per contract §1 / BOUNDARIES unless it is licence/canon history — waiver is not an archive.

## 9. Journal, objective and marker truthfulness

The witness rule `[Proposal, enforcing 13 §4.6 + 59 rationing]`: **no surface may state a fact whose witness flag is unset.** Each objective/journal/marker/bark text declares (in data or matrix) the witness it depends on; validator cross-checks text against the knowledge ledger, humans check implication.

- **Names:** before `flag_elyra_named`, surfaces do not call her Elyra as known fact; before meeting Alba, no objective names Alba. (§9 witness rule: `main_quest()` violates both patterns — fix by deriving from witness flags, adding the missing stage rows for wake/first-fight/ sanctuary/naming instead of collapsing them.)
- **Places:** an objective may name a place Elyra has been told of or seen; otherwise it describes direction/landmark ("the shrine light, east road" — existing early line is the model). Marker precision is 46's; marker *existence* before witness is 66's refusal.
- **Motives and mechanisms:** journal never explains corruption, shards, sanctuaries or people beyond witnessed evidence. "Something there knows your shards" before the sanctuary beat is a leak, however atmospheric. Suspicions are labelled as whose suspicion (Maren's), never promoted to journal fact (59 truth tiers, enforced).
- **Stage rewriting:** every stage change rewrites objective + journal in the same pass (13 four-surface rule). Stale objective pointing at a completed delivery is a truthfulness defect, severity equal to a broken trigger. Derived display (§7) makes staleness structurally hard; hand-edited surface text per state makes it inevitable.
- **Skip summary:** skipping a scene writes the journal summary that carries goal/stakes/next action (13), and only then may witnessed flags set. A skip that sets flags without summary creates a player who "knows" what they never saw — surfaces will lie on their behalf.
- **Resume recap:** on load, recap derives from current machine/flag state (place + person + reason), never from stored text. If recap cannot be derived truthfully, the matrix row is incomplete.

## 10. Barks — selection mechanics (content stays 13 §3.10 / 47)

Barks are state-triggered, non-blocking, interruptible lines `[Sourced, §20]`. Ch1 has 8 Alba/Elyra barks with prose gates and no runtime. The mechanism to wire `[Proposal, numbers to tune on device]`:

- **Eligibility as data:** each bark declares `speaker`, guard (flags + quest state + place + play window, machine-readable), `priority` tier (critical info > reactive character > social texture > idle flavour), `pool` id, `cooldown_scope`, `expiry`. Prose `gate` strings are migrated to guards or the bark fails L2 (§8).
- **Selector:** on trigger (zone entry, proximity, state change — 47 owns when NPCs attempt), collect eligible barks for present speakers, drop suppressed contexts (dialogue open, choice pending, combat telegraph active, grief beat — 13), pick highest priority, then least-recently-heard from a **shuffle bag** per pool (never pure random; bag refills only when exhausted or eligibility changes).
- **Cooldowns at three scopes** `[Sourced, §20]`: global floor between any two barks, per-trigger/per-speaker cooldown, per-line lockout. Text-only display duration scales with characters; ≤1 ordinary bark bubble at a time (13).
- **Memory:** session-only heard-set + last-heard timestamps; not saved (§3). On load, pools reshuffle; a bark repeating after reload is acceptable, a bark contradicting state is not.
- **Truthfulness:** barks obey §9 and speaker knowledge (Alba never references shards — existing leak guard). Bark eligibility is part of reachability (§8): a bark whose guard is unsatisfiable in its play window fails L2 exactly like an orphaned line.
- **Telemetry for tuning:** log bark id/trigger/suppression reason in debug builds; review most-heard lines per hour (13 §3.10). Numbers are tuned from that log, not guessed in this file `[Unknown until device/playtest]`.

## 11. World-state reactions — wiring

13 §3.8 owns reaction content (witness immediate + specific, settlement delayed + distorted, distant late/generic/never; per-event budget). 66 owns the wiring contract `[Proposal]`:

- Each major event (beat flag, quest completion, death, cleansing) declares a **reaction table** in the matrix: event → audience (witnesses / settlement / region) → delay condition (flag or chapter boundary, never wall-clock) → surface (bark pool, repeat-visit opener, journal, place change) → expiry.
- Reactions read state; they never write story state. A rumour line may set a `heard` knowledge flag for that settlement (§6.2) — that is its only legal write, declared in the registry.
- Place changes (shared table set, cart home, cleansed sanctuary, empty chair) are world-delta/staging facts reconciled on zone load from flags/ledger (§4.3), so leaving, dying, travelling and reloading all show the same world. A reaction that only exists if the player was present when it triggered is a bug.
- Priority when reactions compete: fresh personal consequence > fresh public news > ongoing hardship > generic ambient (13); selector (§10) enforces, expiry retires stale reactions so Briarford does not congratulate Elyra on the meal in Chapter 4.

## 12. Validator spec — narrative checks inside 56's layers

56 owns schemas and the L0–L5 ladder; 66 specifies the narrative checks that run in it. One checker (proposal: `tools/validate_narrative.py`, stdlib-only, exit 1 with `file: id: code: reason` per finding `[Sourced pattern, §20]`), plus Autowork data tests for runtime invariants.

| # | Check | Layer | Catches (worked) |
|---|---|---|---|
| V1 | Schema/closed fields, ID grammar, duplicate IDs | L0/L2 | existing `validate_data()` scope, moved earlier |
| V2 | Referential integrity: `next`/choice/sequence/trigger/quest/journal/codex IDs resolve | L2 | existing target checks, extended to triggers + surfaces |
| V3 | Flag registry cross-check: every flag declared; read-never-set, set-never-read, multiple/wrong writers, undeclared staging | L2 | `flag_region_west_open` written anywhere but the first-meal transition; dead `flag_sq_second_bowl_offered` reappearing; `npc_*_at_briarford` undeclared |
| V4 | Reachability: sequences fireable from new-game state; lines reachable or declared `start_line`+selector; bark guards satisfiable in window | L2 | orphaned line; unwired barks; conditional bundles |
| V5 | Termination: dead ends, cycle-no-exit, choice with <2 real options or identical outcomes undeclared | L2 | soft-lock conversations |
| V6 | Guard consistency: requires∩forbids, contradictory selector guards, equality on never-set value | L2 | content that can never appear |
| V7 | Forbidden-terms lint per chapter/play window over **all** player text (dialogue, barks, journal, objectives, codex, reward) | L2 | Ch1 list exists unused; Alba leak guard becomes mechanical |
| V8 | Speaker/knowledge lint: speaker in ledger; per-speaker must-not-know terms; speaker alive + stageable where eligible | L2 | dead/absent speaker lines; knowledge leaks |
| V9 | Witness lint: objective/journal/marker/codex witness flags declared and set no later than the surface's earliest state; name-use before naming/meeting flags | L2 + human | §9 journal leaks |
| V10 | Quest machine audit: transition table total (every state×event = transition or explicit refuse), reward-once guard, retirement closure, derived index = derived value | L2 | stuck states, double rewards |
| V11 | Budget lint (13 §7 numbers): line/choice/bark/objective/journal/codex lengths, per-speaker avg words drift | L0 warn / L2 fail | voice collapse, mobile overflow |
| V12 | Save-compat audit: pinned IDs unchanged, new flags default false, retired IDs not reused, mirror fields not authored | L2 | §14 breaks |
| V13 | Counts floor: sequences/lines/barks/journal vs `dialogue_index.json` declared counts | L2 | silent content loss in merge |
| V14 | Runtime invariants in Autowork: gating fail-closed, skip semantics, retirement refusal, mirror sync after load | L2/L4 | code/data drift |
| V15 | Human truthfulness + implication read (maker ≠ checker) | L5 | what lint cannot see: implication, tone, spoiler-by-emphasis |

Error messages must be fixable by the agent who gets them: name the file, ID, code, and the one-line remedy ("flag X read by Y, written by nothing — declare writer in registry or remove read"). A validator whose output needs a meeting is a validator that gets bypassed.

## 13. Headless dialogue-walk testing

Static checks prove the graph; the walk proves the runtime honours it `[Sourced: automated path testing, §20]`. Runs headless in the L2 gate (57 owns pipeline), no rendering, no device.

**Harness shape** `[Proposal]`: instantiate the pure layer only — registry, quest machines, save state, effect applier — exactly the parts that already exist as `RefCounted`/static logic. Drive it with scripted event sequences; assert state after each step.

1. **Golden path:** new game → every main beat in order → chapter close; assert flags, journal, codex, recap truthfulness at each step.
2. **Every sequence × every choice branch**, including defer/refuse/ abandon/re-accept; branch-coverage report lists unvisited lines — must be empty or waived (§8).
3. **Skip matrix:** skip each sequence before first viewing, after viewing, mid-choice; assert §3 skip semantics per contract.
4. **Order abuse:** early-visit every place solo and escorted; attempt every beat before its requires (must refuse with reason, change nothing); fast-travel/death/reload between every pair of beats.
5. **Quest abuse:** pre-complete objectives before offer, deliver in both orders, abandon at each stage, die carrying quest items, close Ch.1 unfinished (text retires, state persists), attempt late finish in Ch.2 without an aged pass (must refuse truthfully, not expire the quest).
6. **Save round-trips:** save/load at every beat boundary and mid-quest stage; assert derived surfaces identical after load; load every corpus save (§14) and walk one beat from each.
7. **Random/coverage-guided walks** `[Sourced strategies, §20]` once content exceeds hand-scripting: seeded, reproducible, shortest reproducing path reported per failure. Ch1 is small enough for exhaustive scripted coverage; adopt random walks when exhaustive stops being honest, and say so in the gate report.

## 14. Save compatibility of story state

20 owns format/migration mechanism; these are the narrative rules the mechanism must preserve `[Proposal, Sourced save patterns §20]`:

- **Save authoritative state only:** flags, quest machines, ledgers, chapter, staging. Derived values (mirrors, objectives, recap, marker) recompute on load. Stored derived state that disagrees with its source is repaired toward the source, never trusted (existing completion-mirror sync is the model).
- **IDs forever:** flag/sequence/quest/journal/codex/sanctuary IDs in a shipped save are pinned (existing `PINNED_IDS`); text edits under the same ID are always safe; rename/reuse is a migration with a corpus test, never an edit.
- **Additive by default:** new flag = false ("not yet happened"), new quest = undiscovered, new ledger = empty. A player mid-chapter when an update lands must not gain witnessed knowledge, lose progress, or find a retired quest resurrected.
- **Unknown IDs tolerated:** future/removed IDs in ledgers and quest dicts are preserved sanitised, never crash, never silently drop (existing behaviour, ratified). Newer-schema saves refused whole, never half-loaded (existing).
- **Reconciliation on load:** after migration, run narrative repair — respawn sanctuary discovered+cleansed, staging matches quest state, mirrors resynced, suspended-aged quests kept suspended (not closed), chapter consistent with close flags. Repair is logged in debug; silent repair that changes story facts is a defect report, not a feature.
- **Corpus:** keep one save per beat boundary per chapter as test fixtures (`test_save_corpus.gd` exists — extend it); every schema or content change loads the whole corpus in L2. A save that returns OK is not a save that round-trips `[Sourced, §20]` — walk one beat from each corpus save (§13.6).

## 15. Integrator wiring checklist — 3D scene

The integrator is the only role that wires narrative into the scene (40 composition root; makers never self-wire their own content into Main and call it integrated). Ticket sketch first, checklist after.

### 15.1 Ticket sketch: NAR-INT-1 "Make Ch1 story happen in 3D"

- **Goal:** from new game in `main.tscn`, the full Ch1 main chain + Second Bowl are playable in order and out of order, with validator and walk test green. No new writing, no new art.
- **Scope in:** composition root (SaveGame, registry, DialogueBox, quest machines, effect applier, bark selector); 3D trigger volumes / interactables emitting declared events (42 contract); NPC staging from state; journal/objective/bark surfaces reading derived state; `flag_region_west_open` writer on first-meal finish;
- **Scope out:** new sequences, voice, staging polish (55), marker rendering (46), NPC routines (47), balance.
- **Acceptance:** NAR gates §17; independent code QC plays early-visit, skip-abuse and abandon paths; screenshots only if Neonyne asks (master ruling 1), internal capture for visual wiring mandatory.
- **Risks:** 2D trigger/sanctuary scripts are migration inputs — port contracts, not `Vector2` code. Deleted-`main.gd` harness assertions are requirements to re-express in the walk test, not code to revive.
### 15.2 Wiring checklist `[Proposal]`

- [ ] Composition root owns narrative services; autoloads only if 40 approves; signals up, calls down; no sibling references.
- [ ] One **effect applier**: dialogue/quest declared effects (`sets_on_finish`, choice sets, transitions, ledger adds) applied in one place, logged in debug with sequence + flag diff.
- [ ] Every matrix entry event has exactly one emitter in scene (zone volume, interactable, combat event, dialogue-finish); emitter list diffed against matrix by validator (V2 extension: event with no emitter = unreachable beat).
- [ ] Gating evaluated at offer time against live state; refusal shows in-fiction reason or honest prompt (42), never silent nothing.
- [ ] Actors staged from state on zone load; absent/dead speaker = sequence refuses (§4.3/§6.2), objective stays truthful.
- [ ] Dialogue open/close locks input cleanly; ending dialogue never falls through to attack/dash (42 invariant); skip input obeys contract semantics.
- [ ] Surfaces (objective chip, journal, codex, bark bubble, marker eligibility) all derive from the same state snapshot; no surface caches text across a transition.
- [ ] Death/fast-travel/reload paths re-evaluate state (§6.4) and re-stage NPCs; carried quest items and staging survive.
- [ ] Save on beat finish + quest transition (20 autosave rules); mid-dialogue save restarts at sequence start or skip-via-seen (13 §7), never mid-line.
- [ ] Debug overlay (debug builds only): current flags diff, quest states, last sequence, bark suppression log — the state-coverage tool §13 needs `[Sourced, §20]`.

## 16. Checklists

**Author (writer/quest designer), per beat or quest:**

- [ ] Matrix row complete incl. early/late cells, skip semantics, witness, surfaces. [ ] Flags declared in registry before lines reference them. [ ] Guards machine-readable; no prose gates.
- [ ] Four surfaces written in same pass. [ ] Knowledge checked against speaker ledger + chapter forbidden list. [ ] L0 validator clean.
**Integrator, per chapter:**

- [ ] §15.2 complete; emitter↔matrix diff empty. [ ] Walk harness covers new beats incl. order abuse. [ ] Corpus saves added at new beat boundaries. [ ] No narrative logic inside scene scripts beyond emitting events and staging actors.
- [ ] Play the abuse paths, not the golden path first: early, skip, abandon, die, travel, reload, retire. [ ] Read surfaces against witness rule with fresh eyes (V15). [ ] Verify gate report claims against artefacts, not summaries.

## 17. QC gates — PASS / FAIL / NOT RUN / BLOCKED
**Gates (2026-12-28): NOT RUN;** owner = roles/04 + roles/11 + roles/13; checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

All gates **NOT RUN** as of this Playbook (wiring existence is §2's audit claim; no validator or walk harness proof is evidenced here). NOT RUN is first-class, never omitted (56/58).

| Gate | Criterion | Status |
|---|---|---|
| NAR1 Registry | Every flag/staging fact declared; V3 clean; one writer each | NOT RUN |
| NAR2 Reachability | V4–V6 clean; orphan count 0 or waived in writing | NOT RUN |
| NAR3 Knowledge lint | V7–V9 clean on all player text incl. barks/journal/codex | NOT RUN |
| NAR4 Order protection | Walk §13.4–13.5 green: early/skip/abandon/die/travel/reload/retire | NOT RUN |
| NAR5 Truthfulness | V15 human read: no surface ahead of witness; recap derives | NOT RUN |
| NAR6 Barks | Selector+cooldowns wired; guards satisfiable; suppression log reviewed | NOT RUN |
| NAR7 Save compat | Corpus loads + one-beat walk each; mirrors resync (DEFERRED leg: additive-update test — no shipped chapter) | NOT RUN |
| NAR8 Integration | §15.2 checklist verified in 3D scene by independent code QC | NOT RUN |
| NAR9 Chapter close (DEFERRED — first chapter close/retirement) | Play-window text retires; Second Bowl suspends for an aged pass with state/table/cart intact; no Ch.1 text or codex unlocks late | NOT RUN |

## 18. Anti-patterns (detection test each)

1. **Condition on never-set / wrong-writer state.** *Test: V3 read-never-set + writer check.* (`flag_region_west_open` must be written atomically with the first meal, canon §36.6 — any other writer fails.)
2. **Two writable copies of one fact.** *Test: grep the fact; >1 writer or a flag duplicating quest state.* (`flag_sq_second_bowl_offered`.)
3. **Event-listener quest.** *Test: pre-complete the objective before offer; stage must credit or acknowledge.*
4. **Prose gate.** *Test: guard is a sentence, not data.* (Bark `gate` strings; conditional-line `when` strings.)
5. **Orphan/waiver hiding.** *Test: V4 report; waivers without owner or revisit date.*
6. **Surface ahead of witness.** *Test: V9 + read journal at each beat boundary asking "how does Elyra know this?"*
7. **Teleporting speaker.** *Test: staging says elsewhere, scene plays anyway.*
8. **Skip sets knowledge without summary.** *Test: skip first viewing; journal must carry goal/stakes or flags must not set.*
9. **Stored derived truth.** *Test: corrupt the mirror/index in a save; load must repair toward source.*
10. **Silent refusal / silent botch.** *Test: attempt gated beat, kill giver; player must see in-fiction reason or closing journal entry.*
11. **Universal instant knowledge.** *Test: distant NPC reacts to an event same-scene with no rumour delay state.*
12. **Dead speaker, live line.** *Test: V8 across pre/post-death states.* 13. **Fast travel as story skip.** *Test: travel past an escort/delivery beat; objective must stay truthfully pending.*
14. **Validator theatre.** *Test: seed a known-bad fixture; L2 must go red. Green that cannot go red proves nothing.*
15. **Golden-path-only testing.** *Test: coverage report by states/ transitions, not lines heard.*

## 19. Open decisions

Each decided via ticket + recorded in matrix/registry, not filled by drift. Canon/identity items go to Neonyne; the rest are studio calls.

- Flag registry file format/location with 56 (JSON vs generated index); whether `triggers_ch1.json` folds into the matrix or stays separate.
- Resolved by canon §36.6, not open: dead `flag_sq_second_bowl_offered` removed (quest state is the one home); `npc_trader/repairer_at_briarford` belong in quest schema, save defaults and validator whitelist with cart-home backfill. Remaining work is integrator implementation + proof, owned outside this file.
- Bark numbers (cooldowns, pool sizes, display duration) — tune from telemetry on device `[Unknown]`; Ch1 pool of 8 may need variants or lower trigger frequency (13 §3.10).
- Fast-travel origin rule: BLOCKED on 46-Q1 (Neonyne, 46 §8.1); §6.4 interim = strict sanctuary→sanctuary. 66 state rules hold under either origin.
- Sanctuary function list per cleansing state (with 20/46/21) and threatened-sanctuary narrative beats per chapter.
- Which key deaths get full pre/post surface pairs vs speaker-retirement only (cost call per chapter, with 13/59).
- Random-walk adoption point (§13.7) and coverage floor per chapter.
- Debug overlay scope vs 40/57 tooling; never in release builds.

## 20. Sources

Restored verifiable citation (re-checked 2026-12-28; own-wording synthesis in body):
- Szczepański, Leszek (Guerrilla Games). "Building Non-linear Narratives in Horizon: Zero Dawn", GDC 2017 — quest graph of verb-driven steps, opening/closing graph parts, undo/time-travel problem: https://www.guerrilla-games.com/media/News/Files/GDC2017_Szczepanski_BuildingNonLinearNarrativesInHorizonZeroDawn.pdf

**Unverifiable remainder:** the other pre-trim sources (19 URLs, 2026-12-27) were stripped and not retained. `[Sourced, §20]` claims not covered above are labelled unverifiable practitioner synthesis (see Citation status, §1) — re-verify before quoting (44).
