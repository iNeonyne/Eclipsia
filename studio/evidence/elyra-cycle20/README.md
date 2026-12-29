# Elyra cycle20 — production candidate (8-dir idle/walk/attack/hurt)

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity
verdict NOT RUN.** Nothing integrated, no git, `workflows/` untouched.
Source: cycle18 merged candidate (`elyra-merge-cycle18`, idle B +
walk). Rebuild: `python3 build_elyra_cycle20.py` (all states;
`ONLY=attack` etc. for one state), then
`python3 previews_checks_cycle20.py`.

## Deliverable
176 composites + 880 layer files, each at **512×768 master and
256×384 cell** (2,112 sprite PNGs + 8 previews):
- `idle/<dir>/` 8-dir × f0–f3 (32), `walk/<dir>/` 8-dir × f0–f7 (64)
- `attack/<dir>/` 8-dir × f0–f5 (48): ready / windup / slash R /
  slash L / cross finisher / recover, **dual pure-crystal daggers**
  (faceted white blade, glowing white cracks, gold guard, black/gold
  grip) on the separate weapon layer, slash arcs on strike frames
- `hurt/<dir>/` 8-dir × f0–f3 (32): recoil lean + stagger crouch +
  left chassis damage reveal (silver cracked panel, small blue seam)
- Layers per frame in `<state>/<dir>/layers/`:
  **body / scarf / halo / core / weapon** (master + cell).
  Composite order body→scarf→core→halo→weapon reconstructs the
  composite **exactly** (asserted per frame in builder); body is
  underpainted (nearest-colour fill under scarf/halo/core) so layer
  offsets reveal no transparent holes. Core layer is non-empty only
  on back dirs (n/ne/nw); weapon layer non-empty only in attack
  (combat-only, D26); halo = H0 full ring.

## Artist FAILs fixed (measurable)
- **Registration unification** (cycle17/18 blocker): every frame
  feet bottom **736 master / 368 cell** (was idle/walk 748–757,
  feet WARNs); walk over-height scaled to ≤724 (height WARN gone);
  feet-centre aligned per frame. Validator WARNs from feet/height:
  **0**.
- **Anim scarf shortening** (static-only before): scarf components
  truncated tapered at y430 front/side, y470 back, side streaming
  tail cut; 199,639 px removed over the set, interior inpainted.
  Severed scarf/skirt chunks from truncation are dropped
  (detached-cleanup) — idle max detached component **0 px**
  (no floating fabric/crystals, D24).
- **Deep-violet purple → normal palette**: one shared
  **128-colour palette** (`palette_cycle20.json`, cycle18 palette
  with purple chroma lifted: R×1.03, G×0.90, B×1.07); all frames
  snapped, **0 off-palette px, 0 semi-alpha px**, purple share
  max 9.79% (<15%).
- **Blue spine back only**: front/side blue core pixels recoloured
  to violet; blue px front/side = **0** in idle/walk/attack,
  hurt ≤63 (chassis seam, under validator limit); back dirs blue
  ≥931 px (9-orb spine preserved). **No ear units, no chest core,
  no floating crystals** (idle detached 0; weapon only in attack).
- **Attack single-dir → 8-dir** and **hurt absent → 8-dir** (above);
  placeholder weapon tips replaced by drawn dual crystal daggers.

## Validator — PASS all (`validator-{master,cell}-*.txt`)
```
sprite_validator.py --tier elyra --master --elyra-final \
  --palette palette_cycle20.json <state>/*/elyra_<state>_*_512x768.png
# idle 32 / walk 64 / attack 48 / hurt 32: VERDICT PASS each
sprite_validator.py --tier elyra --palette palette_cycle20.json \
  <state>/*/elyra_<state>_*_256x384.png
# idle 32 / walk 64 / attack 48 / hurt 32: VERDICT PASS each
```
Only WARNs: 16 batch duplicate-frame (idle f3 == f1 ping-pong,
inherited source loop, master+cell). Own checks `checks.json`:
failures [] (feet, palette, semi-alpha, core/weapon placement,
purple share, layer file presence 1,760 layer files).

## Previews
`preview_{idle,walk,attack,hurt}_8dir_dark.png`,
`preview_attack_s_sequence.png`, `preview_hurt_sequence.png`,
`preview_layers_dark.png`, `preview_scarf_before_after.png`.

## Honest limits / NOT RUN
- **Look/identity verdict NOT RUN** (Neonyne); candidate only, not
  integrated, strictly-final art still 0.
- Diagonal dirs remain **derived** (cycle16 mirror/3-4 remap), not
  hand-authored turnaround; idle/walk motion remains
  transform-derived from cycle15/16 — hand-authored final poses
  still owed (standing artist FAIL on hand-final quality, not
  claimed fixed).
- Attack/hurt body poses are procedural lean/crouch over idle B
  (arms do not re-pose to grips; cross finisher sits low, slash
  arcs are flat white trails, pommels read as gold dots on black).
- Layer split is heuristic (colour/region masks), not hand-painted;
  scarf mask = purple components starting y<300, halo = gold ring
  y<100 dilated; underpaint is nearest-colour, not painted cloth.
- In-engine playback/integration, device, independent QC of
  builder: NOT RUN.
