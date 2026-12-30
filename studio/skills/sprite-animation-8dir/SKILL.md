---
name: sprite-animation-8dir
description: Author Eclipsia 8-direction character sprite animation — 5 authored directions plus mirror, walk/run/attack/idle frame maps, bottom-centre anchor, 48px native at integer 2x/3x, whole-sprite frames. Use when animating Elyra/cast/mobs for 8-way movement, building or QC-ing a sprite sheet, or fixing drift, sliding feet, or mixels. Owns 8-direction animation craft; blazium-animation owns engine animation, game_sprite_production owns production lanes, pixel-art owns general pixel craft.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

> **ISO LOCK 2026-12-30:** isometric true 2:1 Cainos-style, tile 64×32, day/night+static lights; bible `Eclipsia/studio/evidence/iso-lock-2026-12-30/`. Top-down wording below superseded where it conflicts.

# Sprite Animation 8-Direction

Purpose: one character, eight directions, four actions, zero drift —
the same person, same size, same feet on the ground in every frame,
readable at 48px native on a phone.

Candidate ≠ done: independent QC ≥80 + in-scene integration + **user
look verdict** (final). Maker never self-QCs. A smooth sheet that has
not been seen moving in-game at game size is a candidate.

## When to use / owns / does not own

- **Use:** authoring/QC-ing 8-direction idle/walk/run/attack sheets for
  Elyra, cast, and mobs; frame maps and timing; anchor/registration;
  mirror rules; sheet drift/mixel checks.
- **Owns:** 8-direction authoring method, frame maps, anchor discipline,
  mirror/asymmetry rules, animation sheet QC.
- **Does not own:** engine animation nodes, AnimationPlayer/AnimatedSprite
  wiring, state machines in code (`blazium-animation`); production
  lanes, parallel art/code workflow, proof pipeline
  (`game_sprite_production`); general pixel craft, clusters, palette
  method (`pixel-art`); Cainos style/palette/proportions
  (`cainos-style-copy` — obey it); character design locks
  (`character-design-narrative` + Eclipsia locks below).

## Eclipsia locks (non-negotiable)

- **48px native, integer display:** body ~42–52px tall (Cainos human
  21×48px), adults 3.2–3.6 heads, body width 20–26px. Author native;
  display **2×/3× integer only** (96/144px). Never scale finished
  pixel art non-integer; never mix the retired ~150px tier in a scene.
  Nearest-neighbour, no smoothing filter.
- **Whole sprite, no parts:** every frame is one complete drawn sprite.
  No cut-out limbs, no layered part-rigging, no bone/tween rotation of
  pixel parts — that reads as paper doll and breaks pixel clusters.
  Scripts are for palette/QC/proof/sheet assembly only; frames are
  generation + hand pixel cleanup, keyframe-locked (below).
- **Anchor bottom-centre:** feet baseline and horizontal centre fixed
  in every frame of every direction/action (spec below). Y-sort origin
  at feet; collision = footprint, unaffected by animation.
- **Palette/outline/shadow:** Cainos Basic ramps, body L47–L146, warm
  neutrals, outline 1px `#4F2913` family never black, no pure
  black/white. Contact shadow `#38170D` ~20% warm brown, separate
  layer/sprite, does not bob with the body. Binary alpha on the body;
  shadow is the sole alpha exception.
- **RED = telegraph shape+colour only**, never idle/walk decoration.
- **Keyframe first:** lock one good keyframe per character (S idle),
  user verdict, then derive directions/actions from it. No full
  8-direction set before the keyframe verdict; no mass production
  before device proof.

### Elyra locks (apply in every frame/direction)

- White bob (never pure white: `#AAA79D → #94928B → #767469`), crimson
  eyes `#8E2F35`, thin gold halo + diamond top (**symmetric** — mirror
  safe), purple scarf `#6B3FA0` / cape lining `#54307E`, black
  sleeveless dress `#311512` with gold trim (`#957D5D`, accent
  `#B08D57`), **petal skirt shape kept** (style restyled to family),
  gloves, thigh boots, waist gem centred.
- No centre panels / triangle / open-gap cloth, no spine cores.
- **No idle weapon, no floating crystals/shards in idle/walk/run.**
  Combat canon A-114: **one crystal blade in Chapter 1, shards appear
  on attack only**; Dual/Sword/Scythe forms are later chapters.
- Slimmest/most elegant of the cast (width at the low end of 20–26px)
  but same family: same proportions, palette, outline, pixel density
  as cast/town — never out of place beside them.
- Petal skirt in motion: petals sway/flare as whole drawn shapes with
  the stride; petal count and hem length stay constant frame to frame
  (no petals appearing/vanishing), hem never rises above lock, skirt
  never becomes a solid cone or centre-split panels. Back view: cape
  lining + skirt back read; no spine cores added to fill the back.

## Directions — author 5, mirror 3

Played directions: S, SE, E, NE, N, NW, W, SW.
**Author: S, SE, E, NE, N. Mirror horizontally: SE→SW, E→W, NE→NW.**
S and N are authored, never mirrored (face/back are unique).

- Diagonals are real drawings, not rotated/squashed cardinals: SE/NE
  show three-quarter face, one shoulder forward, stride along the
  diagonal. A diagonal that reads as E with a head turn FAILs.
- **Asymmetry audit before mirroring:** list every asymmetric element
  (scarf tail side, cape clasp, hair parting, skirt petal overlap,
  weapon hand, satchel, scar). Mirroring flips them all. Decide per
  character, in writing on the sheet:
  - *Accept flip* (default for Elyra: halo/gem symmetric, scarf tail
    and petal overlap flipping is invisible at 48px) — or
  - *Author the mirrored side* for a signature asymmetry that must
    stay put (e.g. a one-sided emblem). That direction is then
    authored, not mirrored, and QC checks it separately.
- Attack weapon hand flips under mirror. Chapter 1 Elyra: accept the
  flip (one blade, either hand reads fine at native) unless the user
  rules otherwise; never draw two blades to hide the flip.
- Light/shadow direction does **not** flip with the sprite: contact
  shadow diamond-ellipse cast NW in all directions (separate layer).

## Anchor and canvas discipline

- **Canvas:** one fixed cell size for the whole sheet, e.g. 64×64px
  native for a 48px body (padding ≥4px each side for halo/cape/skirt
  flare; attack cells may be wider — see frame maps — but anchor
  position inside the cell never moves).
- **Anchor bottom-centre:** anchor = (cell centre-x, feet baseline).
  Feet baseline is the same y in every frame; body centre-x is the
  same x. Bob, lean, and squash happen **above** the baseline —
  the baseline itself never moves. A frame whose feet sit 1px high
  reads as a hop; 1px sideways reads as drift.
- Idle breathing: ±1px chest/shoulder rise, feet and hem baseline
  planted. Walk bob: body rises/falls 1–2px over the cycle, feet
  still contact the baseline on contact frames. Run: lean into the
  direction, longer stride, both-feet-off frame allowed — but the
  anchor stays; the shadow stays on the ground and shrinks slightly.
- Export registration: sheet cells aligned to the anchor grid, no
  per-frame trimming that shifts the anchor. If trimmed for packing,
  store the anchor offset per frame and verify in-engine.

## Frame maps

Timing is authored at native size and judged in motion at 2×/3×.
Counts below are the Eclipsia default; changing a count is a design
decision recorded on the sheet, not drift.

### Idle — 4 frames, loop, ~6 fps (breathing)

| # | Pose |
|---|---|
| 1 | Neutral keyframe (the locked look) |
| 2 | Breath in: chest/shoulders +1px, scarf/cape settles |
| 3 | Neutral (return) |
| 4 | Breath out: shoulders −1px, skirt hem settles 1px |

Feet planted all 4; no weapon/crystals; halo steady (no bob lag —
it is part of the sprite). Blink, if any, is 1 frame replacing eyes
only, same head position.

### Walk — 6 frames, loop, ~10 fps (match move speed, no sliding)

| # | Pose |
|---|---|
| 1 | Contact L: left foot forward on baseline, right toe-off |
| 2 | Passing: body over left foot, right leg swings through, bob low |
| 3 | Contact R: right foot forward, left toe-off |
| 4 | Passing mirrored stride, bob low |
| 5–6 | Repeat 1–2 phase offset for a smoother 6-beat, or hold 4-frame walk if stride reads clean — declare which on the sheet |

Simpler accepted variant: **4-frame walk** (contact L / passing /
contact R / passing) at ~8 fps for cast/NPCs. Elyra (player, always
on screen) gets the 6-frame. Arms swing opposite legs; skirt petals
sway opposite the stride; cape/scarf trail 1 frame behind the bob.
Foot speed must match ground speed: sliding feet = FAIL (fix fps or
stride length, never stretch the sprite).

### Run — 6 frames, loop, ~12–14 fps

| # | Pose |
|---|---|
| 1 | Contact L, deep lean, arms pumped |
| 2 | Drive: push-off, body rises |
| 3 | Airborne: both feet off, skirt/cape flare, shadow shrinks |
| 4 | Contact R |
| 5 | Drive |
| 6 | Airborne |

Run is not fast walk: more lean, longer stride, airborne frames,
stronger skirt/cape trail. Same anchor, same baseline on contacts.

### Attack — 5 frames, no loop, ~14 fps, returns to idle

| # | Pose | Gameplay |
|---|---|---|
| 1 | Anticipation: blade appears, wind-up, weight back | Telegraph start |
| 2 | Wind-up hold / shards gather (attack-only shards) | Telegraph |
| 3 | Strike: blade arc through target line, weight forward | **Hit frame** |
| 4 | Follow-through: arc completes, skirt/cape catch up | Recovery |
| 5 | Recover to neutral (matches idle frame 1) | Actionable |

- One crystal blade (A-114); shards only frames 2–4, gone by frame 5.
- Attack cells may widen (e.g. 96×64) for the arc; anchor position
  inside the cell identical to idle/walk. Arc drawn as hard pixel
  clusters in ramp/accent colours, no smooth alpha smear, no RED
  unless it is the enemy telegraph.
- Hit frame declared on the sheet so `blazium-animation`/combat code
  syncs damage to frame 3, not to a timer guess.
- Directional attacks use the same 5 authored directions + mirror;
  arc direction flips with the mirror (accepted, see asymmetry audit).

## Workflow

1. **Lock keyframe:** S idle frame 1, user verdict. This frame is the
   identity reference for every other frame.
2. **Author S set** (idle/walk/run/attack) from the keyframe; check
   motion as a looping strip at native, 2×, 3× before other directions.
3. **Author SE, E, NE, N** per action, onion-skinning the keyframe
   proportions (head size, width, hem length, halo position) — same
   person turning, not four cousins.
4. **Mirror SW, W, NW**; run the asymmetry audit; author any
   must-not-flip direction instead.
5. **Cleanup every frame:** palette-lock to Cainos ramps, binary
   alpha, 1px `#4F2913` outline, hard clusters, anchor check.
   Generation + hand cleanup; no part-rigging, no tweening.
6. **Assemble sheet** on the anchor grid; label rows = actions,
   columns = frames, direction set per sheet or per block — declare
   the layout on the sheet itself.
7. **In-scene proof** (below) → independent QC → user verdict.
   One character fully proven before the cast set is mass-produced.

## Proof

Numbered proof set, judged in motion at game size first:

- Looping strips/GIFs per action × direction at native 1× and 2×/3×,
  on Cainos ground, with contact shadow, beside a Cainos-scale prop
  or cast member.
- In-scene capture: walk/run the 8 directions in Briarford, direction
  changes mid-stride, attack in each authored direction; sliding,
  popping, or moonwalking visible here or it is NOT RUN.
- Sheet image with anchor grid overlay + frame map + hit frame +
  asymmetry decisions written on it.
- Overlay drift check: all frames of an action stacked at 50% opacity
  — feet baseline and centre-x must coincide; head/hem extremes shown.
- Greyscale strip (value family holds in motion, silhouette reads).

## QC — sendable bar (≥80, no FAIL)

Independent QC scores /100; **≥80, style-fit ≥80, and zero FAIL items** to show the
user. Maker never self-QCs; candidate ≠ done until user verdict.

| Area | Weight |
|---|---|
| Identity/locks (same person, Elyra locks, palette/outline) | 25 |
| Motion (stride, bob, timing, no sliding, attack reads) | 25 |
| Anchor/registration (baseline + centre-x, no drift) | 20 |
| Directions (5 authored read true, mirror audit honoured) | 15 |
| Sheet hygiene (cells, labels, binary alpha, no mixels) | 15 |

FAIL regardless of score: anchor drift (feet/centre move between
frames); mixels (mixed pixel sizes) or non-integer scaling; semi-alpha
fringe/blur; part-rigged/tweened frames; idle weapon/floating
crystals; petal count/hem changing frame to frame; diagonal = squashed
cardinal; sliding feet; black outline; RED non-telegraph; sheet cells
trimmed without anchor offsets.

Sheet QC checks, every sheet:

- [ ] **Drift:** overlay stack — baseline y and centre-x identical all
      frames/actions/directions; head height ±1px except authored bob
- [ ] **Mixels:** every pixel cluster on the native grid; no 2px
      cluster beside 1px detail from a scaled source; zoom 4× check
- [ ] Frame counts/timing match the declared frame map; hit frame = 3
- [ ] Mirror set = exact flips of SE/E/NE; asymmetry list honoured
- [ ] Silhouette + 2 identity colours read at 48px native and 2× phone
- [ ] Skirt/cape/scarf secondary motion trails, never leads or jitters
- [ ] Shadow separate, grounded, NW diamond-ellipse, never bobs/flips
- [ ] In-scene 8-direction movement + attack proof at game size

## Pitfalls

- **Drift by cleanup** — re-centring each frame "by eye" walks the
  character across the cell; register to the anchor grid, always.
- **Mixels from generation** — AI frames at mixed densities pasted
  together; Snapper/palette-lock + manual cluster cleanup at native,
  every frame, no exceptions for "small" frames.
- **Part-rigging shortcut** — rotating a drawn arm/leg breaks clusters
  and outline; whole-sprite frames only, however slow.
- **Fast-walk run** — same poses, higher fps; run needs lean, stride,
  airborne frames.
- **Sliding feet** — fps/stride vs move speed mismatch; fix timing or
  stride, never stretch.
- **Mirror surprises** — emblem/weapon/scarf flipping unnoticed;
  asymmetry audit before mirroring, decision written on the sheet.
- **Skirt morphing** — petal count/hem drifting between frames reads
  as flicker; lock petal count and hem length from the keyframe.
- **Attack arc smear** — smooth alpha swoosh clashes with hard
  clusters; draw the arc in pixels, shards attack-only.
- **Self-QC / candidate called done** — independent QC ≥80, in-scene
  motion proof, then the user's look verdict decides.

## ISO 8-direction (user 2026-12-30)

True 2:1 world, tile 64×32; 48px family, author S/SE/E/NE/N mirror
SW/W/NW with re-shaded SE-sun light (mirror flip alone FAILs when
light asymmetry reads). Diagonal SE/SW/NE/NW are lane directions:
legs/cape/skirt read on diamond axes, feet anchor, diamond-ellipse
shadow 32×16 NW cast, Y-sort (elevation, anchor y). Density/palette/
outline per cainos-style-copy; beside top-down Cainos + iso house
door scale proof day/night. **QC ≥80, style-fit <80 blocker.**
Laigter normal maps optional per direction set only if anchor/alpha
identical and A/B static-light proof passes; never fix style with maps.

## Iso walk specifics (ISO LOCK 2026-12-30)
- Author S/SE/E/NE/N, mirror SW/W/NW then re-shade SE-sun side; check
  asymmetry flip-pop (scarf tail, halo, skirt) frame by frame.
- Feet anchor = footprint centre; bob <=2px native, no sliding: stride
  length matches grid speed along iso axes (screen 2:1).
- Facing from grid movement vector; diagonal facing holds until vector
  crosses octant boundary (hysteresis, no flicker).
- Proof: walk GIF/mp4 in situ day+night beside iso house door, numbered
  frames, QC>=80 style blocker. Whole sprite, no parts/layers.
