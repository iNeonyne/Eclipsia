# Chapter 1 People — Design + Custom-Made Art Specs (for M2)

Date: 2026-12-30. Status: **CANDIDATE design, user verdict owed. Chapter 1
NOT READY, Gate 1A 0/18, strictly-final art 0.** Nothing here is final art.
Sources: Cainos House Style Bible + Style Sheet (same evidence tree),
Chapter 1 spine/beat sheet (crater → sanctuary/Dawnbrand → resonance gate →
Remnant → Briarford meal), user rulings 2026-12-29/30.

User direction applied: stop generated-from-scratch art as default; use
downloaded assets + small edits for variants; **exception: custom-fit models
made to the Cainos bible** (houses first, then people to match). M2 makes the
art; this doc is the detailed brief M2 must follow. Raw Cainos/store PNGs are
never sent to M2, never committed to the public repo — hexes/measurements only.

---

## 1. The scale decision (must be declared on every asset)

Cainos native human = **21×48 px** on 32 px tiles; door 37×50; trees
120–139 tall; houses (Village geometry) roof 55–65% of height, cottage
160×192, house 192×256, inn 256×288.

- **Author everything at Cainos native tier** (people ≈48 px body). Display
  integer-scaled in game (2× = 96 px at 720p, 3× = 144 px ≈ the old 150 px
  readability target). Integer scale keeps hard pixel clusters; non-integer
  scale is why earlier cast read "not pixel art enough".
- Elyra's old ~150 px standalone tier is **retired as an authoring size**;
  it survives only as a display-scale test (2× vs 3×, user picks on device).
- Every proof: native 1× + 2× + 3×, beside a Cainos door/tree/house front,
  on Cainos grass `#72751B`. No proof on white/transparent alone.

## 2. Family rules — one cast, one town (fixes "MC out of place")

All people share, no exceptions:

| Element | Spec |
|---|---|
| Proportions | Adults 3.2–3.6 heads; head ≈13–15 px tall native; Elyra elegant end 3.5, townsfolk broader 3.2 |
| Width | Adult body 20–26 px native (Elyra slimmest 20, Alba broadest 27); cape/scarf may exceed, body may not |
| Outline | 1 px, `#4F2913` family (`#482413→#5B4435`), never black; interior edges softened `#5A3B27` |
| Palette | Cainos Basic ramps only (see §3); body L47–L146; accents L150+ tiny only |
| Shading | Flat clusters + painterly micro-variation inside ramps; 6–12 L steps; soft top light; no gradients, no pillow shading, no per-pixel noise |
| Shadow | Baked contact shadow `#39160A` 30% (or `#38170D` 20%), warm brown, soft edge, ellipse under feet ≈ body width |
| Perspective | High top-down, south-face dominant; top of head/shoulders visible; no side-view, no iso diamond |
| Directions | 8 played; author S/SE/E/NE/N, mirror W/SW/NW (asymmetric details: note mirror flips — Elyra halo symmetric by lock, scarf tail flips acceptable, Alba apron pocket flips acceptable) |
| Anchor | Bottom-centre, feet on ground line; canvas padding ≥4 px sides/top for halo/cape/weapon arcs |
| Alpha | Binary only; no semi-transparent fringe |
| Readability | Silhouette + 2 identity colours must read at native 48 px and at 2× on phone; detail that vanishes at 48 px is cut, not shrunk |

## 3. Palette (exact Cainos Basic hexes; people use these ramps)

- Grass/ground context: `#72751B`, speckle `#636917–#7F8226`
- Stone/wall: `#5F554C → #665F58 → #676159 → #767469 → #868579 → #94928B`
- Path neutrals: `#7C7B6E → #939189`
- Wood/outline: `#482413 → #4F2913 → #56321C → #5A3B27 → #5B4435`,
  props wood up to `#765B3C → #836A4D → #957D5D`
- Leaf: `#575112 → #888431`; trunk `#563915 → #67511B`
- Shadow: `#39160A` 30% / `#38170D` 20%; opaque dark `#311512`
- Guardrails: warm neutrals hue 37–51°, olive greens 57–62°, never
  blue-grey neutrals, no pure black/white, no saturated red except
  telegraph RED (combat only, never clothing).

Character accent colours are **derived inside these guardrails** (muted,
warm-shifted), not imported saturated: Elyra vivid purple is the one
approved saturation exception (user picked vivid purple variant 3), kept
small-area (scarf/cape lining) so town stays muted around her.

Skin/hair ramps (candidate, to palette-lock against Basic props wood):
skin light `#C9A689→#A87F5F→#7E5A41`, skin mid `#A87F5F→#7E5A41→#5B4435`,
skin deep `#7E5A41→#5B4435→#482413`; hair white `#AAA79D→#94928B→#767469`
(never pure white), hair brown = wood ramp, hair black-brown `#311512→#482413`.

## 4. The people

### 4.1 Elyra — protagonist (locks preserved)
- Role/arc Ch1: created guardian, wakes in crater, protects, first
  food/rest/care seed at Alba's meal. Personhood reads in idle: breathing,
  scarf lift, looks at food/ordinary things.
- Silhouette: slim elegant 3.5 heads, body 20 px wide, total sprite
  48×64 canvas (body 48, halo above, cape behind). **Petal skirt shape
  liked by user (redo variant 2 skirt) — keep that silhouette, restyle to
  family rules** (hard clusters, Cainos palette, 1 px outline).
- Locks: white bob, crimson eyes (tiny accent, 1–2 px at native — if it
  reads as noise at 48 px, deepen to dark red-brown), thin gold halo ring
  with diamond top (symmetric), purple scarf + cape lining (vivid, small
  area), black sleeveless dress, gold trim (muted gold inside props-wood
  ramp top `#957D5D` + one accent step, not yellow), waist gem, gloves,
  thigh boots, open back, **no spine cores, no idle weapon, no floating
  crystals**. Centre triangle/panels removed — do not re-add.
- Combat: one crystal blade Ch1 (A-114), shards assemble on attack only,
  vanish after; different weapon forms are later chapters, do not draw.
- Animations: idle 4f, walk 8f, run 8f, dash 4f+afterimage (VFX lane),
  attack combo 3 hits (blade assemble → slash arc → shards disperse),
  hurt 2f, interact/crank push 4f, sit/eat 4f (meal beat), sleep/rest 2f.
  8 directions for idle/walk/run; attack S/E/N + mirror minimum.

### 4.2 Nia — companion, finds Elyra with Maren
- Role: wants Elyra to be a person, not an omen; stubborn; practical road
  knowledge (crank, markers, way back). Grief arc is Ch3 — Ch1 warm/alive.
- Silhouette: shorter than Elyra, 3.2 heads, body 42 px tall, 22 wide;
  canvas 40×56. Reads younger/smaller beside Elyra without being a child.
- Look (candidate): dark brown hair in practical tied-back style (wood
  ramp), olive/leaf-ramp travel clothes (`#575112→#888431`), warm stone
  scarf or hood down, satchel + bedroll (props wood), sturdy boots, no
  armour, no weapon drawn in Ch1 town scenes.
- Animations: idle 4f, walk 8f, run 8f (escort), crank push 4f, point/
  talk gesture 2f, sit/eat 4f. 8-dir idle/walk.

### 4.3 Maren Holt — companion, sanctuary/road keeper
- Role: knows sanctuary note, gate, shrine custom; measured, dry.
- Silhouette: tallest human, 3.6 heads, body 52 px, 24 wide; canvas 44×64.
  Upright, still — contrast Nia's motion and Elyra's elegance.
- Look (candidate): grey-streaked dark hair (stone ramp streaks), long
  warm-grey coat/robe (wall ramp `#665F58→#868579`), dark wood belt,
  staff or road-marker pole carried vertical (props wood), small lantern
  (warm accent, unlit by day). No armour, no holy glow.
- Animations: idle 4f (staff plant), walk 8f, crank push 4f, raise-banner
  4f (branch beat), talk 2f. 8-dir idle/walk.

### 4.4 Sister Alba — Briarford, Alba's Hearth (inn/kitchen)
- Role: feeds people, keeps register; care as control flaw; meal payoff.
  Public-tier knowledge only — never references shards/Dawnbrand/creator.
- Silhouette: broadest, 3.2 heads, body 46 px, 27 wide; canvas 44×60.
  Apron mass = identity shape.
- Look (candidate): hair bun (brown ramp), warm cream-muted dress kept
  inside L≤146 (use `#AAA79D` family, not Village cream `#CCC0B0`),
  stone-grey apron, rolled sleeves, ladle or bowl prop in kitchen idle,
  keys/register book at counter. Warm, lived-in, not saintly.
- Animations: idle 4f, walk 8f (kitchen/tables routine), serve/carry bowl
  4f, stir pot 4f, talk 2f, sit 2f. 4-dir minimum (S/E/N+mirror), 8 preferred.

### 4.5 Millow Repairer — Second Bowl delivery (existing speaker)
- Silhouette: stocky 3.2 heads, 45 px, 26 wide; canvas 44×60.
- Look (candidate): rolled sleeves, leather apron (wood ramp), tool belt,
  hammer/wrench prop, soot-dark hands (dark wood ramp, not black).
- Animations: idle, walk, hammer/workbench 4f, talk, carry bowl receive 2f.

### 4.6 Ford Trader — Second Bowl delivery (existing speaker)
- Silhouette: lean 3.4 heads, 48 px, 22 wide; canvas 44×64.
- Look (candidate): travel coat (path neutrals), wide hat (props wood),
  pack + scales/ledger prop, ford-keeper pole. Weathered, not wealthy.
- Animations: idle, walk, talk, ledger write 2f, point-to-road 2f.

### 4.7 Briarford townsfolk — archetypes (candidate IDs, not canon names)
Small-edit variants from 4 base bodies; identity by silhouette prop +
2 colours, never by saturated recolour alone:
1. Smith — broad, apron, hammer, forge idle.
2. Stall keeper — medium, awning-stripe scarf (muted), crate carry.
3. Farmer/orchard keeper — hat, basket, hoe prop.
4. Elder — shorter 40 px, stooped 1–2 px, cane, shawl (stone ramp).
5. Child — 32 px body, 2.6 heads, canvas 32×44, run/play idle; keep
   proportions family-consistent, not a shrunk adult.
6. Ford/gate keeper — coat, pole/lantern, stands post (mostly idle/talk).
7. Fisher/river worker — rolled trousers, net/bucket prop (river NW→ford).
8. Baker/mill hand — flour-dusted apron (pale cloth accent), sack carry.
Each: idle 4f, walk 8f, work-loop 4f, talk 2f; 4-dir min. Skin/hair ramp
variants across cast (light/mid/deep) assigned per archetype, recorded in
asset list so town does not clone one face.

### 4.8 Remnant of the Field — Ch1 boss (not a person; listed for scale)
- Sharp vs Briarford rounded/warm (locked contrast). Canvas 128×160,
  body ≈96–112 px tall native (≈2× Elyra), footprint 64×32.
- Look: ash/stone-ramp broken guardian shape, corruption purple threads
  (Elyra purple darkened/desaturated — same family, wrong note), no face
  readability at distance, RED telegraph shapes only in attack tells
  (shape+colour, never colour alone).
- Animations: idle sway 6f, advance 8f, telegraph windup/active/recovery
  per frame-data (startup/active/recovery authored, tunable), stagger 2f,
  cleanse/death dissolve 8f. S/E/N + mirror.

### 4.9 Corruption mobs (pocket/first-fight)
- Husk (small): canvas 40×48, body 36 px, hunched, ash + purple thread
  accents, separation/steering readable at game size.
- Brute (if level lane confirms count): canvas 64×80, body 64 px.
- Animations: idle, move, telegraph, hit, death dissolve. No gore.

## 5. Portraits / UI faces
- Dialogue portraits: 96×96 native (display 2×), same palette/outline
  family, bust crop, expressions: neutral/talk/hurt-or-sad/smile for
  Elyra, Nia, Maren, Alba; neutral/talk for Repairer/Trader. Portrait must
  match sprite hair/outfit colours exactly (sample hexes from sprite).
- Icons: Cainos Icon Pack style is UI-only reference; custom icons 32×32,
  painterly clusters, warm outline — crystal blade, bowl, banner, marker,
  gate crank, corruption thread.

## 6. Houses/props people need (custom-fit, bible geometry)
Already specced in House Bible §4–6; Ch1 set: cottage 160×192, house
192×256, Alba's Hearth inn 256×288 (sign, kitchen chimney smoke, tables
outside), smithy (forge glow accent, anvil), stall 96×96, sanctuary,
resonance gate, banner shrine (raised + fallen states), grave markers
(tended + leaning states), ford gate, market green props. Basic palette +
Village geometry; roof 55–65%, straight ridge/eaves, countable shingles,
door 32×48–64 on ground line, contact shadow warm 20–30%.

## 7. Workflow for M2 (teach-back summary; full workflow sent separately)
1. Brief per asset from §4–6 + asset-list row. One asset, one claim.
2. Generate geometry first (silhouette/proportions), reject rounded/
   painterly before colour. No raw store art fed to any model.
3. Pixel Snapper (free CLI) cleanup → Unfaker fixed Cainos palette-lock →
   manual cluster cleanup (outline, anchor, binary alpha, shadow).
4. Proof: native 1×/2×/3× beside door/tree/house on Cainos grass,
   numbered, greyscale check (value tiers must not merge).
5. Independent QC ≥90, no FAIL rows (§8) before showing; makers never
   self-QC. Candidate only until user look verdict + integration.
6. Variants by small edits only (recolour inside ramps, prop swap, flip,
   awning/sign/planter). No off-palette roofs/clothes, no new silhouette
   per townsfolk.
7. Deliver: native PNG(s), sheet + frame map JSON, palette list, proof,
   provenance note (generated/custom-fit vs downloaded-asset edit).

## 8. QC checklist (fail = not sendable)
- [ ] Family: proportions/width/outline/shadow per §2; Elyra not out of place beside Nia/Maren/Alba at same scale
- [ ] Palette 100% inside §3 ramps (+ approved Elyra purple/gold accents); L47–L146 body; zero black outline
- [ ] Hard pixel clusters at native; integer-scale proof crisp; no mixels/blur/semi-alpha fringe
- [ ] Silhouette + identity colours read at 48 px native and 2× phone size
- [ ] Locks: Elyra no idle weapon/crystals/cores/panels; A-114 one blade attack-only; RED telegraph only
- [ ] Anchor bottom-centre, feet ground line, padding, binary alpha, sheet frame map correct
- [ ] Beside-Cainos proof (door/tree/house/grass) same value tier
- [ ] Animation: contact feet no sliding at walk speed, mirror dirs checked, telegraph startup/active/recovery readable

## 9. Order of work (hook first 5 minutes)
1. Elyra keyframe (petal skirt, family style) → user verdict → 8-dir set.
2. Nia + Maren (found scene) keyframes beside Elyra.
3. Remnant + husk (first fight/gate) + RED telegraph proof.
4. Alba + Hearth interior/exterior (meal payoff).
5. Repairer/Trader + townsfolk archetypes (density, routines).
6. Portraits/icons, house variants, shrine/graves state swaps.
Device proof (POCO, 2× vs 3×) before mass production — scope lock.

## 10. Independent QC fixes (71/100 FAIL → binding overrides, 2026-12-30)
These override earlier text where they conflict. Re-QC owed before M2 mass work.
1. Source rule restored: downloaded assets are default (Cainos Basic/Icons terrain/props/trees; No Empty Streets/Andbri/Jstn people/prop bases where licence allows, small edits only, provenance+licence per row). Custom-fit exception only for: Elyra/Nia/Maren/Alba/Remnant/husk keyframes, houses (no Cainos houses exist), gate/shrine/sanctuary. Townsfolk/stall/props = downloaded base + small edits, base named in CSV.
2. Sequence: house keyframe + Elyra keyframe first (parallel claims), user verdict + device 2x/3x proof hold before any full set/mass production. CSV priority does not override hold.
3. Exact accent hexes (only approved exceptions): Elyra purple scarf #6B3FA0, cape lining #54307E, gold trim #957D5D with accent #B08D57 (tiny), dress dark cloth #311512 (named dark exception, never pure black), crimson eyes #8E2F35 (tiny identity exception, not telegraph), Remnant purple #4A2A63, lantern/forge glow #C6A740 (tiny). All other colours inside §3 ramps, body L47-L146.
4. Skin/hair corrected inside guardrails: skin light #B98A68→#966F52→#6E4F3A; white hair #9A968C→#868579→#665F58; Alba dress #8F8B7F family (not #AAA79D large area; #AAA79D tiny accent only).
5. Proportions corrected: adult width 20-26 (Alba 26), Maren 50px/3.5 heads (door 50px, lintel above), Trader 3.2 heads, Elyra slimmest/most elegant by width+skirt not height alone.
6. Alpha: sprite body binary alpha; contact shadow is the sole alpha exception, separate shadow layer/sprite #39160A 30%, anchor at feet ground line, Y-sort origin at feet, shadow does not affect collision.
7. Proof ownership: M2 delivers transparent native + proof on flat #72751B; Lane A composites beside real Cainos door/tree/house locally (raw store art never sent to M2).
8. Pixel Snapper: ban lifted by user 2026-12-30 01:16, free CLI only; AGENTS.md ban wording is stale history. Unfaker palette-lock still required (Snapper palette collapses).
9. CSV is per-frame canvas; added provenance/dependency/hold columns in revision rows; skin/hair assignment: smith mid/brown, stall light/brown, farmer mid/black-brown, elder light/grey, child mid/brown, keeper deep/black-brown, fisher deep/black-brown, baker light/brown.
10. Missing hook assets added to CSV: crater set, Dawnbrand VFX, blade/shard/slash canvas 96x96 attack overlay, dash afterimage, RED telegraph shapes, Hearth interior/meal set, terrain/tree/prop downloaded set, smoke/forge VFX.
11. Animation timing: idle 6fps, walk 8fps at 64px/s native, run 10fps 96px/s, attack startup/active/recovery frames in frame-data doc (Remnant windup 0.65s/active 0.18s/recovery 0.70s starting values), husk hit2 death6. Alba 4-dir Ch1 (8-dir cut).
12. Sizes: smithy 256x288 bible tier; graves 24x32; portraits 96x96 declared UI-tier exception (not world native); sanctuary/gate/shrine/ford footprints = canvas minus roof overhang, recorded per asset on delivery.
