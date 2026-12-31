---
name: colour-palette-pixel
description: >
  Eclipsia 64-colour palette design for 3D-pixel at 640 — ramps per
  material, hue shifting, value-first, saturation hump, tinted darks,
  shared neutrals, day/night LUT grades, palette audit of models.
  Use when building/checking palette, material colours, cape/hair
  gradients, look rethink. Owner ruling 2026-12-30: 64 colours.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/colour-palette-pixel/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

# Colour & 64 palette (Eclipsia)

Owner: 64 colours (128 tested, not adopted). Models judged 640
in-engine; palette serves silhouette first. Quality > caps.

## Ramp rules (adapted technique, own words)
- **Value first, hue second**: block form in greys; if it doesn't read
  desaturated at 640, no hue fixes it.
- One ramp per material, 3–5 steps at character size; steps closer
  than ~10 value points are one colour to viewer — delete one.
- **Hue shift**: shadows toward cool/ambient (indigo/teal), highlights
  toward warm (yellow-peach). Warm ramps darken toward crimson;
  greens darken toward teal; blues lighten toward cyan, not yellow.
  Skin/wood shadow red-purple, never blue (frostbite read).
- Travel budget: ~9–14° hue per step, cap 20°; total 30–50° short ramp.
- **Saturation hump**: peak mid-ramp, lower at both ends; never max
  saturation + max value together (burns, white blowout — Elyra hair).
- Ends tinted: darkest = ramp hue at low value, not pure black
  (black once, contact accent); lightest = cream/lilac/mint tint,
  not pure white. Hair lavender-white: keep lilac tint + value < max
  so engine light doesn't blow it to white.
- Neutrals: few warm + few cool chromatic greys shared across ramps;
  shared colours = cohesion + fewer materials/draws.

## 64 budget allocation (starting split, adjust by proof)
Skin 5, hair 5, Elyra purples/blacks 8, gold/metal 5, cloth cast 10,
wood/stone 8, foliage/ground 8, water/sky 5, accents/telegraph RED 4,
neutrals/outline 6. RED reserved telegraphs only (canon).
Outline warm brown family, never pure black.

## In-engine truth
- Lighting/toon/ACES shifts colours: audit final 640 screenshot
  colours against palette, not material values. Fog wash + vertex
  colour ignored are known traps — material bands/bake, verify.
- Day/night: grade via LUT/grade shift of same palette, don't author
  second palette; night = value down + hue toward indigo, accents kept.
- Quantize test (64 vs source) before locking a look; banding in
  gradients = add band step or dither, never smooth-blur.

## QC
Desaturate check, squint check, palette audit count ≤64 in screenshot,
no pure black/white fields, RED only telegraph, hair not blown,
cape purple present. Owner look verdict final.
