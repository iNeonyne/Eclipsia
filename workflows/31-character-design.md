# 31 — Character Design: Silhouette, Shape Language, Cast Family, Mobile Iso Read

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Purpose; 2. Principles; 3. Step workflow (per character); 4. Proportions and construction; 5. Readability at iso mobile zoom — the test battery; 6. Elyra — locked identity and protection rules `[Canon]`; 6A. Elyra damage-state visual system — detailed 2D gameplay + portrait; 7. Cast family consistency; 8. Enemies and bosses; 9. Production sheet (template). Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**,
> pixel-texture style locked for now, **mobile-only Android (no desktop)**,
> Blazium **0.9.149** / Godot + GDScript, Blender models. Elyra: white bob,
> red eyes, gold halo/ear units, purple scarf/lining, black armour
> dress/cloak, skin hands at full health (robotic parts show when damaged, §6A), white crystal shards separate.
> Briarford / West is Chapter 1. Canon + master directive win on conflict.
> Publish / spend / identity / device / listening gates need Neonyne's go.
> There is **no separate art-QC gate**: the maker runs the checks in this
> file and Neonyne gives the look verdict. Character *identity* (who a
> named character is, Elyra's locked look) is Neonyne's gate, not an
> agent invention.
> Companion files: `30-art-direction-bible.md` (pillars, colour law),
> `32-environment-storytelling.md` (props/places), plus existing Blender
> character, rig/animation and combat playbooks in this folder.

> **Labels:** `[Sourced]` = documented/measured externally, cited in §13.
> `[Proposal]` = our starting choice, prove it in a real Blazium
> capture at gameplay zoom on a phone-sized frame. `[Canon]` = locked by
> Neonyne/canon/master directive as briefed. `[gate]` = PASS / FAIL /
> NOT RUN / BLOCKED checkpoint. Unlabelled numbers are mistakes.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns cast identity/proportions; cast-vs-town detail, selout and H-scale cohesion are 04 EF2/EF5/EF6, and the 256×384 Elyra cell supersedes the 128×160 [superseded → 256×384] hero proposal.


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
that reads at thumbnail size wins `[Sourced]` (§13.3). Detail added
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
`[Sourced]` (§13.1). In games especially, silhouette is gameplay:
players must tell who is attacking from a few pixels of outline
`[Sourced]` (§13.1). The black-shape test: fill the design solid black,
remove interior lines, line it up against the rest of the cast (distinct
alone may blur beside similar characters), find the one or two shapes
that identify them, push those shapes outward, and test again in a
typical action pose — characters spend most of their time moving, not
in neutral pose `[Sourced]` (§13.1).

Eclipsia additions `[Proposal]`:

- Test silhouette from the **isometric camera**, not front view. A design
  that reads front-on but collapses from above-behind (the actual game
  view) fails. Head, shoulders, hair mass, cloak/scarf shape and weapon/
  shard arrangement carry the iso read.
- Test silhouette **in a crowd**: Elyra + 6 NPCs + 3 enemies in one
  capture. The player character must be findable instantly; a reserved
  colour/silhouette for the player is the standard crowd solution
  `[Sourced]` (§13.4) — Elyra's reservation is white hair + shards +
  purple scarf (§6).
- Asymmetry helps orientation: a weapon, satchel, scarf tail or pauldron
  on one side makes left/right facing readable `[Sourced]` (§13.4).
  Negative space (gaps between arm/torso, between legs, under a raised
  weapon) stops the figure becoming a solid blob `[Sourced]` (§13.4).

### 2.2 Shape language

Simple shapes carry emotional meaning, and a character built mostly from
one shape sends one clear message `[Sourced]` (§13.1):

| Shape | Reads as | Eclipsia use `[Proposal]` |
|---|---|---|
| Circle / curve | Friendly, soft, young, safe | Villagers, children, healers, sanctuary keepers; rounded hats, soft shoulders, curved hems |
| Square / rectangle | Stable, strong, dependable, stubborn | Guards, smiths, elders, protectors; broad shoulders, boxy armour, flat-topped headwear |
| Triangle / point | Dynamic, sharp, aggressive, dangerous | Enemies, corrupted, rivals, bosses; pointed hoods/helms, angular limbs, shard-like spikes (but see §6: white shards are Elyra's) |

Most good designs mix shapes, one dominant and one as accent
`[Sourced]` (§13.1). Elyra is the worked example: triangle accents
(shards, cloak points, armour edges) over a mostly vertical, narrow
silhouette, softened by the round bob and scarf curve — dangerous and
strange, but not a monster. A corrupted enemy inverts the ratio:
triangle dominant, no softening curve, posture wrong. Record each
character's dominant + accent shape on their sheet (§9); two adjacent
cast members must not share dominant shape *and* palette slot
`[Sourced]` (§13.3).

### 2.3 The three reads

Characters must communicate at three levels of visual distance
`[Sourced]` (§13.2):

1. **Read 1 — Silhouette (thumbnail):** solid black at tiny size; who is
   this, what is the stance, could it be confused with another character?
2. **Read 2 — Colour blocking (squint/blur):** only large colour areas
   survive; main colour, secondary, accent in the right places.
3. **Read 3 — Detail (full resolution):** face, trim, texture, story
   details reward close looking (dialogue framing, character screen).

Rule: if removing a detail does not hurt Reads 1 and 2, question whether
it is needed `[Sourced]` (§13.2). Design at gameplay camera distance
first; create any icon/portrait version by simplifying, not by scaling
`[Sourced]` (§13.2). For Eclipsia, Read 1 and 2 are judged at iso
gameplay zoom on a phone frame; Read 3 is judged in dialogue/close
framing *if* such framing exists (open decision, file 30 §13).

### 2.4 Colour hierarchy

One main colour (~60%), one secondary (~30%), one accent (~10%), with
the accent where the player should look: face, weapon, weak point
`[Sourced]` (§13.5). Two or three colours plus an accent is the
character-design form of the same rule `[Sourced]` (§13.1). Value
grouping matters as much as hue: in greyscale, light and dark should
gather into large groups, with face and signature piece holding the
highest contrast; equal contrast everywhere means nothing stands out
`[Sourced]` (§13.5).

Eclipsia constraint: colour hierarchy operates *inside* the colour law
(file 30 §4.1). A character's main colour may not be saturated purple,
saturated red or bright white unless canon assigns it (Elyra, corruption,
heraldry). Accent colour is therefore a scarce resource: spending red on
a villager's dress spends the danger vocabulary.

### 2.5 Exaggeration with a budget

Push the traits that matter `[Sourced]` (§13.1): the hat brim wider, the
hair mass bigger, the weapon longer, the posture more open. But
exaggeration is budgeted per character — one or two pushed traits, the
rest quiet — because detail grouped around the focal point (usually the
face) with quiet areas elsewhere is what makes a design readable in
under a second `[Sourced]` (§13.1). Over-design — adding detail until
the character becomes visual noise, failing silhouette and muddying at
distance — is the named anti-pattern `[Sourced]` (§13.2).

### 2.6 Role tell: the look promises the verb

Before any look, write what the character *does* in one sentence; look
serves verb, not the reverse, and if two characters share a verb one is
redundant or must be differentiated `[Sourced]` (§13.3). Attacker looks
sharp, defender looks solid, support looks soft `[Sourced]` (§13.3).
One carried motif/prop does the work of a paragraph of lore; resist the
second motif — detail is not identity, a *distinct* detail is
`[Sourced]` (§13.3). Posture and gait read before the model does
`[Sourced]` (§13.3): a healer's unhurried walk and a guard's planted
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
   silhouettes `[Proposal]`, black fill, iso-ish angle, neutral
   + one action pose. Variants that differ only in trim/colour are one
   variant. Pick by Read 1 test against the cast line-up, not by
   prettiness.
4. **Colour block.** Flat main/secondary/accent on the chosen silhouette.
   Squint/blur test (Read 2), greyscale value-grouping test (§2.4),
   colour-law sample. Fix value before hue.
5. **Production sheet.** Complete §9 sheet: front/side/back, iso view,
   proportions, palette swatches, costume layers, motif, do/don't.
   Named-cast sheets go to Neonyne for look/identity verdict before
   modelling investment `[Canon gate]`.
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
same-shaped cast with different hats `[Sourced]` (§13.3).

---

## 4. Proportions and construction

### 4.1 Head-count system

Artists measure figure height in head heights: a real adult is about
7–7.5 heads, stylised game characters often 4–6, with larger heads,
hands and feet because those carry expression and stay readable at
distance `[Sourced]` (§13.6). Eclipsia proposal, to be proven in the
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
shoulders and weapon, reduce detail `[Sourced]` (§13.5). Mobile small
screen: silhouette and colour are everything `[Sourced]` (§13.5).
Practical consequences `[Proposal]`:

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
  oversized weapon) `[Sourced]` (§13.7).
- Topology for motion: edge loops where the character bends —
  shoulders, elbows, wrists, hips, knees, ankles — clean quads through
  deformation zones; triangles/poles in high-bend areas cause pinching
  and ugly shading `[Sourced]` (§13.7).
- Model in a consistent pose (A-pose proposal `[Proposal]`,
  elbows/knees slightly bent so bend direction is unambiguous
  `[Sourced]` (§13.6)), origin between feet, scale locked to Elyra
  anchor (file 30 §7).
- Separate pieces where they help: hair, scarf, cloak, halo, shards,
  motif prop as distinct meshes/objects with clear ownership, so
  animation, variants and removal (hood down, scarf physics, shard
  forms) do not require remodels `[Proposal]`.
- Triangle/texture budgets: sourced mobile guidance ranges widely —
  roughly 3,000–10,000 triangles per character with textures up to
  1024×1024 in one guide `[Sourced]` (§13.7); tiered tables in another
  put crowd NPCs far lower and heroes higher `[Sourced]` (§13.8).
  Eclipsia budgets are set in the performance playbook and proven on
  device; this file's rule is *spend order*: outline → joints → face/
  detail, and detail proportional to screen size `[Sourced]` (§13.6, §13.8).

### 4.4 Costume construction

- Costume is silhouette: cloak, dress skirt, apron, armour plates,
  hood, hat, scarf are modelled masses, not texture painting on a
  naked body form. Texture-only costume vanishes in black fill and
  therefore does not exist at Read 1.
- Layers read by value steps: each costume layer differs from the layer
  beneath by a clear value or hue step, so iso top view separates
  hair / scarf / cloak / dress / gloves as stacked shapes
  `[Proposal]`.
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
   obvious; Elyra unmistakable `[Sourced form]` (§13.2, §13.3).

A character that passes in Blender close-up and fails tests 1–6 is not
"nearly done"; it is designed for the wrong camera.

---

## 6. Elyra — locked identity and protection rules `[Canon]`

Locked elements: short white bob, red eyes, thin gold halo + gold ear
units, purple scarf/lining, black armour dress + tattered black cloak
(hood off/down), skin hands at full health, white crystal shards as a
separate layer/system (assembling into weapon forms), no blue outfit.

Design consequences:

- **Iso signature stack** `[Proposal]`: white bob cap (top) →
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
  named story exception approved by Neonyne — identity gate `[Canon]`.
- **Variants** (damage state, hood, later-chapter changes) are identity
  decisions: proposed with sheets/captures, decided by Neonyne, recorded
  here. Agents do not drift Elyra by increments.

---

## 6A. Elyra damage-state visual system — detailed 2D gameplay + portrait

Scout topic 5, approved 2026-12-28. This section owns *what Elyra's
damage looks like and how it reads* in the detailed 2D presentation
(§7.12). It does not re-own neighbours: `02` owns 3D topology/shader-mask
damage (history if 3D Elyra returns), `05` §16A.6/§16E owns posture,
limp/arm-clutch/head-tilt additives and the 2D rig/part-swap technique,
`30` §8A.5 owns the production-sheet requirement to show both states,
`67` owns portrait expression sets/crop (coordinator crosslinks 67; this
file supplies the damage layer that sits on top of its expressions),
`70` owns shard orbit/form/ultimate beats, `48` owns HP numbers,
`96` owns healing rules, `15`/`16` own hit flash, vignette and HUD.
Where this section and a neighbour both mention a cue, the neighbour's
numbers/technique govern; this section governs stage design and read.

**Canon `[Canon]`:** Elyra is more human, with skin hands, at full
health; more robotic parts show when damaged. Identity (§6): short
white bob, red eyes, thin gold halo + gold ear units, purple
scarf/lining only, black armour dress/cloak, white crystal shards
separate. Ultimate enhances the form and damages Elyra herself,
floored at 1 HP — it can never kill her. *Reconcile note:* the file
header's "mechanical gloves/boots" predates the skin-hands ruling;
canon wins — hands are skin at full health, boots may stay mechanical.
Header correction is a coordinator sync item, not a design choice here.

### 6A.1 Research takeaways (general craft, no IP copied)

- **The character is a UI surface, but never the only one.** Showing
  state on the model (stance/idle/walk swaps for injury, wounds on the
  body) communicates without garish bars, but diegetic-only health is
  slower to read and camera-dependent; urgent body state is served best
  by a persistent overlay *or redundant signals* `[Sourced]` (§13.19).
  Eclipsia consequence: Elyra's body shows *stage* (how hurt, in story
  terms), the HUD (`16`) shows *amount* (exact HP, heal decisions).
  Neither replaces the other; a player who never looks at the bar still
  knows she is critical, a player who never looks at her still plays
  optimally.
- **Thresholds, not per-hit accumulation.** Injury stance in the
  sourced example triggers at a critical-health threshold, not on every
  scratch, and behaviour must agree with the visual (a limping
  character with chipper dialogue breaks immersion) `[Sourced]`
  (§13.19). Eclipsia: discrete stages (§6A.3), and portrait expression
  stays independent of stage (§6A.5) so a warm line at critical HP
  reads as character, not a bug.
- **Portrait bands are proven and cheap.** A status-bar face changing
  in ~20-point health bands (healthy → mussed → grimacing → dirty →
  near-death) is a decades-old readable system; fighting-game damage
  (bruising/swelling) likewise reads best in close-up, barely at
  gameplay distance `[Sourced]` (§13.19). Eclipsia: portrait carries
  the fine detail, gameplay sprite carries big part/posture changes —
  never ask the small sprite to show what only the portrait can.
- **Layered skins, only changed slots.** Damage states as a skin over
  one rig — author only the slots that differ, unmatched slots fall
  back to base — avoids duplicating the whole character per state
  `[Sourced]` (§13.19). This is the budget rule for §6A.7: overlays and
  part swaps, never a second Elyra.
- **Not colour alone.** Low-health warnings that rely only on a colour
  change are easy to miss; pair colour with shape/motion/label
  `[Sourced]` (§13.19, via §13.9 discipline). Every Elyra stage below
  changes at least two of: part shape, posture, value pattern, motion.

### 6A.2 Design principles `[Proposal]`

1. **Reveal, not replacement.** Damage uncovers what was always under
   the human surface — clean panel seams, pale warm steel, gold joint
   work, one thin red core seam per exposed area. She becomes *more
   visibly herself*, never a different character, never a monster.
2. **No gore, ever.** No blood, flesh, muscle, organs, torn-skin flaps
   or peeling. The surface cracks like porcelain/ceramic shell and
   parts separate along designed seams. If a drawing would read as a
   wound on a human, redraw it as a panel.
3. **Identity invariants at every stage, including 1 HP:** white bob
   mass and outline unchanged; both red eyes present and uncovered;
   face at least ~80% intact surface; gold halo complete and unbroken;
   purple scarf band intact (never torn, never darkened into cloak);
   black armour/cloak masses and the §6 iso signature stack unchanged;
   12 white shards present (count never drops — losing a shard is not
   a mechanic, `70`). A stage that breaks an invariant is rejected,
   however dramatic.
4. **Damage ≠ corruption.** Corruption is saturated purple growth
   (§8.1); Elyra's damage is pale steel + gold + thin red seam. No
   purple cracks on her body — purple on Elyra is scarf/lining only
   (§6), or she reads as corrupted. The one transient exception is the
   ultimate cost pulse owned by `70`/`15`, which never lingers as a
   stage tint.
5. **Fixed asymmetry.** Damage always appears on the same parts in the
   same order (§6A.4), diagonal across the body (character-left
   hand/forearm first, character-right shoulder/cheek later) so some
   cue survives in every facing. Random or hit-location damage is
   refused: it multiplies assets (§6A.7), breaks mirroring (§7.12),
   and players cannot learn it. Asymmetry lives on separate unmirrored
   overlay layers; the base body may still mirror.
6. **Monotonic and legible in order.** Each stage adds exposed area and
   posture change; a viewer shown D0–D3 shuffled at phone size must be
   able to sort them (§6A.8). Within a stage, one continuous sub-cue —
   red seam brightness — interpolates with HP so small hits/heals
   register without part swaps.
7. **No implied stat change.** Posture/limp is presentation (`05`);
   move speed, dash and attack timings do not change with stage unless
   `48` explicitly designs it. A limp that secretly slows her is a
   fairness bug; a limp that only *looks* slow in combat clips is also
   a bug — additives cancel under dash/attack (§6A.6).

### 6A.3 HP thresholds `[Eclipsia proposal — not canon]`

Aligned to `05` §16A.6's existing ~70/40/15% posture thresholds so
body, posture and portrait change together; `48` may retune the
numbers, but stages must stay synchronised across files.

| Stage | Name | Enter (HP falls to) | Exit on heal (hysteresis) |
|---|---|---|---|
| D0 | Intact / human | >70% | — |
| D1 | Scuffed | ≤70% | >75% |
| D2 | Exposed | ≤40% | >45% |
| D3 | Critical | ≤15% | >20% |
| D4 | Brink | exactly 1 HP | >5% or any heal above 1 HP, whichever `48` proves |

- **Hysteresis (+5 points)** stops stage flicker when HP hovers on a
  boundary under chip damage/small heals `[Sourced]` (§13.19): enter
  and exit use different limits, the gap holds the state.
- **D4 is D3 plus urgency cues, not a fifth body** (§6A.4): it exists
  because ultimate self-damage floors at 1 HP `[Canon]`, and "one hit
  from death because I chose the ultimate" must read differently from
  ordinary critical. Enemy damage leaving her at 1 HP shows the same
  D4 — the body does not know who hurt her.
- Stage is derived from current HP only. No permanent scarring, no
  damage memory across sanctuary rest (story-authored injury, if ever,
  is a separate flag with Neonyne approval, §6 variants rule).

### 6A.4 Parts progression — what shows, stage by stage `[Proposal]`

Gameplay sprite = §7.12 detailed 2D, 8 directions (5 authored).
Portrait = `67` bust, expression layer underneath (§6A.5).

| Part | D1 Scuffed (≤70%) | D2 Exposed (≤40%) | D3 Critical (≤15%) | D4 Brink (1 HP) |
|---|---|---|---|---|
| Hands/forearms | Character-left hand: hairline shell cracks at knuckles/wrist, one gold finger joint visible. Skin still dominant | Left forearm shell opens along seam: pale steel + gold elbow/wrist joints, thin red seam; right hand cracks as D1-left | Both forearms exposed; left fingers fully jointed steel/gold (damaged-hand pose, `05` §16E.2), right hand half-exposed. Curl visibly capped in idle/talk, never in grip-critical combat frames | D3 + faint red seam pulse synced to HUD low-HP pulse (`16`), slow, no strobe |
| Face/cheek | Nothing. Face stays clean — first damage must not touch identity | Character-right cheek: one small shell crack + steel plate edge below the eye, eye untouched | Cheek plate larger, one gold seam to ear unit; still ≥80% face intact, both red eyes clear | D3; eyes never dim, flicker or close — she is conscious and choosing |
| Neck/shoulder | Nothing | Right neck/shoulder joint seam opens (visible in portrait + back/diagonal sprite), scarf still covers front | Left shoulder seam joins; posture carries the rest (`05` arm-clutch) | D3 |
| Torso/armour | One crack line across armour dress, gold trim scuffed | Armour panel separated at waist/chest edge, steel underlayer + red core seam at sternum (small, never a glowing weak-point target) | Second panel offset, core seam brighter; silhouette mass unchanged | D3 + core seam pulse with hands |
| Cloak/scarf | Cloak hem dust/scuff value shift only | One hem notch (silhouette nick, back view cue); scarf untouched | Hem notch + one tear slit; purple lining still reads; scarf untouched | D3 |
| Legs/boots | Nothing | Nothing (boots are already mechanical) | One shin plate offset, gold ankle joint exposed — limp side (`05`) | D3 |
| Halo/ear units | Unchanged | Unchanged | Halo tilts/drops slightly (rig transform, no redraw), character-right ear-unit light dims; halo never breaks, never disappears | D3; halo steadies during ultimate enhancement (§6A.6) |
| Crystals (12, white) | Unchanged | Orbit droop begins (`70`: height −15% low-HP row) | Droop + slow wobble, slight dim; still white, still 12, no cracks, no missing shards | Dim-droop held; ultimate enhancement brightens shards while body stays D4 — cost and power in one frame |
| Posture (`05`) | Upright; idle breath slightly heavier | Shoulder drop, head tilt begins | Limp + arm-clutch + head tilt additives over locomotion; cancel in dash/attack | D3 posture; no collapse — collapse is death (`92`) |

Read check per stage: D1 = one hand cue (Read 3/portrait-close; at
gameplay zoom D1 may be near-invisible and that is acceptable — HUD
carries it). D2 = forearm + cheek + armour panel (Read 2 value change:
pale steel against black armour/cloak). D3 = both arms + posture +
drooping shards (Read 1: silhouette/posture change in a crowd). D4 =
pulse sync only. If D2 cannot be told from D0 at phone size in the
§6A.8 test, enlarge exposed value area before adding detail.

### 6A.5 Portrait sync (`67` interface) `[Proposal]`

- Damage is **one overlay layer above the expression layer**: cheek
  plate, neck/shoulder seam, hair-muss at D3, scarf/armour edge as in
  §6A.4. It is never baked into expressions — baking multiplies
  8 expressions × 3 stages = 24 extra frames; overlay = 3 drawings
  (§6A.7). `67` §5 rule 2 already requires state as layer, not set.
- **Expression ≠ stage.** Neutral/warm/determined/hurt/afraid/sad
  (`67` vocabulary) all remain available at every stage; the overlay
  does not force `hurt`. Dialogue at low HP therefore shows a person
  coping, not a health bar with a face. Writers do not tag stage;
  stage is read from HP at dialogue entry and updates if a scripted
  heal/harm changes it mid-scene.
- Portrait crop may exclude hands: cheek + neck/shoulder carry the
  portrait read, which is why face damage starts at D2, not D3.
  If `67` proof adopts a wider crop, the left hand enters frame at
  D2+ as a bonus cue — do not redraw stages for it.
- Coordinator crosslinks this subsection from `67`; until portraits
  are adopted (`67` gates NOT RUN), the overlay spec is ready-to-draw,
  not authorised art.

### 6A.6 Transitions, healing reversal, ultimate

- **Stage-up beat** `[Proposal]`: swap parts during the hit
  flash (`15`) so the pop is masked (`02` precedent), with a brief
  120–200 ms seam-light travel along the new opening. No interrupt,
  no input lock, no camera move. Crossing two stages in one hit shows
  only the final stage (one beat, not two).
- **Healing reverses in reverse order, visibly** (`05` §16A.6):
  last-opened closes first; seam light runs gold-white (sanctuary/
  crystal white family, never purple, never green cliché unless `30`
  colour law adopts it) as panels reseat; skin surface restored whole
  at D0 — no scars. Small heals inside a stage brighten/dim the seam
  sub-cue immediately, so healing registers before the threshold
  crossing; the part swap itself waits for the hysteresis exit
  (§6A.3) so she does not flicker whole/broken at a boundary.
  Sanctuary rest / respawn (`92`/`95`) always returns D0.
- **Ultimate self-damage** `[Canon floor 1 HP]`: stage update lands on
  the cost-paid frame synchronised with `70` §10.3 (HP drain frame =
  cost pulse frame = stage-swap frame). If the ultimate crosses a
  threshold, the new stage is part of the cost read; if it lands her
  at 1 HP, D4 pulse begins as enhancement ends (`70` droop-dim beat).
  During enhancement, shards brighten and halo steadies while the body
  keeps its stage — power up, body paying. Ultimate at D3/D4 never
  shows death cues; she chose this and remains in control.
- **Death** is not D5: D3/D4 is the most damaged living read; death
  presentation and sanctuary return are `92`'s, and she respawns D0.

### 6A.7 Asset-count budget `[Proposal]`

Rule: overlays/part-swaps on the §7.12 rig only. No stage redraws a
clip, a direction set, or an expression set. D4 adds zero drawings.

| Item | Drawings | Maths |
|---|---|---|
| Forearm/hand overlays | 25 small parts | (left D1–D3 + right D2–D3 = 5 designs) × 5 authored directions; hand pose silhouettes reused from `05` swap library, damage is surface/seam layer + D3 damaged-hand pose already budgeted there |
| Torso/armour panel overlays | 15 | D1–D3 × 5 directions |
| Neck/shoulder seam overlays | 10 | D2–D3 × 5 directions |
| Cloak hem notch/tear | 10 | D2–D3 × 5 directions (mesh-deform caution: notch is an overlay alpha shape, cloak clip unchanged) |
| Face/cheek plate | 6 | D2–D3 × 3 front-ish directions (S/SE/E + mirrors); back facings omit, as faces do (`05`) |
| Shin/ankle plate | 5 | D3 × 5 directions |
| Halo tilt / ear dim / crystal droop-dim | 0 | Rig transform + palette/parameter (`05`/`70`) |
| **Gameplay total** | **71 small part drawings** | One-time; every clip/direction reuses them |
| Portrait overlays | 4 | D1–D3 composite + D3 hair-muss; over all `67` expressions |
| **Grand total** | **75 drawings** | vs 24 baked portrait frames + full-sprite stage sets (refused) |

Caps: damage parts ≤10% of Elyra's atlas area (measure with `04`/`41`;
parts are small, mostly forearm/torso), same atlas page as base parts
(no extra texture bind in combat), stage swap = visibility toggles on
already-loaded parts (no streaming hitch mid-fight, `20`). Proof set
before production: S + SE directions only, D1–D3, ≈18 parts + 3
portrait overlays, judged in the §6A.8 sort test; production completes
the remaining directions only after Neonyne's look verdict (§6
variants gate). Cut order if budget squeezes: shin plate → cloak tear
→ D1 hand cracks (keep D2/D3 forearm, cheek, armour — the Read 2/1
cues). Never cut by baking stages into frames.

### 6A.8 Gates (all `NOT RUN`)

Maker checks + Neonyne look verdict; no art-QC gate re-imposed.

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| G31-14 Stage sort | Naive viewer sorts shuffled D0–D3 captures at phone gameplay size, 3 backgrounds (§5.5) | Captures + sort result | `NOT RUN` |
| G31-15 Identity hold | §6A.2 invariants verified at D3/D4 incl. black-fill + greyscale; still unmistakably Elyra in crowd (§5.6) | Captures + verdict | `NOT RUN` |
| G31-16 Portrait matrix | Every `67` expression × D0–D3 overlay, no baked frames, expression still readable | Matrix sheet | `NOT RUN` |
| G31-17 Sync beats | Stage-up on hit flash, heal reversal + hysteresis, ultimate threshold-cross and 1 HP D4, death/respawn D0 | Clips + HP log | `NOT RUN` |
| G31-18 Budget/atlas | ≤75 drawings, ≤10% atlas, same-page, swap hitch measured on device | Count + profile | `NOT RUN` |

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
`[Sourced]` (§13.4). Eclipsia factions `[Proposal]`:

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

### 7.4 NPC identity card — want / verb / motif / voice `[Proposal]`

§7.2 tiers decide production spend; the identity card decides whether the spend reads as a
person. Character-bible practice separates public want, hidden need, fear, relationships, voice
samples and gameplay function so an ensemble does not sound like one writer; Stardew encodes
cheap identity axes (age, manners, social anxiety, relationships) in data to drive dialogue
variants; Hades makes gods identifiable from one line via verbal tic — copy the tic, not the
22,000-line volume `[Sourced]` (§13.13). One line per named/functional NPC, **no card = no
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

### 7.5 Modular kit math — clones are a salient-tuple problem `[Proposal]`

Raw combination counts are meaningless (a modular townsfolk pack advertises 4,680 combos from
6 skin tones × 30 hairstyles × 26 outfits `[Sourced]` §13.14); players clone-detect on the
**salient tuple: body base + head/hair shape + torso colour-block**. Genshin's criticised ~5
recycled NPC bodies show body count, not outfit count, is the bottleneck `[Sourced]` (§13.14).
Briarford kit proposal (counts align with file 47 tiers, 24–44 townsfolk + Nia):

- **5 body bases** (child, slim teen, average adult, broad adult, stooped elder — 3 rigs +
  posture/scale variants; height variance ±10–15% `[Sourced]` §13.14) × ~12 hair/head shapes ×
  ~8 hair colours × 6 skin tones (file 30 §4.6 ramps) × ~10 torsos × ~6 leg/skirt shapes × ~8
  headwear/accessories. Unique meshes ≈ kit parts (~45), not 44 characters.
- **No duplicate salient tuple in the village; no shared torso+hair within one screen/zone**
  (adjacency check, re-roll on conflict). Two identical villagers across the map is fine; twins
  at one stall is the screenshot players post.
- **Named NPCs reserve one exclusive motif item/colour**; the ambient kit may not roll it.
  Role lanes lock one slot (smith = apron + hammer, guard = helm + spear); other slots free;
  exclusion rules prevent lane bleed (no guard helm on the baker) `[Sourced]` (§13.14).
- If budget cuts: cut ambient count before named motif/voice. A smaller remembered village
  beats 44 clones.

### 7.6 Diversity inside one style family `[Proposal]`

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

### 7.7 Role readability gate at phone iso zoom `[Proposal]`

At Briarford zoom the character is small and seen from above: enlarge head/shoulders/prop, cut
detail, let silhouette and colour carry identity, test solid-black and greyscale at game
camera `[Sourced]` (§13.15). CrossCode's NPCs — even shopkeepers — are recognisable by
appearance/dialect so players track who sells what `[Sourced]` (§13.15); that tracking is the
functional point, not charm. Gate, at real zoom on phone width (`NOT RUN` until populated
Briarford capture exists):

1. Black-silhouette role guess (smith/healer/guard/keeper distinguishable).
2. Greyscale value separation from ground/plaza (file 30 §4.2).
3. One-second "which one is the smith?" among 8 townsfolk.

Identity budget goes top-down: headwear/hair mass > shoulder/prop breaking the outline > torso
colour-block > legs. Props must exit the body outline (spear vertical, basket on hip, staff
diagonal). Face detail is close-framing spend only (§12 open decision) — do not spend the
budget where the camera cannot see it.

### 7.8 NPC registry and naming `[Proposal]`

One registry is the single source writers/art/quests read (file 56 owns data design; this file
owns the fields that make an NPC a person):

`immutable ID (npc_briarford_###) | display name | tier (47) | lane | household | salient tuple | motif reservation | want/verb/voice card | relationship links | quest IDs | memory flags (§7.9) | first/last chapter`

- Display name is mutable, ID is not — renaming never breaks saves or quests.
- Distinct initial sounds within a village (no Maren/Marin/Mira cluster); 1–3 syllables for
  ambient; family name or epithet only for named ("X the Miller" is a readability aid).
  Name must be shoutable across a plaza in-world.
- Registry update is part of the same change as the character (§7.3 matrix rule, extended).

### 7.9 Relationships and memory — bits, not hearts `[Proposal]`

Stardew's one integer per villager (250 pts/heart) is cheap and legible but grindy; Yakuza
builds attachment through repeated brief encounters and callbacks, not one big scene
`[Sourced]` (§13.16). Eclipsia has no romance/meter canon, so:

- **Three memory bits per named NPC:** met / helped-or-harmed / witnessed-event — plus one
  household gossip hop (kin gets a variant line). Ambient NPCs remember nothing individually;
  village-state flags (mill open, danger passed) swap their bark pool (file 47 §11).
- Memory must change behaviour, price, access or route — not only a greeting — or players
  learn it is cosmetic and stop reading NPCs as people.
- Repeated brief encounters over one long scene for attachment (Second Bowl table is the
  Chapter 1 engine for this, file 13 §4.8).

### 7.10 Quest-giver signalling without "!" flood `[Proposal]`

Yakuza: Like a Dragon uses grey bubbles for new substories, blue for continuation —
discoverable without exclamation spam; CrossCode signals talkable NPCs by proximity icon and
overheard conversation, some interruptible into real dialogue `[Sourced]` (§13.17). Three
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

### 7.12 2D character design for bigger HD-2D cast (2026-12-28) `[Proposal]`

Neonyne direction 2026-12-28: HD-2D liked, **better and bigger 2D
characters**, MC is 2D, crystals are 2D, start with **8 directions**
(more later), 3D MC model work stopped. This section owns *who the 2D
cast are and how they read*; 01 §11 owns HD-2D presentation in the 3D
scene, 04 owns pixel canvas/cluster craft, 05 §16D owns the 2D rig,
30 owns colour law/concept. No size/proportion lock until the in-engine
A/B + Neonyne look verdict (gates below NOT RUN).

**Why bigger changes the design, not just the scale.** Octopath-class
sprites are ~8–11% of screen height at ~3 heads (visual estimate, not a
publisher spec); Sea of Stars/CrossCode sit ~11–16% with 8 angles and
denser animation; Hades ~17–23% at 5.5–6.5 heads via pre-rendered 3D
frames — a production scale not to copy `[Sourced]` (§13.18). Extra size
only pays if it buys expression/gesture (Live A Live's larger redraws)
and if world scale, texel density, animation density and occlusion move
with it (DQIII retuned map scale with proportions) `[Sourced]` (§13.18).
Enlarging Elyra into an Octopath-proportioned town is the named failure.

**Size/proportion proposal (A/B, not lock).** Reconciles 04's
ortho 8.5–9.5 m / Elyra 18–22% screen proposal with reference estimates:
test Elyra at **14–17% and 18–22%** screen height in Briarford; pick by
verdict, then rescale doors (1.55–1.85× Elyra), counters (waist),
streets (≥4–5 Elyra widths in combat/traffic) and NPC heights to the
winner — never mix two character scales in one town. At bigger size the
§4.1 bands compress upward in head-count because faces/costume layers
become legible: Elyra/heroic adult **4.3–5.0 heads**, named adult
4.3–4.8, teen 3.9–4.3, child 3.0–3.5, elder 4.0–4.6 effective (stoop),
elf 4.8–5.3, dwarf 3.2–3.7 (adult face/beard/broad hands — never a
child), beastfolk 3.8–5.0 by species, brute 3.5–4.5, elegant
villain/boss 4.8–5.5 `[Proposal]`. One shared landmark grid
(head top/chin/shoulder/waist/hip/knee/ankle/sole) across the cast;
height alone never defines age or species.

**Silhouette construction (per named character).** One dominant mass
(cloak/skirt/robe/armour/hair), one secondary mass (weapon/satchel/
tail/shield/tool), one head identifier (hair outline/hood/ears/halo/
beard), designed negative space (arm–torso, legs, cloak–body,
weapon–body), one asymmetry, posture identity, big/medium/small mass
rhythm — never three equal blocks. Back and diagonal views are primary
designs in iso play, not derivatives: back view must still name the
character (hair/cloak/tail/weapon/posture). §5 battery applies at phone
size in-scene; source resolution never justifies detail that dies on
the phone.

**Face/hair/costume at bigger size.** One cast-wide eye construction;
vary eye width/spacing/angle, brow weight, face outline (round/square/
long/pointed/heavy jaw), nose-shadow and mouth clusters — same anime
face + new hair colour is a clone. Hair = outer mass first, distinct
top + side/back outline per named character, 2–3 large internal
clusters, value separation from face/shoulders; hats/hoods/ears/halo
are part of the head silhouette. Costume = one dominant garment, one
waist break, one chest/shoulder feature, large sleeves/skirt/coat-tails/
apron/armour masses, boots/gloves as value blocks; pattern only at
surviving scale (2–3 large marks), trim rationed to focal areas.
Detail/contrast concentrate face–chest–weapon–hands `[Sourced]` (§13.18).

**Family + anti-clone.** Shared: eye method, outline weight/selout
logic (04), cluster scale, shading steps per material (shadow/base/
light; 4th step hero/boss/metal/crystal only), light direction,
saturation ceiling, detail density, landmark grid, material shorthand.
Track 12 axes in the cast matrix (§7.3): height band, mass distribution,
shape language, head/hair silhouette, face/eye spacing, posture,
costume outline, prop position, value pattern, colour block, species
marker, movement style. **Rule: no two named characters share >2 of
the 5 primary identifiers (body mass, head silhouette, costume outline,
value pattern, posture/prop); differ clearly in ≥3** — recolour is not
a fix. Value pattern is an identifier: similar colours must differ in
value arrangement and vice versa (60/30/10 allocation, §2.4). Species
reads from anatomy (≥2 of ears/muzzle/tail/fur/digitigrade/claws/
posture for beastfolk), corrupted = original silhouette + one distorted
mass, boss = scale + unique outline + movement, never size alone.

**8-direction model sheet (named cast, before production).** Identity
brief (role/age/species/shape/hook) → height line-up beside Elyra +
adult/teen/child/elder/elf/dwarf/beastfolk → 8-dir turnaround fixed
order S/SE/E/NE/N/NW/W/SW → black silhouette row → greyscale row →
face/expression sheet → hair/back sheet → costume/asymmetry callouts →
palette ramps → pose/movement notes → asymmetry log (weapon hand, scar,
strap, parting, damaged side; mirroring allowed/forbidden) →
canvas/baseline/pivot/bounds. Approve cardinals, then diagonals;
diagonals get hero attention (iso screen time). Identical height,
baseline, pivot, head size, centre of mass every direction or she bobs
and changes identity turning `[Sourced]` (§13.18). No named character
approved from one front illustration.

**Mirroring + tiers.** 8 directions = 5 unique drawings (S/SE/E/NE/N)
+ 3 mirrors only where asymmetry permits; mirroring flips weapon hand,
parting, scarf side, scars, damaged/robotic side. Elyra: mirror base
body only if asymmetric identity (scarf, hair, damage state) stays
separate unmirrored layers — 2D crystals are separate sprites, so shard
side/form survives mirroring; otherwise draw all 8. Named: mirror if
costume near-symmetric; NPC/enemy: mirror always; boss: mirror unless
identity-critical. Background NPCs may drop to 4 directions; reserve
5-unique rigs for scene/combat NPCs. More directions later (16) reuse
the same sheet/pivot/landmarks — design diagonals honestly now so 16
is interpolation, not redesign.

**Design-for-rig (05 §16D owns technique).** Hybrid cutout: rigid parts
head/armour/hands/feet/weapon/crystals, mesh-deform only cloak/skirt/
scarf/hair/tails. Hero/named 20–26 parts/direction, NPC/enemy 12–16.
Design consequences: neutral pose per direction (arms off torso, legs
separated, limbs mostly straight), hidden overlap painted under every
joint (limbs extend 8–15% under parent, rounded caps, complete hair/
cloak underlayers), own outline where parts cross, soft top/front baked
light (mirroring must not move a highlight), asymmetry inventory before
painting. Workload honesty: hero frame-by-frame equivalent ≈415 unique
frames (83/dir × 5) vs 11 master cutout clips + 44 direction
adaptations at 30–50% each; a new hairstyle is 5 direction drawings,
not one — variant cost multiplies by directions. Archetypes (adult
fem/masc, child, elder, bulky, beastfolk, quadruped, flying) share bone
names/pivots/canvas/clips; palette swap ≈ free, hair/outfit swap =
parts × 5, new proportions = new archetype. Dialogue = separate bust
portrait with layered expression swaps; never upscale the field head.
Skeleton2D does not create directions — each facing is its own drawing,
rest pose and draw order; if pixel clusters break under rotation, bake
clips to sheets and pay the atlas cost knowingly (04/41 own budgets).

**Gates (all NOT RUN):** G31-9 size A/B 14–17% vs 18–22% in Briarford
+ verdict; G31-10 proportion bands line-up; G31-11 8-dir sheet
consistency (height/pivot/asymmetry/back-read); G31-12 anti-clone
matrix audit (≥3 primary differences); G31-13 crowd/motion/occlusion
test at phone size with bigger cast. Maker checks + Neonyne verdict;
no art-QC gate re-imposed.

## 8. Enemies and bosses

### 8.1 Enemy differentiation

- Each enemy type: unique silhouette readable by type at mid-range,
  composed by combat role (grunt/tank/skirmisher/artillery/swarm/
  leader/controller) `[Sourced]` (§13.9). Recolours/scale-swaps that
  read identically in a crowd — silhouette soup — are prohibited
  `[Sourced]` (§13.9). A stronger variant must change silhouette or
  motif, not only hue, and never into reserved-colour confusion.
- Threat encoding: size, shape sharpness, accent placement and posture
  scale with danger `[Proposal]`. The player should rank three
  enemies by threat from a still capture; if they cannot, redesign
  before balancing numbers.
- Corruption read: dark mass + saturated purple growth/cracks/emissive,
  asymmetry, torn former-identity (a guard's navy tabard ripped, helmet
  split) so the story "this was a person" reads in silhouette. Purple
  amount scales with corruption tier `[Proposal]`; a fully
  purple enemy is a late-game statement, not a Chapter 1 default.
  Corruption never appears in Briarford plaza `[Canon]` — enemy
  placement obeys file 32.
- Weak points / interactable parts get the accent colour and highest
  local contrast (§2.4); decoration on enemies stays quiet so telegraphs
  own attention.

### 8.2 Telegraph readability (design side)

- One closed, documented danger vocabulary: every enemy attack maps onto
  existing cue types; telegraph salience grows with damage; no novel
  per-enemy symbol, no cue that occludes the animation it warns about
  `[Sourced]` (§13.9).
- Shape grammar for danger zones: lane = directional strike, cone/fan =
  spread, circle = radial, point pulse = delayed burst, trail = moving
  hazard; consistent mapping between shape, timing and consequence is
  what makes failure feel fair `[Sourced]` (§13.10).
- Red owns danger (colour law): telegraph fills/edges in the danger red
  family, never purple (corruption ≠ immediate danger zone) and never
  white (crystal/sanctuary). Timing bands per punishment tier are
  combat-design numbers; the design rule here is monotonicity — bigger
  punishment, bigger/longer/multi-channel warning `[Sourced]` (§13.9).
- Review telegraphs at real gameplay zoom with minions, VFX overlap,
  environment contrast and UI present; if edges disappear there, it is a
  gameplay bug, not an art tweak `[Sourced]` (§13.10).

### 8.3 Bosses

- A boss is a concentrated test of the combat language; narrative meaning
  and mechanical challenge point the same direction, and body shape,
  equipment and movement predict the fight's rules (armoured = slow
  committed attacks, frontal defence) `[Sourced]` (§13.11).
- Separate visual layers: primary silhouette identifiable at distance,
  attack indicators (weapon angle, limb position, glowing marks, posture
  change), environmental effects that support mood without hiding the
  threat, damage feedback that shows connect/block/invulnerable
  `[Sourced]` (§13.11).
- Choose one or two dominant fears, not every threat at once
  `[Sourced]` (§13.11). Boss sheet (§9) states the fears, the silhouette
  promise, phase-change silhouette/colour changes (within colour law),
  and arena contrast plan (boss vs arena ground/walls in greyscale).
- Scale: boss larger than Elyra by a clear factor `[Proposal]`,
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
| G31-9 HD-2D size A/B | §7.12 Elyra 14–17% vs 18–22% screen in Briarford | Capture + verdict | `NOT RUN` |
| G31-10 HD-2D proportions | §7.12 head-count bands line-up | Line-up capture + verdict | `NOT RUN` |
| G31-11 8-dir sheet | §7.12 turnaround height/pivot/asymmetry/back-read | Sheet + turn capture | `NOT RUN` |
| G31-12 Anti-clone matrix | §7.12 ≥3 primary identifiers differ | Matrix audit | `NOT RUN` |
| G31-13 Bigger-cast crowd | §7.12 crowd/motion/occlusion phone size | Scene capture/clip | `NOT RUN` |
| G31-14 Damage stage sort | §6A.8 D0–D3 shuffled sort at phone size | Captures + sort result | `NOT RUN` |
| G31-15 Damage identity hold | §6A.8 invariants at D3/D4, crowd + greyscale | Captures + verdict | `NOT RUN` |
| G31-16 Portrait damage matrix | §6A.8 expressions × D0–D3 overlays | Matrix sheet | `NOT RUN` |
| G31-17 Damage sync beats | §6A.8 hit/heal/ultimate-1HP/respawn sync | Clips + HP log | `NOT RUN` |
| G31-18 Damage budget | §6A.8 ≤75 drawings, ≤10% atlas, no swap hitch | Count + profile | `NOT RUN` |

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
13. **Bigger sprite, Octopath town.** Elyra enlarged, doors/streets/NPCs
    not rescaled. Fix: §7.12 size A/B then rescale world to winner.
14. **Front-only approval.** Named cast approved from one illustration;
    back/diagonals improvised. Fix: §7.12 8-dir sheet before production.
15. **Mirror-flipped identity.** Weapon hand/scarf/damage side swaps
    turning. Fix: asymmetry log; separate layers or draw all 8.
16. **Gore damage / identity loss.** Blood, torn skin, broken halo,
    covered eye at low HP. Fix: §6A.2 porcelain-panel reveal +
    invariants; damage shows what she is, never destroys who she is.
17. **Baked damage states.** Stage redrawn per frame/expression/
    direction until budget explodes. Fix: §6A.7 overlay/part-swap
    skins only; D4 is cues, not a fifth body.
18. **Purple damage.** Corruption colour used for Elyra's wounds until
    she reads as corrupted. Fix: §6A.2 steel/gold/red-seam palette;
    purple stays scarf/lining (ultimate pulse transient only, `70`).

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
9. **HD-2D character size** 14–17% vs 18–22% screen (§7.12, with 04).
   Decider: Briarford A/B capture + Neonyne verdict.
10. **Elyra mirroring** 5-unique+mirror vs draw all 8 (§7.12).
    Decider: asymmetry sheet + turn capture + verdict.
11. **Damage thresholds/stages** 70/40/15% + 1 HP brink, hysteresis
    +5 (§6A.3), damaged-side diagonal and cheek-plate extent (§6A.4).
    Decider: proof-set sort test (G31-14) + Neonyne look verdict;
    numbers retune with `48`/`05` together, never one file alone.
12. **Header gloves vs skin hands** — canon skin hands win (§6A);
    coordinator syncs header/§4.2/§6 wording in the shared pass.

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

### 13.18 2D character design for bigger HD-2D cast (2026-12-28)
- HD-2D definition / sprite-in-3D integration: https://macmyths.com/what-is-hd-2d-how-the-visual-style-combines-pixel-art-and-3d/
- Octopath II larger sprites, reduced head ratio: https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style
- Live A Live larger redraws/gestures: https://nichegamer.com/reviews/live-a-live-review/ ; https://www.polygon.com/23278977/live-a-live-hd-2d-remake-square-enix-jrpg
- DQIII proportions/map scale retuned together: http://blog.playstation.com/2024/11/08/dragon-quest-iii-hd-2d-remake-interview-how-the-classic-rpg-was-revamped-for-its-ps5-debut ; https://www.inverse.com/gaming/dragon-quest-3-remake-interview-hd-2d-final-fantasy-vi
- Star Ocean R / Eiyuden larger detailed sprites: https://www.square-enix-games.com/en_US/games/star-ocean-second-story-r ; https://www.digitaltrends.com/gaming/eiyuden-chronicle-hundred-heroes-preview/
- Sea of Stars 8 angles / navigation animation count: https://www.nintendolife.com/features/i-dont-want-to-copy-paying-homage-to-childhood-rpgs-with-sea-of-stars
- CrossCode action sprites; successor bone-sprite parts: https://spritesanddice.com/posts/something-shiny-indie-pc-game-crosscode/ ; https://seanrich92.github.io/tools/bone-sprite-animation-system
- Hades pre-rendered 3D-to-2D pipeline scale: https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- Silhouette-first / TF2 class read: https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay
- Pixel silhouette/proportions/readability rules: https://pixeli.pebbly.space/knowledge/rules/03-silhouette-and-form ; https://pixeli.pebbly.space/knowledge/rules/14-readability-and-scale ; https://pixeli.pebbly.space/knowledge/rules/30-proportions-by-size ; https://pixeli.pebbly.space/knowledge/rules/36-character-design ; https://pixeli.pebbly.space/knowledge/rules/75-rotation-and-turnarounds
- Face/eye priority at small size: https://www.spritegen.io/guides/how-to-draw-a-pixel-art-character/
- Clusters/selout/ramps: https://mcp.deadbrands.co/hub/skills/pixel-art-and-retro-aesthetics ; https://pixelart.school/learn/pixel-art-terms
- Character sheet contents: https://www.adobe.com/uk/products/firefly/discover/character-design-sheet.html
- 8-direction consistency/mirroring: https://spritefy.com/blog/eight-direction-character-sprite ; https://blog.spiritmarch.com/guides/how-to-make-an-8-direction-sprite-sheet ; https://gridwright.dev/blog/8-direction-sprite-rotation/ ; https://gridsprite.com/blog/8-direction-isometric-sprites
- Cutout part separation / hidden overlap: https://esotericsoftware.com/blog/How-to-cut-your-assets-for-animation ; https://quivo.in/blog/spine-2d-part-separation ; https://digiclawstudio.com/blog/prepare-character-art-for-2d-animation/
- Godot cutout/Skeleton2D: https://docs.godotengine.org/en/4.2/tutorials/animation/2d_skeletons.html ; https://docs.godotengine.org/en/2.1/learning/features/animation/cutout_animation.html

### 13.19 Damage-state readability, portrait bands, layered skins (2026-12-28)
- Character as UI, injury stance at critical threshold, behaviour/visual agreement: https://www.gamedeveloper.com/design/designing-characters-as-ui-in-i-state-of-decay-2-star-citizen-and-battletech-i-
- Diegetic health slower/camera-dependent, urgent state needs overlay or redundancy: https://andradepsa.github.io/dragonfly-game/articles/diegetic-interface-hud-legibility-spine-light-wrist-map/ ; https://datafield.dev/video-game-design/part-07/chapter-29/case-study-01.html
- Status-face health bands (~20-point steps) + directional hurt reaction: https://doomwiki.org/w/index.php?title=Status_bar_face&oldid=70977
- Fighting-game facial damage reads in close-up, hard to spot at gameplay distance: https://www.oneesports.gg/street-fighter/street-fighter-6-game-damage/
- Damage state as layered skin, author only changed slots: https://spritestudio.app/docs/workflows/character-skin-variants
- Hysteresis: separate enter/exit thresholds prevent boundary flicker: https://www.codewizardry.org/games/cyberpunk-2077/articles/hud-menus-and-the-map/
