# 65 — Branching, Consequence & Endings: Choice Architecture for a Fixed Story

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
> **Summary card:** Branching strategy, long-range payoff ledger, endings/epilogue design. 13 owns choice classes, 20 save format.
> **NOT RUN owner:** roles/02 + roles/13. **Unblock:** payoff ledger adopted; save-compat proof with 20/68.

Researched 2026-12-27. Direction: Eclipsia is a **3D isometric, pixel-textured, dark-fantasy action RPG, mobile-only Android**
(Neonyne locks 2026-12-27), Blazium 0.9.149, agent studio, Chapter 1 (Briarford/West) first, ordered main-quest chain inside an
open world, 12-chapter working outline, text dialogue only. Canon (`../story/gdd-canon.md`) is story/design
truth, the master directive is process authority, Neonyne's latest direction wins over both. **This Playbook invents no canon**
— it is the system for deciding where player choice may bend an authored story, how consequences are remembered across chapters,
and how the one authored ending is staged and varied without becoming several endings. Excluded, never researched here:
localization, accessibility, marketing, monetization.

**Numbering note:** parallel batch renumbered weather to 72; this file keeps 65, indexed/routed/BOUNDARIES-owned and studio-synced 2026-12-27.

**Labels:** `[Canon]` locked in gdd-canon/BOUNDARIES · `[Sourced]` supported by a cited source in §22 · `[Proposal]` Eclipsia
recommendation/threshold, not measured · `[Unknown]` deliberately open — do not fill silently. Certainty: moderate for
practitioner structure theory (Short, Ashwell via Short) and developer interviews (Kasavin, CD Projekt Red quest staff); low for
SEO/AI-template design blogs — used here for cost-shape intuition only, never as authority, never copied verbatim.
Reference-game facts are from the cited secondary sources, not from playing the games in this session.

**Boundaries — who owns what.** This Playbook owns **long-range branching strategy**: where divergence is allowed across the
whole 12-chapter arc, payoff-ledger governance (setup/payoff debt across chapters), ending and epilogue design, replay/new-game+
stance, and the cost accounting that decides whether a branch earns its keep. It does **not** re-own: choice classes,
consequence tiers T0–T3, dialogue craft, quest failure/refusal patterns at quest scale (**13** §2.3, §3.5, §4.5 — 65 spends the
budget 13 defines, across chapters), truth tiers/reveal rationing/canon governance (**59** — 65 decides what the player may
*change*, 59 decides what is *true* and when it may be known), save format/slots/autosave mechanics (**20** — 65 states which
consequence facts must survive a save, 20 decides how), data schemas/stable IDs/validation (**56** — 65 states ledger fields and
invariants, 56 stores and checks them), cutscene staging mechanics (**55**), boss design (**18**), analytics implementation
(**23** — 65 owns interpretation of choice data). One-line test: **13 = the choice in the scene; 65 = the choice in the arc; 59
= the truth under both.** Summarise + link, never a second table of another owner's numbers (BOUNDARIES rule 3).

---

## 1. Verdict in one page

Eclipsia's story is already decided where it matters most, and that is a strength to design *with*, not a problem to branch
around. Canon states it twice: "The main story is fixed and authored. There are no player-choice branching storylines" (§1.3)
and, after the open-world pivot, "fixed authored main story with no branching endings" (§30) `[Canon]`. The player does not
choose whether Nia dies, whether Corvin lives, or how the world is saved. The player chooses **how Elyra inhabits those facts**
— what she accepts, refuses, protects first, says or leaves unsaid, and which optional accounts she closes — and the game owes
her visible memory of those choices. That is the whole branching strategy: **one spine, many remembered textures, a small number
of real local outcomes, zero alternate endings.**

Five rules carry most of the weight:

1. **Consequence is not divergence** `[Sourced]`. Branching is different paths; consequence is the path taken shaping what
   happens later, and the two are bought separately. A flag read three chapters later costs lines; a divergent chapter costs a
   second chapter. Eclipsia buys consequence generously and divergence almost never (§3, §12).
2. **A consequence must be perceptible, attributable, and costly** `[Sourced, practitioner synthesis]`: the player sees it,
   connects it to their decision, and something was foreclosed. A payoff nobody notices, or notices without knowing why, is
   budget spent on nothing — the linking line is the work (§5).
3. **Every promise is ledgered or it is cut** `[Proposal]`. Review found no setup/payoff ledger exists yet, and Chapter 1 ships
   only two choice nodes, one of them a false single-option menu (§2). From now on a T1+ choice (13's tiers) without a named
   payoff scene, deadline chapter, and owner does not merge (§5).
4. **One authored ending, variant epilogue** `[Canon + Proposal]`. The ending order is locked (§2); what varies is the
   epilogue's *composition* — who is at the table, which letters arrive, which optional accounts were closed — never the fate of
   Elyra, Aevon, the entity, or the crystals. Variant epilogue is the best cost-to-perceived-agency shape available to a small
   team `[Sourced]` (§8).
5. **Refusal and failure are authored stances, not error states** `[Canon + Proposal]`. Elyra's arc is a weapon learning to
   choose; her refusals (of mimicry, of Vexara, of killing Corvin) are the story. Player refusal/failure must rhyme with that:
   noticed, remembered, fail-forward, never a silent lock or a reload tax (§7).

**Chapter 1 scope:** fix the choice floor, not the ceiling. Naming acceptance becomes an enacted verb or an honest two-beat
choice (§13); Second Bowl carries the chapter's one real consequential choice; every flag set in Ch.1 enters the ledger with a
payoff deadline (§14). No Ch.1 choice may gate, reorder, or soften a canon beat.

---

## 2. Canon locks this system works inside

Summary only — `gdd-canon.md` wins; do not re-table beyond this.

- **Fixed spine, no branching storylines/endings** `[Canon §1.3, §30]`. Ordered main-quest chain in a freely explored open
  world; exploration order/route/pace are the player's, story order is not. Chapter count is a working outline (12 chapters, 3
  arcs), not a hard limit — budgets in §14 are per-chapter shapes that survive chapters merging or splitting.
- **Nia dies at the end of Chapter 3**, shielding Elyra from a corrupted dragon-like monster (Ashwing, §25.8), because Elyra has
  not regained all her power; the entity first notices Elyra then `[Canon]`. **Not branchable, not preventable, not softened by
  optional play.** Optional scenes deepen grief; they never gate or avert it (13 §3.7 states the same rule at scene scale).
- **Corvin lives** `[Canon §25.5]`. Elyra defeats Father Corvin in Ch.9 and does not kill him; Selene strips his office and
  confines him to a road waystation. No player option kills, spares-as-mercy- menu, or redeems him; the non-kill is Elyra's
  authored act, and the epilogue measure is fixed: he is not at the table, a waystation bowl is left for him by others.
- **Ending order is fixed** `[Canon §15.3–15.5]`: Elyra kills/frees Aevon (already dead, consciousness trapped in the
  entity-controlled corpse; the kill removes the anchor) → uses remaining crystal power to absorb and destroy the world's
  corruption, pushing the entity back beyond reality → only then loses all powers and the crystals → lives a quiet life helping
  people, keeping the name **Elyra**. The creator reveal (Aevon created her, told by Aevon) happens in the finale and nowhere
  earlier (59 owns reveal rationing; 65 adds only: no choice may leak, accelerate, or branch around it).
- **Maren lives into the epilogue** with a corrupted arm/hand and lost healing magic, learning plant/herbal healing `[Canon]`.
  Permanent visible cost; no choice cures him.
- **Boss answers vary by design** `[Canon §25, §28]`: protect a person/place (Ch.2 Gate-Widow, Cinder Halo shielding Nia), sever
  anchors rather than kill (Ch.4 Thornmother lives), hold ground then move (Ch.6 Drowned Counterweight), endure/refuse with **no
  boss** (Ch.8 Echo trial), plus authored kills where canon says so (Ashkar Ch.10, Thalor Ch.11). The variation is in the *verb
  the fight teaches*, not in player-selected outcomes (§4.4).
- **Enacted choice is already canon at the arc's hinge** `[Canon §25.9]`: Ch.11 "serve, then open" — no menu, no branch; Elyra
  cooks, serves, sits, eats, then opens the Threnos heart gate herself. This is the template for Eclipsia's biggest choices:
  performed, not selected (§4.3).
- **No post-credits scene** `[Canon §15.5]`. "The game ends as her journey begins." Any replay/NG+ design must respect that the
  ending is an ending (§10).

### 2.1 The one open canon disagreement: epilogue geography

Flagged, **not resolved here** `[Unknown]`:

- Canon §15.5 (Neonyne, 2026-12-26) has Elyra after the ending **travelling beyond the post-exodus kingdoms and capitals**,
  helping ordinary people, beginning "a new journey with her own purpose" — with Threnos becoming a memorial/garden and repaired
  road/bridge that pilgrims and mixed families visit.
- The later story bible material (§24–§25, §28) stages a **settled** quiet life: Garden Rows memorial garden as the chosen home,
  a shared/communal table (Maren, Alba, Selene, Jun/Sol present; Vey on the road, Corvin at his waystation), "travelling-alone
  ending deleted everywhere," Briarford grave visited, not duplicated.

These can be reconciled (a home she leaves from and returns to; a journey that begins after a settled epilogue) or one can
supersede the other — but that ruling is a canon decision for Neonyne/ coordinator, recorded in canon, not a Playbook inference.
Until it lands, §9 designs the epilogue around a **geography slot**: the beat sequence (meal, table, work, name) is identical
either way; only the final staging (departure vs. remaining) and the map state differ. No asset, level, or line may hard-code
one reading before the ruling. Open decision D1 (§21).

### 2.2 Current-state audit (why this file exists)

- **No setup/payoff ledger exists** `[Review finding]`. 13 §3.5 names the ledger; nothing yet implements it as a governed
  artefact with owners and deadlines. §5 is that governance.
- **Chapter 1 has two choice nodes** (main dialogue + Second Bowl), and the main one — `ch1_naming_choice` in
  `data/dialogue_ch1_main.json` — is a **single-option menu** ("Accept the name") `[Checked in data, 2026-12-27]`. Canon §25.7
  intends acceptance as the player verb; a one-item menu is the worst of both forms (§13.2). Fix specified in §14.
- No ending/epilogue variant matrix, no choice budget per chapter, no cost model, and no telemetry interpretation rules existed.
  §§8, 12, 14, 16 supply them as proposals.

---

## 3. First principles

### 3.1 Branching ≠ consequence ≠ agency

Three different goods, bought at three different prices `[Sourced]`:

- **Branching** — the content graph diverges. Cost grows multiplicatively: ten binary choices fully diverged need ~2,047 scenes
  and 1,024 endings; nobody writes that, AAA included. Even AAA can truly branch in only a handful of places.
- **Consequence** — state recorded at the choice is read later: a line, a bark, a changed stall, an empty chair, a letter in the
  epilogue. Cost grows additively, one payoff at a time. This is where Eclipsia spends.
- **Agency** — the player's felt sense that their decision shaped something recognisable. Agency is a perception problem, not a
  simulation problem: consequence the player never observes, or observes without attributing it to themselves, buys no agency at
  any price.

Corollary for an agent studio: agents generate fluent branch text cheaply, which makes divergence *look* affordable. It is not.
The cost is never the lines; it is every downstream state other quests must check, every permutation QA must walk, every save
shape that must migrate, and every payoff a future agent must remember to write. Fluency hides the bill; §12 itemises it.

### 3.2 The three tests every consequential choice must pass

`[Sourced synthesis; Proposal as Eclipsia gate]`

1. **Perceptible.** The player can see/hear the difference without a wiki, a second playthrough, or a "will remember that" toast
   substituting for the difference itself.
2. **Attributable.** The payoff names or shows its cause ("the bowl you left," not generic warmth). The longer the delay, the
   more explicit the link must be; a consequence landing twenty hours later with nothing linking it back reads as random
   world-state.
3. **Costly.** Something was foreclosed — time, trust, safety, knowledge, another person's help. A choice that only gains is
   collection, not decision. Options differ in *kind* of cost (13 §2.3), never good-reward vs. bad-reward; an obviously correct
   option is a fake dilemma and buys nothing.

A choice failing test 1 or 2 is downgraded to expressive (immediate reaction only) or cut. A choice failing test 3 is re-costed
or cut.

### 3.3 Expressive vs. consequential — the real budget split

13 §3.5 owns the choice classes (expressive / informational / tactical / consequential / silence-refusal) and their required
payoffs; 65 owns the arc-level split `[Proposal]`:

- **Expressive choices are the volume layer.** Who Elyra is becoming — terse or curious, accepts food or deflects, answers to
  "El" or not — shown in immediate reaction and remembered in texture. They are cheap, they are where most players will feel "my
  Elyra," and they must never be dressed up as consequential. Honest expressive choice is not fake choice (§13).
- **Consequential choices are the scarce layer.** Trust granted or withheld, mercy, disclosure, refusal, an optional account
  closed or left open. Each one creates ledger debt (§5) and QA permutations (§12). Scarcity is what makes them legible: if
  every conversation is consequential, none of them register.
- **The ratio is the design** `[Proposal]`: roughly 4–6 expressive or informational nodes per consequential node on the main
  path (§14). A chapter that inverts this will either bankrupt QA or train players to stop reading choices — both observed
  failure modes of dialogue-tree-heavy games `[Sourced]`.

Elyra-specific constraint: she is an authored person with a fixed arc (cold/reserved → expressive, chooses her own purpose
`[Canon §2.3]`), not a blank avatar. Expressive options must all be lines *this* Elyra could say at *this* chapter; a cruelty
option she would never take is not agency, it is a characterisation bug with a menu attached. The player's freedom is in
emphasis, timing, attention, and a bounded set of real decisions — the same freedom the Ch.11 enacted choice gives: she *will*
open the gate; the player performs feeding people first.

### 3.4 Visibility beats magnitude

`[Sourced]` Fifty small visible consequences manufacture more perceived agency than four endings, because a player experiences
exactly one ending but accumulates agency — or its absence — across every hour before it. Delayed callbacks are
disproportionately impactful for their cost *when attributed*: an NPC referencing the specific thing you did, by name, converts
a cheap flag into a felt consequence. Budget therefore flows top-heavy toward acknowledgment (barks, repeat-visit openers,
journal wording, rumour) and only then toward structural divergence. 13 §3.8 owns settlement-scale reaction tables; §6 here owns
how those reactions persist, decay, and travel across chapters.

---

## 4. Choice architecture for a mostly-linear authored story

### 4.1 The shape: spine + foldback + state

Eclipsia's structure, named so agents stop reinventing it `[Proposal, from Sourced patterns]`:

- **Spine** — ordered main-quest chain, canon beats, no divergence, no reordering, no skipping by choice.
  Branch-and-bottleneck's bottlenecks are the chapter beats themselves.
- **Foldback (diamond)** — a choice diverges for a scene or a quest stage, then reconverges at the next spine beat with
  *different state*: who trusts Elyra, what a town believes, what she knows. The diamond is the workhorse for consequential
  choice; the state difference, not the path difference, is the product.
- **Hub** — town/companion topics in any order (13 §3.6 owns topic states). Hubs buy exploration-of-people at bounded cost.
- **State/quality layer** — content selected by what is true (flags, relationship stages, world state), in the
  quality-based/salience-based sense `[Sourced, Short]`: barks, repeat-visit openers, rumour lines, epilogue vignettes. This is
  where long-range consequence lives without a tree.
- **Enacted verbs** — §4.3.
- **Route/order freedom** — the open world itself: which sanctuary first, which optional boss, when to return. Order is a choice
  surface with real consequence (pre-completion credit, rumour timing, who has heard of her) and near-zero writing cost if
  quests evaluate against world state (13 §4.5). Design for it; do not accidentally punish it.

Explicitly rejected shapes: pure branching tree (combinatorial explosion), parallel routes through main chapters (two second
halves), sorting-hat early divergence, endgame time-cave of graded endings. Each is named here so a future proposal must argue
against this section, not rediscover the cost in production.

### 4.2 Where divergence is allowed, by layer

`[Proposal]` Divergence budget descends as canon weight ascends:

| Layer | Divergence allowed | Example shape |
|---|---|---|
| Main spine beats | None | Nia dies; Corvin lives; ending order |
| Main quest approach | Tactical only | Route, form, order of objectives; same beat |
| Companion/relationship | Texture + access | Stage reached, scene variant, epilogue presence form |
| Side quests | Local outcome (13 T2) | Quest ends differently; town state changes |
| Optional content | Full local outcome | Ashwing closed or left open `[Canon §25.8]` |
| Epilogue | Composition only | Table, letters, vignettes (§8) |

The table's logic: the closer a choice sits to a canon lock, the more its consequence must move *sideways* (texture, knowledge,
relationship, world state) instead of *forward* (different plot).

### 4.3 Enacted choice — Eclipsia's signature form

Canon already chose this at the hinge (Ch.11 serve-then-open) and at the naming (acceptance as verb, §25.7). Generalise it
`[Proposal]`:

- A big decision is staged as **sustained ordinary verbs** — carry, serve, sit, eat, mend, stay, walk away, lower shards —
  performed by the player in the world, not picked from a menu. The choice is legible because the alternative (not doing it,
  doing it in the other order, leaving) is physically available.
- Enacted choices need a **refusal path that is also enacted**: the player can set the bowl down and leave, and the scene
  notices. If the verb is mandatory and uninterruptible, it is a cutscene with extra input — honest as a cutscene, dishonest as
  a choice (§13).
- Enacted choice is how fixed beats stay *chosen*: Elyra will refuse the mimicry, will not kill Corvin, will open the gate. The
  player performs the refusal/non-kill/opening. Authorship and agency stop competing because they operate on different axes:
  canon owns *what*, the player owns *the doing of it* and everything around it.
- Cost note: enacted beats cost staging/animation/interaction (55/42 own mechanics), not branch writing. One enacted hinge per
  arc is affordable; one per chapter is a staging budget decision, not a writing one (§12).

### 4.4 Boss answers as choice architecture

Canon varies the boss verb — protect, sever, hold, endure/refuse, kill-where-authored (§2). Treat this as the combat layer's
consequence system `[Proposal]`:

- The *answer* is authored; the player's choice is **how well and at what cost** they enact it: who was protected, what was
  sacrificed to hold ground, whether the optional account (Ashwing on the Ch.9 return) is closed at all. Outcome texture (scars,
  town state, who is grateful/afraid) is ledgered; the boss's fate is not a menu.
- Ch.5's stabilisation choice (protect water/people vs. chase the standard; cost either way in world state, no branch `[Canon
  §28.7]`) is the template for in-fight consequential choice: both options playable, both costed, spine unchanged, world state
  different. One such choice per arc, maximum (§14).
- Failure in a boss fight is death-to-sanctuary (gameplay only, never story-referenced `[Canon]`) — it must not branch the
  story, lock a payoff, or be read by NPCs. Retry is the consequence.

### 4.5 Information choice

Asking, inspecting, and reading are choices with consequence disguised as free content `[Proposal]`: what Elyra knows changes
what she can say (hub topics unlock), and 59's who-knows-what ledger is the constraint. Rules: informational options always pay
immediately (new info or changed topic state, per 13); knowledge flags are ledgered like consequential flags when a later scene
reads them; no main-critical fact lives only behind an optional question (59/13 hard rule, restated because choice design is
where it gets broken).

---

## 5. The payoff ledger — governance

13 §3.5 names the ledger fields (choice ID, flag, payoff scene, deadline chapter, owner) and the rule "unpaid promise = QC
failure." This section is the governance that makes that true across twelve chapters and rotating agents. 56 owns storage/IDs/
validation mechanics; the ledger's *meaning* lives here.

### 5.1 What counts as a setup

A setup is any player-visible promise that the game remembers: a consequential choice, a "will remember" signal (rare, 13), an
object kept (recipe, meal-token, letter), a name learned, a debt owed, a refusal witnessed, an optional account left open.
Setups also include **authored setups the player didn't choose** — Alba's first meal, the naming, Maren's silence — because the
epilogue pays those off too, and they compete for the same payoff slots. One ledger for both kinds; the `origin` field
distinguishes them.

### 5.2 Ledger template

`[Proposal]` One row per setup. Fields are the contract with 56; storage format is 56's call.

| Field | Meaning |
|---|---|
| `setup_id` | Stable ID (56 grammar), never reused |
| `origin` | `player_choice` / `authored` / `world_event` |
| `chapter_opened` | Where the promise is made |
| `promise_text` | One sentence: what the player was led to expect |
| `flag(s)` | State written (13/56 naming), incl. refusal value |
| `tier` | 13 consequence tier T0–T3 |
| `payoff_scene` | Named scene/line/vignette that pays it |
| `payoff_chapter_deadline` | Latest chapter it may land |
| `payoff_kind` | acknowledgment / access / world-state / relationship / epilogue |
| `attribution_line` | How the payoff names its cause (§3.2) |
| `owner` | Role/agent accountable for landing it |
| `status` | open / paid / expired-by-design / cut-with-setup |
| `fallback` | What pays if the player skipped the setup path |

Rules that make the template bite:

- **No row, no merge.** A T1+ flag added without a ledger row is a QC defect (BRN2), however good the scene is.
- **Deadline is a chapter, not "later."** Long-range is allowed — Ch.1's bowl paying off in the epilogue is the design working —
  but the deadline is written when the setup is written, while the author still remembers why.
- **Fallback is mandatory.** Players skip optional scenes; the payoff must degrade gracefully (mandatory ritual supplies the
  callback material, per 13 §3.7) or the setup must be on the spine. A payoff that only works for completionists is two payoffs;
  cost it as two (§12).
- **Cutting a payoff cuts its setup** in the same change, or the setup is rewritten to promise only what remains. Orphaned
  promises are the fake-choice failure in slow motion (§13).
- **Expiry is a design act.** A rumour that fades, a debt forgiven off-screen and mentioned once — `expired-by-design` with the
  mentioning line named. Silent expiry is just an unpaid promise.

### 5.3 Debt limits and payoff rhythm

`[Proposal]` Narrative debt defaults when setups accumulate faster than payoffs land; players stop believing promises before
they can articulate why.

- **Open-debt cap:** ≤8 unpaid T1+ setups open at any chapter boundary, ≤3 of them long-range (deadline >1 chapter out). Over
  cap = next chapter's writing budget goes to payoffs first.
- **Payoff rhythm per chapter:** at least one payoff lands for every two new setups opened, and every chapter pays at least one
  setup from a previous chapter (the callback that teaches players the game remembers across distance).
- **Distance pricing:** payoff 1 chapter out = normal; 2–3 chapters = needs a mid-point echo (a bark, an object seen again) so
  attribution survives; 4+ chapters / epilogue = reserved for arc-level setups (meal, name, bowl, grave) with echoes each arc.
- **Epilogue is not a debt dump.** At most one-third of epilogue vignettes may be first-time payoffs; the rest must be *final*
  echoes of things already paid once. An ending that pays ten forgotten setups in five minutes reads as a summary screen, not a
  life (§8).

### 5.4 Worked rows (illustrative, from canon setups)

`[Canon setups; Proposal rows]` — shapes to copy, not new canon:

- **First meal / recipe** (authored, Ch.1): promise = ordinary life is available to her; echoes Ch.4–8 (recipe note/meal-token
  `[Canon §28.10]`); final payoff Ch.11 serve-then-open and the epilogue meal. Attribution: she cooks *Alba's* soup.
- **The name Elyra** (player-enacted acceptance, Ch.1): promise = a person's name, kept by choice; mid payoff Ch.9 grave visit /
  choosing the name again `[Canon]`; final payoff Aevon calls her Elyra, not Aurelith, and she keeps it after power loss.
- **Second Bowl** (player choice, Ch.1 side): promise = Briarford remembers how she treats ordinary need; payoff same/next
  chapter in town texture, final echo in epilogue table composition.
- **Ashwing left alive** (authored + optional player account, Ch.3→Ch.9): promise = grief has an address; payoff either way on
  the Ch.9 return, acknowledged both ways, no revenge-is-good framing `[Canon §28.10]`; fallback = grave visit carries it if
  never fought.
- **Corvin's waystation bowl** (authored, Ch.9→epilogue): promise = accountability as work, mercy without absolution; payoff is
  compositional (bowl left, man absent from table). Player choice does not open or close this row.

### 5.5 Ledger audits

Per chapter close `[Proposal]`: list open rows past deadline (defect), rows whose payoff scene was cut/renamed (defect), flags
written by data but absent from the ledger (defect, machine-checked with 56), payoff scenes reading flags no setup writes
(defect). The audit is a table diff, not a vibe; BRN2/BRN3 (§19) gate it. Maker never audits their own chapter's ledger (58).

---

## 6. World-state reactions across chapters

13 §3.8 owns settlement-scale reaction (who could know, delay, rumour distortion, expiry, per-event line budget). 65 owns the
arc-scale behaviour `[Proposal]`:

- **Persistence classes.** Every world-state change is declared *permanent* (sanctuary cleansed, god dead, forges colder after
  Ashkar `[Canon]`), *decaying* (rumour, fear, gratitude — strong for a chapter, then texture), or *seasonal/ritual* (grave
  tended, table seat kept — recurs on returns). Undeclared persistence defaults to decaying; permanent is the expensive claim
  and needs an owner for every later chapter that revisits the place.
- **Propagation with distance and delay.** Witnesses react specifically and immediately; the settlement after delay with one
  detail wrong; distant regions later, generically, or not at all. Universal instant knowledge feels scripted and also destroys
  attribution: if everyone knows, nobody's reaction proves the game remembered *your* act. Church scouts, caravans, and the
  sanctuary waystation network are the diegetic carriers — use them, they are already canon infrastructure.
- **Regions change after god deaths and cleansing** `[Canon]` — visibly, in dressing, barks, and who is present, not only in
  journal text. Each such change is a ledger row with a revisit plan: what does this place look like when the player returns two
  chapters later, and who says the line that attributes it?
- **Absence is a reaction.** The empty chair, the stall that no longer sells gate relics (Ch.2 aftermath `[Canon]`), the name
  missing from a register. Absence is cheap (remove, don't add) and reads as consequence more strongly than addition. Budget
  absences deliberately; accidental absence reads as a bug, so each one gets an acknowledging line somewhere reachable.
- **No reputation meter.** Standing is authored stages per community/relationship (13 §3.7), never a global number the player
  can farm or the epilogue can grade. A morality score would also contradict canon: Elyra is not being judged by the game; she
  is being *known* by people, unevenly.

## 7. Refusal and failure branches

13 §4.5 owns quest-scale patterns (refusal is content, abandon ≠ fail, botched with dignity, ≤2 fail routes). 65 owns what
refusal and failure mean across the arc `[Proposal]`:

### 7.1 Refusal as stance accumulation

- A single refusal is a scene; **repeated refusal is a character statement the game may name once** — a companion noticing the
  pattern, a journal line in Elyra's voice, an epilogue vignette variant. Track refusal *counts by kind* (refused food/rest,
  refused help, refused to answer) only where a named payoff reads the count; never as a hidden score with thresholds nobody
  authored (that is a meter wearing a trench coat).
- Main-quest refusal: Elyra-voice reason, objective remains (13). The arc adds: the refusal is remembered by whoever heard it,
  and the eventual compliance scene acknowledges the earlier no. Her authored refusals (mimicry Ch.8/Ch.10, Vexara Ch.11, Corvin
  non-kill Ch.9) are spine beats the player enacts (§4.3); player refusal options elsewhere must not let Elyra refuse what canon
  says she does — offer refusal of *how/when/with whom*, not of the beat.
- Silence is an authored option where offered (13), with a noticed reaction; silence never offered = Elyra speaks, and that is
  fine. Do not add `[Say nothing]` as filler to pad a menu.

### 7.2 Failure that forwards

`[Sourced: Disco Elysium's fail-forward checks; Adapted]` Failure is content, not a wall — but Eclipsia has no dice and no
skill-check dialogue, so failure enters through play: a protection objective partially failed, a side quest botched, an optional
boss left standing, a person not reached in time *where canon allows that person to be unreached*.

- Every fail route lands somewhere authored: changed town state, a closing journal entry, one world reaction (13). Silent
  failure reads as a bug; punished failure (lost main progress, locked payoff with no fallback) reads as a reload instruction.
- **No failure may touch a canon lock.** The player cannot fail into Nia living, Corvin dying, Maren cured, or a different
  ending. Where a beat looks failable but is canon, stage it as enacted/endured (Ch.8 Echo: cannot be out-damaged `[Canon]`),
  not as a check the player can pass "better."
- Fail-forward must not become fail-*preferred*: if the failed branch is systematically richer, players learn to fail on purpose
  and success feels like the punishment. Author both, price both (§12), and let telemetry check the split (§16) without treating
  the split as a verdict.

### 7.3 Death, reload, and save-scumming stance

Death returns Elyra to the last sanctuary; respawn is gameplay only, never story-referenced `[Canon]`. Consequences: death never
writes story flags, never pays or defaults a ledger row, never changes relationship stages. Reloading to undo a choice is the
player's business on a phone in short sessions `[Proposal]`: design choices whose weight survives knowing the alternative (cost
in kind, attribution, texture) rather than choices defended by save friction. Autosave *before* commitment points is a kindness
20 implements; 65 requires only that commitment points be declared in the ledger so 20 knows where they are (§11).

---

## 8. Ending design: one ending, variant epilogue

### 8.1 The decision, with costs

Ending shapes and rough relative cost `[Sourced practitioner table; Proposal applied]`:

| Shape | Cost | Eclipsia verdict |
|---|---|---|
| Single authored ending | 1× | **Canon-locked core** |
| Variant epilogue over fixed finale | ~1.2–1.5× | **Adopted layer** |
| Gated/multiple endings | ~2–4×, multiplies boss/space/cinematic | **Rejected: canon forbids** |
| Procedural state summary | ~1.3× + tooling | Rejected as sole form; vignettes borrow its honesty |

Three jobs endings do — resolution, reflection, replay — pull in different directions `[Sourced]`. Eclipsia's ending is
**resolution first** (the premise's question — weapon or person — answered by authored act), **reflection second** (epilogue
composition shows how *this* player played), **replay never** (§10). A finale trying to also be a replay engine would need the
branching canon forbids and the budget the studio does not have.

Multiple endings are rejected on canon grounds alone (§1.3/§30), but record the design grounds too, so the rejection survives
any future canon conversation: a player sees one ending; unseen endings are the most expensive content per viewer in the game;
graded endings (true/bad) tell the player the game judged their valid path as failure; and Eclipsia's theme — a created weapon
choosing ordinary life — is *weakened* by a menu that lets the player choose weaponhood instead. The authored ending is the
argument. Variants decorate the argument; they must not reopen it.

### 8.2 What may vary, what may not

`[Proposal within Canon]`

**May vary (epilogue composition):** who is present at the table and in what form (person, letter, empty seat kept); which
optional accounts were closed (Ashwing, optional sanctuaries/bosses) and how they are acknowledged; regional vignettes
reflecting side-quest outcomes and god-death aftermaths; Maren/Alba/Selene/Jun/Sol beat variants by relationship stage reached;
Vey/Corvin measures in their fixed forms (road, waystation) with texture variants; the journal's final entries; which echoes get
the last word.

**May not vary:** Aevon freed/killed, corruption absorbed/ destroyed, entity pushed back, powers and crystals lost, name kept,
quiet helping life, Maren's cost, Corvin alive and absent from the table, Nia dead and mourned (never returned, mimicked only as
refused wrongness `[Canon]`), no post-credits scene. No variant may be labelled or structured as the "true" epilogue; a
completionist epilogue is *fuller*, never *correcter*. The player who skipped every side quest still gets a complete, authored,
emotionally closed ending — thinner table, same meal.

**Variant selection is deterministic and legible** `[Proposal]`: each vignette reads one ledger flag or stage, never a composite
score; priority order is written down (the qualification-table discipline: condition, priority, fallback it beats `[Sourced]`);
every player gets a vignette in every slot (fallback variant authored, not blank). Slots proposed: table / road / region×2 /
grave / journal — six slots, 2–3 variants each, is the whole variant budget. More slots than that is a second ending wearing a
vignette costume.

### 8.3 Point of no return

`[Sourced; Proposal]` The Ch.11 heart-gate opening is the natural point of no return and is already an enacted choice `[Canon]`.
Treat it as a UX feature: plain warning in Elyra's terms (what will be left undone), autosave before the threshold in a findable
slot (20 implements), optional-content readout that informs without shaming, and a declared answer to "can I return after
credits?" (§10) written into the save spec before Ch.11 is built. A player who loses thirty hours of optional quests to an
unannounced door blames the game, correctly.

---

## 9. Quiet-life epilogue staging

Beat proposal `[Proposal]` inside canon locks; geography slot per §2.1/D1. Staging mechanics are 55's; this is the beat
contract.

1. **Powerlessness, played.** After absorption and loss, the player tries the crystal verb and nothing happens `[Canon §15.4:
   she instinctively tries; nothing happens]` — make it input, not cutscene: same button, no shards, a beat of quiet, then
   ordinary movement. Relief, not grief, is the authored read; do not score it as loss.
2. **Ordinary work verbs.** Carry, mend, serve, sit, eat — the Ch.11 verb set returned without urgency. The epilogue is playable
   at walking pace, no combat, no timer, no objective marker more specific than people. Duration proposal: 8–15 minutes playable
   + credits; long enough to inhabit, short enough that nobody is trapped in it.
3. **The table.** Shared meal echoing Alba's first meal `[Canon]`. Composition varies (§8.2); the meal does not. Elyra eats,
   enjoys it, and is *seen* enjoying it — the arc's proof is social, not narrated. Maren present with corrupted hand, learning
   plant healing in practice (a scene, not a line about a scene). Corvin absent; waystation bowl shown or reported, accepted by
   him, not forgiven by the camera.
4. **The grave / memorial.** Nia acknowledged in the form the geography ruling selects (Briarford grave visited; memorial
   garden). No voice, no shape, no message from her. The refusal of mimicry earlier is what makes this silence clean.
5. **The name, last.** Someone calls her Elyra in an ordinary context — needed for ordinary work — and she answers. Final
   playable beat or final line; then credits. No post-credits scene `[Canon]`.
6. **Geography slot (D1).** Travelling reading: final staging is departure on the repaired road, journey beginning. Settled
   reading: final staging is remaining — garden rows, shared table, work tomorrow. Beat order above is identical; only beat 6's
   staging and the post-credits save state differ. Do not build both; build the slot, rule, then build one.

Anti-staging rules: no cast parade (canon already forbids it — regional faces by letter/visit/bark), no exposition about the
entity's return as a sequel hook (canon leaves return open as mystery, §15.3 warning; a hook would cheapen the quiet), no
power-restoration tease, no "true ending" unlock prompt.

---

## 10. New-game+ and replay stance

`[Proposal]` **No NG+ with carried power.** It contradicts the ending's meaning (powers lost, weaponhood ended), canon's
no-post-credits finality, and the one-ending reflection design. CrossCode's developers designed for players who play an RPG
story once and want the complete game that once `[Sourced]`; Eclipsia adopts that assumption explicitly.

What replay support *is* owed, cheaply:

- **Post-ending save state, declared:** either return to the pre-gate autosave (optional content still completable, ending
  re-earnable) or a peaceful post-epilogue world state with no combat progression. Pick one (open decision D4); the worst option
  is discovering the behaviour at ship time. Proposal: pre-gate return, labelled honestly in the save slot, because a powerless
  open world is a second game to maintain.
- **Chapter/scene replay for story** (55 owns skip/replay mechanics): re-watching is not re-deciding; replayed scenes do not
  rewrite flags.
- **Second-run recognition, minimal:** a fresh save after a completed save may carry a profile-level "finished" mark (20/56
  mechanics) read by at most a handful of lines — never by plot. Undertale's save-as-witness is rejected for Eclipsia (§15):
  Elyra's story does not accuse the player for returning.
- **Completionist surface is optional content, not endings:** optional bosses, sanctuaries, side quests, bestiary — visible
  in-world, acknowledged in epilogue composition, never gating the ending's completeness.

---

## 11. Save-state consequence tracking (design requirements)

20 owns save implementation; 56 owns schemas/IDs/validation. 65 owns *which facts are consequence facts* and the invariants they
must keep `[Proposal]`:

- **Consequence state is a first-class save section**, not scattered booleans: ledger flag values (including explicit
  refusal/botched values, never "absent means refused"), relationship stages, world-state persistence classes, epilogue-slot
  inputs, and the commitment-point markers. Absence of a flag must mean exactly one thing (not yet reached) everywhere;
  overloaded absence is how payoffs fire for players who never made the choice.
- **Write-on-commit, read-on-payoff.** A flag is written when the choice commits (not when the menu renders), with the chosen
  value; telemetry (§16) uses the same commit event. Partial/ interrupted scenes (app kill mid-dialogue on a phone) must resolve
  to either pre-choice or post-choice state, never a third state — 20's transaction discipline applied to narrative.
- **Irreversibility windows are declared per choice:** reversible until scene end / chapter end / never. The declaration lives
  in the ledger row; UI signalling (13) and autosave placement (20) derive from it. Undeclared = reversible until scene end.
- **Migration:** adding a flag mid-development defaults existing saves to the fallback value the ledger row names; renaming a
  flag is a migration, never a silent reset (56 validation). Epilogue selection must be deterministic from save state alone —
  same save, same epilogue, every load, including after updates.
- **Completed-save semantics:** finishing writes a completion record (ending reached, epilogue variant IDs shown, optional
  accounts closed) separate from the playable save, so post-ending return (§10) never overwrites the proof of finishing.
- **What must never be derived:** relationship stage from talk counts, epilogue variant from playtime/completion %, refusal
  stance from missing flags. If it matters, it was authored and stored; if it wasn't stored, it doesn't matter.

## 12. Cost accounting per branch

### 12.1 The formula

`[Proposal]` Cost of a branch/consequential choice, in relative units an agent team can estimate before writing:

```
cost = lines (all options + reactions + payoff + fallback)
     + scenes (new staging, or 0 if foldback inside existing scene)
     + states_checked (other quests/scenes that must read the flag)
     + art (new variant/model/dressing state, or 0)
     + QA permutations (paths a tester/harness must walk)
     + ledger debt (payoff owed, echo owed, epilogue slot claimed)
```

The two terms agents habitually forget are `states_checked` and `QA permutations`. A T2 choice forcing five later quests to
branch-check is really T3 (13). QA cost is multiplicative across *interacting* flags: three independent binary flags read by one
scene = eight walks of that scene, or a harness that proves the combinations compose (13 §7 headless dialogue walk; 57
pipeline).

### 12.2 Unit costs (starting estimates, validate in Ch.1)

`[Proposal — relative, not hours]` 1 unit ≈ one expressive node (options + immediate reactions, no flag):

| Item | Units | Notes |
|---|---|---|
| Expressive/informational node | 1 | No ledger row |
| T0 flavour flag + callback line | 1.5 | Ledger row, same chapter |
| T1 state texture (barks/stock/seat) | 3 | +1 per extra settlement reacting |
| T2 local outcome (side/companion) | 8–15 | Incl. fallback + botched variant |
| T3 structural (route/boss variant) | 30+ | Coordinator-approved only (13) |
| Long-range echo (per arc) | 1 each | Attribution maintenance |
| Epilogue vignette variant | 2 | Text + existing art; new art = +5 |
| Enacted hinge beat | 10–20 | Staging/animation, not writing |
| New art state for a branch | 5–15 | Model/dressing variant + QC |

Decision rule: a branch is approved when its **expected audience** (fraction of players who will see each side) × payoff
strength justifies the units against the chapter budget (§14). Content 2% of players see needs a producer-grade argument
`[Sourced]`; in Eclipsia terms, a T2 seen by <10% of players must be re-scoped to T1 or justified as completionist surface with
epilogue acknowledgment. Unseen-content budget per chapter: ≤20% of writing units on content a median player never sees
`[Proposal]`.

### 12.3 Cut order when over budget

Cut in this order, never by thinning everything: (1) T3 proposals → T2/T1 downgrade; (2) second variants of epilogue slots; (3)
long-range setups without echoes (pay them sooner or cut the setup); (4) T2 side outcomes → T1 texture; (5) expressive volume
last — it is the cheapest agency in the game. Never cut: fallback variants, attribution lines, botched/refusal reactions. Those
are what make the remaining choices honest.

---

## 13. Fake-choice ethics

### 13.1 The line

`[Sourced + Proposal]` Convergence is not deception; **promised divergence that isn't there** is. Telltale's "will remember
that" is the cautionary tale and the defence exhibit in one: plot converged, texture genuinely differed, players felt remembered
— and on replay, seams where texture *didn't* differ read as lies, because the toast had promised memory. The ethics rule for
Eclipsia:

- **Promise calibration.** Signalling strength ≤ payoff strength. Diegetic reaction for expressive; journal note for
  consequential; explicit "will remember" almost never, only with a ledgered, guaranteed payoff (13 §3.5). Never signal
  consequence for a choice that writes no flag.
- **No fake menus.** A menu implies alternatives. One option is not a choice; it is a button wearing a choice's clothes.
- **No overridden options.** An option Elyra then refuses to perform ("I won't" / "Actually, yes") teaches players their input
  is decorative. If canon forbids an act, don't offer it; offer the real adjacent choices (how, when, what she says).
- **No invisible grading.** Choices are not scored good/bad by hidden systems, epilogue quality, or reward asymmetry. Costs
  differ in kind; the game does not have a favourite answer it punishes you for missing.
- **Replay honesty.** Assume players replay, watch videos, and read wikis. Every convergence should survive being seen from both
  sides: "the beat was fixed, my texture differed, the game remembered" must remain true on the second viewing. Design the seam
  to be found and still respected.
- **Player-facing claims match structure.** Whatever is said about choice outside the game must describe this system — a fixed
  story, remembered choices, one ending — not branching storylines canon forbids. (Claim wording itself is out of scope here;
  accuracy of the underlying claim is not.)

### 13.2 The naming choice, as the worked example

Current Ch.1 data: one-option menu, "Accept the name" (§2.2). Canon intent: acceptance is the player verb; Nia explicitly says
"Keep it only if you want it" — the scene *promises* a choice the menu then fakes. Two honest fixes `[Proposal]`, pick one (D2):

- **Enacted:** no menu. Prompt is a verb in the world — answer to the name / step forward when called — with a real alternative
  beat (silence; Nia uses it anyway, gently, and the register entry differs). Spine identical; texture and one T0 flag differ.
- **Two-beat menu:** "Elyra." / "[Say nothing]" — both noticed, both ledgered T0, payoff at the sanctuary register and Ch.9
  name-choosing. Silence here is characterisation, not refusal of canon: she keeps the name either way, and the difference is
  *how she first holds it*.

Either fix costs ~1–1.5 units (§12). Leaving the single-option menu costs player trust in every later menu — the most expensive
option on the table.

---

## 14. Eclipsia choice budget proposal, per chapter

`[Proposal]` Within 13's tier caps (T1 ≤6, T2 ≤2, T3 ≤1 per chapter; T0/expressive volume below). Counts are main-path nodes;
side-quest internal choices count against T2, not the node column. "Setups opened/paid" counts T1+ ledger rows (§5.3 caps
apply).

| Ch. | Expressive/info nodes | Consequential (T1/T2) | Setups opened | Payoffs landing | Notes |
|---|---|---|---|---|---|
| 1 | 6–8 | 1 (Second Bowl) | 3 | 1 | Naming fixed per §13.2; meal/name/bowl opened |
| 2 | 6–8 | 2 | 3 | 2 | Cinder Halo protection is authored beat, not menu |
| 3 | 5–7 | 2 | 2 | 3 | Nia death: zero choice framing around preventability |
| 4 | 6–8 | 2 | 3 | 2 | Thornmother sever-answer; mercy texture |
| 5 | 6–8 | 2–3 | 3 | 2 | Stabilisation choice = arc's in-fight T2 `[Canon]` |
| 6 | 6–8 | 2 | 2 | 3 | Hold/move answers; guild state |
| 7 | 5–7 | 2 | 2 | 2 | Table-not-welcome beat: refusal received, not chosen |
| 8 | 4–6 | 1 | 1 | 3 | Echo trial: endurance/refusal enacted; quiet chapter |
| 9 | 6–8 | 2 | 2 | 4 | Corvin non-kill enacted; Ashwing account optional |
| 10 | 5–7 | 2 | 1 | 3 | Ashkar cost lands in world state, not choice |
| 11 | 4–6 | 1 | 0 | 4 | Serve-then-open hinge; no new debt after Vexara |
| 12 | 2–4 | 0 | 0 | epilogue | Finale: enacted only; epilogue slots pay the rest |

Arc rules: no new T1+ setups after Ch.11's Vexara offer (canon already bars new quests there `[Canon §28.10]`); Ch.12 opens
nothing; every arc ends with open debt lower than it started. If chapters merge/split (canon allows), budgets scale by beats,
not by chapter count.

---

## 15. Reference verdicts — take / adapt / reject

Summary only; sources §22. `[Sourced facts; Proposal verdicts]`

| Game | Take | Adapt | Reject |
|---|---|---|---|
| **Hades** | Reactive acknowledgment: characters notice small changes; eligibility+priority selection for lines | Hub reactivity at ~1/20 volume, chapter-gated not run-gated (13) | Volume as strategy (22k lines); roguelike loop as narrative engine — Eclipsia's deaths must not deliver plot |
| **CrossCode** | Design for the once-through story player; complete game in one run; authored ending with emotional payoff | Normal/true ending split → variant epilogue composition, no "true" grade | Gating the fuller ending behind an obscure befriending condition |
| **The Witcher 3** | Branch-and-return to main path; choices with trade-offs, no good option; inaction/abandonment as decision; out-of-order quest solving with later consequence | Three endings × world states → one ending × epilogue states; side-quest consequence at T1/T2 scale | AAA volume; delayed punishment with no attribution link |
| **Disco Elysium** | Failure as content; refusal/stance remembered; world reflects who you decided to be | Fail-forward without dice: playable failure, botched-with-dignity; stance accumulation (§7.1) | Skill-voice interiority (Elyra is quiet, not a parliament); check-gated perception of main facts |
| **Undertale** | One mechanical verb carrying the moral record; mercy as enacted system, not menu morality | Enacted verbs (§4.3) as the record; epilogue composition as the read-back | Route structure, graded endings, save-as-accusation, genocide-track content; Elyra's kills are authored, not a player ledger |
| **Hollow Knight** | Town/world change as progress readout; endings at one location varied by accumulated state | Dirtmouth-style settlement change per chapter; epilogue slots read accumulated state | Multiple equally-canon endings — canon forbids, and the sequel-debt it creates is visible in Silksong coverage |
| **Telltale TWD** | Texture divergence inside convergence; short-term impact buying long-term beats | Diegetic acknowledgment instead of toast | "Will remember that" signalling beyond payoff; homogenising choices away between instalments |

Pattern across all seven: the remembered texture, not the divergent plot, is what players cite as "my choices mattered" — and
every game's cost crisis came from divergence, never from acknowledgment. Eclipsia's budget (§14) is that pattern, priced.

---

## 16. Choice telemetry — interpretation

23 owns analytics implementation and 38 owns privacy; this section owns *reading* choice data without lying to ourselves
`[Sourced method; Proposal rules]`. No telemetry exists yet; nothing here is measured.

- **Define the denominator before the metric.** Choice split = picks ÷ players who *reached and saw* the choice, first time, on
  a stated build. Reach rate, completion rate, and split are three different numbers; a funnel that silently excludes alternate
  paths manufactures conclusions.
- **A lopsided split is a question, not a verdict.** 90/10 may mean fake dilemma (one option obviously correct), unclear
  costing, option-order/wording effects, or a genuinely authored preference players share (most players *will* accept the name —
  that is the scene working). Pair with think-aloud/playtest evidence before changing anything; quantitative says what,
  qualitative says why.
- **Watch behaviour around the choice, not only the pick:** dwell time (confusion vs. weight — distinguish via playtest),
  reload-within-minutes after a choice (regret or perceived unfairness), skip rate before it (scene too long, choice arriving
  after attention left), journal opens after it (objective unclear). Each is a symptom with several causes.
- **Payoff visibility is measurable, approximately:** fraction of players who trigger a payoff scene given they made its setup
  choice; time/chapters between setup and payoff; epilogue-slot variant distribution. A payoff triggered by <30% of its setup
  makers is misplaced, misgated, or over-deadlined — investigate placement before writing more payoffs.
- **Survivorship and cohort traps:** players who reach Ch.9 are not the players who started Ch.1; splits late in the game
  describe survivors. Compare cohorts by build and chapter reached; never compare a late-game split to an early-game split as if
  one population. Correlation (players who chose X finished more) is not causation (X caused finishing).
- **Goodhart guard:** the moment a split target (e.g. "50/50 choices") becomes a goal, writers will manufacture false balance by
  making both options equally bland. Targets are for *reach* and *payoff visibility*, never for what players should choose.
  There is no correct distribution of mercy.
- **Small numbers, honest labels:** early playtests give handfuls of players. Report counts with denominators ("7 of 9 reached;
  6 picked A"), never bare percentages, and mark every telemetry claim with build + population. NOT RUN until instrumented.

---

## 17. Agent workflow for branching work

`[Proposal]` Fits studio process (coordinator tickets, makers never self-QC, independent review):

1. **Ticket states the layer** (§4.2) and tier (13) before writing: spine-adjacent work needs coordinator approval at T2+, any
   T3 anywhere needs it always.
2. **Ledger row first.** Setup, promise, payoff scene, deadline, fallback, cost units (§12) — written before dialogue. A choice
   that cannot fill the row is not ready to write.
3. **Write both sides + refusal/botched + fallback** in one pass; a branch delivered one-sided is unfinished, however polished
   the delivered side is.
4. **Continuity check against 59** (truth tier, who-knows-what, reveal caps) and 13 (voice, choice text = exact line).
5. **Data + validation via 56; save invariants via 20** (§11) declared in the same change.
6. **Independent QC** walks all sides (harness + human/agent playthrough), audits the ledger diff (§5.5), and checks promise
   calibration (§13) as a cold reader: what did this scene lead me to expect, and did the game keep it?
7. **Chapter close:** debt report (open rows, deadlines, units spent vs. §14 budget) into the digest. Over-budget is reported as
   a number, not absorbed silently into next chapter.

---

## 18. Checklists

### 18.1 Authoring a consequential choice

- [ ] Layer (§4.2) and tier (13) declared; T3 coordinator-approved
- [ ] Passes perceptible / attributable / costly (§3.2)
- [ ] Options differ in kind of cost; no obviously-correct option
- [ ] Every option is a line/act this Elyra, this chapter, could do
- [ ] Refusal/silence/botched variants authored or explicitly N/A
- [ ] Ledger row complete incl. fallback + deadline (§5.2)
- [ ] Cost units estimated (§12); chapter budget still solvent
- [ ] Signalling ≤ payoff (§13.1); no flagless "will remember"
- [ ] Commitment point + irreversibility window declared (§11)

### 18.2 Reviewing a payoff

- [ ] Attribution line names/shows the cause
- [ ] Lands by deadline; echo present if distance >1 chapter
- [ ] Fallback variant exists for skippers and reads complete
- [ ] Absence/presence change acknowledged somewhere reachable
- [ ] No canon lock touched; no reveal accelerated (59)
- [ ] Epilogue slot claimed only if arc-level (§5.3)

### 18.3 Ending/epilogue build

- [ ] Ending order exactly as canon §15; geography slot ruled (D1)
- [ ] Variant slots: one flag each, priority + fallback written
- [ ] No variant labelled/structured as true/better ending
- [ ] Skipper path epilogue complete and closed
- [ ] Point-of-no-return warning + pre-gate autosave (20)
- [ ] Post-ending save behaviour declared and labelled (§10)
- [ ] No post-credits scene; no power-restoration tease

---

## 19. QC gates — PASS / FAIL / NOT RUN / BLOCKED

All gates **NOT RUN** until the ledger exists and Chapter 1 choice work lands in game; no gate passes on documents alone where
it says in-game. Maker never self-QCs (58).

| Gate | Check |
|---|---|
| BRN1 Canon safety | No choice/branch touches a §2 lock; Nia/Corvin/ending/reveal unreachable by player input; in-game walk of refusal paths at each lock |
| BRN2 Ledger completeness | Every T1+ flag in data has a ledger row; every row has payoff, deadline, owner, fallback; machine diff via 56 |
| BRN3 Payoff landing | No open row past deadline at chapter close; echoes present for long-range rows; debt caps (§5.3) respected |
| BRN4 Promise calibration | Cold-reader audit: signalling vs. payoff per choice; no single-option menus; no overridden options; no flagless memory claims |
| BRN5 Permutation walk | Headless dialogue walk covers all options incl. refusal/botched/out-of-order; interacting-flag scenes walked or harness-proven |
| BRN6 Epilogue determinism | Same save → same epilogue across loads/updates; every slot has fallback; skipper-save epilogue complete; variant IDs recorded |
| BRN7 Cost honesty | Chapter units spent vs. §14 budget reported; unseen-content fraction estimated; overruns cut per §12.3, not thinned |
| BRN8 Telemetry readiness | Commit events defined with denominators (§16) before instrumentation; no split targets; counts-with-denominators reporting |

---

## 20. Anti-patterns (detection test each)

1. **Branching as volume.** Divergence bought because text is cheap. *Test: states_checked + QA permutations uncounted.*
2. **Toast memory.** "Will remember" with no ledgered payoff. *Test: flag exists? payoff scene named?*
3. **Single-option menu.** *Test: count options; if one, it is a button — stage it as a verb or add the real alternative.*
4. **Overridden option.** Elyra refuses the player's pick. *Test: does every option get performed as written?*
5. **Fake dilemma.** One option obviously correct/rewarded. *Test: would a cold reader predict the "right" pick >90%?*
6. **Unattributed payoff.** Consequence lands, cause unnamed. *Test: can a player who made the choice say why this happened?*
7. **Debt dump epilogue.** Forgotten setups paid in a summary. *Test: >1/3 of vignettes are first-time payoffs (§5.3).*
8. **Graded ending.** Fuller epilogue framed as true/better. *Test: does any text/UI rank the player's ending?*
9. **Meter in a trench coat.** Hidden score thresholds nobody authored. *Test: name the scene that reads each threshold.*
10. **Failure as reload tax.** Botched = strictly worse, no authored landing. *Test: is the failed branch worth seeing?*
11. **Refusal punishment.** Saying no locks content silently. *Test: refusal reaction + re-offer/acknowledgment exists?*
12. **Canon-lock menu.** Offering what canon forbids (save Nia, kill Corvin, keep powers). *Test: §2 lock list vs. options.*
13. **Universal instant knowledge.** Distant NPCs react same-day. *Test: who carried the news, and how long did it take?*
14. **Completionist-only payoff.** Callback needs optional scene with no fallback. *Test: skipper path still pays (§5.2).*
15. **Split-target writing.** Choices balanced to hit 50/50. *Test: is any target set on what players choose (§16)?*
16. **NG+ power fantasy.** Carried power contradicting the ending. *Test: does replay respect power loss and finality (§10)?*

---

## 21. Open decisions

- **D1 — Epilogue geography** `[Unknown, canon ruling owed]`: §15.5 travelling-beyond-kingdoms vs. bible Garden Rows settled
  home/shared table (§2.1). Blocks: epilogue staging beat 6, post-ending save state, any asset/line hard-coding either. This
  Playbook deliberately does not resolve it.
- **D2 — Naming choice form:** enacted verb vs. two-beat menu (§13.2). Either is honest; pick before Ch.1 dialogue locks.
- **D3 — Epilogue slot list:** confirm six slots / variant counts (§8.2) or amend with cost units attached.
- **D4 — Post-ending save behaviour:** pre-gate return (proposal) vs. peaceful post-epilogue world (§10). Must be declared
  before Ch.11 build; 20 implements.
- **D5 — Choice budget numbers:** §14 counts and §12 unit costs are starting proposals; confirm after Ch.1 actuals are measured.
- **D6 — resolved 2026-12-27:** weather renumbered 72 by its batch; 65 kept, BOUNDARIES row + studio sync done.
- **D7 — Telemetry scope:** whether choice telemetry ships at all, and under what consent/privacy terms (23/38 own; §16 assumes
  only that *if* collected, it is read honestly).

---

## 22. Sources (researched 2026-12-27, own-wording synthesis)

Structure/cost/ethics: Short, Beyond Branching
https://emshort.blog/2016/04/12/beyond-branching-quality-based-and-salience-based-narrative-structures/ · Short, Small-Scale
Structures in CYOA https://emshort.blog/2016/11/05/small-scale-structures-in-cyoa/ · branching vs. consequence, felt consequence
https://www.marty64.net/vg101/pages/narrative/branching-consequence.html · consequence cost / fake consequences (practitioner,
low-medium) https://polylusion.com/blog/timesyncers-dev-consequences · agency = meaningful action + visible result;
Telltale/Disco contrast https://www.efeanidi.com/articles/choice-and-agency-in-generative-narrative/ · false-choice problem,
diamond/hub shapes (low-medium) https://www.strayspark.studio/blog/designing-dialogue-trees-branching-narrative · Telltale
illusion of choice https://www.polygon.com/2018/9/20/17881800/walking-dead-telltale-clementine · "will remember that" origin,
smoothing seams https://www.theexaminedgame.com/they-will-remember-that-changed-gaming-forever-ryan-kaufman-the-walking-dead/

Endings/epilogue: ending jobs, shapes and relative costs, point-of-no-return UX (practitioner, low-medium)
https://gamedesignerx.com/blog/points-of-no-return-designing-endings-players-believe-they-earned ·
perceptible/attributable/costly, variant epilogue value (low-medium)
https://skrib.com/blog/writing-for-player-agency-choice-consequence-and-meaningful-endings · multiple-endings design
considerations https://compendium.tallmove.com/mechanics/multiple-endings

Reference games: Hades reactivity/Kasavin
https://www.gameshub.com/news/features/hades-greg-kasavin-breaks-down-supergiants-unique-approach-to-narrative-262459-2193/ ·
https://geekdad.com/2019/10/narrative-and-early-access-supergiants-greg-kasavin-discusses-hades-development/ · CrossCode
once-through design + endings
https://archive.doredel.com/gamasutra.com/2021-08-23/designing-crosscode-to-stand-out-in-the-retro-rpg-market/ ·
https://en.wikipedia.org/wiki/CrossCode · Witcher 3 branch-and-return, endings/world states, inaction
https://forums.cdprojektred.com/index.php?threads/witcher-3-news-links-discussion.34607/page-238 ·
https://www.gamereactor.eu/storytelling-in-the-witcher-3s-open-world-its-a-challenge/ ·
https://www.gamespot.com/articles/cd-projekt-red-explains-why-witcher-3s-open-world/1100-6477549/ · Disco Elysium fail-forward,
white/red checks https://hayao.dev/docs/codex/anchor-disco-elysium · Undertale routes/mercy record
https://www.edgepedia.org/undertale · https://teemo.dev/game-design/undertale/systems/high-level-game-overview/ · Hollow Knight
five endings, all-canon stance https://gamerant.com/hollow-knight-silksong-canon-ending-dream-no-more-lore/ ·
https://www.cbr.com/hollow-knight-ending-canon-explained/

Telemetry interpretation: denominators, funnels, measurement limits
https://crafting-play.vercel.app/game-design/playtesting-iteration-and-evidence/telemetry-and-gameplay-analytics/ ·
Goodhart/Simpson/survivorship, data-informed not data-driven
https://github.com/mikechy/dark-matter-marketplace/blob/HEAD/plugins/game-dev/skills/data-driven-design/SKILL.md

Local: `gdd-canon.md` §§1.3, 2.3, 15, 25, 28, 30 · Playbooks 13, 20, 23, 38, 55, 56, 59 · BOUNDARIES.md · Ch.1 dialogue data
(`data/dialogue_ch1_main.json`, naming choice checked directly). No signup/spend/publish. Gates BRN1–BRN8 NOT RUN.
