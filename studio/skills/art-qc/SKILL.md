---
name: art-qc
description: QC checklist for Eclipsia 2D art — Cainos style fit, hard pixel clusters, palette, outline, shadow, native scale/proportions, house/people geometry and perspective, tile transitions/cuts/seams/repeat-lock, and game-size readability. Use to review any sprite, house, cast/mob, prop, tile/transition set, UI/icon or town art proof before showing it, when art is rejected as not pixel-art enough / out of place / smooth / cloned / cut, or when teaching M2 the art bar. QC only, not making: cainos-style-copy owns how to copy the style, tileset-style-matching owns general fit method + 9 elements, pixel-art owns craft, world-layout-qc owns town layout, independent-qc owns QC method.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/art-qc/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

> **ISO LOCK 2026-12-30:** isometric true 2:1 Cainos-style, tile 64×32, day/night+static lights; bible `Eclipsia/studio/evidence/iso-lock-2026-12-30/`. Top-down wording below superseded where it conflicts.

# Art QC

User order 2026-12-30: "And skill for art qc" (after world-layout-qc).
Reviewer is named **QC** only. **Maker never self-QCs** — maker score,
maker proof captions and maker "QC 90+" claims are evidence to check,
never the verdict (see `independent-qc` for method/evidence contract;
this skill owns the art axes and thresholds).

Candidate ≠ done. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final
art 0 until validator + QC + integration + **user look verdict**
(final). Art QC PASS means "move on to next lane", never "final art".
User verdict overrules any score, both ways: user "looks bad" at QC 85
= FAIL/redo; user approves below bar = move on, defects recorded.

## Move-on bar (user, 2026-12-30)

- **QC ≥80/100 = move on** (user 2026-12-30 03:08, supersedes ≥70).
  Do not loop perfection; record defects, fix in integration/next cycle.
  This supersedes the older ≥90 sendable bar in `cainos-style-copy`
  for move-on decisions (≥90 remains "excellent", not required).
- **<80 = redo** the failing axes, then re-QC changed + regression axes.
- **Blocker = FAIL at any score:** style-fit <80; raw store art committed to public
  repo / sent to M2 / fed to an image model; provenance or licence
  unknown; canon lock broken (Elyra idle weapon/crystals/floating
  shards, centre panels/triangle cloth, spine cores, RED used for
  non-telegraph); identity unreadable at game size (silhouette/role
  lost at native + 2× phone); mixed scale tiers in one scene
  (150px authoring beside 48px Cainos); baked blur/mixels/non-integer
  rescale that cleanup cannot recover (redraw required); tile set with
  visible cuts/seams/repeat-lock at game size in repeat proof.
  Fix blockers before moving on.
- Unmeasured axis = **NOT RUN**, named in report, never blended into
  PASS. Device look/FPS/touch, in-engine Y-sort/collision and user
  verdict are NOT RUN until actually run on the POCO / by the user.
- Score from measurements (px, %, hexes, counts), not vibes.
  "Looks Cainos / QC 90" with no numbers = FAIL the QC itself.

## Inputs QC must have before scoring

Claim that can fail (which asset/set, which version, keyframe or set)
· native PNG(s) at 1× with dimensions + anchor declared · tier
declared (Cainos iso: 64×32 tile, ~48px human, display integer
2×/3×) · provenance per asset (downloaded pack + licence, or
custom-fit exception + workflow) · palette used · what changed since
last QC (regression axes). Missing input = that axis NOT RUN.

Proof set: numbered sheet — native 1× + 2×/3× + 1280×720 game-size
scene beside real Cainos same scale (Lane A composites; raw proof
DO-NOT-COMMIT) + greyscale. Tiles add 4×4 repeat + 3×3 transition
block (+ 10×10 for ground fields). People add beside cast + house.
Judge native/game size first, zoomed detail second: pretty at 4×,
mush at 1× = FAIL.

## Scoring — 8 axes, 100 points

| # | Axis | Pts |
|---|---|---:|
| 1 | Cainos style fit + value tier | 15 |
| 2 | Pixel clusters + native resolution | 15 |
| 3 | Palette | 15 |
| 4 | Outline + shadow | 10 |
| 5 | Scale + proportions | 10 |
| 6 | Geometry + perspective + silhouette | 15 |
| 7 | Tiles / transitions / cuts / seams | 10 |
| 8 | Game-size readability + scene fit | 10 |

Each axis: PASS / FAIL / NOT RUN + measured evidence + points.
Overall = sum. ≥80, style-fit ≥80, and no Blocker = move on. Any axis FAIL is
recorded with owner + fix, even when overall moves on.
Axis 7 N/A for non-tile art: mark N/A, rescale remaining 90 → 100,
say so in report (never award free points silently).

### 1. Cainos style fit + value tier (15)

- [ ] **Basic palette muted + Village geometry.** Village brightness
      (cream plaster, bright tan, bright grass) on Basic terrain =
      pasted-on = FAIL. Whole-town tier move only if terrain moves too.
- [ ] Body luminance **L47–L146**; L150+ accent-only tiny areas
      (lantern `#C6A740`, pale cloth `#AAA79D`). Measure min/max/mean L.
- [ ] Flat grounds, busy objects: ground one base dominates
      (grass `#72751B` ~95%), props/houses clustered micro-variation
      inside ramps. 3-flat-colour house clashes; photo noise clashes.
- [ ] Source rule kept (iso scope): world art mostly custom;
      downloaded+small-edit UI/icons/proven edit-use only. Name base + licence.
- [ ] Beside real Cainos same scale it reads as same game (proof, not
      assertion). Epic Interiors exterior sampling = FAIL (clash).

### 2. Pixel clusters + native resolution (15)

User rejects: cast "don't look pixel art enough", Elyra "way out of
place" — smooth/painterly is the known failure mode.

- [ ] **Hard pixel clusters** at native size; cluster size matched to
      anchor (Cainos props), detail that vanishes at 48px is cut.
- [ ] No mixels (mixed pixel sizes), no blur/gradient shading, no
      semi-alpha fringe: **binary alpha** (shadow sole exception,
      separate layer). Count alpha values; >2 body values = FAIL.
- [ ] Isolated single px low (report %; Snapper-cleaned Elyra ref
      ~17.6% isolated vs Unfaker 22.9% — lower is cleaner, trend matters).
- [ ] Authored at native (48px family / 64×32 iso tiles), integer display
      2×/3× only. Non-integer rescale of a finished sprite = FAIL.
- [ ] Colour count sane for native size (report count; thousands of
      colours on a 48px sprite = uncleaned generation = FAIL).

### 3. Palette (15)

Exact ramps (`cainos-style-copy` owns table; QC measures against it):

- [ ] ≥95% body px inside Cainos ramps + approved accents; report
      exact % and top off-palette hexes. Grass `#72751B`, path
      `#7C7B6E→#939189`, stone `#878579`, wall/roof
      `#5F554C→#94928B`, wood/outline `#482413→#5B4435`, leaf
      `#575112→#888431`.
- [ ] Adjacent ramp steps **6–12 L**; greens olive hue **57–62°**;
      neutrals warm hue **37–51°**, never blue-grey.
- [ ] **No pure black/white, no red/orange/blue roof**, no magenta/
      olive/slate off-palette roof variants, no saturated mob crystals.
- [ ] Approved accents tiny + exact only: Elyra purple `#6B3FA0`,
      cape `#54307E`, gold `#957D5D`+`#B08D57`, dress `#311512`,
      eyes `#8E2F35`, Remnant `#4A2A63`. RED = telegraph only.
- [ ] New hue (water/corruption) = extension ramp: same value band,
      step spacing, saturation ceiling as anchor. Invented bright
      teal water = FAIL until user verdict (known transition defect).

### 4. Outline + shadow (10)

- [ ] Outline **1px native, `#4F2913` family** (plant `#563915`),
      ≥90% of edge px in family (measure), **never black**, no uniform
      vector line, breaks at ground contact / lit top edges.
- [ ] Shadow **warm brown, never grey/black**: baked `#39160A` ~30%
      or contact `#38170D` ~20%, soft/feathered NW diamond-ellipse 2:1, under every
      grounded thing. No shadow = floating = FAIL. Hard ellipse = FAIL.
- [ ] Greyscale proof: outline/shadow still separate sprite from ground.

### 5. Scale + proportions (10)

- [ ] Tier declared and single: 64×32 iso tiles, human ~48px native
      (Cainos 21×48), display 2×/3×. 150px authoring = retired tier.
- [ ] People one family: adults **3.2–3.6 heads** (head 13–15px),
      width **20–26px**, body ~42–52px; Elyra slimmest, Alba broadest,
      nobody doll-like beside broad cast or vice versa. Measure heads.
- [ ] Whole-tile footprint diamond, footprint-centre anchor (characters feet centre), feet/door
      bottom on ground line, padding ≥4px (halo/cape/arcs), Y-sort
      origin at feet. Door **1 tile-edge ×48px**; window ~16×24.
- [ ] Beside cast + house + props same proof: nobody giant/tiny,
      NPC vs door scale correct, stalls not wider than houses.

### 6. Geometry + perspective + silhouette (15)

- [ ] Perspective: **iso true 2:1**, balanced SW/SE walls+roofs,
      SE sun/SW shade, roof 55–65%, day+night read, no top-down/side
      drift. Roof planes flat, eaves straight diagonals.
- [ ] Houses: **roof 55–65% of height** (correct Cainos, not defect),
      both ridge orientations, overhang 8–16px, shingles large
      countable (12–20px wide) staggered — gravel/brick noise at 1×
      = too small = FAIL. Stone ground + wood/timber upper + gable,
      beam lines, chimney stone with cap through roof (flush patch
      chimney FAIL). No curves/pillow/hip/dormers. Native sizes:
      cottage 160×192, house 192×256, inn/smithy 256×288.
- [ ] People/mobs: silhouette + 2 identity colours read at native;
      Elyra locks (white bob not pure white, halo+diamond symmetric,
      purple scarf/cape, black dress gold trim, **petal skirt shape**,
      gloves readable not bare, thigh boots, no panels/cores/idle
      weapon); mobs sharp/fractured corruption shape language.
- [ ] Silhouette readable filled black at game size; no clone-stamped
      identical silhouettes in a set/row (small-edit variants only:
      roof value in ramp, awning/sign/planter, chimney side).

### 7. Tiles / transitions / cuts / seams (10)

User reject: transitions "some cuts" — QC 58, cuts confirmed.

- [ ] **No visible cuts/seams** at game size: 4×4 repeat + 3×3
      transition block + 10×10 ground field proofs inspected at 1×
      and 3× zoom. Stepped/graph-paper edge = FAIL (Blocker in set).
- [ ] Edge motif first: broken organic cluster boundary (tufts,
      stones, worn dirt) in receiving material's ramp, 4–10px native
      intrusion, speckle density fading across, no dark outline stroke
      around paths, no dotted fringe.
- [ ] No repeat-lock: speckle/detail does not repeat every tile,
      woven/patterned water FAIL, ≥4 variants per mask or edge noise
      crossing tile borders. Variants differ in detail, not value.
- [ ] Full autotile set incl. corners/inner corners (scheme declared:
      47-blob / dual-grid / Wang), paths connect door-to-door,
      path-vs-grass contrast ≥9 L, path/stone values separated by
      more than slab grid alone.
- [ ] Grounds near-flat base+speckle, never gradient field, never
      dense noise; loud detail on decal layer; collision on grid.

### 8. Game-size readability + scene fit (10)

- [ ] 1280×720 scene proof: asset reads at phone size, identity/role
      clear, detail survives (gold micro-noise vanishing at 48–96px
      = cut it), dark-on-dark merge checked (dress/cape, mob/ground).
- [ ] Scene density: no empty ground bands (user "way too empty"),
      vignettes/clutter present, routes/telegraphs/doors clear,
      market icons read as goods not blobs. Layout axes themselves
      scored by `world-layout-qc`, not double-counted here.
- [ ] Animation/set consistency if claimed: 8 dirs (author 5+mirror),
      frame anchor stable, no drift/mixel change between frames,
      walk/attack readable. Single pose claimed as set = FAIL.
- [ ] UI/icons/portraits if claimed: 32×32 icons painterly UI-only,
      portraits 96×96 match sprite identity, HUD readable mobile,
      no glossy casual/Photoshop look.

## Context-first super-custom QC (user, 2026-12-30 02:43)

Super-custom assets (Elyra/cast keyframes, houses/inn/smithy,
gate/shrine/sanctuary, Remnant/boss, bridge/cliff/stairs/
waterfall, landmarks) are made for a **named place**, never
generic-then-placed. QC requires the written brief before scoring:
exact location/plot, neighbours, ground/elevation `E`, door/path/
bridge alignment, footprint/collision/Y-sort anchor, scale vs
Elyra/house/64×32 tile, palette/light/shadow of the surroundings,
camera/game size, states/animation, player action there.
Greybox slot first, measured, asset fitted to slot.

- **Proof required:** in-situ 1280×720 at game size in the real
  place (neighbours + Elyra scale reference) **plus** isolated
  numbered shots. **Isolated-only proof = blocker**, unscored
  until in-situ proof exists — a pretty sheet is not evidence.
- **Blockers (fail any score):** wrong footprint/door/path/
  elevation fit vs brief; neighbour clash (value/silhouette/
  outline/story); connector not joining its named levels;
  landmark unreadable from its route decision; recolour-only
  "variant" of a super-custom piece (variants differ by
  place/function).
- Examples: bridge judged by river width + bank heights + deck/
  underpass; stairs by level diff + mouth alignment; inn by
  Market Green terrace + door-to-path; Elyra beside cast+house;
  shrine by hilltop + stair axis + sightline.

## Known failures — encode, don't repeat

Independent QC review 2026-12-30, nothing PASS, final art 0:
Elyra open-gap **48** (body rejected), redo Classic **72** (closest, redo under ≥80), Petal **68** (skirt shape liked, style rejected),
Regal **70**; cast+mobs **66** (not pixel enough, MC out of place);
town vignette **58** (too empty), dense **62**, assets-only remake
**57** (mixed packs clash), Cainos-only **54** (no houses in Basic),
house alone **55** (roof slab, door <1 tile), town+house×6 **63**
(best town direction), transitions **58** (cuts/seams/repeat).
Recurring defects: painterly smooth, shaggy hair not bob, gloves read
bare, dress/cape dark merge, vivid purple vs muted Cainos, native
~115×200 not 48px family, brown monotony, checker paths dissolving,
stairs/arches to nowhere, invented teal water.

## Report format

```
Art QC — <asset/set + version> — QC <score>/100 — MOVE ON / REDO / BLOCKER
Tier/scale: <native px, display> · Provenance: <pack+licence / custom exception>
| Axis | Pts | PASS/FAIL/NOT RUN | Measured evidence |
Blockers: <none / list>
Defects to fix (owner + fix): <even when moving on>
NOT RUN: device look/FPS/touch, in-engine, user verdict (as applicable)
Proof: <numbered sheet path, DO-NOT-COMMIT if raw store art>
Candidate only, final art 0 until user verdict.
```

## Failure quick-fix

| Symptom | Fix |
|---|---|
| Smooth/painterly, not pixel enough | Snapper free CLI 32 → Unfaker palette-lock → manual hard clusters at native |
| Pasted-on / out of place | Tier check: Basic palette + Village geometry, shadow, SE/SW planes, beside-top-down proof |
| Flat/crude (Pillow-procedural) | Cluster count/size inside ramps; generation + hand cleanup, scripts QC/proof only |
| Roof slab / gravel shingles | Straight planes, roof 55–65%, shingles 12–20px wide countable, door 1 tile-edge ×48px |
| Too big/small beside cast/house | Redraw on 48px grid, never rescale finished sprite |
| Transition cuts/seams | Edge noise crossing tiles, 4 variants/mask, shore band, 10×10 repeat proof |
| Dark merge / mush at 48px | Value separation ≥6–12 L steps, cut micro-detail, bigger identity shapes |
| Clone row / empty scene | Small-edit variants, vignettes/clutter, fill corners (layout: world-layout-qc) |

## Teach M2 (send verbatim, keep updated)

> M2 art QC iso-first: reviewer QC only, maker never self-QCs.
> **Total QC >=80 AND style-fit >=80/100, else BLOCKER FAIL any
> total** (iso house lost style, QC78.6 inflated). True 2:1 tile
> 64x32, SE lit/SW 1-2 steps darker, NW diamond shadow. Score
> measured per plane: top-colour share, colours/clusters per 1k px,
> shingle 12-20px/stone/timber counts, material proportions, palette
> 100% exact Cainos Basic ramps L47-146, outline 1px #4F2913 >=90%
> never black, props density 6-10/house frontage. Proof beside
> top-down Cainos matched scale + in-situ day/night 1280x720;
> missing = style-fit NOT RUN, no move-on. Anchors reserved
> door/sign/smoke/laundry/lamp/window/chimney, moving parked.
> Day/night grades + static pools <=8 real lights; Laigter normal
> maps A/B only, never style fix. Blockers: raw store art, licence,
> canon, unreadable, mixed tiers, blur/mixels, tile cuts/seams.
> Report rubric scores+evidence+NOT RUN. Candidate, user verdict final.

## ISO style-fit blocker (user 2026-12-30 03:07/03:08)

Iso house "lost the style", QC 78.6 inflated. **Total ≥80 AND
style-fit ≥80/100, else BLOCKER FAIL regardless of total.** Score
style-fit separately with measured per-plane density (canonical table
`cainos-style-copy`): top-colour share, colours/clusters per 1k px,
shingle/stone/timber counts+sizes, material proportions, outline
≥90% `#4F2913`, NW shadow, props density. Proof beside top-down
Cainos reference at matched scale + in-situ day/night 1280×720;
missing = style-fit NOT RUN = no move-on. True 2:1 64×32, SE lit/
SW shade, anchors reserved, Laigter normal-map A/B when static
lights claim surface lighting. User verdict overrules score.
Style-fit rubric /100 (measured; beside-match = palette/material/density deltas vs reference, day/night = RED/Elyra/window read all grades): per-plane density/
clusters 25, shingle/stone/timber counts+sizes 15, material
proportions+palette exactness 15, outline/shadow/SE-SW 15, props/
scene density 10, beside-top-down match 10, day/night+static-light
read 10. Each subscore = target met full, within 20% half, else 0;
report actual vs target per line. <80 blocker.
