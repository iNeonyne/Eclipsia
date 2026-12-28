# 64 — Scene-Writing Craft: Beats, Subtext, Silence, Phone Dialogue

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
> **Summary card:** Scene-level writing craft: subtext, beats, silence, phone dialogue economy. 13 owns the writing system, 55 staging.
> **NOT RUN owner:** roles/02 + roles/13. **Unblock:** sample scenes passing read-aloud/subtext checks; no sample line is canon.

Researched 2026-12-27. Eclipsia is a **3D isometric, pixel-textured, dark-fantasy action
RPG, mobile-only Android**, Blazium 0.9.149 + GDScript, agent studio, Chapter 1
(Briarford/West) first, **text dialogue only — no voice acting** `[Canon]`. Canon
(`../story/gdd-canon.md`) is story/design truth, the master
directive is process authority, Neonyne's latest direction wins over both. **This
Playbook invents no canon and no canonical dialogue.** Every sample line below is
`[Proposal — illustrative]`, written to show a technique, never to be pasted into the
game as approved text. Excluded, never researched here: localization, accessibility,
marketing, monetization.

**Labels:** `[Canon]` locked in gdd-canon/BOUNDARIES · `[Sourced]` supported by a cited
source in §20 · `[Proposal]` Eclipsia recommendation/threshold, not measured ·
`[Unknown]` deliberately open — do not fill silently. Certainty: moderate for
named-writer interviews and long-standing screenwriting craft (McKee/Mamet as summarised
by secondary sources), low for SEO dialogue blogs — checklists only, never authority,
never copied verbatim. Where a source is a review rather than the maker, it is used as
evidence of effect, not of intent, and said so.

**Boundaries — who owns what.** This Playbook owns **scene-level craft**: how one
scene's beats and lines work — goal/conflict/turn, entering late/leaving early, subtext,
show-don't-tell inside a scene, emotional beats, silence/pauses, grief/comedy timing at
line level, exposition without lectures, dialogue economy on a phone, playable vs
watched beats, voice differentiation *in the exchange*, scene editing passes, agent
read-aloud substitutes, scene comprehension testing. It does **not** re-own: the writing
system — quest structure, choice classes, consequence tiers, word budgets per chapter,
bark arbitration/priority/cooldowns, voice cards/sheets, hub topics, payoff ledger, ID
law, data format (**13** — 64 applies 13's budgets inside a scene, never re-tables them
as its own); staging/blocking/camera/skip/replay/scene director (**55** — 64 says *what
beat must land*, 55 says *where bodies stand so it lands*); truth tiers, reveal
rationing, who-knows-what, canon governance (**59** — 64 never decides what may be
revealed, only how a permitted reveal is worded); environment dressing (**32**),
interaction prompts (**42**), UI layout (**16**), ambient NPC behaviour (**47**), audio
(**14**), tutorial method (**33**). One-line test: **13 = the writing system; 59 = what
is true and when it may be known; 55 = how the scene is staged; 64 = whether these
twelve boxes, in this order, make a player feel and understand the turn.** Summarise +
link owners, never a second table of their numbers. Coordinator to add the
BOUNDARIES/ROUTER row — not done here; not synced = not done (BOUNDARIES standing rule).
---

## 1. Verdict in one page

Chapter 1's problem is not word count, it is **unbroken watched length**. The review
finding this Playbook answers: ~838 spoken main words across 15 sequences `[per brief;
Verify against tree — 13 measured ≈1,300 spoken words including side content, so state
which denominator any future count uses]`, with scenes running to **24 boxes with no
input**. 838 words is small. Twenty-four consecutive taps that change nothing the player
controls is large. On a phone, in text only, with no actor to carry a flat exchange,
that is where a story-pillar game teaches players to mash advance — and a player trained
to mash in Chapter 1 will mash through the scene the whole game was built to land.

Five rules carry most of the weight:

1. **Every scene turns a value, or it is not a scene** `[Sourced: McKee via secondary
   summaries]`. Name the value at box 1 and at the last box — refused→fed,
   stranger→named, safe→hunted, certain→doubting. Same charge both ends = exposition in
   disguise: cut it, merge it, or demote it to bark/journal/environment (13/32 own those
   surfaces). A meal where Elyra is merely told things while soup exists is a non-event;
   a meal where she refuses care and then, at a cost she notices, accepts it is a scene.
2. **Subtext is the scene; text is its cover** `[Sourced]`. People in good scenes rarely
   say what the scene is about; they argue about soup, seating, manners, a recipe — and
   the argument is about whether Elyra is a person who may be cared for. If a line
   states the emotion, the relationship, or the theme directly, first try to replace it
   with a tactic: deflect, offer, withhold, mishear literally, do a small task instead
   of answering.
3. **Silence is a line, and it must be authored like one** `[Canon-adjacent: 13 §3.9]`.
   In text-only dialogue a pause has no actor's face to sell it, so it needs a withheld
   action, a visible reaction from the other person, and a duration the staging (55) can
   hold. Joke before danger, silence after grief `[13]`; no comic release right after
   death/horror/confession. Elyra's comedy is literal misunderstanding of ordinary life,
   never quips `[Canon/13]` — the joke is that she is sincere.
4. **Economy is measured in taps-to-input, not only words** `[Proposal]`. 13 owns
   chapter budgets and the ≤90-char line; inside a scene, 64 proposes: one beat per box,
   meaningful input (choice / move / inspect / fight / leave) at least every 6–8 boxes
   in main scenes (restating 13 §3.9 as the scene rule it already is), no main scene
   over 12 boxes without a playable beat or a named exception, and any 13–24-box
   sequence split, interleaved with play, or justified in the ticket by the turn it
   alone can carry. The 24-box finding fails this on sight.
5. **Agents cannot hear a scene by rereading it** `[Sourced: table-read craft]`. Silent
   rereading fills in intended pauses, voices, and meanings. The studio substitute is a
   disciplined cold-read protocol (§13): non-author agents, names covered, lines
   shuffled, skim-only and skip-only cohorts, timed tap- through at phone size — plus
   comprehension retell by someone who did not write it (§14). Maker never self-QCs a
   scene (58).

**Chapter 1 scope:** craft rules and a rework method for existing authorised dialogue;
**no new scenes, no later-chapter dialogue** — later chapters are not authorised
`[Canon]`, so every technique below is demonstrated on Chapter 1 shapes (meal, naming,
sanctuary, boss threshold) or labelled generic. The Alba soup thread is the worked
example (§15) because canon already loads it: first meal, ordinary want, recipe kept,
South failure, epilogue echo `[Canon]` — a ritual object that can carry subtext across
chapters without anyone lecturing about it.
---

## 2. Where Chapter 1 actually is [Verify before rewriting]

Facts from brief, 13, 55, canon as read 2026-12-27; re-check, do not trust this file
over the tree.

- **Authorisation** `[Canon]`: Chapter 1 dialogue authorised; later chapters outline
  only. Scene craft for Ch.2+ is pattern, never drafted lines.
- **Corpus** `[per brief/55]`: `data/dialogue_ch1_main.json`, 15 sequences (`ch1_wake` …
  `ch1_close`, + early solo/escort variants); Second Bowl side file, 7 sequences. ~838
  spoken main words `[per brief]`; 13's ≈1,300 includes side/barks/journal —
  **denominator discipline:** every future report states main / side / bark / journal
  separately or the number is meaningless.
- **The defect** `[per brief, review finding]`: scenes up to 24 boxes, no input. Against
  13's own proposals (scene ≤12 boxes main / ≤6 side; input every 6–8 boxes) this is
  already a fail by existing rules — 64's job is the craft to fix it without losing the
  turn, not a new budget to excuse it.
- **What already works, keep:** line ≤90 chars met with headroom (max 81 measured, 13
  §6); typewriter + tap-complete-then-advance + skip exist (55 §1); choices are
  flavour-only large buttons — honest, but flavour choices must still be *noticed* (13
  §3.5).
- **Voice anchors** `[Canon]`: Elyra confused by jokes, takes them literally; Selene
  teases her, warm older-sister, never raises Nia's death unless Elyra does; Alba warm,
  non-political village priestess of Seraphine, gives the first meal; Nia Briarford
  girl, Alba's niece, place at Alba's table, dies end Ch.3 shielding Elyra; Maren Holt
  travelling healer, suspects, says nothing (silence is his arc — scene craft must not
  make him chatty about the wrong thing); West theme grief held alongside ordinary life.
- **Reveal caps bind every line** `[Canon/59]`: no creator truth, no entity explanation,
  church minimal in Ch.1 beyond Alba/ banners, Tomas quarantined Ch.2+. A beautifully
  written line that leaks is a defect, not a trade-off. 59 owns the caps; 64 owns not
  needing the leak to make the scene work.
---

## 3. Reference verdicts — take / adapt / reject

Benchmark ≥3 reference games for substantial work `[Canon process]`; six here, each for
a different scene mechanism. Volume is never copied; mechanism is.

| Reference | Take | Adapt to Eclipsia | Reject |
|---|---|---|---|
| **Hades** (Supergiant) `[Sourced]` | Subtext over statement — Kasavin: a good story makes you imagine more than is there; Thanatos' reproach implies history without narrating it. Reactivity: characters notice small player-state changes, which makes them feel alive. Narration supplements, never underlines subtext. | Notice-the-small-thing lines at scene scale: Alba notices Elyra holding the bowl wrong / standing to eat; Nia notices a shard settle. One specific noticed detail per scene beats three generic warm lines. | 21,000+ voiced lines, full VO performance carrying flat text. Eclipsia is text-only and ~838 main words in Ch.1; Hades' *density of reaction* is the lesson, its volume is the anti-lesson. |
| **CrossCode** (Radical Fish) `[Sourced, reviews]` | A protagonist who can barely speak (Lea's hard-coded single words) still reads as expressive through portrait/emote, timing, and other characters' reactions to her limits. Restraint amplifies charm; misunderstanding is comedy and pathos at once. | Elyra is not mute — do not copy the constraint — but copy the *reaction economy*: her short/literal line + Nia/Alba's reaction does the emotional work. Portrait/emote cue is a beat, not decoration (55 stages it). | MMO-banter volume, meme register, companions explaining Lea to the player. Elyra must never be narrated by a Paimon (13). |
| **Disco Elysium** (ZA/UM) `[Sourced]` | Interiority as dialogue: skills as facets of one mind argue, so exposition arrives as conflict, not lecture. Rewriting as the method — most content rewritten, much of it twice; collective card-by-card editing. Failure-forward lines: a bad outcome still characterises. | Elyra has no skill-voices `[Canon: no such system]` — adapt the principle only: her shards/halo as *visible* reaction beats (55 §5.4) and self-argument rendered as tactic change, not inner monologue boxes. Adopt the rewrite ratio as expectation: first draft is raw material. | ~1M-word scope, political-lecture scenes, encyclopaedia dumps. A Ch.1 scene that needs Disco volume has failed economy before it has succeeded at depth. |
| **Night in the Woods** (Infinite Fall) `[Sourced]` | Town alive without the player: minor characters run small arcs whether you stop or not; history with places/people predates the protagonist; dialogue script carries staging commands (walk, wait, look) inline, so pauses/reactions are authored in the text, not hoped for. | Briarford table/stall/street beats that proceed if Elyra leaves; Alba–Nia history shown by shorthand Elyra (and player) must infer. Author pause/reaction cues in scene data for 55 to stage. | Hangout-game pacing as main-scene pacing; texting-register comedy. Eclipsia main scenes are action-RPG thresholds, not evenings. |
| **Hollow Knight** (Team Cherry) `[Sourced, reviews/analysis]` | Minimalism: character defined by action (Hornet introduced by battle), sparse NPC lines, town repopulation as progress readout, refusal to over-explain making inference personal. | Boss/threshold scenes: let the fight introduce, dialogue only turn the screw. Briarford change after events shown by who sits where (13 T1 texture), not announced. | Souls-obscurity as delivery plan (59 already rejects): main-path comprehension may not depend on inference. Ambiguity for meaning, never for what to do next. |
| **Screenwriting craft** (McKee/Mamet/Goldman via summaries) `[Sourced]` | Scene = action through conflict turning a value; beats as tactic/reaction pairs; Mamet's who-wants-what / what-if-not / why-now; enter late, leave early; subtext under a surface topic. | Translate every term into boxes/taps (§4): a beat is 1–3 boxes; the turn is the box after which advance feels different; leaving early is ending on the strongest line/image, not the goodbye. | Film assumptions: actors, close-ups, 90-minute arc compression, dialogue that only works performed. If it needs a face the iso camera cannot show, rewrite it as action/object/reaction. |

**Cross-reference rule** `[Proposal]`: a scene ticket citing a reference must name the
mechanism borrowed ("Hades noticed-detail", "CrossCode reaction economy") — "like Hades"
is not a brief.
---

## 4. Scene anatomy — goal, conflict, turn

### 4.1 The five questions (before any line)

Answer in the beat sheet (13 §8 hard gate: no dialogue tokens before continuity approves
beats + turn). 64 adds scene precision:

1. **Whose scene is it?** One driver, even if they say least. Often Elyra drives by
   refusing; Alba drives by offering. If two characters drive equally, it is two scenes
   stapled — split.
2. **What do they want, concretely, in the next two minutes?** Playable want, infinitive
   form: *to get her to sit*, *to leave without owing*, *to be named without being
   claimed*. Life goals ("to be loved") are subtext, never the stated want.
3. **What is in the way?** Strongest obstacle is another want, not a locked door
   `[Sourced]`. Alba wants Elyra seated and fed; Elyra wants to remain unindebted and
   ready to fight. Both are kind. That is conflict without a villain — Eclipsia's home
   turf.
4. **Why now?** Mamet's third question. If the scene could happen any evening, it is
   texture (bark/hub), not a main scene. Main scenes sit on thresholds: first meal,
   naming, sanctuary waking, boss door — moments after which return is different.
5. **What value turns, from what to what?** Write both charges. Refused→accepted (care),
   unnamed→named, weapon→guest, certain→doubting. No turn = cut/merge/demote (§1 rule
   1).

### 4.2 Beats are tactics, not topics

A beat = one tactic + the reaction it forces `[Sourced: McKee beat analysis]`. Name
beats as gerunds revealing subtext: *offering → deflecting → insisting-by-task →
mishearing-literally → sitting-without-agreeing*. If consecutive beats use the same
tactic with no change in pressure, cut the repeat — that is where 24-box scenes come
from: five boxes of offering, four of refusing, none of turning. Most Eclipsia main
scenes need **3–6 beats** `[Proposal]`; at 1–3 boxes per beat that lands inside 13's
≤12-box main budget naturally. A scene needing 8+ beats is a sequence: interleave play
(§10) or split at the turn.

**Beat menu** `[Proposal]` — pick, don't stack: offer / refuse / deflect-with-task /
literal-mishear (Elyra) / tease (Selene, Nia within limits) / withhold (Maren) /
notice-a-detail / name-a-thing / ask-the-wrong-question / answer-the-unasked / ritual
action (serve, sit, pour, mend) / silence (§7) / exit-threat / return. Every beat must
change what the next tactic can be.

### 4.3 Entering late, leaving early — in taps

"Come in late, get out early" `[Sourced, Goldman/Field summaries]`: start after setup,
end before wind-down; audience fills arrivals and exits. Phone translation:

- **Enter on friction, not arrival.** Skip greetings, seating logistics, "you must be
  hungry" throat-clearing unless the greeting itself is the tactic (Alba's welcome *is*
  an offer Elyra must refuse — then it earns its box). First box should already contain
  want or obstacle.
- **Leave on the turn.** Last box = strongest line, image, or action (she sits; the bowl
  is empty; the name is spoken and not taken back). Goodbyes, thanks, next-objective
  restatement belong to journal/objective/bark (13), not the scene's final tap.
- **Comprehension bounds the cut** `[Sourced]`: enter as late as a first-time player can
  still answer who/where/what-wanted. Skim/skip cohorts (§14) test exactly this
  boundary.
- **Draft-full-then-cut exercise** `[Proposal]`: write the scene with arrivals/goodbyes,
  then delete first and last beat and re-read. If nothing breaks, they were never beats.

### 4.4 Scene shapes that fit Eclipsia

`[Proposal]` — shapes, not canon events: **Threshold** (sanctuary/ boss door: want =
pass/enter, turn = price named or refused); **Table** (meal/rest: want = care
given/refused, turn = ritual accepted or broken); **Naming** (identity offered/claimed/
re-chosen); **Argument** (two biased tellers, exposition as disagreement, §9);
**Aftermath** (short, quiet, one noticed detail, no summary); **Threshold-comedy**
(literal beat before danger, §8). A scene fitting no shape and turning no value is
probably a hub topic wearing a cutscene's clothes — demote it.
---

## 5. Subtext — writing the scene under the scene

Subtext is the gap between what is said and what is meant `[Sourced]`: a fight about
dishes is about the marriage; an argument about whether soup needs salt is about whether
Elyra may have preferences, i.e. be a person. Kasavin's version: the story should make
the player imagine more than is there `[Sourced]`. Techniques, in order of preference
for Eclipsia:

1. **Surface topic with a load-bearing object.** Soup, seat, recipe, name, banner,
   grave, bowl. The object must already matter in canon or be planted as ritual (13
   running-gag evolution: refusal → habit → affection → grief callback). Talk about the
   object; mean the relationship. Test: summarise the scene without the object — if the
   summary is unchanged, the object was decor.
2. **Tactic instead of confession.** Characters speak to *get* something, not to report
   feelings `[Sourced]`. Replace "I am afraid to need people" with refusing a chair,
   standing to eat, asking what the meal costs. Replace "I care about you" with saving a
   seat, remembering how she takes it, cooking the thing again badly in another region
   `[Canon soup thread]`.
3. **Deflection that reveals.** The question not answered, answered late, or answered
   about the wrong thing tells the player where the wound is. Maren deflects by treating
   a wound; Elyra by literalising a metaphor; Alba by feeding. Deflection must be
   *noticed* by someone in-scene or it reads as a writing error.
4. **Asymmetry of knowledge.** One character knows more (Maren suspects; Alba knows
   Nia's mother; player may know more than Elyra via Seraphine clues `[Canon]`). Subtext
   lives in the careful wording around the gap. 59 owns who-knows-what; 64 owns making
   the carefulness visible without a wink to camera.
5. **The line that is almost said.** Started, stopped, replaced by a task. In text: a
   short box, a pause cue, a different sentence. Use sparingly — once per main scene
   `[Proposal]` — or it becomes a tic every character shares (voice collapse, §11).
6. **Reaction as meaning.** CrossCode economy: the short line plus the other's
   face/task/shard-settling carries what a speech would flatten. Write the reaction beat
   explicitly; do not trust staging to invent it (55 stages what 64 authors).

**Subtext failure modes:** (a) *text* — emotion named ("I'm sad about Nia") where
behaviour would do; (b) *fog* — so indirect the skim cohort cannot retell what changed
(ambiguity for meaning, never comprehension, 59); (c) *wink* — character signals the
subtext to the player ("not that I care, or anything") — that is text wearing a costume;
(d) *uniform irony* — everyone deflects with wit, so nobody's deflection means anything
(13: one comic mechanism per character). **Test** `[Proposal]`: cover the surface topic
nouns; can a cold reader still say what each person wanted and what changed? Then cover
everything except surface nouns; is it still a coherent small conversation? Both must
pass.

**Elyra-specific subtext** `[Canon/13]`: her literalism is not a joke machine, it is an
epistemology — she understands weapons, threats, costs; she does not understand being
fed without debt, rest without vigilance, grief without a target. Her subtext is
therefore *competence in the wrong domain*: precise about danger, helpless about soup.
Write her lines exact and short; let others' reactions supply the warmth she cannot say.
Her rare longer sentence lands as an event (13) — spend it on a turn, never on
exposition.
---

## 6. Show, don't tell — in a game, not a film

Film show-don't-tell means behaviour over dialogue. Games have four stronger verbs
`[Proposal synthesis of Sourced principles]`: **play it, place it, react to it, then —
only then — say it.** Preferred order inside a scene (extends 13 §3.9 exposition order
to beat level):

1. **Playable showing.** The player does the thing the scene is about: sits (input),
   takes the bowl, walks to the grave, holds the shield, chooses to stay. A choice to
   accept care that the player taps is worth five boxes about trust. §10 details.
2. **Placed showing.** Object/environment already tells it (32 owns dressing): a second
   bowl set without comment, a seat kept, war graves on the road in. Scene dialogue must
   not re-narrate what the player just walked past — reference it in ≤1 line or trust
   it.
3. **Reactive showing.** NPCs behave differently because of state (13 §3.8 reactions;
   Hades noticed-detail; Hollow Knight town as readout). Behaviour change is showing; a
   line announcing the behaviour change is telling about showing.
4. **Said showing.** Dialogue that *enacts* rather than reports: naming, promising,
   refusing, blessing, accusing. Speech acts are action. "You are Elyra" said at the
   right threshold shows; "Names are important to our village" tells.
5. **Telling, rationed.** Direct statement reserved for: facts the player must act on
   now (where, what price, what danger), a character whose voice *is* directness
   (contrast makes others' subtext readable), and the one line per scene allowed to name
   the turn if behaviour alone would fog comprehension (§5 test).

**Anti-pattern — the illustrated lecture:** dialogue explains a thing while the game
politely animates the explanation. If removing the words leaves the meaning intact,
remove the words; if removing the animation leaves it intact, it was a lecture with
props. **Anti-pattern — told emotion, shown nothing:** "She was kind" energy in any
form: NPCs praising Alba's kindness instead of Alba feeding someone who cannot pay, on
screen, at cost. Kindness, menace, grief, corruption must each have a *costly visible
act* before any line may characterise them `[Proposal]`.

**Corruption/grief showing rule** `[Canon-adjacent]`: corruption is overwriting, never
an element (59); show it overwriting a specific ordinary thing (a recipe misremembered,
a name said wrong — entity mimicry always *wrong* `[Canon]`) rather than characters
describing corruption in abstract. The wrongness of a small familiar thing is scarier
and cheaper than a speech.
---

## 7. Emotional beats, silence, and pauses

### 7.1 Emotional beat ≠ emotional line

An emotional beat is a *change in what a character can do next*: she can sit now; he
cannot finish the blessing; Nia stops teasing. Chart scenes as pressure curve
`[Proposal]`: opening charge → tactic fails → cost rises → turn → new charge held in
silence or action. Holding one note (all warm, all grim) is flat however pretty the
lines `[Sourced: emotional transitions]`. Contrast is the mechanism: ordinary life
against grief is literally the West theme `[Canon]` — soup steam and war graves in the
same chapter, neither cancelling the other.

**Earned emotion checklist** `[Proposal]`: attachment planted in ordinary time before
loss (canon: meals/jokes/naming before end Ch.3 `[Canon]`); cost visible; reaction
specific to this person (not generic tears); aftermath allowed to be boring/erratic —
grief leaks in weird places, over small objects, as silence or inappropriate laughter
`[Sourced: grief-writing craft]` — but Eclipsia's register rule (silence after grief,
13) governs *the game's* comic timing even when a character's grief is messy.
Sentimentality test: if the music/portrait must tell the player to feel it, the beat has
not earned it; cut the cue, strengthen the act.

### 7.2 Silence is authored, in four parts

A pause is not a hole; it is a beat where someone decides not to do the obvious thing
`[Sourced]`. Every authored silence in scene data specifies `[Proposal]`:

1. **Withheld action** — the answer/joke/blessing not given, the hand not taken, the
   name not said. Name it in the beat sheet; "… " alone is not a beat.
2. **Visible carrier** — what the player sees during it: task continued, shard settling,
   portrait change, other character noticing (55 stages; 64 authors the carrier, or
   silence reads as a loading hitch on a phone).
3. **Duration class** — beat (one tap withheld / short hold), held (player must tap
   through stillness), scene-ending (cut on it). Exact ms is 55/16 territory; class is
   64's.
4. **Consequence** — next tactic changes because of the silence. A reaction that changes
   nothing may still be human, rarely `[Sourced]`; budget ≤1 per main scene
   `[Proposal]`.

**Silence types for Eclipsia** `[Proposal]`: *refusal silence* (Elyra does not answer;
NPC notices — choice class exists, 13); *grief silence* (after loss/confession; no joke,
no summary, ordinary task resumes); *recognition silence* (name/soup/grave lands; nobody
explains it); *Maren silence* (suspects, says nothing `[Canon]` — his withheld line is
the arc; never let a later scene pretend he spoke); *comedy beat* (short pause before
literal answer — timing, §8). Distinguish them in data or QC cannot tell a held grief
beat from a missing line.

**Ellipsis discipline** `[Proposal]`: "…" is punctuation, not performance. Cap
ellipsis-boxes at ≤1 per scene, never consecutive, never as a whole character's voice.
If three characters trail off in one scene, the writer is trailing off.
---

## 8. Grief and comedy timing

Canon/13 rule, restated as scene law: **joke before danger, silence after grief; no
comic release right after death, horror, or confession; the next ordinary moment carries
the return of life.** 64 adds mechanism:

- **Comedy placement.** Before danger, comedy raises attachment and lowers guard so
  danger costs more; it also characterises who jokes under pressure (Nia teases, Elyra
  literalises, Maren understates — one mechanism each, 13). After grief, comedy *from
  the game* tells the player the loss is processed; the player has not processed it.
  Exception shape `[Proposal]`: a character's *failed* joke after grief — started,
  recognised as wrong, abandoned into silence/task — is grief writing, not comic
  release, and must be authored as failure, not punchline.
- **Literal comedy mechanics** `[Canon]`: setup = ordinary idiom/ custom; Elyra applies
  weapon/cost logic sincerely; reaction = others adjust with affection, never mockery of
  her personhood. Joke lands on the cut `[Sourced: comedy timing]` — surprising
  word/line last, then stop; writing past the laugh (rebuttal, explanation, second tag)
  drains it. In boxes: setup box, literal box, reaction beat (may be silence/portrait),
  scene moves. Never explain the joke in a following box; if it needs explaining, it was
  fog, not comedy.
- **Rule of three, shortened** `[Sourced]`: two repetitions teach rhythm, third breaks
  it and is shortest. Running gags must evolve (13): soup refusal → habit → affection →
  grief callback. A gag repeating at same charge is fatigue; chart gag charge in the
  payoff ledger (13) like a flag.
- **Grief timing.** Do not point at it `[Sourced]`: mismatch and ordinariness carry
  grief — meal cooked for someone absent, recipe attempted with wrong ingredients and
  failing kindly `[Canon Ch.4 shape]`, seat kept. Flat, ordinary, brutal beats the
  swelling speech. End grief scenes early (§4.3): cut on the small act, let the walk
  away / next playable minute be the resonance. No companion summary of what the grief
  means (No Paimon, 13).
- **Tone shift within a scene** `[Sourced]`: shift by line length and floor-holding —
  quick short exchanges read light; one character holding the floor while others go
  silent reads grave. Authors control tone by box rhythm before word choice; QC reads
  rhythm (§13) not only content.
---

## 9. Exposition without lectures

59 decides what may be known when; 13 §3.9 gives the toolkit order. 64 owns the
scene-level execution: **exposition must be wanted by someone in the scene, resisted by
someone, and priced.**

1. **Need-to-act first.** Facts required for the next playable decision may be stated
   plainly, once, in first ~6 words of the box (13 skim rule). Everything else must earn
   entry.
2. **Argument exposition.** Two people disagree; facts and culture split arrive together
   `[13]`. Church vs village on Elyra, healer vs scout on corruption: each teller biased
   (healer = wound, guard = breach, church = sin), neither complete. Player assembles;
   nobody lectures. Flag any scene where one speaker holds >~60% of boxes (13) — convert
   to argument, demonstration, hub, item, or environment.
3. **Demonstration then naming.** Show sanctuary safety/corruption behaviour/shard form
   in play, *then* allow a name. Naming before showing creates vocabulary homework;
   naming after creates recognition. Elyra's justified questions only — she never asks
   basics her history says she knows (13 knowledge split: expert
   combat/corruption-adjacent, naive food/rest/ grief/custom, forbidden creator/entity).
4. **Incomplete local knowledge.** Nobody in Ch.1 explains the entity `[Canon/13]`. Alba
   knows soup, Seraphine practice, her village; she does not know cosmology and must not
   sound like she does. A character saying "I don't know" in voice is exposition about
   the world's limits — use it.
5. **Exposition as tactic.** A fact deployed to win the scene (accusation, warning,
   price, claim of ownership) is drama; the same fact offered neutrally is a lecture.
   Rewrite neutral facts as moves: who benefits from saying this now?
6. **Datalog discipline** `[Sourced]`: codex/journal complement a story already shown,
   never supplement a story not told in play. Main-critical facts never live only in
   optional text (59/13).

**Lecture detection tests** `[Proposal]`: (a) *Delete test* — remove the explanatory
boxes; if scene still turns, they were lecture. (b) *As-you-know test* — line tells a
character what they already know, for the player: rewrite as disagreement or cut. (c)
*Swap test* — any NPC could say it: it is author voice; give it bias or move it to
environment. (d) *Question test* — exposition answers a question the player has not yet
been made to ask: plant the question in play first, or defer the answer (mystery debt is
59's ledger; unasked answers are 64's defect).

**New-term budget in scene** `[Proposal]`: ≤2 new proper nouns / systems terms per main
scene, each attached to a visible thing or act, none in the first box. Briarford Ch.1
terms (sanctuary, Dawnbrand, corruption behaviour) arrive one threshold at a time.
---

## 10. Dialogue economy on a phone; playable vs watched

### 10.1 Numbers (proposals inside 13's budgets)

13 owns: line ≤90 chars, choice 3–8 words, bark ≤9 words, chapter word budgets, input
every 6–8 boxes. 64 proposes scene-internal economy to validate on device `[Proposal,
not standards]`:

| Knob | Proposal | Why / test |
|---|---|---|
| Beat per box | 1 beat, 1 idea | Two ideas = split or cut one |
| Words per box | 4–14 typical; >18 flag | Phone skim; long box = lecture suspect |
| Boxes per beat | 1–3 | 4th box same tactic = repeat, cut |
| Beats per main scene | 3–6 | §4.2; more = sequence, interleave |
| Boxes, main scene | ≤12 (13), exception named | 24-box finding is the fail case |
| Boxes, side scene | ≤6 (13) | Side = one turn, no subplot |
| Taps without input | ≤6 main, ≤4 side | Input = choice/move/inspect/fight/leave |
| Choices per scene | 1–3, each noticed | Class + payoff per 13 §3.5 |
| Speakers per scene | 2 typical, 3 max main | 4th speaker = staging + voice cost |
| One speaker share | ≤60% boxes (13 flag) | Else argument/demonstration/hub |
| New terms | ≤2 (§9) | Each tied to visible thing |
| Ellipsis/silence boxes | ≤1 each type (§7) | Silence authored, not sprinkled |
| Reading time | record on beat sheet (13) | Box count passing at 4 min = fail |
| Bark vs scene | bark <8–9 words, no turn | If it turns, it is a scene; if not, bark/hub |

Reading-speed sanity `[Sourced, low certainty]`: comfortable reading ≈15–20 chars/s,
slower while watching a scene; typewriter defaults in the wild ≈30–60 chars/s with
tap-complete. Eclipsia's 55 chars/s + tap-complete (55 §1) is therefore a *ceiling the
player can outrun*, not a pace imposed — economy must assume players tap at reading
speed and judge scenes by taps-to-turn, not seconds of typewriter. Validate on device;
do not quote these as standards.

### 10.2 Choices inside scenes

Choice classes/payoff/signalling = 13 §3.5, summarised only. Scene craft adds: place the
choice **at the turn**, not before the scene has pressure or after it has resolved;
options differ in kind of cost (debt/trust/safety/knowledge), never correct vs stupid;
choice text = Elyra's exact short line or bracketed action, tone visible, never surprise
the player with her own words; every option gets a different immediate reaction beat
(acknowledgement is the minimum payoff); silence/refusal is a real option where canon
allows and NPCs notice it. A choice whose options reconverge with identical next three
boxes is a false choice — cut it or write the reactions.

### 10.3 Barks vs scenes (boundary)

Bark arbitration/priority/cooldown/variants = 13 §3.10 (+47 behaviour). Scene rule only:
**a bark may notice, never turn.** If a bark carries new main information, a
relationship change, or a grief/comedy beat the chapter depends on, promote it to scene/
hub or move the information to journal/objective. Conversely, any scene beat that is
pure texture (weather, stall colour, travel comment) demotes to bark pool. Suppress
texture barks during dialogue/choices/after grief (13) — a cheerful bark over a grief
silence is a timing defect QC must catch (§17).

### 10.4 Playable vs watched beats

Classify every beat `[Proposal]`: **Watched** (boxes only), **Chosen** (choice at turn),
**Done** (player performs: sit, take, walk, inspect, fight, leave, stay), **Overheard**
(world proceeds, player may leave — Night in the Woods mechanism), **Interrupted**
(combat/event breaks scene; resume with one-line in-character recap, never restart
exposition, 13 §3.6).

Rules: main scene needs ≥1 Chosen or Done beat at/near the turn `[Proposal]`; two
consecutive Watched scenes need a playable interval between them; the most emotional
beat should usually be Done/Chosen, not Watched — player accepting the bowl, choosing
the name again, walking to the grave. Watched is for what the player must *witness*
because Elyra cannot act (accusation, reveal, another's decision) — and even then, give
the player look/leave/advance control honesty via 55 skip/recap. If a beat can be Done
without new systems, Done wins; if Done needs a new system, ticket it honestly instead
of faking it with boxes.
---

## 11. Voice differentiation in the exchange

Voice cards/sheets = 13 §3.1–3.2 (want/need/wound, 3 voice words, vocabulary in/out,
sample lines). 64 owns whether voices survive contact inside one scene. Voice is
pattern, not quirk `[Sourced]`: vocabulary domain, sentence rhythm/length, directness,
what they notice, what they avoid, verbal defence under pressure (joke / attack /
politeness / over-explain / silence). Small steady differences on three levers beat one
loud tic; catchphrase/accent spelling wears thin by the third line and can turn a person
into a joke at their expense `[Sourced]`.

**Scene-level contrasts to author against** `[Proposal within Canon]`: Elyra — short,
exact, cost/threat vocabulary, literal, rare longer sentence = event; Nia —
ordinary-life fluency, teasing within affection, knows village shorthand Elyra lacks;
Alba — task-and-table language, care as instruction ("sit", "eat", recipe as blessing),
non-political; Maren — healer's wound vocabulary, understatement, deflection into
treatment, silence where confession belongs; Selene (later pattern only) — warm teasing
older-sister, never raises Nia unprompted `[Canon]`. Two characters sharing a scene must
differ on ≥2 levers *in that scene's pressure*, not only on their cards.

**Tests** `[Sourced + Proposal]`: name-cover (identify speaker from lines alone, ≥4/5
cold readers for main cast); swap test (line given to other speaker still works =
neither specific); highlighter test (per-speaker box lengths/shapes visibly differ; all
same length = one author rhythm); defence test (under pressure each character's tactic
differs — if everyone jokes or everyone trails off, rewrite); arc-in-voice (Elyra's line
length/ topics widen as she learns food/rest, 13 — chart avg words/line per chapter,
drift is data, §7 validation in 13).

**Agent-specific voice collapse:** fluent agents default to one polished register —
balanced sentences, mild wit, explicit emotion. Countermeasures `[Proposal]`: write each
speaker's lines in separate passes against their card's forbidden list; forbid shared
sentence shapes in one scene; read shuffled lines (§13); let one character be
plain/direct so others' subtext reads. Polish is the enemy: a scene where every line is
quotable is a scene where nobody talks like a person at a table.
---

## 12. Editing passes for scenes

Extends 13 §8 nine passes with scene-craft questions; order fixed, each pass one
question, maker ≠ checker for voice/continuity/skim (13/58). Do not combine passes to
save tokens — combined passes are how lectures survive.

| # | Pass | Question | Kill/convert rule |
|---|---|---|---|
| 1 | Turn | Value charge box 1 vs last box? | Same = cut/merge/demote |
| 2 | Want | Each speaker's playable want + obstacle + why-now? | No want = exposition dump |
| 3 | Beats | Tactic/reaction pairs; repeats? | Same tactic twice = cut repeat |
| 4 | Enter/leave | First/last beat deletable? | Deletable = delete |
| 5 | Subtext | Emotion/theme named directly? | Replace with tactic/object |
| 6 | Show | Played/placed/reacted before said? | Lecture = convert (§6/§9) |
| 7 | Silence/comedy | Pauses authored 4-part? Joke placement legal? | §7/§8 violations = rewrite |
| 8 | Choice-promise | Choice at turn, noticed, payoff ledgered (13)? | Unnoticed choice = cut/write reaction |
| 9 | Voice | Name-cover/swap/highlighter (§11)? | Swap-surviving lines rewritten |
| 10 | Economy | §10.1 table; taps-to-input; reading time? | Over = split/interleave/cut |
| 11 | Skim/skip | First-6-words + choices only; skip+journal carries goal/stakes/next? | Incomprehensible skim = restructure |
| 12 | Continuity | Reveal caps, who-knows, colour/crystal law, gated names (59/13)? | Leak = defect, no trade-off |
| 13 | Cold read | §13 protocol, non-author | Stumbles = lines, not reader |

**Cutting targets, in order** `[Proposal]`: greetings/goodbyes → restated objective →
second example of same point → emotion named after behaviour showed it → joke tag after
laugh → exposition answering unasked question → character praising another's trait
instead of trait enacted → summary of previous scene (Paimon). **Compression without
flattening:** shorten by removing tactics, not by squeezing every line; a 6-box scene
with air beats a 12-box scene of dense boxes. Record cuts in ticket (what turn survived)
so reviewers don't re-add lectures helpfully.

**Rewrite expectation** `[Sourced: Disco Elysium]`: quality came from rewriting most
content, much twice, collectively card-by-card. Studio translation: budget ≥2 full scene
rewrites before QC for main scenes `[Proposal]`; first draft passing review unchanged is
a review failure signal, not efficiency.
---

## 13. Read-aloud / table-read substitutes for agents

Table reads work because silent reading is forgiving: eye skips the unscanning line,
fills intended pauses, hears every character in the author's rhythm; aloud, stumbles,
dead jokes, identical voices, and four minutes of agreement become audible `[Sourced]`.
Eclipsia has no actors and no VO `[Canon]` — and must not invent a voice-acting pipeline
to test text. Substitutes, in protocol order `[Proposal]`:

1. **Cold-reader agent (non-author, no brief beyond scene).** Reads boxes in order at
   phone width, marks: stumble (reread), fog (who wants what unclear), flat (no pressure
   change), lecture. Author absent/silent — explaining intent destroys the measurement
   `[Sourced]`. Afterwards cold reader states each character's want + what changed;
   mismatch = script defect.
2. **Shuffled-lines voice test.** Lines stripped of names/order, checker assigns
   speakers (§11). Order removal prevents context rescuing weak voice.
3. **Skim cohort.** First ~6 words per box + choices only (13). Must retell
   goal/turn/next action. Failure = restructure, not "players should read carefully".
4. **Skip cohort.** Skip scene, read journal/objective only. Must know goal/stakes/next
   (13/55 recap). Failure = journal or scene-exit defect.
5. **Tap-through timing.** In-engine or faithful mock at phone size: count taps, time,
   where thumb wants to mash. Mash point = beat repeat or lecture; log box number.
   Screenshots/mock never substitute for in-engine proof where 55 requires it.
6. **TTS flat-read (optional, diagnostic only).** Neutral synthetic read exposes
   sentence length/rhythm stumbles; it is not VO, not performance, never shipped, never
   used to judge emotion. If TTS tooling costs/spend arise, gate applies — protocol
   works without it.
7. **Reverse outline.** Checker writes one line per beat (tactic → reaction → charge).
   Author compares to beat sheet; beats the checker cannot name do not exist for
   players.

**What substitutes cannot do** `[Unknown/honest limit]`: agents share training-register
blind spots; cold-reader agents may "understand" subtext a phone player skims past, and
may forgive density they themselves produce. Mitigation is cohort diversity
(skim/skip/tap) + human playtest (§14) before Chapter 1 is called ready — internal
passes are candidate status, never readiness (master directive). Neonyne
listening/device verdicts are gated; do not route around them with agent enthusiasm.
---

## 14. Comprehension testing (scene level)

Method owners: 13 §8.1 battery + 27 playtest method; 59 rationing. 64 specifies scene
questions. Separate **comprehension** (understood what/why) from **appeal** (cared)
`[Sourced]`; test comprehension first, emotion second — an appealing fog still fails.
Open questions only, never "was that clear?" `[Sourced/13]`.

**Per main scene, cold tester (human where possible; agent cohorts §13 are pre-screen,
not proof):**
- Retell: what happened, what Elyra wanted, what changed, next action — unprompted, in
  their words.
- Want attribution: what did the *other* character want? (Subtext legibility: surface
  answer + underneath answer both recorded.)
- Turn point: "when did it change?" Box/beat identified should match authored turn ±1
  beat `[Proposal]`.
- Choice expectation: before choosing, predict Elyra's line/tone; surprise at her line =
  fail, surprise at consequence may be intended (13).
- Emotion without prompting: what did you feel, where? Compare to authored charge;
  laughter at grief beat or flatness at turn = timing defect log.
- Name/term recall: new terms (§9) recalled with visible referent, not definition
  recited.
- Return-after-gap: journal/objective only, reorient (13).

**Scoring** `[Proposal, counts not % at small n]`: 5–8 testers; goal/turn recall ≥4/5;
same confusion ≥2 testers = writing fix ticket; "liked it, didn't know where to go" =
FAIL (13); "understood, Elyra cold" may be correct early arc — judge vs arc. Log per
scene: taps, mash point, skip rate where instrumented (23 owns telemetry), confusion
verbatim. Quantitative says what, think-aloud says why (13); prompted and unprompted
runs are not equivalent evidence `[Sourced]` — label which was run.

**Storyboard pre-test** `[Sourced]`: comprehension can be tested from beat
sheet/storyboard before implementation — cheap for agents: cold agent receives beats
only (no lines) and retells; if beats don't comprehend, lines will not save them.
Re-test at implementation milestones; format changes comprehension.
---

## 15. Worked example — generic Ch.1-style meal scene, reworked

`[Proposal — illustrative throughout. Not canon, not approved dialogue, not a rewrite
order for any existing sequence.]` Shape only: first-meal-at-Alba's-table type scene
`[Canon anchors: Alba gives first meal, bread/herb soup, Elyra keeps recipe, ordinary
want begins; Nia has place at table]`. All lines invented to demonstrate craft;
names/objects are canon anchors, wording is not.

### 15.1 The flat version (diagnosis)

24 boxes, watched: greetings (3) → Alba explains village/church/ sanctuary history (6,
one speaker >60%) → Nia restates previous scene (3, Paimon) → Elyra states feelings
about trust (2, text not subtext) → soup described, praised, recipe explained (5,
lecture) → joke after a grief-adjacent mention (1, timing violation) → goodbyes +
objective restated (4). Diagnosis by §12 passes: no value turn (guest at start, guest at
end, merely informed); wants unstated; beats repeat offering/explaining; exposition
answers unasked questions; zero input; voices swap-survive.

### 15.2 Beat sheet for rework

- **Driver:** Alba. **Want:** get Elyra seated and eating. **Obstacle:** Elyra will not
  owe / cannot rest. **Why now:** first meal; sitting = accepting place. **Value:**
  refused care → accepted care, at noticed cost. **Surface topic:** soup/seat.
  **Subtext:** may Elyra be a person with preferences?
- **Beats (5):** offer-by-task → refuse-by-standing → literal mishear (comedy, before
  any danger/grief) → choice at turn (sit / take bowl standing / say nothing — each
  noticed) → ritual action + silence + leave early.
- **Exposition allowed:** none beyond need-to-act. Village/church facts demoted to hub
  topics/environment (13/32). Recipe = object kept, not explained; its meaning accrues
  across canon thread.

### 15.3 Reworked beats, box by box (illustrative lines)

| # | Beat / type | Illustrative content `[Proposal]` | Craft note |
|---|---|---|---|
| 1 | Offer-by-task, Watched | Alba, already serving: "Sit. It goes cold standing." | Enter late: no greeting; want + obstacle in 5 words; care as instruction (voice) |
| 2 | Refuse, Watched | Elyra: "I can eat standing. I am ready if—" | Deflection; vigilance as identity; interrupted by task, not speech |
| 3 | Reaction, Watched | Nia takes her own seat, slides Elyra's chair out with a foot. No line. | CrossCode economy; Nia–Alba shorthand; place-at-table shown |
| 4 | Literal, Watched | Alba: "Second bowl's for whoever needs it." Elyra: "Then keep it. I need one." | Literal comedy, sincere; subtext: need = weakness to her; joke lands, stop — no tag |
| 5 | Silence, Held | Alba looks at the empty place setting. Serves anyway. | Withheld: correction/explanation; carrier = serving; consequence = choice pressure rises |
| 6 | **Choice, Chosen (turn)** | `[Sit]` / "One bowl. Then I go." / `[Say nothing]` | At turn; costs differ (debt / limit / refusal noticed); exact-line/bracket law (13) |
| 7a | Reaction (sit) | Nia, pleased, covers it: "Chair works. Good." | Acknowledgement beat; teasing within affection; no emotion named |
| 7b | Reaction (limit) | Alba: "One bowl, then." Fills it fuller. | Care negotiates, not lectures; noticed-detail humour without quip |
| 7c | Reaction (silence) | Alba nods once. Sets bowl where Elyra stands. | Silence authored + noticed; refusal respected, relationship still turns a degree |
| 8 | Ritual, Done | Player taps bowl / Elyra eats. Shards settle. | Playable emotional beat; show don't tell; staging 55 |
| 9 | Leave early | Elyra, quiet: "…What is in it?" Cut. | Rare question = preference beginning; recipe thread planted as want, not exposition; no goodbye/objective |

9 boxes, input at box 6 and 8, one speaker never >~40%, turn at 6–8, comedy before
danger, no grief joke, exposition zero, voices: Alba task-imperatives, Elyra
exact/literal, Nia dry cover. Skim test: first-6-words retells offer/refuse/choice/
question. Skip test: journal carries "Alba fed me…" type summary (13 owns wording; canon
journal example exists — do not copy illustrative lines over it).

### 15.4 What was cut and where it went

Village/church history → hub topics + notice board/environment (13/32/59 rationing).
Recipe detail → item/journal object, meaning by recurrence. Trust feelings → behaviour
(sitting/eating). Objective → objective chip/journal. Grief mention → removed from meal
entirely; grief gets its own aftermath shape (§4.4), not a seasoning line before a joke.
**Lesson:** rework rarely needs new lines; it needs beats, cuts, one choice, and
permission to leave early.
---

## 16. Scene template and checklist

Copy into ticket/beat sheet. One page; if it needs two, scene is a sequence.

```text
SCENE id / chapter / tier (55) / surface (13):
Driver:            Value turn: ______ -> ______
Driver want (infinitive, 2-min):   Obstacle (whose want):
Why now (threshold):               Surface topic / object:
Subtext (unsaid):                  Reveal cap check (59): PASS/FAIL
Beats (3-6, gerunds): 1 tactic->reaction  2 ...  3 ...  TURN at beat _
Beat types: Watched/Chosen/Done/Overheard/Interrupted per beat
Choice (class 13 / options / reactions / payoff ledger id):
Silence (withheld / carrier / class / consequence):
Comedy (mechanism / placement legal §8) / Grief (no release §8):
Exposition (need-to-act only / new terms <=2 / speaker share):
Economy: boxes _  taps-to-input _  est. reading time _  speakers _
Voices differ on levers:           Enter late / leave early line:
Skip+journal carries:              Bark demotions / hub demotions:
Cold-read cohorts planned:         Comprehension questions (§14):
```

**Maker checklist per scene** `[Proposal]`: five questions answered · beats named as
tactics · turn located · first/last beat cut-tested · subtext test both directions (§5)
· show order honoured · silence 4-part · comedy/grief placement legal · exposition tests
(§9) · economy table (§10.1) · choice noticed + ledgered · voice tests (§11) · editing
passes (§12) in order · cold-read cohorts (§13) requested from non-author ·
comprehension plan (§14) · continuity/reveal check requested (59/13) · staging needs
handed to 55 as beats/carriers, not camera orders.
---

## 17. QC gates — PASS / FAIL / NOT RUN / BLOCKED

All gates **NOT RUN** until applied to a real Chapter 1 scene batch in-engine/on device
where stated; no gate passes on this document. Maker never self-QCs (58); verdicts
honest PASS/FAIL/BLOCKED/NOT RUN.

| Gate | Check |
|---|---|
| SCN1 Turn | Every main scene: value charge differs box 1 vs last; driver/want/obstacle/why-now on beat sheet; non-events cut/merged/demoted with record |
| SCN2 Economy | §10.1 table per scene; no main scene >12 boxes or >6 taps without input unless named exception approved; 24-box class defect = FAIL |
| SCN3 Subtext/show | §5 both-direction test + §6 order spot-check by non-author; emotion-naming lines justified or replaced; lecture tests (§9) clean |
| SCN4 Silence/timing | Every silence 4-part authored; joke-before-danger / silence-after-grief verified across scene sequence, incl. bark suppression after grief |
| SCN5 Voice | Name-cover ≥4/5 main cast, swap + highlighter tests; per-speaker avg words/line vs card (13 validation) |
| SCN6 Choice | Choice at turn, options differ in cost kind, each noticed, payoff ledgered (13); silence option noticed where offered |
| SCN7 Cold read | §13 cohorts run by non-author: cold, shuffled, skim, skip, tap-through; stumble/fog/mash logs filed with box numbers |
| SCN8 Comprehension | §14 retell/want/turn/choice-expectation with cold testers; ≥4/5 goal+turn, same-confusion≥2 ticketed; prompted vs unprompted labelled |
| SCN9 Continuity | Reveal caps/who-knows/gated names/colour-crystal law checked by continuity (59/13); illustrative lines never promoted to canon without authorisation path |
| SCN10 In-engine | Scene played in Blazium build at phone size: taps, portrait/emote carriers, skip/recap, interruption/resume (55 gates sibling); device verdict gated to Neonyne |
---

## 18. Anti-patterns (detection test each)

1. **24-box watched scene.** *Test: taps-to-input >6, no exception.*
2. **Non-event.** *Test: value charge same first/last box.*
3. **Illustrated lecture.** *Test: delete words or animation, meaning survives either
   way (§6).*
4. **As-you-know, Bob.** *Test: character told what they know.*
5. **Emotion named, never enacted.** *Test: trait praised, no costly act on screen.*
6. **Paimon recap.** *Test: companion restates previous scene.*
7. **Uniform wit / voice collapse.** *Test: swap lines, scene still works; everyone
   jokes/deflects identically.*
8. **Ellipsis fog.** *Test: >1 "…" box, consecutive, or shared tic.*
9. **Joke after grief.** *Test: comic release before next ordinary moment; cheerful bark
   over grief silence.*
10. **Explained joke.** *Test: box after laugh explains/tagging it.*
11. **False choice.** *Test: options reconverge, identical next boxes, no
    acknowledgement.*
12. **Choice-text lie.** *Test: Elyra's spoken line surprises player who chose it.*
13. **Bark carrying a turn.** *Test: remove bark, chapter meaning changes — promote it.*
14. **Scene carrying texture.** *Test: remove scene, nothing changes — demote to
    bark/hub/environment.*
15. **Fog subtext.** *Test: skim cohort cannot retell turn.*
16. **Wink subtext.** *Test: character signals meaning to player.*
17. **Greeting/goodbye padding.** *Test: delete first/last beat, nothing breaks — delete
    them.*
18. **Author-voice exposition.** *Test: any NPC could say it; no bias, no tactic,
    unasked question.*
19. **Illustrative-line drift.** *Test: proposal/example wording appears in game data
    without authorisation/QC path.*
20. **Agent self-QC.** *Test: maker ran cold-read/comprehension on own scene and called
    it proof.*
---

## 19. Open decisions

Each decided via ticket + recorded, not filled by drift; canon/
identity/publish/device/listening gates need Neonyne go.

- Adopt §10.1 scene economy numbers (beats 3–6, taps ≤6, words/box flag >18) as studio
  proposal vs amend after first reworked batch tap-through? Owner: coordinator + Lead
  (writing).
- Which existing Ch.1 sequences (of 15) are reworked first — the 24-box offenders by
  measured box count `[Verify list from tree]` — and are they split, interleaved, or
  cut? Needs measured audit, not this file's guess.
- Denominator discipline ratified: main/side/bark/journal counts reported separately
  (838 main vs 13's ≈1,300 total) — confirm counting script owner (56/13).
- Silence duration classes mapped to ms/hold behaviour with 55/16; portrait/emote
  carrier set per character (art/QC cost) `[Unknown until cast art final via independent
  QC]`.
- TTS flat-read allowed as diagnostic (§13.6) or banned to avoid VO drift? Spend/tooling
  gate if any.
- Human comprehension tester pool for §14 (who, how many, device) vs agent-cohort
  pre-screen only for Ch.1 internal milestone — readiness claim depends on this answer.
- Elyra avg-words/line arc targets per chapter (voice widening) — proposal from writing
  lead, continuity check, not canon.
- BOUNDARIES/ROUTER/finder/studio sync for Playbook 64 (Scout owns, Lead E checks) — not
  done in this file.
---

## 20. Sources (researched 2026-12-27, own-wording synthesis)

Reference games / writers: Hades Kasavin subtext + reactivity
https://www.polygon.com/2021/1/15/22232920/hades-thanatos-supergiant-games-greg-kasavin-development
·
https://www.gameshub.com/news/features/hades-greg-kasavin-breaks-down-supergiants-unique-approach-to-narrative-262459-2193/
·
https://geekdad.com/2019/10/narrative-and-early-access-supergiants-greg-kasavin-discusses-hades-development/
· CrossCode Lea restraint (reviews, effect not intent)
https://darkzero.co.uk/game-reviews/crosscode-pc-review/ ·
https://www.dsogaming.com/special/reviews/crosscode-review/ ·
https://goombastomp.com/crosscode-review/ · Disco Elysium interiority/rewriting
https://www.newscientist.com/article/2276577-disco-elysium-examines-the-mystery-of-how-we-construct-our-identity/
· https://www.gameanalytics.com/blog/disco-elysium-rezzed-2018-interview ·
https://www.tldrio.com/article/01KMD0QKGG8RHZDXEPQ9ZWKA8S (low certainty podcast summary
— rewrite-ratio colour only) · Night in the Woods town/history/Yarn staging cues
https://gamedevsuperpowers.com/case-studies/nuke-possum-springs-a-night-in-the-woods-design-postmortem/
·
https://www.gamedeveloper.com/business/road-to-the-igf-infinite-fall-s-i-night-in-the-woods-i-
· https://secretlab.games/blog/2017/11/14/how-night-in-the-woods-uses-yarn-spinner ·
Hollow Knight minimalism (analysis/reviews)
https://shaandro.com/blog/2021/2021-02-15_hollow-knight.html ·
https://comicbook.com/gaming/news/storytelling-depth-in-hollow-knight-and-silksong/ ·
https://teemo.dev/game-design/hollow-knight/systems/narrative-theme-and-worldbuilding/

Screenwriting / scene craft (secondary summaries of McKee/Mamet/ Goldman — craft
principles, not quotations): https://www.scripy.io/blog/how-to-write-a-scene ·
https://www.beatstack.io/blog/how-to-write-a-scene · silence/reaction
https://continuousstory.stream/writing-silence-and-reaction · grief without
sentimentality
https://audreycefaly.substack.com/p/how-to-layer-grief-without-sentimentality · comedy
timing https://storyprop.ai/blog/comedy-dialogue-and-timing · humour/drama balance
https://www.finaldraft.com/blog/how-to-balance-humor-and-drama-in-your-script · voice
differentiation
https://gettableread.com/blog/how-to-give-each-character-a-distinct-voice ·
https://greenlightwriting.com/blog/how-make-each-character-sound-different-character-voice-dialogue
· table reads https://www.film-logic.com/blog/what-is-a-table-read/ ·
https://www.finaldraft.com/blog/5-things-to-expect-from-a-table-read-of-your-screenplay

Game dialogue / exposition / economy (practitioner, low-medium certainty, checklists
only): https://datafield.dev/video-game-design/part-05/chapter-21/key-takeaways.html ·
https://author.jonic.net/2018/08/how-not-to-handle-exposition-a-lesson-from-datalogs/ ·
https://coentrify.com/standards/gamedev/game-design-laws-story · dialogue-box economy
https://aigamedev.ai/tutorials/game-dialogue-box-design/ · reading-speed timing
https://tools.notabis.com/game-dev/dialogue-timing-calculator

Comprehension / playtest method:
https://gamesuserresearch.com/how-to-playtest-your-games-story/ ·
https://blog.questas.co/beyond-clicks-and-completion-rates-qualitative-playtesting-meth?utm_source=questas-blog
·
https://crafting-play.vercel.app/game-design/narrative-and-quest-design/narrative-playtesting/
· https://domer.io/blog/narrative-structure-in-games-gameplay-storytelling

Local: `gdd-canon.md` (Alba/soup/Nia/Maren/Selene anchors, reveal caps, Ch.1
authorisation), Playbooks 13 (writing system, budgets, choice classes, bark arbitration,
voice cards), 55 (staging/skip), 59 (truth/reveals), BOUNDARIES.md. No
signup/spend/publish. Gates SCN1–SCN10 NOT RUN.
