---
name: colour-palette-pixel
description: Eclipsia locked 64-colour game palette for HD-2D 1080p - ramps, hue-shifted shadows, value-first, per-location identity, character ~34 subset, env/UI reserve, palette audit. Use building/checking palette, materials, grades. One palette truth; art-qc measures compliance.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# Colour & 64 Game Palette (re-based 2026-12-31)
64 colours for the GAME, not per character: hero ~34, NPC ~24-34,
rest env/UI/VFX reserve. Forcing all 64 onto one character causes
near-duplicate mud + animation flicker. Judged in-engine 1080p
beside sprite+env, never swatch-only, never 640.
## Current lock (2026-12-31, wins over history in this file)
- Blazium 0.9.149 + GDScript, Android, POCO X6 Pro 5G (12 GB) class first.
  Chapter 1 NOT READY, Slice Proof NOT PASSED (only gate), final art 0.
  POCO/FPS/touch/thermal + fresh-player playtest NOT RUN until run.
- Character: 128px hair-to-feet, 4 heads (head 32px), 160x160 cell,
  anchor (80,144), 8 directions ALL DRAWN (no mirror/flip), walk 8,
  full MC set 40/dir=320 (named NPC 144, background 96, same 128px),
  24fps timeline holds, 64-colour GAME palette (~34/hero, ~24-34 NPC),
  1px dark outline, normal map (+spec where needed), ellipse runtime
  shadow, 1080p (1920x1080) internal/judging. Concept = reference only,
  redraw simplified; never trace/convert the concept image as sprite.
- QC: visual >=85 AND style >=85 = lock candidate; 70-84 usable for
  integration/device only; <70 redo. Maker never self-QC. Owner look
  verdict final both ways. Candidate != done (validator PASS + IQC
  PASS + integration + owner verdict). Temporal proof for motion.
  Specific measured defects + concrete fixes. Breaker max 3 rounds.
- Roles: Mue1 orchestrator/code/pipeline/characters only; Mue2
  art/environment, no characters; Mue3 research/QC/acquisition.
- Money excluded (owner 2026-12-31): free/open/our-built only. Any
  step needing money = parked, free alternative or NOT RUN
  (blocked-money-excluded). No spend/publish/delete without owner.
- Superseded, do not judge by: 75+75 lock bar (raised to 85+85,
  owner 2026-12-31), Cainos/iso 64x32/48px, >=90 sendable,
  iso >=80, 640x360 judging, pixel filter, selout, mirrored dirs,
  150px/720p cast, Unity. History/variants kept, not authority.
  Authority: Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md,
  CHARACTER-PIPELINES.md, STUDIO-PIPELINES.md.

## Allocation (starting split, bible v1 locks file)
Character max ~43 slots: outline 2, skin 5, hair 6, eyes 3, black
outfit 6, gold 5, scarf 5, cape flame 8, accents 3; +21 env/UI =64.
Elyra identity ramps reserved first (lavender-white hair, crimson
eyes, purple scarf, gold halo, flame cape) so env greens/browns
never fight them. RED reserved telegraphs only. Blue allowed.
Machine-readable palette file (GPL/JSON/PNG) versioned; every asset
records palette version; subset validation against that file.
## Ramp rules
- Value first: greyscale read at 1080p/1x sprite; hue never fixes
  failed value separation (black-on-black lifted, dark merge = FAIL).
- 4-6 steps/ramp, 2-3 hard bands + 1 highlight per material on
  characters; steps <~10 value points apart = one colour, delete.
- Hue-shift shadows cool/purple (never grey mush), highlights warm;
  warm ramps darken to crimson, greens to teal, blues lighten cyan;
  skin/wood shadow red-purple. ~9-14deg/step, cap 20deg.
- Saturation hump mid-ramp; never max sat+max value (hair blowout:
  lavender tint kept, value below max). Tinted dark plum over pure
  black where possible; cream/lilac over pure white. Dark outline
  inside budget. No dither/gradients on characters.
- Shared neutrals (warm+cool chromatic greys) = cohesion, fewer
  materials/draws. Per-location identity (Briarford/ford/interior,
  day/dusk/night) inside the 64 via allocation+grade, never a
  second per-area palette. Night: value down, hue to indigo,
  accents + sprite readability floor kept.
## In-engine truth
Lighting/normal/grade/LUT shift colour: audit final 1080p screenshot
+ sprite union count vs palette file, report off-palette count +
top hexes + nearest-ramp suggestion. Fog wash, vertex colour
ignored, ASTC palette shift, ACES/tonemap shifts are known traps:
measure, don't assume material values. Quantize/banding check;
banding = add band step, never smooth-blur. Whole-sheet shared
palette all frames/dirs; per-frame palette = FAIL (flicker).
## QC (art-qc scores, this skill defines)
Union colours <=64 game / ~34 hero, 100% subset of locked file or
exceptions named, greyscale+squint pass, no pure black/white fields,
RED telegraph only, hair not blown, purple scarf/cape present,
day/dusk/night read, beside-env cohesion. Owner verdict final.
Free tools only: Krita/Pixelorama/LibreSprite, Pillow/ImageMagick/
odiff checker (ours), Laigter/SpriteFusion normals assist.
