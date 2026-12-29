# 147 — Concept Art: Detailed Anime & World Keyframes, Variants, Consistency & 3D Handoff

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: concept-art production workflow only — character + world (§3A) brief → variants → keyframe approval → consistency → buildable handoff. Art direction/palette = 30, character identity = 31, level/town layout = 06, world structure = 21, review packet = 126, image-to-3D = 138, texture = 141, hair = 142, face = 143, rig = 144, animation = 145, Unity = 146. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. Chapter 1 grey/no textures/simple layout now; colour concept is direction for later, not a texture restart. No mob/character 3D models until user says; MC updates only inside hourly studio update.

Concept art is a decision tool, not decoration and not final art.
A concept is done only when it answers its brief question, survives
game-size proof, passes consistency review, and hands 3D/texture a
sheet they can build without guessing. Direction approval is not
production approval; candidate is never shown as done (PB-D14).

## 1. Style target: detailed anime, NieR-adjacent, not VRoid clean

- **Chosen style (user 2026-12-29): 3D detailed anime** over HD-2D
  sprite and 3D toon (PB-D1). Detail must survive at game size on a
  POCO X6 Pro class phone, isometric camera (PB-D7).
- **NieR-adjacent means:** realistic-adjacent proportions, layered
  clothing construction, muted material colour, worn edges, seams,
  fasteners, cloth weight, restrained gold/metal, melancholy light.
  It does **not** mean copying NieR characters, outfits, or assets,
  and not full close-up PBR realism everywhere — phone isometric
  detail is silhouette + construction + material read at game size.
- **Not VRoid clean:** avoid VTuber-clean faces, plastic skin,
  uniform hair shine bands, sticker eyes, catalogue outfits, and
  default VRoid proportions. VRoid/VRM is a pipeline option (146),
  not the look target; VRoid content is not CC0, licence per model.
- **Not toon-flat:** avoid single-step cel shading with no material
  variation, blocky toy proportions, and oversized crystal/armour
  shapes that swallow the outfit. User taste: detailed and slick
  over blocky/flat/over-armoured; too much gold and oversized
  shards were repeatedly rejected.
- Every concept states its style line in the brief: detailed anime,
  NieR-adjacent construction/material, dark fantasy, game-size read.

## 2. Elyra locks (concept must not drift)

Identity authority is 31 + BOUNDARIES PB-D2–PB-D5; this is the concept
checklist, not a second canon. Any conflict: BOUNDARIES/31 win.

- Adult woman, short white bob, hood down/off, crimson/red eyes
  (ring pattern portrait/close-up only), no ear units.
- Halo: detailed broken segmented candidate approved for current
  MC build (user 2026-12-29); canon conflict remains — story lock
  full thin gold halo → damaged as human → breaks at end. Concept
  sheets must label which halo state they show; never silently
  resolve canon. Halo state is a named variant axis, not drift.
- Purple mourning scarf; purple only scarf + inside lining of
  dress/cloak, never purple outlines/trim/crystals. Blue allowed.
- Black fighting gown/dress, minimal gold, black hems, no white/
  grey lining edge, skirt panels sides/back only, **no centre cloth
  panel between legs**.
- Bare upper arms, subtle clean joint seams, robo subtle — skin
  reads human first, seams whisper. Less arm armour.
- Black cloth gloves with gold trim; armoured thigh boots/legs.
- No chest core/emblem. **Just 3 short blue spine cores, upper-back
  only, stop mid-back, back view only** — never front/side, never
  a continuous strip/chain, never below mid-back (PB-D4).
- No floating crystals in idle (PB-D2). Short dual crystal daggers
  are separate/parked; **no weapon in current MC presentation**
  unless brief explicitly says weapon sheet.
- Damage/human arc: android seams full health; left chassis reveal
  is battle damage; expressions flat/neutral early, softening human;
  idle A regal still (exploration), B ready (combat), C gentle
  human (dialogue). Concept pose must name A/B/C.
- Detail preservation is explicit (user: "She lost alot of details
  from the art"): a cleaner concept that drops construction detail
  is a regression, not an improvement.

## 3. Environment & Chapter 1: grey now, colour direction later

- Chapter 1 layout simple, open isometric, no borders, soft gating.
  Spine: crater → sanctuary/Dawnbrand → resonance gate → Remnant →
  Briarford meal/close. Branches loop/rejoin, never required flags.
- **Grey phase (now):** environment concept = silhouette, scale,
  landmark read, route legibility in shared grey palette (146 §6G).
  M2 59 meshes are candidates; old different models are variants,
  keep, do not delete. Map was deleted by user choice, assets kept;
  rebuild fresh simple in Unity — concept must not resurrect the
  old map as active layout.
- **Colour direction (later, brief-gated):** colour keyframes may be
  made to lock palette/material/light before textures restart, but
  they do not authorise texture production. Colour replaces grey
  wholesale after user restarts textures (141), never piecemeal
  per-object variants in grey phase.
- Colour law (PB-D5): white = sanctuary/Elyra/crystal; purple =
  corruption + Elyra scarf/lining; red = danger, telegraphs RED
  shape+colour, readable through fog/post; blue allowed, Elyra
  spine cores back-only; black+minimal gold clothing.
- Environment concept axes: landmark silhouette, material family
  (stone/wood/cloth/metal/crystal), wear/corruption level, light
  direction, fog depth, interactable gold sparsity. One axis per
  variant batch (§5).

## 3A. World concept art — Chapter 1 places

World concept answers one question per place: **what does the
player feel, see, and do here, read at isometric game size?**
It is not a pretty landscape, not layout approval, and not a map
rebuild order. Layout/topology authority is 06 + 21; this section
owns the look brief that layout and meshes are built to match.

### 3A.1 World rules (apply to every place)

- **Open world isometric, simple layout (user 2026-12-29):**
  Chapter 1 spine crater → sanctuary/Dawnbrand → gate → Remnant →
  resonance gate → Briarford meal/close; linear first, then wide.
  Optional branches (Millow, Veywatch, Banner Shrine, graves,
  corruption) loop/rejoin, never required flags, never skip beats.
  No borders/wall rings; soft gating only (06 D28). Keep it simple:
  loops/shortcuts/landmarks only where they serve the spine, not
  decoration. Concept must not resurrect the deleted map as active
  layout; rebuild is fresh/simple in Unity, assets kept.
- **One world keyframe per place, locked before kit production**
  (§6 model): Briarford plaza first (most-seen, most-built), then
  crater, sanctuary, resonance gate. Gate/Remnant keyframes lock
  with their encounter briefs. Derivative props/buildings copy the
  locked place keyframe; they do not re-litigate taste per asset.
- **Grey first, colour as direction:** now = grey silhouette,
  scale, landmark, route legibility in the shared grey palette
  (146 §6G), no textures. Colour keyframe per place may lock
  palette/material/light for later, labelled direction-only; it
  never authorises texture production in the grey phase (§3).
  Colour replaces grey wholesale after user restarts textures.
- **Landmark hierarchy (06 §2.3):** every place has one primary
  landmark visible from most of it and from the return path,
  secondary/tertiary marks mutually distinguishable (shrine ≠
  banner pole ≠ gate arch ≠ crystal). If three silhouettes could
  be swapped without the player noticing, the concept FAILS.
- **Guidance without arrows:** light (warmest/brightest point),
  leading lines (road/fence/banner rows), framing (gate/arch
  mouth), motion (banner cloth, ford water, corruption motes),
  contrast. Saturated corruption purple and RED are reserved:
  purple = corruption danger, RED = telegraphs only, shape+colour,
  readable through fog/post (PB-D5). Decorative borrowing of a
  danger colour is a lock violation, killed before user packet.
- **Scale honesty:** Elyra ~1.70 m reference figure or placeholder
  capsule in every world keyframe, door/stall/counter heights
  believable, arena clear of dressing where telegraphs land.
  Concept that only works with a giant/tiny hero is not buildable.

### 3A.2 Place sheets — Chapter 1

Each place sheet records: feeling, primary landmark, material
family, light/fog state, gameplay read, grey deliverable now,
colour direction later. Canon beyond this table comes from story
docs/06/21 — do not invent lore in a concept brief.

| Place | Feeling / beat | Primary landmark | Look brief |
|---|---|---|---|
| **Crater** | Arrival, wrongness, start | Broken rim silhouette against sky | Shattered ground, sparse crystal/stone, cold light, thin fog in the bowl; route out must read in grey; no floating crystals |
| **Sanctuary / Dawnbrand** | Safety, rest, first warmth | Shrine glow / Dawnbrand point | White = sanctuary (PB-D5), warm light pool, clean stone, low corruption; save/rest read without UI text |
| **Gate** | Threshold, commitment | Gate arch framing the road | Framing device, not a wall: soft-gate read, road leading line through, landmark beyond visible in the arch mouth |
| **Remnant** | Threat, arena, boss space | Corrupted Remnant silhouette / arena edge | Purple corruption contained to danger read, flat clear telegraph ground, RED shapes unobstructed, dressing pushed to arena rim |
| **Resonance gate** | Wonder, mechanism, sound made visible | Resonance crystal/gate structure | White/blue crystal light (blue allowed), ring/echo motif, interactable gold sparse; distinct from sanctuary white and corruption purple |
| **Briarford** | Lived-in town, meal/close, home | Shrine terrace over roofs; plaza well/banner secondary | Plaza, market, inn, shop, barn, ford, orchard edge; civic identity dark banners + small red cross (06); building variety — house/inn/shop/barn never identical boxes; warm windows/lamps as guidance |

Branches (Millow, Veywatch, Banner Shrine, graves, corruption
pockets) get place sheets only when their brief is active; until
then they are layout names, not concept production.

### 3A.3 Fog, lighting, atmosphere (Unity URP)

- **Fog is depth cue, not hiding:** simple URP depth fog first;
  volumetric fog is a mobile cost decision with device proof, not
  a default (146 §2). Fog density is a named variant axis; fog
  must never swallow the primary landmark, route, or RED
  telegraphs at game size — test the foggiest state, not the
  prettiest.
- **One light state per keyframe, named:** time of day, sun
  direction, sky/ambient colour, exposure intent. Same light
  across a variant set (§5); changing light + silhouette together
  makes the verdict unreadable. Grey phase uses the shared grey
  palette materials so places compare honestly.
- **Colour light later:** warm sanctuary/town pools vs cold
  crater/corruption fields is the Chapter 1 light story; colour
  keyframes state it per place with swatches/hex, material
  families (stone/wood/cloth/metal/crystal), wear/corruption
  level, emissive list (crystal, shrine, lamps, telegraphs RED).
- **Post restraint:** concept may imply bloom/vignette/grading,
  but handoff must name what URP actually does on POCO-class
  hardware; a concept that needs HDRP/heavy post to read is a
  FAIL for this project (146: URP only, HDRP not for Android).

### 3A.4 World variants and game-size proof

- **Numbered variants, one axis** (§5): landmark silhouette,
  roofline/building family, palette family, fog density,
  corruption level, light state. Same isometric camera, framing,
  scale, reference figure across the set; numbers on the sheet.
- **Deliverable set per place:** (1) top-down simple layout
  diagram (spine, branches, landmark, route), (2) isometric grey
  keyframe, (3) landmark silhouette sheet, (4) game-size crops —
  far view, plaza/street game size, telegraph/arena view where
  relevant — from the fixed screenshot angles (146 §6G).
- **Squint/thumbnail test:** blur the game-size crop; critical
  path, landmark, danger must still separate (06 §2.1). Detail
  that dies at game size is cut or enlarged, never defended by
  the enlargement. Report PASS/FAIL/NOT RUN per leg: silhouette,
  route legibility, landmark hierarchy, palette law, fog read,
  scale honesty, handoff completeness. Device proof NOT RUN
  until on POCO; editor/concept render ≠ device.

### 3A.5 Handoff — M2 meshes and Unity URP

- **To M2 (mesh lane, 137):** per-place mesh list derived from
  the locked keyframe (landmark first, then kit), tri budgets,
  scale in metres, base origin, facing, COL/LOD naming
  (`<Name>_LOD0/1/2`, `<Name>_COL`, 146 §6H), variant-keep list
  (old different = variant, never delete). M2 rules unchanged:
  mesh only, no textures, no mobs/characters, manifest required,
  nothing sent/shown below 90% QC/reviews. Current 59 M2 meshes
  are candidates against these sheets, not final; known weak
  identities (bush/hay/door/tree/boulder/fern/flowers/vine) and
  building-variety fixes are judged against the place keyframe.
- **To Unity URP (146):** GLB via glTFast, shared grey materials
  per role (no per-object variants in grey phase), prefab naming
  (`PF_…`, area-prefixed scenes `Ch1_Briarford_Grey`), simplified
  colliders, NavMesh intent, Addressables group per chapter/place
  planned before first build, culling/streaming notes for far
  views, performance budget stated (draws/tris/memory, 30 FPS
  floor) or NOT RUN. Screenshot comparison set filed by
  date+build; angle change = new labelled baseline.
- **Handoff manifest:** place keyframe hash, layout diagram,
  mesh list with budgets, material/light/fog state, open
  questions. Missing landmark/scale/light callout = build lane
  guesses = handoff FAIL, return to concept.

## 4. Brief first — no brief, no images

One page per concept task, in the ticket/evidence README:

1. Question being answered (one sentence, decidable).
2. Subject + state (Elyra idle A/B/C, halo state, damage state;
   or place + chapter beat).
3. Locks that apply (cite PB-D/31 lines, do not restate canon).
4. Style line (§1) + references with licence/ledger entry (131).
5. Variant axes and count (§5); what is frozen across variants.
6. Game-size proof plan (§7) and consistency reviewers (§8).
7. Handoff target: mesh (138/140), hair (142), face (143),
   texture (141), environment kit, portrait (67/122), or none
   (direction only, labelled as such).
8. Cost/time budget; image generation spend needs approval if paid.

## 5. Numbered variants — one axis at a time

- Always show variants **numbered** (user rule), same renderer/
  light/framing/scale across a set; label 1, 2, 3… on the sheet,
  never rely on chat order. Re-send numbered if asked.
- One axis changed per batch (halo state, scarf shape, bodice
  construction, palette family, landmark silhouette). Changing
  face + outfit + palette at once makes the verdict unreadable.
- Typical batch: 3–4 variants. More only when brief asks options.
  Losers stop after selection; no zombie variants carried forward.
- Each variant sheet records: brief link, prompt/settings or
  source, references used, locks checklist result, game-size crop.
- Selection records winner + named borrowings from losers + what
  was rejected and why (user taste history is direction: too much
  gold, oversized shards, armour swallowing outfit = reject).

## 6. Keyframe approval — lock one, then copy the style

- **Lock one good keyframe, get user look approval, then copy that
  style** (agreed 2026-12-28 after full-set redo loops). Do not
  repeatedly redo full sets; iterate the one frame.
- Keyframe packet: full-size image, game-size crop (§7), dark and
  light background, phone-in-context framing, locks checklist,
  consistency review (§8), manifest with SHA-256 of the exact
  approved file. Direction PASS ≠ keyframe PASS.
- User look verdict is final (PB-D14). Artist-review agents inform,
  never overrule, never replace the verdict. MC keyframe updates
  only inside hourly studio update unless user directly asks.
- On PASS: freeze keyframe as style lock; every derivative cites
  its hash. On FAIL: change only what verdict named, re-show the
  one frame, name what changed visually since last shown.
- A concept set built on an unapproved keyframe is candidate work
  at risk; label it, never present as progress toward final.

## 7. Game-size proof — detail must survive

- Show every character/environment concept at **game size**:
  isometric framing (PB-D7), character height on phone screen,
  town far/plaza angles from the fixed screenshot set (146 §6G).
- Proof crops: full sheet + game-size crop + labelled enlargement.
  Enlargement alone is not proof; if halo segments, spine cores,
  scarf shape, or landmark silhouette vanish at game size, the
  concept FAILS that leg regardless of close-up beauty.
- Grey-wire/mesh concepts: grey mesh with wire grid, no colour,
  same renderer/light for comparisons (user rules). Colour concept
  and grey mesh proof are separate artefacts; do not mix claims.
- Report PASS/FAIL/NOT RUN per leg: silhouette, identity locks,
  palette, game-size read, consistency, handoff completeness.
  Device proof NOT RUN until on POCO; editor render ≠ device.

## 8. Image generation workflow

1. **References first (131 ledger):** approved keyframe, Elyra
   turnaround/all-sides sheet, environment grey captures. Record
   source, licence, date. Never train/copy a living artist's or
   a game's assets; NieR-adjacent is construction/material
   language, not copied designs.
2. **Prompt from locks, not vibes:** style line (§1), subject state,
   frozen locks (§2/§3), one variant axis (§5), framing (front/
   back/left/right same-sides sheet, A-pose for model sheets,
   isometric for environment), plain background for turnarounds.
3. **Generate small, select hard:** 3–4 numbered variants, kill
   lock violations before showing user (centre panel, purple trim,
   floating crystals, ear units, chest core, spine leak to front,
   continuous spine strip, wrong eye colour, halo drift).
4. **Fix by edit, not full regen,** when one element is wrong
   (spine cores, halo, scarf length): targeted edit preserves the
   approved parts; full regen re-rolls identity.
5. **Consistency pass (§9)** before user packet; maker never
   self-approves. Reviewers check front/back/side agreement:
   hair length, scarf tails, skirt panels, boot height, halo
   segment count, palette placement.
6. **Record everything:** prompt, model/tool, settings, references,
   output hashes, verdict. Paid generation/credits: exact cost and
   user approval first. Free-trial outputs: check download/licence
   terms before relying on them (138).
7. Collage sheets are reference, not model input: image-to-3D
   needs true single front matching back (138); label collages
   "not model-ready" when pose/views are fused or inconsistent.

## 9. Consistency review

- Independent reviewers (not the maker) score: identity locks,
  silhouette, palette law, cross-view consistency, game-size read,
  construction believability (cloth layers, fasteners, seams),
  handoff completeness. PASS direction / FAIL production is a
  valid, common verdict — record both, do not average into PASS.
- Known failure patterns from Elyra cycles: purple overload, cream
  centre panel, floor-length cloak/scarf, robo too strong, spine
  chain/neck blue leak, halo changing between views, young/doll
  face, missing gloves, heels/chains creep, floating crystals
  returning, text/watermark artefacts, face/hair drift between
  views. Check these by name every time.
- Environment consistency: one chunky/detailed family read across
  kit, building variety (house/inn/shop/barn must not be identical
  boxes), vegetation identity readable, tri/detail economy sane
  (fern must not cost more than a house), old variants labelled.
- Review packet follows 126 + `skills/art-review/`; user verdict
  decides. Below-threshold work is not shown as done; M2 mesh rule
  (≥90% QC/reviews before send/show) applies to M2 lanes (137).

## 10. Handoff to 3D mesh / texture

Concept handoff sheet (production sheet, freeze point):

- Same-sides views: front/back/left/right, aligned scale, A-pose
  for characters, feet origin, height in metres (Elyra ~1.70 m
  body, halo above), ground line marked.
- Callouts: separate parts list (body one mesh; clothes, hair,
  scarf, halo, boots, gloves separate — 140 part split), material
  per part, geometry-vs-texture decision per detail (141: mesh
  what silhouettes, texture what surfaces), LOD/COL naming (146
  §6H), tri budget per part.
- Hair sheet → 142 (solid clumps, bob, fringe, side locks, halo/
  scarf clearance). Face sheet → 143 (proportions, eye/mouth,
  expressions, shape keys). Rig notes → 144 (halo head-rigid,
  scarf/skirt/hair chains, spine cores rigid). Animation states
  → 145 (idle A/B/C named on concept).
- Texture handoff only after mesh lock + user restarts textures:
  palette swatches with hex, material references, wear/corruption
  level, emissive parts (crystal, spine cores, telegraphs RED).
- Environment handoff: grey kit list, landmark placement intent,
  material families, variant keep list; M2 meshes only/no textures
  until user changes scope.
- Handoff manifest: concept hash, keyframe hash, locks checklist,
  budgets, open questions. Missing callout = 3D lane guesses =
  handoff FAIL, return to concept.

## 11. QC checklist (copy into ticket)

- [ ] Brief question decidable; locks cited; style line stated
- [ ] Variants numbered, one axis, same renderer/light/framing
- [ ] Lock violations killed before user packet (§8.3 list)
- [ ] Game-size crop shown; silhouette/identity read PASS/FAIL
- [ ] Consistency review by non-maker; PASS/FAIL recorded honestly
- [ ] Keyframe packet complete or labelled direction-only candidate
- [ ] User verdict recorded; winner + borrowings + rejections named
- [ ] Handoff sheet complete (§10) or handoff NOT RUN with owner
- [ ] Prompts/references/licences/hashes recorded (131); spend approved
- [ ] World (§3A): place sheet + layout diagram + grey keyframe;
      landmark hierarchy, route legibility, fog/light state named;
      squint test at game size; M2 mesh list + Unity URP handoff
      manifest, or NOT RUN with owner
- [ ] Candidate never shown as done; strictly-final art stays 0
      until validator + review + integration + user verdict

## 12. Anti-patterns

- Full-set redo instead of one keyframe iteration.
- Unnumbered variants, mixed renderer/light comparisons.
- VRoid-clean or toon-flat drift; NieR copying instead of adjacent
  construction language.
- Colour concept used to smuggle texture production into grey phase.
- Collage sheet sent to image-to-3D as if model-ready.
- Maker self-QC, averaged PASS, candidate shown as final.
- Concept detail that only exists in enlargement, dead at game size.
- Pretty landscape with no landmark hierarchy, route read, or scale
  figure; fog/post hiding telegraphs; identical-box buildings;
  world concept resurrecting the deleted map as active layout.
