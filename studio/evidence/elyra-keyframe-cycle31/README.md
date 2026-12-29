# Elyra cycle31 KEYFRAME only — front idle, for Neonyne look verdict

Date: 2026-12-29. Status: **candidate only — look/identity verdict NOT RUN,
not integrated, strictly-final art still 0.** One keyframe, no full set.
Base = cycle30-A idle s f0 layers, hand-finished in
`build_keyframe_cycle31.py` (rebuild: `python3 build_keyframe_cycle31.py`).
Pixel Snapper NOT used. Palette = shared 128 (`palette_cycle21.json`).

## Deliverable
- `elyra_idle_s_keyframe_512x768.png` master + `elyra_idle_s_keyframe_256x384.png` cell
- 6 true layers at both sizes in `layers/` (body/core/scarf/halo/weapon/effects),
  MC order body>core>scarf>halo>weapon>effects, recomposite exact (`checks.json`)
- Previews at cell size: `preview_dark_256x384.png`, `preview_light_256x384.png`,
  `preview_town_256x384.png`, combined `preview_dark_light_town_cell.png`,
  `preview_layers_dark.png`, `preview_before_cycle30_after_cycle31_dark.png`

## What changed vs cycle30 idle s
- **Crimson halo** (was gold), thin ring, transparent interior.
- **Scarf redrawn as cloth**: three stacked wrap bands with side returns
  (true wrap around neck), diagonal flap over the tail root, short front
  hanging flap, S-bend tail with accelerating taper (30px root -> 11px)
  and split pointed tip, longitudinal fold stripes. Purple counted
  fraction 4.4% of opaque (<15%).
- **Gloves/hands**: fists redrawn on body layer — finger wraps with
  creases/highlights, opposed thumb, gold wrist trim — gripping.
- **Dual crystal daggers present and held** (weapon layer): white faceted
  crystal blades, reverse grip down-and-out, gold guard/collar (minimal
  gold), crystal pommel; grip passes behind the fist fingers.
- Identity kept: white bob, purple scarf, black dress, minimal gold,
  thigh boots. No floating crystals in idle (effects layer empty).

## Spine core note
Front view shows **no core** — core layer is fully transparent by design.
The blue segmented spine core (8 orbs, upper-back to waist) is back-view
only and is not part of this front keyframe.

## Validator (honest)
```
sprite_validator.py --tier elyra --mc-ready --no-directions \
  --palette palette_cycle21.json elyra_idle_s_keyframe_512x768.png layers/*_512x768.png
sprite_validator.py --tier elyra --no-directions \
  --palette palette_cycle21.json elyra_idle_s_keyframe_256x384.png
```
- Cell: **VERDICT PASS** (`validator-cell.txt`).
- MC-ready master: composite/body/core/effects/scarf **PASS**; overall
  **VERDICT FAIL** on exactly two contract conflicts with this cycle's
  locks (`validator-mc-ready.txt`):
  1. halo layer "not gold-dominant" — validator encodes the old gold-halo
     lock; this keyframe follows the crimson-halo lock.
  2. weapon layer "non-empty in idle (daggers hidden)" — validator encodes
     hidden idle weapons; this keyframe follows the daggers-held lock.
  If both locks stand, the validator contract needs updating by its owner
  (independent code QC); this lane did not edit validator code or revert
  the locks to force a PASS.
- Look/identity: **NOT RUN** — awaiting Neonyne verdict on this keyframe.
