# 32 — Environment Storytelling: Props, Ruin, Lived-In Detail, Lore Tiers

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Purpose; 2. Principles; 3. Prop system; 4. Ruin and decay language; 5. Lived-in detail; 6. Lore delivery tiers; 7. Briarford / West application; 8. Anti-clutter and mobile readability budget; 9. Step workflow (per location); 10. Checklists and QC gates. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**,
> pixel-texture style locked for now, **mobile-only Android (no desktop)**,
> Blazium **0.9.149** / Godot + GDScript, Blender models. Elyra: white bob,
> red eyes, gold halo/ear units, purple scarf/lining, black armour
> dress/cloak, mechanical gloves/boots, white crystal shards separate.
> Briarford / West is Chapter 1; **corruption never in Briarford plaza**
> `[Canon]`. Colour law: white = crystal/sanctuary only, purple =
> corruption + Elyra's scarf, red = danger/eyes/small heraldic cross,
> navy = banners (file 30 §4.1). Canon + master directive win on conflict.
> Publish / spend / identity / device / listening gates need Neonyne's go.
> There is **no separate art-QC gate**: the maker runs the checks in this
> file and Neonyne gives the look verdict.
> Companion files: `30-art-direction-bible.md` (pillars/palette/wear),
> `31-character-design.md` (cast), plus existing level/town, writing/lore
> and shader/lighting playbooks in this folder.

> **Labels:** `[Sourced]` = documented/measured externally, cited in §12.
> `[Proposal]` = our starting choice, prove it in a real Blazium
> capture at gameplay zoom on a phone-sized frame. `[Canon]` = locked as
> briefed. `[gate]` = PASS / FAIL / NOT RUN / BLOCKED. Unlabelled numbers
> are mistakes.

---

## 1. Purpose

Environment storytelling is staging player space with environmental
properties that can be interpreted as a meaningful whole, furthering the
narrative `[Sourced]` (§12.2) — the definition from Harvey Smith and
Matthias Worch's GDC talk "What Happened Here?", about spaces that invite
the player's mind to piece together implied events `[Sourced]` (§12.1).
The designer places the *effects*; the player works out the *cause*.
That deduction loop — evidence → notice → infer → question → look closer
→ more evidence — is play, because looking is the verb `[Sourced]` (§12.3).

For Eclipsia this file exists to make Briarford and the West feel
*inhabited before Elyra arrived and continuing after she leaves*, to
deliver lore at the right depth for the right player, and to do both
without burying a phone screen in clutter. It governs prop selection
and placement, ruin/decay language, lived-in detail, lore delivery
tiers, and the anti-clutter budget. Level layout, navigation and combat
space are owned by the level playbook; writing quality by the writing
playbook; this file is where they meet the visible scene.

Three promises this file keeps:

1. **Every placed prop earns its place** — story, function, navigation
   or composition. Decoration that does none of these is clutter (§8).
2. **The main story never depends on optional detail.** A player who
   never inspects anything still understands Chapter 1; a player who
   inspects everything is rewarded with depth (§6).
3. **Readability outranks richness** (file 30, P1/P5). A story prop the
   player cannot see, or that hides an enemy, has failed twice.

---

## 2. Principles

### 2.1 The removal test

Stage two or three props whose arrangement only makes sense if something
happened: knocked-over stool, half-eaten loaf, spilled mug, muddy
footprints to an open window. The test for each prop: does it help answer
"what happened here?" If you can remove one and the story stays the same,
it isn't doing any work `[Sourced]` (§12.1). Apply the removal test to
every storytelling cluster in Eclipsia. Props that fail are deleted, not
kept "for richness" — richness comes from clusters that pass.

### 2.2 Four layers of place-story

A place can tell its story in four layers `[Sourced]` (§12.3):

| Layer | Question | Eclipsia example `[Proposal]` |
|---|---|---|
| History | Who built this, for what? | Old stone shrine base under newer timber chapel; worn banner poles |
| Past event | What happened here? | Barricaded gate, scorch marks outside the wall, abandoned cart |
| A life | Who lives here, and how? | Two mugs by the well, mended fence, herb bundles, child's wooden sword |
| Present | What is happening now? | Stall half-packed, lamp lit, laundry out, soup pot steaming |

Every major Briarford location should carry at least two layers
`[Proposal]`, and the plaza must carry *life + present* strongly
(it is safe, maintained, inhabited) with history present but corruption
absent `[Canon]`. A location with only "past event" reads as a diorama;
only "life" reads as a dollhouse with no story pressure.

### 2.3 Techniques

- **Tableau:** objects arranged as a frozen moment (chair, plates,
  drawing) `[Sourced]` (§12.3). Eclipsia: meal interrupted, tools laid
  down mid-repair, prayer candles before a shrine.
- **Juxtaposition:** two things together say a third (wedding photo face
  down beside a packed suitcase) `[Sourced]` (§12.3). Eclipsia: navy
  banner fresh-painted beside a faded older banner; child's toy beside
  a guard's spear rack.
- **Cause and effect in space:** show effect first, player follows to
  cause; scorch marks darken toward the burnt door `[Sourced]` (§12.3).
  Eclipsia: purple creep thickens toward its source — outside the plaza,
  always `[Canon]`; worn path deepens toward the well.
- **Absence:** what is missing — empty hook, cleaner rectangle where a
  picture hung, place laid for someone who isn't there `[Sourced]`
  (§12.3). Eclipsia: empty stall with awning folded, missing bell,
  unoccupied guard post with spear still racked. Absence is cheap
  (few props) and mobile-readable (large shapes).
- **Before/after:** same place in two states; the change tells the story
  `[Sourced]` (§12.1). Eclipsia: Briarford revisited after a story beat —
  banners changed, stall reopened, barricade built/removed. Requires
  state planning (§7.4), not just prop placement.
- **Words in the world:** signs, notices, graffiti, carved names
  `[Sourced]` (§12.3). Eclipsia: heraldic signboards (icon + few words),
  notice board, gravestones, shrine inscriptions. Text must obey lore
  tiers (§6) and never carry main-quest-critical information alone.
- **Signs with a purpose:** markers that do a job in-world and tell story
  (resistance lambda marking caches in *Half-Life 2*) `[Sourced]` (§12.3).
  Eclipsia: navy banner = West authority/safety; white crystal = sanctuary;
  purple creep = corruption boundary. These are colour-law signs (§5).

### 2.4 Let them find it; lead the eye

Don't narrate what the scene already shows `[Sourced]` (§12.1): if the
tableau says "meal interrupted", no dialogue line explains the meal.
But a story spot only works if the player looks at it: make it brighter
than surroundings, frame it with a doorway or path, keep clutter away
from it `[Sourced]` (§12.1). A clue the player doesn't see isn't a clue:
key objects go on the path and in the sight line, framed by the entry
`[Sourced]` (§12.3). In isometric view, "sight line" means: visible in
the default camera framing when entering the area, not hidden behind a
roof, tree or tall prop, and separated by value/accent from its ground.

### 2.5 Gameplay honesty

Environmental storytelling also teaches: a sawblade stuck in a zombie
suggests using saws; a fried enemy on a fence warns about the fence;
props suggest puzzle hints non-intrusively `[Sourced]` (§12.2).
Eclipsia version `[Proposal]`: corruption props near a path
warn before enemies appear; a broken bridge with planks nearby suggests
the crossing; sanctuary white visible from a dangerous area promises
safety and direction. Story props must never lie about gameplay: a
climbable-looking ladder that is decoration, a door that looks openable
but is scenery, a purple pool that is harmless — each teaches the player
to ignore the environment, which destroys this whole system.

---

## 3. Prop system

### 3.1 Prop classes

| Class | Job | Examples (Briarford) | Rules |
|---|---|---|---|
| Landmark | Navigation, identity | Sanctuary crystal, banner pole, well, shrine, big tree | Tallest/most distinct in area; visible from entries; never duplicated nearby |
| Functional | Gameplay interaction | Stall counter, door, chest, notice board, save/sanctuary point | Consistent interaction language; accent/value separation; same look = same verb |
| Story cluster | Tableau/juxtaposition/absence | Interrupted meal, mended fence + tools, empty stall | 2–3 props, removal test (§2.1), framed, clutter-free halo (§8) |
| Lived-in dressing | Life layer, believability | Crates, barrels, firewood, laundry, herb bundles, buckets | Clustered by use, wear level correct, quiet palette |
| Ground story | Paths, wear, traces | Worn path, mud, scorch, footprints, spilled grain | Large soft shapes; never noisy texture detail (§8) |
| Boundary/warning | Danger/safety signalling | Purple creep edge, barricade, broken fence, banner line | Colour-law strict; readable before danger is reached |

### 3.2 Placement rules `[Proposal]`

1. **Cluster by use, not by scatter.** Props group where the activity
   happens: buckets + rope + trough at the well; crates + sacks + scale
   at the stall; firewood + axe + stump together. Randomly sprinkled
   single props read as noise and fail the removal test.
2. **Contact and grounding.** Every prop sits on the ground with contact
   shadow/AO, aligned to slope and to neighbouring structures. Floating,
   intersecting or grid-snapped props break believability faster than
   missing props. Slight rotation/offset variation inside a cluster is
   life; perfect rows are a warehouse, not a village — except where
   order is the story (guard spears racked, market stalls aligned).
3. **Paths stay clear and readable.** Walkable routes are the quietest
   ground in frame (file 30 §4.2); story clusters sit at path edges,
   doorways and plaza margins where they are seen without blocking
   movement or hiding actors.
4. **Framing.** Story clusters get a frame: doorway, arch, fence gap,
   tree shade edge, light pool. Unframed clusters in open ground get
   walked past.
5. **Height discipline.** Tall props (poles, trees, stacks) never stand
   where they occlude Elyra/enemies on paths at iso zoom (file 30 §7).
   Occluder treatment, if any, is recorded in the scene notes.
6. **Repetition with variation.** Kit props (barrel, crate, fence) repeat
   as family members (file 30 §9.1): same invariants, varied rotation,
   wear, dressing. Identical clones in a row and every-instance-unique
   both fail — one reads as copy-paste, the other as collage.
7. **Reserved colours only with authority.** White prop = crystal/
   sanctuary; purple prop = corruption; red prop = danger/heraldic
   cross; navy cloth = banner/heraldry. A white-painted fence, purple
   flowers by the well, red awning: all vocabulary errors (file 30 §4.1).

### 3.3 Prop brief (per story cluster)

```markdown
# Story cluster — <location / name>
- Layer(s): history / past event / life / present
- Question it answers ("what happened here?"):
- Props (2–3) + arrangement:
- Removal test: each prop's contribution
- Framing / sight line from entry:
- Lore tier (§6): 0 ambient / 1 inspect / 2 deep
- Colour-law check:
- Wear level (file 30 §5.3):
- State changes (before/after beats):
- Capture: gameplay zoom, phone frame, greyscale
```

Clusters without a brief are dressing, and dressing is budgeted by §8,
not exempt from it.

---

## 4. Ruin and decay language

### 4.1 Decay is a scale, not a texture

Wear levels (file 30 §5.3): 0 pristine (sanctuary/crystal), 1 maintained
(Briarford), 2 frontier/battlefield, 3 ruin/corruption. Each level has a
visible grammar `[Proposal]`:

| Signal | L1 maintained | L2 frontier | L3 ruin/corruption |
|---|---|---|---|
| Roofs/walls | Intact, patched | Damaged, repaired with scavenged material | Collapsed, open to sky |
| Vegetation | Gardens, trimmed | Weeds at edges, overgrown paths | Overgrowth through structures |
| Props | In use, stored | Abandoned mid-use, barricades | Broken, scattered, purple creep |
| Ground | Worn paths, swept plaza | Mud, debris, scorch | Cracked, creep-covered, dead growth |
| Light | Lamps lit, windows warm | Fewer lamps, some dark | No human light; purple/white emissive only |
| Heraldry | Navy banners fresh | Banners faded/torn, still flying | Banners fallen/absent — absence tells it |

### 4.2 Ruin storytelling rules

- **Ruins show former function.** A ruined mill still reads as a mill
  (wheel, channel, sacks) before it reads as rubble. History layer
  (§2.2) requires recognisable original purpose; generic rubble piles
  tell no story and clutter the frame.
- **Damage has a cause and a direction.** Collapse falls one way, scorch
  radiates from a source, creep thickens toward its heart (§2.3 cause/
  effect). Random damage everywhere is noise.
- **Decay gradients, not cliffs.** Briarford (L1) → outskirts (L1–2) →
  battlefield/frontier (L2) → corruption edge (L3) should transition
  over distance, so the player feels leaving safety before being told.
  The one hard boundary is canon: corruption purple stops before the
  plaza, absolutely `[Canon]` — the gradient approaches Briarford, it
  does not enter its heart in Chapter 1.
- **Ancient ≠ corrupted.** Old Center/divine ruins decay by time (stone,
  moss, collapse, white crystal remnants where canon allows); corruption
  decays by purple creep and wrong growth. Mixing the two grammars
  everywhere makes both meaningless. Which grammar a ruin uses is a
  story decision recorded in its brief.
- **Safety reads at a glance.** Maintained + lamps + navy banners +
  people = safe. The player should classify a new area safe/unsafe from
  the entry capture. If a "safe" village and a "dangerous" ruin need
  dialogue to distinguish, the environment has failed.

### 4.3 Battlefield/West application `[Proposal]`

West is the human/battlefield region; Briarford sits inside that history.
Battlefield traces belong *outside* the maintained core: old earthworks
reused as field boundaries, a memorial stone with carved names (lore
tier 1), scavenged armour pieces as fence repairs, guard presence that
makes sense. Inside Briarford, the war is memory and preparedness
(banners, spear rack, notice board), not fresh destruction — Chapter 1
needs a home worth protecting before it can threaten it.

---

## 5. Lived-in detail

Lived-in is the *life* + *present* layers (§2.2) done with restraint.
The goal is believable use, not maximum objects.

### 5.1 The use test

For each dressing cluster ask: who uses this, how often, and where do
they stand? Firewood stacked far from any door, buckets with no well,
stall goods with no storage: dressing that fails the use test is
deleted or moved. Believable placement lets players use real-world
knowledge to orient themselves — gold in the lord's chambers, little in
servants' quarters is the classic level-design form `[Sourced]` (§12.2).
Briarford form: best goods near the stall front, storage behind; tools
by the workshop door; washing near water; shrine offerings fresh, not
dusty, if the shrine is tended.

### 5.2 Daily-life vocabulary (Briarford kit) `[Proposal]`

- **Food/home:** soup pot, bowls, bread board, herb bundles, firewood,
  water buckets, laundry line (ordinary cloth colours only — no navy
  sheets, no purple dress on the line, no white tablecloth mass).
- **Work:** tools laid down mid-task, half-mended fence with hammer and
  nails, cart with one wheel off and propped, grain sacks, scale.
- **Care/community:** shrine candles/offerings, bench worn smooth,
  notice board with layered notices, memorial flowers (desaturated),
  child's wooden sword left by a door.
- **Preparedness:** spear rack, banner poles maintained, gate barricade
  timber stacked ready but not deployed, guard lantern.
- **Absence details:** empty hook by the door, folded stall awning,
  unlit lamp in a lit street (whose house is dark, and why — tier 1).

Each item is small; the *cluster + arrangement* carries the story.
Single scattered "life props" without cluster or use are clutter (§8).

### 5.3 People complete the picture

Props imply people; NPC placement and idle behaviour confirm them
(file 31). A stall with goods and no stallkeeper, a well with buckets
and no one ever drawing water, reads as a stage set. Scene briefs pair
each lived-in cluster with its person or routine, or record deliberate
absence as the story (§2.3). Overheard conversation and level animation
are part of environmental storytelling's wider toolkit `[Sourced]`
(§12.2) — budgeted like props, never as exposition dumps.

### 5.4 Interiors

Interiors compress the same rules: fewer, larger reads (hearth, table
tableau, bed, shrine corner, work bench), value separation from Elyra's
black cloak is the hard gate (file 31 §6), lamp light pools frame story
clusters, and every interior answers "who lives here?" in one capture.
Interior clutter density is *lower* than exterior proposal, because the
frame is smaller and actors fill more of it.

---

## 6. Lore delivery tiers

### 6.1 Why tiers

*Dark Souls* delivers history through item descriptions (2–5 sentence
flavour texts), cryptic NPC dialogue and environmental composition, with
virtually no explanatory cutscenes; the world is excavated rather than
consumed, and the studio accepted most players would not reconstruct the
full lore `[Sourced]` (§12.4). Narrative access there runs through NPC
dialogue, item descriptions and visual design, and the player chooses
how deeply to engage without the game breaking flow `[Sourced]` (§12.5).
Eclipsia is a story RPG with authored dialogue, not a Souls clone — but
the tiering principle transfers: depth is opt-in, surface is clear.

### 6.2 The tiers `[Proposal]`

| Tier | Channel | Player effort | May carry |
|---|---|---|---|
| **0 — Ambient** | Silhouette, palette, tableau, banners, decay level | None; seen while playing | Mood, safety/danger, faction, "something happened here" |
| **1 — Inspect** | Examine prompt on prop/notice/gravestone/shrine; short text | Walk up, tap | Names, local history, character hints, quest flavour, foreshadowing |
| **2 — Deep** | Item descriptions, collected notes, repeated NPC talk, hidden clusters | Seek, read, connect | Cosmology, old wars, god/church history, character backstory |
| **Main** | Authored dialogue/quests/cutscene-equivalents | Required path | Chapter plot, identity reveals, anything the player *must* know |

Rules:

1. **Nothing main-plot-critical lives only in tier 1/2.** If missing it
   breaks comprehension, it moves to Main or is repeated there.
2. **Tier 0 must not contradict Main.** Ambient story that implies the
   opposite of the authored plot is a bug, however pretty.
3. **Each tier rewards its effort.** Tier 1 text is specific (a name, a
   date, a small human detail), not generic ("an old well"). Tier 2
   fragments connect across locations; single isolated deep lore with no
   echo is trivia.
4. **Placement is meaning.** Where an item/cluster is found is part of
   its story — a bow on a corpse in a ruin is loot or tragedy depending
   on context the environment supplies `[Sourced]` (§12.5). Briefs state
   why *here*.
5. **Text length discipline:** tier 1 proposal 1–3 short lines; tier 2
   item text proposal 2–5 sentences after the Souls form `[Sourced]`
   (§12.4). Longer belongs in dialogue/docs, not inspect prompts on a
   phone.
6. **No lore walls.** Notice boards, bookshelves and graveyards are
   tiered clusters with one hero text, not ten simultaneous reads.

### 6.3 Briarford lore map (Chapter 1) `[Proposal]`

- Tier 0: maintained village, navy banners, shrine tended, guard
  prepared, corruption absent from plaza → "safe home, war remembered,
  threat outside."
- Tier 1: memorial names, notice board (missing person / market day /
  guard rotation), shrine inscription, empty stall story, dark house.
- Tier 2: old shrine base under chapel (older faith), battlefield
  scavenging in fence repairs, banner heraldry history, item texts on
  West-made goods.
- Main: authored Chapter 1 dialogue/quests only.

Writers own text quality and canon consistency; this file owns tier
assignment and placement. Canon/story changes follow the standing
writer/continuity process and are recorded; environment briefs update in
the same change.

---

## 7. Briarford / West application

### 7.1 Plaza (the Chapter 1 thesis statement)

The plaza must read, in one phone-frame capture: safe, inhabited,
West-heraldic, worth protecting. Composition `[Proposal]`:

- Landmarks: well or shrine as centre, navy banner poles as verticals,
  market stalls at margins, sanctuary direction signposted by white
  crystal language only where canon places it.
- Accent: navy + small red cross (file 30 §4.2). No purple. No white
  masses except crystal/sanctuary. No red awnings/roofs.
- Layers: life (stalls, buckets, laundry at edges), present (people,
  half-packed stall, lit lamps), history (old shrine base, memorial),
  past event *remembered* not fresh (memorial, preparedness).
- Quiet ground centre for movement, gathering and any plaza scene;
  clusters at edges/doorways (§3.2). Elyra findable instantly in crowd
  (file 31 §5.6).

### 7.2 Streets, homes, workplaces

Each building front answers "who/what is here?" by silhouette + cluster:
smith (forge glow — lamp/fire language, not danger red mass; tools,
quench bucket), inn (bench, signboard icon, barrels, warm windows),
homes (herb bundles, laundry, child's toy, wood pile), elder/keeper
house (shrine offerings, tended garden). Signboards use icons + heraldic
discipline; a street of identical houses with different text signs has
failed tier 0.

### 7.3 Edge of village → outside

Gradient (§4.2): maintained → prepared (gate, barricade timber, guard
post) → frontier traces (old earthworks, memorial, abandoned cart) →
corruption signs increasing with distance from plaza. First corruption
sighting is a designed beat: framed, tier 0 unmistakable (purple creep
on a dead tree/fence), before first corruption enemy. The player learns
the vocabulary in safety, then meets it as danger.

### 7.4 Before/after states

Chapter 1 beats that change Briarford (arrival, threat news, defence,
aftermath — exact beats from story) each get a prop-state list: banners,
stalls open/closed, barricade deployed, lamps, notice board content,
memorial additions. State changes are large-shape changes readable at
iso zoom, not texture swaps. A returning player should feel the change
before reading any text `[Sourced form]` (§12.1).

### 7.5 West beyond Briarford

Other West locations reuse the grammar with different layer mixes:
watch post (present + preparedness), mill (life + work), battlefield
memorial (history + past event), ruined farm (past event + absence,
L2–3, corruption only if story places it). Regional palette/material
family stays West (file 30 §4.3); identity comes from layer mix and
landmark, not new colours.

---

## 8. Anti-clutter and mobile readability budget

### 8.1 Why clutter kills story

Detail makes a world rich, but every high-contrast edge and saturated
colour asks for attention; when the whole screen shouts at one volume,
key, enemy and path blend into noise. Readable games separate gameplay
from decoration: background detail grouped with calm rest areas, and
anything the player must act on gets contrast/shape/colour the
background does not use `[Sourced]` (§12.6). Visual clutter is detail
all equally loud, so things that matter disappear `[Sourced]` (§12.6).

### 8.2 The budget `[Eclipsia proposal, after sourced forms]`

- **Quiet frame:** roughly a third of the frame visually quiet (calm
  ground, wall, sky/roof) `[Sourced]` (§12.6); dense and sparse areas
  alternate in rhythm rather than uniform density `[Sourced]` (§12.7).
- **Cluster, don't scatter:** dressing in use-clusters (§3.2) with calm
  ground between clusters. Proposal starting cap: one story cluster +
  two dressing clusters per screen-width of street/plaza edge, proven or
  revised by capture.
- **Background muting:** scenery lower contrast/saturation than actors
  and interactables; fog/aerial perspective may help distance
  `[Sourced]` (§12.6) — in iso view, far-edge muting must not wash out
  landmarks.
- **Ground calm:** ground texture low internal contrast, no dark internal
  outlines, worn-path story in large soft shapes (file 30 §4.2). Noisy
  ground is the fastest way to swallow Elyra and enemies.
- **Accent rationing:** saturated accents per frame counted: banner
  navy/red cross *or* corruption purple *or* sanctuary white as the
  dominant; supporting accents small. Two dominant accents competing =
  split focus, fix by muting one.
- **Motion rationing:** moving/glowing elements draw the eye; if
  everything moves, nothing does. Ambient motion (laundry, lamp flicker,
  birds) stays subtle and away from combat/story focus `[Proposal]`.

### 8.3 Review method

Greyscale + small-size screenshot review; five-second test (point to
key/enemy/path — here: Elyra, threat/exit, interactable/story cluster);
strip or tone down detail until the test passes `[Sourced]` (§12.6).
Squint test: key elements stand out, decoration blends into background
= correct hierarchy. Run on phone-width frame, in motion where possible,
with UI present. A scene that passes as a still and fails in motion has
failed.

### 8.4 Performance honesty

Every prop is triangles, draw calls and texture memory on a phone.
Story value per prop (§2.1 removal test) is therefore also a performance
argument: clusters that pass earn their budget; scatter that fails is
cut for readability *and* frame rate. Budgets live in the performance
playbook; this file's rule is that no cluster is exempt from the removal
test because it is "only decoration".

---

## 9. Step workflow (per location)

1. **Location brief.** Story function, layers (§2.2), wear level, lore
   tiers present, landmark, accent, state changes, who lives/works here.
2. **Tier 0 sketch.** Blockout capture: massing, landmark, paths, plaza/
   street quiet ground. Greyscale check before any dressing.
3. **Story clusters.** Brief each cluster (§3.3); place 2–3 prop
   arrangements at framed path-edge positions; removal test.
4. **Lived-in dressing.** Use-clusters (§5.1) within clutter budget (§8.2);
   pair with NPCs/routines or deliberate absence.
5. **Ground story.** Worn paths, traces, gradients (§4.2) in large soft
   shapes; colour-law check (no purple in plaza, etc.).
6. **Lore placement.** Tier 1 inspect points, tier 2 items/notes with
   placement meaning (§6.2); writers supply/approve text.
7. **Capture battery.** Gameplay zoom phone frame, greyscale, squint/
   small, crowd/combat if applicable, entry sight-line views, before/
   after states.
8. **Five-second + removal review.** Strip failures; record PASS/FAIL/
   NOT RUN (§10); Neonyne look verdict on the location capture set.
9. **Record.** Briefs updated as-built; state lists and lore map updated;
   exceptions logged with reasons.

---

## 10. Checklists and QC gates

### 10.1 Maker checklist (per location)

- [ ] Location brief: layers, wear, landmark, accent, states (§9.1).
- [ ] Tier 0 read: safe/danger, faction, function from entry capture.
- [ ] Every story cluster briefed + removal test passed (§3.3).
- [ ] Dressing clustered by use; use test passed (§5.1); clutter budget held (§8.2).
- [ ] Colour law sampled; corruption absent from Briarford plaza `[Canon]`.
- [ ] Paths quiet/clear; tall props do not occlude actors (§3.2).
- [ ] Lore tiers assigned; nothing main-critical in tier 1/2 only (§6.2).
- [ ] NPC/routine pairing or deliberate absence recorded (§5.3).
- [ ] Capture battery run at phone frame incl. greyscale (§9.7).
- [ ] Before/after states listed and captured where beats require (§7.4).

### 10.2 Gates — PASS / FAIL / NOT RUN / BLOCKED

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| G32-1 Plaza thesis | §7.1 read in one capture, no corruption/purple | Plaza capture + verdict | `NOT RUN` |
| G32-2 Layer coverage | Major locations carry ≥2 layers (§2.2) | Location briefs | `NOT RUN` |
| G32-3 Removal test | Story clusters pass §2.1 | Cluster briefs | `NOT RUN` |
| G32-4 Decay gradient | L1→L3 transition, hard plaza boundary | Route capture set | `NOT RUN` |
| G32-5 Lore tiers | Tier map complete, main plot not tier-dependent | Lore map + writer check | `NOT RUN` |
| G32-6 Clutter budget | Quiet frame, five-second test, greyscale | Test records + captures | `NOT RUN` |
| G32-7 Gameplay honesty | No lying doors/ladders/hazards (§2.5) | Location walkthrough record | `NOT RUN` |
| G32-8 Before/after | State changes readable at iso zoom | State capture pairs | `NOT RUN` |

PASS needs evidence. Internal PASS is never chapter readiness; Neonyne's
look verdict and device/playtest gates remain separate.

---

## 11. Anti-patterns and open decisions

### 11.1 Anti-patterns

1. **Scatter dressing.** Single props sprinkled for "richness"; fails
   removal/use tests, buries story clusters. Fix: cluster by use.
2. **Museum village.** Pristine, uninhabited, no life/present layer.
   Fix: §5 vocabulary + people/routines.
3. **Rubble everywhere.** Uniform decay, no gradient, no former function.
   Fix: §4 grammar, cause/direction, recognisable ruins.
4. **Corruption in the plaza** (or purple decoration anywhere safe).
   Canon violation and vocabulary destruction. Fix: §7.3 gradient.
5. **Exposition props.** Signs/notes explaining what the tableau already
   shows, or carrying main plot alone. Fix: §2.4, §6.2 rules.
6. **Lying environment.** Decorative doors/ladders, harmless purple,
   climbable-looking walls. Fix: §2.5 honesty audit.
7. **Noisy ground.** High-contrast texture detail swallowing actors.
   Fix: file 30 §4.2 ground band, large soft ground story.
8. **Accent pile-up.** Banner + corruption + sanctuary + red awning in
   one frame. Fix: §8.2 accent rationing, colour law.
9. **Hidden story.** Cluster behind a roof/tree, outside entry sight
   line, same value as ground. Fix: §2.4 framing/sight-line placement.
10. **State-free world.** Briarford identical before/after major beats.
    Fix: §7.4 state lists.
11. **Generic lore text.** "An old well." Fix: specific tier 1 text or
    no inspect prompt.
12. **Close-up approval.** Location judged in Blender detail, unreadable
    at phone iso zoom. Fix: §9.7 capture battery is the artefact.

### 11.2 Open decisions

1. **Plaza landmark**: well vs shrine vs banner composition as centre
   (§7.1). Decider: level blockout capture + Neonyne verdict.
2. **Inspect interaction language**: prompt style, range, tier 1 text
   presentation on phone. Decider: UI direction + prototype.
3. **Clutter caps** (§8.2) exact numbers per location type. Decider:
   Briarford capture battery + five-second tests.
4. **First corruption sighting** placement/beat (§7.3). Decider: story +
   level design.
5. **Before/after beat list** for Briarford Chapter 1 (§7.4). Decider:
   Chapter 1 story lock.
6. **Interior count/depth** in Chapter 1 (enterable homes vs facades).
   Decider: scope/level direction; affects §5.4 workload.
7. **Ambient motion set** (laundry, lamps, animals) and budget.
   Decider: capture in motion + performance check.
8. **Memorial/notice text content** and names (tier 1/2). Decider:
   writers + canon check.

Decided items move into the relevant section with date/evidence.
Assumption by repetition is drift; surface it.

---

## 12. Sources

### 12.1 Implied events, before/after, lead the eye, let them find it
- https://aigamedev.ai/tutorials/environmental-storytelling-examples/

### 12.2 Definition, vignettes, gameplay uses, believable placement
- https://medium.com/@johnmulholland/game-design-environmental-storytelling-3574aff0ff2b
- https://usecaddie.app/s/how-level-design-can-tell-a-story

### 12.3 Four layers, tableau/juxtaposition/absence, evidence placement
- https://learn.sharebox.app/storytelling-in-games/2-2/

### 12.4 Dark Souls lore through item descriptions, opt-in depth
- https://datafield.dev/video-game-design/part-05/chapter-22/case-study-01.html

### 12.5 Narrative channels, placement as meaning, player-chosen depth
- https://www.gamedeveloper.com/design/narrative-design-in-dark-souls

### 12.6 Visual clutter, quiet frame, greyscale/five-second review
- http://hypercho.com/dictionary/games/visual-clutter

### 12.7 Negative space, dense/sparse rhythm, reserve colour, composition
- https://skillmd.com/skills/claude-dev-suite/gamedev-2d-art-environment-design

### 12.8 Contrast hierarchy, foreground/background separation
- https://www.tutuajans.com/en/blog/contrast-and-readability-where-should-the-player-look.sh

### 12.9 Isometric value budget for ground/walls/actors (shared with file 30)
- https://jream.com/blog/designing-readable-isometric-pixel-art-tilesets

---

## 13. Worldbuilding + asset placement deep dive (2026-12-27)

Ownership: **32 owns placement craft** (why an asset is here, composition,
lived-in logic, placement validation contract); 21 macro world/variety/
verticality §19, 06 map layout, 26 scatter generation, 59 lore truth,
53 ground, 45 vegetation, 69 kit, 41 import budgets. Numbers are
`[Proposal]` until Briarford capture + device proof; gates NOT RUN.

### 13.1 Placement is worldbuilding, not decoration
- `[Sourced]` Designers are narrative architects distributing evidence
  players reconstruct (Jenkins/Carson); the attractive element placed
  where players should go pulls movement without arrows ("weenie").
- Every placed asset answers: **who put it here, why here, how often
  touched, what wear proves it?** No answer = dressing noise, cut it
  or cluster it (§3.2 removal/use tests still govern).
- Tableau logic for story beats: anchor (normal use) → contradiction
  (one wrong thing) → consequence. E.g. set meal + overturned stool +
  dropped navy banner after an alarm.
- Absence is placement too: empty stall, unused table, stripped
  barracks invite inference and make focal props legible. Negative
  space is authored, never leftover.

### 13.2 Composition at the locked iso camera
- Landmark hierarchy per area: 1 primary (Briarford: sanctuary white
  crystal — colour law, sanctuary/Elyra only), secondaries (well,
  shrine, chimney, canopy, gate), tertiaries (navy banners, lamps,
  signposts). Purple = corruption only, never Briarford decoration;
  plaza ban absolute `[Canon]`.
- Tall masses back/north, low props foreground — occlusion is a
  placement error, not a camera problem (43 owns fade mechanics).
- Leading lines (path edges, fences, banner pairs, lamp spacing,
  orchard rows) run diagonally toward plaza/sanctuary/gate, broken by
  a turn/cluster/reveal so they never read as runways. Frame entrances
  with two unlike silhouettes; reveal next landmark after entry.
- Density rhythm dense–sparse–dense: busy market/workshop, open plaza
  apron (combat/NPC reading), quiet lanes, dense gate/orchard edge.
  One focal cluster per screen + supporting clusters + breathing
  ground; clutter lives at walls/corners/thresholds, paths stay clear.
- Region identity from mundane props/material/construction, not only
  monuments (Diablo IV iso pillars; Witcher 3 region palettes).
  Repetition = shared culture, variation = individual household:
  never identical complete clusters twice in one view (21 §19 maths).

### 13.3 Hand-place vs scatter-bake (production split)
- **Hand-place:** buildings, doors, quest props, landmarks, bridges,
  combat cover, anything collidable/interactive/story.
- **Scatter-bake:** grass, pebbles, debris, distant trees. Author with
  ProtonScatter/custom tool, bake transforms into chunk-owned
  MultiMesh + placement manifest (id, asset, transform, chunk, seed);
  runtime never rebuilds scatter. `[Sourced]` MultiMesh = one instanced
  draw, no built-in collision; ProtonScatter instancing ignores
  collision/scripts and upstream warns beta — verify pinned version.
- Blocking scatter (big trees/rocks) gets primitive StaticBody3D
  colliders or is hand-placed instead.
- Snapping `[Proposal]`: architecture 1.0 m grid / 0.5 m sub, yaw 45°
  steps; gameplay props 0.25 m snap, yaw jitter ±3–7°; nature off-grid
  Poisson/min-distance, 360° yaw, scale 0.85–1.20 (buildings/NPCs/
  enemies never scaled, 21 §19). Never jitter doorways/stairs/bridge
  ends/nav gaps. Godot snap is drag-relative — strict grids need
  scripted `snappedf()`.

### 13.4 Ground contact, collision, nav, occlusion lint
- Origin at ground-contact centre + declared `sink` per asset.
  Validate raycasts at origin + footprint corners vs ground mask:
  target −0.02…−0.08 m burial; fail floating >+0.03 m, sunk >0.15 m,
  slope over asset limit (buildings ~5°, trees ~25°). Buildings stay
  upright, foundation skirt absorbs slope; trees/rocks align ≤50%.
- Nav baked **after** final placement, static colliders only, decorative
  scatter excluded `[Sourced: nav independent of physics/rendering]`.
  Clear routes ≥2.0 m, minor ≥1.4 m, doorways ≥1.2 m after erosion;
  no scatter in route splines +0.6 m. Lint POI/spawn/sanctuary path
  queries + 1 m stuck-spot probes.
- Occlusion culling skipped for open iso (baked occluders cost CPU,
  MultiMesh doesn't feed baking); frustum culling per chunk +
  visibility ranges. Lint camera→Elyra rays at POIs, flag occluders
  covering >30% character height.
- Per-12 m-view [superseded → ortho ~9 m] budget `[Proposal]`: ≤120 draw calls incl. shadow,
  ≤80k visible tris, ≤3,000 scatter instances, ≤40 hand props,
  ≤25 collidable; one MultiMesh per asset-type per chunk; shadows only
  large scatter. Device profiling decides (52 owns cost proof).
- Chunks 32×32 m, 3×3 load + hysteresis; ownership by asset origin
  (no border duplicates); border-crossers hand-placed persistent or
  clipped by design; deterministic seeds, rebake diffable; nav seams
  overlap + connectivity lint.

### 13.5 Validation + golden captures
- Headless per-chunk lint fails build on: floating/sunk, slope, OBB
  overlap with clearance zones, missing collider/LOD/shadow settings,
  scale/rotation outliers, budget overruns, unreachable POIs, border
  duplicates, non-deterministic rebake.
- Golden captures: 4–8 marked viewpoints at gameplay ortho pose +
  nav/collision debug variants, fixed time/seed/resolution;
  `frame_post_draw` + image metrics vs reference, drift threshold.
  Placement changes regenerate goldens only after diff approval
  (checker-owned re-baselining, 58).
- Gates **PL1–PL5 NOT RUN**: lived-in cluster audit, composition/
  landmark capture, ground-contact lint, nav/clearance lint, budget/
  golden-diff. No placement exists in-engine yet beyond greybox.

### 13.6 Sources (added)
- Jenkins narrative architecture: https://electronicbookreview.com/publications/game-design-as-narrative-architecture/
- Carson weenie/composition: https://www.zachsimms.com/writing/worldbuilding/game-worlds/ · https://falcon.so/resources/game-design/environment-design
- BotW triangle rule: https://www.gamedeveloper.com/design/5-design-lessons-learned-from-i-the-legend-of-zelda-breath-of-the-wild-i-
- Diablo IV iso pillars: https://fallbrumby.artstation.com/projects/1NQRL2
- Godot raycast/occluder docs: https://docs.godotengine.org/en/4.0/tutorials/physics/ray-casting.html · https://docs.godotengine.org/en/4.0/classes/class_occluderinstance3d.html
- MultiMesh/ProtonScatter: https://bitsoulhosting.com/marketplace/blog/meshinstance3d-vs-multimesh-godot-4-rendering-guide · https://deepwiki.com/HungryProton/scatter/1-overview

## 14. Story → game prop (2026-12-28)

Ownership: **32 owns story-to-prop translation** (beat → hero/supporting/
ambient prop, vignette, state reading); 13 owns the beat/dialogue text,
59 canon truth, 03 prop construction, 42 interact mechanics, 71 items/
collectibles, 66 flags/state, 41 budgets/import. No duplicate Playbook:
this is the missing writer→modeller handoff layer. Numbers `[Proposal]`
until Briarford capture + device proof; gates NOT RUN.

### 14.1 Extract, don't decorate
- `[Sourced]` Environmental storytelling stages player-space so elements
  read as a meaningful whole: chain of events, characterisation, echo of
  the wider world (Smith & Worch). A vignette = 1 hero prop carrying the
  meaning + 2–3 supporting props confirming it; silhouette/colour read
  before detail, and a supporting prop whose removal changes nothing is
  deleted (§3.2 removal test).
- Writer supplies per beat, before any modelling: **who was here, what
  changed, what remains, what should the player infer?** Modeller turns
  it into anchor (normal life) → contradiction (the beat) → consequence
  (§13.1 tableau). No beat, no hero prop; missing canon = clarification
  gate, never invent (39 §18).
- Each hero gets **one job**: evidence (what happened), memory (who/what
  was lost), or characterisation (what this person values/fears). Vague
  all-three = sharpen or demote to supporting.
- Briarford test: entering the vignette, player can say without dialogue
  "someone lived/worked here, this specific thing changed, it mattered
  because…". Essential Ch1 beats never use Souls-style obscurity —
  ambiguity is for optional history only `[Proposal]`.

### 14.2 Three tiers, tiered spend
- **Hero:** unique, inspectable, story-bearing; max 1 per vignette/screen
  focus. Only tier that earns bespoke modelling.
- **Supporting:** 2–3 props confirming owner/event/consequence; kit
  re-skin/material variant of an existing registry model first.
- **Ambient/dressing:** reusable repeats (MultiMesh, §13.3) establishing
  work/faith/poverty/season/routine; must not imitate hero silhouettes
  or reserved colours. Variation via material/tint/rotation/cluster/
  decal before any new mesh (21 §19, 12 layers L6–L8).
- Colour law is narrative law `[Canon]`: white crystal sanctuary/Elyra
  only, purple corruption only (never pretty ambient, never Briarford
  plaza), red danger, navy church/route. Ambient West props: wood,
  stone, cloth, food, muted local colours.

### 14.3 State variants carry before/after
- Same recognisable prop, large readable change: shuttered→reopened
  stall, intact→torn→repaired navy banner, dry→filled communal bowl.
  Change silhouette, occupancy, light, or colour block — texture
  scratches alone don't read at 12 m ortho [superseded → ortho ~9 m].
- One base mesh + swappable sub-mesh/material/decal set per state
  (`intact/damaged/restored`), identical pivot/footprint/collision
  unless gameplay changes; **restored ≠ intact** (repair marks, new
  material) so progress reads. Trigger/save flag owned by 66; town
  tiers by 79. Separate mesh per state only if silhouette changes.
- No gear loot `[Canon]`: borrow Dark Souls' description, not the loot.
  Hero inspect = 1–2 sentence memory/lore note (≤3 lines UI), prop stays
  in world as evidence; text deepens a readable prop, never rescues an
  unreadable one, never carries mandatory plot alone.

### 14.4 Function decision (static / interactable / collectible)
- **Interactable:** player action changes state/quest, or inspect
  reveals unique canon → prompt, radius, save flag (42).
- **Collectible:** removed to inventory/codex, countable, respawn rule
  explicit (71/80) — otherwise not collectible.
- **Static:** everything else; no prompt/script beyond collision/culling.
  If it looks usable it must respond or be visually de-emphasised.

### 14.5 Brief = registry row (writer→modeller contract)
One-page brief before Blender; registry row is the brief. Fields: `id`
(immutable, e.g. `prop_briarford_well_01`) · `story_beat/canon_refs` ·
`chapter/region/faction/era` · `tier: hero|kit|dressing` ·
`reuse_of/variant_of` + duplicate-search result · `function` ·
`states[]` + trigger/save flag · `dimensions_m/pivot/footprint` ·
`silhouette_read_at_12m` · `materials/palette/forbidden_motifs` ·
`tri_budget/texture_px/material_count` · `collision/nav_blocking` ·
`inspect: title_key/body_key/codex_id or none` · `audio/vfx hooks` ·
`source_blend/glb/tscn paths` · `status: candidate|owner_approved|
rejected` · `maker_check` · `owner_verdict`. Lowercase snake_case
filenames (Android case-sensitivity); no `_v02` suffixes on runtime
assets (breaks scene refs — version in registry/git only); GLB wrapped
in reusable `.tscn` with collision/interaction.
- Continuity check (maker, pre-verdict): could this exist here, then,
  made by them, in this state? Damage/restoration matches beat order?
  Inspect text contradicts canon or reveals early (59/13 §10A one-trace
  cap)? Motif reserved for another faction/character?
- Maker check (scriptable): id/name/hash unique, no near-duplicate
  without `variant_of`, scale/pivot/axis, budgets, UVs, collision if
  blocking, states share pivot, text keys exist, canon fields filled,
  12 m ortho [superseded → ortho ~9 m] in-scene screenshot for Neonyne look verdict. No art-QC
  gate `[Canon ruling]`: maker check + owner verdict; candidate until
  then. Reject per-prop 2K PBR and authored LOD chains at fixed ortho
  unless profiling proves need (41/52).

### 14.6 Gates SP1–SP5 — NOT RUN
SP1 beat-extraction audit (every hero has beat + one job) · SP2 tier/
spend audit (bespoke only heroes, registry reuse) · SP3 mobile read
(black-silhouette + greyscale + 3-second inference at gameplay size) ·
SP4 state-variant read (before/after legible, restored≠intact, flag
wired) · SP5 continuity/inspect check (canon, reveal timing, colour
law). No story-prop pass has run in-engine yet.

### 14.7 Sources (added)
- Smith & Worch, What Happened Here: https://www.worch.com/files/gdc/What_Happened_Here_Web.txt
- Vignette hero/supporting + removal: https://appscale.blog/en/blog/environmental-storytelling-layout-props-decals-level-design-2026
- Gone Home object tiers: https://datafield.dev/video-game-design/part-04/chapter-18/case-study-02.html
- Dark Souls item/placement lore: https://www.gamedeveloper.com/design/narrative-design-in-dark-souls
- Silhouette-first mobile: https://www.quaternionstudios.com/blog/silhouette-first
- Asset brief/pipeline: https://gessura.com/freelance-3d-pipeline/ · https://gessura.com/asset-library-on-a-budget/
- Godot import/visibility: https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html · https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
