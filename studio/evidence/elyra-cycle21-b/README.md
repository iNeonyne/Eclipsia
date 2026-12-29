# Elyra cycle21 lane B — MC-ready attack + portraits CANDIDATE

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final.** Evidence only in this folder; no
git/game/workflows writes. Rebuild: `python3 build_cycle21_b.py`.
Sources (read-only): cycle20 Elyra idle bodies + cycle20 portraits.
Pixel Snapper **not used**.

## What was fixed vs cycle20 artist FAIL

### Attack 8-dir (`attack/<dir>/`, f0 ready / f1 windup / f2 slash-R /
f3 slash-L / f4 cross / f5 recover; 48 composites 512×768 + 256×384)
- **Body actually attacks:** old arms erased, arms re-posed per frame
  (shoulder/elbow/fist joints drawn: skin upper arm, black glove forearm,
  minimal gold cuff), torso lean/crouch warp, scarf lag. Joint
  displacement vs idle anchors: **fist min 32.3px, elbow min 12.8px**
  (criteria ≥12px; per-frame joints in `checks.json`).
- **Grip contact:** grip axis through glove fist centre, **max error
  0.0px** (criteria ≤4px); gloves drawn over grip in the MC `effects`
  layer slot. **Detached weapon pixels: 0** (criteria zero >2px);
  weapon components 1–2/frame (1 only where crossed blades touch).
- **Short dual crystal daggers, separate `weapon` layer:** one dagger
  design everywhere (also `weapon/elyra_dual-dagger_reference_512x384.png`),
  blade **128px master / 64px cell** (cycle20: 168), jagged faceted
  crystal (4 facet shades, dark outline, ridge), **glowing white
  branching cracks** with dark halo line, contiguous grip + pommel cap,
  thin gold guard (weapon gold ≤1,145px/frame, purple 0). No floating
  pommel dots, no detached slash arcs (streaks attached to blade).
  Idle weapon layer empty (`weapon/elyra_idle_weapon-layer_EMPTY_512x768.png`,
  0 floating crystals).
- **Aim/occlusion:** strike aim error **max 14.1°**, cross **max 18.0°**
  vs facing (criteria ±20°); no X-at-crotch (front cross raised to
  chest/waist, blades converge); far dagger truncated by torso/head
  core on side/back dirs (55,464px occluded total), both in front on
  front dirs.
- **MC layer contract:** `layers/` body/core/scarf/halo/weapon/effects
  per frame (master+cell), recomposite exact in validator order.

### Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime)
- **Android-flat → human:** 01 cold-android (ring irises, H0) → 08
  human-smile (H4 broken); graded cool/desaturated → warm, measured
  skin saturation monotonic **0.231 → 0.341**; halo gaps monotonic.
- **Face drift fixed:** aligned by eye midpoint to (256,432);
  after-range x 255.6–256.4, y 431.6–432.5.
- **Halo:** redrawn as one clean thin ellipse arc (≤12px, antique
  gold) matching sprite halo, stage gaps H0–H4; canonical H0–H4 in
  `portraits/halo-canonical/`. Portrait gold total 120,459 → 56,856px.
- **Choker removed** (0 gold px in neck band), **floating head/scarf
  strip fixed:** drawn shoulders + purple scarf wrap/knot/tail bust,
  hair strands over shoulders; transparent base + separate halo layer.

### Locks
- **One palette across sets:** new shared normal 128-colour palette
  (`palette_cycle21.json`, attack+portrait union, reserved identity
  colours) snapped to attack, layers, portraits, dagger, halo.
- **Purple scarf only:** purple outside scarf layer = **0px** attack,
  purple above portrait scarf = 0px (skirt lining recoloured dark —
  flag: this follows the lane lock over D25 purple lining; Neonyne
  call if lining must return). Minimal gold, black gloves, blue
  spine core back-only, no ear units, no floating crystals.

## Validator — PASS
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# VERDICT PASS (336 files) — validator-mc-ready-attack.txt
# WARNs only: 19 duplicate-layer frames (f3==f2 halo/scarf/core, mirrored slash)
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  attack/*/elyra_attack_*_256x384.png
# VERDICT PASS (48 files) — validator-cell-attack.txt
```
Own checks `checks.json`: failures [].

## Previews
`preview_attack_8dir_dark.png`, `preview_attack_sequence_dark.png`
(s/e/n), `preview_grip_zoom_dark.png`, `preview_layers_dark.png`,
`preview_portraits_dark.png`, `preview_before_after_dark.png`.

## Honest limits / FAIL / NOT RUN
- **Look/identity verdict NOT RUN** (Neonyne); strictly-final art 0.
- **Hand-authored final quality: FAIL / not claimed.** Arms, gloves,
  daggers, portrait halo and bust are procedural drawing over cycle20
  bodies/faces; diagonal dirs remain derived; front-dir strike reads
  as a downward thrust (aim-locked to facing); portrait scarf bust is
  flat/graphic vs the painted face; palette snap posterises skin.
- In-engine playback/integration, device, independent builder QC:
  NOT RUN. Validator is maker-run; independent code QC owed.
