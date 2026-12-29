# Elyra cycle25 lane B — attack + portraits CANDIDATE (fix of cycle24-b)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle25-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle25_b.py` (~85s).

Base = **cycle23-a sprite layers** (idle f0). **Shared palette =
cycle23-a `palette_cycle21.json` canonical**: `palette_cycle25.json` is an
exact copy of its 128 colours; attack, layers, weapon, effects and
portraits re-snapped. Off-palette pixels: **0** (`checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 coil / f2 step-slash-R /
f3 step-through-slash-L / f4 cross-at-sternum / f5 recover; 48 composites
512×768 + 256×384)

- **No torso warp / no hunchback:** warp is now a rigid upper-body lean
  (plateau weight above hips, whole torso/head translate together). Bell
  shear, shoulder-drop shear and hip counter-rotation removed; shoulder
  dy twist max **6.3px** (cycle24-b: 33.1px), diagonal banding gone.
- **Real lunge weight:** authored step-through legs (f2 striker +98px,
  f3 other leg through past, s front-foot x 325 → 187) + whole-body shift
  over the front foot + rigid lean (e f2 head-vs-hip dx **35.5px**),
  trailing heel raised, f4 wide plant.
- **Armoured thigh boots kept:** boot top high on thigh (small skin gap
  under skirt), segmented armour plate bands, centre ridge, knee cop,
  gold top band + thigh diamond, foot wedge with sole.
- **Feet anchor exactly 735:** planted sole bottom = **735 in all 48**
  frames (checks `feet_bottom_all_735: true`).
- **Crystal daggers, not kitchen/scissors:** asymmetric jagged crystal
  shards (notched spine edge, 3-tooth cutting edge, facet planes,
  internal white fracture cracks, crystal-cluster guard, shard pommel;
  no smooth symmetric leaf blade, no flat gold guard bar), 108px.
  Both daggers visible in e/w (min **2,761px**), near/far fists separated
  in profile so blades never overlap as scissors.
- **Cross at sternum:** f4 fists offset (not a scissor pivot), crossing
  y **266.6–288.4** all dirs, crotch-box weapon px **0**.
- **Slash crescent visible across sternum:** striker fist at sternum
  height, tapered crescent band + sternum arc crossing the chest to the
  opposite shoulder (front chest-band arc px min **537**, 16 arc frames,
  arc-to-blade distance **0.0px**).
- **No centre skirt panel:** centre panel erased, side hems only
  (centre-panel dress px s/n **0**); no centre scarf tail between legs.
- **Chest line visible:** skin décolletage + gold neckline V below the
  scarf, collarbone lines, gold bust arcs, sternum line (front);
  shoulder-blade lines (back), chest profile line (e/w).
- **Painted arms, grip fingers + thumb curl:** narrower tapered anatomy
  arms (deltoid → biceps → pointed elbow → glove forearm → wrist);
  palm + 4 separated curled fingers (knuckle highlights, creases, grip
  showing in gaps) + thumb curled diagonally across the front to the
  guard, over the grip (finger-over-grip ≥**1,227px/frame**, detached
  weapon **0**, arm-to-torso gap **0.0px**).
- **Clean 6 layers** body/core/scarf/halo/weapon/effects per frame at
  both sizes. **Scarf layer = scarf only** (purple cloak/lining below
  the waist moved to body as black cloak; purple only in scarf,
  outside-scarf purple **0px**, purple ≤10.35%). **Effects = arc only:**
  fingers moved into the weapon layer over the grips, arc erased over
  finger masks — arc-over-fingers **0px** in all 48.
  **Recomposite exact: master 48/48 and cell 48/48.** MC padding enforced.

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime)

- **Repainted to the sprite face:** jaw-length wavy bob with
  outward-flipped tips, swept fringe locks, wider cheeks + tapered jaw +
  small chin (forehead y246 → chin y470), larger low almond eyes with
  solid crimson iris + dark crescent + pupil + highlight, nose,
  per-expression brows/mouths, grief tear.
- **Sprite shoulders/scarf:** bare shoulders + upper arms (sleeveless
  sprite), dress chest line with gold V, diagonal folded purple scarf
  wrap + knot + tail; **halo stages H0→H4** kept (canonical sheets in
  `portraits/halo-canonical/`), transparent halo interior (0 opaque px),
  purple above scarf 0px. Base + halo recomposite exact master + runtime.

## Validator / previews

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle25.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle25.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files,
cell)**; WARNs only (feet-centre on lunge frames). Own checks
`checks.json`: failures [].

**Attack GIFs all 8 dirs:** `preview_attack_<dir>.gif` (6 frames, cell).
**Sequence sheet all 8 dirs × 6 frames:** `preview_attack_sequence_dark.png`.
Plus `preview_attack_8dir_dark.png`, `preview_attack_cross_8dir_dark.png`,
`preview_grip_zoom_dark.png`, `preview_layers_dark.png`,
`preview_portraits_dark.png`, `preview_design_sheet_dark.png`,
`preview_before_after_dark.png` (24-b → 25-b).

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Legs/arms/daggers
  are explicit anatomy polygons over a rigidly-leaned cycle23-a base,
  not painted keyframes: front thighs still read pale, glove fingers
  read dark/grid-like at grip zoom, side-dir cross X is small in
  profile, skirt/cloak still base-posed, diagonal near-arm can show
  base remnant banding.
- Portraits: sprite bob/jaw/eyes/shoulders are real, but hair fringe
  still reads graphic/sawtooth at full size and scarf folds are
  stylised bands, not painted cloth.
- In-engine playback/integration, device, independent code QC: **NOT RUN**
  (validator + checks are maker-run).
