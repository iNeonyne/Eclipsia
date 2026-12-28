# Q-5 VFX P0 fix round — CANDIDATE pack (not integrated, not final, live project untouched)

Maker ticket, 2026-12-27. Skills: eclipsia-autonomous-studio, eclipsia_game_dev
(+ `vfx-deep-merge.md`, `design-specs.md`), game_making_workflow.
Input: `~/workspace/your_files/q5-vfx-20261227/Q5-VFX-AUDIT.md` (V-01…V-04 FAIL)
+ Q-3 telegraph spec for drawn=true geometry. Benchmarks already cited in the
audit and reused, not re-researched: **Hades** (reserved-colour discipline,
opt-out juice), **FFXIV** (fixed telegraph shape vocabulary, snapshot at lock),
**CrossCode** (element identity by shape/motion in busy pixel scenes, crowd
suppression). Generator `make_vfx_fix.py` seed 20261227, pure 2D, 256 PPU,
hard alpha {0,255} except telegraph fill (deliberate capped-alpha exception).
Final still requires independent QC + in-engine playtest + device proof;
maker ≠ QC. Nothing deleted; old packs untouched.

## 1. Element / effect identity — no more all-gold-rings

Every friendly effect now owns a distinct silhouette (measured peak-frame
IoU in `qc.json`: combo rows ≤0.118 pairwise; friendly set ≤0.494 heal vs
cleanse-edge, all others ≤0.21 — previously combo peaks were near-identical
17,072/17,120/17,072 px and heal≈cleanse≈finisher≈crit in greyscale).

| Effect | New silhouette | Motion / edge |
|---|---|---|
| Dawnbrand | ONE directional sweeping crescent, shard tips, origin pivot (0.16,0.5) | sweeps to facing; straight Radiance rays; no centre star, no closed oval |
| Combo 1 / 2 / 3 | diagonal NW-SE ribbon / mirror SW-NE ribbon / rising crossing X blades | opposing diagonals, then cross |
| Finisher | twin OPEN crossing arcs, side gaps | arcs cross top/bottom; never closed oval |
| Hit | asymmetric fan burst along impact normal | bursts in strike direction |
| Crit | cross-star + 4 BROKEN ring arcs (gaps) | instant star; never full ring |
| Block | flat vertical shield plate + deflected sparks | sparks deflect up/down |
| Hurt | 8 narrow inward red shards, NO ring | converge on Elyra |
| Heal | BROKEN mint rune ring (6 separated segments + diamonds), mint-dominant measured | slow rotation, seamless 8f loop |
| Cleanse | irregular purple pool cracking → dull falling fragments + thin BROKEN gold edge, no star | reward = normality, edge thins at end |
| Boss impact | irregular asymmetric corruption mass + curling tendrils + eyes + lingering residue | bursts, residue lingers; NOT clean Void ovals |
| Dash | 4 ground streaks + shard head, 5f/250 ms | gone fast; no diamond stamps |

Future forms locked now on `element_identity_board.png` (art direction, not
canon): **Radiance** straight rays outward · **Ember** flame tongues upward
flicker (never gold arc recoloured) · **Void** dark core + bright rim +
inward chevrons, symmetric, brief, no residue (never purple oval) ·
**Corruption** irregular growth, tendrils, eyes, residue. Purple = corruption
only, red = danger/hurt only, gold reserved Radiance/Elyra, mint = heal.
Measured: dawnbrand/ribbons/heal/dash 0 red + 0 purple px (`qc.json`).

## 2. Timing — tick-driven, boss telegraph ≥700 ms

Telegraph sheets are **states, not an fps flipbook**: cols = fill → warn →
lock → hold; the integrator drives state from gameplay progress ticks and
holds lock/hold for variable duration. Footprint is full-size from tick 0,
never grows/re-aims (Q-3). Lock at progress ≥0.85 = snapshot tick, with
pattern change (thick solid two-tone edge + inward ticks) + lock sound owed
by audio. Canonical bands (design-specs) are kept and satisfy the audit:
light 450 / standard 600 / **heavy 850 / signature 1050 ms** (27/36/51/63
ticks @60 Hz); boss sweep/slam use heavy **850 ms ≥700**, signature 1050 ms.
Absolute floor 450 ms — no difficulty/phase below it. This replaces the old
333 ms boss telegraph.

Peak = damage tick, measured (`validate_vfx_fix.py` fails otherwise):
dawnbrand/ribbons f3/8, hit-family f1/6, boss impact f2/8, cleanse edge f4/8.
Dissipation shrinks (envelope ≤0.72 → 0.16), no long bright tail. Dash
250 ms total, sampled on 60 Hz sim ticks, not render rate.

## 3. Split fill / edge (sorting)

Single-sprite telegraphs are gone. Separate renderers, same geometry:

- **Boss/enemy telegraph**: `vfx_boss_telegraph_fill_sheet.png` (capped-alpha
  checker hatch, max alpha 158/255 = 0.62 measured, shrinking inner progress
  shape) in GroundDecals band → decorative VFX/weather →
  `vfx_boss_telegraph_edge_sheet.png` (two-tone dark-plum + bright edge drawn
  inside outline, lock ticks) above all fills/decorative, below actors/HUD →
  actors (foot-Y) → `vfx_boss_impact_corruption_sheet.png` → damage numbers.
  ≤3 simultaneous telegraphs, alpha-capped fills keep safe lane readable;
  if 3 overlaps hide it, stagger attacks — never shrink warnings.
- **Heal**: ring ground sheet below feet + motes sheet above actors.
- **Cleanse**: pool ground sheet + edge sheet above decorative.
- Pivots per effect in registry (dawnbrand Elyra-origin, sweep apex
  [0.22,0.5], slam/heal/cleanse centre/foot, hit contact). Telegraph
  geometry must be ground-space mesh per Q-3 (drawn = strike + foot radius,
  IoU ≥0.98); sprite sheets are the presentation/state reference and
  fallback — never rotate a bitmap in render space (shears iso).

## 4. Reduced-effects spec (sample: `vfx_reduced_effects_sheet.png`)

Registry fields `reduced_flash` + `reduced_motion` are mandatory per effect;
CI fails on a flashing effect without a reduced variant.

- **Reduced flash**: no white peak frame (dawnbrand gold core only), crit
  broken arcs removed (star only), hurt 4 shards + no screen-edge flash,
  boss impact fragments halved + eyes removed, heal rotation stopped,
  luminance step capped, large flashes ≤3/s.
- **Reduced motion**: no ring rotation, dash = 4 static stamps, no ray
  flicker/arc expansion/convergence travel, dissolve = short fade + fragment
  drop, shake slider to 0 coupling removed.
- **Never reduced**: telegraph boundary, lock ticks/beat, player marker,
  boss active edges, shadow blob. Fairness information is identical in
  every mode; only fill hatch simplifies.
- **Colour-vision**: shape + pattern coding (solid thick edge + ticks =
  lock/imminent, shrinking inner shape = charging, dotted = tracking) so
  red/green and gold/mint confusion cannot hide danger vs heal.
- Quality ladder cuts ambient → debris → halo → minor sparks first.

## 5. Registry + budgets

`vfx-registry.json`: 21 rows (incl. V-04 ambient/shadow/dissolve and future
Ember/Void identity rows), each with owner/role/element, shape+motion+edge
signature, anticipation/impact/dissipation, colour key, worst copies, FSE
cap, pool, particles normal/reduced, reduced flash/motion, sorting band,
pivot, split renderers, cleanup. Validator enforces completeness, boss
telegraph ≥700 ms, ≤100 particles/emitter; worst-case scene = 220 particles
(cap 300 normal / 500 absolute). FSE caps per vfx-deep-merge (hit ≤0.05,
skill ≤0.25, boss ≤0.6, ambient ≤0.3 sustained) — integrator must measure
FSE at real camera zoom, worst case (6 enemies + 3 telegraphs + weather +
Dawnbrand), POCO after thermal soak; editor numbers are not evidence.

CI/headless checks for integrator: telegraph without anticipation state,
decorative use of red/purple colour keys, copies×FSE over budget, missing
reduced variant, measured peak ≠ damage tick, drawn≠true hitbox overlay.

## 6. Sheets (manifest.json)

16 sheets + identity board + reduced sheet + contacts (white/dark/greyscale)
+ boss-telegraph state composite. V-04 now covered: ambient (dust/leaf/ash/
pollen distinct shapes), shadow blob, bottom-up dissolve.

## Honest limits

Procedural candidate grade (flat SDF-style shapes, cleaner than hand-authored
painterly art); no in-engine playtest, no device proof, no animated native-size
preview, hitbox-overlay drawn=true proof still owed in-engine, FSE conditional
on camera zoom, lock sound owed by audio, heal 3-loop watch owed in-engine.
Independent re-QC must run the greyscale naming test, phone-size overlap
capture, reduced+muted read, and POCO soak before any final promotion.
NOT RUN ≠ PASS.
