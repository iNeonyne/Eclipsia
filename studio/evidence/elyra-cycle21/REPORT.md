# Elyra cycle21 — fix candidate (8-dir idle/walk/attack/hurt)

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity
verdict NOT RUN, not integrated, not final.** No git, `workflows/`
untouched, Pixel Snapper not used. Source: cycle20 composites
(idle/walk); attack/hurt rebuilt from idle f0 per direction (cycle20
attack had daggers baked into the body layer, hurt slab baked in).
Rebuild: `python3 build_elyra_cycle21.py` then
`python3 previews_checks_cycle21.py`.

Locks held: white bob, red eyes, thin gold halo, purple scarf +
inside lining only (max purple share 9.84% < 15%), black dress
minimal gold, black gloves gold trim, thigh boots, blue spine core
back only (front/side blue = 0 px, back ≥ 931 px), 0 floating
crystals, short dual crystal daggers (weapon layer, attack only),
normal palette (blue allowed), 512×768 master / 256×384 cell,
8-dir, feet sole y=735–736 master.

## Deliverable
176 composites (idle 32 / walk 64 / attack 48 / hurt 32) + 880 layer
files, each master + cell = 2,112 sprite PNGs + 24 previews.
Layers per frame `<state>/<dir>/layers/`: body / scarf / halo /
core / weapon. Palette `palette_cycle21.json`: exactly 128 colours
(cycle20 palette, 12 least-used swapped for rim/silver/seam/gold/
crystal tones; eye reds kept).

## Fixes vs cycle20 (measurable, `checks.json` failures [])
- **Halo interior transparent**: old broken halo stripped (hair band
  inpainted, remnant specks dropped), clean thin gold ellipse ring
  redrawn per frame on its own layer. Halo-layer px inside the
  inner ellipse = **0** on all 176 frames; interior shows
  background/hair, no disc/cap fill. Validator halo-interior gate
  PASS (it FAILed earlier iterations of this cycle).
- **Attack hand-pose / grip contact**: original gloves erased,
  glove forearms redrawn elbow→fist per pose (ready / windup /
  slash R / slash L / cross / recover), fist with finger bands +
  gold trim wraps the grip; weapon-layer grip is masked under the
  fist with visible grip stubs, pommel + gold guard either side.
  Grip check (attack s, both hands, all 6 frames): weapon px near
  fist > 150, weapon px at fist centre < 40. Blades shortened
  (108 master px), slash arcs tight to blade path.
- **Hurt seam/damage readability**: silver chassis panel inset in
  the torso (plate lines, gold rivets, torn dress flaps) with a
  glowing pale seam crack + thin blue core and branch cracks.
  Present on **all 4 frames** incl. recover (cycle20 damage
  vanished at f3): silver ≈ 5,050–5,205 px, seam ≈ 361–496 px
  (s dir). Lean/crouch stagger sequence f0 impact → f1 max crouch
  → f2 stagger → f3 recover-with-damage.
- **True separate layers**: scarf layer = all purple scarf/lining
  px (5,575–20,591 px/frame; cycle20 was fringe-only), core layer
  = blue spine orbs only, back dirs only (cycle20 had outline
  speckle), halo = ring only, weapon = daggers only and **not** in
  body, body carries no scarf/core px (flat dress-shadow underpaint
  only where scarf/core overlap the torso, so offsets reveal no
  holes; free scarf tail is transparent in body). Recomposite
  body→scarf→core→weapon→halo = composite **exactly** on all 176
  frames. Non-body mask overlaps are depth occlusion only
  (scarf&weapon 11,538 px total; all other pairs 0).
- **Walk/idle sequence correctness**: idle f3 == f1 duplicate
  eliminated — 4 distinct frames (bob + scarf-sway phase, feet
  fixed), 0 duplicate frames in the whole set, frame diffs incl.
  loop closure all > 0 (idle s 58k–68k, walk s 61k–73k changed px).
  Walk source gait order kept after diff/leg-metric check.
- **Dark-background separation**: cool rim light on dark silhouette
  edges (body + scarf layers, 2,640–4,808 rim px/frame). Black
  dress/boots/scarf now read against the dark preview background;
  light-background sheets included for the inverse check.

## Validator — PASS all, 0 WARN (`validator-{master,cell}-*.txt`)
```
sprite_validator.py --tier elyra --master --elyra-final \
  --palette palette_cycle21.json <state>/*/elyra_<state>_*_512x768.png
# idle 32 / walk 64 / attack 48 / hurt 32: VERDICT PASS each
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/elyra_<state>_*_256x384.png
# idle 32 / walk 64 / attack 48 / hurt 32: VERDICT PASS each
```

## Previews (24)
`preview_{idle,walk,attack,hurt}_8dir_{dark,light}.png` (all dirs ×
all frames), `preview_{state}_s_sequence_{dark,light}.png`,
`preview_layers_{dark,light}.png` (attack s / idle n / hurt s:
body/scarf/halo/core/weapon/composite),
`preview_{halo,grip,hurt}_closeup_{dark,light}.png`.

## Honest limits / NOT RUN
- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- Diagonal dirs remain derived (mirror/3-4 remap lineage), not
  hand-authored turnaround; attack/hurt poses are procedural
  (redrawn forearms/fists/panel over idle base), upper arms and
  torso do not re-pose — hand-authored final poses still owed.
- Walk leg motion is subtle in front/back dirs (source lineage);
  sequence is correct-order/no-duplicate, not re-animated.
- Rim light is a uniform edge treatment, not painted lighting.
- Device/playtest/integration: NOT RUN. Nothing integrated.
