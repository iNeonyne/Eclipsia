# Elyra cycle32 KEYFRAME only — front, Idle A + Idle B, for Neonyne look verdict

Date: 2026-12-29. Status: **candidate only — look/identity verdict NOT RUN,
not integrated, strictly-final art still 0.** Front (south) only, no full set.
Base = cycle30-A idle s f0 layers, hand-finished in
`build_keyframe_cycle32.py` (rebuild: `python3 build_keyframe_cycle32.py`).
Pixel Snapper NOT used. Palette = shared 128 (`palette_cycle21.json`).

## Variants
- **Idle A — regal, weapons hidden** (`idle-a/elyra_idleA_s_keyframe_*`):
  relaxed tapered glove hands, fingers together, weapon layer empty.
- **Idle B — ready stance, daggers held** (`idle-b/elyra_readyB_s_keyframe_*`):
  smaller soft fists gripping short faceted crystal daggers, reverse grip.
  Files are named `readyB` because a ready stance is not the idle state;
  the validator's hidden-weapons-in-idle rule therefore does not apply to B.
  If B must be classified as idle, that contract conflict returns — honest
  note, not hidden.

## Deliverable (each variant)
- 512x768 master + 256x384 cell composite
- 6 true layers at both sizes in `idle-a/layers/` / `idle-b/layers/`
  (body/core/scarf/halo/weapon/effects), MC order
  body>core>scarf>halo>weapon>effects, recomposite exact (`checks.json`)
- Previews at cell size: `preview_idleA_dark/light/town_256x384.png`,
  `preview_idleB_dark/light/town_256x384.png`, combined
  `preview_idleA_idleB_dark_light_town_cell.png` (row A, row B),
  `preview_before_cycle31_after_cycle32AB_dark.png`,
  `preview_layers_idleA_dark.png`, `preview_layers_idleB_dark.png`

## What changed vs cycle31
- **Gold halo restored (locked)** — original cycle30 gold halo layer,
  untouched (1479/1479 halo px gold); cycle31 crimson reverted.
- **Fists shrunk/softened**: B fist 32x40 rounded with soft finger arcs
  (cycle31: 44x62 hard bands); A relaxed tapered hands, no boxy block.
- **Scarf less bulky cloth**: narrower wrap bands, shorter/narrower front
  flap, slim S-bend tail (20px root -> 8px, was 30 -> 11), fold stripes
  kept. Purple fraction 2.7% of opaque (<15%).
- **Lower-body panels**: two front skirt panels (scarf-skirt layer) layered
  over the outer thighs to pointed hems, centre slit kept, fold planes +
  minimal gold inner/bottom edge.
- **Daggers faceted + short** (B only): blade +31 -> +138 along grip axis
  (cycle31: +196, sword-length), three facet planes + ridge + facet steps,
  slim gold guard, small crystal pommel. White crystal, minimal gold.
- Identity kept: white bob, purple scarf, black dress, minimal gold,
  thigh boots. No floating crystals (effects empty). Front core empty by
  design (blue segmented spine core is back-view only).

## Validator (honest, exit codes in the .txt files)
```
sprite_validator.py --tier elyra --mc-ready --no-directions \
  --palette palette_cycle21.json idle-a/elyra_idleA_s_keyframe_512x768.png idle-a/layers/*_512x768.png
sprite_validator.py --tier elyra --mc-ready --no-directions \
  --palette palette_cycle21.json idle-b/elyra_readyB_s_keyframe_512x768.png idle-b/layers/*_512x768.png
sprite_validator.py --tier elyra --no-directions \
  --palette palette_cycle21.json idle-a/elyra_idleA_s_keyframe_256x384.png idle-b/elyra_readyB_s_keyframe_256x384.png
```
- Idle A MC-ready: **VERDICT PASS** (7 files, exit 0) — `validator-idleA-mc-ready.txt`
- Idle B (ready) MC-ready: **VERDICT PASS** (7 files, exit 0) — `validator-idleB-ready-mc-ready.txt`
- Cells: **VERDICT PASS** (2 files, exit 0) — `validator-cell.txt`
- Look/identity: **NOT RUN** — awaiting Neonyne verdict: A regal vs B ready,
  or fixes to either.
