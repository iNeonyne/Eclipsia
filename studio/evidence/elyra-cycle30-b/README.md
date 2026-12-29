# Elyra cycle30 lane B — attack + portraits CANDIDATE

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle30-b/`); no git/game/
workflows edits. Pixel Snapper **not used**. Rebuild:
`python3 build_cycle30_b.py`.

Base = **cycle29-A idle f0 layers + cycle29-B attack identity only**
(poses, torso rotation, lunge, daggers kept). **Shared palette
byte-identical** `palette_cycle21.json` (sha256
`ba8ccfbe6ce4106cb67800997ea6adff19b249475865fa56d340237e06471f00`,
same as cycle29-A/B), off-palette **0** (`checks.json` failures []).

## Cycle30 fixes

- **Grip fingers/thumb readable contrast:** light grey-violet glove
  fingers with dark outline + separation creases + pale top rims, grip
  visible in finger gaps, opposed thumb lighter still locking over finger
  bases (body layer; weapon-over-hand 0px, skin-in-weapon 0px).
  Grip highlight ≥760px/frame, mean hand luminance ≥72.7 (was dark-on-dark).
- **Slash arcs attached to blade path, no horns:** single tapered
  crescent in effects hugging the cutting edge from guard through the
  tip, extending past the tip in the sweep direction; attachment
  distance to weapon **0.0px** all slash frames, arc px in head/halo
  zone **0** (no detached horn fragments), arc ≥1,673px.
- **Attack back panel long, matching idle:** back panels hem at idle
  length (n 661 / ne 688 / nw 700, side e/w 655, +crouch), centre split
  slit, fold shading, gold hem, lag sway; butt-window skin **0px**,
  front thigh skin ≥2,970px (front hem stays short as idle).
- **Scarf cloth true layer:** idle wrap kept, tail re-authored as
  tapered folded cloth (S-curve lag, fold bands/creases, pointed wavy
  hem, length ≈ idle tail, max y 556), **one connected component** in
  the scarf layer every frame, purple outside scarf **0px** (no body
  ghost), purple ≤10.97% (<15%). Cloth routed off the blue spine core;
  core recentred on torso (upper-central blue ≥120px back dirs).
- **Portraits distinct + arms/torso repaint:** 8 expressions with
  distinct eye shape/brow/mouth/blush/tear (cold half-lid, curious wide,
  gentle closed-happy, hurt squeezed+grit+tear, determined narrow,
  wonder wide+open, grief tears+frown, human-smile soft+asym);
  pairwise face diff ≥923px. Arms/torso repainted (contoured shaded
  arms, deltoid/elbow, glove forearm + gold cuff, dress shading/trim/
  folds; 85,372px changed vs sprite crop), hair pixel-identical outside
  face/arm/torso zones (0px). Halo H0–H4 as cycle29.
- **Attack timing no strobe:** GIF durations **260/340/150/150/300/220
  ms** (min 150ms, was 90ms slash), readback verified all 8 dirs.

## Deliverable / validator

Attack 8-dir × 6 frames (ready/coil/slashR/slashL/cross/recover):
48 composites 512×768 + 256×384, 6 layers
body/core/scarf/halo/weapon/effects each at both sizes, **recomposite
exact master 48/48 + cell 48/48** (MC order). Portraits 8 ×
512×720 + 256×360 (base/halo/composite + halo-canonical H0–H4),
recomposite exact. GIFs all 8 dirs; previews: sequence, lunge, cross,
layers, grip zoom, back-panel/scarf, slash-on-black, timing, design
(cycle29-A idle beside attack), before/after cycle29-b→30-b, portraits
+ portraits before/after.

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  attack/*/elyra_attack_*_256x384.png
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files,
cell)**; logs `validator-mc-ready-attack.txt`, `validator-cell-attack.txt`.

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Arc hugs the
  blade and can read as a pale blade extension in stills; scarf tail is
  still fairly straight in front dirs; portrait arms/torso repaint is
  graphic/flat and wide-eye expressions read doll-like; torso rotation
  remains a displacement warp (fringe shear at slash extremes, e.g. se).
- In-engine playback/integration, device, independent QC: **NOT RUN**
  (validator + checks are maker-run).
