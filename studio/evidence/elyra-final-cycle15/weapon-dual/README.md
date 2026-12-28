# Elyra weapon lane — dual pure-crystal daggers (cycle15)

**Status: CANDIDATE only. Not integrated. No git/commit/push. Look verdict = user (NOT RUN).**

## User lock applied
- **Short dual pure-crystal dagger blades** — faceted translucent white/pale-ice
  crystal, bright edges, central ridge, crystal guard spikes, darker crystal
  grip/pommel shard. **No metal, no gold** anywhere on the weapon.
- **Glowing white cracks** inside each blade — branching crack lines with a
  white glow halo. Variants: `g0` dim / `g1` standard / `g2` flare, crack
  patterns `c0/c1/c2` (seeded, reproducible).
- **Separate layer** — every attack frame ships as composite + weapon-only
  layer (+ separate slash-trail layer) on the same canvas/anchor, so the
  daggers can be toggled, re-glowed, or re-timed without touching the body.
- **Other weapons later: Sword/Scythe paused.** This lane builds Dual only;
  it does not lock or redesign Sword/Scythe. This supersedes the D24
  "weapon-form OPEN" state for the Dual form only (ledger D26).
- **No floating crystals in idle** (D24): the weapon layer is combat-only
  (ready/attack). Idle = layer hidden, 0 crystals. The daggers are held
  blades, not orbiting shards.

## Contents
- `master512/dagger_{right,left}_*_512x512.png` — standalone dagger layer
  sprites, 512 master (glow/crack variants above); `cell256/…_256x256.png`
  runtime cells.
- `master512/dagger_pair_ready-layer_512x768.png` — both daggers aligned to
  the ready pose on the Elyra master canvas (no body).
- `attack/master512/elyra_dual_f00…f10_512x768.png` — attack animation
  composites (body + weapon layer; alpha hardened, validator-conforming),
  512×768 master, anchor cx=256, feet baseline y=736.
  `attack/preview-with-trail/…` adds the optional trail for look verdict.
- `attack/cell256/…_256x384.png` — runtime cells.
- `attack/weapon-layer/…_weapon_512x768.png` (+256×384) — **separate weapon
  layer**, pure daggers only (trail excluded).
- `attack/trail-layer/…_trail_512x768.png` — separate fading white slash arc
  for hit frames (optional effect layer).
- Sequence: ready → hit1 anticipate/slash/follow → hit2 anticipate/backhand/
  follow → hit3 cross windup/cross → hit4 finisher → recover (11 frames).
  Existing Dual chain (4 hits / 0.92 s) referenced only; combat not
  redesigned, GIF pacing is preview-only, not a timing lock.
- `contact_sheet_weapon_dual.png`, `preview_attack_loop.gif`.
- `manifest.json` — design lock, grips/angles per frame, hashes, bbox/padding,
  weapon-layer checks, validator output. `validator-metrics.txt` — raw
  `sprite_validator.py` runs (elyra tier, master + cell) + own layer metrics.
- `build_weapon_dual_cycle15.py` — reproducible build.

## Method / honesty notes
- Body = cycle15 combat dual key poses; their placeholder blades were erased
  and the overlaps inpainted (nearest-colour fill where the blade crossed
  body/skirt), then crystal daggers drawn aligned to the hands. Identity refs:
  locked `front-fixed` / `back-fixed` / `side-nocore` in `~/workspace/elyra-res/`.
- Uniform 0.92 scale from the 768 combat canvas so wide swings fit the
  512×768 master with padding (composite bbox heights: 626 px
  ready/recover f00/f10, 547 px hit1, 571 px hit2, 473 px hit3/hit4;
  corrected cycle16 per QC15 — originally misstated as ≈625 px in
  attack frames generally).
- In-between frames (anticipate/follow/finisher) reuse the nearest key pose
  with small body offsets + dagger angle offsets — key-pose candidates for
  look verdict, not a final animation pass. Single 3/4-front direction only;
  no 8-dir weapon set yet.
- Known imperfections for the look verdict: small dark placeholder-blade
  remnant tips remain at the waist in hit1 and a small tip + inpaint patch at
  the chest in hit3 (source-pose artefacts; a clean body re-author removes
  them); hit2's rear dagger grip sits over
  the skirt (hand partly hidden in the source pose); hit1 rear dagger is a
  reverse grip from the chest fist; a detached boot fragment in the source
  hit2 pose was left as-is (body-pose artefact, not weapon lane); purple
  scarf saturation inherited from the combat poses.
- Weapon-layer checks (manifest): 2 dagger components per frame, except
  1 merged component (5,030 px) in f07_hit3_cross_windup where the blades
  touch (f09_hit4_finisher has 2 components, 2,529/2,255 px; corrected
  cycle16 per QC15 — originally misattributed to the cross-finisher),
  0 purple px,
  0 gold/metal px, bright-white crack/glow px counted per frame. The sprite
  validator's identity tier is N/A to a weapon-only layer; it was run on the
  composites (master + cell) and its output recorded verbatim — see
  `validator-metrics.txt` for PASS/FAIL as-run.
