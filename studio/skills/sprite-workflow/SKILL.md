---
name: sprite-workflow
description: >
  Full Eclipsia sprite workflow including all tools: canon/spec, source
  routes (owner ref, Pixelorama/LibreSprite/Krita, Marmor/Blazium render,
  cutout rig, paid Retro Diffusion with approval, SpriteRoom preview),
  rd_mimic true-pixel conversion, cleanup, animation, sheet/atlas packing,
  Laigter/SpriteFusion normal maps, Blazium import, QA gates
  (validate/odiff/temporal/IQC 85+85/owner/POCO), pngquant/oxipng.
  One-command spine: tools/sprite-workflow/sprite_pipeline.py.
  Use for any sprite/sprite-sheet/HD-2D character asset work.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.1", created: "2026-12-31"}
---

# Sprite workflow (full, all tools)

Character standard (owner-locked 2026-12-31, canonical):
`~/workspace/Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md` — **128px
hair-to-feet, 160×160 cell, 4 heads, 8 directions all drawn (no
mirroring), full animation set (idle 4/walk 8/run 8/attack 6/cast 6/
hurt 2/death 6 per dir), smooth 24 fps playback, locked 64-colour game
palette, 1px dark outline, normal map yes, ellipse ground shadow
(runtime, not baked), 1080p internal, NPCs same 128px, concept art is
reference only (redraw, never trace/convert the image itself).
Earlier 240px/32-colour/selout/5–5.5-head defaults are superseded.

Workflow doc: `~/workspace/your_files/sprite-workflow/README.md` — stages
0–9, tool inventory with versions, honest limits. Where it conflicts
with the standard above, the standard wins.

Quick spine (assist only — conversion/cleanup, not the redraw):

```bash
cd ~/workspace
python3 tools/sprite-workflow/sprite_pipeline.py REF.png \
  --out your_files/<asset> --name <name> --height 128 --colors 64
# sheet: add --cols <n> --rows <n> --height <sheet height> --colors 64
```

Chains inspect → rd_mimic → validate → palette → previews → normal/spec →
slice/GIFs → oxipng → manifest.json. Manual stages around it: redraw at
128px/4 heads in 160×160 cells (Pixelorama primary), all 8 directions,
full-set animation, Blazium import (Nearest, 1080p internal, foot anchor,
anchor drift ≤4px), ellipse shadow, IQC ≥85+85, owner verdict, POCO.
Prove one direction + walk row before multiplying to 320 frames.
**Concept gate (owner 2026-12-31):** per character, concept art must
be shown to the owner and the owner verdict recorded BEFORE any
character build (sprite/model/animation production). No verdict =
STOP at the gate — concept work/showing only, do not build. Elyra
is the exception: her concept is already shown/existing, gate
satisfied for Elyra only. Every new NPC/enemy stops at this gate.

Rules: whole-sheet/shared 64 palette (never per-frame; hero ~28–36 used),
no dither on characters, no bilinear resize as "sprite", no mirrored
direction rows, paid generation only with owner approval + exact price,
SpriteRoom upload needs owner approval, candidate ≠ done.
Companion skills: concept-to-sprite, retro-diffusion-mimic,
colour-palette-pixel, art-qc, independent-qc, blazium-animation.
