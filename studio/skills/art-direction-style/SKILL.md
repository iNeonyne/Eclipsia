---
name: art-direction-style
description: >
  Eclipsia art direction method: style bible structure, 64-colour
  palette/value/outline/texel rules, per-location identity, day/dusk/
  night grade states, QC calibration set, do/don't board, proof-street
  lock. Use when writing/revising the bible, judging style fit, or
  starting a new location/kit. Bible is a doc; this skill is the
  method. Free/open/our-built only; owner look verdict final.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-31"}
---

# Art direction / style (Eclipsia)

Truth order: owner word > studio TRUTH.md > style bible > this skill.
Direction basis: studio-pipelines research 2026-12-31 (HD-2D diorama,
1080p judging, 128px/4-head/160-cell/8-dir sprite, 64 colours, dark
outline, normal map) — candidate until owner locks it on proof
stills, not on this text. Style lock: independent QC ≥85 visual +
≥85 style, 70–84 usable candidate, <70 redo; owner verdict final.

## Ownership boundaries (no duplicate truth)
- This skill: bible method + cohesion rules + calibration.
- `colour-palette-pixel`: ramp technique detail (hue shift, budget
  split). One palette truth survives long-term — merge decision is
  parked for Mue1/owner; until then don't restate ramp numbers here.
- `art-qc` / `independent-qc`: scoring machinery (other lane owns
  their updates; feed them the calibration set, don't fork axes).
- Character application: Mue1 character pipeline. Env application:
  Mue2. Same bible, same frame, judged together — never separately.

## Style bible v1 contents (single versioned doc)
1. **Palette**: 64 colours, named ramps 3–5 values/hue family,
   budget per use (env/character/UI/VFX reserve), blue allowed,
   Elyra identity ramps reserved (lavender/crimson/purple/gold must
   not fight env greens/browns). Shadow colour = hue-shifted, never
   dead grey/black. RED = telegraphs only.
2. **Value tiers**: character > interactive/hero > dressing > ground.
   Grounds calm/flat, objects busy. Sprite pops from env at day,
   dusk AND night (readability floor — the night test kills most
   candidate styles; run it before falling in love).
3. **Outline**: dark outline on sprites; env edge treatment picked
   once (trim / shadow-gap / edge darkening) and applied everywhere.
   Mixed edge systems = cohesion failure, scored as such.
4. **Texel density**: one measured ratio, env texture px vs sprite
   px at 1080p, checked in-engine. Mixed densities are the #1
   HD-2D cohesion killer — checker report per kit piece.
5. **Scale sheet**: sprite vs door/house/tree/lamp heights.
   Buildings shrunk toward sprite (Octopath lesson, less extreme).
6. **Per-location identity**: colour identity + grade preset per
   location/state, all inside the same 64. New location = new
   identity, never a new palette.
7. **Light/grade**: static sun/ambient per state, fake lamp pools
   (decal + emissive + normal response), fog language, LUT per
   state. Bloom/vignette/DOF budget decided by POCO proof, not
   screenshot envy.
8. **Do/don't board**: paired in-engine examples of ours — empty vs
   lived-in, noisy vs detailed, grid vs natural, grey vs coloured
   shadow. Density in 5 layers (texture/trim/props/ground/light-
   life) without noise or cramped maps.

## Build sequence (proof street, not moodboard)
1. Palette + value tiers on swatches, checked against Elyra colours.
2. One street (Briarford ford→Market Green→Alba's Hearth) greybox →
   kit, day state, 1080p proof-preset stills. Owner verdict on this.
3. Dusk/night on the same street; temporal proof for flicker/water.
4. Calibration: independent QC scores it; owner verdict recorded;
   bible locked or revised. Breaker: max 3 rounds same defect,
   then change approach.
5. Roll-out: kit/hero/dressing judged against locked bible only.
   No mass production before the proof street passes — that is the
   expensive failure mode this pipeline exists to prevent.

## Calibration set
Scored example stills (what ~60 / 70 / 85 / 95 look like) so Mue2,
Mue3 and owner judge the same thing. Update it the same day an
owner verdict changes a rule; prune stale rules, no old-rule work.
Reference games (Octopath/Eastward/Chrono/A Short Hike) are
reference, never target images — proportions, budgets and palettes
differ; cloning their screenshots 1:1 is a named reject.

## Mechanical checks before human QC
Off-palette scan vs the 64, value-tier greyscale render (sprite vs
ground separation measured), texel-density report, proof-preset
contact sheet day/dusk/night same framing, `qc-lint` on the report.
Mechanical PASS never locks art: QC ≥85+85 + owner verdict do.

## Anti-sprawl
One bible, one palette, one new skill (this one). No bought
palettes/LUTs/packs as basis, no per-area palettes, no separate
terrain/lighting/Briarford skills. Money excluded entirely (owner
2026-12-31): free/open/our-built only.
