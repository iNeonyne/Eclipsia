# 13 — Game Writing: Story, Dialogue, Lore, Quests

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 13 — writing, dialogue, quests, lore registers. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** writing never describes idle floating crystals (**0 in idle, D24**), Elyra's look follows the D25 locked refs (no ear units, no chest/side core, blue segmented spine core on back, purple scarf + inside lining <15% — §5.4 pointer), and no quest/dialogue teaches, requires, or rewards paused Sword/Scythe or 12-shard assembly — Dual daggers are the live weapon (D26). **D27 checked:** writing restates no RAM rule; dialogue/quest data residency sits under the D27 guides (~512 MiB sprite / ~1.5–2 GB game, no hard cap), owned by 20/124. **No borders (D28):** story gating is quest refusal + `sealed_by_story` interactable locks + band scaling only — never a border/wall ring or story-flag load gate, and early arrival is written as exploration, not trespass (body §4.4/§5.5 already conform).

> Summary: 1. Writing vs narrative design; 2. Story architecture; 3. Characters and voice; 4. Quest writing; 5. Lore and worldbuilding; 6. Tools and data format (revised 2026-12-27; supersedes Yarn-best-fit); 7. ID law, save compatibility, automated validation; 8. Production workflow (agent team); 9. QC checklist (maker never self-QCs substantial writing); 10. Common failures; 10A. Foreshadowing & setup/payoff (added 2026-12-27); Sources (researched 2026-12-27, own-wording synthesis).

## 1. Writing vs narrative design

- **Writing** = the words: dialogue, quest text, item flavour, journal,
  barks, UI copy.
- **Narrative design** = how words behave in the game: order, conditions,
  flags, branches, what happens if the player does things out of order,
  skips, dies, returns later, or never talks to the NPC.
- A game script is a playable system, not a screenplay with quests stapled
  on. Every scene must answer: trigger, condition, surface (dialogue box /
  bark / journal / item), length budget, flags read/written, exit states.
- Story serves gameplay pacing; gameplay proves story claims. If dialogue
  says Elyra is feared but every NPC is friendly, the game is lying.

## 2. Story architecture

### 2.1 Theme and pillars first
- One thematic question the whole game asks (Eclipsia candidates from
  canon themes — grief, ordinary life, personhood — confirm, don't invent).
- 3–5 narrative pillars matching mechanics: exploration = mystery,
  combat = rivalry/escalation, sanctuary = rest/food/humanity.
- Every chapter, quest and lore piece must serve a pillar or be cut.

### 2.2 Spine before scenes
Write the spine in six beats before any dialogue:
setup → disruption → escalation → crisis (no return) → climax →
resolution (what changed, what it cost).
Then per chapter: goal, disruption, turn, boss/climax, emotional change,
new mechanic/region unlocked, flags set. Eclipsia: ordered main-quest
chain inside open world; diegetic gating, never invisible walls.

### 2.3 Structure types (pick per layer)
| Type | Use |
|---|---|
| Linear | Main chapter chain, reveals that must land in order |
| Branch-and-merge | Choices with flavour/consequence, bounded cost |
| Hub-and-spoke | Town NPC topics, companion talks, repeat visits |
| Parallel objectives | Side quests, exploration, Second Bowl-style ledgers |
| Diverging outcomes | Rare, expensive — budget 1–2 per chapter max (**proposal**) |

Branch maths: 3 choices × 4 deep = 81 endings. Merge early, remember
with a flag, pay off later in one line — that is how choice stays cheap
and still feels remembered. State-recorded branching (flag read scenes
later) decouples consequence from path divergence; pure trees multiply
writing + QA permutations + save states, not just lines.

**Consequence tiers (proposal caps/chapter; declare tier in quest doc):**
- **T0 flavour flag** — 1–2 lines later. Unlimited; default.
- **T1 state texture** — barks, stall stock, who sits at table, journal
  wording. ≤6/chapter.
- **T2 local outcome** — quest ends differently, town state changes,
  companion option opens/closes. ≤2/chapter, side/companion only.
- **T3 arc-level enacted** — refusal/non-kill/serve-then-open class
  beats whose *outcome is canon-fixed* (65 §4.3); the player performs
  the doing, never selects a different main route, alliance, boss fate
  or ending. ≤1/chapter, coordinator-approved, paid off same/next
  chapter or ledgered long-range (canon §36.5 rows, 65 governance).
Cost ≈ new lines + new scenes + states other quests must check + QA
permutations. A T2 forcing 5 quests to branch-check is really T3.
Options differ in *kind* of cost (time/trust/safety/knowledge), never
good-reward vs bad-reward — a correct answer kills the dilemma.
Design for **visibility of consequences**: untelegraphed consequence
investment is mostly wasted. Every T1+ flag gets a named payoff scene
at authoring time (payoff ledger §3.5); no payoff scheduled = cut or
downgrade to T0.

### 2.4 Reveal management
- Keep a reveal ledger: secret, who knows, when player learns, who must
  NOT know yet (e.g. Elyra's creator = finale, told by Aevon; Maren
  suspects, privately confirms only his suspicion at the Ch.3 accusation
  and says nothing until his Ch.9 confession; Ch.1 church presence is
  traces + Veywatch Post only — no hunt, no naming of Elyra, Alba is
  public-tier and knows only what she witnessed `[Canon §36.1.7]`).
- Mystery pacing (Alabaster lesson): state situation clearly, let
  questions breathe, no condescending tutorial exposition.
- Critical path must be comprehensible with zero optional lore read.

## 3. Characters and voice

### 3.1 Character sheet before first line
For every speaking character, one page:
want (stated), need (hidden), fear/wound, worldview, function in party/
town, relationship to Elyra, arc start → turn → end, what they never say
directly, topics avoided.
Companions need wound + worldview + voice + function. No sheet, no lines.

### 3.2 Voice pillars (anti voice-collapse)
- 3 voice words (e.g. blunt / warm / evasive), vocabulary in/out,
  sentence length, verbal habit/tic, emotional default, sample lines ×3.
- Test: cover speaker names; if lines could belong to anyone, rewrite.
- Elyra arc in voice: early terse/distant → learns food/rest/enjoyment;
  show it in line length and topics, not narration.

### 3.3 Dialogue rules
- Every line does ≥1 job: advance plot, reveal character, create
  pressure, deliver consequence, teach mechanic. Ideally two.
- Scene goal first: what each speaker wants from *this* conversation.
  No want = exposition dump.
- Subtext over text: characters deflect, avoid, do things.
- Critical info in first ~6 words; players skim/skip.
- Read aloud; unnatural spoken = rewrite. Match vocabulary to person.
- Choice text = what Elyra will actually say/do, 3–8 words (**proposal**),
  tone visible, never surprise the player with her own line.
- Every choice gets an acknowledging reply; flag remembers it.
- Budget before writing: surface, max chars, frequency. Mobile proposal:
  dialogue box line ≤ ~90 chars, scene ≤ 12 boxes main / ≤ 6 side,
  bark < 8 words. Validate in UI at phone size.
- Text only (canon): no voice acting; therefore line length, pacing
  pauses, portrait/emote cues and typewriter speed carry performance.

### 3.4 Barks and ambient
- Barks = short contextual lines by trigger: spotted, hurt, idle,
  sanctuary rest, corruption near, weather, post-boss town change.
- ≥3 variants per trigger (**proposal**), priority + cooldown so they
  never spam or overlap prompts. Barks are cheap world texture;
  no barks = sterile town.

### 3.5 Choice classes and consequence signalling
Tag every choice in data; classify honestly so branching budget is not
spent where a reaction line would do:
| Class | Purpose | Required payoff |
|---|---|---|
| Expressive | Who Elyra is becoming | Different immediate reaction |
| Informational | Ask about person/place/custom | New info or topic state change |
| Tactical | Approach/form/preparation/route | Gameplay state change |
| Consequential | Trust, refusal, mercy, disclosure | Flag + later scene/line/access |
| Silence/refusal | Elyra does not answer/declines | NPC notices; silence is authored |
- Choice text = Elyra's exact short line (paraphrase/tone-icon-only
  choices make players feel tricked). Bracket labels only for actions:
  `[Take the bowl]`, `[Say nothing]`. Never `[Kind]`/`[Sarcastic]`.
- Signalling order: diegetic reaction first (Nia pauses, address form
  changes, NPC repeats what she said) → journal note for consequential
  only → explicit "X will remember this" rarely, only with guaranteed
  payoff. **Payoff ledger:** choice ID, flag, payoff scene, deadline
  chapter, owner. Unpaid promise = QC failure.
- A choice with no different reaction/info/state/callback: cut it or
  make it one Elyra line. False choice is fine when each option is
  visibly noticed; meaningful choice needs information + irreversibility
  or delayed payoff.

### 3.6 Hub topics and repeat visits
Topic states: **New / Seen** (removed or greyed, never replayed verbatim)
**/ Updated** (world changed the answer — most valuable) **/
Locked-visible** (label teaches what's missing: trust/knowledge/item)
**/ Hidden** (reveals, Maren's suspicions) **/ Sticky** (trade/rest/
goodbye). 3–5 visible topics ordinary NPCs; exit always visible+sticky;
if a hub scrolls on phone, group it or move lore to optional topics.
Repeat-visit opener ladder: first meeting → immediate-repeat short ack →
post-world-change reaction before topics → long-absence recognition +
one changed detail → exhausted closing line in voice (rotated pool, not
"…" for everyone). Interrupted mid-topic (leave/die/combat): resume with
one-line in-character recap, never restart exposition. (Prompt behaviour
= 42; new-marker UI = 16.)

### 3.7 Relationships without a meter
No visible affection score, no repeatable gift/talk grind, no numeric
threshold farming. Track **authored stages**:
`Stranger → Tolerated → Trusted in danger → Trusted at rest → Known`.
Trusted-in-danger vs trusted-at-rest is Elyra's arc in system form: she
accepts Nia in combat long before she can eat/sleep/be seen tired near
her. Advancement, priority order: (1) mandatory story beats — Nia's
Ch.3 death must hurt even if optional talks were skipped; optional
deepens, never gates, grief; (2) witnessed acts (shares food, accepts
rest, protects at cost, tells truth, refuses then returns);
(3) disagreement + repair scene (never "approval −10"; disagreement
changes route, never locks main arc); (4) rituals that change meaning
(first meal served → recipe kept → Second Bowl carried to two doors →
  seat/table kept);
(5) knowledge tracked separately from warmth (Maren warms while only
suspecting). Optional talks finite, specific, consumed once
(Hades eligibility+priority logic at ~1/20 volume — copy mechanism,
never volume). Nia optional scenes complete in themselves; post-death
callbacks cite specific rituals/phrases, mandatory rituals supply
callback material for skippers. No romance meter/flirt labels unless
canon authorises.

### 3.8 World-state reactions and rumour propagation
Per settlement, reaction table: event, who could plausibly know, delay,
emotional read, line pool, expiry. Witnesses react immediately +
specifically; settlement after delay with rumour distortion (one detail
wrong, one emotionally true); distant places later/generic/not at all —
universal instant knowledge feels scripted. React per want/fear, not
town chorus. Priority: fresh personal consequence > fresh public news >
ongoing hardship > generic ambient; stale reactions expire.
Briarford budget per major event (proposal): 1 witness line + 2 rumour
lines + 1 changed repeat-visit opener. Town repopulation/change is the
progress readout (Hollow Knight Dirtmouth lesson).

### 3.9 Tone, comedy, exposition
- **Elyra literal, not quippy.** Humour from incomplete understanding of
  ordinary life. One comic mechanism per major character (literalism /
  teasing / understatement / professional bluntness / ritual politeness);
  if everyone is witty, nobody is. Joke before danger, silence after
  grief — no comic release right after death/horror/confession; next
  ordinary moment carries return of life. Running gags must evolve
  (refusal → habit → affection → grief callback) or they are fatigue.
  Silence is a line: author duration + NPC reaction; Elyra's rare longer
  sentences land as events.
- **Exposition toolkit, preferred order:** need-to-act only → argument
  (two people disagree; facts + culture split together) → biased teller
  (healer=wound, guard=breach, church=sin) → incomplete local knowledge
  (nobody in Ch.1 explains the entity) → demonstration then naming →
  Elyra's justified questions. **Knowledge split** per character: expert
  domains / naive domains (food, rest, grief, custom) / forbidden.
  Elyra never asks basics her history says she knows. **No Paimon:**
  Nia never restates the previous scene; recap = journal/objective line
  or a genuine question that moves the scene. Flag scenes where one
  speaker holds >~60% of boxes: convert to argument/demonstration/hub/
  item/environment.
- **Mobile reader requirements (writing spec; 16 implements):** one beat
  per box; meaningful input (choice/move/inspect/fight/leave) at least
  every 6–8 boxes in main scenes; typewriter fast default + instant
  option, first tap completes box, second advances, punctuation pauses
  authored sparingly; hold fast-forward through seen lines only, stops
  at choices/new lines; skip allowed with journal summary carrying goal/
  stakes/next action (never trap, never lose orientation); backlog ≥100
  lines with speaker names during conversation; auto-advance optional,
  delay scaled by chars, pauses at choices. Record estimated reading
  time on beat sheet — box count passing while dense boxes take 4 min
  is over budget.

### 3.10 Bark system depth (extends §3.4; triggers/behaviour = 47)
Trigger table **before** lines: trigger, speaker pool, job
(information/characterisation/texture), priority tier, eligibility
flags, variant target, cooldown scope, expiry, suppression contexts.
Tiers: critical info (pre-empts all) > reactive character > social
texture > idle flavour (first cut). Cooldowns at three scopes: global
floor, per-trigger, per-line lockout. **Shuffle bag** per pool, never
pure random; pool empties before repeat, refill avoids immediate last
line. Variant count scales with frequency: ≥3 is floor for rare;
combat-start/hurt/idle/rest need larger pools or longer cooldowns — if
pool can't be written, cut trigger frequency. Text-only rules: display
duration scales with chars; ≤1 ordinary bark bubble at a time; suppress
texture during dialogue/choices/after grief; silence is valid outcome.
Playtest telemetry: log bark ID/trigger/time/suppression; review 10
most-heard lines/hour — variants, cooldown, or delete.

### 3.11 Dialogue deep dive — conversation as a system (expanded 2026-12-27)

Scope: conversation mechanics/agency/state. Craft of lines = 64,
staging/camera = 55, branching architecture = 65, reachability proof
= 66, prompts = 42, presentation layout = 16. This section fills the
gap between them: what the player can *do* in a conversation, what
NPCs remember of what was said, and how dialogue volume is governed.

#### 3.11.1 Core verdict
Dialogue is Eclipsia's ordinary-life gameplay, not a cutscene with
buttons. Elyra has no persuasion stat, no gear, no dice — her social
power is **what she has noticed, learned, carried, and shared**.
Every mechanic below converts ordinary-life learning (food, rest,
custom, grief) into conversational capability. If a dialogue feature
needs a stat to justify it, it does not belong in Eclipsia.
[Proposal, consistent with §3.7 no-meter and canon no-gear.]

#### 3.11.2 Structures — spine plus three supplements
- **Authored tree/hub remains the spine** (§3.5–3.6). Supplements
  attach to it; none replaces it.
- **Learned-topic list** [Proposal]: a small set of topics Elyra has
  earned by observing/eating/helping/being taught (*bread, debt,
  mourning, church bell*), raisable with relevant NPCs. Adapted from
  keyword dialogue [Sourced: Morrowind highlighted learned keywords,
  but shared answers felt sterile]. Anti-sterility rule: a topic is
  askable at an NPC only with an NPC-specific reaction; no universal
  lore answer, no free-text typing on mobile, topic list stays short
  enough to fit one phone screen without scrolling.
- **Press / Present** [Sourced: Ace Attorney separates Talk/Examine/
  Present; Press asks for detail, Present contradicts with evidence].
  Adapted out of court: Press = "what does that word mean / why?"
  (Elyra's literalism as a verb); Present = show object/food (never a floating shard — 0 idle crystals, PB-D2)
  letter/remembered detail. Wrong Present = characterful
  misunderstanding, never a health/penalty meter.
- **NPC priority queue** [Sourced: Hades selects conversations from
  condition-filtered, priority-ordered pools, marked consumed].
  Take for sanctuary/village returns: latest event reacts first,
  consumed once, eligibility + priority — mechanism only, never
  Hades volume or gift-grinding (§3.7 stands).

#### 3.11.3 Dialogue as gameplay without stats
Adapt Disco Elysium's check grammar, reject its machinery [Sourced:
passive checks surface perceptions; white checks retryable, red
checks one-shot; failure often creates new material]:
- **Noticed** (passive): if Elyra previously observed a custom, she
  understands the line; otherwise she may misread it — and the
  misreading is written, not a locked door.
- **Learn-then-return** (white): a conversation revisited after
  learning the missing fact opens the new line. The world teaches;
  the conversation pays off.
- **One-time social moment** (red): confession, meal invitation,
  public accusation — outcome changes tone/information/trust, never
  the fixed plot destination (65 spine rule).
- **Failure is content:** blunt literal answers reveal Elyra's
  artificial nature and teach the player a social rule. A failed
  social beat that only blocks is a writing defect.
- **Investigation loop** [Proposal] for rumour/corruption scenes:
  hear claim → Press for source → inspect place/object → ask a
  second person → Present contradiction. Suits Briarford's
  human-cause investigation (§4.8.3) without detective cosplay or a
  marker journal.
- **Social set-piece** [Proposal, rare]: church questioning/village
  dispute as 3 authored rounds — claim → evidence/question/silence/
  admission → counter. Leverage only from facts learned earlier;
  losing still advances the fixed story at a cost. Reject argument
  HP, cards, repeatable persuasion minigames. No debate system until
  a scene truly needs one.
- **Inner prompts** (duty vs curiosity, Disco-adapted): proposal
  only — identity-adjacent, needs Neonyne go before any writing.

#### 3.11.4 Agency verbs
Fixed verb set on eligible NPCs, rendered as actions (§3.5 bracket
labels), each declared in data `{verb, target, conditions, effects,
response_node}` [Proposal]:
**Ask** (from player knowledge) · **Press** · **Present/Show** ·
**Give** (confirm step, irreversible, logged) · **Refuse** (explicit
decline — distinct from leaving; NPC records it, quest branches) ·
**Leave** (always available unless forced scene). A verb with no
authored response gets a short in-voice deflection, capped per NPC —
silent hiding teaches the player the verb is fake; uncapped generic
deflection is filler. Show/Give make inventory part of conversation,
which evidence-based lying (§3.11.6) requires.

#### 3.11.5 Conversation state — enter, exit, interrupt, repeat
Explicit states [Proposal]: `idle → entering → active → exiting`,
plus `suspended` (combat/cutscene/app-kill/NPC fleeing) and
`abandoned` (walk-away). Every conversation declares
`enter_conditions, exit_nodes, walkaway_allowed, interrupt_policy:
resume|restart_beat|close, resume_node, repeat_node`.
[Sourced pattern: per-NPC dialogue_state checkpoints and
visited/once semantics prevent introduction replay.]
- Walk-away is a real exit, not a soft-lock: record `last_node,
  exit_reason`; re-entry plays a one-line in-character
  acknowledgement, resumes at beat start, never mid-sentence
  (extends §3.6 interrupted-topic rule).
- Combat/app-kill suspends; once-only lines are consumed only when
  displayed *and* advanced (55 interruption matrix is the staging
  sibling; this is the writing/state side).
- Repeat talk after completion → short `repeat_node` that changes
  with world/quest state (§3.6 opener ladder owns the words).
- Forced story conversations are the only non-walkaway exception
  and must be short. Save: `conversation_id, node_id,
  visited_counts, exit_reason` (20 owns mechanism).

#### 3.11.6 Knowledge, lying, NPC memory of speech
Three stores, never blurred [Proposal; 66 owns flag correctness]:
`world_truth` · `player_knowledge` (fact + source) · per-NPC
`beliefs {fact_id, value, source: witnessed|told_by_player|rumour,
confidence, chapter_learned}`.
- A line may reference a fact only if the speaker's beliefs (or, for
  Elyra's options, player_knowledge) contain it — validator-enforced
  (§3.11.8). This is the mechanical form of §3.9 knowledge split and
  66's witness rule.
- **Lying is authored, first-class:** option tagged
  `claim {fact_id, asserted_value, is_lie}`; NPC stores the asserted
  value as belief, not truth. Later evidence (Presented item,
  witness, contradiction) flips belief to `knows_lied`, unlocking
  confrontation and closing trust-gated lines. No freeform
  deception; every lie has an authored detection path or is marked
  `undetectable_by_design` with a reason.
- NPCs remember speech acts, not just events: `told_player
  [fact_ids], player_promised, player_refused, times_interrupted`.
  They do not re-explain what they told her; they can call out a
  broken promise. Track meaningful outcomes, not exact option
  wording [Sourced: NPC-memory practice].
- Elyra lying is characterisation, not a build: early Elyra barely
  can; choosing to lie (or refusing to) is an expressive/consequential
  choice under §3.5, payoff-ledgered.

#### 3.11.7 Timing, silence, NPC initiative
- **No timers in ordinary dialogue** [Proposal]. Oxenfree's fading
  options/interruption [Sourced] depended on voice acting; Eclipsia
  is text-only mobile, reading speeds vary, and Elyra learning life
  needs contemplation. Witcher-style rare pressure timers [Sourced]
  adapt only for danger/departing person/imminent act, generous
  duration, expiry = authored silence/hesitation, never a random or
  default line.
- **Silence is sometimes the strongest option** (§3.5 class): letting
  a grieving person continue, refusing to explain her nature, not
  correcting a kind misunderstanding. Author the NPC's read of it.
- **NPC initiative** [Proposal]: NPCs may start a conversation as
  Elyra passes, call her over after witnessing help, interrupt each
  other in multi-person scenes, end a talk to return to work, or
  resume an unfinished topic later. Player interruption only in
  multi-person scenes, with the interrupted NPC reacting. Living
  Briarford without freeform chat simulation (47 owns behaviour;
  this owns the words/state).

#### 3.11.8 Volume, editing, validation, metrics
- Budgets: §3.3 stands (box ≤ ~90 chars, main scene ≤ 12 boxes,
  side ≤ 6) — stricter than generic small-team node guidance
  [Sourced: 25–60 words/node, 12–30 nodes, depth 2–3, budget all
  branches not per-playthrough]. Add [Proposal]: chapter word cap
  set *before* writing with per-NPC allocations in a manifest;
  count authored words across all branches. Cap value itself is
  unvalidated until Ch.1 dialogue is measured in-engine.
- Editing passes, each by a different agent than the author
  (maker never self-QCs, §9): structure/state → continuity/
  knowledge → voice → cut pass (target −15–20% words [Proposal;
  Sourced: cutting is where quality comes from and is usually
  skipped]) → in-engine phone-size read. No pass, no final.
- Validator additions beyond 66 reachability [Proposal]: knowledge-
  leak check (simulate belief state along paths; line references
  fact speaker cannot know), contradiction check (two values of one
  fact without belief-update effect), lie coverage (detection path
  or marked undetectable), verb/exit coverage (Leave or forced flag;
  Refuse where a request exists; repeat node exists), length lint
  vs §3.3, voice fingerprint outliers (sentence length, contraction
  rate, banned words per §3.2), near-duplicate lines across NPCs,
  random-walk simulation reporting node visit distribution and
  conversations exceeding input-gap budget (§3.9: meaningful input
  every 6–8 boxes).
- Playtest metrics [Sourced categories: branch distribution,
  time-to-decision, skip/drop-off, comprehension retell; Proposal
  thresholds]: per conversation entered/completed/abandoned + exit
  node/reason, dwell per line vs word count (advance faster than
  reading proxy = skim signal), walk-away rate by node, verb usage
  (Ask/Press/Present/Give/Refuse/Leave), lie chosen vs detected.
  Red flags: >30% abandonment at one node; Refuse/Leave never used
  (agency invisible) or dominant (content repelling); player cannot
  retell objective/who-wants-what after the conversation. Fix
  placement/length before adding content.

#### 3.11.9 Reference verdicts
| Game | Take / Adapt / Reject |
|---|---|
| Disco Elysium | Adapt noticing/learn-return/failure-as-content. Reject 24 voices, dice, clothing bonuses. |
| Ace Attorney | Take Press/Present/contradiction. Reject penalties, courtroom logic everywhere. |
| Oxenfree | Adapt silence-noticed, interruption, walk-and-talk. Reject constant timers (VO-dependent). |
| Hades | Take priority queue + consumed-once. Reject gift-grinding (§3.7). |
| Witcher 3 | Adapt rare pressure timer. Reject stat/mind-control persuasion. |
| Citizen Sleeper | Adapt artificial-person ordinary-life framing. Reject visible trust clocks — §3.7 authored stages stand. |
| Night in the Woods | Take fixed voice, ordinary hangouts, time-choice exclusivity. Reject near-identical fake choices unless Elyra's constraint is the point. |

#### 3.11.10 Chapter 1 application + gates DL1–DL7 (all NOT RUN)
Ch.1 shape [Proposal]: authored tree spine + learned-topic list
(small) + Press/Present + NPC priority queue + authored silence.
No ordinary-dialogue timers, no persuasion stat, no debate system.
- **DL1 State:** every Ch.1 conversation declares §3.11.5 fields;
  walk-away/interrupt/resume executed in-engine. NOT RUN.
- **DL2 Knowledge:** validator knowledge-leak + contradiction checks
  clean on Ch.1 data. NOT RUN (validator not built).
- **DL3 Verbs:** Ask/Press/Present/Refuse/Leave coverage per eligible
  NPC; deflection caps respected. NOT RUN.
- **DL4 Lies:** every `is_lie` has detection path or marked reason.
  NOT RUN.
- **DL5 Volume:** chapter word cap set, manifest allocations tracked,
  §3.3 box budgets lint-clean. NOT RUN.
- **DL6 Editing:** five passes recorded, cut-pass delta reported.
  NOT RUN.
- **DL7 Metrics:** abandonment/dwell/verb/comprehension logged in a
  playtest; red flags dispositioned. NOT RUN (no playtest yet).

## 4. Quest writing

### 4.0 Taxonomy, categories, pacing
Tag every quest: **one primary archetype + cost tier + risk**; audit
chapter mix, no archetype repeats consecutively. Archetypes: hunt
(named target with story, never "kill 10"), defend/hold (partial-success
state required), pursuit/tracking (staged clues), investigation
(reported beast, human cause — highest payoff, needs clue redundancy),
negotiation/social (every option costs), accompany/escort-lite
(scripted route + combat stops, walk-and-talk), delivery with
complication, exploration/discovery (no giver), collection/set (each
item a mini-narrative or it's errands), puzzle/trial (Dual-dagger verb in
world; paused Sword/Scythe gate nothing, PB-D2), avoidance (detection → combat, never instant fail), dilemma
(reserve, §2.3 T2/T3), **care/restoration** (cook/repair/tend, and
carry/deliver/listen/push/sit — the Second Bowl verbs `[Canon §31]`;
bury/replant belong to other care quests; must change town state
visibly or reads as filler), timed rescue (rare,
local clock, fail-forward). First side quest met must already contain
a turn — never teach "side = chores" in hour one (CrossCode opening
lesson: generic kill/fetch + grind feeling, fixed by escalation).
Journal categories = priority ladder (proposal): **Main / Companion /
Town & World / Exploration**, distinct icon/colour, so a returning
mobile player knows what advances the chapter. Per-chapter macro-goal
stateable in one sentence at all times, else chain is unfocused.
Pacing budget (proposal, validate): main 5–8 stages/chapter, 5–15 min
each, alternating verb families (talk→explore→fight→care/rest→climax);
side quests are canon-capped at **2 per region (10 total), ≤1 newly
unlocked per chapter** `[Canon §24.10, §31.1]` — waves below that cap,
never 3–6 per hub; companion 0–1 active, and no optional quest alters
a later main scene's outcome (texture/callback only, §4.8.1);
exploration 2–4/region, ungiven, no turn-in. Rest beat after every
climax: next objective low-intensity. Sawtooth: never two peak-combat
stages back to back.

### 4.1 Anatomy (every quest, main or side)
Giver → hook → objective → obstacles → turn/twist → resolution →
reward → world change. Write the **turn first**, reverse-engineer task.
Task is design (go/kill/carry); wrapper is writing (who asks, why,
what it turns out to be about). Same task + human cause = story.

### 4.2 Four questions (answer all, in the doc)
1. Why does this need doing?
2. Why is this person asking *Elyra*? (capability, desperation, Dual daggers)
3. Why now? (what changed)
4. What does the asker want that they aren't saying? (= the turn)

### 4.3 Side quest functions (pick one primary)
Vignette (self-contained people story), world/faction reveal, companion
development, theme echo, exploration reward, mechanic teach, town-state
change. Avoid "tie everything to main plot" trap and urgency paradox
(world ending vs helping fisherman): either lower manufactured urgency,
or make side content visibly part of survival/ordinary life — Eclipsia's
food/rest/shared-table theme does this naturally (Second Bowl).

### 4.4 Objective design
Objectives use verbs the player already has, or the quest teaches the
verb first (33 owns method). Verb inventory/chapter (42 owns verbs):
move/dash, fight (Dual live; Sword/Scythe paused, PB-D2), talk/choose,
inspect, carry, accompany, rest/eat, cleanse/restore if canon allows.
No quest teaches or requires a paused form; if a later decision unpauses
one, its unlock quest teaches it in a low-stakes objective first. Traversal
stays open (D28): early arrival is exploration, quest refusal is the soft
gate — never a border/wall ring or story-flag load gate. Structures: linear;
**parallel** (2–3 leads any-order, convergence reads which were found —
cheapest feeling of a plan); **multi-solution** (one objective, two
supported approaches already feel open; don't build every path);
branching (rare, §2.3). Side quest 3–7 stages, each a different verb
family, never fight→fight→fight. Optional objectives, three legal
kinds only: mastery / care (spare, bury, listen fully) / knowledge —
reward recognition/relationship/knowledge, never required power, never
stealth requirements; hidden optional ≤1/chapter. Counts only when
count is the point; otherwise place-based wording + generous spawns.

### 4.5 Quest state machine, failure, refusal, out-of-order
States: `Undiscovered → Rumoured → Available → Active(stage n) →
ReadyToTurnIn → Completed(outcome tag) / Botched / Refused(cooldown) /
Expired(telegraphed)`; per-objective flags required/optional/hidden/
failed-optional. **The player will not do it in your order:** quest =
state world can change from anywhere, evaluated against world state on
accept/load, not only on events. Pattern catalogue — quest doc picks
its rows; ≤2 primary fail routes/quest:
1. **Pre-completion credit:** beast killed yesterday = stage advances
   with acknowledging line ("You already…?").
2. **Refusal is content:** decline → stays Available, in-character
   reaction, later re-offer with changed line. Main refusal = Elyra-voice
   reason, objective remains. Companion refused twice = consequence
   scene + botched, never silent disappearance.
3. **Abandon ≠ fail:** side quests abandonable, progress kept, re-accept
   resumes stage.
4. **Death-to-sanctuary:** stage persists, escort/defend resets to stage
   start with acknowledging bark, carried quest items never lost.
5. **Fallback recipient:** turn-in never depends on one mortal NPC
   (letter left, shrine offering, second witness).
6. **Item loss:** quest items unsellable/undroppable or re-issuable;
   never single-copy consumable gating main progress.
7. **Leaving area:** stage pauses, journal line stays true; timed only
   fail-forward, never hard-fail main.
8. **Botched with dignity:** closing journal entry + one world reaction
   (comment, changed stall, empty chair). Silent failure reads as bug.
9. Save quest IDs + state + done-set, never list positions (§7 ID law).
Marker, log line and real condition derive from **one** quest state —
editing surfaces separately is a named bug source. Playthrough harness
covers refusal/pre-completion/death-mid-stage/out-of-order per quest.

### 4.6 Journal, objective text, rewards
- Journal = Elyra's voice: past-tense witnessed entry + present-tense
  next action (canon §31.4 worked example); one clear next action.
  Objective: verb + target + place, ≤9 words (proposal; measured Ch.1
  3–9), no lore. Stage change rewrites the line; pair past-tense journal
  sentence (what happened) + present imperative (next) — teaches story
  to skippers. Completed tab keeps outcome-tagged entries as memory;
  failed kept visible with closing entry. Exploration quests enter
  journal only after discovery (rumour entry). **Resume recap:** load/
  session start shows current main stage + one-sentence why + tracked
  side quest; exactly one tracked (46 owns display), never auto-steal
  tracking. **Four-surface rule:** every stage writes objective line,
  journal entry (≤25 words proposal), bark/reaction line, completion
  line in same pass; missing surface = QC fail. Accept title = ask in
  giver's terms; complete title = what it turned out to be about; never
  spoil turn in accept title.
- **Rewards without gear** — legal menu, 1 primary + optional
  recognition: access (shortcut/door/service), knowledge (answer/codex/
  recipe), relationship (trust stage/table seat/scene), world change
  (repaired bridge, returning villager, lit shrine), capability (form/
  skill — Dual/verb capability only, never a paused Sword/Scythe form (D26), main/companion canon-gated only), sanctuary function,
  expression (art cost flagged), recognition (name NPCs use for Elyra,
  Second Bowl ledger entry). Rotate kinds; same currency always =
  diminishing returns. Side rewards previewed honestly by *kind* before
  accept ("Alba's table will stay set" > "+50 XP"); never pay main
  progress in currency; care quests pay world-change + recognition, not
  coins, or theme inverts. Rewards informational, not controlling —
  expected payouts erode intrinsically enjoyable activity.

### 4.7 Chains, hubs, urgency, gating
Chain shapes: **serial** (A→B→C recontextualising, cap 3 links side),
**parallel-converge** (town quests feed one town-state change),
**hub ledger** (Second Bowl accumulation; reward = hub itself changing),
**giver network** (A introduces B — social graph as unlock, not "!").
Every hub needs a return reason per chapter phase (new wave, changed
barks, table scene). Never gate main behind optional; chain links gate
only within category.
**Urgency paradox stack:** corruption spreads over chapters not hours —
dialogue never says "tonight" unless a timed stage truly runs; side =
ordinary life defended, framed once early; downtime windows after
climaxes unlock side waves, before climax givers acknowledge tension
("after, if we're standing"); local clocks only inside a stage, no
global countdown, expiry only 1–2 telegraphed/chapter with journal
warning; acknowledge long delay in one line ("You came back. Most
don't.").
**Diegetic gating (quest-prerequisite side; spatial = 06/46):** legal
prerequisites named in fiction in journal/giver line — knowledge,
relationship/trust, capability (form), world state, social permission,
regional danger (soft). Hard gates sequence story, soft gates redirect
exploration; gate telegraphs its key + journal records return promise
("shrine door answers to a key you don't have yet" — never to a paused form, D26); exactly one key
source on main/companion path; soft-gated quest acceptable with giver
warning, attempt allowed, fail-forward. Never invisible level number in
text.

### 4.8 Side quests deep dive (expanded 2026-12-27)

**Verdict:** side quests are Eclipsia's *ordinary-life portfolio*, not
filler between main beats. The main quest asks whether Elyra can save
the world; side quests ask what kind of life in that world is worth
saving, and whether Elyra can take part in it. A side quest earns its
place only if removing it loses a person, a place-state, a truth about
the region, or a step in Elyra learning food/rest/care. If removal
loses only minutes and currency, cut it. [Proposal, grounded in canon
theme + §4.3 functions]

#### 4.8.1 The optional contract
Optional means three promises, all testable:
1. **Skippable without punishment.** No main progress, form, ending
   quality, or required power behind a side quest (§4.7). Skipping may
   cost knowledge, a relationship scene, a shortcut, or a changed
   town — never comprehension of the next main scene. Test: a
   main-only player can retell the chapter (§8.1).
2. **Choosable with information.** Before accepting, the player can
   estimate kind (talk/fight/explore/care), rough commitment
   (short/standard/chain link), danger, and reward *kind* (§4.6).
   Withhold the turn, never the contract. A quest that secretly becomes
   a 25-minute chain after a 3-minute pitch breaks trust.
3. **Finishable in sittings.** Every stage ends at a clean stopping
   point: journal line true, no escort/timer left running, resume
   recap sufficient after days away. Mobile sessions end mid-quest by
   default; design for interruption, not against it.

Stakes ceiling: a side quest must not upstage the chapter's main
stakes, enemies, or reveals (Avellone rule, sourced below). Local and
personal beats cosmic: one family's table, one road made safe, one
name remembered. The one exception is a companion quest whose payoff
is scheduled into a later main scene (§4.0) — and even then the
*reveal* belongs to the main scene, not the side quest.

#### 4.8.2 Reference lessons — take / adapt / reject
| Reference | Take | Adapt / reject for Eclipsia |
|---|---|---|
| The Witcher 3 | Every quest, even fetching a pan, tells a small complete story with a turn; mundane task + human cause + sincere treatment characterises the hero | Reject volume and grimdark default; Eclipsia's sincerity is warmth/rest, not cynicism. Geralt's profession justifies contracts — Elyra has no such job, so givers need desperation, witness, or table-bond (§4.2 Q2) |
| Yakuza / Like a Dragon substories | Tone counterweight: light side stories against heavy main, serious ones against light main; helped people join a visible support network; simple mechanics, strong writing | Reject absurd-comedy register and minigame sprawl; adapt the *network*: helped Briarford people reappear at the table, in barks, and in town state (hub ledger §4.7), so kindness accumulates visibly |
| NieR: Automata | Side quests carry philosophy/theme the main plot cannot pause for; small requests recontextualise the world | Reject hiding essential comprehension in optional content; theme may deepen optionally, facts needed later may not |
| CrossCode / Alabaster Dawn | Escalating chains that teach systems inside fiction; opening quests must not teach "side = chores" (§4.0) | Adapt chain escalation to Dual-dagger and town verbs (paused forms gate nothing, PB-D2); reject grind-gated chain links |
| Hades | Relationship progress through repeated small encounters and gifts, recognised in dialogue | Adapt to no-meter stages (§3.7): witnessed acts and rituals, never gift-grind or affection points |
| Daily commissions / radiant boards (genre pattern) | A readable board can signpost work in fiction | **Reject** for Eclipsia: repeatable chores invert the care theme, train skipping dialogue, and compete with authored waves. See §4.8.7 |

#### 4.8.3 Scope tiers and the Chapter 1 portfolio
Tag every side quest with a tier at pitch; tier sets budget before
writing starts (proposals, validate in playtest):
- **S — Vignette:** 3–6 min, 2–3 stages, 120–250 spoken words, one
  location, no new asset/mechanic, one turn, T0–T1 consequence.
  Job: a person, a joke with a sting, a place made specific.
- **M — Standard:** 6–12 min, 3–5 stages (§4.4), 250–400 words,
  2 locations or one location revisited changed, one choice or
  optional objective, T1 consequence with a visible world reaction.
  The default tier; most side quests live here.
- **L — Chain / companion:** 15–25 min total split into 2–3 links
  (§4.7 cap), each link independently finishable in a sitting,
  400–700 words across links, T2 consequence, payoff ledger entry
  with a named later scene. ≤1 L per hub per chapter.

**Chapter 1 portfolio `[Canon §24.10, §31.1–31.3]`:** exactly **one**
side quest — `sq_west_second_bowl`, opening after the first meal +
`flag_region_west_open`; West's second quest
(`sq_west_names_tomas_sold`) is Ch.2+, and Tomas/Vey do not speak in
Ch.1. The Ch.1 speaking ledger is full (Elyra, Nia, Maren, Alba +
unnamed Repairer and Trader, 2/2), so no investigation/town-state/
exploration/companion-lite quest may be added to Ch.1 without a canon
change cutting Second Bowl or the ledger. Those four shapes remain a
menu for *later* regions inside the 2-per-region cap, each naming its
primary function (§4.3), no two sharing archetype + verb family +
reward kind. No repeatables, no collection counter, no second hub in
Ch.1. Unfinished Second Bowl text retires at Ch.1 close
(`play_window: ch1`); completion later waits for that chapter's
authorised aged pass — it is not expired/botched (66 §7).

#### 4.8.4 Discovery and signposting (no "!" flood)
Four legal discovery channels; every quest declares one primary:
1. **Witnessed scene** — player sees the problem happen (argument at
   the well, dropped crate, empty chair). Strongest; use for the
   first side quest and companion quests.
2. **Rumour** — bark, journal rumour entry, or a named person points
   to a named person/place (§3.8 delay/distortion rules apply).
3. **Place** — the location itself asks the question (broken bridge,
   unlit shrine, tended grave with no flowers); journal entry only
   after discovery (§4.6 exploration rule).
4. **Ledger/table** — Second Bowl accumulation surfaces who still
   needs a seat, a meal, a repair. Hub quests only.
Rules: no floating "!" as the primary signal (a subtle prompt on
approach is 42's interaction language, not a quest billboard); at most
2 newly-available side quests are *advertised* at once even if more
are technically open; a quest the player walks past stays quietly
available or expires telegraphed (§4.7), never nags. Guidance follows
46: marker precision matches the verb — *find* gets an area/landmark,
*talk/return* may get a person, *investigate* gets clues, not pins.
Clue chains for investigation/discovery: three reinforcing clues
(question exists → narrows place/meaning → confirms interpretation),
each clue also readable in the journal for return-after-gap players.

#### 4.8.5 Redeeming the five tired shapes
Fetch/kill/escort/collect/deliver are not banned; *unturned* versions
are. Each needs a complication that changes what the task means:
- **Fetch** → the object is evidence, a keepsake, or the wrong object;
  returning it forces a choice (give back, keep secret, repair first).
- **Kill/hunt** → named target with a story (§4.0); the turn is why it
  is there, what it guards, or who sent Elyra — spare/cleanse/drive-off
  must be considered before kill is the only verb.
- **Escort/accompany** → walk-and-talk with scripted stops (§4.0);
  the companion teaches Elyra something ordinary en route; never a
  slow NPC with a health bar and no lines.
- **Collect** → each item is a mini-narrative or a person attached
  (§4.0); count is small, placed, and named — never "10 herbs".
  Ingredients for a shared meal are legal because the meal is the
  point; herbs for a counter are not.
- **Deliver** → the message changes on the way: Elyra learns what it
  really says, meets the person it harms, or must decide whether to
  deliver it unchanged. A delivery with no decision is a loading
  screen with walking.
Transformation test at pitch: state the turn in one sentence. "Then
she gives you coins" is not a turn. "Then you learn she wrote the
letter to herself" is.

#### 4.8.6 Tone and Elyra-characterisation portfolio
Balance the slate against the chapter's main tone (Yakuza lesson):
after a grim main stage, the newly unlocked wave leans warm/funny;
after a warm main stage, one quest may carry the chapter's sorrow.
Never unlock two grief quests in one wave; never place a comedy quest
immediately after a death scene (§3.9). Every side quest answers one
Elyra question in action, not exposition: What does she do when no
one is ordering her? What ordinary thing is she bad at? Whose table
does she return to? What does she refuse, and is the refusal kind?
If a quest could be given to any hero unchanged, rewrite the giver's
reason for asking *her* (§4.2 Q2) or cut it. Nia/Maren presence in
side content follows 63's arc quotas — side quests are where ordinary
shared scenes live, so they are load-bearing for later losses, not
decoration.

#### 4.8.7 Repeatables, radiant quests, boards
**Chapter 1: none.** Later chapters: repeatable work is legal only if
all of these hold — framed in fiction as work Elyra chooses (helping
at a kitchen, clearing a road she uses), capped (no daily reset, no
streak, no login pressure — monetization/retention mechanics are
excluded scope), varied by state (the road changes, people remember),
and never the best source of progression currency (48 owns numbers).
Procedural/radiant generation may *place* authored vignettes; it may
never *write* them. A notice board, if used, lists authored quests
with giver names — it is a signpost surface (46/42), not a generator.

#### 4.8.8 Production brief (one page, before dialogue)
Fields: title (accept + completion, §4.6) · tier S/M/L · archetype +
primary function · giver + why Elyra/why now/unsaid want (§4.2) ·
turn in one sentence · stages with verb families · discovery channel ·
wave/unlock + expiry rule · choice/optional objective (or none, said
plainly) · fail/refusal/pre-completion rows picked (§4.5) · reward
kind + consequence tier + payoff ledger entry · world reaction on
complete/botch · assets/mechanics reused (new asset = cost flag) ·
word budget · surfaces checklist (§4.6 four-surface rule).
Cost discipline: side quests reuse core verbs and existing places
(Avellone rule 4); a side quest needing a new mechanic, enemy, or
interior is reclassified as main/companion scope or cut. Writer +
designer co-own the brief (Witcher pipeline lesson): story beats and
player actions are designed together, not dialogue poured over a
finished fetch loop.

#### 4.8.9 Gates SQ1–SQ8 (all NOT RUN until Ch.1 side content is in-engine)
- **SQ1 Optional contract:** main-only retell passes; no required
  power/comprehension behind side content.
- **SQ2 Informed choice:** accept screen/journal states kind,
  commitment tier, danger, reward kind; turn unspoiled.
- **SQ3 Turn present:** every quest's one-sentence turn survives a
  cold read; no unturned fetch/kill/collect in the slate.
- **SQ4 Portfolio mix:** archetype/function/verb/reward audit of the
  chapter slate; waves ≤2 advertised; tone balance vs main stages.
- **SQ5 Discovery:** each quest found via its declared channel in
  marker-off playtest; clue chain of 3 where investigation/discovery.
- **SQ6 Sitting shape:** every stage interruptible and resumable from
  journal alone after a gap; stage dwell p90 within tier budget.
- **SQ7 World memory:** completion/botch/refusal each produce a
  visible or spoken reaction; helped people reappear (table/barks).
- **SQ8 Metrics:** §8.1 per-quest funnel reviewed; accept→complete
  <50% triggers wrapper/reward review before difficulty changes.

## 5. Lore and worldbuilding

### 5.1 Concentric rings
Ring 1 immediate (player touches: Briarford, shrine, sanctuary),
Ring 2 region (West, Aldenmere, Exodus), Ring 3 deep (Aevon, entity,
gods). Detail only what player can reach this chapter; deep lore is
ledger entries, not written scenes, until its chapter is authorised.
Chapter 1 dialogue authorised; later chapters outline only.

### 5.2 Three lore tiers
Surface (everyone: main dialogue, signs, banners), engaged (explorers:
item text, NPC topics, notes), deep (hunters: codex chains, ruins).
Lore always optional; never gate comprehension or progress on tier 3.

### 5.3 Delivery channels, in priority order
1. **Environment** — ruins, layered architecture, nature reclaiming,
   corruption placement (never Briarford plaza), three-object rule:
   one object random, two coincidence, three = story. Every significant
   prop answers "who put this here and why?"
2. **Item descriptions** — 2–3 sentences: flavour + use context + hint/
   mystery. Stats separate. Name specific people/places; imply larger
   context; emotional tone. (Dark Souls lesson, calibrated lighter:
   Eclipsia main plot explicit, worldbuilding implicit.)
3. **NPC barks/topics** — rumours, weather, faction state, reactions
   to flags (boss dead, meal done, west open).
4. **Notes/journals/signs** — short (<200 words), in-character, placed
   with purpose; longer = short story nobody reads.
5. **Codex** — optional deep lore, unlocked by doing/seeing, written
   as in-world record with bias, not wiki voice.

### 5.4 Consistency law
World bible: rules (corruption = outside entity overwriting, never an
element; white crystal = sanctuary + Elyra's Dual daggers (combat layer
only, 0 floating idle crystals, PB-D2) only; purple = corruption +
Elyra scarf/lining (D25 locked refs: no ear units, no chest/side core,
blue segmented spine core on the back — BOUNDARIES PB-D4 pointer); #14101C banner + small red cross = guidance),
names/spelling, timeline, who-knows-what, region culture/architecture,
food/language details. Continuity editor checks every batch against
canon + reveal ledger; writers may revise canon within dark-fantasy
vision only by recording change in canon/docs + digest (Neonyne rule).

### 5.5 Naming conventions
- **People:** region sound palette (preferred consonants, vowel length,
  endings, one avoided sound); West/Briarford blunt, lived-in,
  compound-friendly. Main cast differ in first letter/syllable count/
  rhythm (Elyra/Nia/Maren pass) — check additions against the full
  roster, including the S-cluster (Selene/Seraphine/Sylune/Sol/Soren)
  and A-cluster (Alba/Aevon/Ashkar/Aurelith), which must stay distinct
  in speech; canon titles at introduction (Sister Alba, Father Corvin,
  Captain Vey) are the exception to "epithets earned", not a licence
  for new ones.
  2–3 syllables most speakers; longer = age/rank/divinity/foreignness,
  intentional. Say aloud; tester stumbles = simplify. No decorative
  apostrophes. Epithets earned in story, not attached at introduction.
- **Places:** descriptor + place-word (ford/mill/watch/hollow/mere/
  gate), descriptor geographically/historically true. Ruins/sacred may
  be opaque (age signal); living towns understandable at phone-map
  glance. Region reuses 2–3 endings; regional transition audible before explained
(a naming cue, never a world border — D28 open soft gating).
- **Quests:** main 2–4 words grave concrete noun; side = person/object/
  domestic detail. Name the hook, not the task; title may change meaning
  after turn, must not spoil it; no puns on main/grief quests. Player
  titles ≠ internal IDs; renaming title never renumbers ID.

### 5.6 Journal vs codex surfaces
Keep distinct. **Journal** = Elyra voice, chronological, past-tense
witnessed events + present-tense objective — never facts she hasn't
witnessed, and naming precedes the first meal, so no entry may imply
Alba fed her before knowing her name `[Canon §31.4]`. **Codex** =
in-world record, named biased author required field (Alba's register,
church marginalium, repairer's note), never wiki voice; archive, not
delivery — nothing load-bearing lives only in optional lore
(delete-all-optional-text test). Entry: title, category (small fixed
set, proposal People/Places/The West/Crystals & Sanctuaries/Corruption —
no floating-shard companion category, PB-D2),
one-sentence teaser, body 40–150 words (proposal), author tag,
`reveal_tier`. Spoiler control: locked entries show **nothing** (titles
spoil — current id-only behaviour kept); text written to knowledge at
unlock, never silently rewritten — revelations add new entry/dated
addendum; `reveal_tier` validated vs reveal ledger. Unlock toast one
quiet line + unread pip, batched, never modal/combat/dialogue. No
"x/y collected" totals in Ch.1 (missable + totals = anxiety).
Item text template: concrete name → 1 line function plain words → 1–2
sentences naming specific person/place → optional hint; mechanics in
separate field. No gear canon: food/tools/letters/relics sell ordinary
life, not power.

### 5.7 Lore registers (consistency system)
Four maintained registers; continuity QC checks registers first, text
second:
1. **Name/spelling** — canonical spelling, pronunciation, plural/
   possessive, forbidden variants; lint near-miss spellings +
   capitalised words not in register.
2. **Timeline** — dated events, who could know by when; lore claims cite
   a row in brief (not player text).
3. **Who-knows-what matrix** — secrets × characters+player: knows/
   suspects/must-not-know + chapter learned; per-chapter forbidden-terms
   generated from matrix (existing `voice_knowledge_ch1.json` is the
   candidate seed).
4. **Reveal ledger** (§2.4) — codex tiers + briefs cite it.
Canon-change protocol: batch changing a register row includes register
diff same commit + digest report; text contradicting register = text
defect; deliberate canon change without register diff = batch defect.

## 6. Tools and data format (revised 2026-12-27; supersedes Yarn-best-fit)

Author in engine-ready text from day one, no screenplay middleman.
Current state (candidate data, QC owed) — HISTORICAL snapshot, re-verify before use: custom JSON runner
(`scripts/dialogue.gd`) + Ch.1 main/side dialogue, triggers,
voice/knowledge, Second Bowl quest JSON; measured Ch.1 ≈1,300 spoken
words, max line 81 chars (≤90 budget met with headroom). Runner limit:
no in-line conditions — conditional variants cost a bundle + selector
code, scales poorly past Ch.1; no hub-topic concept.
- **Keep custom JSON for Chapter 1.** It passes branch/flag/ledger
  validation; migration buys nothing Ch.1 needs.
- **Dialogue Manager 4.3.0 = candidate for Ch.2+**, smoke PASS
  2026-12-27, NOT integrated. GDScript-native, stateless (flags stay in
  Eclipsia save via autoloads/`extra_game_states`), readable `.dialogue`
  script, conditions/mutations/responses/random lines, optional static
  `[ID:KEY]`. Verify before integrating: v4 needs Godot 4.6+ — confirm
  Blazium 0.9.149 base + editor import + Android export, not just
  headless smoke; autoload added manually. Spike between chapters,
  never mid-chapter.
- **Migration triggers (any one):** chapter needs >~10 conditional line
  variants; writers spend more tokens on JSON structure than words;
  repeat-visit topic hubs arrive.
- **Rejected runtimes:** Yarn Godot GDScript edition young/Early Access
  (3.3, Nov 2026) + paid-tier ecosystem friction vs free-only rule;
  Ink needs .NET Godot build (language-strategy change, mobile export
  risk) or immature GDScript port, and its save blob is valid only for
  the story version that produced it — bad for patched dialogue.
  inklecate NOT INSTALLED locally (historical compile-gate discipline only, no runtime).
- Every line: stable ID, speaker, text, context, conditions, flags,
  surface, char count. Schemas/tooling generally = 56; this file owns
  writing-side rules those must honour.

## 7. ID law, save compatibility, automated validation

1. IDs forever: never rename, never reuse retired ID; text edits under
   same ID always save-safe.
2. Save stores IDs + flags only, never text/position. Mid-dialogue
   save/resume NOT supported: restart at sequence start or skip via
   seen-set — don't author sequences breaking when replayed from top
   after death-to-sanctuary.
3. Orphan IDs in old saves tolerated, never crash/drop silently
   (journal builder already preserves unknown IDs; verify seen/codex).
4. New flag default = "not yet happened"; flag rename = migration
   ticket (20 owns mechanism), never silent edit.
5. Data files carry `schema_version` + play window + one-line changelog.
Validation, priority order (existing `validate_data()` covers duplicate
IDs, missing targets, unknown speaker, empty text — add):
1. **Forbidden-terms lint** vs chapter list from who-knows matrix —
   prevents costliest leak class (Ch.1 naming entity/crystal origin early).
2. **Reachability:** every line/sequence reachable or marked
   start-only; orphans reported.
3. **Cycle/dead-end:** every path ends or choices; no `next` cycle
   without choice/flag change.
4. **Flag registry cross-check:** every flag defined once (writer/
   reader/default); set-never-read and read-never-set both reported.
5. **Budgets:** line ≤90 chars hard fail, choice 3–8 words, bark <8
   words (§3.3 owner value; 47 cites the same), objective ≤9, journal ≤25, codex 40–150 words; per-speaker
   avg words/line vs voice sheet — drift = voice-collapse signal.
6. **Name-register lint** (§5.7) + placeholder tokens all defined.
7. **Headless dialogue walk:** every sequence × every choice branch,
   branch-coverage report, flags/unlocks asserted; extend harness to
   refusal/abandon/skip-before-first-viewing paths.

## 8. Production workflow (agent team)

1. **Brief**: chapter/quest, pillar, canon refs, reveal limits with
   explicit must-not-say list, cast voice sheets, flags in/out, surfaces
   required (§4.6 four-surface), budget, authorisation gate (Ch.1
   dialogue authorised; later outline only).
2. **Beat sheet** (1 page): hook, beats, turn, resolution, world change,
   estimated reading time. **Hard gate:** no dialogue tokens before
   continuity approves beats + turn — rejected scene costs a page, not
   40 lines + integration. Biggest agent-team cost saver.
3. **Draft** in data format with IDs; barks + journal + item text same
   pass. Batch = one quest / sequence-cluster per writer ticket,
   disjoint files, integrator merges; never two writers in one file.
4. **Editing passes, fixed order, distinct questions:** purpose →
   choice-promise (choices + replies only; payoff ledger) → voice
   (name-cover, comic mechanism) → subtext (want/avoid/deflection) →
   exposition (line said only for player?) → continuity (registers,
   colour law, chapter gating; not the writer) → skim (first 6 words +
   choices only) → phone (size, tap-through, bark expiry) → read-aloud.
   Writer: purpose/subtext. Non-writer: voice/continuity/skim.
   Integrator: flags + payoff ledger.
5. **Integration**: wire flags/triggers; §7 validation green; harness
   paths incl. out-of-order/refusal/death-respawn. Candidate status
   stays until in-engine walk passes.
6. **Playtest** (§8.1). 7. **Record**: canon/registers/docs update,
   decision log, digest. Big identity/story decisions one by one,
   options + "you decide".
Word budgets (proposal, grounded in measured Ch.1 ≈1,300 spoken words):
full chapter main 2,500–4,000 spoken words (300–450 lines), side quest
250–400 each, barks 60–100 lines, journal/codex 1,500–2,500 words.
Exceeding = coordinator scope decision, not writer prerogative.
4,000 words ≈27 min pure reading — mobile ceiling per chapter.

### 8.1 Comprehension playtest + quest metrics
Separate comprehension from appeal; open questions, never "was that
clear?" Battery: unprompted retell (what happened / Elyra wants / next
action); character recall (want, not just function); choice-expectation
(predict before, match after — surprise at Elyra's line = fail, at
consequence may be intended); skim cohort; skip cohort (journal carries
goal/stakes/next); return-after-gap (journal/objective only); name test;
bark-fatigue session (10 most-heard reviewed); marker-off navigation by
journal + world words (feeds 46). Scorecard (5–8 testers, counts not %):
goal recall ≥4/5, causal links correct/total, character distinction
≥4/5, confusion log — same confusion ≥2 testers = writing fix ticket.
"I liked it but didn't know where to go" = FAIL. "Understood, Elyra
cold" may be correct early arc — judge vs arc, don't flatten.
Per-quest metrics (test logs first): offered/accepted/declined/
abandoned/botched/completed(outcome), stage funnel, stage dwell
median+p90, deaths/stage, journal opens/stage (confusion proxy),
accept→first-progress time, optional uptake, dialogue skip rate.
Triage (proposal): funnel cliff >30% between stages = blocker; side
accept→complete <50% = wrapper/reward problem before difficulty;
journal opens >3/stage = objective line failing; p90 dwell >3× median =
guidance failure. Quantitative says what, think-aloud says why.

## 9. QC checklist (maker never self-QCs substantial writing)
> Gate status 2026-12-28: NOT RUN until run (not a pass); owner: 13 (writing, dialogue, quests, lore registers); unblock: run the named proof below and record evidence. Code QC is independent (maker never self-QCs); no art-QC gate — Neonyne look verdict decides art.
- [ ] Beat sheet approved before dialogue; turn written first
- [ ] Four quest questions answered; primary function named
- [ ] Voice sheets exist; name-cover test passes
- [ ] Every line: job, ID, surface, budget, conditions, flags
- [ ] Branches merge; graph validates; no dead ends/soft-locks
- [ ] Reveal ledger respected; no future-chapter leaks
- [ ] D24–D28: no idle-crystal/ear-unit/chest-core description (D24/D25), no quest teaches/requires/rewards paused Sword/Scythe (D26), no border/story-flag load gate written as story gating (D28)
- [ ] Lore tiered; critical path clear without optional text
- [ ] Environment/item/bark delivery used before exposition dialogue
- [ ] Journal/objective clear; marker optional; reward canon-legal
- [ ] Archetype + cost/risk tagged; chapter mix audited; waves paced
- [ ] Side quest tier S/M/L + optional contract + discovery channel declared (§4.8); turn in one sentence; no unturned fetch/kill/collect
- [ ] Consequence tier declared; T1+ payoff scheduled in ledger
- [ ] Every choice class-tagged; consequential has payoff + deadline
- [ ] Fail routes ≤2 picked; refusal/botched/pre-completion authored
- [ ] Hub topics stated; exit sticky; repeat openers written
- [ ] Relationship advance = beats/witnessed/ritual/repair, no grind
- [ ] Reactions respect who-knows, delay, expiry
- [ ] No quip after grief/horror; no companion restating prior scene
- [ ] Bark trigger table before lines; shuffle bag + fatigue telemetry
- [ ] Names pass palette/distinctness/read-aloud; registers updated
- [ ] Four surfaces per stage; accept title doesn't spoil turn
- [ ] ID law honoured; §7 validation green (forbidden terms, reachability,
      flag registry, budgets, headless walk)
- [ ] Nine editing passes done; voice/continuity/skim by non-writer
- [ ] Comprehension/skim/skip/return-after-gap/marker-off tests run
- [ ] Playthrough harness PASS incl. refusal/out-of-order paths
- [ ] Canon/registers/docs/decision log updated; digest reported

## 10. Common failures
Exposition dumps; voice collapse; fetch quest with no turn; urgency
paradox; lore gating progress; branching explosion; choice text lying
about Elyra's line; NPCs not reacting to world change; writing later
chapters' dialogue before authorisation; treating workflow proposals
as canon; silent quest failure; unpaid "will remember" promises;
affection-meter grind; companion restating scenes (Paimon); quest-log
flood on town arrival; codex titles spoiling locked reveals; flag
rename without migration; copying Hades/Witcher volume instead of
mechanism.

## 10A. Foreshadowing & setup/payoff (added 2026-12-27)

**Target: invisible on first play, obvious on replay.** A twist feels
surprising yet inevitable; setup without payoff is a broken promise,
payoff without setup is cheating. Long-range ledger home stays 65 /
canon `story/gdd-canon.md` §36.5; this section owns the plant craft. Reveal rationing: 59.

1. **Ledger both ways:** every major reveal records plant, echo,
   payoff, channel, chapter, innocent reading, true meaning. Audit
   forward (every emphasised detail pays off) and backward (every
   payoff was planted). No orphan plants/payoffs.
2. **Every plant has a surface job** in its own scene (character,
   place, humour, conflict, gameplay), buried in ordinary business.
   Never linger, never repeat at chapter ends, never say the same
   fact in dialogue + lore + environment at once.
3. **Split long setups:** early plant → distant echo → late
   recontextualisation; reminders change form and add context, they
   do not repeat. Mechanical foreshadowing teaches a rule in play
   before story depends on it; environmental plants stage evidence
   players infer from (dressing: 32).
4. **Foreshadow the question, not the answer.** Aevon-created-Elyra
   (finale-only, canon): anomalies, incomplete divine records,
   artificial personhood, gods' accounts not fitting. Never combine
   creator + Elyra + unique trait in one trace; **one origin trace
   per chapter cap**, rotating channel. Accumulated uniqueness can
   confirm as surely as one explicit line — audit the sum.
5. **Fairness is miss-proof:** optional clues deepen, never carry.
   ≥3 necessary traces on the main path, each with a plausible
   innocent explanation (open world: players skip things).
6. **Red herrings resolve:** other god / church / corruption /
   merely-awakened readings each get a discoverable innocent
   resolution. Misdirect via character ignorance or incomplete
   records; authoritative narration never asserts what a reveal
   contradicts.
7. **Dramatic irony sparingly:** player-knows-more cannot carry the
   Aevon secret pre-finale; reserve for small dangers, others'
   misconceptions, replay second meanings.
8. **Nia (dies end Ch.3, canon): foreshadow attachment and choice,
   never death.** Protective habits, shared routines, future plans,
   Elyra valuing ordinary life; dragon-scale threat established
   generally. Banned: farewell speeches, keepsake transfers, "if
   anything happens to me", sudden tragic backstory, repeated
   mortal rescues. The shielding fits her character in retrospect
   without being telegraphed.

Gates FH1–FH5 **NOT RUN**: guess gate (fresh players don't confidently
name Aevon-as-creator or Nia's death early), retrospect gate (≥3
traces recalled with innocent readings), miss gate (skipping optional
content stays fair), ledger gate (no orphans/unresolved herrings/cap
breach), replay gate (early scenes gain meaning, not awkwardness).
Failures: telegraphing, everything-feels-like-a-clue, retroactive
vague plants, contradictory clues, lore-only exposition, death-flagging.


## Sources (researched 2026-12-27, own-wording synthesis)
- Narrative design framework, rings, dialogue types: https://skillmd.com/skills/michaelschecht/narrative-design-2
- Narrative design document structure, line tables: https://gamedesign.guide/practice/practice/narrative-design-document-template
- Voice pillars, lore tiers, workflow: https://skillmd.com/skills/majiayu000/narrative-designer
- Game script vs narrative design, spine, bible: https://www.trifleck.com/blog/how-to-create-a-good-video-game-script-complete-guide
- Quest turn, four questions, functions: https://skrib.com/blog/quest-design-and-narrative-structuring-side-quests-that-matter
- Quest structure, branching cost, state: https://mythstead.com/dialogue-and-quests
- Quest anatomy, state machine: https://aevon.ink/blog/quest-design-narrative-designers
- Environmental storytelling, iceberg, item text: https://datafield.dev/video-game-design/part-05/chapter-22/key-takeaways.html
- Three-object rule, layers: https://ludolib.net/en/game-design--and--art/game-art/creative-art/environmental-storytelling
- Dialogue systems, skim-reader, barks, localisation: https://datafield.dev/video-game-design/part-05/chapter-21/key-takeaways.html
- Ink vs Yarn Spinner, Godot support, line IDs: https://mythstead.com/blog/yarn-spinner-vs-twine-vs-ink
- Alabaster Dawn pacing/mystery/dialogue charm: https://insertcoingamer.com/en/reviews/alabaster-dawn

### Expansion sources (2026-12-27 Scout sweep)
- Quest taxonomy/cost: https://videogames.org.uk/tim-cain-s-9-quest-types-explained-how-modern-rpgs-split-the · https://skillmd.com/skills/revfactory/quest-design-patterns
- CrossCode generic opening quests: https://the-avocado.org/2021/05/07/indie-developer-interview-radical-fish/?amp=1 · chain escalation https://caneandrinse.com/crosscode/
- Quest categories ladder: https://www.teyvatalmanac.com/quests/ · Death's Door structure https://gameinformer.com/afterwords/2021/09/22/afterwords-deaths-door
- Objective structures/multi-solution: https://gamedesign.gg/articles/quest-design/ · https://www.strayspark.studio/blog/designing-quest-system-players-want-to-complete
- Out-of-order/state quests: https://gamedevsuperpowers.com/lessons/quests-and-objectives/ · Horizon graph https://www.guerrilla-games.com/media/News/Files/GDC2017_Szczepanski_BuildingNonLinearNarrativesInHorizonZeroDawn.pdf
- Fail states/soft-locks: https://pulsegeek.com/articles/define-quest-fail-states-and-recovery-paths/ · https://pulsegeek.com/articles/branch-safe-quest-design-to-prevent-softlocks/
- Branching cost: https://gamedesign.gg/articles/branching-structures/?utm_source=share&utm_medium=social&utm_campaign=article-share&utm_content=branching-structures · consequence visibility https://www.gamedeveloper.com/marketing/10-key-takeaways-from-the-quest-design-of-cyberpunk-2077-and-the-witcher-3
- Rewards: https://loreteller.com/access/designing-satisfying-progression/ · Hades relationship economy https://thedailycheckpoint.com/hades-analysis/
- Choice design: https://www.strayspark.studio/blog/designing-dialogue-trees-branching-narrative · https://storyflow-editor.com/blog/how-to-write-branching-dialogue/ · https://writers-atlas.com/entry/delayed-consequence/
- Hub conversation: https://www.gamedeveloper.com/game-platforms/analysis-conversation-design-in-games · https://blog.arcweave.com/webinar-design-advanced-dialogue-trees/
- Hades dialogue system: https://gamedevsuperpowers.com/case-studies/breathing-life-into-greek-myth-the-dialogue-of-hades/ · https://teemo.dev/game-design/hades/systems/narrative-gating-and-relationship-system/
- Barks: https://gamedesignerx.com/blog/barks-that-don-t-wear-out-budgets-cooldowns-and-priority-for-reactive-dialogue · https://pulsegeek.com/articles/dialogue-barks-timing-and-cooldown-best-practices/
- Reader systems: https://skillmd.com/skills/gabrielmoreira/visual-novel
- Naming: https://fantasymapgenerators.com/blog/fantasy-kingdom-city-names/ · https://jazudu.com/blog/how-to-name-npcs-towns-items/
- Codex/lore delivery: https://gamedesign.gg/articles/lore-design-and-delivery-systems/ · https://talescape.com/en/bards/documentation/writing/codex
- Dialogue Manager: https://dialogue.nathanhoad.net/v4.x/conditions-and-mutations · https://dialogue.nathanhoad.net/v4.x/upgrading-versions · https://dialogue.nathanhoad.net/v4.x/translations
- Yarn Godot status: https://yarnspinner.dev/blog/yarn-spinner-3-3-release/ · Ink Godot: https://deepwiki.com/paulloz/godot-ink/1.1-installation-and-setup
- Story playtesting: https://gamesuserresearch.com/how-to-playtest-your-games-story/

### Side-quest expansion sources (2026-12-27)
- Avellone rules, Witcher 3 / Yakuza 0 / Gothic lessons: https://www.gamedeveloper.com/design/designing-side-quests-study-these-7-games-and-some-chris-avellone-pointers-
- Witcher quest-design masterclass (every quest tells a story, writer+designer co-design): https://www.pcgamesn.com/the-witcher-3-wild-hunt/the-witcher-quest-design-cd-projekt-masterclass
- Like a Dragon substory priorities (tone balance, character deep-dive, freedom of pace): https://www.pcgamer.com/games/rpg/like-a-dragon-series-director-sums-up-why-sidequests-are-essential-to-a-great-rpg-with-a-single-metaphor-a-good-main-dish-alone-will-not-earn-you-a-michelin-star/
- Optional-content purpose/commitment/reward framing: https://www.littlelegendgame.com/designing-side-quests-players-want-to-complete.html
- Environmental clues vs markers, clue chains, uncertainty costs: https://androidexperto.com/rpgs-with-branching-secrets-environmental-storytelling-vs-marker-based-quest-design/

### Dialogue deep-dive sources (2026-12-27)
- Keyword dialogue / dialogue systems: https://datafield.dev/video-game-design/part-05/chapter-21/index.html
- Ace Attorney Press/Present: https://aceattorney.fandom.com/wiki/Trial
- Disco Elysium checks: https://discoelysium.com/devblog/2016/09/19/on-skill-checks · https://gamers.wiki/en/games/disco-elysium/wiki
- Social conflict structure: https://compendium.tallmove.com/mechanics/social-conflict
- Oxenfree timing/silence: https://kotaku.com/oxenfree-the-kotaku-review-1753813513
- Witcher 3 timed choices: https://www.gamepressure.com/thewitcher3/meeting-npcs/za7856
- Hades dialogue priority pools: https://www.christi-kerr.com/post/how-the-dialogue-system-in-hades-rewards-failure
- Citizen Sleeper clocks: https://www.newscientist.com/article/2318969-citizen-sleeper-review-a-cyberpunk-rpg-with-an-emotional-core/
- Night in the Woods choices: https://gemelog.jp/en/games/night-in-the-woods/
- Conversation state checkpoints: https://blog.arcweave.com/webinar-design-advanced-dialogue-trees/ · visited/once: https://yarnspinner.dev/docs/cheat-sheet/
- Conditions/mutations pattern: https://github.com/nathanhoad/godot_dialogue_manager/blob/main/docs/Conditions_Mutations.md
- Node/word budgets: https://gamedesignerx.com/blog/branching-dialogue-that-doesn-t-explode-node-budgets-and-structures-for-small-teams
- Cutting/editing: https://www.gamedeveloper.com/design/does-your-video-game-have-too-many-words-yeah-probably-
- Dialogue review lenses: https://skillmd.com/skills/cmdkvn/dialogue-review
- Narrative telemetry/comprehension: https://domer.io/blog/narrative-structure-in-games-gameplay-storytelling
- Dialogue mechanics taxonomy: https://gamemechanics.pro/en/mechanics/dialogue/

### Foreshadowing expansion sources (2026-12-27)
- https://pathofprose.com/guides/setups-and-payoffs/ · https://www.quillandreed.co.uk/resources/writing-craft/how-do-i-foreshadow-without-giving-the-twist-away · https://learn.sharebox.app/storytelling-in-games/2-2/ · https://www.britannica.com/art/dramatic-irony
