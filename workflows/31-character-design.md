# 31 — Character Design: Silhouette, Shape Language, Cast Family, Mobile Iso Read

> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**,
> pixel-texture style locked for now, **mobile-only Android (no desktop)**,
> Blazium **0.9.149** / Godot + GDScript, Blender models. Elyra: white bob,
> red eyes, gold halo/ear units, purple scarf/lining, black armour
> dress/cloak, mechanical gloves/boots, white crystal shards separate.
> Briarford / West is Chapter 1. Canon + master directive win on conflict.
> Publish / spend / identity / device / listening gates need Neonyne's go.
> There is **no separate art-QC gate**: the maker runs the checks in this
> file and Neonyne gives the look verdict. Character *identity* (who a
> named character is, Elyra's locked look) is Neonyne's gate, not an
> agent invention.
> Companion files: `30-art-direction-bible.md` (pillars, colour law),
> `32-environment-storytelling.md` (props/places), plus existing Blender
> character, rig/animation and combat playbooks in this folder.

> **Labels:** `[sourced]` = documented/measured externally, cited in §13.
> `[Eclipsia proposal]` = our starting choice, prove it in a real Blazium
> capture at gameplay zoom on a phone-sized frame. `[canon]` = locked by
> Neonyne/canon/master directive as briefed. `[gate]` = PASS / FAIL /
> NOT RUN / BLOCKED checkpoint. Unlabelled numbers are mistakes.

---

## 1. Purpose

A character in Eclipsia must do four jobs at once, at isometric distance,
on a phone, in motion, often in a crowd or a fight:

1. **Be recognised** — who is this, in under a second, from shape alone.
2. **Promise a role** — ally, civilian, threat, boss, healer, guard —
   before any nameplate or dialogue.
3. **Belong to the family** — same proportions system, same texture/
   material language, same world as Elyra and Briarford (file 30, P2).
4. **Never steal Elyra's identity** — her white/purple/red/black/gold
   combination and shard silhouette are hers alone (§6).

This file is the method for achieving all four, in the order that works:
silhouette first, colour blocking second, detail last. That order is the
discipline: a gorgeous face on a same-shaped body loses; a crude shape
that reads at thumbnail size wins `[sourced]` (§13.3). Detail added
before silhouette and colour pass is detail that will be deleted.

Out of scope here: rigging/animation technique, combat numbers, dialogue
writing, monetization, localization, accessibility, marketing. Animation
*readability* (poses, telegraphs) is in scope because it is design;
animation production is in the rig/animation playbooks.

---

## 2. Principles

### 2.1 Silhouette is gameplay

If a character can be identified from outline alone, the design works at
any size and distance; hats, hair, ears and tails do most of this work
`[sourced]` (§13.1). In games especially, silhouette is gameplay:
players must tell who is attacking from a few pixels of outline
`[sourced]` (§13.1). The black-shape test: fill the design solid black,
remove interior lines, line it up against the rest of the cast (distinct
alone may blur beside similar characters), find the one or two shapes
that identify them, push those shapes outward, and test again in a
typical action pose — characters spend most of their time moving, not
in neutral pose `[sourced]` (§13.1).

Eclipsia additions `[Eclipsia proposal]`:

- Test silhouette from the **isometric camera**, not front view. A design
  that reads front-on but collapses from above-behind (the actual game
  view) fails. Head, shoulders, hair mass, cloak/scarf shape and weapon/
  shard arrangement carry the iso read.
- Test silhouette **in a crowd**: Elyra + 6 NPCs + 3 enemies in one
  capture. The player character must be findable instantly; a reserved
  colour/silhouette for the player is the standard crowd solution
  `[sourced]` (§13.4) — Elyra's reservation is white hair + shards +
  purple scarf (§6).
- Asymmetry helps orientation: a weapon, satchel, scarf tail or pauldron
  on one side makes left/right facing readable `[sourced]` (§13.4).
  Negative space (gaps between arm/torso, between legs, under a raised
  weapon) stops the figure becoming a solid blob `[sourced]` (§13.4).

### 2.2 Shape language

Simple shapes carry emotional meaning, and a character built mostly from
one shape sends one clear message `[sourced]` (§13.1):

| Shape | Reads as | Eclipsia use `[Eclipsia proposal]` |
|---|---|---|
| Circle / curve | Friendly, soft, young, safe | Villagers, children, healers, sanctuary keepers; rounded hats, soft shoulders, curved hems |
| Square / rectangle | Stable, strong, dependable, stubborn | Guards, smiths, elders, protectors; broad shoulders, boxy armour, flat-topped headwear |
| Triangle / point | Dynamic, sharp, aggressive, dangerous | Enemies, corrupted, rivals, bosses; pointed hoods/helms, angular limbs, shard-like spikes (but see §6: white shards are Elyra's) |

Most good designs mix shapes, one dominant and one as accent
`[sourced]` (§13.1). Elyra is the worked example: triangle accents
(shards, cloak points, armour edges) over a mostly vertical, narrow
silhouette, softened by the round bob and scarf curve — dangerous and
strange, but not a monster. A corrupted enemy inverts the ratio:
triangle dominant, no softening curve, posture wrong. Record each
character's dominant + accent shape on their sheet (§9); two adjacent
cast members must not share dominant shape *and* palette slot
`[sourced]` (§13.3).

### 2.3 The three reads

Characters must communicate at three levels of visual distance
`[sourced]` (§13.2):

1. **Read 1 — Silhouette (thumbnail):** solid black at tiny size; who is
   this, what is the stance, could it be confused with another character?
2. **Read 2 — Colour blocking (squint/blur):** only large colour areas
   survive; main colour, secondary, accent in the right places.
3. **Read 3 — Detail (full resolution):** face, trim, texture, story
   details reward close looking (dialogue framing, character screen).

Rule: if removing a detail does not hurt Reads 1 and 2, question whether
it is needed `[sourced]` (§13.2). Design at gameplay camera distance
first; create any icon/portrait version by simplifying, not by scaling
`[sourced]` (§13.2). For Eclipsia, Read 1 and 2 are judged at iso
gameplay zoom on a phone frame; Read 3 is judged in dialogue/close
framing *if* such framing exists (open decision, file 30 §13).

### 2.4 Colour hierarchy

One main colour (~60%), one secondary (~30%), one accent (~10%), with
the accent where the player should look: face, weapon, weak point
`[sourced]` (§13.5). Two or three colours plus an accent is the
character-design form of the same rule `[sourced]` (§13.1). Value
grouping matters as much as hue: in greyscale, light and dark should
gather into large groups, with face and signature piece holding the
highest contrast; equal contrast everywhere means nothing stands out
`[sourced]` (§13.5).

Eclipsia constraint: colour hierarchy operates *inside* the colour law
(file 30 §4.1). A character's main colour may not be saturated purple,
saturated red or bright white unless canon assigns it (Elyra, corruption,
heraldry). Accent colour is therefore a scarce resource: spending red on
a villager's dress spends the danger vocabulary.

### 2.5 Exaggeration with a budget

Push the traits that matter `[sourced]` (§13.1): the hat brim wider, the
hair mass bigger, the weapon longer, the posture more open. But
exaggeration is budgeted per character — one or two pushed traits, the
rest quiet — because detail grouped around the focal point (usually the
face) with quiet areas elsewhere is what makes a design readable in
under a second `[sourced]` (§13.1). Over-design — adding detail until
the character becomes visual noise, failing silhouette and muddying at
distance — is the named anti-pattern `[sourced]` (§13.2).

### 2.6 Role tell: the look promises the verb

Before any look, write what the character *does* in one sentence; look
serves verb, not the reverse, and if two characters share a verb one is
redundant or must be differentiated `[sourced]` (§13.3). Attacker looks
sharp, defender looks solid, support looks soft `[sourced]` (§13.3).
One carried motif/prop does the work of a paragraph of lore; resist the
second motif — detail is not identity, a *distinct* detail is
`[sourced]` (§13.3). Posture and gait read before the model does
`[sourced]` (§13.3): a healer's unhurried walk and a guard's planted
stance are design deliverables, handed to animation as intent.

---

## 3. Step workflow (per character)

Work in this order. Do not start Blender modelling before step 4 passes
on paper/blockout; modelling is where unmade decisions become expensive.

1. **Brief (one paragraph).** Name/role, verb (§2.6), faction/place,
   story function, where first met, gameplay function (talk / fight /
   flee / heal / guard), relationship to Elyra. Identity questions for
   named cast go to Neonyne; small details are delegated within dark
   fantasy and recorded.
2. **Assign shape + palette slot.** Dominant/accent shape (§2.2), main/
   secondary/accent colours inside colour law (§2.4), one motif prop.
   Check against cast matrix (§7.3): no collision with adjacent cast.
3. **Silhouette thumbnails.** At least three genuinely different
   silhouettes `[Eclipsia proposal]`, black fill, iso-ish angle, neutral
   + one action pose. Variants that differ only in trim/colour are one
   variant. Pick by Read 1 test against the cast line-up, not by
   prettiness.
4. **Colour block.** Flat main/secondary/accent on the chosen silhouette.
   Squint/blur test (Read 2), greyscale value-grouping test (§2.4),
   colour-law sample. Fix value before hue.
5. **Production sheet.** Complete §9 sheet: front/side/back, iso view,
   proportions, palette swatches, costume layers, motif, do/don't.
   Named-cast sheets go to Neonyne for look/identity verdict before
   modelling investment `[canon gate]`.
6. **Blockout model.** Primitives/broad forms in Blender at correct
   scale vs Elyra; silhouette, proportions and costume masses only.
   Capture in Blazium at gameplay zoom beside Elyra + cast. Black-fill
   and greyscale variants. Fix shape here, where it is cheap.
7. **Model + texture.** Topology for motion (edge loops at bend points),
   pixel texture within family ramp and texel tier (file 30 §9.2),
   shared material family. Spend triangles on outline and joints first.
8. **Pose/animation read.** Idle, walk, signature action, hit/death if
   enemy. Silhouette test again in motion; telegraph test if enemy (§8).
9. **Crowd/scene capture.** Character in Briarford (or home scene) with
   cast, enemies, props, default lighting state, phone frame. Five-second
   test (file 30 §10.3).
10. **Record.** Sheet updated to as-built, rulings/exceptions logged,
    cast matrix updated. Maker checklist (§10) signed with evidence.

Skipping steps 3–4 to "just model it" is the most common cause of the
same-shaped cast with different hats `[sourced]` (§13.3).

---

## 4. Proportions and construction

### 4.1 Head-count system

Artists measure figure height in head heights: a real adult is about
7–7.5 heads, stylised game characters often 4–6, with larger heads,
hands and feet because those carry expression and stay readable at
distance `[sourced]` (§13.6). Eclipsia proposal, to be proven in the
cast line-up capture:

| Class | Proposal heads | Notes |
|---|---|---|
| Elyra | ~5.5–6 | Heroic but not chibi; bob + halo enlarge head read |
| Named adults | 5–6 | Variation by character within the band |
| Villagers / crowd NPCs | 4.5–5.5 | Slightly softer/rounder family read |
| Children | 3.5–4.5 | Circle-dominant (§2.2) |
| Enemies (humanoid) | 5–7, distorted | Wrongness via proportion: too-long arms, hunched, asymmetric |
| Bosses | Scale + proportion both | §8.3; size alone is not a design |

These numbers are proposals, not sourced facts about Eclipsia. The lock,
once Neonyne's verdict lands on the line-up, is the *band per class*;
individual characters vary inside it. A character outside their band is
either a named exception or a mistake.

### 4.2 Iso-specific enlargement

Isometric/top-down: character small, seen from above — enlarge head,
shoulders and weapon, reduce detail `[sourced]` (§13.5). Mobile small
screen: silhouette and colour are everything `[sourced]` (§13.5).
Practical consequences `[Eclipsia proposal]`:

- Hair/headwear mass is a primary identifier; design it from above.
  Elyra's white bob is a white cap in iso view — the single fastest
  "that's Elyra" signal. NPC hair colours must not approach that white.
- Shoulders/cloak/scarf define the top-view footprint; a character whose
  identity lives only in trousers/boots has no iso identity.
- Weapons/tools are oversized relative to realism and held away from
  the body silhouette where role requires it (guard's spear vertical,
  smith's hammer at rest angle).
- Faces: at gameplay zoom, face detail is Read 3 only. Eyes are value/
  colour accents (Elyra's red), not modelled features. Do not spend
  triangle/texture budget on noses nobody will see; spend it on hair,
  shoulders, costume masses, hands/gloves, boots.
- Hands and feet enlarged within the family band (§4.1): mechanical
  gloves/boots on Elyra must read as distinct dark masses with gold/
  steel separation from cloak and ground.

### 4.3 Construction rules (Blender)

- Block from primitives, silhouette first, broad geometry for equipment
  that changes the outline (helmet brim, shoulder plates, backpack,
  oversized weapon) `[sourced]` (§13.7).
- Topology for motion: edge loops where the character bends —
  shoulders, elbows, wrists, hips, knees, ankles — clean quads through
  deformation zones; triangles/poles in high-bend areas cause pinching
  and ugly shading `[sourced]` (§13.7).
- Model in a consistent pose (A-pose proposal `[Eclipsia proposal]`,
  elbows/knees slightly bent so bend direction is unambiguous
  `[sourced]` (§13.6)), origin between feet, scale locked to Elyra
  anchor (file 30 §7).
- Separate pieces where they help: hair, scarf, cloak, halo, shards,
  motif prop as distinct meshes/objects with clear ownership, so
  animation, variants and removal (hood down, scarf physics, shard
  forms) do not require remodels `[Eclipsia proposal]`.
- Triangle/texture budgets: sourced mobile guidance ranges widely —
  roughly 3,000–10,000 triangles per character with textures up to
  1024×1024 in one guide `[sourced]` (§13.7); tiered tables in another
  put crowd NPCs far lower and heroes higher `[sourced]` (§13.8).
  Eclipsia budgets are set in the performance playbook and proven on
  device; this file's rule is *spend order*: outline → joints → face/
  detail, and detail proportional to screen size `[sourced]` (§13.6, §13.8).

### 4.4 Costume construction

- Costume is silhouette: cloak, dress skirt, apron, armour plates,
  hood, hat, scarf are modelled masses, not texture painting on a
  naked body form. Texture-only costume vanishes in black fill and
  therefore does not exist at Read 1.
- Layers read by value steps: each costume layer differs from the layer
  beneath by a clear value or hue step, so iso top view separates
  hair / scarf / cloak / dress / gloves as stacked shapes
  `[Eclipsia proposal]`.
- Fasteners, trim, embroidery, patches: Read 3 detail, budgeted (§2.5),
  placed at focal areas (chest, hem, cuff), never uniform noise.
- Wear level per file 30 §5.3 stated on the sheet: Briarford villagers
  wear level 1 (patched, mended, practical); corruption-touched wear
  level 3 with purple discipline; sanctuary/crystal pristine.

---

## 5. Readability at iso mobile zoom — the test battery

Run all of these; record PASS/FAIL/NOT RUN per character (§10).

1. **Black-fill iso test.** Solid black, gameplay zoom, neutral + action
   pose. Named correctly by a viewer who knows the cast? Distinct from
   neighbours in line-up?
2. **Thumbnail test.** Capture shrunk to phone width; character still
   identifiable by shape + colour block (Reads 1–2).
3. **Squint/blur test.** Blurred capture: main/secondary/accent still in
   the right places; accent still at face/weapon/signature.
4. **Greyscale test.** Value groups hold; face/signature highest
   contrast; character separates from ground and from Elyra.
5. **Three-background test.** Character against bright plaza stone, dark
   interior, and busy market/vegetation. Separation in all three
   (Elyra's black cloak is the hardest case — §6).
6. **Crowd test.** In a populated scene, find Elyra, find the quest/
   named NPC, find the enemy — five seconds, phone frame.
7. **Motion test.** Walk/combat capture or clip: silhouette holds in
   motion, limbs separate from torso, weapon/shards do not merge into
   a blob, telegraphs read (§8).
8. **Parade/line-up test.** Whole cast side by side at gameplay zoom:
   no two adjacent members share shape + palette; family resemblance
   obvious; Elyra unmistakable `[sourced form]` (§13.2, §13.3).

A character that passes in Blender close-up and fails tests 1–6 is not
"nearly done"; it is designed for the wrong camera.

---

## 6. Elyra — locked identity and protection rules `[canon]`

Locked elements: short white bob, red eyes, thin gold halo + gold ear
units, purple scarf/lining, black armour dress + tattered black cloak
(hood off/down), mechanical gloves/boots, white crystal shards as a
separate layer/system (assembling into weapon forms), no blue outfit.

Design consequences:

- **Iso signature stack** `[Eclipsia proposal]`: white bob cap (top) →
  gold halo ring above/around head → purple scarf band at neck/shoulders
  → black cloak/dress mass → dark mech gloves/boots with steel/gold
  separation → white shards orbiting/assembled. Each layer must separate
  by value from its neighbours in greyscale; the purple scarf is the
  colour bridge between white hair and black cloak and must not darken
  into the cloak or brighten into corruption neon.
- **Black-on-dark problem:** cloak/dress are near-black; interiors,
  night and shadow are dark. Separation tools, in order: value lift on
  cloak lit planes (never pure black albedo), purple lining/scarf edge,
  gold trim points, white hair/shards, rim/edge treatment if file 30
  §3.3 chooses it, contact shadow grounding. Test 5 (§5) is Elyra's
  gate; failure there blocks scene approval, not just character approval.
- **Shards are separate:** modelled/animated as their own system, white
  crystal material (file 30 §5.1), never merged into cloak silhouette,
  never recoloured. In black-fill tests, shards are assessed both
  present (combat read) and absent (Elyra must still read as Elyra
  without them — dialogue/village read).
- **Protection rules:** no other character may combine white hair +
  purple scarf/cloth + red eyes; no NPC/enemy uses white crystal shards;
  saturated purple clothing is corruption or Elyra, nobody else; gold
  halo/ear-unit shapes are Elyra/divine vocabulary. An enemy may *mock*
  one element (a corrupted white mask, a stolen purple cloth) only as a
  named story exception approved by Neonyne — identity gate `[canon]`.
- **Variants** (damage state, hood, later-chapter changes) are identity
  decisions: proposed with sheets/captures, decided by Neonyne, recorded
  here. Agents do not drift Elyra by increments.

---

## 7. Cast family consistency

### 7.1 One family, many people

Consistency is a hard rule: same proportion bands (§4.1), same texture
ramp discipline, same material families, same value-grouping logic,
same detail budget. Within that, individuals differ by silhouette,
shape language, palette slot, motif, posture. The failure modes are
mirror images: everyone identical except hats, or everyone from a
different game. Family resemblance should be visible in the parade test
(§5.8) at the same moment individual identity is.

Faction/role visual language helps players learn fast: consistent codes
— silhouette traits shared by a faction (all guards helmeted, all
healers soft/round), class colour coding, threat encoded by size
`[sourced]` (§13.4). Eclipsia factions `[Eclipsia proposal]`:

| Group | Silhouette trait | Palette slot | Shape |
|---|---|---|---|
| Briarford villagers | Aprons, hats, tools, soft hems | Earth browns/greens, ordinary cloth | Circle/square mix |
| West guard / militia | Helmet, spear/shield verticals, navy heraldic cloth | Navy + steel + small red cross only on heraldry | Square |
| Healers / sanctuary keepers | Soft layers, satchel/bowl motif, uncovered heads | Warm undyed cloth, gold tiny accent (not white masses) | Circle |
| Church / scouts | Structured cloak, staff/banner motif | Deep grey + navy accents, restrained | Square/triangle |
| Corrupted enemies | Asymmetry, points, wrong posture, torn layers | Dark masses + saturated purple corruption | Triangle |
| Beasts/monsters | Non-humanoid massing, clear weak-point accent | Regional hide + red danger accent only where telegraphing | Triangle/circle by role |

Palette slots are proposals inside colour law; heraldic navy/red-cross
use follows file 30 §4.1 exactly (small cross, navy field, consistent
proportions — every banner/guard tabard the same heraldry).

### 7.2 NPC tiers

- **Named cast:** unique silhouette, unique palette slot, motif, sheet
  (§9), Neonyne verdict. No palette-swap twins.
- **Functional NPCs** (shopkeeper, smith, innkeeper): role silhouette +
  motif tool, shared family body, individual head/hair/apron variation.
- **Crowd villagers:** modular kit — body variants × head/hair variants ×
  ordinary-cloth palette variants × hat/apron variants — assembled so no
  two adjacent villagers are identical and none approaches Elyra's
  signature. Kit pieces obey family invariants (file 30 §9.1); variation
  is combinatorial, not per-villager invention.
- **Children/elders:** proportion band + posture (stoop, cane motif)
  carry age; do not shrink an adult model and call it a child.

### 7.3 Cast matrix

Maintain one table for the whole cast: name, verb, dominant/accent
shape, main/secondary/accent colours, motif, height band, faction.
Before designing a new character, check the matrix for collisions
(shape + palette, motif duplicates, verb duplicates). The matrix is the
parade test in text form; if the matrix shows a collision, the capture
will too. Update the matrix in the same change as the character.

### 7.4 NPC identity card — want / verb / motif / voice `[Eclipsia proposal]`

§7.2 tiers decide production spend; the identity card decides whether the spend reads as a
person. Character-bible practice separates public want, hidden need, fear, relationships, voice
samples and gameplay function so an ensemble does not sound like one writer; Stardew encodes
cheap identity axes (age, manners, social anxiety, relationships) in data to drive dialogue
variants; Hades makes gods identifiable from one line via verbal tic — copy the tic, not the
22,000-line volume `[sourced]` (§13.13). One line per named/functional NPC, **no card = no
production**:

`Want (visible today) | Verb (what they repeatedly DO) | Motif (prop/colour/shape) | Voice (sentence length + tic + forbidden phrase) | Wound/Lie (arc tier only)`

- **Verb must be animatable at iso zoom** (sweeping, mending, counting sacks, watching the
  gate) — it is what file 47 schedules and what the player actually sees. A want with no verb
  is a quest flag wearing a person.
- **Motif must survive in silhouette**, not only in portrait/dialogue (portraits are
  decision-blocked, file 67): chalk-white hands + ledger, basket on hip, staff diagonal.
- **Ambient (T3) NPCs get verb + motif only.** No fake backstory; invented depth nobody can
  reach is authoring spend with zero player return.
- Card lives in the registry (§7.8); writers, art and quest scripts read the same card.

### 7.5 Modular kit math — clones are a salient-tuple problem `[Eclipsia proposal]`

Raw combination counts are meaningless (a modular townsfolk pack advertises 4,680 combos from
6 skin tones × 30 hairstyles × 26 outfits `[sourced]` §13.14); players clone-detect on the
**salient tuple: body base + head/hair shape + torso colour-block**. Genshin's criticised ~5
recycled NPC bodies show body count, not outfit count, is the bottleneck `[sourced]` (§13.14).
Briarford kit proposal (counts align with file 47 tiers, 24–44 townsfolk + Nia):

- **5 body bases** (child, slim teen, average adult, broad adult, stooped elder — 3 rigs +
  posture/scale variants; height variance ±10–15% `[sourced]` §13.14) × ~12 hair/head shapes ×
  ~8 hair colours × 6 skin tones (file 30 §4.6 ramps) × ~10 torsos × ~6 leg/skirt shapes × ~8
  headwear/accessories. Unique meshes ≈ kit parts (~45), not 44 characters.
- **No duplicate salient tuple in the village; no shared torso+hair within one screen/zone**
  (adjacency check, re-roll on conflict). Two identical villagers across the map is fine; twins
  at one stall is the screenshot players post.
- **Named NPCs reserve one exclusive motif item/colour**; the ambient kit may not roll it.
  Role lanes lock one slot (smith = apron + hammer, guard = helm + spear); other slots free;
  exclusion rules prevent lane bleed (no guard helm on the baker) `[sourced]` (§13.14).
- If budget cuts: cut ambient count before named motif/voice. A smaller remembered village
  beats 44 clones.

### 7.6 Diversity inside one style family `[Eclipsia proposal]`

Quota the **cast matrix** (§7.3), not individuals — gaps and stereotypes are visible only in
aggregate, on a contact sheet sorted by body/skin/age:

- Age roughly 15% child / 20% elder / 65% adult; broad/slim/short/tall spread across genders
  and roles (never broad = smith only, slim = healer only).
- Skin tones distributed across every role lane and household; related NPCs share tone/hair
  logic (families look related). Hair **texture** (straight/wavy/curly/coily/braided/shaved/
  bald) is a separate axis from hair colour.
- Clothing varies by wealth/wear (patch, fade, repair) inside the palette law (file 30 §4.6),
  not hue alone. Species concentrations are never exclusive (canon) — Briarford is mostly
  human, not only human, and artificial beings are free people with ordinary variation, not a
  uniform robot look.
- Unity is in the rendering: same outline weight, proportion system, palette value range,
  material families for everyone. Diversity in parameters, unity in rendering — that is the
  family rule (§7.1) stated as a production method.

### 7.7 Role readability gate at phone iso zoom `[Eclipsia proposal]`

At Briarford zoom the character is small and seen from above: enlarge head/shoulders/prop, cut
detail, let silhouette and colour carry identity, test solid-black and greyscale at game
camera `[sourced]` (§13.15). CrossCode's NPCs — even shopkeepers — are recognisable by
appearance/dialect so players track who sells what `[sourced]` (§13.15); that tracking is the
functional point, not charm. Gate, at real zoom on phone width (`NOT RUN` until populated
Briarford capture exists):

1. Black-silhouette role guess (smith/healer/guard/keeper distinguishable).
2. Greyscale value separation from ground/plaza (file 30 §4.2).
3. One-second "which one is the smith?" among 8 townsfolk.

Identity budget goes top-down: headwear/hair mass > shoulder/prop breaking the outline > torso
colour-block > legs. Props must exit the body outline (spear vertical, basket on hip, staff
diagonal). Face detail is close-framing spend only (§12 open decision) — do not spend the
budget where the camera cannot see it.

### 7.8 NPC registry and naming `[Eclipsia proposal]`

One registry is the single source writers/art/quests read (file 56 owns data design; this file
owns the fields that make an NPC a person):

`immutable ID (npc_briarford_###) | display name | tier (47) | lane | household | salient tuple | motif reservation | want/verb/voice card | relationship links | quest IDs | memory flags (§7.9) | first/last chapter`

- Display name is mutable, ID is not — renaming never breaks saves or quests.
- Distinct initial sounds within a village (no Maren/Marin/Mira cluster); 1–3 syllables for
  ambient; family name or epithet only for named ("X the Miller" is a readability aid).
  Name must be shoutable across a plaza in-world.
- Registry update is part of the same change as the character (§7.3 matrix rule, extended).

### 7.9 Relationships and memory — bits, not hearts `[Eclipsia proposal]`

Stardew's one integer per villager (250 pts/heart) is cheap and legible but grindy; Yakuza
builds attachment through repeated brief encounters and callbacks, not one big scene
`[sourced]` (§13.16). Eclipsia has no romance/meter canon, so:

- **Three memory bits per named NPC:** met / helped-or-harmed / witnessed-event — plus one
  household gossip hop (kin gets a variant line). Ambient NPCs remember nothing individually;
  village-state flags (mill open, danger passed) swap their bark pool (file 47 §11).
- Memory must change behaviour, price, access or route — not only a greeting — or players
  learn it is cosmetic and stop reading NPCs as people.
- Repeated brief encounters over one long scene for attachment (Second Bowl table is the
  Chapter 1 engine for this, file 13 §4.8).

### 7.10 Quest-giver signalling without "!" flood `[Eclipsia proposal]`

Yakuza: Like a Dragon uses grey bubbles for new substories, blue for continuation —
discoverable without exclamation spam; CrossCode signals talkable NPCs by proximity icon and
overheard conversation, some interruptible into real dialogue `[sourced]` (§13.17). Three
layers, **max 2 active signals in Briarford at once** (aligns with file 13 discovery budget):

1. **Diegetic:** distress verb/pose, arguing pair, broken cart, a queue where none belongs.
2. **Overheard bark** naming the problem as Elyra passes (file 47 §7.2 arbitration).
3. **Only then** a small grey bubble + journal entry; map pin after acceptance (file 46).

A notice board aggregates optional work in one place instead of marking every head. Main-quest
NPCs get motif colour + staging (file 55), never a bigger "!". If everything is marked,
nothing is discovered — and discovery is the side-quest product (file 13 §4.8).

### 7.11 Production budgets by tier `[Eclipsia proposal — reconcile with 13/47 before locking]`

| Tier (47) | Count | Unique spend | Dialogue proposal |
|---|---|---|---|
| T1 Named | 6–10 | exclusive motif + signature anim (+ portrait only if 67 adopted) | talk tree + state variants |
| T2 Role | 8–14 | lane kit + reserved colour | 1–3 talk lines + barks |
| T3 Ambient | 10–20 pooled | kit roll only, shared verb anims | bark/single line, some silent |

Counts are file 47's; this table adds only the visual-spend column. Dialogue word budgets are
file 13's to lock — do not quote line counts from here as canon.

---

## 8. Enemies and bosses

### 8.1 Enemy differentiation

- Each enemy type: unique silhouette readable by type at mid-range,
  composed by combat role (grunt/tank/skirmisher/artillery/swarm/
  leader/controller) `[sourced]` (§13.9). Recolours/scale-swaps that
  read identically in a crowd — silhouette soup — are prohibited
  `[sourced]` (§13.9). A stronger variant must change silhouette or
  motif, not only hue, and never into reserved-colour confusion.
- Threat encoding: size, shape sharpness, accent placement and posture
  scale with danger `[Eclipsia proposal]`. The player should rank three
  enemies by threat from a still capture; if they cannot, redesign
  before balancing numbers.
- Corruption read: dark mass + saturated purple growth/cracks/emissive,
  asymmetry, torn former-identity (a guard's navy tabard ripped, helmet
  split) so the story "this was a person" reads in silhouette. Purple
  amount scales with corruption tier `[Eclipsia proposal]`; a fully
  purple enemy is a late-game statement, not a Chapter 1 default.
  Corruption never appears in Briarford plaza `[canon]` — enemy
  placement obeys file 32.
- Weak points / interactable parts get the accent colour and highest
  local contrast (§2.4); decoration on enemies stays quiet so telegraphs
  own attention.

### 8.2 Telegraph readability (design side)

- One closed, documented danger vocabulary: every enemy attack maps onto
  existing cue types; telegraph salience grows with damage; no novel
  per-enemy symbol, no cue that occludes the animation it warns about
  `[sourced]` (§13.9).
- Shape grammar for danger zones: lane = directional strike, cone/fan =
  spread, circle = radial, point pulse = delayed burst, trail = moving
  hazard; consistent mapping between shape, timing and consequence is
  what makes failure feel fair `[sourced]` (§13.10).
- Red owns danger (colour law): telegraph fills/edges in the danger red
  family, never purple (corruption ≠ immediate danger zone) and never
  white (crystal/sanctuary). Timing bands per punishment tier are
  combat-design numbers; the design rule here is monotonicity — bigger
  punishment, bigger/longer/multi-channel warning `[sourced]` (§13.9).
- Review telegraphs at real gameplay zoom with minions, VFX overlap,
  environment contrast and UI present; if edges disappear there, it is a
  gameplay bug, not an art tweak `[sourced]` (§13.10).

### 8.3 Bosses

- A boss is a concentrated test of the combat language; narrative meaning
  and mechanical challenge point the same direction, and body shape,
  equipment and movement predict the fight's rules (armoured = slow
  committed attacks, frontal defence) `[sourced]` (§13.11).
- Separate visual layers: primary silhouette identifiable at distance,
  attack indicators (weapon angle, limb position, glowing marks, posture
  change), environmental effects that support mood without hiding the
  threat, damage feedback that shows connect/block/invulnerable
  `[sourced]` (§13.11).
- Choose one or two dominant fears, not every threat at once
  `[sourced]` (§13.11). Boss sheet (§9) states the fears, the silhouette
  promise, phase-change silhouette/colour changes (within colour law),
  and arena contrast plan (boss vs arena ground/walls in greyscale).
- Scale: boss larger than Elyra by a clear factor `[Eclipsia proposal]`,
  but proportion distortion and motif do the identity work; a merely
  enlarged grunt fails the parade test beside its own minions.
- Phase changes must be readable in silhouette or reserved-colour amount
  (more purple corruption, cracked armour revealing red danger core),
  not only in health-bar behaviour.

---

## 9. Production sheet (template)

One sheet per named character / enemy type / boss; crowd kit gets one
sheet per kit. Sheet is complete before modelling (step 5, §3) and
updated to as-built (step 10).

```markdown
# Character sheet — <name>
- Role / verb (one sentence): 
- Faction / place / first met:
- Gameplay function: talk / fight / heal / guard / flee / boss
- Dominant shape / accent shape:
- Height band (heads) + height vs Elyra:
- Silhouette identifiers (1–2 shapes):
- Motif prop (one):
- Palette: main 60 / secondary 30 / accent 10 (swatches + hex)
- Colour-law check: reserved colours used? authority?
- Costume layers (value steps, materials, wear level):
- Hair/headwear (iso top-view read):
- Posture / gait / signature pose:
- Views: front / side / back / iso gameplay / black-fill / greyscale
- Action poses: idle / walk / signature / hit / death (as applicable)
- Telegraphs (enemies): cue type per attack, danger-red use
- Do / Don't (3 pairs, incl. Elyra-protection check):
- Variants / kit pieces:
- Budgets: triangles / texture size / texel tier (from performance playbook)
- Verdict: Neonyne look/identity decision + date
- Maker checks: §5 battery results PASS/FAIL/NOT RUN + capture links
```

A sheet with empty palette hexes, no black-fill view, or no verdict line
for named cast is incomplete, and modelling from it is at the maker's
risk of rework.

---

## 10. Checklists and QC gates

### 10.1 Maker checklist (per character)

- [ ] Brief + verb + shape/palette assignment recorded (§3 steps 1–2); cast matrix checked (§7.3).
- [ ] Three silhouette variants considered; chosen by black-fill cast test (§3 step 3).
- [ ] Colour block passes squint + greyscale + colour-law sample (§3 step 4).
- [ ] Production sheet complete (§9); named cast verdict obtained before modelling.
- [ ] Blockout captured in Blazium beside Elyra at gameplay zoom (§3 step 6).
- [ ] Model: outline/joint spend order, topology for motion, family materials, texel tier.
- [ ] §5 test battery run; results recorded with captures.
- [ ] Crowd/scene capture passes five-second test.
- [ ] Elyra-protection rules checked (§6) for every non-Elyra character.
- [ ] Enemy/boss: role, threat rank, telegraph vocabulary (§8) where applicable.

### 10.2 Gates — PASS / FAIL / NOT RUN / BLOCKED

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| G31-1 Elyra iso read | §5 battery for Elyra incl. three-background | Captures + verdict | `NOT RUN` |
| G31-2 Cast parade | Whole Ch1 cast line-up, no shape+palette collisions | Parade capture + matrix | `NOT RUN` |
| G31-3 Proportion bands | §4.1 bands adopted | Line-up + verdict | `NOT RUN` |
| G31-4 Faction codes | §7.1 traits visible in crowd capture | Crowd capture | `NOT RUN` |
| G31-5 Enemy silhouettes | Each type unique at mid-range, threat-rankable | Enemy line-up capture | `NOT RUN` |
| G31-6 Telegraph vocabulary | Closed cue set, red=danger, monotonic salience | Cue table + combat capture | `NOT RUN` |
| G31-7 Boss layer separation | Silhouette/indicators/FX/feedback distinct | Boss arena capture | `NOT RUN` |
| G31-8 Sheets complete | §9 sheet per named/enemy/boss, as-built | Sheet links | `NOT RUN` |

PASS requires evidence attached. Maker confidence is not evidence, and
internal PASSes are never reported as chapter readiness.

---

## 11. Anti-patterns

1. **Same body, different hats.** Silhouette collision across cast.
   Fix: shape + palette + motif differentiation, parade test.
2. **Detail-first design.** Trim and texture over an unreadable blob.
   Fix: §3 order; detail last, budgeted.
3. **Front-view design for an iso game.** Identity in boots/trousers,
   blank from above. Fix: design hair/shoulders/cloak/weapon top read.
4. **Elyra dilution.** White-haired NPC, purple dress, red-eyed enemy
   "for variety". Fix: §6 protection rules.
5. **Reserved-colour costume.** Red dress villager, purple cloak mage,
   white armour guard. Fix: colour-law sample at colour-block step.
6. **Recolour enemies.** Same silhouette, new hue = new enemy. Fix: §8.1.
7. **Telegraph invention.** Each boss invents symbols/colours. Fix:
   closed vocabulary, red danger, shape grammar (§8.2).
8. **Realistic proportions at phone zoom.** 7.5-head figures, tiny heads,
   invisible faces, merged limbs. Fix: §4.1 bands, §4.2 enlargement.
9. **Texture-only costume.** Painted apron/armour on body form. Fix:
   costume as modelled masses (§4.4).
10. **Symmetric statue.** No asymmetry, no negative space, arms fused to
    torso. Fix: §2.1 asymmetry/negative-space checks in every pose.
11. **Motif pile-up.** Three props, two symbols, four accents. Fix: one
    motif, one accent (§2.5, §2.6).
12. **Sheet-free modelling.** Decisions made in Blender, undocumented,
    unrepeatable. Fix: §9 sheet before modelling, as-built after.

---

## 12. Open decisions

1. **Proportion bands** (§4.1) exact values per class. Decider: cast
   line-up capture + Neonyne verdict.
2. **Dialogue/close framing** existence and distance — sets face detail
   budget and hero texel tier. Decider: UI/dialogue direction.
3. **Elyra separation treatment** on dark backgrounds: value lift vs rim
   vs selective outline (with file 30 §3.3). Decider: three-background
   capture + verdict.
4. **Crowd kit size**: how many body/head/cloth variants Chapter 1 needs
   before repetition shows. Decider: populated Briarford capture.
5. **Faction palette hexes** (§7.1) and heraldry exact proportions.
   Decider: swatch sheet + guard/banner capture.
6. **Corruption tier visuals**: purple amount/asymmetry per tier (§8.1).
   Decider: enemy line-up + story review.
7. **Boss scale factor and phase-change language** (§8.3) for first boss.
   Decider: boss sheet + arena capture.
8. **Child/elder representation** in Briarford (present? proportion/
   posture treatment). Decider: story/cast direction + verdict.

Decided items are written into the relevant section with date/evidence
and removed here. Assumed-by-repetition is drift; surface it.

---

## 13. Sources

### 13.1 Silhouette, shape language, colour, exaggeration, readability
- https://characters.biz/character-design-101

### 13.2 Three-read hierarchy, scale/parade tests, over-design
- https://github.com/chasexu168340-rgb/codex-skills/blob/HEAD/character-design/references/patterns.md

### 13.3 Silhouette/role/voice levers, verb-first, one motif
- https://hayao.dev/docs/codex/world-character-design

### 13.4 Faction codes, reserved player colour, asymmetry, negative space
- https://www.skillopedia.ai/skills/gamedev-2d-art-character-design

### 13.5 Value grouping, 60/30/10 colour, iso/mobile enlargement
- https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/

### 13.6 Proportions in heads, triangle spend order, modelling pose
- https://learn.sharebox.app/3d-modelling/3-1/

### 13.7 Blender character workflow, topology for motion, mobile budgets
- https://www.bevelfish.com/blog/game-character-creation-blender
- https://quickpoly.com/blog/how-to-model-a-low-poly-character-in-blender-from-blockout-to-game-ready

### 13.8 Tiered mobile triangle budgets, detail by screen size
- https://triverse.ai/blog/how-to-create-low-poly-models-for-mobile-games

### 13.9 Enemy roles/silhouettes, telegraph vocabulary and salience
- https://github.com/rondorkerin/gamestack/blob/HEAD/plugins/gamestack/skills/combat-design/CHECKLIST.md

### 13.10 Telegraph shape grammar, audit at gameplay zoom
- https://gamineai.com/blog/enemy-telegraph-shape-language-top-down-boss-fights-fast-visual-consistency-audit-2026

### 13.11 Dark-fantasy boss design, visual layer separation
- https://www.underworld-game.net/boss-design-dark-fantasy-games-fear-mastery.html

### 13.12 Mobile iso readability context (small-screen character scale)
- http://videocue.io/looks/clash-of-clans-cartoony-3d

### 13.13 NPC identity card: character bible, data identity axes, verbal tic
- https://www.numberanalytics.com/blog/ultimate-guide-to-character-bible-in-game-narrative
- https://stardewvalleywiki.com/mediawiki/index.php?title=Modding:NPC_data&oldid=149440
- https://datafield.dev/video-game-design/part-05/chapter-21/case-study-02.html

### 13.14 Modular kit variation, crowd cohesion lanes, recycled-body caution
- https://www.gamedevmarket.net/asset/pixel-art-rpg-characters-modular-townsfolk-npc-creator-farm-villagers-4000-variations
- https://sarahclaritystudios.com/chapter-4-npc-crowds-and-spawn-pools-variety-with-cohesion/
- https://myanimelist.net/blog/Optuna

### 13.15 Iso/mobile NPC role readability; recognisable shopkeepers
- https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/
- https://www.quaternionstudios.com/blog/silhouette-first
- https://rpgamer.com/review/crosscode-review/

### 13.16 Relationship memory: hearts vs repeated encounters/callbacks
- https://teemo.dev/game-design/stardew-valley/systems/friendship-and-npc-interaction/
- https://yakuza789.com/yakuza-substory-npc-emotional-investment-side-characters/

### 13.17 Quest-giver signalling without marker flood
- https://gamefaqs.gamespot.com/ps4/272324-yakuza-like-a-dragon/faqs/78735/substories
- https://www.neoseeker.com/crosscode/Chapter_2:_Rhombus_Square
