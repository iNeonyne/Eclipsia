# 30 — Art Direction Bible: Pillars, Style Lock, Palette, Reference Governance, Concept Art Production (§8A), Concept Art for 3D Models (§8B)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Purpose — what this bible is for, and what it is not; 2. Pillars; 3. The style lock — what "pixel-texture 3D isometric" means here; 4. Palette; 5. Materials; 6. Light; 7. Shape, scale and camera relationship; 8. Reference board governance; 8A. Concept art production — from brief to buildable sheet; 8B. Concept art for 3D models — the easy-to-model sheet. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**,
> pixel-texture style locked for now, **mobile-only Android (no desktop)**,
> Blazium **0.9.149** / Godot + GDScript, Blender models. Elyra: white bob,
> red eyes, gold halo/ear units, purple scarf/lining, black armour
> dress/cloak, skin hands + human body undamaged / robotic internals
> revealed when damaged (Neonyne 2026-12-27), white crystal shards separate.
> Briarford / West is Chapter 1. Canon + master directive win on conflict.
> Publish / spend / identity / device / listening gates need Neonyne's go.
> There is **no separate art-QC gate**: the maker runs the checks in this
> file and Neonyne gives the look verdict.
> Companion files: `31-character-design.md`, `32-environment-storytelling.md`,
> plus the existing shader/lighting, pixel-texture, level and performance
> playbooks in this folder. This file governs *look*; those govern *how*.
> **Labels used everywhere:** `[Sourced]` = documented or measured in an
> external source cited in §14. `[Proposal]` = our starting choice,
> not proven — validate in a real Blazium capture at gameplay zoom on a
> phone-sized frame. `[Canon]` = locked by Neonyne / canon / master
> directive as given in the brief. `[gate]` = a PASS / FAIL / NOT RUN /
> BLOCKED checkpoint. A number with no label is a mistake: fix the label,
> do not quote the number.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns palette law/style lock; the numeric value/saturation/edge bands the town must hold behind Elyra are 04 EF3/EF4/EF5 — this file sets law, 04 sets bands.


## 1. Purpose — what this bible is for, and what it is not

### 1.1 The problem it solves

Eclipsia is made by many agents in parallel, none of whom can see each other's work while making it.
Without a written, checkable look, every agent produces a locally-good asset in a slightly different
game: one cottage is painterly, one is flat low-poly, one banner is navy, the next is royal blue
with a different cross, texel density jumps 4× between a crate and the wall behind it. The result
reads as a collage even when every single asset is fine on its own. That failure mode —
inconsistency, not ugliness — is the one art-direction guides name first: mismatched rendering
styles, texel density and material response make a scene read as assembled from packs, and no amount
of post-processing reconciles five art styles after the fact `[Sourced]` (§14.2). This bible exists
so that:
1. Any agent, starting cold, can make an asset that belongs in Eclipsia without asking what Eclipsia
   looks like.
2. Any reviewer — the maker first, then Neonyne for the look verdict — can hold a finished asset or
   screenshot against a rule and get a yes or a no, not a taste argument. A style guide is judged by
   exactly that test: can you hold a finished asset up against it and get a yes or a no `[Sourced]`
   (§14.1).
3. Disagreements are settled by a pre-agreed tie-breaker (§2.3), not re-argued on every asset. Two
   good rules will eventually contradict each other; if nobody decided in advance which wins, the
   argument happens again on every asset `[Sourced]` (§14.1).

### 1.2 Three documents, three questions — do not merge them

Art-direction writing separates three documents that teams habitually merge into one unreadable file
`[Sourced]` (§14.1):

| Document | Question it answers | Contents | Changes |
|---|---|---|---|
| Vision / pillars | *Why* does the game look like this? | 3–5 pillars + tie-breaker | Almost never |
| Style guide (this file, §3–§7) | *What* should this look like? | Palette, value, material, light, shape, detail floor | Occasionally, with changelog |
| Production spec (companion playbooks) | *How* is it made and delivered? | Budgets, naming, import settings, export | Whenever the pipeline does |

This file deliberately contains the first two and *points at* the third. If a rule here needs a
Blender menu path or an import flag to make sense, it belongs in a production playbook; this file
states the visible result that setting must produce, so the result can be checked in a capture
regardless of how it was achieved.

### 1.3 What this bible is not

- Not a mood board. Pictures without captions are decoration (§8).
- Not a canon document. Story, identity and colour-law *meanings* come from canon; this file turns
  them into visible, checkable rules. If this file and canon disagree, canon wins and this file gets
  fixed `[Canon]`.
- Not permission to publish, spend, or change identity. Those gates need Neonyne's explicit go,
  every time `[Canon]`.
- Not a substitute for looking. Every rule below ends in a capture at real gameplay zoom, in the
  real Blazium renderer, on a phone-sized frame. A Blender viewport render is evidence about the
  model, not about the game.

---

## 2. Pillars

### 2.1 How to write a pillar that can fail an asset

A pillar is a short, opinionated statement that can *reject* work. "Dark, beautiful, hand-crafted"
rejects nothing. "Readable at gameplay zoom: every prop identifiable by silhouette alone in a black
fill" rejects a great deal. Mood-board guidance makes the same point: write pillars with a test
attached, and keep the count low — three is usually the ceiling, five is a wish list, and wish lists
don't reject anything `[Sourced]` (§14.7). Eclipsia carries five below only because two of them
(colour law, mobile readability) are canon/platform locks rather than taste; if a sixth is ever
proposed, one of these must merge or retire. Each pillar below is written as: **statement →
mechanism → test**. Adjectives are translated into shape, value, material, light or motion —
"mechanisms before adjectives" — because an adjective cannot be checked in a screenshot `[Sourced]`
(§14.8).

### 2.2 The five pillars `[Eclipsia proposal, within canon locks]`

**P1 — Readability outranks beauty.** The player must find Elyra, the enemy, the path and the
interactable before anyone notices the palette `[Sourced]` (§14.2). Mechanism: value separation
first, hue second, detail last (§5, §6). Test: greyscale capture at gameplay zoom — Elyra, enemies
and interactables still separate from ground and walls by value alone. If colour is carrying a
distinction that value is not, the asset fails P1 even if it is pretty. **P2 — One world, one
hand.** Every asset shares one shape language, one texel-density tier, one material response family
and one light logic, so a cottage, a banner and Elyra look made by the same studio for the same
game. Mechanism: the style lock (§3) and consistency system (§9). Test: the family line-up — new
asset placed beside three accepted assets at gameplay zoom; a viewer who has never seen the game
should not be able to pick out "the one from a different game." **P3 — Colour means something, and
reserved colours stay reserved.** White, purple, red and navy are not decoration; they are
vocabulary (§4.1). Mechanism: reserved-colour law + per-region palettes that never steal a reserved
hue for scenery. Test: sample the capture — any large white mass that is not
crystal/sanctuary/Elyra's hair, any saturated purple that is not corruption or Elyra's scarf/lining,
any red mass that is not danger/eyes/heraldic cross, fails. Reserved-colour discipline is how
*Hades* keeps its region palettes and god palettes from colliding: the two systems are assigned to
different screen regions and a god colour is never a region colour `[Sourced]` (§14.5). **P4 — Dark
fantasy with volume, never flat, never muddy.** Neonyne has repeatedly rejected flat, grid-like,
blending work. Mechanism: chunky bevelled forms, clear top/side value split under one key light,
contact grounding, strong contrast between touching surfaces (§6, §7). Test: squint test +
black-fill silhouette at gameplay zoom; forms still read as solid objects with a lit top and a
darker side, and no two touching surfaces share the same value. **P5 — Built for a phone screen at
isometric distance.** Mobile-only Android `[Canon]`. Mechanism: enlarged heads/shoulders/ weapons on
characters, detail concentrated where the eye rests, quiet ground, capped detail hierarchy (§6.3,
file 31 §5). Isometric/top-down cameras make characters small and seen from above, so head,
shoulders and weapon are designed bigger and detail is reduced `[Sourced]` (§14.4). Test: capture
shrunk to phone width, viewed at arm's length — the five-second test (§10.3) still passes.

### 2.3 Tie-breaker `[Proposal]`

When pillars conflict, in this order:
1. **Canon / colour law / identity** (P3's reserved meanings, Elyra's locked identity) — never
   traded away for readability or beauty.
2. **Readability** (P1, P5) — a beautiful asset the player cannot parse in combat is a bug, not a
   style choice.
3. **Consistency** (P2) — one hero asset may not break the family to look special; specialness comes
   from silhouette and accent within the system.
4. **Beauty / mood** (P4's atmosphere) — pursued hard, but inside the three constraints above.
   Worked example: a corruption effect that looks gorgeous in saturated white-violet fails at step 1
   (white is crystal/sanctuary) before anyone discusses whether it reads well. A Briarford cottage
   with exquisite weathering that matches the ground value fails at step 2. Record every tie-breaker
   invocation in the asset's notes (§10.4) so the next agent inherits the ruling, not the argument.

---

## 3. The style lock — what "pixel-texture 3D isometric" means here

"Pixel-texture style locked for now" `[Canon]` is a direction, not yet a specification. This section
turns it into checkable terms. Anything here marked proposal must be proven by a Briarford capture
and Neonyne's look verdict before it hardens into lock; until then, treat deviations as experiments
to report, not drift to hide.

### 3.1 Form language

- **Chunky, bevelled, readable masses** `[Proposal]`. Props and architecture are built from
  a small set of large forms with softened edges; thin spikes, hairline trim and needle detail are
  prohibited on ordinary props because they vanish or shimmer at isometric distance. The general
  rule — dominant shapes and proportions stated as a checkable rule, e.g. "chunky, rounded, thick
  trims; no thin spikes on props" — is the standard form for such a lock `[Sourced]` (§14.2).
- **Top / side / front value split.** Every solid object must show at least two, preferably three,
  distinct value planes under the key light (lit top, mid side, darker front/shadow side). This is
  what gives 3D volume in an orthographic view; a single-value object reads as a flat cut-out
  regardless of texture detail `[Proposal]`.
- **Silhouette before surface.** If the black fill does not say what the object is, texture detail
  is not allowed to rescue it. Detail is added only after silhouette, value grouping and colour
  blocking pass — the same order character design uses (§14.3, file 31 §2).
- **Proportions are stylised, not realistic** `[Proposal]`: doors, windows, roofs, tools
  and weapons are enlarged relative to real-world scale where the player must read or use them;
  background architecture may sit closer to real proportion. Exact ratios live in file 31
  (characters) and the level playbook (architecture); this file owns the principle that *readability
  sets proportion, not realism*.

### 3.2 Texture language

- **Pixel textures on 3D forms** `[Canon direction]`: low-resolution albedo textures with visible,
  deliberate texels, nearest-neighbour sampling, no photographic detail, no smooth gradients
  pretending to be pixel art. In Godot/Blazium this means the material's own texture filter must be
  set (the project-level default texture filter is a 2D canvas setting and does not govern 3D
  materials), and mipmaps matter: plain Nearest flickers at distance, Nearest Mipmap is calm far
  away and identical up close in measured tests `[Sourced]` (§14.10). Which of the two Eclipsia
  ships is an open decision (§13) — but it must be *one* choice, applied everywhere, because mixing
  filters is a consistency break visible in a single screenshot.
- **Limited palette per texture** `[Proposal]`: each material texture uses a small set of
  flat colour steps (proposal: 3–5 values per material ramp) with hue-shifted shadows rather than
  black shading. Small hue-shifted palettes — lights toward warm, darks toward cool, shared ramp
  colours — are the classic pixel-art discipline `[Sourced]` (§14.11). Count unique colours in the
  texture as the test; a texture with photographic colour counts fails the lock.
- **No baked directional light in albedo** `[Proposal]`: albedo carries local colour and
  gentle ambient occlusion in crevices, never a painted sun from one side. Baked light fights the
  real key light, breaks day/night, and makes rotated instances disagree with each other. One light
  source per scene, and any asset with baked shading from a second angle is rejected, is the
  standard pillar-test form of this rule `[Sourced]` (§14.7).
- **Texel density tiers** — see §9.2. Density consistency is part of the style lock, not a technical
  nicety: players notice when density jumps, a sharp crate beside a blurry wall `[Sourced]` (§14.6).

### 3.3 Edge and outline language `[Eclipsia proposal — needs verdict]`

Decide once, apply everywhere, and write the decision here when made:
- Option A: no drawn outlines; separation by value contrast + contact shadow + rim/emissive accents
  on actors only.
- Option B: selective dark edge treatment on characters/enemies/ interactables only (geometry,
  shader or texture edge), never on ground or background architecture.
- Option C: full outline pass on everything. Proposal: **B**. Full outlines on ground tiles create
  the visible-grid look Neonyne rejected; no separation at all risks Elyra's black cloak merging
  into dark interiors. Whichever option wins, the test is the same: Elyra in black against the
  darkest Briarford interior and against bright plaza stone must separate by value or edge in both
  captures. Until Neonyne's verdict, this is `NOT RUN`, not assumed (§11).

### 3.4 What is *not* in the style

- Photoreal PBR surfaces, photographic textures, scanned assets.
- Smooth airbrushed gradients, soft painterly blending as the dominant surface language (the
  pixel-texel read must survive at gameplay zoom).
- Neon / saturated "mobile game" candy palette outside reserved accents.
- Anime cel-shading with hard black inlines on every surface, unless §3.3 Option C is explicitly
  chosen and proven.
- Per-asset invented palettes. Colour comes from §4 or it does not ship.
- Placeholder/greybox art left in a scene presented as progress. A blockout is a tool; it is
  labelled blockout, and it is deleted or replaced, never quietly promoted `[Canon direction]`.

---

## 4. Palette

### 4.1 Colour law `[Canon]`

| Colour | Reserved meaning | Allowed elsewhere? |
|---|---|---|
| **White** (bright, near-pure) | Crystal, sanctuary, Elyra's hair/shards | Only as tiny specular/highlight pixels; never a large scenery mass, never corruption, never ordinary cloth/stone at full brightness |
| **Purple** (saturated) | Corruption; Elyra's scarf/lining | Desaturated violet-grey may appear in shadow ramps; saturated purple scenery, clothing or magic that is not corruption is prohibited |
| **Red** (saturated) | Danger, Elyra's eyes/gems, small heraldic cross | Never large cloth/architecture masses; a red roof, red banner field or red enemy body breaks the law (danger telegraphs must own red) |
| **Navy** | Banners / heraldry field (West/Briarford) | Deep blue-grey in shadow and night is fine; navy as a *cloth/banner* colour belongs to heraldry, so random navy clothing dilutes it — use with intent and record it |

Why reservation works: players learn a colour vocabulary only if the vocabulary is closed. *Hades*
assigns region palettes to environments and god palettes to icons/glows/VFX and keeps them from
colliding; where a region colour and a signal colour do collide (red boon glow in crimson Asphodel)
it is the known weak point `[Sourced]` (§14.5). Eclipsia's version: scenery palettes (§4.3) must be
built *around* the four reserved colours, leaving them free to mean something. Elyra is the
deliberate exception that proves the law: she carries white (hair/shards), purple (scarf/lining),
red (eyes) and black/gold in one silhouette, which is precisely why no NPC, enemy or building may
borrow that combination (file 31 §6).

### 4.2 Value structure before hue

- **Ground is compressed and quiet** `[Proposal]`: walkable ground sits in a mid-value band
  with low internal contrast, so actors and props — which use the full value range — pop against it.
  The isometric-tileset version of this budget puts walkable ground at roughly 35–60% value with
  low-to-moderate saturation and no dark internal outlines, while characters/projectiles use 10–95%
  with high accent saturation `[Sourced]` (§14.12). Those percentages are a starting budget to test
  in Briarford captures, not a law; the law is the *separation*: if greyscale cannot separate ground
  / wall / actor, colour adjustments will not save it `[Sourced]` (§14.12).
- **Walls and elevation** sit outside the ground band on at least one face (darker shadow face,
  consistent side), so height reads in greyscale `[Eclipsia proposal, after §14.12]`.
- **Interactables and actors** own the extremes: darkest darks and brightest brights in frame belong
  to things the player acts on, not to decoration `[Proposal]`. Detail hierarchy follows
  the same logic: detail concentrates at eye height and interaction points, plain above `[Sourced]`
  (§14.2) — translated to isometric: detail concentrates at ground-contact, door, stall-counter and
  actor height; rooftops and far walls stay calmer.
- **One accent per scene focus** `[Proposal]`: a composition gets one dominant saturated
  accent (the sanctuary crystal, the banner, the corruption source); everything else supports.
  Colour-script practice uses few colours per scene — four to six — with one accent saved for the
  focus `[Sourced]` (§14.9). Briarford plaza's accent is heraldic navy + small red cross; corruption
  purple must never appear there at all `[Canon]`.

### 4.3 Regional palettes

Each region gets a palette *family* (dominant materials, vegetation, roof/cloth colours, light
temperature) built inside §4.1–§4.2. West / Briarford (Chapter 1) `[Proposal]`:
- Stone: warm grey, mid value, low saturation.
- Timber: mid brown, darker than stone's lit face, lighter than Elyra's cloak.
- Roofs: desaturated slate / weathered thatch — never red, never saturated purple, never white.
- Ground: muted green-brown, compressed band (§4.2), worn paths lighter and warmer where feet
  actually go (file 32).
- Heraldry: navy field, small red cross `[Canon]` — the plaza's one saturated statement.
- Vegetation: desaturated greens; saturated green is not reserved, but candy green breaks P4 and
  fights the reserved accents. Other regions (South, East, North, Center) get their own families
  when their chapters approach; each must differ from West in at least two of: dominant material,
  roof silhouette/colour, vegetation hue, light temperature — while obeying the same colour law.
  Region palettes that differ only by a hue rotation of the same assets read as recolours, the
  environmental version of "every banner looking different" in reverse: sameness where difference
  was promised. Record each region palette as swatches with hex values in this section when
  approved; a palette that exists only in someone's head does not exist.

### 4.4 Colour script per chapter `[Proposal]`

Borrow the film colour script: a strip of small colour keys, one per major beat/place, laid out in
story order, showing dominant hue, value and saturation before production `[Sourced]` (§14.9). For
Chapter 1 the strip might run: battlefield grey-brown → Briarford warm stone/navy → interior amber
lamplight → corruption edge desaturated + purple → sanctuary white/gold. Tests: (a) greyscale strip
still separates the beats by value; (b) no two adjacent beats share the same temperature unless the
story wants sameness; (c) the reserved accents appear only where the law allows. The strip is a
planning tool, not art: five flat rectangles per beat are enough, and it is revised when a beat's
capture disagrees with its key.

### 4.5 Saturation and temperature discipline

- Scenery saturation stays below actor/accent saturation in the same frame `[Proposal]`. If
  a bush is more saturated than Elyra's scarf, the bush is wrong.
- Warm/cool: lit faces warm, shadow faces cool, consistently across the whole game `[Eclipsia
  proposal]`. Hue-shifted ramps (lights toward yellow, darks toward purple-blue, tinted darks
  instead of pure black) are the pixel-art form of this rule `[Sourced]` (§14.11) — with the
  Eclipsia caveat that shadow violet must stay desaturated so it never reads as corruption purple
  (§4.1).
- Night / interior variants are *lighting* states over the same albedo, not repainted textures
  `[Proposal]`, unless a capture proves lighting alone cannot hold readability — in which
  case the variant is recorded as a deliberate exception with its own palette entry.

### 4.6 Palette construction — ramps, not swatch piles `[Proposal]`

A palette is a set of **ramps with jobs**, not a mood board of favourite hexes. Build each
material ramp in OKLCH (equal lightness steps read as equal across hues; HSV "value" does not),
export sRGB, and judge the **lit result in-engine** — sun, ambient, fog and grade are a second
palette transform applied after the texture `[Sourced]` (§14.17). Consequences:

- **One reference lighting rig** for asset approval (neutral midday, file 24 owns the rig). An
  asset approved under a different light has not been approved; it has been re-paletted.
- **Shared value ladder:** every ramp uses the same steps — deep / shadow / base / light /
  accent — so stone, cloth, skin and foliage share value grammar while differing in hue, chroma
  and texture. Ramp length 4–5 steps (3 minimum, 5 for hero detail); saturation peaks mid-ramp;
  ends are tinted, never pure black/white; chroma tapers at both ends or sRGB gamut clipping
  collapses adjacent steps into one `[Sourced]` (§14.17).
- **Hue drift is small and directional:** lights toward yellow, darks toward blue-violet
  (desaturated — §4.1 forbids reading as corruption purple); yellows/oranges darken toward red.
  Neutrals keep a slight temperature; pure grey reads as unfinished next to warm stone.
- **Skin is several ramps, not one darkened:** undertone families (warm / neutral / olive /
  cool-deep), each 4–5 steps. Light skin travels toward yellow-peach; deep skin travels little in
  hue and needs a long value range; the first shadow (terminator) is redder and more saturated
  before deeper shadow cools — blue skin shadow reads dead `[Sourced]` (§14.19). Hair is a 3–4
  step mass with a curved highlight band; even black hair needs blue-black form shading.
- **Clothing variation is not recolouring:** culture/wealth/occupation vary value pattern,
  saturation ceiling and finish (patch, fade, repair) while preserving the value ladder and the
  reserved-colour law. A dye variant that changes the ladder is a new design, not a variant.

### 4.7 Palette budgets and governance `[Proposal]`

Drift ("every banner different") is a governance failure, so budgets are countable:

| Scope | Budget |
|---|---|
| Master library (all regions, all materials) | ~96–128 approved entries |
| One region active set | ~48–64 |
| One character/prop texture | ≤24 colours (character: skin ramp + hair ramp + 2–3 outfit hues + outline ≈ 12–16 `[Sourced]` §14.18) |
| One material ramp | 4–5 steps |

- **Three layers, referenced downward only:** primitive ramps → semantic roles
  (`west/stone/base`, `corruption/emissive`, `ui/text`) → asset use. Assets reference roles,
  never raw hexes, so one ruling propagates everywhere `[Sourced]` (§14.18).
- Every entry carries `region/material/role/step`, a reserved-colour flag (§4.1) and permitted
  contexts. **New colour = replace/merge a near-duplicate or write an exception** with the
  capture that proves the need. Silent additions are how a 64-colour region becomes 300.
- **Automated audit:** texture scan for off-palette pixels (tolerance only for anti-aliasing /
  compression), reserved-colour area fraction per capture, and near-duplicate detection (§4.10).
  The audit is a validator (file 41), not a taste gate — maker checks + Neonyne look verdict
  remain the art decision (file 58 §11A).

### 4.8 Day/night, fog and grade — one transform, not four `[Proposal]`

Night variants are lighting states over the same albedo (§4.5). The failure mode is stacking a
full LUT + coloured lights + fog + grade at full strength until everything is mud. Rules:

- Choose **curves** for sun colour/intensity, ambient, fog colour/density and exposure across
  phases (file 72 owns the clock/phases; file 24 owns implementation); grade is final trim only.
  A dark overlay alone greys pixel art and dims lamps — per-colour time-of-day rows (shadows go
  blue, lamps stay warm, blue-hour intermediate) are the 2D form of the same rule, and emissives
  are exempt `[Sourced]` (§14.20).
- Night **compresses world value range and cools neutrals**; crystal/emissive white and danger
  telegraphs keep their value separation. If night makes the sanctuary crystal merely "a bright
  thing among bright things", night is wrong, not the crystal.
- **Purple-vs-navy is the named night risk:** saturated corruption purple must never merge with
  navy heraldry or night shadow. Separate by value + shape + motion (redundant coding), never
  hue alone. Same for red telegraphs over warm lamplight.
- **Fog has a gameplay ceiling:** fog desaturates and lifts darks, erasing silhouette contrast
  first at screen edges. Cap density/distance inside gameplay space; fog colour follows phase
  (cold blue-grey night, amber dusk) but never lifts the ground into the actor value band (§4.2).

### 4.9 UI palette is a separate system `[Proposal]`

World tokens and UI tokens do not mix. UI gets 6–10 tokens with clear luminance spacing, a
dedicated text token, and contrast measured against the **actual background behind each label**,
not frame average; critical text targets ≥4.5:1, large/secondary ≥3:1 `[Sourced]` (§14.21).

- UI is **exempt from day/night/fog grading** — a HUD that dims at night is a bug with lore.
- Panels: dark desaturated neutrals derived from world materials; text off-white, **not crystal
  white** (§4.1 — white means sanctuary, not "readable").
- Saturated UI colour means state only (danger / interactable / selected). UI purple/red must
  not compete with corruption/danger law: differentiate by panel context, icon shape (file 51)
  and value. Rarity rainbows are banned — no gear, no rarity vocabulary to colour (file 71).
- Test HUD over four worst backgrounds: brightest sanctuary, darkest night, purple corruption,
  red telegraph field.

### 4.10 Palette testing and metrics `[Proposal]`

ΔE2000 measures difference, not legibility: <1 imperceptible, 1–2 barely, 2–3.5 noticeable
side-by-side, >5 clearly different `[Sourced]` (§14.22). Working gates, to calibrate on the
first Briarford set (all `NOT RUN` until then):

- Adjacent ramp steps ΔE2000 ≥6 (steps that merge on a phone are one step with extra cost);
  distinct gameplay meanings ≥12 **plus** a value or shape difference; accidental duplicates
  <3 get merged at audit (§4.7).
- Capture histograms: % pixels above the scenery chroma ceiling (§4.5), reserved-colour area,
  greyscale value distribution at phone-size thumbnail. The greyscale thumbnail is the cheapest
  honest test in this file — if it fails, hue work is decoration on a broken value structure.
- Phone conditions: low/medium/high brightness, vivid vs natural display mode, bright ambient.
  Sunlight collapses mid-luminance distinctions; wide-gamut/OLED oversaturates sRGB and crushes
  near-blacks `[Sourced]` (§14.22). Author to sRGB as the floor; a palette that only works on
  the VM monitor does not work.
- Reference discipline: Hades separates region palettes from per-god signal palettes by screen
  region so they cannot collide; Diablo IV carries regional identity largely by light
  temperature under tonal restraint; Genshin keeps each element's colour consistent across hair,
  cloth, abilities and effects so the system is learnable `[Sourced]` (§14.23). Eclipsia borrows
  the separation and consistency — **not** rainbow-coding: Elyra's shard forms differ by
  silhouette, motion and value (file 70), never by giving each form a saturated hue that spends
  the reserved vocabulary.

---

## 5. Materials

### 5.1 Material families, not per-asset inventions

Define a short list of material families — stone, timber, plaster, thatch/slate, cloth (heraldic /
ordinary), leather, iron/steel, gold, crystal, corruption, skin, hair — each with: albedo ramp (3–5
steps), roughness range, metallic on/off, emissive on/off, and which reserved colours it may carry
`[Proposal]`. New assets pick a family; they do not invent a response. The general
mechanism is material normalisation: clamp roughness and albedo into the bible's ranges via shared
master materials so one parameter change propagates everywhere, instead of fixing assets one by one
`[Sourced]` (§14.2). Starting ranges `[Eclipsia proposal — prove in capture]`:

| Family | Roughness | Metallic | Emissive | Notes |
|---|---|---|---|---|
| Stone / plaster / timber / thatch | High (matte) | 0 | None | No glossy scenery; gloss is a signal |
| Ordinary cloth / leather | High | 0 | None | Heraldic cloth same response, navy/red-cross colours only |
| Iron / steel (mech gloves/boots, tools) | Mid | Yes | None | Dark value; must not merge with black cloak — separate by value or rim |
| Gold (halo, ear units, trim) | Low-mid | Yes | Tiny or none | Small areas only; gold is Elyra/divine vocabulary, not coin-scenery |
| White crystal / sanctuary | Low | 0 | Yes, white | The brightest emissive in frame; nothing else may out-glow it |
| Corruption | Mid, wet-looking | 0 | Yes, purple | Emissive purple + dark mass; never white, never in Briarford plaza `[Canon]` |
| Skin / hair | High | 0 | None | Hair ramps per character sheet (file 31) |

"No roughness below a floor except water/glass; metals only on trims" is the checkable form of this
table in other bibles `[Sourced]` (§14.2); Eclipsia's floor values get written here once the first
Briarford material pass is captured and judged. Until then the table is a proposal with `NOT RUN`
status (§11), and no agent may quote its ranges as locked.

### 5.2 Godot/Blazium material truth

- `StandardMaterial3D` covers the ordinary cases; custom shaders are for where they earn it (actors,
  crystal, corruption, occluders) — every custom feature must be re-tested against fog, light and
  day/night. Godot's PBR setup uses albedo + OpenGL (Y+) normal maps, with roughness/metallic/AO
  optionally packed as ORM (R=AO, G=roughness, B=metallic) `[Sourced]` (§14.13). Whether Eclipsia's
  pixel style uses normal maps at all is an open decision (§13): chunky forms + flat ramps may read
  cleaner without them, and a normal map that fights the texel grid is a consistency break.
- Shared master materials per family (§5.1) beat per-asset material copies. A copied material is a
  future inconsistency with a delay.
- Emissive is a reserved signal, not decoration: white crystal, purple corruption, lamp flame,
  danger telegraph. A glowing window is a lamp statement; a glowing mushroom in Briarford is a
  vocabulary error unless canon says otherwise.

### 5.3 Wear, dirt and age

Wear belongs to storytelling (file 32), but its *amount* is art direction: Briarford is lived-in and
maintained, not ruined; corruption edges are decayed; ancient Center ruins are decayed differently.
Proposal scale `[Proposal]`: 0 = sanctuary/crystal (pristine), 1 = maintained village
(scuffs, worn paths, patched cloth), 2 = frontier/ battlefield (damage, repairs, scavenging), 3 =
ruin/corruption (collapse, overgrowth, purple creep). Every asset brief states its wear level; an
asset at the wrong level fails even if beautifully made, because it tells the wrong story about the
place.

---

## 6. Light

### 6.1 One key light logic

- One directional key (sun) with a consistent direction relative to the isometric camera, one
  ambient/sky fill, one fog colour, one tonemap/ grade per lighting state `[Proposal]`.
  Shared light alone pulls a surprising amount of disparate assets together, and it is the cheapest
  unification step, before palette remaps or remodels `[Sourced]` (§14.2).
- Neutral midday upper-left key for the default Briarford state `[Eclipsia proposal, consistent with
  prior direction]`; sunset/golden grades are *states* for specific beats, never baked into albedo
  (§3.2).
- Shadows must ground actors and props (contact read) without swallowing the ground band (§4.2). A
  shadow darker than Elyra's cloak over half the plaza destroys P1; shadow value is therefore a
  bible number once proven, not a per-scene taste.

### 6.2 Lighting states

Define states as named presets — `briarford_day`, `interior_lamp`, `corruption_edge`, `sanctuary`,
`night` (proposal names) — each with key colour/direction, ambient, fog, grade and which emissives
dominate. Scenes pick a state; they do not hand-tune lights per room. A new state is added to this
section with a capture, or it does not exist. This is the colour script (§4.4) made executable.

### 6.3 Detail hierarchy under light

Detail concentrates where the eye rests: actor height, interaction points, ground contact, doorways,
stall counters. Rooftops, far walls and ground fields stay calm `[Eclipsia proposal, after §14.2]`.
If a capture's busiest area is a roof or a grass field while Elyra stands in a quiet patch,
hierarchy is inverted and the scene fails P1/P5 however rich it looks in a still.

---

## 7. Shape, scale and camera relationship

- The camera is isometric and the screen is a phone `[Canon]`; every proportion decision is judged
  at that zoom on that frame. Work that only reads in a Blender close-up does not read.
- Scale anchors `[Proposal]`: Elyra's height = 1.0 unit of judgement. Door height, stall
  counter, fence, well, banner pole and cottage storey are all specified *relative to Elyra* in
  their briefs, and the family line-up capture (§9.3) includes Elyra standing beside the asset. An
  asset that is "realistic" but makes Elyra look like a child or a giant fails.
- Verticality matters: roofs, poles, trees and towers must create a varied skyline against the
  ground plane, not a flat field of same-height boxes `[Proposal]`. Test: silhouette strip
  of the Briarford skyline at gameplay zoom shows at least three height bands (proposal) with the
  sanctuary/banner landmark tallest in its area.
- Occlusion honesty: tall assets near paths must not hide Elyra or enemies at gameplay zoom. If an
  asset needs a fade/occluder treatment, that is recorded in its brief; "the player can walk behind
  it and guess" is an anti-pattern (§12).

---

## 8. Reference board governance

### 8.1 A board is constraints with pictures attached

A mood/reference board is not a collection; it is a set of constraints with pictures attached. If
someone can look at the board and produce work you reject, the board was decoration. Every reference
gets a reason, every board gets a rule, and every rule gets a test you can run on a finished asset
`[Sourced]` (§14.7). Eclipsia boards therefore obey:
1. **No uncaptioned image.** Each reference carries one line: *Take:* (the mechanism to transfer) /
   *Ignore:* (what must not come with it). Example form: "Tavern interior — Take: beams cutting the
   frame into thirds. Ignore: photoreal soot and bloom; we do not use bloom" `[Sourced]` (§14.7).
2. **Reference-grounded, not reference-copied.** Assign each reference a role (silhouette, palette,
   material, composition, light) and transfer the *mechanism* without reproducing protected identity
   or accidental artifacts `[Sourced]` (§14.8). A reference for "chunky roof massing" does not
   license copying that game's cottage, colours and sign.
3. **Source + exclusion fields.** Each board entry records source, observed quality, the experiment
   it suggests, and the exclusion (what is outside the idea — silhouette, lettering, palette).
   Keeping source notes does not grant permission to reuse artwork; rights are checked separately
   for anything reproduced `[Sourced]` (§14.14). Free/CC0 material only, recoloured/reworked to fit,
   per standing direction.
4. **Do / don't pairs beat walls of "do".** For the five most-likely-to- be-misread traits, show a
   matching negative example; one contrasting pair communicates more than ten aspirational pins
   `[Sourced]` (§14.7). Eclipsia's five proposal pairs: banner heraldry, roof colour, ground noise,
   cloak-vs-interior separation, corruption purple vs shadow violet.
5. **Duplicates are deleted.** If six images share a caption, one stays. Board size proposal: 12–20
   captioned references per board `[Proposal]`; a board nobody can re-read in five minutes
   will not be re-read.
6. **Boards are versioned.** When a pillar, palette or style-lock item changes, affected boards are
   updated in the same change, with the date and reason. A stale board is worse than none: it
   confidently teaches the old game.

### 8.2 Board set `[Proposal]`

| Board | Governs | Must contain |
|---|---|---|
| `REF-look` | Whole-game style lock | 3–5 benchmark games' captures, captioned by mechanism; do/don't pairs |
| `REF-briarford` | West/Ch1 environment | Village massing, roofs, plaza, banner, ground; wear level 1 examples |
| `REF-elyra-cast` | Character family | Elyra identity sheet + cast line-up; silhouette tests (file 31) |
| `REF-corruption` | Corruption/sanctuary contrast | Purple creep, decay, white crystal; plaza exclusion reminder |
| `REF-light` | Lighting states | One capture per state (§6.2) once proven |

Benchmarking at least three reference games for substantial work is standing direction; the board is
where that benchmarking becomes usable instead of evaporating in chat. Benchmarks inform mechanisms;
they never override canon, colour law or Neonyne's verdict.

### 8.3 What references may never do
Override the colour law, import another game's identity, justify a placeholder, or substitute for a capture: the board says what we aimed at, only the Blazium capture says what we made.

## 8A. Concept art production — from brief to buildable sheet

> Ownership: this section owns the *concept process* (stages, variant
> discipline, selection, handoff). Subject rules stay with their owners:
> 31 character/NPC look, 61 enemy roster, 06 maps, 03 props, 69 building
> kit, 70 shard forms, 51 icons/UI, 67 portraits. 58 §11A owns the
> verdict system (no art-QC gate); 74 owns token cost. Expanded
> 2026-12-27.

### 8A.1 Two jobs, never confused `[Sourced]` (§14.24)

Concept art does two different jobs: **(1) design exploration** —
generating and evaluating options before committing; **(2) production
reference** — the approved sheet a modeller builds from. A polished
illustration can be poor concept art if construction is unclear; a rough
greyscale silhouette sheet can be excellent concept art if it resolves
the decision `[Sourced]` (§14.24). Three separations are law here:

- **Concept ≠ key art.** Key art sells tone in one frame; concept answers
  build questions (silhouette, proportions, layers, materials, scale,
  function). Never approve a design from a dramatic pose/lighting alone.
- **Concept ≠ proof.** A concept (drawn or AI-generated) is never a
  screenshot substitute `[Canon]`. Only the real Blazium capture proves
  the built asset (§8.3, §9.3).
- **Concept ≠ canon until selected.** Unselected variants are options,
  not lore. Selection + recorded ruling (§8A.7) is what makes a concept
  the reference; identity selections are Neonyne's gate `[Canon]`.

### 8A.2 Stage pipeline — cheap to expensive, kill early `[Sourced]` (§14.24)

| Stage | Artefact | Decision it enables | Kill/freeze rule |
|---|---|---|---|
| 0 Brief | §8A.3 one-page brief | What question are we answering? | No brief, no images |
| 1 Reference | Captioned board (§8.1) | Mechanisms to take/ignore | Uncaptioned = deleted |
| 2 Thumbnails | Silhouette contact sheet | Shape/proportion/role read | Judge silhouette only, never detail |
| 3 Value study | Greyscale version of finalists | Value separation (§4.2) before colour | Fails greyscale → dies, colour cannot rescue |
| 4 Variants | Colour/material/costume axes (§8A.4) | Palette family, material, wear | One axis changed per batch |
| 5 Selection | Scorecard + ruling record (§8A.7) | One direction (+ named borrowings) | Losers stop; no zombie variants |
| 6 Production sheet | Turnaround/callouts (§8A.5) | Modeller can build without guessing | **Freeze:** silhouette/proportions/major costume locked |
| 7 Handoff | §8A.8 package | Build ticket with budgets + unknowns | Unknowns listed, not hidden in paint |
| 8 In-engine check | Line-up capture (§9.3) | Does the built asset match intent at phone zoom? | Mismatch → fix asset or amend sheet, record which |

Most thumbnails dying is normal and healthy `[Sourced]` (§14.24); the
failure mode is polishing one option before alternatives existed.
Reopening a frozen sheet is allowed only as a recorded change with cost
stated (what built work it invalidates), never as silent drift (§10.4).

### 8A.3 The concept brief (one page, before any image) `[Proposal]`

Every concept ticket carries: **decision question** (one sentence) ·
subject + gameplay/narrative job · family + invariant/variable/
exceptional/prohibited (§9.1) · palette family + colour-law notes (§4) ·
scale anchor (vs Elyra, metres) · camera truth (iso −35.264°/45° working
lock, phone frame — concept must read there, not only in hero pose) ·
build constraints (tri/texel/material budgets by pointer to owner file,
rig/animation needs, modular-kit fit) · references with Take/Ignore ·
variant count + axes (§8A.4) · selection decider (Neonyne look verdict
for identity/hero; maker + scorecard for standard family members) ·
deliverable sheet type (§8A.5). Adjective-only briefs ("dark fantasy,
beautiful") are anti-pattern §12.2 and are returned unworked.

### 8A.4 Variant discipline — genuinely different, comparably presented

- **Counts** `[Eclipsia proposal, scaled from sourced 4–12 character
  thumbnails / 20–40 AAA silhouette options (§14.24) to a lean studio]`:
  hero/identity 8–12 thumbnails → 3 finalists → 1 sheet; named cast/
  boss/elite 6–8 → 2–3 → 1; standard NPC/enemy/prop family 4–6 → 2 → 1;
  kit piece inside a locked family 3–4 → 1. More variants only when the
  decision question is genuinely open; volume is not diligence (74).
- **Axes, not noise.** Variants differ on named axes — silhouette mass,
  proportion, headgear/hair, layering, palette family, material, wear,
  motif — and the contact sheet labels which axis each row tests.
  "All look the same" (a repeated Neonyne verdict) means the axes were
  decoration-level; re-run at silhouette level, do not add detail.
- **Comparable presentation:** same scale, same view, same background,
  same lighting, numbered, on **one contact sheet** per stage. A variant
  shown larger/prettier wins for the wrong reason. Include black-fill
  and greyscale rows for finalists; phone-thumbnail size included.
- **Combine deliberately:** selection may borrow named elements ("B's
  roof, A's door") — each borrowing is written into the ruling; the
  production sheet, not memory, carries the combination.

### 8A.5 Production sheets by subject `[Sourced]` (§14.24) `[Proposal]`

- **Character:** front / 3-4 / side / back at matched scale with
  proportion guides; face + hands detail; costume layer order (what sits
  over what, where it bends for rig); material + palette-role callouts;
  3–6 action/personality poses; expression range only if portraits/
  dialogue framing need it (67). **Elyra sheet must show both states**
  `[Canon, Neonyne 2026-12-27]`: human-looking body with skin hands at
  full health; damaged/low-health state revealing robotic internals
  (cracked skin/armour, metal joints/fingers, red core cracks). Shards
  drawn as separate layer, never a solid weapon (70).
- **Enemy/creature:** silhouette vs Elyra scale bar, threat read at
  gameplay distance, telegraph surfaces, corruption stage if any (61/73).
- **Environment/building:** iso gameplay view **plus** plan/footprint,
  height vs Elyra, entrance/occlusion behaviour, kit-piece breakdown
  (69), ground-contact and wear logic; a pretty 3/4 painting without a
  plan is exploration, not a production sheet (06 owns layout).
- **Prop:** iso + front/side, dimensions, interaction point, material
  callouts, family invariants (03).
- Every sheet: palette swatches named by **role** (§4.7), not raw hex
  soup; scale bar; version + date; "unknowns" box (§8A.8).

### 8A.6 AI-generated concepts — controlled variation, not slot machine

AI image generation is our fastest thumbnail/variant engine and our
fastest drift engine. Sourced failure modes: style/identity drift per
generation, approved details lost on regenerate, baked lighting/fused
forms unusable downstream, unknown provenance `[Sourced]` (§14.25).
Rules `[Proposal]`:

1. **Prompt stack, four locked layers:** identity (canon facts verbatim)
   / style (this bible's lock) / composition (view, background, scale) /
   constraints (colour law, prohibited list). Change one layer per
   batch; record prompt + reference image + date in the manifest.
2. **Reference-anchored:** once a direction is selected, later batches
   condition on the approved sheet, not on adjectives. A prompt is an
   instruction for one image; the bible + approved sheet are the system
   `[Sourced]` (§14.25).
3. **Batch cap:** one contact sheet per decision (≤12 images); pick a
   lead before generating more. Forty unreviewed variants is a decision
   debt, not progress `[Sourced]` (§14.25).
4. **Edit, don't regenerate,** when one detail is wrong — regeneration
   re-rolls approved parts. Local edits preserve the ruling.
5. **Maker inspection before showing Neonyne:** anatomy/hands, fused
   objects, fake text/heraldry, colour-law violations, extra limbs/
   shards count, background contamination. AI output is a candidate
   sketch, never a final asset, texture, or screenshot `[Canon]`.
6. **Provenance:** tool, date, prompt, references, and human edits
   recorded per selected sheet (58 §11A); no manifest = not production.
   Free tools only unless Neonyne approves spend `[Canon]`.

### 8A.7 Selection — scorecard, then Neonyne's look verdict

Maker pre-scores finalists before any verdict request `[Eclipsia
proposal]`: silhouette read at phone size · greyscale value separation ·
colour-law compliance · family fit (§9.1) · buildability (can Blender/
rig/texture actually make this within budget?) · distinctness from
neighbours already in game · cost class. A finalist failing colour law
or buildability is fixed or dropped by the maker — Neonyne's verdict is
spent on identity/appeal/"is this Eclipsia?", not on catching maker
errors (§10.1, 58 §11A: critique may flag, never stealth-gate).
The ruling record states: selected variant, borrowings, rejected
directions and why (one line each), freeze scope, date. Rejected bulk
generations are deleted; the contact sheet + ruling are kept as the
decision record (delete-non-needed rule, licence/canon history kept).

### 8A.8 Handoff package — what the modeller receives

Selected production sheet (§8A.5) + brief (§8A.3) + ruling (§8A.7) +
palette roles + dimensions/scale + parts/material list + budget
pointers (tri/texel/draws from owner files) + rig/animation notes +
**unknowns list** (anything the sheet does not decide: back detail,
underside, joint behaviour, interior). The modeller's first job is a
blockout checked against the sheet silhouette (§8A.2 stage 8 loop);
questions go back as sheet amendments, not private inventions. If the
built asset legitimately improves on the sheet, the sheet is updated —
the sheet must always describe the game we are actually making.

### 8A.9 Cost discipline (74 applies)

One contact sheet per stage, smallest legible size; ≤3 visual passes
per concept decision by default; briefs carry paths + deciding facts,
not image dumps; variants generated in one batch, judged in one sheet.
Concept work that needs a fourth pass has a brief problem — fix the
brief/axes, not the render count.

## 8B. Concept art for 3D models — the easy-to-model sheet

> Ownership: §8B owns the *model-ready sheet spec* (views, alignment,
> construction, callouts, AI-view audit). Modelling craft stays 02/03/12,
> rig 05, textures 04/54, kit 69, subject look 31/61/06, verdicts 58
> §11A, cost 74. Expanded 2026-12-27 at Neonyne's ask ("make the concept
> art easy to model" / "research how to make concept arts for 3d models").

### 8B.1 Verdict — boring beats beautiful `[Sourced]` (§14.26)

A concept is easy to model when the modeller never has to guess. That
means the production sheet is deliberately **boring**: flat colour,
neutral even light, plain background, no perspective, no dramatic pose,
no fog/depth-of-field/rim light hiding form. Heavy rendering hides
shape; strong shadows get misread as surface depth `[Sourced]` (§14.26).
Keep two artefacts separate: the **appeal image** (3/4 hero view — sells
identity, Neonyne's look verdict) and the **model sheet** (orthographic
views + callouts — the build contract). Approving the first never
approves the second; building from the first alone is anti-pattern 16.

### 8B.2 Which sheet — match cost to asset class `[Sourced]` (§14.26) `[Proposal]`

| Sheet | Contents | Use for |
|---|---|---|
| Callout sheet | Front 3/4 + rear 3/4 + detail close-ups | Standard props, family variants inside a locked design |
| Orthographic turnaround | Front / side / back (+ top for props/buildings), aligned, neutral pose | Anything rigged, hero, named, asymmetric, or reused many times |
| Construction pack | Turnaround + parts breakdown/exploded view + cross-sections + material callouts | Hero (Elyra), bosses, modular kit masters, buildings |

Rule of thumb `[Sourced]`: if someone builds a 3D model from it, the
turnaround is the default; callout-only is the exception for simple,
symmetric, already-familied pieces. Buildings/props get sheets too —
reuse multiplies both value and error `[Sourced]` (§14.26).

### 8B.3 Orthographic rules — alignment is the whole point `[Sourced]` (§14.26)

1. **True orthographic, no perspective** in turnaround views. Feet/base
   on one shared ground line; head/top at one shared height line; every
   view same scale. Height drift between views is the classic defect.
2. **Landmark guides** drawn across all views: eyes, chin, shoulders,
   waist/belt, hips, knees, hem, roof eave/ridge — whatever must line
   up in 3D. A seam/strap/belt that meets a side seam at one height in
   front view must meet it at that height in back view.
3. **Neutral pose:** character A-pose (arms ~45° from torso, clear of
   body) or T-pose if rig owner asks; legs apart, nothing occluding
   torso/hips. Action poses are a separate panel, never the turnaround.
4. **Asymmetry is labelled left/right from the subject's side**, and
   checked in back view (subject's left appears on viewer's right from
   front, viewer's left from behind). Straps, pouches, single pauldrons,
   Elyra's scarf fall: state the side in words, not only in paint.
5. **Flat colour + named palette roles** (§4.7), material callouts
   (§8B.5). No baked cast shadow, no gradient pretending to be form.
6. **Real dimensions on the sheet:** height/width/depth in metres +
   Elyra scale figure; proportion units for characters (heads tall,
   shoulder width vs head). One believable anchor measurement minimum —
   AI sheets rarely carry dependable scale `[Sourced]` (§14.26).
7. **Deliver views as separate aligned crops** as well as the composed
   sheet, so the modeller can drop front/side in as Blender image
   planes at matched pixel height. Composed sheet alone forces re-crop
   guesswork.

### 8B.4 Construction — show how it is built, not only how it looks

- **Primary-form breakdown:** the 3–7 big volumes (box/cylinder/sphere/
  wedge) the silhouette is made of, sketched beside the sheet. If the
  design cannot be stated in big forms, it is not ready to model —
  detail cannot rescue form (§12.5).
- **Parts list:** every part named, counted, and classed — unique /
  mirrored / repeated-module / shared-kit (03/69). Part count is a cost
  decision: repeatable props stay low-part with shared hardware; hero
  pieces may carry asymmetry and unique parts `[Sourced]` (§14.26).
- **Layer order + exploded view** where things stack (costume over body,
  roof over walls, shards around Elyra as separate layer — never fused
  into a solid weapon, 70). Exploded view answers "what sits over what"
  that no exterior view can.
- **Depth decisions:** side view owns depth (how far head/hood/roof
  juts); cross-section or top view for hollow/open things (well, cart,
  doorway, hollow tree). Underside/top/back are designed or listed in
  unknowns (§8A.8) — never silently invented by the modeller.
- **Joint/bend notes** for anything rigged or animated: where cloth
  splits, where armour must not intersect at bend, hair/cloak segment
  breaks (05 owns rig; sheet must not paint an unbendable costume).
- **Symmetry declared:** "mirror left half except scarf + pouch" is a
  modelling instruction; undeclared asymmetry doubles sculpt cost.

### 8B.5 Material + geometry-vs-texture callouts

Each material callout: name · palette role · finish (matte/satin/gloss/
metal/emissive) · wear placement (contact points, edges, ground line —
wear where hands/ground actually touch `[Sourced]` §14.26). Then the
split decision, per detail `[Proposal]`:

| Detail kind | Route |
|---|---|
| Changes silhouette, occludes, catches light edge, interacted with | **Geometry** |
| Surface pattern, small seams/stitching, stains, plank grain | **Texture** (04/54) |
| Smaller than ~2–3 cm at gameplay zoom / invisible at phone size | **Cut it** — do not model or paint noise |
| Emissive (windows, crystal, core cracks) | Marked zone on sheet + emissive mask note (24) |

The house lesson stands: tiles/stones/ivy as geometry cost 63k tris;
the sheet must say which details are geometry *before* modelling, with
the tri budget pointer, not discover it after.

### 8B.6 Easy-to-model design rules `[Proposal]`

Design for the modeller from thumbnail stage: chunky primary shapes
with clear gaps between limbs/parts (fused forms are unmodellable and
unriggable) · few, large, repeatable parts over many tiny unique ones ·
detail clustered at focal points, quiet elsewhere (§6.3) · no floating
pieces without a stated support/attachment · no paper-thin elements
that vanish edge-on in iso · straps/belts/cords thick enough to read at
phone size or removed · back view designed with the same care as front
(iso camera sees backs constantly). A design needing filigree to read
is the wrong design for 64 px/m [superseded → 128 px/m town] pixel texture on a phone.

### 8B.7 AI-generated views — expect drift, audit before handoff `[Sourced]` (§14.26)

AI turnarounds routinely redesign the object between views: leg
thickness changes, seams multiply, rear construction becomes a
different object, asymmetry mirrors, counts (buttons, shards, fingers)
wander `[Sourced]` (§14.26). Workflow:

1. Generate/approve the **appeal 3/4** first (§8A.6 stack, reference-
   anchored). Extract the 3–4 decisions that make it worth modelling;
   incidental AI construction (floating parts, impossible joins) is not
   sacred and is fixed in the sheet, not copied into the model.
2. Derive **boring views one at a time** from the approved image (front,
   then side, then back/top), flat colour, plain background. Each new
   view is a proposal, not truth.
3. **Alignment audit before handoff** (maker, checklist): ground/head
   lines match · landmark heights match · left/right asymmetry correct
   in back view · part counts identical across views · strap/seam paths
   continuous front→side→back · palette roles unchanged · no baked
   shadow/fused limbs. Fix by local edit (§8A.6.4), never full re-roll.
4. Contradictions that survive audit go in the **unknowns/contradictions
   list** with the modeller's resolution recorded — the sheet is then
   amended to match the built asset (§8A.8 loop).
5. Single-image-to-3D tools, if ever used, get the audited multi-view
   set, never one hero image: unseen sides are invented (flattened
   backs, fused limbs, mirrored asymmetry) `[Sourced]` (§14.26). Output
   is a base mesh for cleanup, never a production asset; free tools
   only without Neonyne spend approval `[Canon]`.

### 8B.8 Sheet layout template `[Proposal]`

One landscape sheet per asset: left = appeal 3/4 (small, labelled
"appeal — not build reference"); centre = orthographic front/side/back
(+top) on guide lines with dimension bars; right = parts/material
callouts with leader lines + palette-role swatches; bottom strip =
detail close-ups (face/hands/fastenings or hinge/seam/edge), state
variants (Elyra damaged, building intact/broken), unknowns box,
version/date/ruling pointer. Same layout every asset — a consistent set
is faster to read than a beautiful one-off `[Sourced]` (§14.26).

### 8B.9 Blockout check — sheet vs first model

Modeller blockouts primary forms only, screenshots front/side/iso at
sheet scale, overlays/compares silhouette against the turnaround.
Mismatch is fixed in blockout (cheap) or sheet amended with ruling
(§8A.2 stage 8) — never detailed over. Only then detail/texture passes.
This is the concept-to-model equivalent of silhouette-first (§8A.2).

---

## 9. Consistency across assets

### 9.1 The family rule

Assets are approved as families, not isolated heroes: rules are proven only after representative
assets show coherent variation across a family, with invariant / variable / exceptional / prohibited
stated explicitly `[Sourced]` (§14.8). For each asset family (cottages, banners, fences, stalls,
trees, NPC clothing…) the brief states:
- **Invariant:** what every member shares (palette family, texel tier, bevel language, heraldry,
  wear level).
- **Variable:** what may differ (size within a range, roof pitch, prop dressing, cloth patch colour
  from the ordinary-cloth ramp).
- **Exceptional:** what one named member may break, and why (the sanctuary is whiter; the elder's
  house is taller).
- **Prohibited:** what no member may do (red roof, saturated purple cloth, photographic texture,
  baked sunset). The banner failure Neonyne called out — every banner/flag looking different — is
  exactly a missing invariant list. Heraldry is invariant: navy field, small red cross, same
  proportions, same pole/finial family; only size and wear may vary `[Canon + Eclipsia proposal]`.

### 9.2 Texel density tiers

Texel density is texture pixels per metre of surface; keeping it about the same across a scene stops
anything looking blurrier than its neighbours, and players notice jumps immediately `[Sourced]`
(§14.6). Sourced starting ranges: mobile/top-down/strategy roughly 256–512 px/m in one guide
`[Sourced]` (§14.6), stylised/mobile 128–256 px/m in another `[Sourced]` (§14.15) — the guides
disagree on the number and agree on the principle: no engine sets a standard, pick one for the
project and keep everything at the same camera distance close to it; consistency matters more than
the exact value `[Sourced]` (§14.6, §14.15). Eclipsia proposal tiers, to be proven by capture:

| Tier | Assets | Proposal density |
|---|---|---|
| Hero | Elyra, named cast, bosses, sanctuary crystal | Highest; face/hair/scarf must survive close dialogue framing if used |
| Standard | NPCs, enemies, props, cottage kit | One shared tier; the default for everything at gameplay distance |
| Background | Far architecture, cliffs, distant trees | Lower tier allowed, recorded per asset |

Rules: texture size follows object size (a coin and a house never share a texture size by default);
UV islands are scaled to the tier, not by eye; hidden faces may be shrunk to give visible faces more
pixels `[Sourced]` (§14.15). A density checker/report per asset family is a maker check (§10), not
an optional extra.

### 9.3 The line-up capture

Every new asset family is captured in a line-up: new asset + Elyra + three accepted assets, gameplay
zoom, default lighting state, plus greyscale and black-fill variants. This single capture tests P1,
P2, P4, P5, scale (§7) and density (§9.2) at once. No line-up, no verdict request: Neonyne's look
verdict is spent on work that has already passed maker checks, not used as the first filter.

### 9.4 Unification pass — cheapest first

When a scene reads as a collage, fix in this order and stop as soon as the checks pass, because each
step costs more than the last `[Sourced]` (§14.2):
1. Global light and grade (one sun, sky, tonemap, fog).
2. Palette remap of outliers toward palette roles.
3. Material normalisation via shared master materials.
4. Texel-density correction of the worst offenders.
5. Silhouette/detail replacement of shapes that break the language.
6. Optional stylisation layer (outline etc.) only if the bible calls for it. Remodelling first is
   the expensive anti-pattern: most "style" problems in a captured scene are light, palette or
   density problems wearing a modelling costume.

---

## 10. Review process

### 10.1 Roles (no art-QC gate)

- **Maker** (the agent who made the asset/scene): runs every check in §10.2–§10.3, fixes failures,
  records results honestly including `NOT RUN` and `BLOCKED`.
- **Neonyne**: look verdict — identity, appeal, "is this Eclipsia?" Neonyne is not asked to catch
  texel density or colour-law violations; those are maker checks that must already pass.
- **Coordinator**: ensures the verdict request carries the line-up capture, the checklist results
  and any tie-breaker rulings, in one digest rather than per-asset spam.

### 10.2 Maker checklist (per asset)

- [ ] Brief states family, invariant/variable/exceptional/prohibited (§9.1), wear level (§5.3),
  palette family (§4.3).
- [ ] Silhouette black-fill at gameplay zoom identifies the object.
- [ ] Greyscale capture: value separation from ground/wall/actors holds (P1).
- [ ] Colour-law sample: no reserved-colour violation (§4.1).
- [ ] Palette: colours from §4 families; unique-colour count per texture within ramp discipline
  (§3.2).
- [ ] Material family + shared master material used; no per-asset copy (§5).
- [ ] Texel density within tier (§9.2); texture filter matches the one chosen setting (§3.2).
- [ ] No baked directional light in albedo (§3.2).
- [ ] Scale vs Elyra in line-up capture (§7, §9.3).
- [ ] Reference captions honoured: took the mechanism, ignored the exclusion (§8.1).
- [ ] Real Blazium capture at gameplay zoom, phone-sized frame — not only Blender viewport.

### 10.3 Scene checks (per scene/area)

- [ ] Five-second test: a viewer who has not seen the scene can point to Elyra, nearest
  enemy/threat, path/exit and interactable within five seconds `[Eclipsia proposal, after §14.16]`.
  Reviewing screenshots in greyscale and at small size, and stripping detail until the
  key/enemy/path can be pointed at, is the standard form `[Sourced]` (§14.16).
- [ ] Quiet-frame check: roughly a third of the frame is visually quiet (ground/sky/calm wall)
  `[Sourced]` (§14.16); dense and sparse areas alternate rather than uniform noise.
- [ ] One accent focus per composition (§4.2); reserved colours only where law allows; corruption
  absent from Briarford plaza `[Canon]`.
- [ ] Lighting state is a named preset (§6.2), not hand-tuned drift.
- [ ] Skyline/height bands present; no occlusion trap on paths (§7).

### 10.4 Recording rulings

Every verdict, tie-breaker invocation and exception is written back into this file or the asset
brief with date and reason. A ruling that lives only in chat will be re-litigated by the next agent.
Changelog entries for §3–§7 are mandatory; pillar changes (§2) additionally need Neonyne's go
because they change what "Eclipsia look" means (identity gate) `[Canon]`.

---

## 11. QC gates — PASS / FAIL / NOT RUN / BLOCKED

Status words are used exactly: **PASS** = checked and holds, with evidence; **FAIL** = checked and
does not hold; **NOT RUN** = not yet checked (never report as pass); **BLOCKED** = cannot check,
with the blocker named. Internal checks passing is never reported as "Chapter 1 ready" — readiness
additionally needs Neonyne's look verdict and the device/playtest gates owned elsewhere.

| Gate | Check | PASS evidence | Current status |
|---|---|---|---|
| G30-1 Pillars | §2 pillars + tie-breaker adopted | Neonyne verdict on this file | `NOT RUN` |
| G30-2 Style lock | §3 proven by Briarford line-up capture | Capture + verdict | `NOT RUN` |
| G30-3 Colour law | Sampled capture, zero reserved violations | Sample report + capture | `NOT RUN` |
| G30-4 Value budget | Greyscale separation ground/wall/actor | Greyscale capture | `NOT RUN` |
| G30-5 Texel tiers | Density report per family within tier | Report | `NOT RUN` |
| G30-6 Reference boards | §8.2 boards captioned, do/don't pairs present | Board links + captions | `NOT RUN` |
| G30-7 Family invariants | Each Ch1 family has §9.1 list | Briefs | `NOT RUN` |
| G30-8 Lighting states | Named presets captured | One capture per state | `NOT RUN` |
| G30-9 Phone-frame read | Five-second test at phone width | Test record | `NOT RUN` |
| G30-10 Outline decision | §3.3 option chosen by verdict | Recorded decision here | `NOT RUN` |
| CA1 Brief | §8A.3 brief before images | Brief in ticket | `NOT RUN` |
| CA2 Variants | §8A.4 counts/axes/contact sheet, black-fill+greyscale finalists | Contact sheet | `NOT RUN` |
| CA3 Selection | §8A.7 scorecard + ruling record, freeze scope | Ruling record | `NOT RUN` |
| CA4 Sheet | §8A.5 production sheet complete for subject | Sheet + scale bar | `NOT RUN` |
| CA5 AI provenance | §8A.6 manifest (tool/prompt/refs/edits) | Manifest entry | `NOT RUN` |
| CA6 Handoff | §8A.8 package + unknowns list to modeller | Handoff in ticket | `NOT RUN` |
| CA7 Model sheet | §8B.2 sheet class correct; §8B.3 ortho alignment/guides/dimensions/separate crops | Sheet + crops | `NOT RUN` |
| CA8 Construction | §8B.4 primary forms, parts list, layer/exploded, symmetry, depth decided or unknown-listed | Sheet callouts | `NOT RUN` |
| CA9 Material split | §8B.5 callouts + geometry/texture/cut per detail vs budget | Callout table | `NOT RUN` |
| CA10 AI view audit | §8B.7 alignment audit passed or contradictions listed; §8B.9 blockout silhouette vs sheet | Audit + blockout capture | `NOT RUN` |

A gate may move to PASS only with its evidence attached or linked. "Looks fine to me" from the maker
is a claim, not evidence.

---

## 12. Anti-patterns

1. **Collage scene.** Each asset fine, together five games. Cause: no family invariants, mixed
   density/material/filter. Fix: §9.4 order.
2. **Adjective brief.** "Make it dark-fantasy and beautiful." Nothing to check, every agent invents
   a game. Fix: brief = family + palette + wear + silhouette target + reference captions.
3. **Mood-board decoration.** Forty uncaptioned images. Fix: §8.1; delete duplicates, caption or
   remove.
4. **Reserved-colour leakage.** White stone plaza, purple roof, red awning, navy dresses everywhere.
   The vocabulary dissolves and danger/ corruption/sanctuary stop meaning anything. Fix: §4.1 sample
   check.
5. **Detail as rescue.** Noisy texture over a blob silhouette. Fix: silhouette → value → colour →
   detail, in that order, every time.
6. **Ground that shouts.** High-contrast noisy ground swallowing actors; visible checkerboard/grid.
   Fix: §4.2 compressed ground band, quiet frame, no dark internal ground outlines.
7. **Baked sunset.** Albedo painted with golden light; night state and rotated instances break. Fix:
   §3.2, light in lighting states.
8. **Hero-asset exception creep.** Every asset claims to be special. Fix: exceptional is named and
   rare (§9.1); specialness via silhouette and accent inside the system.
9. **Blender-close-up approval.** Asset judged at 800% in viewport, unreadable at gameplay zoom on a
   phone. Fix: line-up capture (§9.3) is the approval artefact.
10. **Filter/material drift.** One asset Nearest, one Linear, one copied material with tweaked
    roughness. Invisible in isolation, obvious in scene. Fix: shared masters, one filter setting,
    density report.
11. **Reference copying.** Benchmark game's cottage/banner/costume reproduced with colours swapped.
    Fix: §8.1 mechanism transfer + exclusions; identity is Neonyne's gate.
12. **Concept as proof / key-art approval.** Dramatic AI painting approved as design, or shown as if in-game. Fix: §8A.1 separations; production sheet + capture decide.
13. **Variant noise.** Twelve near-identical pretty options, no axes. Fix: §8A.4 silhouette-level axes on one contact sheet.
14. **Regenerate roulette.** Re-rolling whole image to fix one detail, losing approved parts. Fix: §8A.6 edit locally, reference-anchor.
15. **Silent style change.** An agent "improves" the palette in one scene. Fix: §10.4 changelog;
    pillar/palette changes are recorded decisions, not drive-by edits.
16. **Hero image as blueprint.** Modeller builds from one dramatic 3/4 AI painting; back/depth/
    construction invented per-agent. Fix: §8B.1 appeal vs model sheet separation.
17. **Drifting turnaround.** Views at mismatched scale/height, asymmetry flipped in back view,
    counts changing between views. Fix: §8B.3 guides + §8B.7 audit before handoff.
18. **Detail-first sheet.** Filigree/stitching specified, primary forms/parts/depth undecided;
    geometry-vs-texture discovered after modelling (house 63k-tri lesson). Fix: §8B.4–8B.6.

---

## 13. Open decisions (need Neonyne verdict or a proving capture)

1. **Outline treatment** (§3.3): none / selective on actors / full. Proposal B (selective). Decider:
   Neonyne look verdict on A/B captures.
2. **Texture filter**: Nearest vs Nearest Mipmap (§3.2). Sourced tests favour Nearest Mipmap for
   calm distance read `[Sourced]` (§14.10); plain Nearest is a deliberate retro-flicker choice.
   Decider: capture comparison + verdict. Must be one setting game-wide.
3. **Normal maps**: used or not in the pixel style (§5.2). Decider: Briarford material capture
   with/without.
4. **Exact texel tiers** (§9.2) and texture sizes per family. Decider: density report + phone-frame
   capture.
5. **Regional palette hex values** for West (§4.3), then other regions. Decider: swatch sheet +
   plaza capture + verdict.
6. **Material roughness floors** (§5.1) as numbers. Decider: material pass capture.
7. **Lighting state list** (§6.2): which states Chapter 1 actually needs (day/interior/corruption
   edge/sanctuary/night?). Decider: Chapter 1 beat list + colour script (§4.4).
8. **Elyra dialogue framing**: if close portraits/dialogue framing exist, hero tier (§9.2) and face
   detail budget change. Decider: UI/dialogue direction (outside this file; record outcome here).
9. **Skyline/landmark hierarchy** for Briarford (§7): what is tallest, what is the navigation
   landmark. Decider: level design + capture. Each open decision, once decided, is written into the
   relevant section with date and evidence, and removed from this list. An open decision that has
   been "assumed" by three assets without a verdict is drift — surface it, do not normalise it.

---

## 14. Sources

External sources consulted for this playbook. Sourced claims above cite the subsection number.
Eclipsia proposals are labelled as such and are not attributed to these sources.

### 14.1 Art bible / style guide / production spec separation
- https://blog.makko.ai/art-bible-vs-style-guide/

### 14.2 Art direction cohesion, checkable rules, unification pass
- https://skills.cat/skills/abyssalvoid-bit/world-sim/gamedev-art-direction

### 14.3 Character silhouette / shape language (shared with file 31)
- https://characters.biz/character-design-101
- https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/

### 14.4 Isometric / mobile readability, enlarged head-shoulders-weapon
- https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/
- http://videocue.io/looks/clash-of-clans-cartoony-3d

### 14.5 Reserved colour / palette systems (Hades analysis)
- https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- https://retrostyle-games1.artstation.com/blog/boGL0/hades-game-art-style-a-deep-dive-breakdown

### 14.6 Texel density targets and consistency
- https://appliedmanifold.com/learn/texel-density/
- https://docs.mint.gg/guides/uv-unwrapping-texel-density-and-lightmaps-guide

### 14.7 Mood boards as constraints, pillars with tests, do/don't pairs
- https://gamedesignerx.com/blog/mood-boards-that-direct-art-instead-of-decorating-a-folder

### 14.8 Art-director principles: mechanisms, families, reference roles
- https://skillmd.com/skills/buiphucminhtam/art-director

### 14.9 Colour script
- https://en.khanacademy.org/computing/pixar/art-of-lighting/introduction-to-virtual-lighting/v/colorscripts
- https://cgiacademyhub.com/blog/color-script-blender-planificar-color
- https://colorsift.com/articles/pixar-color-scripts-mapping-movie-emotion

### 14.10 Godot pixel-texture filtering (Nearest vs Nearest Mipmap)
- https://blog.pnscripts.com/godot-4-blurry-textures-in-3d-filter-import-and-colours
- https://medium.com/@gridwright/your-pixel-tile-3d-level-grew-a-grid-of-lines-in-godot-4-heres-why-38b77bcd0513

### 14.11 Pixel palette discipline (hue-shifted ramps, readability first)
- https://skillmd.com/skills/alexgalhardo/pixel-logic
- https://pixeli.pebbly.space/knowledge/rules/14-readability-and-scale

### 14.12 Isometric value budget (ground/wall/actor bands)
- https://jream.com/blog/designing-readable-isometric-pixel-art-tilesets

### 14.13 Godot PBR material setup (StandardMaterial3D / ORM)
- https://pbrmaps.com/godot-pbr-material
- https://godotlab.org/en/tutorials/standard-material-3d

### 14.14 Reference-board annotation, source/exclusion, rights caution
- https://logopack.app/guides/brand-moodboards-from-references-to-direction

### 14.15 Texel density formula, texture-size-by-object-size
- https://forgeagame.com/guides/what-is-texel-density
- https://twirl.tools/blog/what-is-texel-density

### 14.16 Visual clutter, quiet frame, five-second/greyscale review
- http://hypercho.com/dictionary/games/visual-clutter
- https://skillmd.com/skills/claude-dev-suite/gamedev-2d-art-environment-design

### 14.17 OKLCH ramps, perceptual lightness, gamut taper
- https://lunor.design/blog/colour-in-oklch
- https://pixeli.pebbly.space/knowledge/rules/20-color-for-pixel-art

### 14.18 Palette systems: primitives → semantic roles; character colour count
- https://skillmd.com/skills/yogvidwankhede/colour-systems
- https://github.com/pybot49-gif/pxl/blob/HEAD/docs/skills/pixel-art/references/art-style-guide.md

### 14.19 Skin/hair ramp craft (undertone, terminator, highlight band)
- https://pixeli.pebbly.space/knowledge/rules/23-materials-soft

### 14.20 Day/night palette rows, emissive exemption, fog colour by phase
- https://www.spritecook.ai/blog/pixel-art-day-night-cycle-color-lookup-table
- https://kingsfoil-artifacts.netlify.app/atlas/techniques/palette-fade

### 14.21 UI tokens, local contrast, text contrast targets
- https://gamineai.com/blog/pixel-art-ui-readability-2026-color-contrast-rules-prevent-store-screenshot-rejection
- https://www.colorpick.app/blog/color-game-ui-design

### 14.22 ΔE2000 bands; sunlight/OLED phone palette failure modes
- https://madegooddesigns.com/tools/delta-e-calculator/
- https://colorsift.com/articles/designing-color-palettes-for-outdoor-interfaces-sunlight
- https://hexcodefinder.online/learn/test-colors-across-screens-oled-vs-lcd/

### 14.23 Reference palette systems (Hades separation, Diablo IV tonal regions, Genshin consistency)
- https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- https://www.gamedeveloper.com/design/designing-the-gameplay-and-aesthetic-of-i-diablo-iv-i/
- https://blog.anipix.me/articles/genshin-impact-wallpapers-guide.html

### 14.24 Concept pipeline: exploration vs production reference, thumbnails→turnaround→handoff, silhouette/value order
- https://gameartservices.com/blog/concept-art-pipeline-guide
- https://korvexagames.com/what-is-concept-art/
- https://spatialeffectsgallery.com/what-is-concept-art-how-ideas-become-game-worlds/
- https://www.manillagames.com/character-design-services/

### 14.25 AI concept consistency: drift, prompt-vs-bible, batch caps, provenance
- https://www.elseland.ai/blog/keep-ai-game-art-consistent
- https://virtuall.pro/blog/why-standalone-ai-fails-game-art-pipelines
- https://chuangyouweilai.games/news/from-sketch-final-render-working-ai-myes3

### 14.26 Concept art for 3D models: turnaround/model-sheet spec, boring reference, AI view drift
- https://www.krasskollektiv.com/blog/turnaround-and-model-sheets
- https://grasp.study/courses/b797f5ea-48f2-4cca-9c8c-0579c95f3133/modules/f38e47cc-a9fc-445c-9272-600c44cc340e/lessons/e5960c06-8990-47e6-97da-d4aed583ec93
- https://islandclass.org/tag/orthographic-views/
- https://sekin.in/how-to-create-a-video-game-character-concept-sheet/
- https://seemerce.com/en/learn/graphic-design/illustration/concept-art/props/
- https://skillmd.com/skills/hasanrojin/model-reference-sheet
- https://jasonarts.com/blog-ai-concept-art-for-3d-modeling
- https://jream.com/learn/3d-modeling-and-spatial/ai-3d-generation/single-image-vs-multiview-inputs
- https://www.voxelvia3d.app/tools/character-sheet-to-3d
- https://gmon.app/content-pages/en/trouble-image-turnaround-en/
