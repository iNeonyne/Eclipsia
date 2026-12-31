---
name: concept-to-sprite
description: >
  Turn character concept art (painted/anime illustration, turnaround sheet,
  AI pseudo-pixel ref) into a real 2D game sprite for Eclipsia: lock target
  size/directions first, extract identity anchors, simplify/redraw for
  readability (Octopath lesson: exaggerate signature parts, cut detail),
  automated candidate ladder via rd_mimic, Pixelorama cleanup, then hand to
  sprite-workflow for sheet/animation/Blazium/QA. Use whenever owner sends
  concept art and asks for a sprite / 2D character / HD-2D version.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.1", created: "2026-12-31"}
---

# Concept art → 2D sprite

Owner 2026-12-31: "I want a skill that turn concept art to 2d sprite."

Companions (do not duplicate them): `retro-diffusion-mimic` = automated
true-pixel conversion; `sprite-workflow` = sheet/animation/import/QA spine.
This skill is the front half: **concept → one readable sprite**. A concept
is drawn to be looked at big; a sprite is read small, in motion, on a busy
background. Conversion alone never closes that gap — simplification does.

## 0. Target is locked: character sprite standard

Canonical: `~/workspace/Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md`
(owner-locked 2026-12-31, choice by choice with examples). Do not
re-ask or substitute earlier candidate defaults (240px/32 colours,
selout, 5–5.5 heads, mirroring, 720p — all superseded as target):

- **128px native hair-to-feet, 160×160px frame cell** (halo/cape/scarf/
  weapon room inside the cell), **4 heads** (head 32px).
- **8 directions, all drawn** — no mirroring (asymmetry must stay correct).
- **Full animation set** per direction: idle 4, walk **8**, run 8,
  attack 6, cast 6, hurt 2, death 6 = 40/dir, 320/character.
  Playback **smooth 24 fps** (timing, not 24 unique drawings/sec).
- **64-colour locked game palette** (hero typically uses ~28–36 of it;
  do not force all 64 onto one character), **1px dark outline**.
- **Normal map yes** (HD-2D light), **ellipse ground shadow**
  (runtime-drawn, not baked), game internal **1080p**.
- **NPCs same 128px standard** as hero.
- **Concept art is reference only** (owner 2026-12-31): do not use,
  trace, or convert the image itself as the sprite — redraw simplified.
- Prove one direction + walk row (IQC ≥85+85, owner, in-engine, POCO)
  before multiplying to 320 frames. Candidate ≠ done.
- **Concept gate (owner 2026-12-31):** per character, concept art must
  be shown to the owner and the owner verdict recorded BEFORE any
  character build (sprite/model/animation production). No verdict =
  STOP at the gate — concept work/showing only, do not build. Elyra
  is the exception: her concept is already shown/existing, gate
  satisfied for Elyra only. Every new NPC/enemy stops at this gate.

## 1. Read the concept: identity anchors vs noise

List, in writing, before drawing:

- **Anchors (must read at native 1×)**: silhouette signature + 3–5 colour
  blocks. Elyra: broken gold halo, lavender bob, red eyes, purple scarf,
  black bodysuit, flame cape purple→red→orange, thigh boots.
- **Cut list (dies at sprite size, delete on purpose)**: gold filigree,
  sheer fabric, thin chains, hair strands, gradient shading, small gems.
  Octopath's Morimoto exaggerated signature parts (Tressa's hat is bigger
  in sprite than illustration) and limited colours + raised contrast;
  Ikushima designed free, Morimoto converted. Same split here.
- **Canon breaks in the concept** (fix in sprite, don't inherit): closed
  halo, idle floating crystals, wrong proportions/age read. Check against
  `~/memory/topics/eclipsia.md`, not against the picture.
- **Pose**: concept poses (T-pose, hand-on-hip hero) are not game poses.
  Sprite needs neutral idle that walk/attack can branch from, feet planted
  on one baseline, weapon/cape clear of legs.

## 2. Simplify the drawing (the actual work)

In Pixelorama (primary) / LibreSprite, at native size or 2× native:

1. **Proportions**: **4 heads** at 128px (head 32px; chin ~32, shoulders
   ~42, crotch ~72–80, knees ~96, feet 128). Keep adult read via
   outfit/pose/silhouette, not height.
2. **Silhouette first**: one-colour black shape must read as the character.
   Minimum surviving feature 2px (halo bar, gold trim); thicken thin parts,
   widen gaps that would merge (halo break, arm/torso, cape/legs).
   Interior black-on-black needs value gaps.
3. **Flat colour blocks**: one base per material from the locked
   64-colour game palette (hero ~28–36 used), shared across all
   frames/directions, never per-frame.
4. **Shade in 2–3 hard bands** per material, hue-shifted shadows
   (purple/blue, never grey/black mush), 1 highlight band. No gradients,
   no dither on characters, no AA.
5. **Outline**: **1px dark outline** (owner pick over selout/no outline,
   2026-12-31), inside the 64 budget.
6. **Face**: at 32px head a real face is possible — eyes 4–6px with 1px
   catchlight, brows, mouth. If eyes don't read, simplify, don't add
   detail.

## 3. Automated candidate ladder (assist, not replacement)

Use the tool to test sizes/palettes and to convert pseudo-pixel refs:

```bash
cd ~/workspace
python3 custom-skills/concept-to-sprite/scripts/concept_to_sprite.py \
  CONCEPT.png --out your_files/<asset> --name elyra
# turnaround/concept sheet: crop ONE view first (relative x,y,w,h)
python3 custom-skills/concept-to-sprite/scripts/concept_to_sprite.py \
  SHEET.jpg --out your_files/<asset> --name elyra --crop 0.02,0,0.31,1
# custom ladder: --ladder 240:32,192:32,160:24,128:24   [--outline]
```

Outputs native PNGs per size, `*_ladder_x3_dark.png` contact sheet
(nearest upscale, dark bg), QA JSON per candidate, `ladder.json`.
Ladder is a readability test only — target height is locked at 128px
(§0), not picked from the ladder. Redraw in Pixelorama per §2 at
128px/4 heads in a 160×160 cell; ladder output inherits concept pose,
thin parts and canon breaks and is never the final sprite.

Proof 2026-12-31: Elyra painted turnaround → front crop ladder
240/192/160/128 in `~/workspace/your_files/concept-to-sprite/elyra-front/`.
Honest read: identity survives at 240–192, face/halo thin at 160, gone at
128; T-pose, white leg-gap stripe and thin halo prove automated-only is
NOT a game sprite. Owner pixel sprite ref converts far better (240/32
sweet spot, see retro-diffusion-mimic) because it was already simplified.

## 4. Finish via sprite-workflow

One approved sprite → `sprite-workflow` skill: 8 directions all drawn,
full animation set (walk 8 frames, 24 fps playback), 160×160 cells,
locked 64 palette, atlas JSON, normal map (+specular) for HD-2D light,
ellipse shadow in-engine, Blazium import (Nearest, 1080p internal, foot
anchor, anchor drift ≤4px), validate/temporal/IQC ≥85+85, owner verdict,
POCO proof. SpriteRoom preview only with owner upload approval. Paid
generation (Retro Diffusion etc.) only with explicit spend approval +
exact price.

## QA gate before showing owner

- [ ] 128px hair-to-feet, 160×160 cell, 4 heads, feet baseline/anchor
- [ ] Anchors read at native 1× on dark AND light/checker backgrounds
- [ ] Silhouette reads in solid black; no merged thin parts; 1px dark outline
- [ ] Colours from locked 64 palette, binary alpha, no fringe, hexes listed
- [ ] Normal map aligned; ellipse shadow planned in-engine (not baked)
- [ ] Canon check: broken halo, no idle crystals, adult read, scarf/cape
- [ ] Native file + nearest-upscale preview shown (chat smooth-upscale
      blur is a display artifact — say so, show ×4/×8 nearest)
- [ ] Candidate ≠ done: independent QC + owner look verdict owed;
      in-engine/POCO NOT RUN until run

## Honest limits

- No free tool turns one concept into animated multi-direction sprites.
  Each direction/pose is redraw, cutout rig, 3D render, or paid generation.
- Automated conversion of painted concept = clean cutout, not a sprite:
  pose, proportions and detail density stay wrong until §2 redraw.
- Cleanup ≠ redesign; a canon-breaking concept converts faithfully wrong.
