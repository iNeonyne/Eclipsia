# Lore and writing craft

Text dialogue only. **No voice acting** (Neonyne, 2026-12-26): no VO
casting, recording, lip-sync, or voice-performance direction. "Voice"
here means a character's written speech pattern only. **Chapter 1
dialogue is authorised; later chapters get no dialogue drafting until
Neonyne says so.** Existing dialogue-system rules (Ink, stable IDs,
effects fire once) in `ui-systems-specs.md` govern implementation.

Canon guardrails win every conflict: read `canon-guardrails.md` and
`gdd-canon.md` before lore/story/dialogue work. Fixed authored story,
no branching choices; no early creator/entity/Divine War reveal; no
in-story respawn reference; species concentrations never exclusive;
gods/church never monolithic. Craft rules never create canon — new
facts are labelled Confirmed / Working proposal / Unresolved.

**Story freedom (Neonyne, 2026-12-26): Muse is free to change the
story as it sees fit, dark fantasy is locked, and Neonyne is told
when it is done — do not batch-ask story decisions or narrate every
change.** Locked anchors still hold unless a change is recorded in
canon/docs in the same pass (fixed authored story, no branching,
finale-only creator reveal, Nia/Maren/Ashkar/ending order in
canon-guardrails); freedom is to improve, not to drift silently.

## Consequence chains for any new lore element

Before adding a place, faction, custom, creature, relic, or rule,
write three lines: **cause** (what in geography, history, Exodus,
gods, or corruption produced it), **consequences** (what it changes
in daily life, food, work, power, belief, travel, or combat), and
**tensions** (who it helps, who it hurts, what argument it keeps
alive). If any line is empty, the element is decoration — cut it or
connect it. Prefer elements that imply two others already in canon
(e.g. a toll-bridge implies an Exodus route, a keeper family, and a
blame myth) over isolated inventions.

- History is pressure, not backstory: every location shows at least
  two layers at once (Threnos-era mixed origin, Exodus founding,
  later war/blame, present use). A ruin states what it was, who left,
  and who uses it now — through layout, props, and NPC work, not a
  text dump.
- Geography first: food, building material, clothing, trade goods,
  and dangers follow the region's biome and routes. Check a new
  settlement against water, food source, road/route, defence, and
  what it trades; if it could sit in any region unchanged, rewrite.
- Rules before exceptions: state what corruption, crystals, gods,
  and sanctuaries cannot do before inventing a special case. An
  exception needs a cost and a reason the world has not exploited it.
- Factions want things: public goal, private goal, resources, a line
  they will not cross, and an internal disagreement. Applies to
  church circles, guilds, clans, dragon terms, scavengers. No faction
  speaks with one voice; at least one named member doubts the line.
- Tone is a contract: dark gothic grief with ordinary warmth (meals,
  jokes, work). New content that is only grim or only cute is
  off-tone; pair every horror beat with a lived-in detail and every
  warm beat with the scar it sits beside.
- Iceberg delivery: author more than the player sees, deliver in
  three depths — critical path (must understand), discoverable
  (exploration, NPCs, bestiary, map fragments), deep lore (records,
  contradictions, blame myths). Blame myths stay contradictory and
  partial; none confirms a guarded truth early.
- Coherence pass before locking: check names/IDs, timeline layer,
  region palette/biome, species-minority presence, god stance
  (individual, never inferred), church circle, and whether the
  element changes after cleansing/god death. Flag tensions with
  existing entries instead of silently overwriting them.

## Dialogue writing (text only)

Workflow: locked beat outline first (what changes by scene end), then
voice cards, then draft, then a separate review pass. Drafts are
labelled draft; placeholder dialogue stays the demo exception and
never becomes canon by shipping.

Voice card per speaking character (one short block, kept with cast
docs): register (formal/plain/rough), typical sentence length,
vocabulary territory (work, food, faith, craft, war, memory), what
they call Elyra and each other, topics they avoid or deflect, how
speech changes under stress/grief, one verbal habit maximum — no
catchphrase machines. Two characters must differ on at least three
axes; if average line length and register match, change one. Address
is identity: what each character calls Elyra and each other is fixed
per relationship, no two characters share a nickname for her, and a
changed form of address is a story beat, never drift. Core cast cards
first (Elyra, Nia, Maren, Selene, Corvin) before Chapter 1 dialogue
is finalised; Nia's card is load-bearing, because the entity's wrong
mimicry only reads as wrong if her written voice is specific enough
to miss. Card fields in depth, the blind test, the separate-agent
audit, and the unsaid-sentence scene method are in
`lore-dialogue-detail.md`.

State and voice are separate passes. State pass: is this information
allowed here (knowledge boundary, guarded truths, reveal level
hint/suspect/confirm)? Voice pass: does the wording show the card's
markers without repeating a template? Test the same intent at low and
high pressure; a line must pass both. Biography is not a voice card.

Line rules:

- Each line does at least two jobs: reveal character, move the scene,
  create/raise tension, or give the player usable knowledge. Pure
  flavour is cut or moved to barks/environment.
- Subtext over statement: characters rarely name their real feeling
  or motive directly; they talk about food, work, weather, the road,
  the dead person's tools. Elyra's literalness is a character trait,
  not a licence for exposition.
- Exposition through conflict or need: information arrives because
  someone disagrees, refuses, bargains, teaches a task, or must decide
  now — never because a character lectures what both already know.
  Test each lore line: why say it now, why to this listener, what
  changes if unsaid?
- Silence and action are lines: a pause, an unfinished sentence, a
  meal served, a hand withdrawn. In text UI, mark beats sparingly
  (portrait/expression change, short stage line) instead of adverbs.
- Readability on phone: one idea per text box, names/terms introduced
  with context, invented terms only where they carry emotional or
  mechanical weight, no dialect spelling for accent — word choice and
  syntax carry origin.
- Review pass separately from drafting: voice drift, info dumps,
  on-the-nose feelings, repeated sentence shapes, guarded-truth
  leaks, respawn references, Maren pronouns/suspicion limits,
  Dawnbrand trigger, and stable line IDs/localisation keys intact.

## Quest writing

Fixed authored story: quests never branch the ending, never gate main
progress on optional content, and rewards are crystal materials,
knowledge, access, or world change — **no gear, no rarity, no loot
tables**.

- Reason + task + change: every quest states why now (a person's
  need, not a noticeboard), what the player does with verbs they
  already own at that point, and what visibly changes afterwards
  (place, person, route, sanctuary, record). Missing any one is
  filler; cut it or connect it to a consequence chain.
- Hook in one line: who asks, what they want, why Elyra, why now.
  Objectives as verb + target + place in the journal, written in
  Elyra's plain voice, readable in seconds; the journal never knows
  more than she does (no guarded-truth leaks in UI text).
- Side quests mirror a theme at small scale (grief, personhood,
  blame, repair) from a new angle, completable in one session, never
  repeating the main plot beat. Vary structure between consecutive
  quests (investigate, defend, escort, deliver, repair, witness) —
  not fetch/kill chains.
- Coherence check before writing: quest references at least one
  existing lore element, giver has a voice card, prerequisites form a
  DAG with stable IDs, fail/abandon/sequence-break states are
  acknowledged without soft-lock, and completion is recorded by stable
  ID so streaming-cell reload never resurrects it.
- Choice inside a quest changes flavour, cost, or local state the
  player can perceive — never the authored story outcome. If a choice
  changes nothing perceivable, cut the choice.

## Environmental storytelling, items, barks, codex

The world is evidence; the player assembles it. Explicit main-plot
lore, implicit worldbuilding — never the reverse.

- Every significant place answers: what happened here before Elyra
  arrived, what evidence remains, who notices it. Layer time in
  materials (Threnos marble under Exodus timber under present
  repair), leave traces of use (worn steps, polished handrail, fresh
  flowers by a burned shrine), and let absence speak (empty pedestal,
  set table, stripped banner hooks). Subtraction test: remove one
  prop; if the story still reads, the prop was decoration.
- Prop rule: every crafted prop in a significant area answers "who
  put this here and why" in the level brief, even if the player never
  learns it. Juxtaposition over exposition: a child's toy by a mass
  grave needs no caption.
- Item/relic descriptions (crystal materials, keepsakes, records —
  never gear): 2–3 sentences, flavour + how it was used + a hint of
  fate/mystery; name a specific person/place/event, imply a larger
  context, carry an emotional tone, state no stats in flavour text.
  Collectively, descriptions sketch characters and events no single
  one explains. Guarded truths stay hint-tier.
- Barks: contextual one-liners keyed to world state (weather,
  cleansing, god death, Elyra's reputation), written from the
  speaker's voice card, rotated so repeats are rare, never required
  to understand the plot. A bark that only delivers lore is rewritten
  as behaviour or cut.
- Codex/bestiary/records: optional depth for invested players, never
  required for gameplay or main-story comprehension; entries are
  in-world documents with authors and bias (church records, blame
  myths, explorer notes contradict each other), unlocked by
  discovery, stable IDs, readable on phone.
- Lore delivery audit per area: critical path understood without
  reading anything optional; discoverable layer rewards exploration;
  deep layer contradicts safely. If a cutscene explains what the
  environment already showed, cut the cutscene line.

## Dark fantasy, pacing, character

Dark fantasy is locked (Neonyne, 2026-12-26): darkness must do work,
paired with the tone contract above and hope earned — never grimdark
decoration, never nihilism as a pose, never cruelty for shock. The per-chapter
productive-darkness audit, compromise/defiance threads, scene/sequel
rhythm, escalation check, arc design, and arc diagnostic are in
`lore-narrative-detail.md`.

- Violence economy: track who pays for violence, in body, home,
  reputation, or belief — including Elyra's god-kills. A death with
  no payer and no changed behaviour afterwards is inert.
- Investment anchor: every dark stretch needs a concrete ordinary
  thing worth protecting on screen (a meal, a table, a repaired
  bridge, a named village routine), not an abstract "world".
- Beat ledger: each planted gun, promise, debt, recipe, name, or
  record gets a stable ID, plant chapter, payoff chapter, and owner.
  Review the ledger per arc; an unpaid plant is either paid,
  deliberately left as mystery (labelled), or cut.
- Templates are diagnostics, never moulds: check the 12-chapter
  outline against three-act proportions, escalating stakes, and a
  midpoint reversal to find sag, then keep Eclipsia's shape. Quiet
  chapters may use a no-conflict four-part turn (setup, development,
  twist, reconciliation) for grave/meal/home beats. Never force
  Hero's Journey, Save-the-Cat beats, time loops, or non-linear
  structure onto canon to satisfy a template.
- Concept budget per chapter: at most ~2 genuinely new concepts
  (term, rule, faction, species truth) introduced on the critical
  path, fewer in Ch.1; deepen an existing concept before adding one.
  Sensory experience of a thing precedes its rule explanation, and a
  reveal is spent only where it serves the current conflict — mystery
  first, answers at the point of need.
- Fair-play foreshadowing: a payoff (creator reveal, mimicry, god
  death) needs at least one earlier trace readable in hindsight and
  deniable at the time; guarded truths stay hint-tier until their
  chapter. No payoff may depend on information only in optional codex.
- One-line core per speaking character: wound, false belief, conscious
  want, hidden need, in that causal order. Want drives plot, need
  drives arc; achieving want without need leaves the character
  broken, which is a valid mid-story state.

## Belief and monoculture

How the pantheon faith works in practice (truth vs belief layers,
practice before doctrine, schism after god deaths, legitimation,
transmission, rite parameter sweep), scarcity-shaped culture, and
the full monoculture audit are in `lore-world-detail.md`. The floor
that always applies: no planet-of-hats — a species, region, guild,
clan, or church circle defined by one trait, job, or temperament
fails. Each needs internal diversity on at least three axes
(regional subculture, class/wealth, generation,
interpretation/schism, town vs road, or a remembered conquest/blame
held differently). Concentrations stay settlement outcomes, never
essence (Exodus guardrail); minorities and dissenters are present in
scenes, not only in docs.

## The entity and naming

The entity is an intelligent predator that wants to
consume/overwrite the world, notices Elyra when Nia dies because
grief makes her a person, and mimics Nia wrongly — never a mindless
force, never an explainable boss species. Its visual language stays
Eclipsia's: purple corruption distinct from Elyra's white crystals,
wrong geometry and scale cues in the Center (distances, shadows,
repeated architecture), no borrowed tentacle/abyss iconography, no
sanity/madness meter. The wrongness ladder, terror/horror/revulsion
ratio, and author-known/player-partial rules are in
`lore-entity-naming-detail.md`, with the naming system.

Naming: Eclipsia needs a naming language, not a conlang — no full
grammar, no dialogue in invented tongue, no pronunciation burden on
phone. Collision check before locking: no two major names within one
sound or one letter-shape of each other (the Elyra/Ilyra lesson), no
shared nickname for Elyra, no name that reads as a famous borrowed
character/place. Check against the full cast/settlement list, not
just the current chapter.

## Editing, continuity, production

- Minimum effective edit: make the smallest edit that fixes the named
  problem; distinctive writing should still sound like the same
  character/scene after. If a draft is already clear, preserve it and
  say so — an edit pass that must change something will invent faults.
- Preserve facts, names, numbers, negation, conditions, causal links,
  and degree of certainty: never turn "most" into "all", never drop a
  hedge that marks a real limit (knowledge state, guarded-truth tier),
  never invent detail to make a line concrete — flag the gap or keep
  the accurate general line. Stable line IDs, localisation keys, and
  canon terms are protected regions unless the edit is explicitly
  about them.
- Do not line-edit while drafting: draft to the locked beat/voice
  card, label it draft, then edit in a separate pass (separate agent
  where the stakes justify it) reading as a stranger who does not
  know what was meant.
- Continuity sweep per chapter before locking, against who is allowed
  to know what and when they learned it. The sweep flags, it does not
  rewrite canon: fix the scene, or record a deliberate canon change
  in gdd-canon/docs in the same pass (story freedom), never silently
  edit one side to match.
- Narrative production: freeze an input packet (scope, locked canon
  IDs, tone, cast, knowledge tiers, open decisions, out of scope)
  before a chapter/region ticket; work in dependency order
  (world/faction → quest/beat → environment/barks/codex and
  authorised dialogue → independent review), parallel only where
  stages are independent; reviewer is not the author.

Edit/detect modes, pass order, the knowledge ledger, and the full
packet discipline (handoffs, consistency matrix, severity loop, scale
modes) are in `lore-editing-production-detail.md`.

## Rejected from sources

Voice acting/performance/TTS, screenplay/Fountain format, branching
dialogue structures or branching endings, gear/loot/rarity rewards,
fetch/kill quest chains, mandatory codex lore,
router/orchestration/agent-team harnesses, wiki/second canon tree,
novel/book workflows (book graph, KDP, podcast), gamestack
state/router machinery, any source's own world, characters, or
examples, guided-Q&A story generation (story freedom: decide and
record, tell Neonyne when done), template-as-mould structure,
grimdark nihilism/shock cruelty, anti-refusal framing, paid/API
story generators, novel-manuscript tracking machinery/CLI, conlang
construction as a requirement, species-essentialist culture
generation, Lovecraft imitation or period-diction pastiche,
Zalgo/glyph-corruption text, eldritch narration toggles,
sanity/madness meters, full conlang grammar/scripts,
elvish/harsh-fantasy presets, name-generator installs.

## Detail Files

- `lore-dialogue-detail.md` — voice-card fields in depth, blind test
  and separate-agent dialogue audit, unsaid-sentence scene method.
  Open with `muse.read` before finalising voice cards, auditing
  dialogue, or drafting a charged exchange.
- `lore-narrative-detail.md` — productive-darkness audit, narrative
  system and pacing/foreshadowing discipline, character arc design
  and arc diagnostic. Open with `muse.read` before chapter/arc
  planning or when an arc does not land.
- `lore-world-detail.md` — power/scarcity/lived religion, belief
  system mechanics, monoculture audit. Open with `muse.read` before
  designing a rite, settlement, faction, or region.
- `lore-entity-naming-detail.md` — entity presentation rules
  (wrongness ladder, partial rules, mimicry) and the naming language
  (regional palettes, shared Threnos root, complexity cap). Open with
  `muse.read` before entity scenes or coining names.
- `lore-editing-production-detail.md` — continuity knowledge sweep,
  minimum-edit and draft/edit pass discipline, narrative production
  packet. Open with `muse.read` before a chapter continuity sweep,
  an edit pass, or a chapter/region narrative ticket.
