# Elyra cycle26 lane B — attack + portraits CANDIDATE (on cycle25-A idle identity)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle26-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle26_b.py` (~85s).

Base = **cycle25-A idle f0 layers, all 8 dirs** (same character by
construction: proportions, face, bob, scarf, dress, skirt panels, boot
mass, 3-segment spine core). **Shared palette = cycle25-A
`palette_cycle21.json` canonical**: `palette_cycle26.json` is an exact
copy of its 128 colours; attack, layers, weapon, effects and portraits
re-snapped, off-palette **0** (`checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 coil / f2 step-slash-R /
f3 step-through-slash-L / f4 cross-at-sternum / f5 recover; 48 composites
512×768 + 256×384, 6 layers body/core/scarf/halo/weapon/effects each)

- **A identity kept:** A skirt panels restored over the new legs with
  lag + pointed-hem taper + painted cloth folds (panel dark px min
  21,191/frame; back = 3 pointed layered panels with folds/gold hems);
  **zero black erasure rectangles** — every clear is to transparent,
  no rectangular black fill anywhere, no flat-bottom panel slab.
  **3-seg core** seated on the spine (identical displacement to body;
  exactly 3 components n/ne/nw). Scarf tail stays in the scarf layer.
- **Painted arms/hands:** wider tapered anatomy (deltoid→biceps→pointed
  elbow→glove forearm→wrist), palm + 4 separated curled fingers +
  thumb curled across the grip front (finger-over-grip ≥1,227px/frame,
  detached weapon 0, arm-to-torso gap 0.0px).
- **Full thigh boots, A boot mass:** boot top at hip (tiny skin gap),
  wide armoured shaft (52px thigh), plate bands, centre ridge, knee
  cop, gold top band + thigh diamond, foot wedge + sole.
- **Visible lunge front + diagonal:** step-through legs (s front foot
  x 356 f2 → 156 f3), hips shifted over the striker, rigid upper-body
  lean (e f2 head-vs-hip dx 47.9px, shoulder dy twist max 6.3px, no
  hunchback shear), trailing heel raised, f4 wide plant.
- **Short jagged crystal daggers (76px):** notched spine, 3-tooth
  cutting edge, facet planes, white fracture cracks, crystal-cluster
  guard, shard pommel; both visible e/w (min 1,979px). Slash crescent
  thinned so it reads as arc, not scythe; sternum arc px front min 273.
- **Cross at sternum:** f4 fists raised to chest, crossing y
  **237.4–288.4** all dirs, crotch-box weapon px 0.
- **Feet anchor = A pivot 736:** sole bottom (bbox bottom exclusive)
  **736 in all 48 frames**, matching cycle25-A idle.
- **Recomposite exact master 48/48 + cell 48/48** (MC order
  body>core>scarf>halo>weapon>effects), purple ≤8.44%, purple outside
  scarf 0, arc-over-fingers 0.

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime,
base/halo/composite + halo-canonical H0–H4)

- **Painted sprite face, shorter soft bob:** bob tips raised to jaw
  (was shoulder-length), softer fringe locks, wider cheeks + tapered
  jaw + small chin, large low almond eyes, solid crimson iris + dark
  crescent + pupil + highlight, per-expression brows/mouths, grief tear.
- **Thin halo** (5px ring, sprite scale; was 9–13px), transparent
  interior 0 opaque px, stage gaps H0→H4 kept.
- **Cloth scarf:** slimmer diagonal folded wrap raised to the chin
  (short neck like sprite), fold bands + knot + narrower tail;
  bare shoulders/upper arms, dress chest line with gold V.
  Base+halo recomposite exact master + runtime, off-palette 0.

## Validator / previews

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle26.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle26.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files, cell)**; logs beside this README. **GIFs all 8 dirs**
(`preview_attack_<dir>.gif`), sequence sheet 8×6, 8-dir slash + cross
sheets, grip zoom, layers, portraits, design sheet (25-A idle beside
26-b), before/after 25-b→26-b.

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Arms/legs/daggers
  are explicit anatomy polygons over a rigidly-leaned 25-A base, not
  painted keyframes: front lunge reads less than side/diagonal, glove
  fingers read dark/grid-like at grip zoom, skirt panels are restored
  A pixels with fold strokes (stiffer than cloth in motion), back
  panels are graphic pointed layers.
- Portraits: shorter bob/thin halo/cloth scarf are real, but hair
  fringe still reads graphic at full size and the face is flatter than
  a painted portrait.
- In-engine playback/integration, device, independent code QC: **NOT
  RUN** (validator + checks are maker-run).
