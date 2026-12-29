# Elyra cycle22 lane B — attack + portraits CANDIDATE (fix of cycle21-b)

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle22-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.

Rebuild: `python3 build_cycle22_b.py` (full run; optional parallel attack:
`ATTACK_ONLY=1 ONLY_DIRS=s,se python3 build_cycle22_b.py` per dir pair, then
`ONLY_DIRS=none python3 build_cycle22_b.py` to finalise portraits/previews).

## Unification with cycle21-a (the design sheet)
- Attack base = **cycle21-a sprite layers** (idle f0; walk stride f2/f6 on
  slash frames), so halo, scarf, face, eyes, dress are lane A's design by
  construction, not a redrawn approximation.
- **Shared palette = elyra-cycle21-a palette canonical**: `palette_cycle22.json`
  colours are an exact copy of A's 128; attack, layers, weapon, effects and
  portraits all re-snapped to it. Off-palette pixels: **0** (measured).
- Canonical colours: halo `#ffcc28/#f6ab1b/#92662c`, scarf
  `#5e3b7b/#3a2252/#2b1843`, skin `#fde2ca/#fadbc0/#d7a685`, eye
  `#cd1e2c/#7a0a16`. Portrait halo redrawn in A halo golds (was antique
  `#c4a460`), portrait scarf redrawn in A muted purples (was saturated
  `#5a2e8d` flat cape), portrait skin/hair/iris remapped onto A ramps.
  See `preview_design_sheet_dark.png` (A sprite beside attack + portraits).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 windup / f2 slash-R /
f3 slash-L / f4 cross-high / f5 recover; 48 composites 512×768 + 256×384)
- **Connected arms/hands, fingers over grips:** old arms erased from A body;
  new arms rooted inside the torso under the scarf, curved tapered upper
  arm → elbow joint → glove forearm → wrist cuff. Hand = palm heel + **4
  finger capsules + thumb wrapping OVER the grip** in the `effects` layer
  (grip visible between fingers/below pinky, pommel contiguous). Measured:
  arm-to-torso/scarf gap **0.0px max** all 48 frames; finger-over-grip
  pixels **≥1,061/frame**; detached weapon pixels **0**. Grip zoom:
  `preview_grip_zoom_dark.png` (NEAREST upscale).
- **Torso twist / lunge / weight:** displacement-field warp per frame —
  windup twists away + crouches, slash twists into the strike (shoulder
  dy difference up to **19.4px**), head-vs-hip lunge offset **25.1px** (e f2),
  walk-stride legs on slash frames with back foot raised, scarf lag,
  halo float/phase. Feet bottom 718–736 (raised back foot on slash).
- **Slash readability:** striker blade diagonal across/forward with a
  tapered swoosh wedge attached along the blade (arc-to-blade distance
  **0.0px**, 16 arc frames), off-hand pulled back. Front slash is a
  diagonal cut, not the cycle21-b downward thrust.
- **No crotch X:** f4 is cross-**high** — blade segments intersect above
  the chest in **all 8 dirs** (crossing y ≤ **246.4** master), weapon
  pixels in the front crotch box (x212–300, y450–545) = **0**.
- **Clean 6 layers** body/core/scarf/halo/weapon/effects per frame at both
  sizes; purple only in scarf (outside-scarf purple **0px**, purple
  ≤11.16% <15%), blue spine core back-only, halo = A ring colours only.
  **Recomposite exact: master 48/48 and cell 48/48** (cell composite built
  from cell layers, not downscaled from master).

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime)
- Same design sheet as sprite (above): A halo golds with H0→H4 stage gaps
  (halo px 5,359 → 4,777 → 3,857 → 708 broken; canonical set in
  `portraits/halo-canonical/`), transparent halo interior (old black disc
  removed; interior opaque ≤79px = hair top), no gold choker (0px),
  purple above scarf **0px**, scarf = A-purple wrap + knot + tail over
  dress shoulders (no flat fringe cape, no floating head), hair strands
  over shoulders, white-bob hair ramp, canonical skin/eye colours present
  in all 8. Base + halo layers recomposite exact at master and runtime.

## Validator — PASS
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle22.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# VERDICT PASS (336 files) — validator-mc-ready-attack.txt
# WARNs only: e f2 feet-centre x296, sw f2 feet bottom 718 (lunge weight)
sprite_validator.py --tier elyra --palette palette_cycle22.json \
  attack/*/elyra_attack_*_256x384.png
# VERDICT PASS (48 files) — validator-cell-attack.txt
```
Own checks `checks.json`: failures [].

## Previews
`preview_attack_8dir_dark.png` (slash), `preview_attack_cross_8dir_dark.png`,
`preview_attack_sequence_dark.png` (s/e/n), `preview_grip_zoom_dark.png`,
`preview_layers_dark.png`, `preview_portraits_dark.png`,
`preview_design_sheet_dark.png`, `preview_before_after_dark.png` (21-b → 22-b).

## Honest limits / FAIL / NOT RUN
- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Arms/hands/daggers/
  swoosh/portrait bust are procedural drawing + warp over cycle21-a/cycle21-b
  bases. Upper arms still read smooth/sausage-like at zoom; swoosh is a
  graphic wedge, not painted motion; diagonal/back slash poses are
  projection-derived; portrait scarf bust is flatter than the painted face;
  portrait eyes keep source ring-iris pattern in canonical colours.
- In-engine playback/integration, device, independent code QC: **NOT RUN**
  (validator + checks are maker-run).
