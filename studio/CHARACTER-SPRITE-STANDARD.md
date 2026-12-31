# Eclipsia character sprite standard

Owner-locked 2026-12-31 (asked one choice at a time, examples shown for
outline and head-count). This is the standard every character sprite is
made to. It supersedes earlier candidate defaults: 240px/32-colour
conversion sweet spot, selout outline, 5–5.5 heads, mirrored directions,
720p internal. Those remain conversion/research history, not the target.

Candidate art still needs independent QC ≥85 visual + ≥85 style,
integration, in-engine proof, POCO proof, and the owner's look verdict.
Locking this standard does not make any existing sprite final.

**Concept gate (owner 2026-12-31):** per character, concept art must
be shown to the owner and the owner verdict recorded BEFORE any
character build (sprite/model/animation production). No verdict =
STOP at the gate — concept work/showing only, do not build. Elyra
is the exception: her concept is already shown/existing, gate
satisfied for Elyra only. Every new NPC/enemy stops at this gate.

## The standard

| Item | Locked value |
|---|---|
| Character height | **128px native, hair-to-feet** (halo/accessories above that) |
| Frame cell | **160×160px** per frame — room around the character for halo, cape, scarf, weapon, attack arcs |
| Proportions | **4 heads** (head = 32px at 128px) |
| Directions | **8 directions, all drawn** — no mirroring/flipping |
| Animation set | **Full set** (below) |
| Walk | **8 frames** |
| Animation playback | **Smooth 24 fps** |
| Colours | **64-colour palette** (see palette rule below) |
| Outline | **1px dark outline** (owner saw no-outline vs dark vs selout, picked dark; selout superseded) |
| Lighting maps | **Normal map: yes** (HD-2D dynamic light) |
| Ground shadow | **Ellipse shadow** |
| Game internal resolution | **1080p (1920×1080)** |
| NPCs | **Same 128px standard** as the hero |
| Source | **Concept art is reference only — do not use/trace/convert the image itself as the sprite; redraw simplified from it** |

## Definitions and rules

### Size, cell, anchor
- 128px is the character (hair-to-feet), not the canvas. Every frame is a
  160×160 cell; halo, cape/scarf tails, weapon and effects live inside the
  cell and must not clip at cell edges in any direction/frame.
- Feet on one fixed baseline, bottom-centre foot anchor in every cell.
  Anchor drift between frames ≤4px (validate gate); feet must not slide.
- Display: texture filter Nearest, no bilinear, no AA fringe, binary alpha.
  Show owner native 1× plus nearest ×4/×8 preview (chat smooth-upscale
  blur is a display artifact, not the file).
- 128px at 1080p internal ≈ 11.9% of screen height at 1× — Octopath-class
  framing (research 2026-12-31). World/display scale is set in-engine and
  proven on POCO; do not change native size to fix framing.

### Proportions (4 heads)
- Head 32px: a real face is possible — eyes 4–6px with 1px catchlight,
  brows, mouth. Landmarks (px from hair top): chin ~32, shoulders ~42,
  navel/elbows ~64, crotch ~72–80, knees ~96, ankle ~124, feet 128.
  Legs ≈ 50% of height.
- Minimum surviving feature 2px (gold trim, halo bar); 1px only for
  catchlights. Thicken thin parts, widen gaps that would merge
  (halo break, arm/torso, cape/legs). Interior black-on-black needs value
  gaps (bodysuit lifted above arm/boot black — body v2 lesson).
- Adult read comes from outfit/pose/silhouette, not height. Elyra body v2
  (`~/workspace/your_files/elyra-4heads-body-v2/`, QC 68/70 FAIL,
  candidate) is the current 4-head body attempt, not final art.

### Directions — all 8 drawn
- N, NE, E, SE, S, SW, W, NW each drawn. No mirrored rows: Elyra's
  scarf/cape side, halo shards, hand-on-hip and weapon hand are
  asymmetric and must stay on the correct side in every direction.
- Cost honesty (research 2026-12-31): full set × 8 directions is the
  expensive part, not the 128px size. Price it before multiplying a
  character; prove one direction + one walk row first (IQC + owner +
  in-engine + POCO), then multiply.

### Animation — full set, 24 fps
Full set per direction (frame counts from 2026-12-31 research, walk
owner-locked at 8):

| Animation | Frames/dir |
|---|---|
| Idle | 4 |
| Walk | **8** |
| Run | 8 |
| Attack | 6 |
| Cast | 6 |
| Hurt | 2 |
| Death | 6 |
| **Total** | **40/dir × 8 dirs = 320 frames/character** |

- Playback smooth 24 fps. 24 fps is playback timing, not 24 unique
  drawings per second; unique frames are the counts above, held/timed to
  24 fps. If owner later wants 24 unique drawings, that is a new cost
  decision, not this lock.
- Cape/scarf/halo lag and follow-through in every cycle; no bob/tilt
  placeholder motion as final (limbs must actually move).

### Palette — 64 colours
- One locked 64-colour palette file for the game; characters draw from it.
  A detailed hero typically uses ~28–36 of the 64 (Elyra body v2: 34);
  the rest is environment/UI reserve. Do not force all 64 onto one
  character — near-duplicate slots cause mud and animation flicker
  (research 2026-12-31). If owner meant 64 per character, that is a
  change to this file, not an assumption.
- Suggested allocation: outline 2, skin 5, hair 6, eyes 3, black outfit 6,
  gold 5, scarf 5, cape flame 8, accents 3 (=43 max), +21 env/UI = 64.
- Ramps 4–6 steps, hue-shifted shadows (cool/purple, never grey mush),
  warm highlights, tinted dark plum instead of pure black where possible.
  Whole-sheet/shared palette across all frames and directions — never
  per-frame palettes. No dither on characters. No gradients.
- Shade in 2–3 hard bands per material + 1 highlight band.

### Outline
- 1px dark outline around the silhouette, inside the 64 budget. It pops
  hardest over a busy town (owner pick from side-by-side example
  `~/workspace/your_files/elyra-outline-example/`). Interior detail lines
  stay value/colour separation, not outline everywhere.

### Normal map + shadow
- Normal map per sheet (same 160×160 cells/atlas layout as colour), for
  HD-2D dynamic lighting; specular companion where the material needs it
  (gold, crystal). Auto-derived normals (luminance/silhouette) are a
  starting point only — check in-engine under moving light before lock.
- Ellipse ground shadow under the character, runtime/engine-drawn (not
  baked into the sprite), so it stays correct per direction, jump height
  and light. Scales/fades with height above ground.

### NPCs
- Same 128px / 4-head / 160×160 cell / dark outline / 64 palette /
  normal / ellipse shadow standard. NPC animation scope can be smaller
  per character (idle/walk) only as a per-NPC production decision; size
  and look do not shrink, or they will not match the hero in scene.

### Concept art → sprite (method)
1. Concept art is **reference only**. Do not trace it, do not convert the
   image itself into the final sprite. Redraw simplified at 128px/4 heads.
2. Extract identity anchors (silhouette + 3–5 colour blocks) and a cut
   list (filigree, sheer, strands, gradients die at 128px — delete on
   purpose, exaggerate signature parts: halo, scarf, flame cape).
3. Canon-check against `~/memory/topics/eclipsia.md`, not the picture
   (broken segmented halo, no idle floating crystals, etc.).
4. Automated tools (rd_mimic, sprite_tool, sprite_pipeline) are assist:
   cleanup, palette lock, sheet/atlas, normal derivation, validation.
   They do not create the redraw, new directions, or animation poses.
5. Skills: `concept-to-sprite` (front half), `retro-diffusion-mimic`
   (true-pixel conversion), `sprite-workflow` (sheet/anim/import/QA).
   Headless tools: `~/workspace/tools/sprite-tool/`,
   `~/workspace/tools/sprite-workflow/sprite_pipeline.py`.

## QA gate (every character)
- [ ] 128px hair-to-feet, 160×160 cells, 4 heads, feet baseline/anchor
- [ ] All 8 directions drawn, asymmetry correct, no mirrored rows
- [ ] Full set frames present, walk 8, limbs move, 24 fps playback proof
      (temporal GIF/contact sheet, not one still)
- [ ] Colours from locked 64 palette, binary alpha, no fringe, dark
      1px outline, anchors read at native 1× on dark and light
- [ ] Normal map aligned to sheet, checked under moving light in-engine
- [ ] Ellipse shadow in-engine, correct at ground and jump height
- [ ] Blazium import Nearest, 1080p internal proof, POCO proof
- [ ] Independent QC ≥85 + ≥85, owner look verdict — candidate ≠ done

## Research basis
`~/workspace/your_files/128px-64color-research/README.md` (2026-12-31):
128px is hero/battle size in shipped games (field heroes mostly 32–64px;
closest match mobile HD pixel, heroes 128–134px, 48–64 colour indexed
palettes); 4 heads at 128px is inside the shipped range; 8-dir × full set
= 320 frames is the cost driver. Owner chose the hero-close standard
knowing the options (96px, 64+128 split, 64 only were presented in
research; 128 kept).
