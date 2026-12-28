# 67 — Dialogue Portraits & Expression Art (DECISION-BLOCKED)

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
> **Overlap-cluster boundary:** animation craft/feel → 05/25 + roles/08 (HD-2D direction sets: 8 guaranteed / 16 stretch).
> **Summary card:** Dialogue portraits & expression art — DECISION-BLOCKED: prices options, recommends a Ch1 path, adopts nothing.
> **NOT RUN owner:** roles/05 + roles/09. **Unblock:** Neonyne portrait decision; until then no mass production.

> **Status: DECISION-BLOCKED — research only, nothing here is adopted.** Neonyne has **not**
> adopted or rejected dialogue portraits for Eclipsia. This file prices the options,
> recommends a Chapter 1 path, and names the exact verdict needed. No portrait set,
> expression list, crop, or style in this file is canon, final art, or a production order
> until Neonyne decides. Do not mass-produce from it.
>
> **Boundary header.** **Owns (proposed, pending the decision):** the portrait *decision* —
> whether portraits exist, which production route, expression-set counts per character
> class, portrait consistency system, portrait pipeline/atlas/import spec, and the cost
> model per character/chapter. **Does not own:** character look, silhouette, cast family,
> Elyra identity (`31`); art-direction pillars, palette/colour law, style lock (`30`);
> words, voice, dialogue content, who speaks when (`13`); staging, marks, camera, scene
> tiers T0–T4, skip/replay (`55`); dialogue box layout, typography, touch, HUD system
> (`16`); icons/glyphs, speaker motif chips as icons (`51`); modelling craft (`02`/`12`),
> rig/animation (`05`), asset import validation generally (`41`), QC verdict system (`58`).
> On conflict: Neonyne's latest direction > canon > master directive > `BOUNDARIES.md` >
> owner Playbook > this file. BOUNDARIES ownership row present; ROUTER/index/studio count sync is
> integrator-owned — verify there. Decision-blocked status unchanged.
>
> **Scope [Canon]:** Eclipsia — dark-fantasy story action RPG, 3D isometric, **mobile-only
> Android landscape**, Blazium/GDScript, pixel-texture style, phone dialogue readability is
> critical. **Text dialogue only, no voice acting** [Canon] — so face, staging, typewriter
> and pauses carry performance that voice would carry elsewhere (`13` §3.3). Chapter 1
> dialogue is authorised (~838 spoken words main, 15 sequences, per brief); later chapters
> are **not yet authorised** — costs for them are pattern maths only, no new lines/scenes
> implied. Cast: 29 named characters [Canon per brief], one style family is a hard rule
> [Canon]. Elyra identity is locked [Canon]: short white bob, red eyes/gems, thin gold halo
> + gold ear units, tattered black cloak (hood off/down), purple scarf/lining only, black
> armour dress, mechanical gloves/boots, white shards separate. White crystal =
> Elyra/sanctuary only; purple = corruption + Elyra scarf/lining [Canon colour law, `30`].
> **Excluded [Canon]:** localization, accessibility, marketing, monetization — not
> researched, not re-proposed.
>
> **Labels (per `44`):** `[Canon]` locked Eclipsia truth · `[Sourced]` cited external
> source, URL verbatim in §16 · `[Proposal]` Eclipsia rule/budget/estimate to adopt then
> validate · `[Verify]` must be checked on disk / in Blazium / on device before anyone
> relies on it. Every hour, size and count below is `[Proposal]` unless labelled otherwise.
> **All QC gates are NOT RUN** (§13) — no portrait proof, capture, or device test for this
> decision exists yet.

---

## 0. Decision question (per `44`, written before the answer)

> In Eclipsia Chapter 1 on a landscape phone, with text-only dialogue (~838 main spoken
> words, 15 sequences [Canon per brief]), which speaker-presentation system — (A)
> none/nameplate-only, (B) pixel portraits, (C) painted busts, (D) 3D model renders, or (E)
> in-world staging only (`55`) — lets the player always know **who is speaking and what they
> feel**, without stealing screen from readable text, breaking the one-style-family rule
> across 29 named characters, or creating a per-chapter art tax the agent studio cannot
> repeat for 12 chapters? **Primary outcome:** at phone size, mid-scene, the player can name
> the speaker and their emotional turn in under a second, and still read the line
> comfortably. **Kill thresholds [Proposal]:** reject any option that (1) shrinks dialogue
> text below the `16` floor, (2) needs a second, drifting art family beside the 3D
> pixel-texture cast, (3) cannot cover the full named cast at consistent quality, or (4)
> makes Chapter 1 wait on art that is not yet identity-approved.

**Recommendation in one paragraph [Proposal]:** Ship Chapter 1 on **A+E — nameplate-only
dialogue box + in-world staging (`55`)** — which already works portrait-less in code (§1),
and run **one small, reversible proof** in parallel: Elyra + Nia + Maren, four expressions
each, made **both** as pixel busts (B) and as offline model renders (D), shown at real phone
dialogue size for Neonyne's look verdict. Adopt portraits only if that proof wins clearly;
if adopted, adopt **B (pixel busts), named cast, T2+ scenes first**, with the counted
expression sets in §5. Reject C (painted busts) for production — highest cost, worst
family-clash risk (§3, §4). This keeps Chapter 1 unblocked, spends the identity verdict on a
real comparison instead of a guess, and caps the downside at 24 proof frames. §14 states the
decision options exactly as Neonyne should be asked.

Why not simply adopt portraits now? Three facts: the dialogue is short (838 words is minutes
of reading — portraits would be seen briefly and must earn their cost in identity, not
coverage); the cast is large (29 named — any per-character cost multiplies brutally, §10);
and Eclipsia's art history is consistency failures judged harshly (every banner different;
batches rejected as samey/bad) — a second face-drawing family is the highest-drift surface
in the game. Why not reject portraits forever? Because text-only + iso distance means faces
are otherwise invisible (`31` Read 3), and the reference games below show portraits are the
single strongest emotion/identity carrier available to a text-only RPG. Hence: prove small,
decide once, then produce or drop cleanly.

## 1. Where Eclipsia actually is [Verify before building]

- **Portrait overlay UI code exists and was kept** through the 2D deletion reuse [Canon per
  brief]: `scripts/ui/ portrait_dialogue_overlay.gd` and a portrait slot in
  `scripts/dialogue.gd`, shown only if a portrait resolves — no placeholder box;
  staging/dialogue must work portrait-less, and currently does (`55` §1, §11). Elyra
  neutral/smile/determined/hurt files were *claimed* in a header comment — `[Verify on disk
  + independent QC]`; claimed ≠ present ≠ final ≠ identity-approved. **Code support is not a
  decision.** It means options B/C/D are integration-cheap and option A costs nothing; it
  does not mean portraits were adopted.
- **Dialogue layout already reserves the question** [Sourced from `16` §6]: bottom navy
  panel, max ~28% screen height, gold name plate, "portrait frame left (portrait art
  optional per scene; layout must work with no portrait)", 45–70 chars/line, max 3 lines,
  typewriter with tap-to-complete. `55` §7.3 adds: portrait must not shrink text below the
  `16` floor — shrink the portrait first; speaker name always visible; stage directions
  portrait-free.
- **Face detail budget is currently near zero by design** (`31` §4.2): at iso gameplay zoom
  faces are Read 3 only; eyes are colour/value accents; budget goes to hair, shoulders,
  cloak, gloves/boots. `30` §13.8 and `31` §12.2 both list "if close portraits/dialogue
  framing exist, hero texel tier and face budget change" as an **open decision** — this file
  is that decision's research. Adopting D (model renders) reopens face modelling/ texture
  budget; adopting B/C creates a drawn-face budget instead. Either way it is a real cost,
  not a free overlay.
- **Chapter 1 speakers must be counted from data, not assumed** `[Verify]`: read
  `data/dialogue_ch1_main.json` (15 sequences, `55` §1) + Second Bowl JSON, list distinct
  speakers and lines per speaker. §10's worked example uses 7 speaking named characters as
  an *illustration*; replace it with the counted number before any production ticket.
  Later-chapter speaker counts are unknown and unauthorised — §10 extrapolates by class
  only.
- **No portrait art is final.** Strictly-final art status, Elyra readiness, and cast sheets
  are governed by `31`/`30` and independent QC; nothing in this file promotes any existing
  file.

## 2. What portraits actually buy (and what they don't)

Portraits do four jobs. Price each option against these, not against "looks nice":

1. **Speaker identification** — who is talking, especially with 3–4 speakers, off-screen
  speakers, or similar silhouettes. Nameplate + staging already does most of this (§9);
  portraits make it instant and pre-literate (face before name is read).
2. **Emotion/performance** — the turn inside a line: hurt, resolve, warmth. With no voice
  acting [Canon], this is the job only portraits (or body emotes, `55` §11) can do at phone
  size. Iso bodies cannot show a face; a nameplate cannot show a flinch.
3. **Identity/attachment** — the cast becomes people with faces, remembered between sessions
  and chapters; Elyra's locked identity (white bob, red eyes, halo) is *seen*, not just
  described. This compounds over 12 chapters and is the strongest long-term argument.
4. **Tone signalling** — divine vs villager vs corrupted register at a glance, before a word
  is read (colour/shape law, `30`/`31`).

Portraits do **not** fix: weak writing (voice collapse is `13`'s cover-the-names test),
unclear staging (who stands where is `55`), unreadable text (`16`), or an unrecognised cast
in the world (silhouette is `31`). A portrait of a character the player cannot find in the
crowd is a label on a stranger. Order of investment therefore matters:
silhouette/staging/nameplate first (already the plan), portraits as the emotion/identity
layer on top — never as a substitute that lets the base stay weak.

The honest counterweight: every portrait frame is a promise. Players learn the expression
vocabulary; a missing expression in a big scene reads as a bug or as emotional flatness, and
a wrong/ drifting face reads as a different person. Portraits convert a writing problem
("did the turn land?") into an art-coverage problem ("do we have the face for this turn, for
this character, in this chapter, forever?"). §5 counts that promise per class so the
decision is made with the number visible.

## 3. Reference games — take / adapt / reject

Four systems, chosen to cover the option space: painted bust (Hades), pixel portrait
(CrossCode, Stardew Valley), none/nameplate (Death's Door, Octopath/Triangle Strategy
complaint), and the mixed 2D-portrait-beside-3D-model case (Fire Emblem: Three Houses). URLs
verbatim in §16.

### 3.1 Hades (Supergiant) — painted busts over a live iso world → option C

- `[Sourced]` Large illustrated bust portraits accompany dialogue; each major character owns
  a dominant hue and silhouette so identity reads at small size; portraits carry
  detail/personality the small in-world figure cannot; the same portrait asset is reused as
  the god's boon/door icon — one asset, two jobs (§16). `55` §4.1 adds: portrait fills left
  third, live chamber dimmed behind, nameplate tab on the box, short lines, no cut to a
  separate screen.
- **Take:** portrait + live world behind (never a separate conversation screen); nameplate
  discipline even *with* portraits; one dominant hue/silhouette per character (`31` cast
  matrix already demands this); reuse the portrait in journal/codex/party surfaces if
  adopted — never draw a second face for menus.
- **Adapt:** Hades is fully voiced with >22,000 lines (`55` §4.1); Eclipsia is text-only
  with ~838 Chapter 1 main words. Hades-scale busts (left third of screen) would crush phone
  text and thumbs; Eclipsia's portrait, if any, is a box-height bust (§8), not a
  screen-third illustration. Hades' painterly smooth rendering also fights `30` §3.4 (no
  smooth airbrushed gradients as dominant language; pixel-texel read must survive).
- **Reject:** painted-bust production for 29 named characters by an agent studio with a
  consistency hard rule. Hades is one art director's hand across ~30 voiced characters;
  Eclipsia has no single hand — every frame is a drift risk, and §10 prices it at roughly
  3–5× the pixel route. Admire it; do not copy its cost base.

### 3.2 CrossCode (Radical Fish) — pixel portraits, text-only → option B

- `[Sourced]` Dialogue is strictly text-based with no voice acting; "a myriad of facial
  expressions do a great job of conveying emotions during conversations"; character dialogue
  portraits have "a variety of expressions to appropriately showcase their personalities";
  the near-mute protagonist's portrait carries pissed/worried/surprised/broken turns her
  words cannot (§16).
- **Take:** this is the closest proof that pixel portraits + text-only works emotionally.
  Expression *variety per character*, tuned to personality (not one generic set pasted on
  everyone), is the mechanism. Portrait cut-in beside angled boxes over the live world,
  small sprite still visible — staging and portrait agree.
- **Adapt:** CrossCode portraits are large, detailed, anime-leaning pixel art on PC/console
  screens. On a landscape phone the bust must shrink to box height; detail must be
  simplified, not scaled (`31` §2.3: icon/portrait versions by simplifying). Elyra speaks
  (unlike Lea), so her set serves turns, not basic communication — fewer, sharper
  expressions (§5).
- **Reject:** expression count as a virtue. CrossCode's depth is years of hand pixel work;
  Eclipsia's counted sets (§5) are deliberately smaller. Also reject any portrait style that
  reads as a different game from the 3D pixel-texture cast — the family test in §6 is the
  gate CrossCode never had to pass.

### 3.3 Stardew Valley — counted pixel expression sets → option B, cost model

- `[Sourced]` Standard portrait sheet: six expressions in fixed order (neutral, happy, sad,
  unique, love, angry), custom frames after; not fully consistent — some characters have
  only four; dialogue lines select a portrait by inline command, neutral by default;
  portraits are 64×64 source frames, the highest-resolution art relative to subject, "four
  to eight still faces per villager" as the whole emotional vocabulary, no voice acting, no
  animation (§16).
- **Take:** the *system*, almost whole: fixed-order counted set, neutral default, per-line
  selection with fallback, one character- specific "unique" expression, permission for minor
  characters to have fewer. This is the cheapest proven grammar for text-only emotion and §5
  adapts it directly.
- **Adapt:** 64×64 at 4× on a monitor ≠ phone. Eclipsia source size and display size are
  derived in §7/§8 from the dialogue box, not copied. "Love" becomes Eclipsia-appropriate
  warmth/gratitude; romance vocabulary is not imported. Seasonal/outfit portrait variants
  (Stardew 1.6 appearance sets) are rejected for Chapter 1 — outfit variants multiply the
  set (§10).
- **Reject:** assuming six is mandatory. Stardew itself ships four for some; §5 tiers by
  character class instead of flattening.

### 3.4 Death's Door / Octopath — none/nameplate, and its failure mode → options A/E

- `[Sourced]` Death's Door: one wide translucent panel, speaker name small above it, line
  centred, **no portrait**, speaker visible in the world beneath; panel docks top or bottom
  to stay clear of the speaker; staging/props carry characterisation (§16). Conversely,
  Triangle Strategy/Octopath-lineage discussion records the complaint verbatim in spirit: no
  portraits attached to speech makes it hard to figure out who is talking and remember who
  is who, especially with many characters in long conversations; a press-to-view
  portrait+description exists but players wanted it always attached (§16).
- **Take (Death's Door):** nameplate-only *can* be elegant and complete when speakers are
  few, visually distinct, on-screen, and lines are economical — exactly Chapter 1's shape if
  staging (`55`) holds. Panel-never-covers-speaker is a staging rule worth keeping in all
  options.
- **Take (the complaint):** nameplate-only fails by *cast size and scene length*, not by
  taste. 29 named characters across 12 chapters with 3–4-speaker scenes is precisely the
  failure condition. Chapter 1 can pass portrait-less; the full game probably cannot rely on
  it alone — which is why the proof (§0) runs during Chapter 1 instead of after Chapter 3.
- **Reject:** press-to-view portrait as a compromise. It costs the art anyway and hides it
  behind a button during the exact moment of confusion. Either the face is attached to the
  line or it doesn't exist.

### 3.5 Fire Emblem: Three Houses — 2D portrait beside 3D model → warning for B/C/D

- `[Sourced]` Dialogue shows 2D illustrated portraits next to cel-shaded 3D models in plain
  environments; at least some players felt pulled between the two registers, unsure where to
  focus; portrait expression changes exist but were perceived as sparse, with budget visibly
  moved into animating 3D models; faces wished more expressive in both registers (§16).
- **Take:** the warning. Two face registers (drawn bust + 3D model) compete; whichever is
  more expressive wins attention and makes the other look dead. Eclipsia's iso model face is
  deliberately minimal (`31`), so an expressive drawn bust *will* become the "real" face —
  that must be a chosen identity decision (Neonyne verdict), not a side effect. It also
  means model quality and portrait quality cannot be budgeted independently forever.
- **Adapt:** if B is adopted, keep the in-world speaker visible but subordinate during T2+
  (dim/bias per `55`), so the eye has one face to read. If D is adopted, there is one
  register by construction — D's strongest argument (§4).
- **Reject:** paying for both registers at full expression depth (animated 3D faces *and*
  drawn sets). Pick one emotion carrier; the other stays simple. For Eclipsia that means:
  portraits carry emotion, bodies carry posture/emote (`55` §11) — never facial animation on
  iso models.

## 4. Decision matrix — the five options priced honestly

Scoring [Proposal]: ● strong · ◐ workable · ○ weak. Costs are per named character for the §5
major set (8 frames) unless stated; full maths in §10. "Family risk" = risk of breaking
one-style-family across cast + world (`30` P2, `31` §7).

| Criterion | A none/nameplate | B pixel busts | C painted busts | D 3D model renders | E in-world only (`55`) |
|---|---|---|---|---|---|
| Speaker ID speed | ◐ name read | ● face+name | ● face+name | ● face+name | ◐ facing/marks |
| Emotion (text-only) | ○ words only | ● counted set | ● richest | ◐ pose/light, weak face | ◐ body emote |
| Elyra identity seen | ○ iso only | ● bob/red/halo | ● most striking | ◐ model-dependent | ○ iso only |
| Family consistency | ● nothing to drift | ◐ second family, templated | ○ second family, freehand | ● same model/costume | ● same world |
| Cost / major char | ~0 | medium (§10) | high, 3–5× B | low *after* model+face | staging cost (`55`) |
| Cost × 29 named | ~0 | high but countable | prohibitive | low marginal, high upfront | per-scene, not per-face |
| Phone text space | ● full width | ◐ box-height bust | ○ wants to be big | ◐ box-height bust | ● full width |
| Runtime/perf | ● | ● atlas quads | ◐ big textures | ● offline / ○ live viewport | ● |
| Blocked by | nothing | identity verdict + proof | verdict + budget | final models + face budget | nothing |
| Failure mode | who-is-who at cast scale | drift/samey faces | drift + cost blowout | dead/uncanny close-up | flat turns, covered speaker |

Reading the matrix [Proposal]:

- **A and E are the same ship** (box + staging) viewed from UI and scene sides; they are
  listed separately because `16` owns A and `55` owns E, and either alone is incomplete. A+E
  is the Chapter 1 baseline and the permanent fallback in every option — portrait code
  already degrades to it (§1). Even if B is adopted, T0/T1, crowd, and missing-asset cases
  stay A+E.
- **B is the only adoptable portrait route** at Eclipsia's scale: pixel language rhymes with
  pixel textures, counted sets bound the cost, Stardew/CrossCode prove the grammar
  text-only. Its risk is concentrated in one place — face drift across 29 characters — which
  §6's template system exists to control.
- **C is rejected for production** [Proposal]: it maximises both family-clash (`30` §3.4)
  and per-frame cost, wants screen area a phone cannot give, and its quality bar (Hades) is
  a single-artist hand Eclipsia does not have. C remains legal for *one-off* key art outside
  dialogue if Neonyne ever asks — that is not this decision.
- **D is the serious rival**, not a strawman: perfect costume/ identity consistency, cheap
  marginal expressions (pose, head tilt, lighting, shard/halo state), one register (§3.5).
  Its unknowns are upfront: models must be final, and a face designed for iso distance (`31`
  §4.2) may not survive a bust crop — eyes, mouth, hair mass, halo geometry all get judged
  at 10× their design size. D therefore cannot be chosen on paper; it must be *rendered and
  looked at*, which is why the §0 proof builds D alongside B. D sub-options: **D-offline**
  (Blender renders → atlas, §7.4; recommended form) vs **D-live** (SubViewport in UI; §8.3 —
  extra render pass, duplicate scene/lighting, rejected unless animated portraits are
  explicitly wanted).
- **Hybrid trap to refuse:** B for Elyra only, A for everyone else. It spends the family
  risk, teaches players to expect faces, then withholds them for the cast they must learn —
  and makes Elyra look imported from another game. Tiering by class (§5) is the controlled
  version of this instinct; hero-only is not.

## 5. Expression sets, counted per character class [Proposal]

Adapted from Stardew's fixed-order grammar (§3.3), renamed for Eclipsia's register.
**Neutral is the default for every line**; writers tag a non-neutral expression only where
the turn matters (`13` owns the words; the tag vocabulary below is this file's proposed
interface). An untagged or missing expression falls back to neutral — never to a
placeholder, never to another character.

**Core vocabulary (closed set — adding a term is a decision, not a ticket):** `neutral` ·
`warm` (smile/gratitude/relief) · `hurt` (pain/grief, incl. Elyra self-damage cost) ·
`determined` (resolve/ defiance) · `angry` · `afraid` (fear/shock) · `sad` (quiet sorrow,
distinct from hurt) · `unique` (one character-specific face: Maren's wry healer look, Nia's
food joy, a god's inhuman calm) · `corrupted` (story-state variant, named exceptions only) ·
`masked/hooded` (identity-hidden state where canon needs it).

| Class | Who | Set | Frames | Rationale |
|---|---|---|---|---|
| Hero | Elyra | neutral, warm, hurt, determined, afraid, sad, unique, corrupted* | **8** | Most lines, arc carrier; *corrupted only if canon/story approves — identity gate |
| Companion / major named | Nia, Maren, Selene-class | neutral, warm, hurt, determined, angry, sad, unique | **7** | Recurring across chapters; one slot below hero |
| Chapter named | Named, mainly one chapter | neutral, warm, determined/angry, sad/hurt, unique | **5** | Turns covered, no full vocabulary |
| Boss / god / antagonist | Bosses, lesser gods, entity-adjacent | neutral, determined, angry, hurt, unique (+corrupted if canon) | **5–6** | Menace + defeat; warmth usually wrong |
| Functional NPC | Shopkeeper/smith/healer roles (`31` §7.2) | neutral, warm | **2** | Role read; or nameplate-only if lines are pure service |
| Crowd / villager | Modular-kit townsfolk | — | **0** | Nameplate + motif chip (§9); portraits here are pure tax |
| Narrator / system / stage direction | Non-character text | — | **0** | Portrait-free always (`55` §7.3) |

Rules that keep the count honest:

1. **Count frames, not characters, in every ticket.** "Add Selene" means 7 frames + parade +
  QC. §10 totals the cast this way.
2. **Expression ≠ outfit/state.** Hood up/down, corrupted arm, chapter costume change,
  injury bandage: each is a *second set* unless drawn as a layer (§6.3). Default: no outfit
  variants in Chapter 1; story-state variants need canon + identity approval.
3. **Writers spend from the set; they do not invent faces per line.** If a scene needs a
  face outside the set, either the line is rewritten to a covered turn (`13`) or the set
  grows by decision with cost recorded. Silent per-line face requests are how 8 becomes 20.
4. **Blink/mouth animation: no** [Proposal]. Still faces, swapped on line change (`55` §11:
  expression changes on line, not mid-typewriter, except authored shock beat). Animated
  mouths imply voice timing Eclipsia does not have and multiply frames. A 2-frame blink
  overlay is the only permitted motion, and only if the proof shows stills feel dead —
  decide from evidence.
5. **Facing:** all busts three-quarter toward screen centre/text [Proposal]; Elyra and
  interlocutor mirror by side if layout ever puts portraits on both sides (`16` decides
  layout). One facing per character, flipped in engine — never redrawn mirrored, or
  asymmetric identity (ear units, scarf, corrupted arm) flips wrongly. `[Verify]` flip vs
  asymmetry per character.
6. **Chapter growth:** new chapter = new chapter-named sets (5 ea.) + at most 1–2 new
  expressions for returning majors, by decision. Returning characters do not get a fresh
  full set per chapter.

Worked cast maths [Proposal, replace class counts with counted cast before production]: if
29 named split as 1 hero ×8 + 6 major ×7 + 14 chapter-named ×5 + 8 boss/god ×5 = 8+42+70+40
= **160 frames** for the full named cast, plus functional NPCs at 2 each. That number — 160
consistent faces — is the real size of "adopt portraits". Chapter 1's slice of it is §11.

## 6. Consistency system across the cast [Proposal]

The hard rule is one style family [Canon]. Portraits pass or fail as a *set* (`30` §9.1
family rule: invariant / variable / exceptional / prohibited stated before production). No
portrait is approved alone.

### 6.1 Invariants (every bust, every expression)

- **Template geometry:** one canvas, one crop (head + shoulders + motif prop edge), eye line
  at fixed height, head height within a narrow band per class (hero/major slightly larger),
  chin/shoulder anchors fixed. Expressions move brows/eyes/mouth/head-tilt only — skull,
  hair mass and costume do not redraw per expression.
- **Face construction:** one eye shape family, one nose/mouth shorthand, one line weight (or
  pixel cluster size), one shading ramp step count (3–5 values, hue-shifted shadows, per
  `30` §3.2). Age/character varies *within* the construction, never by changing construction
  — that is the difference between a cast and a collage.
- **Palette:** colours sampled from the character's `31` cast-matrix slot and `30` colour
  law; skin/hair ramps shared across cast with per-character hue, not per-character
  invention. Elyra protection (`31` §6) applies at bust size with extra force: no white bob
  + purple scarf + red eyes on anyone else; white crystal, gold halo shapes remain
  Elyra/divine vocabulary.
- **Light:** one key direction matching world logic (`30` §6), neutral background or
  transparent over the `16` panel — never baked scene backgrounds, sunset washes, or
  per-character glow. Background plate/frame is UI (`16`/`51`), identical for all.
- **Silhouette inside the bust:** hair/headwear mass + shoulder/ scarf/cloak shape must
  identify the character in black fill at display size (`31` Read 1 applied to the bust). If
  two busts black-fill to the same shape, redesign hair/shoulders — do not add detail.

### 6.2 Variable / exceptional / prohibited

- **Variable:** hair shape/colour (inside law), skin tone, age marks, motif prop at crop
  edge, faction trait (`31` §7.1: guard helmet/navy, healer soft layers, church structure),
  expression intensity tuned to personality (CrossCode lesson).
- **Exceptional (named, recorded):** gods/entity-adjacent may break proportion/eye
  construction for inhuman register; corrupted variants may break symmetry. Each exception
  is listed on the character sheet (`31` §9) with reason — unlisted exceptions are drift.
- **Prohibited:** smooth airbrush gradients (C-language), photographic detail, per-character
  outline styles, baked directional sunset, saturated purple/red/white outside law, blue
  outfit on Elyra, placeholder/greybox faces shipped as progress [Canon direction].

### 6.3 Production structure that prevents drift

- **Base + face layers:** each character = one locked base (hair, costume, shoulders) +
  expression layer(s) (brows/eyes/mouth/tilt marks) + optional state layer (bandage,
  corruption veins, hood). Expressions are drawn *on* the base, never as fresh portraits.
  This is the single biggest cost/consistency lever in §10: frame 2–8 cost a fraction of
  frame 1.
- **Cast parade sheet:** all busts at display size, neutral row + expression grid, greyscale
  + black-fill variants, updated in the same change as any new character (mirrors `31` §5.8
  parade and `30` §9.3 line-up). No parade, no verdict request.
- **Reference governance (`30` §8):** portrait reference board = constraints with pictures
  (template, ramp, do/don't pairs), never "make it like Hades". External faces are never
  traced/copied; style references inform construction rules only.
- **Versioning:** base locked after identity verdict; expression additions append, never
  silently redraw approved frames. A redraw of an approved base re-triggers parade + verdict
  for that character. File naming in §7.5.

## 7. Production pipeline per option

Tools named are proposals, NOT INSTALLED locally (local: Blazium + Blender + Git LFS only): Krita (painting), Inkscape (vector
masters for frames/chips, per `51`), Blender (models/renders). No paid assets/APIs. Deleted
tools stay deleted (`BOUNDARIES` rule 7) — no route below needs one.

### 7.1 Option A/E — nameplate + staging (baseline, build now)

No portrait pipeline. Work is `16` nameplate/motif-chip UI + `55` staging marks/facing + §9
speaker-ID system. Cost is already in those Playbooks' budgets; this file adds only the §9
checklist.

### 7.2 Option B — pixel busts (Krita) [Proposal]

1. **Template first:** canvas 128×128 source (display ~192–240 px in box, §8; source below
  display size with nearest-neighbour upscale keeps texels deliberate — `[Verify]` integer
  scale on device, §13). Guides: eye line, head band, shoulder line, safe crop. One template
  file, all characters.
2. **Silhouette → colour block → face**, in `31` §3 order, at display size first (draw big,
  judge small — thumbnail test before detail). Pixel clusters, limited ramp (§6.1), no
  anti-aliased smooth edges inside the bust; alpha edge binary.
3. **Base lock, then expression layers** (§6.3). Export each frame flattened PNG from
  layered Krita source; source kept, PNGs generated, never hand-edited after export (mirrors
  `51` §8).
4. **Parade + tests** (§6.3, §13) before the set is called done. Maker checks first; Neonyne
  verdict on identity/look only.

### 7.3 Option C — painted busts (Krita) — priced, not recommended

512×512+ source, freehand construction per character, expression = substantial repaint (no
base+layer shortcut at painted fidelity), colour-managed export, downscale sharpening per
frame. Pipeline is simple; the cost is the painting itself and the consistency review loop.
§10 prices it so the rejection is numeric, not aesthetic.

### 7.4 Option D — 3D model renders (Blender, offline) [Proposal]

1. **Prerequisite:** final model + costume per character (`31` verdict passed) and a
  face-budget decision: what eyes/mouth/ brows exist at bust crop — texture-painted
  features, geometry, or shape keys. Without this, D renders a mannequin.
2. **Portrait scene (one, reused):** fixed camera (focal length, three-quarter angle, crop
  matching §6.1 template), fixed 3-point lighting rig matching `30` §6 logic, transparent
  background, neutral backdrop plate added in UI, not in render.
3. **Expression = pose + features:** head tilt/turn, shoulder language, shard/halo state for
  Elyra, texture/shape-key swaps for brows/eyes/mouth if built. Render each frame 384×384,
  downscale to atlas size; pixel-texture read must survive — render filter/denoise settings
  recorded, `[Verify]` against in-game material look so bust and world agree.
4. **Re-render discipline:** model/costume change = re-render that character's set (cheap,
  scripted) + parade re-check. This is D's hidden virtue: consistency is regenerated, not
  repainted.
5. Inkscape's role in B/D is frames, nameplate ornament and motif chips (`51` masters →
  PNG), never faces. Vector faces would be a third family and are rejected.

### 7.5 Naming, manifest, atlas, import [Proposal]

- Naming: `portrait_<charid>_<expression>.png` (e.g. `portrait_elyra_neutral.png`); charid =
  stable dialogue speaker ID (`13` §7 ID law — never rename/reuse). State variants suffix
  the state: `portrait_maren_neutral_corruptarm.png` only where canon-approved. No
  `final_v3` names (`51` §8).
- Manifest (data, `56` owns schema generally): speaker ID → expression → atlas region, plus
  fallback chain (expression → neutral → nameplate-only). Dialogue data tags expression per
  line optionally; untagged = neutral. Validator must fail on unknown speaker/expression
  (extends `13` §7 checks).
- Atlas: one portrait atlas per chapter cast slice (load with chapter, unload after —
  streaming is `20`), padded regions (≥4 px, more if mipmapped/linear — `51` §7.4 lesson),
  power-of- two pages. Memory maths: 128×128 RGBA frame = 64 KB raw; 160-frame full cast ≈
  10 MB raw before compression/mips; Chapter 1 slice (§11, ~36 frames) ≈ 2.3 MB. Against
  `16`'s ≤32 MB total UI texture budget (icons+panels+portraits) this is affordable *if*
  icons/panels hold their share — `[Verify]` in build, stricter budget wins (`BOUNDARIES`
  rule 5).
- Import: lossless for pixel busts, mipmaps off or nearest-mipmap per `30` §3.2 single
  game-wide choice `[Verify in Blazium]`, fix-alpha-border on, no VRAM/ASTC on small pixel
  atlases (`BOUNDARIES` compression rule). Painted/render frames: lossless or ASTC only on
  proof of no banding at display size.
- Runtime: `TextureRect`/`AtlasTexture` quads in the dialogue CanvasLayer (`16` §11.4); swap
  texture on line change; no per-frame allocation; portrait-less layout is the same scene
  with the slot hidden and text reflowing (§8).

## 8. Dialogue UI integration (interface to `16`; layout is `16`'s)

This section states portrait-side requirements only. Box geometry, typography, touch targets
and scaling are decided in `16`/`29`; staging visibility is `55`. If `16` and this section
disagree, `16` wins layout and this file is corrected.

1. **Size [Proposal]:** bust height = dialogue box height (~28% screen height max, `16` §6),
  roughly square crop, left slot, nameplate above/overlapping box edge per `16`. On a
  1920×1080 design frame that is ≈240–300 px tall before safe-area margins; judge all proof
  art at that size on a phone, never at source size on a monitor.
2. **Text never pays for the face:** line length 45–70 chars, max 3 lines, dialogue body
  size floor (`16` §6/§9) hold *with* portrait shown. If both cannot fit at narrowest
  aspect, portrait shrinks or hides for that layout — text does not (`55` §7.3). `[Verify]`
  at tall-phone ratios and UI scale extremes.
3. **One face at a time** [Proposal]: current speaker only. Two-bust face-off layouts double
  width cost and split focus (§3.5); previous speaker is remembered via nameplate/log (`16`
  log is speaker-labelled). Off-screen/unknown speakers: no portrait until identity is
  revealed in story — a portrait must never spoil a reveal (`13` reveal ledger governs
  timing).
4. **Tier rule [Proposal]:** T0 bark = no portrait (bubble/chip); T1 talk-in-place =
  portrait optional, default on for named cast if B/D adopted; T2/T3/T4 = portrait on for
  named cast. Crowd/ functional service talk stays nameplate-only (§5). Tier definitions are
  `55` §2; this file only maps faces onto them.
5. **Transitions:** hard swap or ≤120 ms fade on speaker/expression change [Proposal]; no
  slide-in theatrics per line, no bounce. Expression change lands with the new line, not
  mid-typewriter (`55` §11), authored shock beat excepted.
6. **Reuse surfaces:** journal/codex character entries, party/ companion screen, dialogue
  log thumbnails reuse the neutral bust (Hades one-asset lesson, §3.1). No separate menu
  faces. Launcher/store identity is `51` §10, not a portrait crop.
7. **D-live warning:** a live `SubViewport` portrait is an extra render pass with its own
  camera/scene/lighting; update modes (`UPDATE_ONCE`/`WHEN_VISIBLE`/`ALWAYS`) trade
  freshness against cost, and container visibility switches behaviour [Sourced, §16].
  Offline atlas (D-offline/B) costs one quad. D-live is justified only by animated
  portraits, which §5 rejects — do not build it speculatively. `[Verify]` any exception in
  Blazium on device.

## 9. Speaker identification without portraits [Proposal]

Required in **all** options (fallback + T0/T1 + crowd), and the whole system if A+E is
chosen permanently. Layers, cheapest first; no single layer carries identity alone, never
colour alone:

1. **Nameplate always:** speaker name (+ epithet on first meetings, "Maren Holt, travelling
  healer") in gold on navy (`16` §6), visible for every box including consecutive
  same-speaker lines. Unknown speaker = "???"-style honest label per `13` reveal rules,
  never a guessed name.
2. **Motif chip:** small faction/role glyph beside the nameplate (healer bowl, guard
  cross-on-navy, sanctuary diamond, corruption shard-break) drawn under `51` icon rules —
  shape + colour, reads in greyscale, one chip per faction/role, not per person.
3. **Staging agreement (`55` §5):** speaker faces Elyra/camera-cheat, stands in middle band,
  never behind the box; camera biases to speaker midpoint; shard `attend` state points
  Elyra's attention at the speaker; non-speakers still, dimmed, or cleared.
4. **Bubble/box anchoring for T0:** bark bubble tails/offset toward the speaker's head,
  surviving iso depth sort, max 2 simultaneous (`55` §4.2) — position identifies where
  nameplate cannot.
5. **Voice on the page (`13` §3.2):** voice pillars, sentence length, vocabulary in/out;
  cover-the-names test passes before staging is blamed. Distinct voices are identification
  that costs no art.
6. **Log/recap:** speaker-labelled dialogue log (`16` §6) and journal recap (`13`) repair
  any momentary confusion after the fact; missing a line never means missing who said it.
7. **First-meeting discipline:** introduce named speakers on-screen, in T1/T2, with epithet
  + motif + a line only they could say, before using them in 3–4-speaker scenes. Most "who
  is talking?" failures are introduction failures, not portrait absence.

If playtest still shows who-is-who confusion *with* all seven layers working, that is
measured evidence for adopting B — record it as such (§13 G5) instead of arguing from taste.

## 10. Cost per character and per chapter [Proposal estimates]

Agent-studio hours, maker time only; independent QC + verdict loops add ~30–50% [Proposal].
These are planning estimates to be replaced by timed proof data (§11) — never quote as
measured fact. Base+layer structure (§6.3) is assumed for B; freehand-per-frame roughly
doubles B and is prohibited by §6 anyway.

| Route | First frame (base+neutral) | Each extra expression | Major set (7–8 fr.) | Chapter-named (5 fr.) |
|---|---|---|---|---|
| B pixel bust | 2–4 h | 0.4–0.8 h | **~5–9 h** | **~3.5–7 h** |
| C painted bust | 6–12 h | 2–4 h | **~18–40 h** | **~14–28 h** |
| D model render | model/face upfront* | 0.2–0.5 h (pose/render/QC) | **~2–4 h** marginal | **~1.5–3 h** marginal |
| A/E nameplate | — | — | **0** (in `16`/`55`) | **0** |

*D upfront [Proposal]: portrait scene/rig once (~4–8 h) + face- budget work per character if
features must be built (unknown until models are final — could be 0 h if texture faces
suffice, or 4–10 h/character if shape keys/geometry are needed). D's table row is
meaningless until the proof renders a real model.

Cast totals at §5's worked split (160 frames) [Proposal]: B ≈ 1×8h + 6×7h + 14×5h + 8×5h ≈
**110–190 h** maker time for the full named cast, spread across chapters as characters are
introduced — never as one upfront block. C ≈ **400–800 h**, which is the numeric form of
§3.1's rejection. D marginal ≈ **50–90 h** plus upfront unknowns. A/E = 0 portrait hours
forever.

Per-chapter steady state after Chapter 1 [Proposal]: each chapter introducing ~3–5
chapter-named + 1 boss/god costs B ≈ **15–35 h**, plus 0–2 returning-major expressions (~1
h). That is the recurring tax to weigh against a chapter's total art budget — affordable if
portraits are the emotion carrier, wasteful if scenes stay short and staging carries them.
Writing cost is near-zero (optional expression tag per line, `13`); staging cost unchanged
(`55`); validator/atlas tooling one-off ~4–8 h [Proposal].

Hidden costs, named so they cannot ambush: identity verdict loops per character (Neonyne
time is the scarcest resource — batch parades, never per-frame asks); redraws when
costume/model changes (B: repaint base; D: re-render); state variants (§5 rule 2);
codex/journal reuse integration; proof/QC captures per set. Opportunity cost is real:
110–190 B-hours is towns, enemies, or combat polish not made. The decision is *portraits vs
that*, not portraits vs nothing.

## 11. Chapter 1 minimal scope [Proposal]

Chapter 1 must not wait for portraits. Minimal scope, in order:

1. **Ship baseline A+E** with §9 layers 1–7. This is complete, shippable dialogue
  presentation for ~838 words / 15 sequences, not a placeholder. Label it honestly as the
  chosen Chapter 1 presentation unless/until the verdict adopts portraits.
2. **Count the actual speakers** from dialogue data `[Verify, §1]` and record lines/speaker.
  If a named speaker has <3 lines in Chapter 1, they are nameplate-only in Chapter 1
  whatever is adopted — faces follow line weight.
3. **Proof set (the only portrait art authorised by this file's recommendation):** Elyra,
  Nia, Maren × neutral/warm/hurt-or- determined/unique = 12 frames as B pixel busts + same
  12 as D-offline renders (if models are renderable; if not, B-only proof + D deferred with
  reason recorded). Same template, same crop, same dialogue-box mock at phone size, parade
  sheet + greyscale/black-fill. Time every frame — proof replaces §10 estimates with
  measured costs.
4. **Verdict ask (one digest, §14 options):** adopt B / adopt D / stay A+E / defer to
  Chapter 2 with A+E meanwhile. Show proof in real dialogue context (Second Bowl warmth,
  naming scene, boss intro) — internal real-renderer captures; sent to Neonyne because this
  is an explicit look/identity verdict ask, per master-directive screenshot rules.
5. **If B adopted:** Chapter 1 production set = speaking named cast only, §5 counts, T2+
  first, T1 named second, functional/crowd never. Worked example at 7 speakers (1 hero 8 + 2
  major 7 + 4 chapter 5 = 42 frames) ≈ **30–55 h** maker [Proposal] — schedule it *after*
  Chapter 1 gameplay/world critical path, or explicitly trade scope for it in the roadmap
  (`10` owns). If D adopted: same sets, D pipeline, face-budget ticket first. If A+E chosen:
  delete proof frames from production paths (keep parade as decision record), close this
  file as decided, invest saved hours in staging/emotes (`55` §11).
6. **Never in Chapter 1:** painted busts, outfit/seasonal variants, animated mouths/blinks
  (unless proof demands), crowd portraits, hero-only portraits, D-live SubViewport,
  portrait-dependent story beats (a reveal that only works if a face is shown).

## 12. Identity gate note [Canon]

Portrait look is identity. Elyra's locked elements [Canon, header] must survive the bust
crop recognisably — white bob mass, red eyes/ gems, gold halo + ear units, purple scarf,
black cloak/armour — and any bust that drifts her (blue tones, hood up by default, missing
halo, generic anime face) fails regardless of craft. Named-cast busts are look/identity
verdicts for Neonyne, batched as parades (§6.3), after maker checks pass (`30` §10.1:
Neonyne judges "is this Eclipsia?", not texel counts). Asset-final status remains
independent QC, makers never self-QC [Canon process]. Adopting/rejecting portraits at all,
choosing B vs D, and any corrupted/masked Elyra variant are Neonyne decisions — agents
research, prove, and recommend; they do not canonise by producing. Conversely, once Neonyne
decides, the decision is recorded here with date/evidence and §14 closes; re-litigating per
character is drift.

## 13. QC gates — all NOT RUN

PASS requires evidence (capture/parade/device result) attached to the ticket; maker
confidence is not evidence (`58` owns verdict system; this table is the portrait slice).

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| G1 Proof parade | Elyra/Nia/Maren B vs D, display size, greyscale+black-fill | Parade sheet + timed costs | NOT RUN |
| G2 Identity | Elyra locked elements read in bust; no protection-rule breach (`31` §6) | Parade + Neonyne verdict | NOT RUN |
| G3 Phone readability | Bust + 3-line box at narrowest aspect, UI scale extremes, text floor held | Device captures | NOT RUN |
| G4 Family | Busts beside iso cast/world capture; one family, no register clash (§3.5) | Line-up capture | NOT RUN |
| G5 Speaker ID | Playtest: who spoke + what turn, with/without portraits (§9) | Playtest record | NOT RUN |
| G6 Expression read | Each expression named correctly at display size, shuffled | Blind-sort record | NOT RUN |
| G7 Atlas/import | Padding bleed, filter choice, memory vs `16` UI budget, fallback chain | Build report | NOT RUN |
| G8 Data validation | Unknown speaker/expression fails; untagged = neutral; reveal timing safe | Validator output | NOT RUN |
| G9 Cost truth | §10 estimates replaced by proof timings; chapter tax re-approved | Timed proof log | NOT RUN |

## 14. Open decisions — exact asks for Neonyne

1. **Portraits at all?** Options: (i) stay A+E nameplate+staging, (ii) adopt after proof,
  (iii) defer decision to Chapter 2. Recommendation [Proposal]: (ii) proof now, decide on
  evidence; Chapter 1 ships A+E either way.
2. **If adopted, B pixel busts or D model renders?** Decider: §11 proof parade at phone size
  + measured costs. Recommendation: B unless D's proof clearly matches identity *and*
  emotion.
3. **Tier scope:** named T2+ only, or named T1+T2+? Recommendation: T2+ first, extend to T1
  only if G5 shows confusion there.
4. **Expression counts:** §5 sets (8/7/5/2/0) or smaller (6/5/4/0/0)? Recommendation: §5 for
  hero/major, smaller is acceptable if proof timings blow §10.
5. **Elyra corrupted/masked variants:** exist or never? Identity gate; default never until
  story explicitly needs one.
6. **Blink/idle motion:** stills only (recommended) or blink overlay if proof feels dead?

## 15. Anti-patterns and checklist

Anti-patterns (review flags):

1. **Portrait as placeholder.** Greybox/silhouette faces shipped "until art lands" — teaches
  players to ignore the slot; use honest nameplate-only instead [Canon: no placeholders].
2. **Hero-only faces.** §4 hybrid trap; tier by class or not at all.
3. **Freehand expression sets.** Redrawing the whole bust per expression — drift + double
  cost; base+layers (§6.3) or stop.
4. **Samey cast / different-game cast.** Mirror failures of the family rule; parade test
  catches both, alone-approval catches neither.
5. **Portrait eats the text.** Big beautiful bust, tiny cramped lines on a phone —
  shrink/hide portrait first (`55` §7.3).
6. **Face spoils reveal.** Portrait/nameplate reveals identity the story is withholding
  (`13` ledger) — honest unknown state.
7. **Expression inflation.** Per-line bespoke faces, outfit sets, seasonal variants — closed
  vocabulary (§5) or cost explodes.
8. **Two registers at full depth.** Animated 3D faces *and* drawn sets (§3.5) — one emotion
  carrier, bodies do posture.
9. **D-live by default.** SubViewport render pass for still faces (§8.7) — offline atlas
  unless animation is decided.
10. **Deciding by production.** Making 160 frames then asking —
    proof (24 frames) → verdict → production, in that order.

Checklist (per character set, if adopted):

- [ ] Speaker counted in dialogue data; class + set size from §5
- [ ] Cast matrix slot checked (`31` §7.3); Elyra protection checked
- [ ] Template/crop/eye-line obeyed; black-fill ID at display size
- [ ] Base locked before expressions; expressions as layers
- [ ] Palette sampled from law/matrix; ramp + light direction shared
- [ ] Parade updated (neutral + grid + greyscale + black-fill)
- [ ] In-box phone capture: text floor held, nameplate visible
- [ ] Naming/manifest/atlas/import per §7.5; fallback verified
- [ ] Maker checks recorded; independent QC; Neonyne identity verdict
- [ ] Timings logged; §10 estimates updated with measured cost

## 16. Sources (verbatim URLs; internal files by number)

Reference games / systems:

- Hades portraits, per-character hue identity, portrait-as-icon reuse:
  https://teemo.dev/game-design/hades/systems/narrative-theme-and-worldbuilding/
- Hades portrait detail/personality reading:
  https://www.polygon.com/2020/11/16/21563033/hades-supergiant-games-erotic-power-play
- CrossCode text-only dialogue, expression variety:
  https://rpgamer.com/review/crosscode-review/
- CrossCode portrait expressions per character:
  https://rpgamer.com/review/crosscode-review-2/
- CrossCode mute protagonist carried by portrait expressions:
  https://medium.com/@marco.bortoluzzi89/crosscode-a-review-e62c31cb8598
- Stardew Valley standard six expressions, inline selection, inconsistency (four for some):
  https://stardew-wiki-mirror.vercel.app/Modding:Dialogue
- Stardew Valley 64×64 portrait frames, six-frame sheet, still-face vocabulary:
  https://teemo.dev/game-design/stardew-valley/systems/visual-style-and-art-direction/
- Death's Door nameplate-only panel, speaker visible, dock logic:
  https://playcraft.space/gallery/death-s-door/dialogue-steadhone-gravedigger-ahh/
- Death's Door panel re-docking clear of speaker:
  https://playcraft.space/gallery/death-s-door/dialogue-vaga-just-relaxing/
- No-portrait who-is-talking complaint (Triangle Strategy lineage):
  https://www.resetera.com/threads/triangle-strategy-hd-2d-srpg-from-the-creators-of-octopath-traveler-announced-for-nintendo-switch-in-2022-demo-available-now.380220/page-22
- Fire Emblem: Three Houses 2D portrait beside 3D model, register competition:
  https://www.twincanine.com/2022/04/07/fire-emblem-three-houses-part-1/
- Fire Emblem: Three Houses portrait expression sparsity discussion:
  https://www.resetera.com/threads/new-fire-emblem-three-houses-famitsu-info.113317/page-26

Engine (Godot upstream — strong prior, `[Verify]` in Blazium):

- SubViewport update modes, on-demand portrait refresh:
  https://bugnet.io/blog/fix-godot-viewport-render-target-update-mode
- SubViewport extra render pass, update-mode/resolution cost:
  https://uhiyama-lab.com/en/notes/godot/subviewport-techniques/

Internal: `BOUNDARIES.md` (ownership/precedence), `44` research method + labels, `13`
words/voice/ID law, `16` dialogue UI/layout/ budgets, `30` art direction/colour law/family
rule, `31` character look/cast family/Elyra protection, `51` icons/motif chips/atlas craft,
`55` staging tiers/portrait-slot state. Canon and master directive win over all of the above
on conflict.

*End of Playbook 67 — DECISION-BLOCKED. Next action is the §11
proof + §14 verdict ask, or a recorded decision to stay A+E. Nothing in this file authorises
portrait production.*

> **Crosslink 2026-12-28 Scout5:** Elyra damage-state stages/read owned by 31 §6A; portrait damage = one overlay layer above expression layer (never baked), expression ≠ stage. Gates G31-14…18 NOT RUN.
