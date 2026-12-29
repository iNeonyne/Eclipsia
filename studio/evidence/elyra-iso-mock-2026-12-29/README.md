# Elyra isometric mock — 2026-12-29

Candidate composite mock only. NOT in-engine, NOT final art, no sorting/occlusion/animation/device proof.

- Source design: `workspace/user/files/1000536770_21_pels.png` (user: "This is what we want", locks confirmed superseding old asymmetry/broken-halo/minimal-gold).
- Front sprite extracted from cell 1 by flood-fill white keying (`sprite_front_extracted.png`, 261x501). Source is JPEG/no alpha, so edge fringe/softness remains; production needs transparent native masters.
- Backgrounds: existing M2 town screenshots `studio/evidence/m2-ch1-build-2026-12-29/town_{plaza,market,shrine}.png` (grey M2 meshes mixed with old textured variants, candidate).
- Each variant 1280x720 game size, contact shadow ellipse, light grade + vignette. Generator: `make_mock.py`.

## Variants
1. `variant1_plaza_grey_160.png` — grey plaza, neutral light, sprite 160px. Reads clearly, purple lining pops on grey; hero scale ~1.6x the cyan NPC placeholder.
2. `variant2_market_warm_185.png` — market, warm toon grade, sprite 185px. Best fit: warm light matches sprite, scale works vs stall/house door.
3. `variant3_shrine_dusk_210.png` — shrine, dusk grade, sprite 210px. Detail/halo/gold read best, but ~2x the yellow NPC — too big for normal gameplay scale, useful as close/dialogue scale only.

## Honest flaws
- Front view only, eye-level sprite in isometric scene; no diagonal/back, no animation, cloak hides stride.
- Black dress/cloak/boots merge at 160px; crimson eyes and gold trim mostly vanish at game size; halo thin but visible.
- Grey/toon town is unfinished candidate; final town must be toon/painterly textured to match sprite, not grey or realistic.
- Recommended gameplay height ~170-190px at 720p; NPC sprites must be drawn to matching hero scale or Elyra will tower over them.
